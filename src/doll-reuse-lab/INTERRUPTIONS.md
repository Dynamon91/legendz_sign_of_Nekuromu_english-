# Interrupted Soul Doll save and Reset: SkyEmu v4

The unchanged [reuse lab](SKYEMU.md) was tested at individual Flash
operations. The instrumented pinned SkyEmu v4 core copied the 128 KiB
cartridge image at each checkpoint. Every copy was then opened by a
fresh process running the **unmodified** core. There was no save state.
These are Flash operation-boundary tests, not guarantees about abrupt
host writes, physical power loss, or a torn erase/program operation.

| Cut | Observed on cold Continue |
| --- | --- |
| Before reclaim, after erase, mid-payload, or just before the tag byte | Campaign loaded at 2,921 XP, with no second reward. The updated Doll could not start a quest; the game rejected it as unowned. The protected first sector and pending journal were unchanged. |
| Immediately after the tag byte | The full updated Doll was restored byte for byte and reached the next quest prompt. Campaign and reward unchanged. |
| Before Reset writes, or after the first tombstone while the current Doll's record remained intact | The original Doll was still accepted. Reset had not completed. |
| After all settled records were tombstoned, or after the pending erase | The old Doll was no longer accepted. Campaign and XP remained intact. |

All nine restarts preserved the checkpoint battery byte for byte. The
title Reset retry on the partially reset battery produced the same
battery as an uninterrupted Reset. [Screenshots](../../preview/doll-storage-interrupted.png).

## Release blocker

The native campaign save is already new at every sampled return
checkpoint, even before the lab selects and erases the unreferenced
sector. A close in that window leaves no committed **updated** Doll
record. Accepting a stale pending Doll or a partial record is not a
safe fix: it can roll back Doll state and bypass the format's
commit check. Keep this lab out of the public patch. The next design
to test is storing a checked recovery copy before the native campaign
commit, then recognizing it only for the matching completed quest.
The already-settled path must not run the reward a second time.

## Run
Build the disposable lab ROM and production headless harness as in
[SKYEMU.md](SKYEMU.md). Use the same SkyEmu v4 checkout, then generate
and compile the checkpoint runner:

```sh
python3 instrument_flash.py "$SKY/src/gba.h" ../save-migration/skyemu_v4_probe.c gen
cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 \
    -Wno-unused-result -I"$SKY/src" gen/probe.c -lm -o cut-probe
bash replay_cuts.sh ./cut-probe /path/to/clean-probe /path/to/lab.gba \
    /path/to/first-pinned.sav /path/to/settled.sav new-output-dir
```

This uses exact disposable fixtures: first pinned
`8e8d610369ff2de4637e557b4e6303c5d68d36ff4980e43be250e8d1cd1656db`;
settled SkyEmu output
`20dcafece395ba4a67452e0a53586d3a11ebbbb112641ef0282ca6ae9fc192db`.
Do not publish any save, ROM, or RAM output.
