# Legendz release checklist

**[████░░░░░░] 4/10 milestones verified**

✅ means the whole listed milestone has passed. ⬜ means the milestone
is still open, even when individual parts work in the lab. This bar is
not the percentage of Japanese text translated.

## Full release gate

Finish the game first. Keep the current public preview unchanged while translation, virtual Doll support, and compatibility are still being verified. Once the remaining project work is complete, test the integrated build from New Game through the credits without an adapter. Then build one clean-ROM BPS package and retest that package before publishing it. Keep progress and test screenshots current without counting a partial checkpoint as a finished milestone.

## Verified milestones

- ✅ **ROM mapping and patch workflow.** Build from the clean Japanese BLVJ revision 0 cartridge dump and verify the patch.
- ✅ **First summon and battle without a physical Soul Doll.** The opening Hexadragon summon and Giant Crab fight work in desktop mGBA.
- ✅ **English title screen and artwork.** Title and prompt render in the live game.
- ✅ **English naming and playable opening.** Mixed case, digits and punctuation work within the native name limit.

### Fire Den: Clear Mind

- ✅ Used the right-hand rope to reach the chest and replaced the Japanese pickup caption with Clear Mind. The unchanged reward survived a cold Continue.
- **Next milestone step:** Locate the upper lava exit to Volcano’s chamber; verify HP Essence and Fire Crystal on this branch.

## Still to do

- ⬜ **Main campaign translation and review.** Play every chapter through the ending, checking dialogue, gates, names and line fit in the game. Ending dialogue is already translated; that is not a full-route verification.
- ⬜ **Gameplay text and menus.** Check remaining menu, item, skill, card, effect, battle and system text for untranslated Japanese, clipped lines and text that's too small to read.
- ⬜ **Optional text, graphics and credits.** Finish side dialogue, alternate Auto-Quest diary branches, remaining graphic labels and staff-name romanization.
- ⬜ **Full virtual Doll roster and unlocks.** Verify every intended species and form, native story requirements, coin thresholds without coin deductions, and that each Doll keeps its own data.
- ⬜ **Save, reset and compatibility.** Complete independent campaign/slot tests, same-nickname interrupted retries and supported legacy migration; test cold saves and Reset on mobile and check real hardware separately.
- ⬜ **Release candidate.** Complete a full, adapter-free New Game-to-credits playthrough, then rebuild and retest a clean-ROM BPS package. Do not bundle the ROM or private saves.

## Verified work inside open milestones

- ✅ **Nezad and Celeqiurs Woods:** the temple conversation opens the native eastbound gate. The no-handoff replay remains blocked, and cold Continue reopens the woods after the handoff.

- ✅ **Ancient City boss fights:** Greedo and Muspel defeated without the adapter; one Flame Card retained on cold Continue. The next Nezad temple handoff and eastbound gate are verified separately.

- ✅ **Ancient City fire gate:** verified the native gate blocks entry without the Wind Pendant, opens with it, and stays open on a cold Continue. Muspel’s field nameplate is now English.

- ✅ **Gray Cave and Wind Pendant:** Gorgon defeated on native controls without the adapter; the Stone Cure chest caption is readable and the matched saves are unchanged by the text fix. The fire gate was tested separately.

