# The road from Marinova to Agadia

Started with the native Lighthouse battery and the Centaur Arrow. Before speaking to Mia, Triton still says the road is closed. Returning the Arrow to Mia unlocks the original emergency scene, after which Triton recognizes the temple's party. The same road then leads through native Salamander and water encounters to **Agadia Village**. Saved at the entry stairs and reopened in desktop mGBA 0.10.5, without an adapter. Agadia's in-town battles are not yet cleared.

## English changes

- The temple speaker who brings the warning is now labeled **Messenger**. The redundant Japanese subtitle is gone from the **Rigor Area** and **Agadia Village** arrival banners; the abbreviated English “Agadia Vill” now matches the complete village name in dialogue. A matched approach state showed the Agadia banner changes only in its top and bottom text strips. The field art and event logic did not change.
- **59 battle-item Help descriptions** are now English. 45 reuse the established compact English field descriptions and 14 are reflowed to fit the battle panel's two lines. Spirit Dew and Antidote were verified from a real battle. All 14 reflows were checked by display fixture. The battle list with Help closed, field list, and underlying item mechanics were unchanged.
- **Seven battle-item and recovery messages** were localized. Native item use and the Spirit Dew recovery were replayed: the actual 70 HP gain is clear of the caption and one item is consumed. The other localized variants (enemy use, MP, Shift E, cure, and revival) were checked statically, not played individually.
- **Doll Polish** now displays in the native Centaur loot reward. The display copy is selected only when the item and native battle reward script both match. This leaves the shared battle/field item table and the prior field-chest hook intact. Cold Rockwall Spirit Dew chest frames match pixel-for-pixel; the full matched native Centaur replay produced the same Proof and Lighthouse battery, SHA-256 `036e290b6cec254a0276ea957a129e07801f2f6234a8538d43cc8e81483ae837`.

## Rebuild and replay

Begin with the [Centaur and Lighthouse lab build](../rockwall-centaur-victory/README.md), SHA-256 `eb2e11e2c31a7138d40ebed7b30d2bd90be6ed90c7d7ace731620614b73f95a8`. Apply these guarded steps:

1. `localize_item_tickers.py` → `11720ca8528ff2ed11776375640d794f92e0bdaea383cb013eb96dcfe46b40f9`.
2. `localize_doll_polish_drop.py` → `925deeb31ba4c6c50741ed1ee087b848333b32be709b72991f98b8f62c1c535d`.
3. `localize_battle_item_help.build(src, Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'), verify_hash=False)` only on the checked step 2 build → `9f7bd80029239e4548513f0cbdc1a2bb8f16d609c05c1934ffe098f69fce1f00`.
4. `localize_agadia_arrivals.py` → `34dcc56aa2ef159092de13b35a51c9917337a03c882282cab29e198150598607`.

Use the existing [mGBA telemetry harness](../first-auto-quest-from-reborn/telemetry.py), fixed-RTC shim and native Lighthouse battery. Run `python replay_to_agadia.py TELEMETRY ROM LIGHTHOUSE_BATTERY RTC_SHIM OUTPUT`. Add `--before-mia` for the closed road. The expected final native 64 KiB Agadia save is `27eb994db66aec541bd78bf37c507e178c381bd5fb91e897348cd41703d03534`. The current test fixture reattaches the exact unchanged upper 64 KiB of the preceding battery only; it is not a general save migration procedure. The whole-route baseline and edited replays can diverge in timing during combat and are not byte-identical save tests.

`replay_wisp_item.py` captures the native Spirit Dew restore from the Middlesouth cold battery using RTC epoch 1797111200 UTC. `battle_help_replay.sh` uses the authentic Wisp and field menu state for the separate Help comparison. The Centaur victory replay remains in the previous checkpoint; capture frame 7765 for the Doll Polish name.

[Screenshots from mGBA](../../preview/agadia-road-checkpoint.png). No ROMs, batteries, or emulator states are committed. The public patch has not changed.

**Next milestone step:** Clear Agadia's in-town encounters and verify its boss and story reward. The water terrain's duplicate subtitle and remaining untranslated stat-gain text are still open.
