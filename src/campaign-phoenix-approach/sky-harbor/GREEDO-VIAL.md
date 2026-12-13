# Native Greedo rematch preparation: Lv11 and Mystic Vial

[████░░░░░░] **4/10 project milestones verified.** No release patch.

- Greedo's fight starts normally. Repeated Flood and a separate Earth Card trial did not produce a victory; the former Muspel-room backup remains intact.
- ✅ Took the continuing campaign through the ordinary defeat and return to Kalahari East, retaining the story and items. Beat Salamand, Hellhound and two mine Wisps through normal commands. Ally advanced to **Lv11**, and the game awarded a Flame Card and two Clear Minds.
- ✅ Reached the lower eastern Dwarf's Mine chest from its upper passage and picked up **Mystic Vial**. Its inventory description says it restores **50% HP to all equipped Legendz**.
- ✅ Saved in-game and verified a full restart at (132,144), Lv11, original 288 Doll XP and no active quest. The original upper 64 KiB is byte-for-byte unchanged. No adapter, imported save state, inventory edits, or new patch.

![Six native 240×160 captures](../../preview/greedo-vial-native.png)

## Reproduction

SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development build `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`. Use a disposable copy of each cartridge battery.

- [Supply replay](greedo-vial-supply.sky): begins from the cold Muspel-room native 128 KiB fixture `2c8311c7cb7f348c439a013655e920b80dd652217035987b5e72574b461f9669` and uses only normal controls to advance. Exploratory moves have been retained so the native encounters reproduce.
- [Cold Continue check](greedo-vial-cold.sky): begins from native output `07331d94861020ca38bcf8c534eba5d885eff9c582b5755c71ceb6c5f2ce1062` and checks Lv11 and the Vial. The file remains byte-identical.
- This backup contains documentation, screenshots, and controller inputs only.

## Additional recovery items

- ✅ Opened the nearby upper west chest for **Aroma Dew**, then defeated a mine Ifrit through native Flood and earned **Dew Vial**. Both items and the unused Mystic Vial survived cold Continue at (176,112), with Lv11 and the original 288 Doll XP.
- The Dew Vial's English Items help says it restores **60% HP to one Legendz**. The battle pickup line still shows a Japanese name for this drop; no text change is included here.
- [Complete stocked route](greedo-stocked-supply.sky) from the same original Muspel-room anchor includes both native saves. A [fresh Continue](greedo-stocked-cold.sky) checked the newer, unmodified 131,072-byte output: `85bbf6fdd821722b9127b3326046820c6973b2697dd3126c5bf0565303990010`. Upper bank unchanged again.

![Native unlock and the cold inventory](../../preview/greedo-stocked-native.png)

**Next milestone step:** Bring the improved loadout back to Muspel and win the two original boss encounters.
