# Open localization issues

Latest build audited: **Field Locations English Preview**. These findings do
not represent a new release. No changes were made to the playable patch.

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

Acceptance check: the localized labels fit at 240×160 without changing
the level, duration, star rating, or map selection. Also check a second
site and a region change for stale tiles and other untranslated names.

## False positive ruled out

An older save state loaded a Japanese Leon nameplate from the original
in-memory resource pointer. Replaying into the scene instead of loading
that state displayed **Leon** correctly on the current build. Do not
change the story speaker table based on that old snapshot.
