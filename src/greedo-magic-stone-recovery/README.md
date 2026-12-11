# Greedo: Magic Stone battle graphic

- Starting from the [native Muspel-room checkpoint](../muspel-gate-recovery/README.md), use a Magic Stone in the Greedo fight without the Soul Doll Adapter. The stock Japanese sprite now reads **Magic up!**, keeping its gold palette, outline, animation, position, and two-line footprint.
- The edit changes only one 928-byte 4bpp tile span; it does not change item logic, collision, story flags or save code. The loader's repeated transparent tiles remain blank.
- Paired desktop mGBA controller replays showed Magic Stone ×1 before use and removed from the battle inventory after use. At native 240×160, the battle menu, item selection, resumed fight and spent item menu were pixel-identical. The bonus frame differed only in the rectangle `(18, 89)–(104, 136)`, right and bottom exclusive. The independently exported 64 KiB batteries matched byte for byte; this is an in-battle comparison, not a post-victory save verification.

![Magic Stone popup before and after at native pixels doubled](../../preview/greedo-magic-stone-recovery.png)

## Reproduction

1. On the [Muspel gate development build](../muspel-gate-recovery/README.md), run `python localize_magic_stone_art.py BEFORE.gba AFTER.gba` with Pillow and DejaVu Sans Bold. Input SHA-256 `1305a94c5cdb5c1996da0604b09afc2f67c292ee077266ded4f9adfae1e426bc`; output SHA-256 `0ab529fb7ae537193470e55431c61622ac74f7599ffa957e8318bb31af4d3b96`.
2. Run `magic-stone.txt` on both builds with the [mGBA controller runner](../agadia-rescue-checkpoint/interactive.py) and the project fixed UTC clock at epoch `1797111200`. Use the native Muspel-room battery for `@MUSPEL_BATTERY@`, SHA-256 `56df5715908561ccba3ec864ee41c5e27a086cdfd796598f0b00918e5614d7a4`. No emulator states are used. Compare the output images and battery exports as described above.

**Next step:** Clear Greedo and Muspel on the recovered route, then verify the reward and the Nezad story handoff. No ROMs, batteries or emulator states are included. The public patch is unchanged.
