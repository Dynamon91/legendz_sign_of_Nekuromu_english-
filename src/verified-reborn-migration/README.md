# Copy-only upgrade for verified old Reborn records

The early experimental patches stored a first-slot Reborn checkpoint
(`DQR1`) without a species tag. Griffin and Werewolf can share the entire
old identity (nickname, serial, owner) while their actual Doll payloads
differ. Recomputing a checksum or entering a species name does not prove
which Doll belongs to the campaign.

This utility supports **five exact, independently captured test
campaign/Doll pairs**: two Hexadragon hatches (mGBA and SkyEmu exports),
Skeleton, Griffin, and Werewolf. The Hexadragon and Skeleton inputs are
historical untagged checkpoints. The two later fixtures reconstruct the
old format by reversing the tag in authentic native hatch captures, not
by manufacturing a new Doll payload.

**This is not a general save converter.** Changed campaign data, a
different nickname/serial, unsupported species, pending first quests, and
ordinary player saves that lack pair evidence are not inferred. They
are refused. This tool is for the species-bound lab patch; it does not
change or replace the public BPS preview.

## Use

Exit the emulator and make a backup before using any experimental save.
Python 3 on Windows, macOS or Linux can run the standard-library-only
copy tool. An omitted destination is a check without writing.

```sh
python migrate_reborn.py old.sav
python migrate_reborn.py old.sav upgraded.sav
```

The two SHA-256 fingerprints bind the exact native 64 KiB bank to the
exact original checkpoint identity and 128-byte payload. The tool also
requires exactly one matching, live `DQR1` row, correct journal checksum
and erased padding. It refuses to overwrite an existing destination
(including the input) and changes only the tag and that row's journal
checksum in the new copy. Other Dolls, quest data, game progress, and
original files stay untouched.

For an independent live audit, provide the exact [Wind Lea lab
ROM](../wind-lea-return-actor/README.md), pinned Linux desktop mGBA core,
and the existing `telemetry.py` from the first Wind Lea lab:
```sh
python migrate_reborn.py old.sav upgraded.sav --rom reward-actor.gba \
  --core mgba_libretro.so --harness telemetry.py
```
This runs Continue twice-sampled in the same fresh process from a private
temporary copy, compares the native first-slot species, nickname,
serial and owner against the verified pair, and checks that the
emulator did not write the bank it exposed. The optional audit is
not required for the copy tool; it does not add unsupported inputs.

## Verified

- Both CLI paths produced identical outputs for all five fixture
  pairs. All eleven negative cases refused: wrong species, two different
  matches, duplicate match, corrupt row, rechecksummed unknown payload,
  unverified campaign, retired row, torn row, an active quest,
  truncated input, and already-upgraded row. Dry-run and destination
  overwrite refusal also passed. All inputs retained their original hashes.
- Skeleton, Griffin and Werewolf each regained the exact native Doll on
  battery-only launch in desktop mGBA and SkyEmu, with no change to the
  migrated battery when opening Auto-Quest. The untagged controls
  did not attach the Doll on the new patch.
- Both Hexadragon copies passed the longer native opening and departed
  on the first Wind Lea quest in mGBA. The untagged controls did not
  depart. A SkyEmu export is not the same as a live SkyEmu replay of
  the migrated Hexadragon opening.
- From the migrated Griffin copy: native departure, a fresh mGBA
  process for the return, **55 XP and a Magnifier**, then a second
  restart with exactly the same reward record and battery.

![Old Griffin checkpoint blocked; migrated copy restored Griffin and kept the reward](../../preview/verified-dqr-migration.png)

## Reproduce

Run `make_cases.py FIELD_FIXTURE_DIR output/cases` against the known
native hatch fixture directory; never commit the outputs or underlying
cartridge/ROM data. From `output` (with copies of the scripts), make
separate `offline` and `audit` runs with `cases` symlinked/copied in
and empty `migrated` and `logs` directories. Run `cli_test.sh`
with no arguments in the former and `cli_test.sh ROM CORE HARNESS`
in the latter. Commands for the three field hatches are the same
battery-only `roster_cold.sh` (mGBA, capture label 3155) and
`replay_skeleton_sky.py` (SkyEmu v4 probe) used in the roster lab.
The Hexadragon intro/departures use `replay_native_first.py` in the
starter persistence lab. The Griffin cycle uses `first_profile_quest.sh`,
`diary_return.sh` and then `roster_cold.sh` at epoch 1797112000.
`verify_replays.py` indexes the named output directories and validates
byte-level changes, both cores' native buffers and the reopened reward.
Use `make_preview.py` to compose its emulator screenshots.