- ✅ **Hexadragon and Skeleton:** desktop mGBA saved their own native Doll data and restored it on a cold boot. Both completed a Wind Lea cycle without a physical adapter.
- ✅ **Skeleton reward:** 55 XP and a Magnifier in the tested run, retained across another restart without a duplicate reward.
- ✅ **Doll separation:** with Skeleton and Hexadragon records in the same test battery, cold Skeleton campaigns restored their exact record, not Hexadragon's, in mGBA and SkyEmu.
- ✅ **Skeleton text:** two nickname pages and the four tested Wind Lea boss/ending diary pages are now English in the lab.
- ✅ **Griffin and Werewolf:** native Reborn, cold ownership in two desktop cores, and an mGBA reward cycle each. Werewolf's 100-coin threshold was tested without spending coins.
- ✅ **Griffin/Werewolf nickname responses:** four more English pages.
- ✅ **Post-reward showcase:** Griffin and Werewolf now show their own sprites after Wind Lea in both desktop cores. Matched campaign and earned rewards were preserved.
- ✅ **Wind Lea diary:** four Griffin and Werewolf victory/return entries now render in English.
- ✅ **Wind Lea entrance and dialogue:** correct entrance actors for Griffin and Werewolf; mismatched fallback portraits removed. Thirty additional diary records passed native control and line-fit checks.
- ✅ **Harpy and Mermaid ownership:** shared-class collision fixed; tested coin thresholds, two desktop cold opens, and mGBA rewards.
- ✅ **Seven selectable virtual-Doll profiles:** Gargoyle joined the six prior checks, including the 300-coin boundary, eligibility control and cold reward retention.
- ✅ **Wind Lea reports for Harpy, Mermaid and Gargoyle:** 44 diary records through 52 references, and the correct arrival portraits for all seven tested profiles.
- ✅ **Middlesouth opening checkpoint:** fresh native Reborn, opening and field Save/Continue tested without the adapter.
- ✅ **Attack tickers and Gold Pit failure:** native desktop replay checked English display and unchanged current rewards.
- ✅ **Marinova and Agadia campaign checkpoints:** full native ferry choice, Mia’s temple audience, Centaur and the Proof of the Saga, and the closed/open road to Agadia. The native Agadia entrance save cold-reopens in desktop mGBA. Then cleared Agadia’s three Hellhounds and Chimera, verified 38 XP and the Fire Crystal, and cold-reopened the Chief’s-house save. Mia authorized the eastern route, Triton opened it, and the native cavern save cold-reopened without the adapter. [Volcanic Path replay and screenshots](src/volcanic-path-checkpoint/README.md). The Nezad investigation, fleeing Dwarf scene and cold Continue are also verified in desktop mGBA. [Checkpoint and test boundaries](src/nezad-investigation/README.md). The Dwarf battle now has a verified native route into Desert Path and a cold Continue there. [Replay and screenshots](src/desert-path-checkpoint/README.md). The Element Orb chest and the Humbaba defeat/return branch are verified in mGBA. [Matched captures and native save check](src/desert-cavern-checkpoint/README.md). Kalahari East and the Dwarf’s Mine entrance are verified, and Continue at the Blow crystal works on the localized build. [Mine routes and captures](src/dwarf-mine-checkpoint/README.md). The Mystic Vial chest, native Continue and heal/consumption were also checked. Lower mine traversal and the native Wyvern boss introduction, battle entry and defeat/return were checked. Wyvern victory and the Magic Stone reward are verified; the cleared arena cold-continued without the adapter. Ancient City access, its corrected banner, and cold Continue with Magic Stone are verified. The native Wisp fight, Fire Crystal reward, and onward Gray Cave access are verified without the adapter. The Wind Pendant, extinguishing the fire, and the village handoff remain open. [Gray Cave and Wisp replays](src/wisp-gray-cave-checkpoint/README.md). [Ancient City route](src/ancient-city-arrival/README.md). [Victory route and matched saves](src/wyvern-victory-checkpoint/README.md). [Wyvern checkpoint](src/dwarf-mine-wyvern-checkpoint/README.md). Wind shift was translated and live-checked, and a native arena Auto-Quest raised Ally to level 7 without the adapter. [Training and localization checks](src/wyvern-wind-shift-training/README.md). [Vial checkpoint](src/mystic-vial-checkpoint/README.md). Aroma Dew and Ward Stone pickups now use the English inventory names; both rewards survived cold Continue with matched battery outputs. [Chest replays and screenshots](src/dwarf-mine-chest-localization/README.md).
- ✅ **Battle item Help and rewards:** 59 regular Help descriptions localized, with native Spirit Dew and Antidote display checks. The native Spirit Dew healing amount and Centaur’s Doll Polish reward were verified. Not all battle text or recovery variants have passed native checks.
- ✅ **Wider identity guard:** both reproduced class-4/class-7 wrong-Doll restores now refuse while seven verified profiles still load.
- ⬜ **Other regions, randomized report branches and creature forms:** still need individual native checks.
- ✅ **Known earlier saves:** ten pairs supported by one copy-only upgrader across older first-slot and settled quest formats. Ambiguous, damaged and unsupported inputs refuse safely.
- ⬜ **Other older saves:** migration still needs independently verifiable ownership evidence.
- ✅ **Protection cases:** confirmed Reset can retire Doll records without changing the campaign in tested fixtures; full storage, interrupted writes, and retired-only reclaim are covered by desktop lab tests.

