# Gorgon defeated on the continuous 128 KiB campaign

[████░░░░░░] **4/10 project milestones verified.** This is a development checkpoint, not a release patch.

- ✅ Returned to Gray Cave with Flood equipped on the same campaign save.
- ✅ Defeated Lv15 Gorgon using Lv10 Ally, Flood, and one Spirit Dew. The native fight awarded a **Fire Crystal**. The original follow-up scene gave the **Wind Pendant**.
- ✅ Used the ordinary in-game Save. Fresh Continue opened at the cleared alcove (36,120), with Wind Pendant in Key Items, 288 virtual Doll XP, and no active quest. The original upper 64 KiB is byte-for-byte unchanged. No adapter, saved state, manual save merge, or changes to gates or stats.
- ☐ Muspel's gate, Greedo, Muspel, and the rest of the campaign through the credits remain to be verified on this branch. Mid-Reborn's save conflict and phone QA remain open.

![Six unretouched native 240×160 captures](../../preview/gorgon-pendant.png)

## Reproduction

SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development build `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`. Use disposable copies of the native batteries.

| Stage | Controller replay | Native output SHA-256 |
| --- | --- | --- |
| Return from the volcanic Wisp, starting at `1493f11e…` | [Gorgon approach](gorgon-flood-return.sky) | `a7970994597adbc4f330a92833cff84444754d4e605f3ff5fa92853e13f89036` |
| Cold (36,120), native fight and Wind Pendant | [Gorgon victory](gorgon-flood-victory.sky) | `929791d9b4f3e1856b80bd3fbd606ec3253388f70ad73641c8d055c87ca89849` |
| Check Key Items in a separate process with the unmodified post-Gorgon battery | [Cold Continue](gorgon-pendant-cold.sky) | Same 131,072 bytes, no writes |

**Next milestone step:** Bring the Wind Pendant to Ancient City's flame gate, then verify Greedo and Muspel on this save.
