# The continuous 128 KiB campaign reaches Lakeside House

[████░░░░░░] **4/10 project milestones verified.** Development checkpoint, not a patch release.

- ✅ Crossed Celeqiurs Woods to Rooth Area and reached Lakeside House from the same post-Muspel campaign. Used the normal retreat option in the road encounters.
- ✅ Spoke with Triton and returned to the outdoor map. The original English arrival banner is intact.
- ✅ Normal Save and a separate Continue opened by the house at (472,440), retaining Lv12 Ally, 288 Doll XP and no active quest. The original upper bank stayed byte-identical.
- ☐ Delmaiden and the subsequent campaign, ending and credits, and Android app verification.

[Native Rooth arrival](../../preview/rooth-arrival-native.png) · [Triton at Lakeside House](../../preview/lakeside-triton-native.png) · [Cold Continue](../../preview/rooth-cold-native.png)

## Reproduction

SkyEmu v4 source `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development ROM SHA-256 `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.

- [Woods and Rooth replay](celeqiurs-to-rooth.sky) starts from the [Woods checkpoint](LEILA-AND-CELEQIURS.md), native input `76860542195d5291fbdbaa37eaed5c73f1c5d0cb47db28416b84457fe0b459e3`. All actions are normal controller moves and Save.
- [Cold Continue replay](rooth-lakeside-cold.sky) accepts the new 131,072-byte native output `46c81569e482877d34c56315e0afe0821d169c936b940a646a0e62c8b0eeea0e` and leaves it byte-identical.
- No ROMs, batteries, states, or patch release are included.

**Next milestone step:** Reach Delmaiden, speak with Raji and the Chief, then enter Golem Forest.
