# Marinova Temple, Rockwall Cave and the Spirit Dew chest

Continued from the real Marinova Harbor battery in desktop mGBA 0.10.5, without a toy, scripted warp, or edits to campaign flags. The game reaches the market, Marinova Temple, Mia's audience, and the request to find the Proof of the Saga. The next playable area, Rockwall Cave, was reached and saved normally. The Lighthouse was visited in a separate branch. The boss and the Proof reward are not yet verified.

## Localization corrections

* Mia's titleplate now reads **Mia** in the existing mixed-case name font. Her title remains in the dialogue.
* The Lighthouse no longer displays a second, Japanese heading. Rockwall Cave's banner now matches Mia's instructions instead of using the inconsistent “Rock Cave,” and the duplicate Japanese line is hidden. Existing map artwork and other text remain intact.
* A real Spirit Dew chest was displaying unrelated fragments in its reward line. The culprit was the shared item lookup: the field dialogue was receiving the custom **battle** glyph string. The narrowly scoped field-only lookup uses the original ROM script address held by the formatter, and routes only the three existing battle-localized items (Spirit Dew, Antidote, and Silver Stone) to normal story-font strings. All other calls fall back to the original routine. Item IDs, award rules, dialogue control codes, and the battle tables are unmodified. Spirit Dew is checked in a natural chest; the other two new field strings are not checked in natural chests.

`localize_temple.py` expects the Marinova ferry build SHA-256 `5a385e823bb1d874a75781ec67cf3712c8df291af7b4b03b9fa49f358bd65b78`. It outputs `2a878a45dd86fbf4ce94faea5e98c2067550f3fc4143d31dd416a1a26fee33d2`. Apply `localize_chest_rewards.py` to that exact output. The combined build SHA-256 is `51a8dbdd7181918c794c2ae68ce46fadaa698832f4ef727384f3647818c47c8f`. The public preview patch has not changed.

## Test evidence

Use the [existing telemetry harness](../first-auto-quest-from-reborn/telemetry.py), mGBA libretro core and fixed-RTC shim. Run `python replay_temple.py TELEMETRY ROM HARBOR_BATTERY RTC_SHIM OUT` to play from the cold harbor battery to the Rockwall entrance. Pass `--lighthouse` to replay the side route instead. The Rockwall and Lighthouse nameplates and Mia's audience were checked at native 240×160. The Lighthouse diff was restricted to the Japanese subtitle; Mia's template retains the first dialogue box and portrait unchanged. The separate continuous runs with and without the arrival-banner change can diverge in timing; they are not used to assert identical saves for the banner edit.

For the chest regression, the test state is captured after walking to the chest at the left end of the entry shelf, standing a step north of the chest beside the large rock. Run `python replay_chest_regression.py TELEMETRY ROM PRE_CHEST_STATE OUT` with the fixed RTC set to `1797111200`. It opens the native chest, checks Inventory, and uses the native Save menu. Beginning with 1 Spirit Dew, each run ended with 2. Comparing the temple build before and after the chest fix produced identical 64 KiB saves, SHA-256 `714bd09fd7cfb3467cdc67b79af05dd4c8d31a83f60c0670d090cf107265b759`. Both versions still show “Found: Spirit Dew” in a natural Wisp battle. All 53 paired battle samples (including the reward) match pixel-for-pixel, and the native battle battery output matches. Use the existing [battle fixture](../coastal-banner-cleanup/replay_drop_fixture.sh), adding a sample at frame 5650 to see this reward on the latest build.

The post-chest save was also cold-continued at Rockwall Cave. For this exact test fixture, the untouched upper 64 KiB came from the immediately preceding campaign battery; this is not a general save migration procedure. No batteries, emulator states, or ROM images are committed.

[Screenshots from mGBA](../../preview/rockwall-temple-checkpoint.png).

**Next milestone step:** Reach the Rockwall boss and verify the Proof of the Saga route and early battle-item text. A separate exploration fight exposed untranslated labels in the battle-only Items menu; the field inventory is already English.
