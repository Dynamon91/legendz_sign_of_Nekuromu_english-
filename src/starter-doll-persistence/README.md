# Starter Doll persistence lab

Reborn now records the original Hexadragon Doll before the first
Auto-Quest. A native cold Continue restored Ally, and the original
ownership check accepted the correct Doll and rejected unrelated or
untrustworthy records. No emulator snapshot, injected accessory data, or
forced result was used in the main three-boot replay.

## Verified

- **mGBA:** Hatched Ally after Reset on a disposable campaign, quit at
  the post-Reborn save, and cold-continued through Giant Crab and into
  Wind Lea. The native departure wrote its journal. Another battery-only
  launch recovered the pending Doll and played the diary. This run's
  quest failed in the normal way and awarded **50 XP, no item** (21 →
  71 XP). The third cold boot restored the exact updated Doll, retained
  71 XP and left every battery byte unchanged.
- **SkyEmu v4:** Independently saved the native Reborn Doll at hatch.
  Cold Continue retained Ally. Reset changed only the DQR1 tag. A
  separate cold import of the matched mGBA field checkpoint reached
  Wind Lea and departed with its native pending journal.
- **Reset and negative controls:** Cancel wrote nothing. Confirm retired
  the initial starter record with one byte and kept the campaign intact.
  A different native Doll ID, different owner field, bad checksum, reset
  tombstone, and duplicate identity all left the accessory buffer
  blank. The matched control restored the exact Doll and all six
  inputs stayed identical on disk.
- **English diary:** Two newly observed Wind Lea failure pages are
  translated. The native loss and reward are unchanged. The English
  return produced the exact same battery as the earlier lab.

![Reborn and first cold Auto-Quest with the English failure diary](../../preview/starter-doll-persistence.png)

## Format and safeguards

DQR1 is a versioned 256-byte record in the existing reserved settled
journal, not a new sector. Its 32-byte binding combines the exact native
nickname field, four-byte Doll identity and native owner field. The next
128 bytes are the game's encoded link record, followed by FNV-1a and
erased padding. The first magic byte is published last. Only an erased
slot in a recognized sector is eligible. The starter writer performs no
erase or overwrite. The existing journal scanner pins live DQR1 records,
and Reset recognizes valid rows without touching bad or unknown bytes.

Restoration is restricted to the native 128-byte read, a completely
empty virtual link, one exact matching record and no pending or prior
quest timestamp. Normal pending and returned records remain
authoritative. The game still decides ownership and all quest outcomes.
This lab supports only the base Hexadragon in the tested starter slot.
It does not recover Reborn records from earlier builds that never wrote
them. Full/blocked slots, interrupted Reborn, other starters, and mobile
and hardware compatibility are not cleared for release.

## Build and replay

Use Python 3, `keystone-engine==0.9.2`, Pillow, and the DejaVu Sans
Bold font used in the earlier Wind Lea lab. The working directory should
contain the lab's scripts, pinned `mgba_libretro.so`, `replay.py`,
`telemetry.py`, `fixed_rtc.so`, `diary_return.sh`, and the headless
SkyEmu v4 probe. The system font used here was
`/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`. No ROM, battery
save, or emulator state is included.

1. For the one-to-one persistence comparison, build `starter.gba` from
   the [earlier Wind Lea diary lab](../first-auto-quest-from-reborn/README.md)
   ROM SHA-256 `16a6d4f72e696e4f3970145151ab488fde40b08c08ecc650d3a8790fbe3e8c2a`:

   ```sh
   python build_starter.py wind-lea.gba starter.gba
   bash ../title-reborn-check/replay_reborn.sh starter.gba mgba-reset-migrated.sav native
   bash replay_starter_cycle.sh native/end.sav
   ```

   The intermediate ROM SHA-256 is
   `d9fe6a4012a15d97b476fab7fc2bb6a7cfeb1c1181e9413a01b9ff94ab8d624e`.
   See the [migration lab](../legacy-doll-migration/README.md) for the reset
   fixtures. This round trip is a single process until departure, then
   a separate process for each battery-only restart.

2. To add the two failure pages, give `wind_lea_failure.py` the prior
   pinned Wind Lea builder source and the *input* Reset/Reborn ROM it
   expects (SHA-256 `20fff8e4af645bc14056b05fb5e6df2e99556f4354543b913fc4aa3611da15fb`):

   ```sh
   python wind_lea_failure.py ../first-auto-quest-from-reborn/wind_lea_first_diary.py \
     reborn-english.gba six-diary.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
   python build_starter.py six-diary.gba starter-six.gba
   TEST_ROM=starter-six.gba bash diary_return.sh final-return real-first/end.sav
   ```

   The final ROM SHA-256 is
   `cc86f16f0930fb069a122c11d94a912486b4f5ea050a740cb19b956469e40f7c`.

3. For desktop guard tests, run `replay_starter_reset.sh starter.gba
   native/end.sav confirm reset-confirm` and the same for `cancel
   reset-cancel`. `capture_field_lower.sh` takes the earlier
   `aftercrab/5220.state` from the prior **diagnostic lab** and the
   actual new Reborn battery to produce a separate field checkpoint for
   testing bad records. Run `make_starter_fixtures.py
   fieldsave/campaign.sav native/end.sav fixtures`, then
   `replay_cold_controls.sh`. These synthetic fixtures are **not** used
   in the three-boot native test. SkyEmu's Reborn controls are in the
   preceding Reset/Reborn lab. Follow the SkyEmu Reset replay and use
   `sky_first_from_field.py` with `fixtures/good.sav` to reproduce
   the cross-core test. `verify_starter.py` compares the generated
   captures against the original mGBA and SkyEmu reset fixtures.

The public patch remains unchanged. Next, exercise full and interrupted
starter storage, then validate other starter profiles.
