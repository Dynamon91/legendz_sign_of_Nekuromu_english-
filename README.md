# Legendz: Sign of Nekuromu | English fan translation

An in-progress English localization and a virtual Soul Doll adapter for the Game Boy Advance game. This repository distributes **patches only**. It does not contain a game ROM or battery save.

![English title screen captured in mGBA](preview/title-screen.png)

## Current playable checkpoint
[Campaign QA: Volcano approach and native retry](src/campaign-phoenix-approach/) · [Screenshots](preview/campaign-phoenix-approach.png)

[Latest checkpoint: Clear Mind chest](src/fire-den-clear-mind/) · [Screenshots](preview/fire-den-clear-mind.png)

[Fire Den’s lower shelf](src/fire-den-shelves-recovery/)

[Single-file saves, Fire Den, and rental text](src/fire-den-standalone-recovery/)

[Undersea Path, Cure, and Dragon’s Den](src/undersea-cure-den-recovery/)

[Golem’s Forest and Galeria](src/golem-galeria-recovery/)

[Delmaiden, rental dialogue and RetroArch saves](src/delmaiden-retroarch-recovery/)

[Lakeside House and Soul Doll save work](src/rooth-soul-doll-recovery/)

**New Game Warning English Preview · 4/10 whole-project milestones verified**

[Download the cumulative patch ZIP](patches/Legendz-New-Game-Warning-English-Preview.zip) · [Screenshots](preview/new-game-warning-and-reborn.png) · [Progress tracker](PROGRESS.md)

Apply the BPS to your own clean Japanese **BLVJ rev. 0** dump, not to an older patched ROM. The one-step patch already includes Flash Lab and the virtual Doll work. Back up your 128 KiB battery save before changing builds.

Thirteen English pages cover the existing-save New Game prompt, Soul Doll instructions and the active-quest warning. [Reset and fresh Reborn tests](src/title-reborn-check/README.md) passed in mGBA. The separate post-return Doll persistence and storage work is still for lab testing only.

[Previous Windhome Alternate Diary Preview](patches/Legendz-Windhome-Alternate-Diary-Preview.zip) · [Automatic Doll storage reuse lab](src/doll-reuse-lab/README.md)

### Importing a legacy battery save

[Download the save preparation tool](patches/Legendz-Virtual-Doll-Save-Migration.zip) · [Instructions](src/save-migration/README.md) · [Emulator screenshots](preview/legacy-save-migration.png)

Some emulators can open a 64 KiB save but fill the added flash bank with zeroes, which prevents a new Auto-Quest record from being written. The tool makes a separate 128 KiB copy and preserves your original campaign data. A prepared save supported a new departure in desktop mGBA and a return after fully restarting SkyEmu v4. This does not require reapplying the ROM patch. Phone app support is not yet verified.

[SkyEmu v4 round-trip screenshots](preview/skyemu-auto-quest-roundtrip.png) · [Reproduction and remaining blocker](src/save-migration/ROUNDTRIP.md)

In the same desktop SkyEmu v4 core, I started a new Windhome quest, fully restarted the emulator and collected a Magnifier and 90 XP. Starting another quest after a cold Continue with no quest pending still needs a Doll ownership fix. Phone app support remains unverified.

## Gameplay preview

[Nezad temple handoff and Celeqiurs Woods](preview/nezad-woods-recovery.png)

[Muspel defeated: rewards and the Nezad story lead](preview/muspel-victory-recovery.png)

[Greedo cleared and Power Stone graphics localized](preview/greedo-clear-muspel.png)

[Greedo rematch: verified room and English HP recovery](preview/greedo-retry-route.png)

[Greedo rematch: Mystic Vial and cold Continue](preview/rematch-mystic-vial.png)

[Ancient City rematch preparation and two localized rewards](preview/ancient-city-rematch-prep.png)

[Greedo battle: readable Magic Stone popup](preview/greedo-magic-stone-recovery.png)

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
