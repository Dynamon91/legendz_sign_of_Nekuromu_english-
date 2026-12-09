# Write-ahead Soul Doll lab (not for primary saves)

This is a test-only prototype, not a public patch update. The
[interruption audit](../doll-reuse-lab/INTERRUPTIONS.md) showed that
an already-saved campaign could restart without its updated Doll.
The SkyEmu v4 Flash trace shows why this can be fixed without
reconstructing the Doll: the exact encoded 128 bytes are ready at
`020361f0` **before the first native campaign erase**. At the same
time the virtual-link buffer at `0203fbc0` still holds the old Doll.

The prototype hooks the native return path at `080e309a`, after it
encodes the update and before the save prompt. The existing checked
record writer stages it in the safe settled sector. The ordinary
save and native sync still run afterward. The staged record uses
the existing format solely to test ordering, not as a final design.

| Fixed-clock Windhome case | SkyEmu v4 result |
| --- | --- |
| Uninterrupted | Entire 128 KiB battery exactly matched the existing lab: Tornado Card and 176 XP (2,745 to 2,921). |
| Just before first native erase or partway through native writes | Prior campaign booted with 2,745 XP and found the original pending quest, not the staged update. |
| Native save finished, before native virtual-link write | Fresh process loaded 2,921 XP and the exact updated Doll. Auto-Quest reached the next quest prompt with no repeat reward or battery change. |
| Retry before native write at the same clock | Earned the reward once and produced the exact uninterrupted battery. |
| Retry at a later clock | Game generated a different 128-byte Doll with the same quest key. Cold restart read the older staged version. |
| Retry after interrupted staging (before tag) | The torn sector was protected, but the campaign still saved and no valid updated record was written. |

[Live desktop captures](../../preview/doll-write-ahead.png). The
prototype closes the original post-campaign gap when staging succeeds,
but the last two rows are release blockers. Bind recovery to the
specific native save attempt, not just the quest key, and do not let
a failed stage leave an updated campaign with an unpaired Doll.
No test of partial physical Flash operations, phone apps or hardware.

## Reproduce

1. Build the unchanged automatic reuse lab as in
   [its README](../doll-reuse-lab/README.md), SHA-256 `16dd704240557b5d9001cbbb5a33312b44c89cefcfd01b0146a0d2582210d61e`.
2. Run `python3 build_early.py lab.gba ../doll-reuse-lab/settled_doll.s early.gba`.
   Prototype SHA-256 `dab4542b74427cb83a540b5e33b448cc65751a3c25048ab1a0c435dcb46d8e85`.
3. With the pinned desktop SkyEmu v4 source and clean runner from
   [the prior QA](../doll-reuse-lab/SKYEMU.md), generate the trace probe:

   ```sh
   python3 instrument_order.py "$SKY/src/gba.h" ../save-migration/skyemu_v4_probe.c gen
   cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 \
      -Wno-unused-result -I"$SKY/src" gen/probe.c -lm -o trace-probe
   bash replay_early.sh ./trace-probe /path/to/clean-probe ./lab.gba ./early.gba \
      /path/to/first-pinned.sav /path/to/settled.sav new-output-dir
   ```

Use disposable private fixtures from the [interruption audit](../doll-reuse-lab/INTERRUPTIONS.md)
and do not commit ROM, save, RAM or emulator state files. The checker
deliberately asserts the two known failing cases so they remain
reproducible while designing the replacement.
