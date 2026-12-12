# Greedo rematch preparation: Mystic Vial

On the recovered adapter-free route, Ally returned from Kalahari East to Dwarf's Mine, cleared a Hellhound on the way, and crossed the rope rooms to the lower eastern chest. The chest awards one **Mystic Vial**. Its existing English pickup matches the inventory. Items Help identifies it as restoring **50% HP** to all equipped Legendz.

The native save cold-continued inside Dwarf's Mine with Ally at level 9 and the Vial still unused. The second complete controller replay produced an identical 64 KiB battery. No item or story values were changed. The earlier **Aroma Vial** remains a separate MP item. This checkpoint does not verify a Greedo or Muspel win.

![mGBA screenshots](../../preview/rematch-mystic-vial.png)

## Reproduction

1. Rebuild the [Ancient City rematch development ROM](../ancient-city-rematch-prep/README.md), SHA-256 `9783624a57e2a912c1e0f80c6c7dc9bd9622897101a66b5c54077838aaf75459`.
2. Run `mine-vial-route.txt` using [the mGBA controller runner](../agadia-rescue-checkpoint/interactive.py) at UTC epoch `1797111200`. Use the native level-9 battery from Ifrit for `@LEVEL9_BATTERY@`, SHA-256 `a107ef956c8b3e102406db9578541ad99a1f8a3fc28a065c12f7c3f9e92e59fe`.
3. Both independent controller replays produced a native export SHA-256 `70a2a9c04a8279be791d7ab4645644dd72c551dff44876b0fc4d61a8f6be5f34`. Use it in a fresh process for `vial-cold.txt` to see the mine position, level and item help. No emulator state is needed.

This checkpoint contains no ROMs or save files. The public patch has not changed.

**Next step:** Bring the Vial back to Ancient City and verify Greedo, Muspel, and the Nezad handoff.
