# Legendz project progress

**[████░░░░░░] 4/10 milestones verified**

This counts verified milestones, not the percentage of translation or gameplay completed.

[Release checklist: verified and still to do](RELEASE_CHECKLIST.md).

**Full release on hold until completion.** Development builds are for testing. Keep the existing public preview unchanged. Finish the open work and verify the integrated game before packaging a full patch.

- [x] ROM mapping and working patch workflow.
- [x] First summon and first battle without the physical Soul Doll Adapter in mGBA.
- [x] English title screen and artwork.
- [x] English naming screens and playable opening.
- [ ] Full campaign translation. Ending dialogue is translated; the full route still needs checking.
- [ ] All menus, battle text, items, moves, and system messages. All 210 named moves are translated; 188 additional battle-name entries and three battle cue graphics are translated.
- [ ] Side dialogue, Auto-Quest diary, remaining graphics, and credits.
- [ ] Full Soul Doll roster and unlock rules. Seven virtual profiles have been tested.
- [ ] Independent persistent Doll data across saves and verified Reset Doll. The Flash Lab is optional and experimental.
- [ ] Full New Game-to-ending playthrough without the adapter, including native progression, rewards, and save/continue.


### Campaign: Volcano’s chamber

- ✅ Reached Volcano through the upper lava route. Native saves cold-reopened at the approach and Delmaiden inn.
- ⬜ Phoenix is not yet defeated on this branch. The first loss returned to the inn normally; a free rest restored the party at no coin cost. Keep working through the native campaign to the ending.

### Fire Den: Clear Mind

- ✅ Used the right-hand rope to reach the chest and replaced the Japanese pickup caption with Clear Mind. The unchanged reward survived a cold Continue.
- **Next milestone step:** Locate the upper lava exit to Volcano’s chamber; verify HP Essence and Fire Crystal on this branch.

### Lakeside House, rentals, and the 64 KiB roadblock

- ✅ Reached and cold-reopened Lakeside House after crossing Woods and Rooth Area. Removed duplicate Japanese from both arrival banners.
- ✅ English rental list, confirmation and status tested with a free ticket; creature dialogue remains open.
- ✅ Fresh native Doll kept its authentic data through departure, reward, repeat reopen and the desktop disk-loader check. Legacy saves without Doll data still cannot reconstruct it. Phone frontend remains open.
- [Evidence and reproducible sources](src/rooth-soul-doll-recovery/README.md)


### Delmaiden, rentals, and RetroArch save safety

- ✅ Reached Raji and cold-reopened the manor. Cleaned the arrival banner and corrected the menu and Raji labels.
- ✅ Verified four rental dialogue pages and both free rentals.
- ✅ Reproduced stock desktop RetroArch save loss and verified an exact-ROM core fix on real 64 and 128 KiB copies. Phone compatibility remains open.
- [Evidence and source](src/delmaiden-retroarch-recovery/README.md)


### Golem’s Forest and Galeria

- ✅ Reached and cold-reopened Galeria on the native upper-right trail.
- ✅ Started the separate level-20 Golem encounter. The fight and kit recovery are not cleared.
- ✅ Cleaned two field banners, the Galeria menu spelling and the Forest battle subheading.
- [Evidence and source](src/golem-galeria-recovery/README.md)


### Undersea Path, Cure, and Dragon’s Den

- ✅ Learned Cure from the crystal and verified its Skill List entry after full restarts.
- ✅ Reached Dragon’s Den without the adapter and cold-continued inside.
- ✅ Cleaned both arrival banners while preserving the original English artwork.
- [Evidence and source](src/undersea-cure-den-recovery/README.md)


### Standalone saves, Fire Den, and rental dialogue

- ✅ Stock SkyEmu v4 backend passed ordinary 128 KiB save, ownership, second departure, reward, and reboot. Android app itself remains open.
- ✅ Verified Crit Stone in English and byte-identical pickup saves; verified Cure in battle.
- ✅ Verified Wisp and Ifrit rental nameplates and additional Ifrit dialogue.
- [Evidence and source](src/fire-den-standalone-recovery/README.md)


### Fire Den’s lower shelf

- ✅ Recovered Aroma Dew and Dew Vial; both survived a cold restart.
- ✅ Localized the Dew Vial pickup and cleaned the Volcano battle banner without changing the loot or encounter.
- ⬜ Phoenix and the other targeted chests remain open on the recovered route.
- [Evidence and source](src/fire-den-shelves-recovery/README.md)

## Open QA findings

[Auto-Quest QA findings](QA.md). The optional Flash Lab now finishes two consecutive Wind Lea quests after restart and retains their XP. Clearbay Search Tip also returns to the field. The standard build still lacks cold-return Doll persistence. All region banners, site cards, and result labels are localized. The reward card and 12 English diary openings use larger lettering. Triton’s Clearbay clue and the Guide’s follow-up have passed a 26-page legibility check. The Surf Tor monument and linked reports are now English. Capekeep’s bridge, the flower memorial, and the Vampire’s Pearl directions are also in English. The diving reports, Shoal tide directions and Spriggan’s Pearl quest dialogue are now English. The Pearl reward and loan now work in the tested Flash Lab route. Packing the borrowed Pearl through Bring an item? → Key Items → Emerald Pearl activates Surf Tor and opens Ruby Peaks. The first Heat Bay quest cleared, and Carbuncle’s tonic rescue opened Gold Pit. A successful mining reward and Timber delivery still needs end-to-end testing. Live travel to the later regions still needs checking.

