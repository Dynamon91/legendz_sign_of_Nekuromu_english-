# Legendz: Sign of Nekuromu | English fan translation

An in-progress English localization and a virtual Soul Doll adapter for the Game Boy Advance game. This repository distributes **patches only**. It does not contain a game ROM or battery save.

![English title screen captured in mGBA](preview/title-screen.png)

## Current playable checkpoint

**Ruby Crystal English Preview · 4/10 whole-project milestones verified**

[Download the cumulative patch ZIP](patches/Legendz-Ruby-Crystal-English-Preview.zip) · [Installation](patches/README.txt) · [Progress tracker](PROGRESS.md)

Apply the main BPS to your own clean Japanese **BLVJ rev. 0** dump, not to an older patched ROM. The ZIP includes the patcher and expected checksums. The optional Flash Lab is required to finish Auto-Quests across a restart. Start the quest in the Lab and use a copy of your battery save.

## One-step virtual Doll patch

[Download the Virtual Doll safe-rollover preview](patches/Legendz-Virtual-Doll-Safe-Rollover-Preview.zip) for the Ruby Crystal translation with Flash Lab already included. Apply it directly to the clean Japanese BLVJ rev. 0 dump. Do not stack another patch over it.

The preview declares 128 KiB flash and can automatically recycle a full journal sector when none of its records is still needed. Try it on a copy of your battery save. A journal with referenced records in both sectors still needs manual maintenance; the ZIP includes the copy-only tool. Desktop mGBA core tests cover naming, legacy Continue, cold quest returns and the rollover cases. Real phone apps and other cores still need testing.

[Previous compatibility preview](patches/Legendz-Ruby-Crystal-Virtual-Doll-Preview.zip)

## Gameplay preview

![The Cloud Giant gives the Ruby Crystal at Windhome](preview/ruby-crystal-quest.png)

[Carbuncle’s rescue and the Gold Pit unlock](preview/gold-pit-mining.png)

[Opening Ruby Peaks and clearing Heat Bay](preview/surf-tor-packing.png)

[Carbuncle and Gold Pit text checks](preview/carbuncle-and-surf-tor.png)

[Scylla victory and Spriggan’s Pearl loan](preview/emerald-pearl-and-anna.png)

[Spriggan at Calm Lea and the first Scylla encounter](preview/spriggan-and-scylla.png)

[Deep Sea and Vampire dialogue corrections](preview/pearl-dialogue-text-fix.png)

[Diving rewards and tide clue preview](preview/pearl-diving-and-tides.png)

[Dirge Mt and the Vampire’s Pearl directions](preview/dirge-mt-pearl-clues.png)

[Capekeep bridge translation](preview/capekeep-bridge.png)

[Surf Tor monument translation](preview/surf-tor-monument.png)

[Clearbay dialogue readability](preview/clearbay-readability.png)

[Clearbay Japanese-to-English comparison](preview/clearbay-clue.png)

[Auto-Quest results and diary readability](preview/auto-quest-readability.png)

[Wind Lea reward localization](preview/auto-quest-rewards.png)

[Auto-Quest playback and save verification](preview/auto-quest-playback.png)

[Auto-Quest Diary heading before and after](preview/auto-quest-diary.png)

[All three Auto-Quest region banners](preview/auto-quest-regions.png)

[Auto-Quest map and site cards before and after](preview/auto-quest-map.png)

[Field Command location labels](preview/field-locations.png)

[Inventory and Records before and after](preview/inventory-records.png)

[Battle Help support-effect layout samples](preview/support-effects.png)

[Short Soul Doll support Help](preview/support-help.png)

[Soul Doll traits](preview/soul-doll-traits.png)

[Pod Training Bonus banner](preview/reborn-training-bonus.png)

[Reborn stray-letter fix](preview/reborn-graphics.png)

[Soul Doll Discard confirmations](preview/soul-doll-actions.png)

[Doll List and Equip Doll popup](preview/doll-list.png)

[Soul Doll Details species header](preview/soul-doll-species.png)

[Battle and Skill List readability audit](preview/ui-readability-audit.png)

[Soul Doll stat contrast fix](preview/soul-doll-readability.png)

[Native-resolution screenshot](preview/soul-doll-readability-native.png)

[Doll Care and Skill List](preview/talisdam-menu.png)

[Reborn nameplates](preview/reborn-names.png)

[Reborn nickname entry](preview/reborn-naming.png)

[Giant Crab and Help display fixes](preview/giant-crab-hotfix.png)

[Battle cues](preview/battle-cues.png)

[Wisp encounter](preview/wisp-encounter.png)

[Battle commands](preview/battle-commands.png) · [Lindblum graphics fix](preview/lindblum-hotfix.png)

## Development backup

[Latest source and patch tools](src/) · [Development sources snapshot](archive/development-sources.zip) · [SHA-256 checksums](SHA256SUMS)

The source snapshot preserves available builders, text tables, and assembly from earlier stages. Some historical builders expect the exact preceding preview ROM; this is not a one-command source rebuild. The cumulative BPS is the verified restore path from a clean dump.

When publishing a new checkpoint, update [PROGRESS.md](PROGRESS.md) and add a real emulator screenshot where it helps show the change. Label temporary display fixtures separately from playthrough evidence.
