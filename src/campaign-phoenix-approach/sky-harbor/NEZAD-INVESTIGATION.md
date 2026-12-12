# Nezad: the food theft and Dwarf sighting

[████░░░░░░] **4/10 project milestones verified.** Development only; no release patch.

- ✅ Heard the Elder's account and found the actual witness, the orange-haired woman at the eastern house. Her native scene revealed the Dwarf, who fled. The party was told to pursue him.
- ✅ In-game Save reopened beside the witness at (216,144) in a new SkyEmu v4 process. One native 131,072-byte battery; unchanged upper bank, original Doll 288 XP, no active Auto-Quest. No adapter, bank merge, or edited campaign flags.
- ✅ Fixed the earlier **Girl** nameplate. It is separate from the already-English **Woman** nameplate. Four matched native 240×160 captures changed only the Girl label rectangle (x=72–111, y=103–113); ordinary in-game Save outputs were byte-identical.
- ☐ Pursuit and Dwarf battle on this continuous branch, remaining story through the credits, and phone QA.

[Girl nameplate](../../preview/nezad-girl-en.png) · [Dwarf sighting](../../preview/nezad-dwarf-sighting.png) · [Cold Continue](../../preview/nezad-dwarf-cold.png)

## Reproduction

After the [Agadia and Volcanic Path build](AGADIA-VOLCANIC.md), apply `localize_nezad_girl.py BASE.gba OUT.gba`: SHA-256 `2a9b4a725cfbf4f695c42fe7e8db98ae76ab514ea1fbf045d53f28da0482559a`. The English name is the same encoded length as the original after padding with one blank glyph; surrounding dialogue, triggers and portrait are untouched.

- [Elder replay](nezad-elder-investigation.sky) starts from native Nezad arrival `55ace588874a7b645f361fa469fecfe3fe4ba5d53b727757b04f29c6bd7f5a71`. Both sides of the matched nameplate test produced `5bc99d95b31438da3cccbda25fe03dcde7935e1678973b2582dd3bc5981ff5e6`, 131,072 bytes.
- [Witness and sighting replay](nezad-sighting.sky) starts from the Elder output and uses the updated build. The resulting sighting save is `684eb3f3711d2a9a3b5875e7cfa88c398bcc8ec293e261b2abb778efeb4a9bc4`, unchanged after a fresh Continue. Earlier attempts to leave without seeing the Dwarf were stopped by Feel's normal story dialogue. No crash, missed ownership check, or modification to the gate.

**Next milestone step:** Pursue the Dwarf from the eastern-house checkpoint and verify that the native battle opens Desert Path.
