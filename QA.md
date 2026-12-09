# Localization audit

Initial build audited: **Field Locations English Preview**. The five
findings below are resolved in **Auto-Quest Map English Preview**.

## Auto-Quest: region banner and location card

**Reproduced in mGBA:** On the Middlesouth route after the first Giant Crab
battle, open the field Command menu, choose **Auto-Quest**, proceed through
the connection and sync prompts, and advance to the first location's card.
The guide's instructions are English, but five labels remain Japanese:

| Screen | Current text | Intended treatment |
| --- | --- | --- |
| Map, top left | エメラルド諸島 | Emerald Isles |
| Location card title | かぜのそうげん | Wind Meadow (working name; width still needs testing) |
| Location card, first row | レベル | Level (or Lv. to fit) |
| Location card, first row | じかん | Time |
| Location card, second row | なんいど | Difficulty (shorten if needed) |

![Untranslated labels in the live Auto-Quest map and location card](preview/auto-quest-text-audit.png)

Fixed the banner, all 73 site titles, the three stat labels, and four map
commands. Compared live Wind Lea and Clearbay cards at 240×160 in mGBA
and confirmed their stats and frame artwork were preserved. Other region
banners were localized in the subsequent Auto-Quest Regions preview.
Live travel to the later regions is still unverified.

![Localized Auto-Quest map and card](preview/auto-quest-map.png)

![Native-renderer banner samples](preview/auto-quest-regions.png)

## False positive ruled out

An older save state loaded a Japanese Leon nameplate from the original
in-memory resource pointer. Replaying into the scene instead of loading
that state displayed **Leon** correctly on the current build. Do not
change the story speaker table based on that old snapshot.
