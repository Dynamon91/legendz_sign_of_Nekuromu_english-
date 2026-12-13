# Twin Peaks entrance
[████░░░░░░] **4/10 verified project milestones**

From the continuous Harpy pursuit save, reached [Twin Peaks](peak-entry-c.png) and saw [Harpy take the uphill route](peak-entry-b.png). The correct turn is east from the middle of the ridge near (556,456), not the northern ledge near (555,424). No map or story flags were changed. [Native Save](peak-entry-saved.png) and [cold Continue](cold.png) worked at Twin Peaks (8,184). The entire 128 KiB result was unchanged on restart; its upper 64 KiB matches the preceding save.

For reproduction, use stock SkyEmu v4, original UTC RTC epoch 1797113400, and the pinned campaign lab ROM (3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653). `pursuit-to-peaks.sky` starts with the accepted pursuit battery (497d9fa06ef66e237d3a43f27baa6da0ed4974cb7af4abd10bc7c8a6a68fc7e3); the cold tape starts with its native result (550b76f84b333597dd5059635402cd6cb2b43440d41734b08dc62dfc60625f25). The tape includes scouting and ordinary flees. No ROMs, batteries, states, or release patch changes.

**Next milestone step:** Climb the Twin Peaks ropes and verify Shiron and Harpy.

## Upper ridge verified
The party climbed all three native ropes without an adapter: [first](first-rope.png), [second](second-rope.png), and [third](rope-three-cleared.png). A normal Troll encounter was fled before the third climb. The party used [ordinary Save](upper-saved.png) on the upper map and [cold-continued](upper-cold.png) at (104,184), upper bank unchanged. SHA-256 `c741a6d704c2104847ec0e1e94482811321654c505d6520e59c067807774b2b7`; `entrance-to-upper.sky` continues immediately after the entrance flush. Use the same cold tape for this result. Shiron and Harpy victories are not yet verified.
