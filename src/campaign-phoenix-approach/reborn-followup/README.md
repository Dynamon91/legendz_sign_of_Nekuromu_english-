# Follow-up Reborn: menu English and save routing

**Verified:** The four top-level choices now display **Learn**, **Records**,
**Train**, and **More**. Ally's prompt reads “What's next?” and the move
confirmation shows “Learned” followed by the dynamically inserted move
name. The original options and cursor, portraits, timing, move ID, and
line controls remain intact.

| Native 240 × 160 screen | Matched comparison |
|---|---|
| Learn list | Only the header changed, at x32–94, y10–21. |
| Move confirmation | Only the dialogue changed. The actual move name was Twin Claw. |
| Main Reborn menu | English choices and the dialogue fit inside the original panels. |
| Save refusal and restored field | Both screens pixel-identical to baseline. |

[Reborn menu](reborn-return2.png) · [Move confirmation](reborn-exit-prompt.png)
· [Save refusal](re-result2.png)

The guarded candidate uses exactly the original allocation for each
replacement. Source build SHA-256:
`34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.
Candidate SHA-256:
`671e2dc7ed7f34e458e21ac8314d46f304778526404a03cec3fc337a1b624b57`.
The actual level-13 test used `level13-reborn-recovery.sky` with the
unmodified 128 KiB input battery. No emulator snapshot was loaded.

## Why the existing save guard refuses

The two normal controller replays hit the same final save hook
(`09802BC4`) through the same shared native serializer, but with
different pre-save context:

| Path | Native mode at `02026C60` | Pending at `020386ED` | LR at shared hook |
|---|---:|---:|---|
| Follow-up Reborn: Twin Claw | 1 | 0 | `0810BA55` |
| Ordinary Wind Lea Auto-Quest return | 3 | 1 | `080DEE57` |

The Reborn run retains the previous Auto-Quest's 12-byte key. It is an
exact match to the settled record at `0x1d400`, but its newly serialized
Doll payload is different. The shared writer correctly refuses a
different payload for the same quest return key. Reborn needs its own
transaction path; changing the quest key, allowing an overwrite, or
skipping staging would invalidate the existing once-only reward or
crash-recovery guarantees. The current safety screen is still active.

The level-13 Reborn test reopened at **288 Doll XP** with its original
128 KiB battery untouched. The independent Wind Lea control still
completed from **176 to 288 XP** and saved on disk as one 128 KiB file.
Those are separate replay fixtures. Twin Claw did **not** persist.
Phoenix, the campaign ending, and the final patch remain open.

## Reproduce

Use the SkyEmu v4 probe and stock v4 source from the standalone-save
checkpoint. Run the existing controller tape on two copies of the exact
level-13 battery at RTC epoch `1797113400`; name each `in.sav` and capture
stdout as `log` in the same directory as the screen captures. The guard
must refuse the Reborn save and the two copies must stay identical.

```sh
python localize_reborn_choices.py BASE.gba EN.gba
python verify_reborn_choices.py BASE_RUN/ EN_RUN/
python instrument_stage_route.py SKY/src/gba.h sky_disk_probe.c audit
cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 \
    -I SKY/src audit/stage_trace.c -lm -o stage_trace
```

The generated audit probe only observes the shared hook. Replay the same
Reborn tape with it and, on a separate genuine pending Wind Lea battery,
the existing `wind-xp-tip-return.sky` at epoch `1797113200`. Use the
original English campaign build for both traces. No ROM, battery, or
emulator snapshot is included here.

**Project progress:** [████░░░░░░] 4/10 milestones verified.  
**Next milestone step:** Bind follow-up Reborn to its own native save
transaction, verify adapter-free cold persistence and Auto-Quest parity, then
retry Phoenix on the same campaign.
