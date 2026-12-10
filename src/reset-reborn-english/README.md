# Reset Doll and Reborn English lab

After upgrading a verified legacy Doll save, the title-menu reset retires the
old Doll without changing the existing campaign. Starting a new campaign
**on a disposable copy** then hatches a new Hexadragon without the adapter.
The test names the new Doll **Ally**; a fresh emulator process loads Ally
through the native Continue option. New Game is intentionally allowed to
replace the campaign only after its existing warnings and confirmation.

## Localization

The opening speaker uses the existing 8-cell English Reborn lookup. The
first Reborn greeting and Reset card use the existing width-limited English
species labels. The greeting's native copy loop reads exactly 13 halfwords,
so the new strings are explicitly padded. The Reset card's Lv, Name, Owner
and two origin labels now display in English; the observed origin renders
as “*Nekuromu”. It still draws the original numeric level, player-entered
nickname and owner with the stock draw and save code. The other origin
label was checked for width, not reached in play.

Only the scoped name pointers and status label references changed. The
native roster, Doll sprites, reset routine, and save logic are untouched.

![Reset, Reborn greeting, and cold Continue](../../preview/reset-reborn-english.png)

## mGBA verification

Use the [legacy migration lab](../legacy-doll-migration/README.md) to
prepare the exact 128 KiB upgraded and reset battery fixtures. Run from a
lab working directory beside the pinned prior replay tools.

```sh
python build_reborn_labels.py recovery.gba reborn-english.gba
bash capture_reset.sh reborn-english.gba reset-english mgba-upgraded.sav
bash ../title-reborn-check/replay_reborn.sh recovery.gba mgba-reset-migrated.sav baseline
bash ../title-reborn-check/replay_reborn.sh reborn-english.gba mgba-reset-migrated.sav english
bash replay_restart.sh reborn-english.gba english/end.sav restart
python verify_reborn.py mgba-upgraded.sav mgba-reset-migrated.sav baseline english restart
```

Input ROM SHA-256:
`e52c6b32fc04cfb3aa2ee34612135643b0d49a43821e1fbd6b5cc89f23c21b03`.
Output ROM SHA-256:
`20fff8e4af645bc14056b05fb5e6df2e99556f4354543b913fc4aa3611da15fb`.

The exact 64 KiB export was unchanged when restarted and the name appeared
again in dialogue. Save bytes were identical to the no-label baseline up
until the first Reborn save. The independent hatches differed in mirrored
Doll fields and associated checksum bytes, not in the chosen nickname or
the rest of the saved campaign.

SkyEmu v4 input replay is in `reborn_inputs.py`; provide the known
migrated-and-reset SkyEmu battery, run it against the pinned probe, and
use epoch 1797111200.

## Compatibility finding

mGBA libretro reported/exported **64 KiB** by the time the fresh Doll was
named, despite loading a 128 KiB Reset fixture at boot. The no-label lab
did the same, and the fresh name survives restart. SkyEmu exported 128 KiB.
This does not prove that the later Auto-Quest journal will survive on the
fresh mGBA campaign; verify the transition to upper-bank use before release.
The public patch is unchanged.