## Verified checkpoints

| Checkpoint | Evidence |
| --- | --- |
| Nezad temple handoff and eastbound gate | Returned from Muspel’s room and heard Leila’s Dragon Kings clue. Without that conversation, the forest entrance stayed closed; after it, Celeqiurs Woods opened and cold-continued. Fixed the duplicate subtitle and matched the short location name. [Replays and captures](src/nezad-temple-woods/README.md). |
| Ancient City boss victories | Native wins over Greedo and Muspel with a level-23 Ally and no adapter. The Flame Card survived cold Continue, and the story pointed to Nezad. Localized the reward ticker and six elemental cues. [Replays and captures](src/muspel-victory-checkpoint/README.md). |
| Ancient City fire gate | The Wind Pendant put out the flames; cold Continue reopened the room beyond. Muspel’s field nameplate now reads in English. [Replays and captures](src/muspel-fire-gate/README.md). |
| Gray Cave Gorgon and Wind Pendant | A native level-16 battle without the adapter awarded a Fire Crystal and the Wind Pendant. Fixed the Stone Cure chest caption without changing the saved reward. [Replays and captures](src/gray-cave-wind-pendant/README.md). |
| Wisp victory and Gray Cave | Ally beat Wisp without the adapter, kept the Fire Crystal after restart, and reached Gray Cave on a continuous native route. Cleaned the Gray Cave banner and cold-continued with both rewards. [Replays and captures](src/wisp-gray-cave-checkpoint/README.md). |
| Ancient City arrival | Verified the continuous return from Wyvern’s arena through Kalahari East to Ancient City and cold Continue with Magic Stone. Corrected the arrival banner and reached the native Wisp encounter. The Wisp win and Nezad handoff remain open. [Replay and captures](src/ancient-city-arrival/README.md). |
| Wyvern victory and native reward | Ally advanced to level 10 through two Surf Tor expeditions, won the native fight, and retained one Magic Stone after a cold Continue. Fixed that ticker and two Wind Lea diary entries; both matched save comparisons passed. [Replays and captures](src/wyvern-victory-checkpoint/README.md). |
| Wyvern shift message and Wind Lea training | Localized the seven Shift Element messages and live-verified `Wind shift!` in Wyvern’s fight. The adapter-free Wind Lea round trip awarded 55 XP and a Magnifier; Ally reopened in the arena at level 7. [Replays and captures](src/wyvern-wind-shift-training/README.md). |
| Lower mine and Wyvern | Verified the lower doorway, deeper cavern, three summit ropes and Wyvern’s arena. Cold Continue reopened the arena without the adapter; dialogue, battle entry and defeat/return worked. Victory and reward remain open. [Route and captures](src/dwarf-mine-wyvern-checkpoint/README.md). |
| Aroma Dew and Ward Stone chests | Localized both pickup captions in Dwarf’s Mine. Both rewards survived cold Continue without an adapter; baseline and localized battery files matched byte-for-byte. [Matched replays and screenshots](src/dwarf-mine-chest-localization/README.md). |
| Mystic Vial chest in Dwarf’s Mine | Localized the pickup, retained the Vial after cold Continue, and checked that native item use heals Ally and consumes the Vial. The mine boss remains unverified. [Replays and screenshots](src/mystic-vial-checkpoint/README.md). |
| Kalahari East and Dwarf’s Mine | Crossed Desert Path and cold-continued inside the mine without the adapter. Learned Blow at the crystal and reopened that checkpoint. Cleaned both arrival banners. [Routes and screenshots](src/dwarf-mine-checkpoint/README.md). |
| Desert Path Element Orb and defeat text | Opened the ledge chest, retained one Element Orb after cold Continue, and translated the defeat ticker. Matched saves from the chest route were byte-identical. The cavern exit was verified in the later mine checkpoint. [Replays and screenshots](src/desert-cavern-checkpoint/README.md). |
| Dwarf victory and Desert Path | Healed Ally, beat the Dwarf, and verified the desert gate and cold Continue in the final development build. Cleaned three banners; Stone Cure and Power Stone matched the inventory. [Replays and screenshots](src/desert-path-checkpoint/README.md). |
| Nezad Village investigation | Reached the village, checked the Elder and the food theft, and triggered the fleeing Dwarf scene. Native Nezad Continue passed. Cleaned two battle headers, the village arrival, and the Elder's tag. [Tests and screenshot](src/nezad-investigation/README.md). |
| Eastern volcano and cavern Continue | Mia opened the route, Triton let the party through, and desktop mGBA cold-continued inside the cavern without an adapter. Removed the duplicate Japanese arrival subtitle. [Replay and screenshots](src/volcanic-path-checkpoint/README.md). |
| Agadia rescued, Chimera and the Fire Crystal | Cleared three Hellhounds and Chimera, verified 38 XP and the Fire Crystal, and cold-reopened at the Chief’s house. Corrected stat captions, the water header, and the Chief and loot labels. [Replays and screenshots](src/agadia-rescue-checkpoint/README.md). |
| Mia’s hand-in, the Agadia road and battle Help | Verified the closed and open road, reached and cold-reopened at Agadia, and localized battle item Help, healing captions, and Doll Polish. [Replays, screenshot, and next milestone](src/marinova-agadia-road/README.md). |
| Centaur, the Proof of the Saga and battle text | Defeated Centaur, verified the Centaur Arrow, and cold-reopened at the Lighthouse. Localized 59 battle item names, 16 battle messages, and Odo’s name. [Replay, screenshot, and next milestone](src/rockwall-centaur-victory/README.md). |
| Mia, Rockwall Cave and the Spirit Dew chest | Verified the temple assignment and cave entrance, corrected two arrival banners and Mia’s nameplate, and fixed the chest reward without changing the saved reward or battle display. [Replay, screenshot, and next milestone](src/marinova-temple-rockwall/README.md). |
| Leila and the Marinova ferry | Played from Seaside Path to Marinova Harbor. Verified Yes/No, cold-reopened the harbor save, and cleaned two arrival banners. [Replay, screenshot, and next milestone](src/marinova-ferry-checkpoint/README.md). |
| Seaside Path checkpoint and four coastal banners | Removed duplicate Japanese from Prairies, Cave, Seventh Shrine, and Seaside Path. Native Wisp encounter cleared; saved and cold-reopened at Seaside Path. Localized [Silver Stone and Antidote reward labels](src/coastal-banner-cleanup/BATTLE_DROPS.md); Antidote’s natural drop is not yet replayed. [Tests and next step](src/coastal-banner-cleanup/README.md). |
| Gold Pit, Middlesouth and wider identity checks | Five Gold Pit diary pages translated, attack tickers verified, fresh campaign saved/reopened in Middlesouth, and two wrong-Doll restores blocked. [Campaign/checkpoint tests](src/gold-pit-coast-checkpoint/README.md). |
| Gargoyle, native report portraits and older saves | Verified the seventh selectable Doll; added 44 Wind Lea diary records. One copy-only tool covers ten verified pairs across two earlier formats. [Reports](src/other-doll-reports/README.md) · [Saves](src/unified-old-doll-upgrade/README.md). |
| Parallel Wind Lea and roster fixes | Fixed entrance and wrong fallback portraits, localized 30 diary records, and separated Harpy/Mermaid saves. [Combined lab](src/wind-lea-parallel-qa/README.md). |
| Copy-only Reborn migration | Five exact campaign/Doll pairs tested; eleven unsafe or unsupported inputs refused. Upgraded Griffin retained its first Wind Lea reward after restarting. [Scope and tool](src/verified-reborn-migration/README.md). |
| Wind Lea showcase and diary | Griffin and Werewolf show their own animations in both desktop cores. Four diary entries are English; matched campaign and rewards were preserved. [QA](src/wind-lea-return-actor/README.md). |
| Griffin/Werewolf checkpoint binding | Reproduced a real old-key collision and bound checkpoints to saved species. Both desktop cores selected the right Doll; Werewolf passes 100 coins without spending them. [QA](src/roster-doll-ownership/README.md). |
| Skeleton ownership and localization | Exact Skeleton record selected over Hexadragon in two cores. A full desktop wind-quest cycle kept 55 XP and a Magnifier. Six pages localized. [Replay](src/skeleton-doll-cycle/README.md). |
| Retired Reborn storage reuse | Reborn reclaims verified Reset tombstones only, then boots and departs normally. [Results](src/reborn-retired-reclaim/README.md). |
| Guarded Reborn save | Full storage preserves the whole save; five SkyEmu cut points still load the previous campaign. Exact partial body can resume. [Results](src/reborn-save-guard/README.md). |
| Starter Doll persistence | Native Reborn now survives the first cold launch and Wind Lea reward in mGBA. SkyEmu Reborn, Reset and cross-core departure checked. [Results](src/starter-doll-persistence/README.md). |
| First Auto-Quest after Reborn | Found a missing starter Doll record on cold boot. Controlled native Wind Lea run kept 55 XP and Magnifier; four diary pages translated. [Results](src/first-auto-quest-from-reborn/README.md). |
| English Reset and fresh Reborn | Old campaign preserved by Reset; a new Hexadragon named Ally survived a cold Continue. English details and greeting checked. [Screenshots and replay](src/reset-reborn-english/README.md). |
| Legacy Doll migration lab | Two verified legacy saves retain exact Doll data and XP in SkyEmu and mGBA; Reset leaves campaign data untouched. [Results](src/legacy-doll-migration/README.md). |
| Blocked Doll save recovery | Clear warning and confirm/restart verified in SkyEmu and mGBA. Both loaded the previous campaign and preserved all save bytes. [Replay](src/doll-recovery-screen/README.md). |
| Timestamp-bound Doll lab | Delayed retry restored the new Doll in SkyEmu, and an exact interrupted stage resumed without changing the native save. [Replay](src/doll-bound-lab/README.md). |
| Write-ahead Doll lab | SkyEmu restored an updated Doll before native sync. Delayed retries and incomplete staging still block release. [Evidence](src/doll-write-ahead-lab/README.md). |
| Interrupted Doll storage QA | Nine fresh SkyEmu boots preserved the campaign. Closing before Doll commit still loses access to the updated Doll; Reset can be retried after a partial reset. [Evidence](src/doll-reuse-lab/INTERRUPTIONS.md). |
| SkyEmu full-storage retest | Reclaimed only the unreferenced sector, restored the exact Doll and 176 XP reward on a fresh process, and verified Reset confirm and cancel. [Replay and results](src/doll-reuse-lab/SKYEMU.md). |
| Automatic Doll reuse lab | Both storage sectors can be reused without Reset. Real native keys, unknown data and external reference fixtures were protected. The second sector restored the Doll after restarting. |
| New Game warnings and fresh Reborn | Localized 13 title pages. After a confirmed reset, a fresh Hexadragon named Ally hatched and continued after restarting. Fixed a false save warning in the lab. |
| Doll capacity lab | Reused a full sector of reset records; protected live or unfamiliar storage and showed a separate Doll-save warning. Campaign bytes matched controls in all seven mGBA cases. |
| Reset Doll lab | Both Cancel prompts preserved the battery; Confirm invalidated the old Doll without changing the campaign. Verified after a full restart in mGBA. |
| Post-return Doll lab | Retained the updated Doll through two idle restarts and a second Windhome quest. Campaign bytes beyond the experimental sector match. Reset and cleanup still block release. |
| Idle Doll ownership diagnosis | Reproduced the cold failure in mGBA. The authentic post-return Doll passes the same check in a controlled replay; the battery journal has only its earlier state. |
| Windhome Alternate Diary | Translated four tree and broken-altar diary passages. All four tips kept identical XP, loot and battery saves in paired cold mGBA replays. |
| Windhome Diary and Banner | Translated six Japanese diary entries and the Middlesouth arrival subtitle. Native mGBA playback produced identical rewards and battery saves. |
| Auto-Quest Text Cleanup | Restored the missing apostrophe and redrew the return greeting. Translated five ownership and 0 HP warning pages. The matched Windhome reward and battery save stayed the same. |
| SkyEmu Auto-Quest Round Trip | Departed, fully restarted and claimed a Magnifier and 90 XP in SkyEmu v4. A later cold start with no active quest exposed a Doll ownership blocker. |
| Legacy Save Migration | Verified SkyEmu v4 zero-fills raw 64 KiB imports. Backing up and padding the save restored quest writes in the matched mGBA trial; SkyEmu completed the stored quest after a cold launch. |
| Virtual Doll Save Warning | Shows a readable warning when the quest record cannot be saved. Both sector-reuse cases still wrote identical saves, and a cold mGBA return awarded the same 100 XP. |
| Virtual Doll safe-rollover preview | Verified automatic recycling of either fully stale sector, a cold return after each, and non-erasure when both sectors are referenced or the candidate is invalid. Phone tests and full campaign remain open. |
| Virtual Doll compatibility preview | Declared 128 KiB flash, verified legacy Continue and cold returns in the desktop mGBA core, and reproduced the 32-slot limit. Optional backup-only cleanup passed an active-quest test. Automatic rollover and phone testing remain open. |
| Ruby Crystal English Preview | Added 36 English Windhome pages and the Cloud Giant nameplate. Verified the first Ruby Crystal gift, repeat directions and the saved key item in mGBA. |
| Gold Pit Mining English Preview | Verified Carbuncle’s rescue and the Gold Pit unlock via Windhome. Added 10 mining pages and the Auto-Quest nameplate. Successful mining remains layout-only. |
| Surf Tor Packing English Hotfix | Traced the missing-Pearl result to the default No at the packing prompt. Packed the borrowed Pearl, activated Surf Tor, opened Ruby Peaks and cleared Heat Bay in mGBA. |
| Carbuncle and Gold Pit English Preview | Checked 23 newly translated rescue pages at native resolution. Reproduced the missing-Pearl branch at Surf Tor after a confirmed loan; activation remains blocked in the tested Flash Lab route. |
| Emerald Pearl and Anna English Preview | Verified Scylla’s defeat, the Pearl reward and Spriggan’s loan in mGBA. Translated 11 pages for Anna’s sighting and checked their native layouts. |
| Spriggan and Scylla English Preview | Translated 56 dialogue pages and two Auto-Quest nameplates. Reached Spriggan and played the Dark Sea encounter in mGBA; the Pearl win and loan remain layout-only. |
| Pearl Dialogue Text Hotfix | Proofread 18 pages at native resolution. Rechecked Deep Sea and flower-memorial returns against earlier saves; native rewards and progress matched. |
| Pearl Diving and Tides English Preview | Translated 29 diving, item and tide pages. Deep Sea no-find scene ran in mGBA; matching Deep Sea and Fiendkey saves stayed identical. Successful dives and tide branches remain layout-only. |
| Dirge Mt and Pearl Clues English Preview | Translated 46 pages; tested all three native flower offerings and the Vampire clue using a disposable map fixture. Matched saves preserved rewards and stats. |
| Capekeep Bridge English Preview | Translated 47 pages for the Yeti bridge, Timber and related reports. Verified the live no-Timber path and identical matched saves. |
| Surf Tor Monument English Preview | Translated 31 monument, Pearl and lake-report pages. Matched live no-Pearl returns kept the same XP and progression. |
| Clearbay Readability Hotfix | Re-lettered 26 dialogue pages with clearer spacing. Checked each at native resolution in mGBA, and verified the Clearbay save was unchanged. |
| Clearbay Clue English Preview | Localized 23 Triton/Guide pages and verified the Clearbay unlock and rewards in a matched cold-return run. |
| Auto-Quest Readability Hotfix | Enlarged results and English diary openings. Three matched cold-return tests produced identical battery saves, including level-up stats. |
| Auto-Quest Rewards Preview | Localized the results card and reused inventory item names. Verified both Wind Lea returns, Clearbay, and three layout-only cases. |
| Auto-Quest Playback Hotfix | Fixed two diary freezes. The Flash Lab completed two consecutive post-restart Wind Lea quests, saved 105 earned XP, and finished Clearbay Search Tip. |
| Auto-Quest Diary | Fixed the returning Doll’s diary heading. Reproduced the cold-return blockers; verified the new caption in the Flash Lab and checked Giant Crab frames for font regressions. |
| Auto-Quest Regions | Translated Ruby Peaks and Sky Island, completing all three region banners. Checked their native sprite layouts and palettes in mGBA display samples and confirmed the live Emerald Isles screen was unchanged. |
| Auto-Quest Map | Fixed all five labels from the audit, four map commands, and all 73 site names. Verified the Wind Lea and Clearbay cards in live mGBA gameplay and checked all titles in native display samples. |
| Field Locations | Localized all 87 names in the field Command menu. Reopened it on the live Middlesouth route and checked all label layouts in native mGBA display samples. No pixels changed outside the location row. |
| Inventory and Records | Completed the Sort graphic on both inventory tabs and removed leftover Japanese suffixes from six Records counters. Verified all three sort modes and the four Records tabs in mGBA. |
| Support Effects | Translated all 51 long battle Help entries including the no-effect message. Checked every entry in mGBA display fixtures and verified the normal battle Help screen was unchanged. |
| Support Help | Added 48 short Details Help descriptions, bringing the active set to 50. Rendered all 48 in mGBA display fixtures and verified the starter screens were unchanged. |
| Soul Doll Traits | Localized nine headings, 30 traits and resistances, 51 short support names, and two Help popups. Checked Command Hexa and Skeleton in mGBA; the first stat page was unchanged. |
| Reborn Training Bonus | Localized the animated Pod Training Bonus banner. Compared mGBA frames before, during, and after the overlay, and continued the adapter-free Skeleton hatch through nickname entry and sync. |
| Reborn Graphics Hotfix | Shortened the Guide nameplate to avoid writing into portrait tiles. Verified the stray letter was gone in both starter and Skeleton hatches, and the starter completed nickname entry and sync in mGBA. |
| Soul Doll Actions | Translated the permanent Discard confirmations and corrected the sync instruction. Verified a second adapter-free hatch, No at each step, and selective removal after three confirmations in a disposable mGBA session. |
| Doll List | Localized the list title, remaining Japanese name labels, Default and Level sorts, and the Equip Doll popup; verified all four sort modes and preserved existing English labels in mGBA. |
| Soul Doll Species | Added 189 width-checked English species headers. Verified the live starter header in mGBA and checked six more labels in display fixtures. |
| UI Readability Audit | Fixed Wisp and Giant Crab name spacing and redrew all four Skill List sort labels. Compared native-size mGBA frames and replayed the Giant Crab victory; 21 XP and Spirit Dew were unchanged. |
| Soul Doll Readability Hotfix | Redrew all five labels with solid white letters and dark outlines. Open, close, and reopen checks in mGBA found no changes outside the stat label area. |
| Soul Doll Details | Translated all five stat labels. Opened the screen through Talisdam in mGBA and confirmed the pixel changes were confined to the label rows. |
| Talisdam Menu | Translated Doll Care controls and all four Skill List sort labels. Opened Doll Care and cycled all four sort modes with Select in mGBA. |
| Reborn Names | Added 189 English creature-name entries to Reborn portraits. Verified the native starter hatch through naming and syncing in mGBA; six other nameplates were display-tested. |
| Reborn Naming Hotfix | Replaced the Japanese fresh-Doll nickname placeholder with editable Ally. Both default and edited names synced and appeared in dialogue in mGBA. Clock and Giant Crab regression frames were unchanged. |
| Giant Crab Display Hotfix | Fixed Help clipping and the encounter name spacing. Tested both Help panels and completed the fight through the island transition in mGBA. |
| Battle Cues | English field warning and both battle Help labels. R opened both Help panels and the natural Wisp encounter matched the previous build. |
| Battle Names | Natural Wisp encounter in mGBA, checking the entrance and HP nameplate. Six additional display-only name samples. Giant Crab regression check passed. |
| Battle Messages | 18 English battle messages; verified entrance, summon, failed escape, and resisted attack in mGBA. |
| Battle Commands | Five English commands selected with native controls; the sixth graphic was checked separately. |
| Lindblum fix | Corrected arrival matches the Japanese original pixel for pixel in mGBA. |
| Move Catalog | All 210 named move records translated. Combat record parameters unchanged. |