- ✅ **Rooth Area and Lakeside House:** verified the adapter-free woodland crossing, cleaned both arrival banners, and cold-continued at the Lakeside House. [Evidence](src/rooth-lakeside/README.md).
- ✅ **Delmaiden and Raji:** the adapter-free town arrival, Raji’s full initial request and cold Continue at the manor passed. The English nameplate and paired native save outputs were checked. [Evidence](src/delmaiden-raji/README.md).
- ✅ **Golem Forest and Galeria:** verified the adapter-free through-route, separate optional Golem battle entry, two cleaned banners, and Galeria cold Continue. [Evidence](src/golem-galeria/README.md).
- ⬜ **Golem Forest side quest:** recover Raji’s kit and verify the reward.

- ✅ **Undersea Path and Dragon's Den:** native traversal, Cure crystal, Den cold Continue, and both banner cleanups verified. [Evidence](src/undersea-dragons-den/README.md).
- ✅ **Dragon's Den boss:** Phoenix victory, award scene, Dino’s ferry handoff, and cold clearance verified. [Evidence](src/volcano-counter/README.md).
- ✅ **Delmaiden ferry:** No and Yes verified, with cold Continue in Marinova. [Evidence](src/delmaiden-ferry/README.md).
- ✅ **Island Cave and Jogjaga Islands:** temple handoff, native cave passage, both banner cleanups, and cold Continue verified. [Evidence](src/island-cave-jogjaga/README.md).
- ✅ **Fisha Village and Small Shrine:** Elder clue, adapter-free entry, English banners, and cold Continue verified. [Evidence](src/fisha-small-shrine/README.md).
- ✅ **Kraken and Daraos:** toy-free victory, Silver Stone drop, native ferry crossing, matching QA exports and cold Continue in Daraos. [Evidence](src/kraken-daraos/README.md).
- ✅ **Mydous Entry Pass:** no-pass refusal, Riverside Hut handoff, positive gate and cold Continue inside town verified. Three arrival titles and both battle-caption fixes were checked. [Evidence](src/mydous-entry/README.md).
- ✅ **Mydous illness and quarantine:** temple handoff, the General’s clearance and cold Continue outside town verified. Three nameplates passed native-size checks. [Evidence](src/mydous-illness/README.md).
- ✅ **Riverside Hut and Twin Peaks:** Shu’s clue, Harpy pursuit, clean arrival banner, Spirit Dew persistence and upper-ridge cold Continue verified. [Evidence](src/riverside-twin-peaks/README.md).
- ✅ **Twin Peaks encounter and retry:** Harpy summons Shiron without the adapter; defeat cold-continues in Mydous. The element chart and V Drive caption are in English. [Evidence](src/shiron-harpy/README.md).
- ⬜ **Depleted-move caption:** both native actor variants captured in a separate renderer test; genuine depleted-move trigger and late-build integration remain open. [Test notes and screenshots](src/no-move-battle-qa/README.md).
- ✅ **Recovered Seaside Path:** verified the native shallows route, clean arrival, matched saves, and Wisp's 16 XP with the restored English attack notice. [Evidence](src/seaside-recovery/README.md).
- ✅ **Recovered Marinova ferry:** cleared the cave route, tested both ferry choices, restored two arrival banners and cold-continued at Marinova Harbor. [Evidence](src/marinova-recovery/README.md).
- ✅ **Recovered Rockwall Cave:** verified Mia's audience, adapter-free cave entry, the English Spirit Dew chest, and cold Continue. [Evidence](src/rockwall-recovery/README.md).
- ✅ **Recovered Centaur and Triton's gate:** Centaur victory, the Proof after restart, Mia's hand-in, closed/open gate, and a cold road save passed. Agadia Village arrival remains open. [Evidence](src/centaur-recovery/README.md).
- ✅ **Recovered Agadia and Chimera:** verified three Hellhounds, Chimera, the Chief's clue and cold Continue. Restored battle Help and verified the Flame Card ticker in a separate encounter replay. [Evidence](src/agadia-recovery/README.md).
- ✅ **Recovered Volcanic Path:** verified Mia's assignment, Triton's handoff, Salamander, the English-only arrival, and native cold Continue inside the cavern. [Evidence](src/volcano-recovery/README.md).
- ✅ **Recovered Nezad:** cave crossing, English arrival and Elder nameplate, fleeing Dwarf sighting, and native cold Continue verified. Wind follow-up was checked in a separate live encounter. [Evidence](src/nezad-recovery/README.md).
- ✅ **Recovered Dwarf victory and Desert Path:** adapter-free victory, four English reward captions, six readable level-up labels, and native cold Continue verified. [Evidence](src/desert-path-recovery/README.md).
- ✅ **Recovered Desert Path cavern and Dwarf's Mine:** adapter-free Humbaba victory, readable Orb pickup, English arrival captions, and cold Continue verified. [Evidence](src/desert-mine-recovery/README.md).
- ✅ **Recovered Blow crystal and mine chests:** Blow, Aroma Dew, and Mystic Vial survived cold Continue; both pickups and the Vial use test passed. [Evidence](src/mine-blow-recovery/README.md).
- ✅ **Recovered Ward Stone and Wyvern approach:** English Ward Stone pickup and cold inventory, lower route, arena restart, and native fight start verified. [Evidence](src/mine-ward-wyvern/README.md).
- ✅ **Recovered Wyvern victory:** cleared without the adapter, earned 44 XP and a Fire Crystal, verified cold inventory and the return to the tan cavern. [Evidence](src/wyvern-victory-recovery/README.md).
- ✅ **Recovered Ancient City:** matched arrival and cold Continue, retained Fire Crystal, fire scene and native Wisp encounter verified. [Evidence](src/ancient-city-recovery/README.md).
- ✅ **Recovered Wisp and Gray Cave:** Flood loadout, adapter-free win, English victory captions and Reborn hint, Wind Pendant clue, clean cave arrival, and native cold Continue verified. [Evidence](src/wisp-gray-cave-recovery/README.md).
- ✅ **Recovered Gray Cave alcove:** native chest pickup, clean battle banner, Troll victory, Gorgon encounter, and flame gate without the Pendant verified. [Evidence](src/gray-cave-alcove-recovery/README.md).
- ✅ **Recovered Gorgon victory:** adapter-free Flood win, Fire Crystal drop, Wind Pendant, and native cold Continue verified. [Evidence](src/gorgon-victory-recovery/README.md).
- ✅ **Recovered Ancient City flame gate:** no-Pendant refusal, native Pendant crossing, cold Continue, English Muspel nameplate, and Greedo encounter start verified. [Evidence](src/muspel-gate-recovery/README.md).
- ✅ **Magic Stone battle graphic:** English boost popup and item consumption verified in native desktop mGBA replays. [Evidence](src/greedo-magic-stone-recovery/README.md).
- ✅ **Ancient City recovery and training:** Warp Stone caption and use, Salamand and Ifrit wins, English Aroma Vial reward, and cold Continue at level 9. [Evidence](src/ancient-city-rematch-prep/README.md).
- ✅ **Mystic Vial for the rematch:** adapter-free return to the mine, native HP item pickup and cold Continue verified. [Evidence](src/rematch-mystic-vial/README.md).
- ✅ **Ancient City return with rematch supplies:** Mystic Vial and Power Stone verified after restart; Power Stone pickup and Mountain banner localized. [Evidence](src/greedo-rematch-roadblock/README.md).
- ✅ **Greedo retry and HP recovery:** The second sigil room remains accessible after defeat. Muspel restarts Greedo. Cold Continue and the localized Mystic Vial recovery passed. [Evidence](src/greedo-retry-route/README.md).
- ✅ **Greedo victory and Muspel start:** adapter-free, continuous controller-only replay. Battle item-use text and Power Stone displays verified separately. [Evidence](src/greedo-clear-muspel/README.md).
- ✅ **Muspel victory and Nezad lead:** Completed both boss phases, checked both observed drops, and cold-continued with the main reward. [Evidence](src/muspel-victory-recovery/README.md).
- ✅ **Nezad temple and forest gate:** Leila handoff, blocked route without Leila, localized forest arrival and cold Continue verified. [Evidence](src/nezad-woods-recovery/README.md).
- ✅ **Recovered route:** Crossed Celeqiurs Woods to Rooth Area and Lakeside House. Fresh Soul Doll ownership is verified separately; the old checkpoint has no recoverable Doll record.
- ⬜ **Next campaign route:** restore the exact late development build and native Twin Peaks battery, clear both phases, verify the reward and confirm the post-victory return.

- ✅ **Dragon’s Den chests:** English HP Essence and Fire Crystal captions, cold inventory checks, and matched save exports. [Evidence](src/dragons-den-chests/README.md).

See [progress and the next step](PROGRESS.md) and [QA results](QA.md).
This lab does not replace the current public preview.

### Current development checkpoint

- ✅ Reopened the lower-shelf save with Aroma Dew and Dew Vial.
- ✅ Verified the English Dew Vial caption and the clean Volcano battle heading.
- ⬜ Volcano’s chamber/Phoenix, HP Essence and Fire Crystal pickups, Android app testing and the remaining project checks are open.

**Next milestone step:** Find the upper lava route to Volcano’s chamber and verify the HP Essence and Fire Crystal pickups.
