# First Auto-Quest after fresh Reborn

**Expected to fail automatically on the baseline.** The current lab keeps
Ally in the campaign but does not restore the freshly hatched Doll's
separate accessory data after a restart. The first Auto-Quest presents
“This Doll isn't one you raised.” This happens before the first quest
journal can be written. It is not a failure of flash expansion.

## Reproduced on the 64 KiB path

- Cold-loaded the 64 KiB battery exported by the [Reset/Reborn lab](../reset-reborn-english/README.md).
  The native story advanced through the Giant Crab fight (21 XP, Spirit
  Dew) to the Middlesouth coast without using an adapter.
- The first Auto-Quest found a blank 128-byte accessory buffer. It
  refused the Doll and the entire 64 KiB battery stayed unchanged.
- In a separate diagnostic snapshot, restored **only** the exact
  128-byte accessory record captured as Ally hatched in that same
  campaign. The native ownership check then accepted Ally. A valid
  unrelated Doll, tested separately, was still rejected.
- The real Wind Lea departure expanded the battery to 128 KiB and
  wrote the pending record. Cold-booted from the battery alone at
  the later test time: Wind Lea awarded **55 XP and a Magnifier**.
  Ally went from 21 to 76 XP. A second cold start restored the exact
  new Doll and accepted it again without awarding the reward twice.
  The second cold start left every battery byte unchanged.

The snapshot is only a diagnostic. Players cannot do this automatically
from a normal 64 KiB battery. No user save was edited.

## Diary text fixed

Matched four live Japanese diary buffers to their source records and
translated the boss-room confusion, the surprise encounter, the win,
and the closing line. Retained all native wrap and control positions.
The seven themed font banks keep their previous glyph descriptors,
widths and indexed tiles. The patch changes four script references and
the font references, not the quest selection or reward logic.
Observed the entire translated scroll in desktop mGBA, with the same
battery bytes as the baseline return.

![Fresh-boot rejection, translated diary, and controlled reward test](../../preview/first-auto-quest-from-reborn.png)

## Replay

Use the pinned Reset/Reborn ROM and mGBA libretro core with its existing
`fixed_rtc.so`. Use a scratch directory. Each cold test uses only battery.
No ROM, saved game or emulator state is included.

1. Copy the 64 KiB Reborn battery as `ally64.sav` (SHA-256
   `11c2694b7259dd9dc66d6f7e04f9aeb1198c7d9f194236371f5674902619d97b`).
   Name the exact Reset/Reborn lab ROM `lab.gba`: SHA-256
   `20fff8e4af645bc14056b05fb5e6df2e99556f4354543b913fc4aa3611da15fb`.
2. Run `bash replay_opening.sh ally64.sav ../reset-reborn-english/replay_restart.sh`.
   Inspect the rejection in `ally-menu/2535.png`.
3. For the controlled run only, take frame 27850 of the same original
   [Reborn replay](../reset-reborn-english/README.md), before any relaunch.
   Run the following:

   ```sh
   python diagnostic_control.py fresh-reborn/27850.state ally-menu/2225.state ally-owned-control.state
   bash replay_diagnostic_departure.sh > owned.log
   bash diary_return.sh returned owned/end.sav
   QUEST_TEST_EPOCH=1797112000 bash menu.sh post-return loadbattery returned/end.sav
   python wind_lea_first_diary.py lab.gba diary.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
   TEST_ROM=diary.gba bash diary_return.sh diary-returned owned/end.sav
   python verify_first_cycle.py
   ```

The translated lab build SHA-256 is
`16a6d4f72e696e4f3970145151ab488fde40b08c08ecc650d3a8790fbe3e8c2a`.
The [mGBA v0.10.5 bank-switch code](https://github.com/mgba-emu/mgba/blob/0.10.5/src/gba/savedata.c)
auto-expands Flash512 to Flash1M when the upper bank is selected. The
instrumented runner reported that switch at departure. This turn did not
test mobile emulators, the separate SkyEmu 64 KiB import path, or a full
campaign. Public patch unchanged.

**Next:** Persist the native Doll record at first Reborn, so first
Auto-Quest can pass its stock ownership test on a plain cold boot, without
the diagnostic snapshot or borrowing a previous Doll.