## Rooth Area and Lakeside House

- ✅ Crossed Celeqiurs Woods into Rooth Area and reached Lakeside House without the adapter in mGBA. Triton’s English dialogue and Lakeside House cold Continue passed; Ally was level 23 with 100 coins after restart.
- ✅ Removed two duplicate Japanese arrival labels, keeping the native English banner art. [Screenshots and replay](src/rooth-lakeside/README.md).
- ⬜ Battle-banner spacing is still open; see the Delmaiden checkpoint below for the handoff.

## Delmaiden Town

- ✅ Verified the native route through Rooth Area into Delmaiden, Raji’s quest request, and a cold Continue in the manor. The paired mGBA battery exports were identical.
- ✅ Cleaned the arrival banner and matched the field label to Delmaiden; translated Raji’s nameplate. [Screenshots and replay](src/delmaiden-raji/README.md).
- ⬜ Raji’s optional quest reward remains open; see the verified forest crossing below.

## Golem Forest and Galeria

- ✅ Verified the native, adapter-free forest route into Galeria and a cold Continue at the entrance. The optional Golem story encounter and battle started separately; the shaved-ice kit is not yet recovered.
- ✅ Removed two duplicate Japanese subtitles and matched Galeria’s field-menu spelling to the native banner. [Screenshots and replays](src/golem-galeria/README.md).

