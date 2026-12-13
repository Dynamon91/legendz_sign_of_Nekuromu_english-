# Leila's handoff and the Celeqiurs Woods gate

[████░░░░░░] **4/10 project milestones verified.** Development checkpoint, not a patch release.

- ✅ After both Ancient City wins, opened the actual Warp Stone chest and used it to exit. Walked back through Kalahari East and Desert Path to Nezad using the game's own retreat option for road encounters.
- ✅ Spoke with Leila in the temple. The English scene explains the Dragon Kings and returns control. The original eastbound story gate admitted the party to **Celeqiurs Woods**.
- ✅ An ordinary in-game Save cold-opened at (0,80) on the same portable 128 KiB battery, with Lv12 Ally, 288 Doll XP and no active quest. The original upper bank stayed byte-identical.
- ☐ Woods crossing, the rest of the campaign and credits, and actual Android app verification.

[Leila's Dragon Kings scene](../../preview/nezad-leila-native.png) · [Native Woods gate](../../preview/celeqiurs-entry-native.png) · [Cold Continue menu](../../preview/celeqiurs-cold-native.png)

## Reproduction

SkyEmu v4 source `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development ROM SHA-256 `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.

- [Native route replay](muspel-to-celeqiurs.sky) starts from the exact [Muspel victory](ANCIENT-CITY-BOSSES.md) output `430a15b5fd717232fd90f45dd67806187de1f2f6f4bf07418deab3a9b5ff17a2`. It includes normal routefinding and no save editing or emulator states.
- [Cold Continue replay](celeqiurs-cold.sky) starts from the resulting 131,072-byte native file `76860542195d5291fbdbaa37eaed5c73f1c5d0cb47db28416b84457fe0b459e3`. Reopened byte-identically and kept the Silver Stone reward.
- No ROMs, batteries, states, or patch release are included.

**Next milestone step:** Cross Celeqiurs Woods to Rooth Area and continue the Dragon Kings route.
