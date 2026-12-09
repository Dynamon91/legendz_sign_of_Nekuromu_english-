# Legacy settled Doll migration lab

Two exact, verified old battery captures now load their settled Doll in the
timestamp-bound recovery lab. This is a **copy-only test tool**, not a
general-purpose converter or a public patch update. Unknown saves are refused.

## Why an exact capture is required

Old DQS1 records identify the departure but do not store the native return
time. The same departure can return again at a different time with a
different Doll payload. The delayed-retry fixture contains a byte-identical
old DQS1 record and matching first eight key bytes, even though its native
return time is different. Pairing those based only on key, checksum, party
XP, or matching save mirrors is unsafe. Pending records and reset records
are not migration sources.

The two allowed SHA-256 fingerprints were recorded from observed legacy
returns and cold restore, not inferred from the contents of an unverified
save. This scope does not include arbitrary campaign slots, retries,
emulator save states, or physical cartridges.

## Replay

1. Build the [recovery lab](../doll-recovery-screen/README.md), ROM SHA-256
   `e52c6b32fc04cfb3aa2ee34612135643b0d49a43821e1fbd6b5cc89f23c21b03`.
2. Stage the private `sky-second-record.sav` and `second-record.sav`
   legacy exports described in the [storage-reuse lab](../doll-reuse-lab/README.md).
   Use their unchanged names and have Python 3 available.
3. Preview with `python migrate_legacy.py sky-second-record.sav`, then use:

   ```sh
   python migrate_legacy.py sky-second-record.sav --out sky-upgraded.sav
   python migrate_legacy.py second-record.sav --out mgba-upgraded.sav
   bash replay_legacy.sh
   python verify_legacy.py
   ```

The replay expects the pinned SkyEmu v4 probe, mGBA libretro core with its
`replay.py` and `fixed_rtc.so`, and `inputs.py` and `reset_inputs.py` from
the storage-reuse lab in the same working directory. It uses epoch
1797024500 and battery saves only for boot. The verifier also expects the
private negative captures from the storage, write-ahead and timestamp-bound
labs; see `NEGATIVE` in the verifier. No ROM or save data is distributed here.

## Results

| Battery source | Direct load in new lab | After migration, SkyEmu and mGBA |
| --- | --- | --- |
| SkyEmu | Campaign opens; Doll is missing at Auto-Quest | Exact 128-byte Doll restored; party retains 2,921 XP |
| mGBA | Campaign opens; Doll is missing at Auto-Quest | Exact 128-byte Doll restored; party retains 2,918 XP |

The tool writes only one erased 256-byte record slot, keeping the old row and
the entire original battery intact. Following each successful cold Continue,
both cores left every battery byte unchanged. Reset cancel left the upgraded
battery unchanged in both cores. Confirm cleared pending Doll storage and
tombstoned old and migrated records; every byte outside those areas was
unchanged. Tested 10 refused inputs and an existing destination.

![Unmodified SkyEmu export versus the migrated copy on SkyEmu and mGBA](../../preview/legacy-doll-migration.png)

This demonstrates lossless copying for the two verified records only. Public
previews are unchanged. Safe handling for arbitrary legacy saves without
independent evidence of their return remains open.