## Undersea Path and Dragon's Den

- ✅ Verified the adapter-free Undersea traversal, Cure crystal, northern Galeria exit, and cold Continue at Dragon's Den.
- ✅ Removed two duplicate Japanese subtitles; verified that both native English banners and surrounding art were unchanged. [Screenshots and replays](src/undersea-dragons-den/README.md).
- ⬜ Den boss and reward still need a native replay.

## Dragon’s Den lava passage

- ✅ Verified adapter-free traversal into the lower lava passage. Localized the HP Essence and Fire Crystal chest captions and checked both rewards in inventory after a cold Continue. Parent and modified save exports matched for each replay. [Screenshots and controller replays](src/dragons-den-chests/README.md).

## Volcano and the Trial of Fire

- ✅ Defeated Phoenix without the adapter. Volcano awarded the Fire Command Emblem and introduced V Drive; Dino directed the party to Delmaiden’s ferry. Cold Continue preserved the cleared trial and Ally’s level 24.
- ✅ Replaced the Japanese retaliation ticker with the existing English Counter caption. [Screenshots and controller replays](src/volcano-counter/README.md).
- ⬜ The ferry crossing and the additional Dragon King door Reborn branch remain open.

## Delmaiden ferry to Marinova

- ✅ Verified the full adapter-free walk back from Volcano’s chamber, both ferry choices, Dino’s temple handoff, and cold Continue in the Marinova market. [Screenshots and controller replays](src/delmaiden-ferry/README.md).

