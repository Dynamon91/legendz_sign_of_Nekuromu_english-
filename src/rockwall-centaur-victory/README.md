# Rockwall Centaur, the Proof of the Saga, and battle text

Played through Rockwall Cave and beat Centaur on desktop mGBA 0.10.5, without an adapter. In the successful native fight Ally received **36 XP** and reached level 3. The **Centaur Arrow**, explicitly identified as the Proof of the Saga, appeared in Key Items. The game then moved the party to the Lighthouse. On this disposable campaign, Shu was selected as mentor and the game was saved and cold-reopened at the Lighthouse.

## Localization fixes

- **Battle Items:** 59 existing compact English item names now carry over to the battle-only list. The code creates a separate display table and copies name pointers only; item descriptions, IDs, effects, amounts, and field inventory are unchanged. Matched real Wisp tests showed Spirit Dew and Antidote in English, identical Spirit Dew recovery and consumption, and a pixel-identical field list. The battle R/Help descriptions were not translated in this slice.
- **Battle messages:** 16 text records cover elemental follow-ups, support effects, and missed attacks. The existing name tokens on the two dynamic miss rows are intact. An Earth follow-up during a cold Cait Sith fight and a natural Wisp miss were verified at native 240×160. They still let the party return to the field and save. Longer wording can shift battle pacing with fixed-frame inputs, so these ticker replays are not presented as byte-identical save tests.
- **Odo:** his English portrait nameplate is now readable at the cave and the Lighthouse. No training mechanics or progression changed.

## Reproduce the lab

The prior temple-and-chests ROM SHA-256 is `51a8dbdd7181918c794c2ae68ce46fadaa698832f4ef727384f3647818c47c8f`. Run `localize_effect_tickers.py` on that exact base, yielding `d0ccba6c8b54b23b735921ecb9d2edcf3b3a4cbf74675332c345922c6eb68007`. Apply `localize_battle_items.build(...,verify_hash=False)` only to that checked ticker output. Its merged output is `f42dcd07b9970a55a3de1597a7ae7a5ee536c9269b7f822726ace15040768fd7`. Then run `localize_odo.py`, yielding `eb2e11e2c31a7138d40ebed7b30d2bd90be6ed90c7d7ace731620614b73f95a8`. The current public preview patch is unchanged.

Use the [telemetry harness](../first-auto-quest-from-reborn/telemetry.py), mGBA libretro core, UTC, and the fixed-RTC shim at epoch `1797111200`. Use a disposable copy of the exact native Rockwall entrance battery, recovered if necessary via the [temple replay](../marinova-temple-rockwall/README.md); the route starts at the entrance, not the separate opened-chest branch from the prior stage.

- `python replay_to_centaur.py TELEMETRY PRIOR_ROM ROCKWALL_BATTERY OUTPUT` follows a real controller-only route and uses two Spirit Dew in the field before Centaur.
- `python replay_centaur_victory.py TELEMETRY MERGED_ROM ROCKWALL_BATTERY CENTAUR_READY_STATE OUTPUT` matches the successful fight cadence, verifies the Proof, selects Shu in the test copy, and uses the native Save menu. The native Centaur run before/after the Odo-only correction produced identical 64 KiB saves, SHA-256 `036e290b6cec254a0276ea957a129e07801f2f6234a8538d43cc8e81483ae837`. For this exact test fixture, the untouched upper 64 KiB came from the immediately preceding cartridge battery. This is not a general save migration procedure.
- `replay_earth.py` reproduces the cold Cait Sith follow-up; 3468 is the clear Earth-effect frame. Use the existing [Wisp fixture](../coastal-banner-cleanup/replay_drop_fixture.sh), sampling frame 4490 at the miss on the observed baseline.
- `replay_battle_items.py` compares the battle menu, heal frame, and field list from the matched battle/field states.

[Actual mGBA screenshots](../../preview/centaur-proof-checkpoint.png). No ROMs, batteries, or emulator states are committed.

**Next milestone step:** Return to Mia with the Centaur Arrow and verify the route out of Marinova. Follow up on battle Help, item-use/recovery messages, Japanese stat-gain captions, and the separate Doll Polish loot name; these were not corrected by this batch.
