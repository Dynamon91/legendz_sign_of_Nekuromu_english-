# A stocked Continue at Muspel

[████░░░░░░] **4/10 project milestones verified.** Development checkpoint, not a patch release.

- ✅ Returned from Dwarf's Mine to Ancient City and the correct Muspel room in ordinary gameplay. The Wind Pendant gate stayed open. No adapter, edited game flags, or emulator state loads.
- ✅ A native Save and separate Continue put level-11 Ally back in front of Muspel at (112,96), with the portable 128 KiB battery, 288 Doll XP and no active Auto-Quest. The entire upper bank was unchanged. Mystic Vial and Dew Vial were still in inventory.
- ☐ Greedo and Muspel are not defeated on this continuous battery. The lava counter and fire follow-up still won the test fight; the authoritative save is **before** using any of the stocked items. This was an ordinary battle loss, not an emulator crash.

![Native 240×160 shot from cold Continue](../../preview/muspel-restocked-native.png)

## Reproduction

SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, campaign build SHA-256 `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.

- [Controller replay](greedo-stocked-return.sky): starts on the last stocked native battery (`85bbf6fdd821722b9127b3326046820c6973b2697dd3126c5bf0565303990010`). Writes the new 131,072-byte native output `716d6ee2a51d9e722c683be596988fb3a860c3af9dfbd63e5879f05bd4c887a9`.
- [Cold Continue check](greedo-restocked-cold.sky): opens that output by itself, verifies the room and inventory on a separate process, and leaves the file byte-identical.
- No ROMs, batteries, state files, or patch release are included.

The same checkpoint also opened in unmodified desktop mGBA 0.10.5 with its supported FLASH1M save-type override. It entered the Greedo encounter normally and left the pre-fight save intact after a loss. This test did not cover stock RetroArch or Android.

**Next milestone step:** Win the two Ancient City fights and cold-verify the reward and next story gate.
