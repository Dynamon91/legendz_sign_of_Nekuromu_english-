# Fire Den: the lower shelf and Volcano battle banner

**4/10 project milestones verified.** Public patch unchanged. No game ROM, battery or saved state included.

- On a separate native route from the Den entrance, opened two lower-shelf chests: **Aroma Dew** and **Dew Vial**. Aroma Dew was already English and was not changed. The field-pickup display for Dew Vial now agrees with the existing English inventory.
- Matched controller runs on the prior and patched lookup yielded byte-identical actual 64 KiB saves, SHA-256 `e76cb724284a2fa529acf49d818b9073d46159ea0faafca777758057833624c7`. After a full restart the inventory still held Aroma Dew ×1 and Dew Vial ×1. This is a separate route from the prior Crit Stone checkpoint, not a combined inventory claim.
- Removed the duplicate Japanese text under the native English **Volcano** battle banner. A matched Salamand encounter at 240×160 changed only the duplicate subheading at (0,24)–(41,45), exclusive right/bottom. The English title, encounter and other pixels remained intact.
- This test did not reach Volcano’s chamber or Phoenix. HP Essence and Fire Crystal still need an actual pickup check on this recovery path.

## Reproduce

1. On the exact [Fire Den pickup build](../fire-den-standalone-recovery/README.md) SHA-256 `84ec3decaf356ec6f1d65d9137cbbb1740f72a312fc6200d2410934b29280735`, run `python localize_volcano_banner.py DEN.gba VOLCANO.gba`. Its output hash is `bf655ed5827162d59ca78846bd6058b8db9f91bfdbf4ecc896e4c5b9342d07d6`. Use `volcano-banner.txt` from the exact previous native Crit battery for the before/after comparison.
2. Run `python localize_dew_vial.py VOLCANO.gba DEW.gba`. Output SHA-256 `46728f0a25c998e5f22aca5773fdc7b7466ec2fc6e4ed09ed2eedded993ca756`. Use `den-shelf-approach.txt` on VOLCANO from the native Den entrance (SHA-256 `ced6c56cd214c90dd8c58f9693b116430586857776828a314b6e1f50443f52b4`). This adapted replay physically ends at the lower shelf, despite the old backup name `ante.sav`. Its output SHA-256 is `17a797ef72dfae46b83295024c1fb142f2db3651fe24dc2db8bb745d4cca2a8b`.
3. Replay `two-vials.txt` on VOLCANO and DEW independently from that same shelf save. Then use `vials-cold.txt` on the actual resulting native battery to check the inventory. All inputs are normal buttons in the [mGBA runner](../agadia-rescue-checkpoint/interactive.py), with fixed RTC epoch 1797111200 and TZ=UTC.

[Native screenshot comparison](../../preview/fire-den-shelves-recovery.png)

**Next milestone step:** Find the upper lava route to Volcano’s chamber and verify the HP Essence and Fire Crystal pickups.
