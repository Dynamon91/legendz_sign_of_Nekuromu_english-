# Campaign-timestamp-bound Soul Doll staging (experimental)

The [write-ahead lab](../doll-write-ahead-lab/README.md) closed the
post-campaign gap but could restore stale Doll data if a later retry
used the same quest key. This lab also keys each staged record to the
return time the game stores with the active campaign. It uses the
three native words already at `0203874c`; it does not add fields to
the lower/native save. The third word is not a globally unique ID.
A different payload with the exact same 12-byte key stops before
native save rather than silently selecting the older Doll.

`DQT1` records are 256 bytes: 4-byte signature, 12-byte key,
128-byte native Doll, four-byte FNV-1a checksum over bytes 4–143,
then 108 erased bytes. Write the signature's first byte last. A
retry may resume a slot only when it has the complete matching key,
an exact programmed prefix, and only erased bytes thereafter.
Unknown data is not erased. The reset routine recognizes both
`DQT1` and earlier `DQS1` for invalidation. The lab reads settled
`DQT1` only; no automatic upgrade of old lab saves was attempted.

## Desktop SkyEmu v4 evidence

| Check | Result |
| --- | --- |
| Windhome return / interruption after native save and before Doll sync | Exact updated Doll recognized on cold restart; 176 XP and Tornado Card awarded once. Entire native bank byte-identical to the previous control. |
| Retry with missing final signature byte at the same clock | Resumed the same known slot. Result was byte-identical to an uninterrupted return. |
| Delayed retry after staging but before native save | Old and new records coexist, share their original 8-byte key, but have different return timestamps and Doll payloads. Cold boot chose the exact **new** payload, retained 2,921 XP, and did not write the battery. |
| Synthetic same-key, same-time conflict | Stopped before native campaign save and left the full battery unchanged. |
| Confirm Reset and cold restart | Only recognized Doll slots and pending records changed; the campaign loaded and the old Doll was rejected. |

[Live SkyEmu captures](../../preview/doll-timestamp-bound.png).
The guard intentionally uses a **test-only stop** on a blocked
write. It needs an in-game recovery message and a safe exit for
release. This does not claim all partial writes can resume: the
header/key must be complete, and a different time or mismatched
prefix is not reused. Older lab-save migration, interrupted Reset
and other cores/devices are not validated by these tests.

## Reproduce
1. Build the unchanged reuse lab as in [its README](../doll-reuse-lab/README.md).
2. Run `python3 build_bound.py lab.gba ../doll-reuse-lab/settled_doll.s bound.gba`.
   Candidate SHA-256 `8b324cd0cc78e591034181bc8c1ee77015248f87ca3691ef0bd60718265a7a38`.
3. Build the clean and stage-order trace probes from the [previous lab](../doll-write-ahead-lab/README.md).
4. Run `bash replay_bound.sh ./trace-probe ./clean-probe ./bound.gba /path/to/first-pinned.sav /path/to/settled-control.sav new-output-dir`
   with the disposable fixtures from the [interruption audit](../doll-reuse-lab/INTERRUPTIONS.md).
   No ROM, battery dump, RAM dump or save state should be published.
