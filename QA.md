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


## Auto-Quest cold return and playback

In mGBA, started an adapter-free Wind Lea quest from the field menu and
saved before turning off. Restarted from the battery save (not a save
state) with the emulator process's clock advanced six minutes. The
ordinary build showed **Quest: Done!** at the title screen but rejected
the virtual Doll when continuing. The optional Flash Lab restored the
Doll and reached the diary. Without advancing the clock, the lab
correctly reported that the quest was not over yet.

The Quest Diary heading was fixed and compared in paired return-card
captures. In the Flash Lab, diary playback stalled at the encounter
scene before rewards, both at Wind Lea and in a separate Clearbay
search quest. Neither attempt confirmed any XP or item grant. These
are separate from the caption fix; keep the Flash Lab experimental.

![Diary heading before and after](preview/auto-quest-diary.png)
