# The mine route and Wyvern victory

[████░░░░░░] **4/10 project milestones verified.** This is a development checkpoint, not a patch release.

- ✅ Carried the existing 128 KiB campaign from the HP Essence room through the lower rope route to Wyvern. Picked up the Power Stone on the tan cavern's ledge.
- ✅ Defeated level-12 Wyvern with level-9 Ally. Used HP Essence, the native Power and Ward Stones, a Dew Vial and a Spirit Dew, then won with Claw. This run awarded **Silver Stone**, not the Fire Crystal seen in an older independent test. The Dwarf's post-battle scene played normally.
- ✅ Reopened the cleared arena in a fresh SkyEmu v4 process using the ordinary cartridge save. The upper bank was still byte-identical to the source battery, and the original virtual Soul Doll still showed 288 XP and no active quest. No adapter, edited stats, manual bank append, or loading an emulator state.
- ☐ Blow pickup on this continuous branch, remaining campaign through the credits, and phone QA. The native upper route to Wyvern doesn't require collecting Blow first.

![Native 240×160 captures](../../preview/wyvern-native-victory.png)

## Reproduction

Use the [Nezad development build](NEZAD-INVESTIGATION.md), exact ROM SHA-256 `2a9b4a725cfbf4f695c42fe7e8db98ae76ab514ea1fbf045d53f28da0482559a`, SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, and UTC epoch `1797113400`.

- [Mine and three ropes](essence-to-wyvern.sky): native HP Essence input `94f9e06d618180328422ea8fbb8de996a281aa4ab56bb135031cd3fa3e7e8063`; native arena output `3d2b6cfc64c86989157a98197b9ed203979e32a03ccb53e1292704e34aaa43f0` reopened at (0,0).
- [Wyvern victory](wyvern-victory.sky): native arena input above; post-victory output `93f5cdce310cd9b4699d55cd41d196d0ea00be2cfa3f4f74161ad4913384cc55`, 131,072 bytes. No ROMs, batteries or emulator states included.

**Next milestone step:** Leave the mine and verify the fire scene in Ancient City.