## Island Cave and Jogjaga Islands

- ✅ Verified Mia and Leila’s Wind Dragon King handoff, the native Island Cave passage, and adapter-free cold Continue on the Jogjaga shore.
- ✅ Cleaned both arrival subtitles, preserving the existing English. [Screenshots and controller replays](src/island-cave-jogjaga/README.md).

## Fisha Village and Small Shrine

- ✅ Verified the adapter-free walk from Jogjaga to Fisha, the Elder’s clue, and entry and cold Continue at Small Shrine.
- ✅ Aligned both English arrival titles with the script and removed duplicate Japanese subtitles. [Native screenshots and controller replays](src/fisha-small-shrine/README.md).

## Kraken and the Daraos crossing

- ✅ Defeated Kraken without the adapter and verified the Silver Stone drop, native save and cold Continue.
- ✅ Verified the Fisha ferry and a cold Continue in Daraos after the illness clue.
- ✅ Localized two shrine chest labels, two speaker nameplates and the Daraos arrival banner. [Native screenshots and controller replays](src/kraken-daraos/README.md).
- ✅ Both battle-caption issues were fixed and replayed from native battery data. [Evidence](src/mydous-entry/README.md).

## Daraos illness lead and Mydous entry

- ✅ Verified Mydous rejects entry without the pass. Met Shu at Riverside Hut, received the Entry Pass, and verified the guards let the party through. A fresh mGBA restart reopened inside Mydous.
- ✅ Cleaned three arrival screens and verified both battle-caption fixes at native size. [Screenshots and controller replays](src/mydous-entry/README.md).

