# Auto-Quest: ownership after an idle restart

**Status:** reproduced and isolated on the Windhome Alternate Diary Preview.
No game patch is included in this checkpoint.

## What happened in mGBA

1. Cold-booted from a 128 KiB battery with a Windhome quest pending. Claimed
   173 XP and a Tornado Card and let the game finish saving. After return,
   the live game contained an updated 128-byte Doll record.
2. Exited, reopened with only the post-return battery, chose Continue and
   started Auto-Quest again. The campaign loaded, but the game displayed
   "This Doll isn't one you raised." The attempted read returned 128
   erased bytes. The quest was already inactive. No new trip started.
3. Repeated the last step with disposable copies of the snapshot just
   before accepting "Ready to begin?". Changed only the 128-byte
   virtual Doll record in each copy. All tests used the same ROM.

| Record in the snapshot | Native result |
| --- | --- |
| Erased, as received after a cold start | Ownership rejection |
| Invalid all-zero record | Ownership rejection |
| Authentic current record from after claiming | Opens the Windhome route and reaches "Quest here?" |
| Older record, from before the trip | Opens the route, but the record is stale |

The older record matched the last quest's key and validated against its
journal checksum. It still differed from the current record in 29 of
128 bytes. Simply reusing it on idle Continue would roll back Doll data,
even though it passes the ownership check. No fixture changes were shipped.
The genuine settled record did not occur anywhere in the battery.

## Code trace

- The virtual peripheral may report "connected" without a valid Doll.
  The record for offset 0x380 lives in the buffer at GBA RAM 0x0203FBC0.
- The pending-quest read wrapper at 0x09800000 is entered on the standard
  peripheral read. Its checks include length 128, peripheral offset
  0x380, a blank buffer, a nonzero active flag at 0x020386ED and the
  campaign's pending time key at 0x0203874C. The cold idle case fails the
  active check. Removing that check would expose the stale snapshot, not
  recreate the updated record.
- The journal write wrapper at 0x09800400 first performs the native
  virtual write. Its journal path also requires the quest-active flag.
  In the tested return, the final virtual update was in RAM only; the
  battery retained the valid pre-trip journal record. The original
  reward remains in the normal campaign save.
- The test's libretro battery export exposed only 64 KiB after the idle
  boot, and the lower bank matched the 128 KiB input's lower bank. The
  separate desktop SkyEmu idle rejection also occurred with a 128 KiB
  battery. Do not infer standalone or phone save behavior from the
  libretro export size. Never overwrite a full battery with that export.

## Reproducing the comparison

Use disposable batteries. In mGBA libretro, capture one snapshot after
the claimed quest is inactive while still in the same session, and a
second snapshot after a cold Continue at the Auto-Quest "Ready to begin?"
prompt, before it reads the record. Use the complete battery from the
first session with the two snapshots:

```sh
python verify_idle_ownership.py return.sav settled.state cold.state --fixtures qa-fixtures
```

The script verifies the matched journal key and checksum, then creates
four new state files for manual replay. It never writes to the original
battery or snapshots. Load those copies only in a dedicated test setup.
Do not use the older-record fixture to continue a real campaign.

## Next step

Prototype a separate, validated post-return Doll record. Recover only a
current record for the correct campaign/Doll, without reopening the old
quest, weakening native ownership or replaying rewards. Then verify two
idle restarts and a second real quest, plus interruption and reset handling,
before marking the issue fixed.
