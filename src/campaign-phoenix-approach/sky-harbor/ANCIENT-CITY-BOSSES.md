# Greedo and Muspel cleared on the continuous campaign

[████░░░░░░] **4/10 project milestones verified.** Development checkpoint, not a patch release.

- ✅ Level-11 Ally defeated Lv14 Greedo and Lv16 Muspel consecutively using the learned Flood move. No adapter, battle edits, emulator states, or healing items were needed in the verified replay.
- ✅ The native reward was one **Silver Stone**, and Ally reached **Lv12**. The cutscene showed the Blaze Dragon Soul Doll, then pointed the party toward Leila to the west.
- ✅ The in-game Save reopened on its own in a new SkyEmu v4 process in the cleared room. The whole 128 KiB file reopened byte-identically, with the original upper bank, 288 Doll XP and no active Auto-Quest. The cold Items menu showed four Silver Stones in total.
- ☐ Leila's gate on this continuous campaign, the remaining story and credits, and Android app verification.

[Native Muspel award](../../preview/muspel-silver-stone-native.png) · [Leila scene](../../preview/muspel-nezad-handoff-native.png) · [Cold inventory](../../preview/muspel-silver-cold-native.png)

## Reproduction

SkyEmu v4 source `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development ROM SHA-256 `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.

- [Both battles and native Save](greedo-and-muspel-win.sky): from the exact [stocked pre-battle checkpoint](MUSPEL-RESTOCKED.md) battery `716d6ee2a51d9e722c683be596988fb3a860c3af9dfbd63e5879f05bd4c887a9`. The unmodified replay probe accepted ordinary controller input only, finishing both battles and saving normally.
- [Cold Continue and Items](muspel-won-cold.sky): from the new actual 131,072-byte native output `430a15b5fd717232fd90f45dd67806187de1f2f6f4bf07418deab3a9b5ff17a2`. Opened at (76,64); the native file was unchanged.
- Only notes, controller timings and screenshots are tracked here. No ROMs, batteries, states, or new patch.

**Next milestone step:** Return to Nezad, speak with Leila, and verify entry to Celeqiurs Woods.
