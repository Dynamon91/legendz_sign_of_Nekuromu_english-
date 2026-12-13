# Twin Peaks: Shiron test and preserved loadout
[████░░░░░░] **4/10 verified project milestones**

- Reached [Harpy](harpy-intro.png), who summoned [level 24 Shiron](main.png) on the running story save. No real adapter.
- The level 14 Ally already knew [V Drive](v-choice.png) and Cure, but neither was equipped. The native Reorder screen equipped both, alongside Sturl and Twin Claw. Ordinary [Save](equipped-saved.png) and [cold Continue](cold-equipped.png) confirmed the loadout. The whole 128 KiB result was unchanged by restart, and its upper bank still matches the pre-battle save.
- Twin Claw and Sturl barely moved Shiron's bar in the first attempt. On a copied battery, a native [Fire Crystal](fire-select.png) enabled [V Drive](v-drive-cast.png), which [visibly reduced Shiron's HP](v-drive-after.png). With Fire EP empty, the next cast was blocked. A Flame Card changed the field but [did not refill Fire EP](postshift-v-after.png). The only committed change is the equipment. Neither Shiron nor Harpy is marked defeated.

Use stock SkyEmu v4, original UTC RTC epoch 1797113400, and exact campaign ROM SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`. `reorder-and-save.sky` starts with upper Twin Peaks (c741a6d704c2104847ec0e1e94482811321654c505d6520e59c067807774b2b7); `equipped-cold.sky` starts with its native result (07a95def8f9b0f8f5e6cd26ebbdccf4792510df4bc9d83c953404eb91ee09188). The exploratory fight tape follows the equipment flush and does not save. No ROMs, batteries, states, or release patch updates.

**Next milestone step:** Find a reliable in-game source of Fire EP or build a stronger loadout, then clear both fights without changing story flags.
