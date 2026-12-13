# Command Hexa move-reorder header

The move-reorder menu still displayed the Japanese Command Hexadragon name. Its old fixed layout displays at most twelve glyphs, so the first English trial, “Cmd. Hexadragon,” was visibly truncated. The verified label is **Command Hexa**, matching the short Hexa name used where the UI is narrow.

The guarded builder changes only the full-name pointer for the matching species record and its reserved English string. No moves, equip constraints, other species, or save behavior were changed. Play the exact same controller sequence from the Fire Trial approach on the unchanged development build and the candidate. At the native 240×160 reorder screen, the only changed pixels are within x=16–109, y=10–21; the full heading, underlying Claw row, and borders are visible. Both test copies kept the identical original 128 KiB save. Other screens that reference this one species record are not claimed as tested.

[Before](preview/command-hexa-reorder-before.png) · [After](preview/command-hexa-reorder-native.png) · [Controller proof](command-hexa-reorder.sky) · [Guarded builder](localize_command_hexa.py)

This is a development check, not a patch release. **Next milestone step:** Verify and clear the native Phoenix trial on the continuous campaign.

## Crit Stone battle notice

In the same Fire Trial, native use of Crit Stone displayed a Japanese notice. “Crit rate up!” collided with the simultaneous item-use caption: it dropped two letters from the player name. The final **Crit up!** uses an inset on the right, and the original full player name stays intact. The visual comparison at the notice frame changes only the bottom ticker. Both natural item-use replays returned to the Phoenix command menu with the same HP bars. The later frames are not claimed pixel-identical: some icon/animation timing differs. No battle formula or item definition was edited; neither proof run saved during combat.

[Before](preview/crit-up-before.png) · [After](preview/crit-up-native.png) · [Controller proof](crit-rate-native-qa.sky) · [Guarded builder](localize_crit_rate.py)

Both fixes were verified together on the [combined development builder](build_fire_trial_english.py), SHA-256 `70af852dbed7ee7e5410e1590048386d4f1551748b8e4b2a3592b84a29251ef8`. The two regions are checked for conflicts. The tested batteries stayed byte-identical to their pre-trial copies. The main campaign checkpoint and release patch were left unchanged.
