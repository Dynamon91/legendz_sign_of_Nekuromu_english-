# Mount Laproll: Peryton and the Cloud Giant trial
[████░░░░░░] **4/10 verified project milestones**

Climbed the original snowy rooms and ropes, collected [Aroma Dew](chest-c.png), [Element Orb](cave-chest-b.png), and Nerve Cure (its [chest popup](crest-loot.png) still needs English on the campaign build). The normal blue crystal [taught Bee Blast](tunnel-menu.png). The party then [met Peryton](creature.png), who [set the Cloud Giant trial](per25.png) before offering to guide them to the Wind Dragon King. An [ordinary summit save](per-saved.png) [cold-continued](cold-field.png) intact at (88,112), with the whole 128 KiB result unchanged and the upper bank identical to the entrance.

From that native summit sequence, retraced two rooms, entered the grotto from its upper side, crossed its ramp, and reached [the Cloud Giant's arena](grotto-lane-d.png). The giant [accepted the challenge](cloud2.png) and the [level 30 battle started](cloud-ready.png) without an adapter. No claim of victory or Wind Command in this checkpoint.

Stock SkyEmu v4, exact campaign ROM SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`, UTC epoch 1797120600. Start `climb-and-peryton.sky` with the Mount Laproll entry battery `fbdf8051f2fe383555822f251755266cc98cf971dbf3e8850652f41da51ea237`. Cold-verify its native result `2be3fc940e8bb20519a75e305de6ed20328f7282543530c83545ebd1127f3447` with `peryton-cold.sky`. `peryton-to-giant.sky` continues directly after the summit flush. No game states, ROMs, batteries, or release patch updates.

**Next milestone step:** Win the Cloud Giant trial, return to Peryton, and verify his passage to Wind Command.

## Bee Blast loadout prepared for the trial
The next native summit save replaces V Drive with **Bee Blast**, a poison move that lists 0 MP. Cure, Sturl and Twin Claw stay equipped. A fresh process [shows the four equipped moves](bee-cold-equipped.png); the entire battery is unchanged by that cold replay, with the original upper bank still intact. There is also [native inventory confirmation of Nerve Cure](nerve-cure-in-bag.png). Testing a separate copy reached the Cloud Giant with the old loadout; physical misses and weak neutral damage made the rematch a better place to test Bee Blast. No trial victory or consumable loss was saved.

From the summit result (2be3fc94…), run `equip-bee-blast.sky` at UTC epoch 1797120600, then cold verify its ordinary result `4574a309fdcb71bb8584aa947c73957f1743df08bbab1ce57a9753aa55e5ae79` with `equipment-cold.sky`. This is the latest usable plot checkpoint pending a clear of the trial.
