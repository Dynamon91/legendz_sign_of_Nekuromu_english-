# Undersea Path, Cure and Dragon’s Den recovery checkpoint

**4/10 project milestones verified.** No new public patch. No game ROM, native battery or emulator state is included.

## Verified in desktop mGBA 0.10.5

- Reopened Galeria, entered Undersea Path, traversed the ropes and reached the blue crystal without the adapter. The game taught **Cure**. Its native save reopened at the crystal and Cure was present in Talisdam → Skills → Skill List (sort by Element).
- Continued via north Galeria into **Dragon’s Den** (field menu: Fire Den), saved normally and reopened the actual native output in a fresh emulator process. Cure was still in the move list; both cold Skill List captures are pixel-identical. Cure’s battle healing effect and the Den boss remain untested.
- Removed the duplicate Japanese subtitle from both arrivals, leaving the stock English artwork unchanged. Undersea Path before/after differences are limited to (145,146)–(223,160), exclusive right/bottom. Dragon’s Den was inspected live on the cleaned build; a matched stock arrival was not replayed.
- The matched arrival replay diverged later in the cave because of encounter timing. Its actual save reopened at an earlier ledge without Cure; a second normal controller segment reached the crystal and learned Cure before exporting the verified battery. That intermediate branch is not presented as a completed Cure save.

## Reproduce

1. Run `python localize_undersea_recovery.py BASE.gba QA.gba` on the exact [Galeria route build](../golem-galeria-recovery/README.md) SHA-256 `963ff37b7a8a17947c0644a6494f967a49198e3aca97e5ada607feed85689ec6`. Output SHA-256 `c76259d147bd5fb1e68d6d3ddb417995a92f68c9005e1e508649ed38a1474328`.
2. Run `galeria-to-cure.txt` on QA with the exact native Galeria save SHA-256 `b900439a6cbad2bd6c883b8014216296cec796c429e009b20a159efd2f7d7c71`. The QA run produced the intermediate approach battery SHA-256 `3b5f8a5e9d805188f3168492d3f4f80830e465e7c479d60bf1910f98d6fc8a42`. Use that with `approach-to-cure.txt` to learn and save Cure. Verified Cure battery SHA-256 `0c74cf8c58972698fc87b382d309ebc1f37154e3628feab133539f1e56395560`.
3. Use `cure-cold.txt` for the crystal and move list, and `cure-to-den.txt` to continue from that exact Cure save to the Den. The Den output SHA-256 is `ced6c56cd214c90dd8c58f9693b116430586857776828a314b6e1f50443f52b4`, 65,536 bytes. Replay `cure-cold.txt` again with that Den battery in the placeholder to verify Cure there. All inputs are controller events in the [mGBA runner](../agadia-rescue-checkpoint/interactive.py), with fixed RTC epoch 1797111200 and TZ=UTC and no state reload.
4. [Native screenshot comparison](../../preview/undersea-cure-den-recovery.png). No Android or 128 KiB compatibility claims are made on this route-only build.

**Next milestone step:** Explore Fire Den, verify the chest rewards and put Cure to use in a native battle.