## Mydous temple and the quarantine

- ✅ Verified Leila and Dino’s temple arrival and the illness investigation without the adapter.
- ✅ Verified the closed quarantine, Leila’s questioning, the General’s clearance and cold Continue outside town. Localized three Japanese nameplates. [Screenshots and controller replays](src/mydous-illness/README.md).

## Riverside Hut and the Twin Peaks pursuit

- ✅ Verified Shu’s bedside clue and followed Harpy from Mydous to Twin Peaks without the adapter.
- ✅ Preserved the English arrival title, removed the duplicate Japanese subtitle, and verified the already-English Spirit Dew chest.
- ✅ Verified climbing three ropes and cold Continue on the upper ridge. [Screenshots and controller replays](src/riverside-twin-peaks/README.md).

## Shiron and Harpy at Twin Peaks

- ✅ Verified the Harpy encounter starts without the adapter. V Drive cleared Shiron on the chart build and reached Harpy’s second phase.
- ✅ Verified defeat returns to Mydous and cold Continue works. Translated the element chart and V Drive announcement. [Screenshots and controller replays](src/shiron-harpy/README.md).
- ⬜ Harpy victory, the reward and the post-victory story handoff remain open.

## Depleted-move caption and build recovery

- Staged English text for both actor variants of the Japanese no-usable-move message. Both records passed byte-scope tests; 16 native mGBA opening frames matched the unmodified public preview. The battle scene itself still needs live proof. [Source and test notes](src/no-move-caption/README.md).
- The clean ROM and public preview were recovered. The exact late development build and upper-ridge battery are still needed to resume the Twin Peaks replay. The public preview is unchanged.

