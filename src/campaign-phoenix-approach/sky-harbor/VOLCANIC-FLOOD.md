# Learn Flood without the Soul Doll Adapter

[████░░░░░░] **4/10 project milestones verified.** This is a development checkpoint, not a patch release.

- ✅ Learned Flood from the native blue crystal beside the waterfall in the Volcanic Way cavern.
- ✅ Equipped Flood through Talisdam → Skills → Reorder. Press Select to sort by element, then pick Flood. Merely opening Equip shows the existing slots; it does not open the learned-move picker.
- ✅ Used the ordinary in-game Save. Flood was still equipped after a full close and a fresh SkyEmu Continue, with 288 Doll XP and no active Auto-Quest. The upper 64 KiB is byte-for-byte unchanged. No adapter, external save file, changed battle rules or save state.
- ✅ Backtracked from Gorgon to the same crystal on the later campaign and equipped Flood there, too. The new battery cold-loads with the original 288 Doll XP and the Miracle Shard from Gray Cave. No battles or story gates were replayed or skipped to transfer the move; it was learned on that save.
- ☐ Later Reborn persistence, Gorgon on the 128 KiB branch, campaign through credits, and phone QA remain open.

![Four unretouched native 240×160 captures: learn, equip, save, reopen](../../preview/volcanic-flood.png)

## Reproduction

SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development build `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`. Use a disposable copy of the battery in each process.

1. [Crystal and native Save](volcanic-learn-flood.sky) from the exact 131,072-byte Volcanic inner-cavern save `7f94d0706811be81b74efd9e7a1c17ce9421e26b69ed403b3ee78c3dd74bd927`. From cold (44,72), walk right toward the crystal. The fixed replay flees a native Dwarf encounter, nudges right to (149,72), faces the crystal, and acknowledges the native English “Flood! Added to my move list.” A late screenshot shows both lines fully rendered; the partial line seen while typing is not clipping.
2. [Fresh Continue](volcanic-flood-cold.sky) with the native output `a9e6c3c5cf13d70f1ebc27e9e8b0ee61833f001f134514abc26f721ce03c2a27`. Cold (149,72), 288 Doll XP, and the menu shows Flood in slot 1. The file remains byte-identical.
3. No ROM, battery, saved state or release BPS accompanies this checkpoint.

## Main campaign continuation

[Gorgon backtrack tape](gorgon-backtrack-flood.sky) starts from native Gorgon-approach battery `5457f288d17f5636415c089929696f37c92e155a4bcdd28b2d301cb8776316a8`. It descends Gray Cave, crosses the river near (380,264), enters Desert Path from Kalahari East, and returns via Kalahari West to the Volcanic Way cavern. Earlier story progress was retained in the same battery. The new native output is `fd214bdc04bfed791865aa713525ad3d476e7daa869b2a42b0528e8b224ce4a0`, 131,072 bytes. The [fresh Continue tape](gorgon-flood-cold.sky) checks (148,72), equipped Flood and the retained Miracle Shard alongside Fire Crystal, Stone Cure and Element Orb. It makes no writes; the upper bank is byte-for-byte identical to the earlier Gorgon backup. The native Skills screen still has Japanese heading and switching labels; this checkpoint is gameplay verification, not a graphics translation for that menu.

![Six native 240×160 captures from the continuing Gorgon campaign](../../preview/gorgon-flood-backtrack.png)


## Flood verified in battle

From the exact `fd214bdc…` battery, the [return-trip Wisp tape](gorgon-flood-wisp.sky) used Flood against the native Lv5 volcanic Wisp. Ally reached **Lv10** and earned one **Spirit Dew**. A separate Continue reopened at (171,88), with the original 288 Doll XP and a byte-for-byte unchanged upper bank. Native output: `1493f11ec8f3b4eed179ffa9653b26ce4fda966e9a7e1a0b6d281e8a9af04473`. This was a real battle on the continuing campaign, not the previously defeated Ancient City Wisp. Gorgon still remains ahead.

![Flood in combat, the reward, native Save, and Lv10 after restart](../../preview/volcanic-wisp-flood.png)

**Next milestone step:** Return to Gray Cave with Flood equipped, defeat Gorgon, and verify the Wind Pendant after a full restart.
