# Post-return Doll storage capacity lab

**Developer-only experiment.** The public patch has not changed.
Do not use these builds or test fixtures for a real playthrough.

The previous lab could save the campaign reward yet display “You're all
set” after failing to save the updated Doll. This version marks the Doll
write as pending until the record is verified and committed. If the
write doesn't complete, only the native save-result dialogue changes:

> Game data saved.  
> Doll save failed.
>
> Keep the game on.  
> Doll data at risk.

The previous, distinct warning for a failure **before** departing on a
new Auto-Quest still works. The warning is applied at the specific native
save-result call, not to all dialogue. A broader hook changed the level-up
stat rolls in a control run and was discarded.

## What is safe to reuse

When full, the separate post-return sector at battery offset 0x1D000 can
be erased only if **all 16 slots** are reset tombstones: `00 51 53 31`,
valid FNV-1a checksum, and untouched padding. These are records already
invalidated by an explicit Reset Doll. The lab checks that the sector
reads fully erased before committing a new record. It doesn't guess which
live records belong to another save slot.

| Sector before return | Verified mGBA result |
| --- | --- |
| Empty | Normal confirmation, valid new record. |
| All 16 records already reset | Reclaimed; battery matched the empty-store run byte for byte. |
| Full of valid live records | Warning; storage unchanged. |
| One live record in an otherwise reset sector | Warning; storage unchanged. |
| Uncommitted slot, bad checksum, or unfamiliar contents | Warning; storage unchanged in all three cases. |

All seven cases started with the same pending Windhome quest. They gave
**173 XP and a Tornado Card**; the campaign and all bytes outside the
one experimental sector matched the prior Reset lab exactly. Restarting
after reclamation restored the new Doll and did not give another reward.
Reset Confirm and final No matched the previous lab. A separately blocked
departure still displayed “Quest not saved” and kept both journals intact.

## Build and verification

Run `build_lab.py` with Python 3 and `keystone-engine==0.9.2`, the exact
patched Windhome Alternate Diary Preview ROM, and a new output path.
The builder checks the input hash and original instructions. See the
[post-return replay controls](../settled-doll-lab/replay_cycle.sh)
and the [reset replay](../reset-doll-lab/replay_reset.sh).

`cases.py` derives synthetic capacity fixtures from a disposable 128 KiB
pending-quest battery. `verify_capacity.py` compares the recorded returns
from the controls using the fixture names defined in those scripts.
No game ROM, battery or snapshot is included.

## Before release

Test reclaim of old, unreferenced records without asking the player to
reset; preserve every referenced record and report failure when nothing
safe can be reused. Actual power-loss behavior, full Reset failure
handling, fresh Reborn, cross-slot and phone tests remain open.
