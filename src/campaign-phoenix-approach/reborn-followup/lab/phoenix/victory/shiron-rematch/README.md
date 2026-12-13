# Twin Peaks rematch: level 21 and readable miss ticker
[████░░░░░░] **4/10 verified project milestones**

- Five more native Surf Tor Auto-Quests brought Ally from 2,320 to 3,305 XP, **level 21**, and 1,179 max HP. Rewards were +197 each. No staged flags, stat edits, or real Soul Doll. [Cold Continue](cold-ridge.png) returned to upper Twin Peaks at (104,184), and [Details](level21.png) showed the trained Ally. The full 128 KiB result remained byte-identical across restart.
- Each cycle used [the prior controller-only repeat tapes](../shiron-training/README.md), preserved authentic Doll data, and appended exactly one native departure and one reward record. The original two Fire Crystals were not spent in training. Source-only proof; no ROMs or saves.
- [Before](miss-before.png) and [after](miss-after.png): the Japanese battle miss ticker now reads **Ally missed** while keeping the dynamic name and the move banner. The matched native 240×160 frames differ only in (43,1)–(126,16). The same controller tape and untouched level-17 batteries were used for this display test. The opposite-actor pointer has the same English suffix but was not separately rendered in this test. No public release patch change.

## Reproduce
Use the pinned campaign lab ROM SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653` and stock SkyEmu v4. Start from the level-17 result `a7153bbb7037ab5c3b24bea0d5cba7a013e9d8d54d4b2d46b36f55bbccdfe92b` at UTC epoch 1797120600 minus 4,500 seconds. Repeat paired Surf Tor tapes five times with normal RTC +900 seconds between each departure and return. Cold load the final battery `9af096832f4c9a6ce405d58918caa33482919484af219cc47b6f3b9e155b4a4c` using `trained-cold.sky` at epoch 1797120600.
For the ticker separately, run `localize_misses.py` against the pinned ROM, producing `588d786ad630f47b6e31ccb08d2142fa62b2db83376e05586bc09efe061c39f0`. Run `miss-replay.sky` on both builds from the level-17 battery at epoch 1797116100. Compare `twin-frame2.ppm`. The English candidate is **not** the pinned campaign build.

**Next milestone step:** Verify both boss victories on the same uninterrupted run and cold-save the return.
