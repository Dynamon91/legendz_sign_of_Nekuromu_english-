# SkyEmu v4 Auto-Quest round-trip check

This is a desktop headless check using the production SkyEmu v4 GBA core
(`36771a16bfde7eb5c1c0315877b5e465e6f38858`). It is not a test of a
phone UI. Use the existing Virtual Doll Save Warning BPS and the
[headless harness and migration instructions](README.md). Nothing in the
ROM or rewards was changed for this test.

1. Begin with a **copy** of a 128 KiB fixture containing a valid pending
   Windhome quest and its virtual Doll record. The original slot and
   the Doll must match. In SkyEmu, Continue, enter Auto-Quest and claim
   that quest to establish the owned Doll in the session.
2. Save the before-departure battery and RAM from the harness. In the
   same running instance start a new Auto-Quest: Windhome, no item,
   Battle Tip, then confirm. Wait for the game to say you may turn it off.
   Export battery and RAM and exit the process.
3. Start an entirely new instance with the exported battery file and a
   clock safely beyond the quest's estimated end. Use Continue, open
   Auto-Quest, and play through the native reward and sync. Export battery
   and RAM again, exit, then Continue once more in another fresh instance
   and export RAM.
4. Check the non-rollover append, the record checksum, and the persisted XP:
   `python3 verify_roundtrip.py before.sav departed.sav returned.sav before.ram departure.ram return.ram reopened.ram`.

The campaign in this run earned a Magnifier and 90 XP, moving from 2,914 to
3,004 XP, which persisted after the final cold Continue. A further
Auto-Quest started immediately after that cold Continue was **rejected**:
the virtual link connected, but the game did not recognize the Doll as
owned. This differs from a restart with an active quest, which passed.
No raw ROM, save, RAM or emulator state is included.