## No move: battle display and recovery replay

- Both names and the narrower English suffix were captured in a native mGBA renderer fixture. The real depleted-move trigger still needs a gameplay test. [Screenshots and test source](src/no-move-battle-qa/README.md).
- Rebuilt the adapter-free opening from power-on through Giant Crab to a native Middlesouth save. The unmodified preview and spacing candidate matched on the native save and cold Continue. The fitted caption also passed the continued opening segment. Twin Peaks is not yet recovered.

## Recovered Seaside Path route

- Crossed the shallows on the rebuilt campaign and cold-continued inside Seaside Path. Matched saves verified the clean English arrival banner does not change progress.
- Restored the English attack notice in a real Wisp battle. Both builds earned 16 XP and wrote identical saved games. The new checkpoint still does not verify the actual depleted-move trigger. [Replays and screenshots](src/seaside-recovery/README.md).

## Recovered Marinova ferry route

- Crossed the remaining Seaside Path rooms, reached Midden Village, and followed Feel and Leila's handoff. No stayed at the dock and Yes reached Marinova Harbor. The two boarding runs wrote identical native saves and the final build cold-continued at the harbor.
- Restored the existing English-only arrival banners on this recovered test build. [Replays and screenshots](src/marinova-recovery/README.md).

## Recovered Rockwall Cave route

- Verified Mia's temple audience and Proof of the Saga assignment, restored Mia's nameplate and the Rockwall arrival banner, and cold-continued inside the cave.
- Replayed a natural Undine fight and opened the Spirit Dew chest. The English field reward displayed correctly and the matched chest replays produced identical saves. The item stayed in inventory after restart. The recovery build can now be recreated with one checked command. [Source, screenshots and replays](src/rockwall-recovery/README.md).

## Recovered Centaur and Triton route

- Defeated Centaur without the adapter. The Centaur Arrow remained in Key Items as Proof of the Saga after a full Lighthouse restart.
- Mia accepted the Proof; Triton blocked the road beforehand and let the party through afterward. A native save just past Triton cold-continued. The battle Items list, Odo and Messenger received scoped English corrections. [Replays and screenshots](src/centaur-recovery/README.md).

## Recovered Agadia and Chimera

- Cold-continued at Agadia's entrance, defeated three Hellhounds and Chimera with ordinary controls, and cold-continued at the Chief's house on the final recovery build.
- Restored the Chief's English nameplate and battle item Help. A separate live Chimera replay verified the English Flame Card caption and reward persistence. Drops vary across runs. [Replays and screenshots](src/agadia-recovery/README.md).

## Recovered Volcanic Path route

- Returned from Agadia to Mia, verified the assignment and Triton's handoff, cleared Salamander, and cold-continued inside Volcanic Path. Reapplied the two-byte duplicate subtitle cleanup. [Replays and screenshots](src/volcano-recovery/README.md).

## Recovered Nezad investigation

- Crossed the remaining cavern, reached Nezad, heard the Elder's account, and verified the fleeing Dwarf sighting. The final save cold-continued beside the eastern house. Restored the English arrival, Elder nameplate, and Geyser subtitle cleanup.
- Checked the English Wind follow-up caption in a natural Harpy battle. [Replays and screenshots](src/nezad-recovery/README.md).

## Recovered Dwarf victory and Desert Path

- Defeated the Dwarf without the adapter, earned 28 XP, reached level 7 and cold-continued at Desert Path.
- Checked all four observed Dwarf drops and six restored English level-up labels at native resolution. Cleaned duplicate route and battle subtitles. [Replays and screenshots](src/desert-path-recovery/README.md).

## Recovered Desert Path cavern and Dwarf's Mine

- Defeated Humbaba without the adapter, earned 36 XP, picked up the Element Orb and crossed Kalahari East to Dwarf's Mine. Cold Continue preserved the mine location and Orb.
- Restored the English Orb label and cleaned duplicate arrival subtitles. [Replays and screenshots](src/desert-mine-recovery/README.md).

## Recovered Blow crystal and mine chests

- Learned Blow without the adapter and verified it in the move list after restarting mGBA.
- Restored the Aroma Dew and Mystic Vial chest captions. Both rewards persisted across restarts; paired checks confirmed the caption edits did not change the saves. [Replays and screenshots](src/mine-blow-recovery/README.md).

## Recovered Ward Stone and Wyvern approach

- Verified the Ward Stone's English caption and retention after restart. Followed the lower mine route to Wyvern and cold-continued inside the arena. The level-12 encounter starts without the adapter.
- Restored ten battle follow-up captions and verified Wyvern's Fire caption in a live fight. [Replays and screenshots](src/mine-ward-wyvern/README.md).

## Recovered Wyvern victory

