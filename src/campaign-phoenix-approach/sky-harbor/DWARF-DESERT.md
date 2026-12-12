# The Dwarf and Desert Path

[████░░░░░░] **4/10 project milestones verified.** Development checkpoint, not a patch release.

- ✅ Pursued the Dwarf after the witness scene, won the native fight, and received the **Earth Card**. His dialogue gave the southern desert route.
- ✅ Entered **Desert Path**, defeated Lizard and Humbaba, reached Ally level 9, and opened the ledge chest for the **Element Orb**. The previously translated arrival, battle loot, and chest reward were readable in native captures.
- ✅ The same 128 KiB cartridge battery was saved and reopened across both legs. The original upper bank stayed byte-identical; the original Doll still showed 288 XP with no active quest. No adapter, saved-state load, bank append, or campaign edits.

![Native game captures](../../preview/dwarf-desert-trail.png)

## Reproduction

Use the [Nezad development build](NEZAD-INVESTIGATION.md), exact ROM SHA-256 `2a9b4a725cfbf4f695c42fe7e8db98ae76ab514ea1fbf045d53f28da0482559a`, SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, and UTC epoch `1797113400`.

- [Dwarf victory replay](dwarf-victory.sky) starts from the native sighting battery `684eb3f3711d2a9a3b5875e7cfa88c398bcc8ec293e261b2abb778efeb4a9bc4`, uses normal controller input, and writes the Desert Path battery `6ce161e9cf55b54b910e9b78b2f54c3e1d01b8192911bbce5498f87a8ea153d2`. A separate process continued at (0,120).
- [Desert Path and Element Orb replay](desert-path-orb.sky) uses that output and writes `08ce5ad7bd358b715cba9b124870e1b806f59c60ec9a92cb6b504f2033ec599e`. A separate process continued beside the chest at (28,72).
- No ROMs, batteries or emulator states are in the repository.


## Continued into Dwarf's Mine

✅ The [mine entrance replay](desert-orb-to-mine.sky) crosses Kalahari East from the exact Element Orb output above. It uses the game's own retreat option for several road encounters. The resulting 131,072-byte native battery has SHA-256 `ebc53ab2000418e044ad291cbc266bef708cfbd5809277481ca13a426f4423e6`, reopens in a new process at (104,192), and retains the unchanged upper bank, original 288 Doll XP and 100 coins. [Mine arrival](../../preview/dwarfs-mine-arrival.png) · [Cold Continue](../../preview/dwarfs-mine-continue.png).


## Mine supplies verified after restart

✅ Opened the Ward Stone chest on the rope shelf and the HP Essence chest in the adjoining side room. The original items were still present after a fresh Continue at (0,32); inventory showed Ward Stone ×1, HP Essence ×1 and the Element Orb. The Essence was left unused. [Native chest and inventory captures](../../preview/mine-supply-check.png).

- [Ward Stone replay](dwarfs-mine-ward.sky) starts from the mine entrance at `ebc53ab2…` and writes `ba9e57b37027c196e43d37b37b746107061dd5912375c772aae6a3cea1c6c890`, continued at (240,112).
- [HP Essence replay](ward-to-hp-essence.sky) starts there and writes `94f9e06d618180328422ea8fbb8de996a281aa4ab56bb135031cd3fa3e7e8063`. Reopened byte-for-byte, 131,072 bytes, same native upper bank, original 288 Doll XP and no active quest.

**Next milestone step:** Return to the mine rope route, reach the Blow crystal, then defeat Wyvern.
