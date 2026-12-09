# Post-return Soul Doll persistence lab

**Developer-only experiment. Do not use with a real playthrough.** The
downloadable game patch is unchanged. Reset Doll and recycling are not
implemented for this storage, and phone apps and hardware are not tested.

## What this checks

The game now writes the updated Doll on the native post-claim write.
On an idle Continue, the lab can restore that record before the game
checks ownership. It never uses the earlier departure copy on an idle
restart, and the original ownership check remains in place.

- Capture is scoped to the 128-byte return write from 0x020361F0 with
  the native caller 0x080D6B59, an inactive quest, and a valid matching
  departure record. Capture reads the updated device buffer after the
  ordinary virtual write has completed.
- The prototype uses an append-only sector at 0x1D000 in the 128 KiB
  battery image (bank 1, bus address 0x0E00D000). It does not erase
  anything. The structure is `DQS1`, the eight-byte quest key, 128
  Doll bytes, a four-byte FNV-1a checksum, and 112 erased bytes. It
  writes the first magic byte last and waits for each programmed byte.
- Cold restoration is limited to the native read of an erased
  virtual record after quest settlement. The current campaign's last
  quest key must match the candidate record, and the checksum must
  verify. The game still makes the ownership decision.
- When every slot is occupied, the lab leaves the sector untouched.
  It does not warn explicitly about a missing post-return write, so this
  behavior is not ready to ship. A matching record cannot be retroactively
  created from only a battery saved by an older build.

## Reproduced in mGBA

1. Cold-booted a pending Windhome quest and claimed **173 XP and a
   Tornado Card**. Normal auto-save completed and the new record matched
   the live Doll exactly.
2. Fully restarted the emulator using only the 128 KiB battery.
   Auto-Quest accepted the Doll, opened Windhome and saved a second
   trip. The older departure and settled records were untouched.
3. Restarted again after the second departure. The new quest awarded
   **161 XP and a Silver Stone** and wrote a different settled record
   matching the updated Doll. In each return, the rest of the battery
   matched the unmodified ROM byte for byte, including campaign rewards.
4. Restarted once more with no quest active. The native Windhome prompt
   opened without replaying the reward or changing the battery.
5. A bad checksum, an uncommitted record and a valid record carrying a
   different quest key were rejected. These are controlled battery
   variations, not tests of a real interrupted write or a second profile.
   A fully occupied sector filled with unfamiliar data also stayed intact.

## Building the lab

Use Python 3 and `keystone-engine==0.9.2`, plus a disposable copy of the
**patched** Windhome Alternate Diary Preview ROM. The builder checks that
exact ROM hash. It produces a separate file and refuses to overwrite an
existing output:

```sh
python build_lab.py windhome-alternate.gba settled-doll-test.gba
```

`replay_cycle.sh` records the native controls used for this fixture.
It expects the project's mGBA libretro replay runner and fixed-clock
library in the working directory. The private test battery already
had a pending revisit to Windhome at a particular simulated date;
this controller trace is not a general-purpose quest solver.

`check_cycle.py` compares the two settled snapshots and both return
batteries against their controls. No ROM, battery or snapshot is
distributed with this source. The existing journal remains unchanged.

## Before release

Check native Reset Doll and Reborn interaction, ensure the new record
can't be restored after a confirmed reset, add safe reclaim and user-visible
write-failure handling, and rerun the matrix on an independent core
and a phone emulator.