- Defeated Wyvern with level-7 Ally using Earth Core, healing items, and Claw. Earned 44 XP and a Fire Crystal. The Dwarf agreed to return the food; the reward survived cold Continue and the exit to the tan cavern was verified.
- Restored Fire Crystal and Shift Element captions and the native defeat message. [Replays and screenshots](src/wyvern-victory-recovery/README.md).

## Recovered Ancient City arrival and fire scene

- Left the mine, crossed Kalahari East and cold-continued inside Ancient City with the Fire Crystal retained. The corrected arrival banner matches the map.
- Replayed the fire scene and started Wisp without the adapter. Removed duplicate Japanese from the Fortress and Lava battle banners. [Replays and screenshots](src/ancient-city-recovery/README.md).

## Recovered Wisp victory and Gray Cave

- Equipped Flood through native Skills, defeated level-12 Wisp without the adapter, earned a Magic Stone, and reached level 8. Wisp’s Wind Pendant clue leads to Gray Cave.
- Restored the new-move and Magic Stone tickers, translated the Reborn hint, and removed the duplicate Japanese Gray Cave subtitle. Native cold Continue retained the Magic Stone in Gray Cave. [Replays and screenshots](src/wisp-gray-cave-recovery/README.md).

## Recovered Gray Cave alcove and Gorgon

- Translated the Stone Cure chest notice, verified its cold inventory, and removed the duplicate Japanese Limestone Cave battle subtitle.
- Reached Gorgon from the lower path and started the native battle after a full restart. A separate Flood replay defeated Troll and retained its Stone Cure drop. Muspel’s flames still blocked the post-Wisp save without the Pendant. [Replays and screenshots](src/gray-cave-alcove-recovery/README.md).

## Recovered Gorgon victory

- Level-8 Ally defeated level-15 Gorgon with Flood, with no adapter or emulator state required. A fresh mGBA process reopened the cleared cave with Wind Pendant and the second Fire Crystal. [Replay and screenshots](src/gorgon-victory-recovery/README.md).

## Recovered Ancient City flame gate

- Returned from Gray Cave. The native gate still blocks entry without the Wind Pendant and opens with it. Cold Continue reopened Muspel’s room with the Pendant in Key Items.
- Localized Muspel’s field nameplate. Both positive route exports match the control and the native Greedo encounter starts. [Replay and screenshots](src/muspel-gate-recovery/README.md).

## Recovered Greedo battle: Magic Stone

- Localized the two-line Magic Stone boost artwork. The native item disappears after use; paired desktop mGBA controls showed matching surrounding frames and byte-identical campaign batteries. [Replay and screenshots](src/greedo-magic-stone-recovery/README.md).

## Recovered Ancient City rematch preparation

- Went back after Greedo’s defeat, won Salamand and Ifrit, and saved at level 9. Verified the Warp Stone pickup and use plus an English Aroma Vial reward after Ifrit. [Screenshots and replays](src/ancient-city-rematch-prep/README.md).

## Recovered HP recovery for Greedo

- Backtracked from Kalahari East into Dwarf’s Mine. The eastern chest supplied one Mystic Vial (50% HP), retained at level 9 on a fresh mGBA Continue. Independent controller replays produced identical batteries. [Screenshots and replays](src/rematch-mystic-vial/README.md).

## Recovered Greedo rematch roadblock

- Brought the Mystic Vial and Power Stone to Ancient City. The post-loss save cold-continues in the right room but Muspel is absent and the sigil does not restart the fight. The pre-loss control still works. Fixed the Power Stone chest label and cleaned the Mountain banner subtitle. [Evidence](src/greedo-rematch-roadblock/README.md).

## Greedo retry route and healing text

- Corrected the previous route diagnosis. The empty sigil is the outer room. Its northwestern passage leads to the second sigil room with Muspel, who still starts Greedo after a loss. Cold Continue preserved both supplies and the Mystic Vial healed Ally in battle. The recovery caption now reads “HP up!” [Evidence](src/greedo-retry-route/README.md).

## Recovered Greedo victory

- Level-9 Ally defeated level-14 Greedo with Flood in the native adapter-free rematch and reached level-16 Muspel. Localized the named item-use ticker and both Power Stone boost displays. [Screenshots and replays](src/greedo-clear-muspel/README.md).

## Recovered Muspel victory

- Level-9 Ally defeated both Ancient City bosses with Flood and a Mystic Vial, reached level 10, and kept the Fire Crystal after a full restart. A separate closing input earned a Flame Card. The English cutscene pointed to Leila in Nezad. [Screenshots and replays](src/muspel-victory-recovery/README.md).

## Recovered Nezad handoff and Celeqiurs Woods

- Returned to Leila and crossed the forest gate with the original story requirement intact. Cold Continue returned to Celeqiurs with level 10 and rewards. Fixed the temple nameplates, duplicate forest subtitle and menu spelling. Separate save QA confirms native 64 KiB restart but not Auto-Quest ownership. [Screenshots and replays](src/nezad-woods-recovery/README.md).

## Next milestone step

Find the upper lava route to Volcano’s chamber and verify the HP Essence and Fire Crystal pickups.

## Updating this tracker

Record verified development checkpoints and screenshot evidence even when no new patch is published. Keep partial checks under their open milestone. Only check off a top-level milestone when its full scope has passed; rebuild and publish the full patch after the release checklist passes.
