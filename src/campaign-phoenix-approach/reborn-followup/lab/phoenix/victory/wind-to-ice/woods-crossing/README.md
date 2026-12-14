# Through the eastern woods and across the western creek

The continuous Wind Command battery crossed the snowy descent and eastern woods without changing campaign flags. Along the way it collected native [Spirit Dew](woods-loot2.png) and a [Silver Stone](woods3-treasure.png). The correct forest exit emerged in the [overworld](woods3-world.png) at (392,96). The western creek is not crossable at the waterfall or coastal mouth; the [dry break between two bends](backwest6.png) reaches the west bank at (204,296). Walking south from there makes the [village marker](village-approach2.png) visible, and Left from (284,416) enters the [village gate](village-arrive3.png) at (272,240).

`wind-to-village-approach.sky` is a whole ordinary-controller tape from the exact Wind Command battery on the pinned campaign ROM and UTC epoch 1797122400. It is intentionally exploratory rather than optimized. It skips capturing most intermediate pictures and stops at the documented gate; no emulator state, ROM, or battery is required beyond the usual campaign input. The first attempted save at the immediate gate did not engage. Do not attempt to export it without an in-game confirmation. Move into the village, verify its name, and Save there.

**Next milestone step:** Verify a cold village save, speak to the northwest house NPC and the southwest visitor, and follow the lake cave route.

## Ishikusq and the Lake Madakal request verified
An independent run of the controller tape matched the route and entered the native village **Ishikusq**. Once inside, moving UpLeft100 opened the normal menu and [Save](village-save-confirmed.png) worked. The [arrival cold save](ishikusq-cold-menu.png), SHA-256 `42ba7d154b8ca7ade5dd63fc365136ca7e193ee0de8bb12460d922f5bbd12b3b`, reopened at (220,192).

The party then spoke to the [northwest elder](ish-npc1.png), met the [boy near the southwest stalls](ish-sw3.png), and returned to the elder automatically during the conversation. The elder named [Lake Madakal](ish-boy-14.png) and [asked the party to deal with the Legendz there](ish-lake-15.png). The ordinary result [cold-continued in the elder's house](lake-cold.png) at (8,96); full 128 KiB result `d9968dd5307ad077bb111c77dbf3426c4ccc05b243f749a444ea73a1dcb596a8` was unchanged. Upper bank and Soul Doll identity are identical to the Wind Command battery, level 24, no active Auto-Quest. The lake fight is still open.

Use `wind-to-ishikusq-lake-request.sky` as the complete native controller replay from Wind Command; use `ishikusq-cold.sky` and `lake-cold.sky` for the two cold checks. No ROM, battery, state, or release patch updates.

**Next milestone step:** Leave the village for Lake Madakal, clear the original lake encounter, and report back before continuing east to Halhadai.
