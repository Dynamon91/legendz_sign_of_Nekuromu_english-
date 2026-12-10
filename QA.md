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

### Playback Hotfix: both freezes fixed

The scrolling diary selected a theme-specific font whose descriptors ended
at glyph 0xDF. Lowercase English aliases indexed outside that table and
triggered the native scratch allocator's fatal loop at 0x080C08FC. After
supplying the missing glyphs, a second native fatal loop at 0x080A08AA
identified an overwritten task ID: two English diary entries exceeded
the 92-halfword text-to-task boundary in IWRAM. The builder packs all 12
previously translated scrolling opening entries into short native glyph
rows, preserves the existing control codes and palette, and keeps each
entry at or below 60 halfwords including its terminator. Battle glyphs
and all existing native low glyphs are unchanged. No reward logic was
modified.

Disposable mGBA tests (battery saves, separate emulator processes, test
RTC advanced after departure):

- Wind Lea: the Doll started at 21 XP, earned 55 XP, and returned to the
  field. Started Wind Lea again in the same campaign, shut down, and
  resumed from battery. The second quest awarded 50 XP, an item, and a
  level-up. A third cold Continue loaded 126 XP and the original 100
  coins without replaying either reward.
- Clearbay Search Tip: finished the encounter/lead sequence and returned
  to the field. Its native XP total was 76 from the same 21 XP baseline.
- Main build boots and Giant Crab entrance, commands, and Help screenshots
  match the previous release. Main still lacks cold-return Doll persistence.
  The optional 128 KiB Flash Lab must be used from before quest departure.
- Not verified: hardware, other emulator cores, all quest variants, journal
  capacity/rollover, all save combinations, or Reset Doll in this pass.
  Later diary and results text still contains Japanese.

![Auto-Quest playback and the second Wind Lea reward screen](preview/auto-quest-playback.png)

### Rewards Preview: results-card audit

The result card had a separate Japanese text path for XP, result status,
and both item labels and names. The fix rewrites the card's labels and
uses the existing localized inventory name tables for its three display
reads (regular items, Auto-Quest supplies, key items). No values in the
quest data tables and no code that awards XP, items or site unlocks were
changed. The XP number format, Level Up animation and the name/dialogue
below the panel are unchanged.

- Live Flash Lab results in mGBA: Wind Lea showed 55 XP and Magnifier,
  then 50 XP, Spirit Dew and Level Up in the second trip from the same
  campaign. Clearbay Search Tip showed 55 XP and Quest Tonic. One more
  cold Continue still showed 126 accumulated XP and 100 coins for the
  Wind Lea campaign.
- Three display-only branches: no item, failed, and key-item label.
  These were not actual completed quests in those branches, and no
  fixture ROM or save is distributed.
- The paired Wind Lea screenshots differ only inside the results-card
  text box. Normal Giant Crab encounter, commands and Help matched
  pixel-for-pixel. Main cold boot and both BPS roundtrips passed.
- The standard build still cannot restore the returning Doll on cold
  boot. The optional Flash Lab must be used before starting the quest.
  Some scrolling diary text and Clearbay's clue dialogue remain Japanese.

![Paired Wind Lea rewards screenshots](preview/auto-quest-rewards.png)

### Readability Hotfix: larger type, same outcomes

- Enlarged the results text locally rather than modifying the game's
  shared glyphs. All 61 named rewards and 73 site labels fit their cell
  limits. Live Wind Lea and Clearbay results and separate display-only
  long-name, key-item and no-item layouts passed. The ordinary Giant
  Crab entrance, commands and Help matched at 240×160.
- The 12 previously translated diary openings use thicker, higher
  letters and a dark outline. A discarded prototype added line breaks
  and changed the randomized stat rolls on the second quest's level-up,
  despite matching XP. The published builder retains the old line
  breaks, cell counts and advances, then redraws within those bounds.
- Before/after mGBA tests used the same frozen test RTC and identical
  button sequence, from copies of the same battery saves. The first
  Wind Lea quest, second Wind Lea quest and Clearbay Search Tip returned
  identical full battery files in their matched pairs. This also covers
  the second quest's native level-up and subsequent cold Continue:
  127 XP and 100 coins in this paired run. XP can vary between RTC
  settings, so do not compare this value to the previous run's 126 XP.
- Both cumulative/optional BPS roundtrips passed. Other diary entries,
  other emulators, and cold return without the Flash Lab were not
  solved by this typography update.

![Before and after: bolder results and diary text](preview/auto-quest-readability.png)

### Clearbay Clue English Preview

- Translated 23 pages in the Clearbay Search Tip block, including three
  failure-path pages not reached in the successful replay. The live
  scene shows Triton, his hilltop monument clue, the Emerald Pearl
  instruction, and the guide's summary in readable bold English.
- Each line retains the original renderer's width and character-cell
  count. English text has the correct solid background in the dialogue
  font and matching transparent colors in the alternate font. An
  earlier draft let part of the beach show through the letters; matched
  mGBA captures confirmed that artifact is gone. Portrait and beach art
  are unchanged. Only the Triton record is edited in the isolated
  Auto-Quest nameplate table.
- Matched mGBA runs from the same disposable Clearbay battery save and
  fixed test RTC produced byte-identical complete battery saves. The
  Quest Tonic, XP (57 earned in this run), and next-site unlock remained
  intact. The game returned to the field. The failure dialogue and
  later act of placing the Emerald Pearl were not played in this run.
- Main boots; Giant Crab entrance, commands and Help pixel-match the
  previous build; both BPS roundtrips passed. The optional Flash Lab is
  still required for cold quest return.

![The Clearbay clue before and after](preview/clearbay-clue.png)

### Clearbay Readability Hotfix

The last Clearbay build had heavy outlines that filled letter gaps at
the GBA's native resolution. Re-lettered 26 pages with a clear baseline,
separate characters, visible word spacing and white text on the dark panel.
The three post-quest report pages also got the new style. This does not
replace fonts globally. Every new line fits its original cell budget;
page length and control codes are unchanged.

- Reviewed 23 pages in a live mGBA Clearbay quest replay and rendered
  the three failure pages as layout-only samples in the same textbox.
  Confirmed no clipped lines, green background holes or merged letters.
- Same battery save and fixed test RTC produced byte-identical complete
  battery files before and after. The quest still awarded the Quest
  Tonic and 57 XP for this run, and unlocked the next site.
- Main boots; Giant Crab entrance, commands and Help matched at 240×160;
  both BPS roundtrips passed. This is not a game-wide readability audit.

![Clearbay lettering before and after](preview/clearbay-readability.png)

### Surf Tor Monument English Preview

Translated 31 pages for the monument, the route to the lake, and
related quest reports. Each page keeps the native line sizes and
control codes; all three nickname tokens still expand to the in-game
nickname. Checked all 31 pages with the real dialogue renderer at
240×160. The separate display-only samples were not completed quests.

Started Surf Tor from the post-Clearbay map without a Pearl. The
first trip found nothing; the retry after its level-up reached the
monument and explicitly asked for the missing item. In both pairs,
the previous and translated builds returned to the field and wrote
byte-identical battery saves under matched test clocks. The second
return awarded its original 100 XP and did not open the portal.

The shipped patch does not change item requirements or unlock code.
The Pearl's successful insertion and the lake discovery were checked
for text layout only. A complete Dark Sea Pearl acquisition followed
by Surf Tor activation and travel into Ruby Peaks remains unverified.

Main cold boot, Giant Crab entrance/commands/Help pixel comparisons,
and both BPS roundtrips passed. The optional Flash Lab is still
needed for cold quest return.

![Paired mGBA captures of the Surf Tor monument](preview/surf-tor-monument.png)

### Capekeep Bridge English Preview

- Localized 47 pages for the Yeti bridge event and the Timber and Water
  Crystal reports. The bridge nameplate now reads Yeti. The source
  fixes only that one name in the isolated Auto-Quest nameplate table.
  All text is mixed case with clear tracking and unchanged cell counts,
  line breaks, and nickname substitution. Rendered all 47 pages at
  240×160, including display fixtures for branches not reached live.
- Started a Capekeep expedition from an existing post-Surf-Tor
  campaign. The first search found nothing; a live retry reached the
  Yeti without Timber, learned the packing instruction, and left the
  bridge closed. Both matched frozen-RTC comparisons produced
  byte-identical complete battery saves. The latest one finished at
  378 total XP with 100 coins. No reward or progression data changed.
- Timber delivery, bridge repair and crossing were reviewed for text
  layout only. A complete Native Timber acquisition and delivery run
  remains unverified. The optional Flash Lab is still required for
  cold quest return; no new Flash Lab logic was added.
- Main boots; Giant Crab entrance/commands/Help matched at native
  resolution. Both cumulative and lab BPS roundtrips passed.

![Before and after: the live Capekeep Timber instructions](preview/capekeep-bridge.png)

### Dirge Mt and Pearl Clues English Preview

- Translated 46 pages for the memorial, Peryton, and the Vampire's
  directions. All were rendered at 240×160, including layout samples
  for alternate branches. Original line cell counts, dialogue control
  codes and nickname substitutions are intact.
- A disposable map fixture made Odd Bog and Fiendkey selectable so the
  quest paths could be tested without claiming a natural unlock.
  Commit/build outputs contain no fixture code or data. The game used
  its native quest scripts and rewards after normal departure. In the
  matched first Odd Bog return, the first flower was placed at the
  memorial and the Vampire directed the player south. A return journey
  placed a second flower; the third traversal brought out Peryton and
  awarded a Platinum Stone. No flower counters or items were injected.
- An early draft's longer Latin nameplates altered the level-up stat
  roll on the third visit. The final patch packs the names into their
  original sprite counts and positions them inside the existing bars.
  Matched mGBA cold returns from the first and third departure saves had
  byte-identical complete battery saves, including the Platinum Stone,
  level-up stats, 583 total XP and 100 coins on the third return.
- The normal map unlock chain and the full Emerald Pearl-to-Ruby-Peaks
  trip remain unverified. Main boots; Giant Crab entrance, commands and
  Help are pixel-identical; both BPS roundtrips passed.

![Peryton and the Vampire before and after translation](preview/dirge-mt-pearl-clues.png)

### Pearl Diving and Tides English Preview

- Translated 29 dialogue pages: Deep Sea diving, the Opera Glasses
  and Dew Vial variants, and both Shoal cave tide reports. The native
  low-tide window is 15:00 to 19:59. Checked all pages in the 240×160
  renderer; alternate branches were checked using display fixtures.
- A disposable map fixture opened Deep Sea and Fiendkey, then both
  quests used native departure and cold return in mGBA Flash Lab.
  Deep Sea reached the no-find dialogue live. The 120 XP from Deep Sea
  and 110 XP from Fiendkey, the 100-coin balance, and the complete
  battery saves matched each corresponding unmodified-preview run.
- Successful dives, Shoal entry and the normal map unlock route
  are not verified. No scripts controlling quest requirements,
  item awards, weather or the clock were edited. Only 29 text pointers,
  their new dialogue, and unused font cells differ from the last preview.
- Both BPS roundtrips passed. The main title boots; Giant Crab
  entrance, commands and Help remain pixel-identical.

![Live Deep Sea return and layout-only reward and tide samples](preview/pearl-diving-and-tides.png)

### Pearl Dialogue Text Hotfix

- Corrected 18 pages across the memorial, Vampire directions, Deep
  Sea, and the Shoal cave. Made the Vampire's bat remark and remote
  southern island clue clearer, fixed the isolated nickname followed
  by a new question, and clarified where the tide window leads.
- Checked all 18 at 240×160, using display fixtures for alternate
  branches. The natural Deep Sea no-find scene and the third memorial
  visit ran in mGBA. Starting from the same test departure saves,
  all three before/after battery saves matched byte for byte.
  The third memorial visit still gave the Platinum Stone.
- Binary delta is limited to 18 text pointers, packed script and
  unused font cells. No timing controls, story flags or quest rules
  changed. Main boots, and Giant Crab entrance/commands/Help match.
  Both cumulative BPS roundtrips passed.
- Successful dives and the full Shoal route still need gameplay
  verification. This hotfix does not complete the English script.

![Live Deep Sea and Vampire samples with the Shoal layout test](preview/pearl-dialogue-text-fix.png)

### Spriggan and Scylla English Preview

- Translated 56 pages for Spriggan's first request and repeats,
  Scylla's surrender, and the Emerald Pearl loan. Checked each at
  240×160, including display fixtures for alternate branches.
  Scoped Auto-Quest nameplates retain their native five and four
  sprite cells. The main game name tables were not edited.
- A disposable map fixture opened the route. From Fiendkey the
  native trip reached Calm Lea, played Spriggan's request, and
  awarded 110 XP. The next trip reached Dark Sea and fought Scylla
  but did not win the Pearl; it awarded 330 XP and a level-up.
  The two pairs of complete mGBA Flash Lab saves matched byte for
  byte. No native route rules, rewards or scripts were changed.
- Successful recovery, the loan and the normal map unlock route
  still need gameplay verification. The surrounding scrolling
  diaries aren't fully translated. Main boots and the Giant Crab
  entrance, commands and Help are pixel-identical to the previous
  preview. Both BPS roundtrips passed.

![Live Calm Lea and Dark Sea scenes with a loan layout sample](preview/spriggan-and-scylla.png)

### Emerald Pearl and Anna English Preview

- Retried Dark Sea after the previous loss, using the game's
  Battle Tip. Scylla surrendered and the result awarded the
  Emerald Pearl, 330 XP and a level-up. Then returned to Calm Lea,
  where Spriggan thanked the player and lent the Pearl. The earlier
  disposable map access fixture was still in use, but no items,
  level changes or result flags were injected for either trip.
- Both before/after mGBA cold-return save pairs were byte-identical.
  The win finished at 1,463 total XP and the loan at 1,563 XP,
  both with the original 100-coin balance. The comparison used
  the same saved departure and fixed emulator time for each pair.
  This confirms the existing translated branches preserve rewards.
- Translated 11 new pages for Anna and alternate diary reports.
  Checked all at 240×160 with display fixtures. A live Wood Lk
  return was also compared, but it did not reach Anna's dialogue.
  No quest logic changed. Main boots, and Giant Crab entrance,
  commands and Help remain pixel-identical. Both BPS roundtrips passed.
- The full natural map unlock chain, Anna's event, and Pearl use
  at the Surf Tor monument still need live verification.

![Scylla victory and loan playthrough with Anna layout sample](preview/emerald-pearl-and-anna.png)

### Carbuncle and Gold Pit English Preview

- Translated 23 pages across Carbuncle's desert rescue and Gold
  Pit clue. Used the existing Quest Tonic and Gold Pit labels.
  Checked both branches in the native 240×160 renderer through
  display fixtures. Original line timing and control codes match;
  the rescue and the new map unlock are not yet verified live.
- Continued from the live post-loan test save through Fiendkey,
  Odd Bog, Dryfield, Capekeep, Clearbay, Wind Lea and Surf Tor.
  Cursor placement was assisted, but each departure, return,
  payout and map hop was native. No new map access or item
  edits were made on this route beyond the inherited earlier
  access fixture. The second Surf Tor trip reached the monument,
  but it took the missing-item branch.
- The same missing-item branch occurred on a disposable shortcut
  with the initial map position moved to Surf Tor directly after
  the loan. No inventory or result data were edited in that
  shortcut. Extra travel therefore isn't required to reproduce
  the blocker. Root cause remains open; no Pearl gate or save
  logic was bypassed in this release.
- The matched first Surf Tor return in the previous and current
  builds produced identical battery saves. Both BPS roundtrips
  passed. The main boot and Giant Crab entrance/commands/Help
  checks passed.

![Surf Tor blocker and Carbuncle dialogue layout tests](preview/carbuncle-and-surf-tor.png)

### Surf Tor Packing English Hotfix

- Resolved the earlier apparent missing-Pearl blocker. The Pearl
  survived in the dedicated Auto-Quest Key Items tab. The earlier
  replay accepted No at Bring an item?, which is the game's default.
  This was a route mistake, not a save loss or failed loan.
- Choose Yes at Bring an item?, then switch to Key Items, pick
  Emerald Pearl, and confirm Pack this item? The English patch
  translates this confirmation and clarifies the missing-item
  clue at Surf Tor. Both choices fit the original box and No
  returns to the list without packing. No quest code changed.
- With the Pearl packed, a successful search lit the monument,
  awarded 100 XP and Wind Ark, and opened Ruby Peaks. Heat Bay,
  the first native destination there, cleared for 110 XP and a
  Power Stone. The map access fixture used earlier in the Pearl
  quest is still part of the test history; no Pearl or Ruby Peaks
  unlock was injected.
- Matched cold-return battery saves are byte-identical across old
  and new ROMs for both a successful packed return and the
  unpacked monument visit. Both BPS roundtrips passed; the main
  title and the Giant Crab entrance/commands/Help checks passed.
  Carbuncle's live rescue and the rest of Ruby Peaks remain open.

![Native packing, monument activation, Ruby Peaks, and Heat Bay](preview/surf-tor-packing.png)

### Gold Pit Mining English Preview

- Translated 10 Gold Pit pages and the Auto-Quest Carbuncle
  nameplate. Checked all pages at 240×160, including display
  fixtures for the gem branch. Kept the original text cell and
  six-sprite nameplate counts, and left the main-game name alone.
- Continued the native route from Heat Bay to Windhome via
  Dry Dune. Without a drink, Carbuncle left and Gold Pit remained
  locked. Packing Quest Tonic gave the native rescue and opened
  Gold Pit. No new map access, items or quest flags were injected;
  the inherited test route began with an earlier Emerald Isles
  access fixture.
- In paired mGBA cold returns, the complete saves before and
  after the nameplate and dialogue edits matched byte-for-byte.
  The Windhome rescue gave 110 XP, reaching 2,385 total. Gold Pit
  returned 360 XP and no gem, reaching 2,745 total. Both left the
  balance at 100 coins. Successful mining is still unverified.
- Both BPS roundtrips passed. Main boots and the Giant Crab
  entrance, commands and Help remain pixel-identical.

![Native tonic rescue and Gold Pit unlock with a gem layout sample](preview/gold-pit-mining.png)

### Ruby Crystal English Preview

- Translated 36 pages: the Cloud Giant's Ruby Crystal gift,
  forest warning, return directions and alternate quest results.
  Kept the original nameplate sprite count and dialogue timing.
  All pages passed 240×160 layout checks.
- Replayed the same first Windhome trip from Heat Bay used for
  Carbuncle's rescue and captured the later, previously unseen
  Cloud Giant scene. The native gift awarded the Ruby Crystal.
  After mGBA restart, the Crystal appeared in the Auto-Quest
  packing screen's Key Items tab. The first-visit full battery
  save matched the prior preview byte for byte.
- From the post-Gold Pit test save, one Windhome attempt found
  nothing; a repeat reached the Cloud Giant and got directions,
  100 XP and Tornado Card, not a duplicate Crystal. Both pairs
  of old/new battery saves matched exactly. No new map access,
  key items, rewards or story flags were injected for these tests.
- Main boots; Giant Crab entrance/commands/Help match; both
  BPS roundtrips passed. Ruby Mountain's summit, forest access
  and the full natural path to Ruby Peaks are not yet verified.

![Native Ruby Crystal gift, repeat advice and saved key item](preview/ruby-crystal-quest.png)

### Virtual Doll compatibility preview

- The Lab build used 128 KiB but still advertised the stock
  64 KiB flash size. The one-step preview changes only that
  signature on the Ruby Crystal Lab ROM; all quest and save
  logic remains the same. Some cores, including
  [VBA-M](https://github.com/visualboyadvance-m/visualboyadvance-m/blob/master/src/libretro/libretro.cpp),
  use it for detection. Actual phone app compatibility is unverified.
- In the desktop mGBA libretro core, reached mixed-case Reborn
  naming without hardware, imported a real 64 KiB battery save
  and used Continue, and returned from a pending Clearbay quest
  after full core restart. The 128 KiB battery save after the
  Clearbay return matched the older Lab preview byte-for-byte.
- A disposable save made from genuine journal records reproduced
  full capacity at 32 entries. A new departure failed to add
  its record and did not finish on cold return. After freeing 30
  stale entries in a copy before departure, the same route
  recorded the new quest and awarded 100 XP on cold return.
  On a second active-quest save, cleanup preserved the pending
  record and all bytes outside the journal matched the normal
  return. The helper doesn't overwrite its source, refuses
  unknown records, and cannot restore a quest never recorded.
- Automatic journal rollover, Reset Doll and cross-slot stress
  testing, the full roster, end-to-end campaign verification,
  and tests on real phones remain open.

![Reborn naming, legacy Continue, and two cold quest returns](preview/virtual-doll-compatibility.png)

### Virtual Doll Safe Rollover Preview

- The existing full-journal exit now tries to reclaim one sector.
  Each candidate must contain only known DQM2 records with valid
  checksums and erased padding. The routine checks for the native
  timestamp keys outside the journal in both banks and keeps the
  pending key. It verifies the erased sector before returning to
  the original writer, which commits the record tag last. It
  does not alter campaign slots or erase the other sector.
- Using disposable full-journal fixtures with genuine records,
  arranged the referenced records so either sector could be the
  stale one. Each variant reused the correct sector and a native
  Windhome quest returned after a restart: 100 XP, 2,845 total.
  Both battery files matched the previous manually renewed run
  outside the journal. The unreclaimed sector stayed exact.
- With both sectors referenced, a bad checksum in the only
  otherwise stale sector, or an unknown record there, the
  routine did not erase anything or append a new record. The
  copy-only utility remains a fallback before departure. A
  record never written cannot be recovered with that utility.
- The ordinary non-full Clearbay cold return remained entirely
  byte-identical. Tests used the desktop mGBA core. Phone apps,
  real-hardware power loss, native multi-slot reset and a full
  campaign without a physical Doll are still unverified.

![Matched cold returns after automatic journal recycling](preview/virtual-doll-rollover.png)

### Virtual Doll Save Warning Preview

- The virtual link can acknowledge a write even when the flash journal
  cannot persist it. The game now marks a qualifying quest write as
  pending until the flash tag commits. The departure and shutdown
  dialogue show separate campaign and Doll results on failure.
- Desktop mGBA: the both-referenced, bad-checksum and unknown-layout
  fixtures displayed the warning, and all three battery saves matched
  the equivalent Safe Rollover runs byte-for-byte. The two successful
  rollover cases also matched byte-for-byte and showed the original
  success path. A cold Windhome return again awarded 100 XP and matched
  the earlier save exactly. The Giant Crab entrance and battle command
  screenshots matched the earlier build pixel for pixel.
- The warning does not repair an unrecorded quest. A backup from before
  departure is still required if both sectors must be preserved. Phone
  apps and real hardware remain unverified.

![Auto-Quest warning and successful sync in mGBA](preview/virtual-doll-save-warning.png)

### Legacy Save Migration

- Used the unmodified SkyEmu v4 GBA core and its native save loader
  (commit `36771a16bfde7eb5c1c0315877b5e465e6f38858`) with a headless
  input harness. A real 64 KiB save and its byte-preserved padded
  counterpart both reached Continue. The 64 KiB import had a completely
  zero-filled upper bank; a fresh game and the padded copy both had
  erased (`FF`) upper banks.
- Compared those three exact upper-bank states on the same live mGBA
  pre-departure fixture. The zero-filled case showed the failure warning
  and wrote no Doll record. The fresh/padded cases created identical
  battery files. After a full mGBA restart, the padded case completed
  Windhome at 2,845 XP (+100 from 2,745).
- Separately cold-loaded the actual migrated departure save into SkyEmu
  v4, advanced the test clock to the next day, and opened Auto-Quest.
  The native return and diary completed and the cartridge save kept
  its second bank exactly. This separate run (different clock) ended
  at 2,914 XP, which persisted after another SkyEmu cold launch.
  Reward logic is unchanged.
- Tests exercise guarded raw 64 KiB and fully zero-filled 128 KiB padding,
  refusal of unknown layouts and already populated upper banks, and
  output-path collisions. Existing ROM/BPS and story data are unchanged.
  The full departure and return in the same phone app are not verified.

![Side-by-side failure, successful sync, and SkyEmu return](preview/legacy-save-migration.png)

### SkyEmu v4 single-core Auto-Quest round trip

- Started from the prior prepared Windhome departure battery fixture,
  used SkyEmu v4 to resolve that quest, and kept the game running.
  The live owned Doll began a fresh Windhome trip with no item and
  Battle Tip using only game controls. A new valid DQM2 record appended
  at `0x1b100`, leaving the older record intact. Exported the battery
  at the game's native “You may turn off the game now” screen, then
  closed the emulator process completely.
- Cold-loaded only the 128 KiB battery into another SkyEmu instance
  (fixed test clock 1797023820, departure session at 1797022320).
  The native return and diary played. Reward: 90 XP and a Magnifier.
  XP rose from 2,914 to 3,004, and another cold Continue retained
  3,004 XP. The entire upper bank matched departure byte-for-byte.
- A separate cold Continue with no quest pending loaded the party and
  XP, but Auto-Quest rejected the Doll as unowned. The prior timestamp
  key remains in campaign RAM while the active quest flag is zero.
  Do not simply restore the old pre-trip payload: it may replay resolved
  quest state or roll back the Doll. Preserve native ownership checks.
- No ROM changes. Verified with the desktop headless SkyEmu v4 core,
  not a phone app. The checker only reads copies of the test captures.

![Windhome departure, complete restart, and reward](preview/skyemu-auto-quest-roundtrip.png)

### Auto-Quest Text Cleanup Preview

- The apostrophe glyph for code `0x02f4` was completely blank in both
  normal dialogue banks. Restored a visible mark in each bank. Redrew
  three standard “I'm back!” greeting variants, retaining their original
  cell counts, controls, and pacing. The marked return line and the
  nearby “Today’s stop” line were verified at native 240×160 in mGBA.
  The marked greeting was also verified in desktop SkyEmu v4.
- Translated the two Japanese ownership pages and three 0 HP pages.
  The ownership message was reached normally on the cold idle test.
  The HP pages were displayed at native size through a temporary text
  pointer fixture only. That fixture is not part of the released patch.
- Matched mGBA cold Windhome returns finished at 3,004 XP, the native
  90 XP gain, with byte-for-byte identical battery saves and the
  same Magnifier. Save logic and story flags were not changed.
- Remaining Japanese identified: later scrolling diary lines and the
  lower Middlesouth arrival banner. The idle cold-start ownership
  bug is not fixed by localizing its message.

![Fixed greeting and newly translated Auto-Quest warnings](preview/auto-quest-text-cleanup.png)

### Windhome Diary and Banner Preview

- Six Japanese entries in the tested Windhome scroll now cover the
  dusty terrain, a friendly foe, discovery of a windy spot, the
  invigorating breeze, the stat boost, and the tired closing line.
  The renderer wraps after seven cells. The builder preserves each
  native script's exact length and break-token positions, pads with
  the native blank cell, and checks all seven themed font tile budgets.
- The scoped field arrival table translates the lower Middlesouth
  subtitle only. The original upper “Midden Islands” title, field
  Command menu, other location records, and map titles are unchanged.
- Cold mGBA replay from the same battery save and fixed clock showed
  all six translated entries during native animation. Both runs
  awarded 169 XP and a Tornado Card, with a final total of 2,914 XP.
  The 128 KiB battery saves matched byte-for-byte, including level-up
  stats. The banner was inspected on live return at native resolution.
- Other diary variants still contain Japanese. The idle cold-start
  Doll ownership issue is unchanged.

![Windhome diary and Middlesouth arrival banner](preview/windhome-diary-and-banner.png)

### Windhome Alternate Diary Preview

- Used the native Battle, Search, Time and XP tip selections from the
  same pre-departure state, then cold-booted mGBA with only each tip's
  battery save. Matched the full live diary buffer to four source
  records. Search showed the tree and the Doll's dislike of its leaf
  smell; Time and XP showed the broken altar and why the Doll left it.
- Replayed each return against the previous and current cumulative
  ROMs at the same clock time. All four matched final 128 KiB saves
  byte for byte. Search gave 172 XP and no item, XP gave 297 XP and a
  Magnifier, and Battle and Time gave 172 XP and a Tornado Card in
  these fixtures. XP and loot are outcomes, not fixed tip rewards.
- The seven native themed fonts still contain all prior graphics.
  The new art uses indexed 32-byte tile reads, including indices
  beyond the old 16-bit byte-count limit. Checked the affected diary
  scenes in mGBA with no added engine code. Other outcomes remain
  untranslated, and the idle cold-start ownership issue is unchanged.

![Alternate Windhome diary entries](preview/windhome-alternate-diary.png)


### Idle Doll ownership diagnosis

- The latest preview reproduced the issue in mGBA with a genuine
  post-claim battery. Windhome awarded 173 XP and a Tornado Card; the
  reopened campaign retained its save but Auto-Quest rejected the Doll.
- The cold read was blank. Replaying from the same prompt with only the
  genuine updated Doll restored in a disposable snapshot passed the
  native check. Blank and invalid records failed. The earlier valid
  quest record also passed, but differed from the settled record by
  29 bytes; restoring it would roll back Doll data.
- [Code trace and reproducible QA](src/save-migration/IDLE-OWNERSHIP.md).
  The public ROM patch is unchanged.

![Cold restart rejection and native acceptance with the restored test record](preview/idle-doll-ownership.png)


### Post-return Doll persistence lab

Two genuine Windhome reward claims with a cold idle restart in between
and a further idle restart afterwards. The lab wrote separate records
matching both live post-claim Dolls. The first reward was 173 XP and
a Tornado Card; the second was 161 XP and a Silver Stone. Both paired
campaign saves were identical outside the new sector. The final idle
restart opened the route again without another reward or a save change.

[Experimental builder, verification and limits](src/settled-doll-lab/README.md).
The downloadable patch is unchanged.

![Two native quest rewards and acceptance after idle restarts](preview/settled-doll-roundtrip.png)


### Reset Doll lab

The new check prevents post-return records from undoing a confirmed
reset. Both native Cancel prompts left every byte intact. Confirm
performed the old quest-journal reset and invalidated two settled
records without changing the campaign. Full cold reopens accepted the
Doll after Cancel and rejected the old Doll after Confirm. A mixed
sector test preserved unfamiliar, torn and invalid-checksum bytes.

[Experimental builder and test details](src/reset-doll-lab/README.md).
The downloadable patch is unchanged.

![Reset Doll Cancel and Confirm through cold restarts](preview/reset-doll-restart.png)


### Post-return capacity and save warning lab

- Compared seven mGBA returns: blank, fully reset, live, mixed,
  uncommitted, checksum-invalid and unknown. All campaign and unrelated
  storage bytes matched the previous lab. The fully reset store was
  reclaimed and matched the blank-store battery exactly.
- The five protected cases kept their sector intact and showed a readable
  warning that the campaign saved but the Doll did not. The recycled
  store restored the updated Doll on a full restart without repeating
  the reward. Confirm, Cancel and the earlier departure warning still work.
- [Experimental builder and comparisons](src/doll-capacity-lab/README.md).
  The public download is unchanged.

![Normal save, the storage warning and cold restoration](preview/doll-storage-warning.png)


### New Game warnings and fresh Reborn

- Replaced thirteen previously Japanese title prompts. Tested existing-save
  Cancel, the active-quest warning and Yes, and the English save notices.
- After native Reset Doll, cold-booted twice on separate copies: Continue
  reopened the old campaign; New Game reached a fresh Hexadragon Reborn,
  accepted Ally, and the new campaign reopened with that Doll present.
- The lab no longer mistakes a first Reborn write for a failed Auto-Quest
  return. The corrected and earlier lab replays produced identical
  campaign batteries. A genuinely blocked quest write still warns.
- [Controller replay, experimental guard and remaining limits](src/title-reborn-check/README.md).
  The public ZIP updates title text only, not the experimental storage.

![English New Game warnings and a fresh Reborn after Reset Doll](preview/new-game-warning-and-reborn.png)


### Automatic post-return Doll storage reuse lab

- With both stores full, the lab reclaimed either sector as appropriate
  without requiring Reset. A genuine historical key in native save data
  protected the first sector. Both-pinned, bad checksum, unfamiliar
  and upper-reference fixtures were retained unchanged.
- All nine mGBA returns matched the previous campaign battery and its
  173 XP / Tornado Card reward. On cold restart, the new record in the
  second sector restored the Doll exactly, without repeating the reward.
  Confirm Reset invalidated valid records in both sectors.
- [Experimental builder and test details](src/doll-reuse-lab/README.md).
  The public download is unchanged.

![Automatic reuse, protected-storage warning and confirmed Reset](preview/doll-storage-reuse.png)

## SkyEmu v4: full Doll storage and Reset

The automatic reuse lab now passed a second desktop core. The full
first-sector fixture kept its existing native reference, reclaimed the
second sector, and restored the exact 128-byte Doll after a process
restart. Protecting both sectors retained the campaign and displayed
the Doll-save warning. All three return cases awarded the same Tornado
Card and 176 XP. Final Reset cancel was byte-identical; confirm changed
only Doll records, and cold Continue still loaded the campaign. The
Reset details panel still shows Japanese species and field labels.
The public patch is unchanged. See the [replay and captures](src/doll-reuse-lab/SKYEMU.md).

## SkyEmu v4: interruption before virtual Doll commit

Nine byte-operation checkpoint images cold-booted without campaign
damage or a repeated reward. Auto-Quest rejected the Doll in four
return cases before its commit tag, even though the campaign already
contained the new reward. After the tag it restored exactly. A cut
before completion of Reset could leave the original Doll available;
retrying Reset finished the operation. [Reproduction and release blocker](src/doll-reuse-lab/INTERRUPTIONS.md).

## Write-ahead Doll prototype

The full native Doll payload is ready before the campaign Flash write.
Staging it first restored the exact Doll on cold boot in the previous
failure window. The uninterrupted battery is byte-identical to the
prior lab. A delayed retry can produce a different Doll while reusing
the same quest key; an incomplete stage can block the only eligible
sector. Neither is release-ready. See the [replay and evidence](src/doll-write-ahead-lab/README.md).

## Timestamp-bound staging in SkyEmu v4

The 12-byte native key distinguishes the two confirmed Windhome return
attempts. A cold boot after the delayed attempt loaded its exact new
Doll, and retrying an exact partial stage matched the successful
baseline byte for byte. A deliberately ambiguous same-time attempt
did not write the native bank; the test build stopped before saving.
It still needs a player-facing recovery path. [Replay and limitations](src/doll-bound-lab/README.md).

## Blocked Doll-save recovery in SkyEmu and mGBA

The lab no longer freezes on these blocked save fixtures. Its warning
and restart confirmation rendered at native resolution in both desktop
cores. Back, held A and A+B did not restart; a separate A press did.
Both recovered the last campaign at 2,745 XP with the pending quest.
Every captured battery stayed byte-identical, and the normal SkyEmu
return matched the prior bound lab. [Replay and captures](src/doll-recovery-screen/README.md).


## Offline legacy Doll migration

A direct load of two verified old-format batteries left Auto-Quest without
its Doll. Copy-only upgrade restored the identical Doll data and original
party XP in both desktop cores. Reset cancel changes nothing; confirm clears
only Doll storage. The same-key delayed retry demonstrates why unknown old
saves must not auto-migrate. [Replay and scope](src/legacy-doll-migration/README.md).


## Reset and fresh Reborn

An upgraded legacy test save can reset only its Doll, hatch a new Hexadragon
in a fresh campaign, and retain the new nickname after cold Continue. The
Reset card and native Reborn species labels are now English in the lab.
The mGBA export was 64 KiB after New Game while SkyEmu exported 128 KiB.
Fresh Auto-Quest journal persistence still needs testing.
[Evidence](src/reset-reborn-english/README.md).


## Ally's first Auto-Quest after Reborn

The 64 KiB cold boot kept the campaign and Ally nickname but did not
restore the accessory's separate record; the first Auto-Quest rejected
it without changing the save. Restoring only the authentic Doll in a
test snapshot isolated the failure. mGBA expanded to 128 KiB on Wind Lea
departure. The next two battery-only boots kept the 55 XP and Magnifier
and did not duplicate the reward. Four newly traced diary entries are
English and the retranslated replay produces the identical save.
[Reproduction and remaining work](src/first-auto-quest-from-reborn/README.md).


## Starter Doll persistence

The new lab saves the original Hexadragon record on Reborn. A normal
mGBA restart now passes the native first-quest ownership check, completes
Wind Lea and keeps its 50 XP after another restart. Reset cancel changes
nothing, and confirm invalidates only the starter record in the fresh
fixture. Five cold guard negatives reject the Doll without any battery
writes. SkyEmu saved and reset a native Reborn Doll and accepted a
cross-core field checkpoint. Two additional failure diary pages now render
in English. [Replay, screenshot, and limits](src/starter-doll-persistence/README.md).


## Guarded Reborn save

Reborn writes its starter checkpoint before changing the campaign.
The full-store warning preserved the entire battery and restarted to the
old campaign. Five separate cold boots from flash-operation snapshots
reopened the old save. An exact full-key partial write resumed; a torn
tag and conflicting valid Doll did not. New blank saves and the ordinary
Wind Lea return matched the unguarded version byte-for-byte.
[Replay and remaining work](src/reborn-save-guard/README.md).


## Retired Reborn storage reuse

Seven mGBA fixtures verify preferred append, one-sector reclaim,
preservation of active starter and return records, and safe refusal.
A SkyEmu interruption just after the reclaim operation still reopened
the previous 2,921-XP campaign, and repeating Reborn used the already-freed
slot. Retrying under a distinct nickname retained the older staged record
and loaded the new one. Unknown, corrupt or live data is never
eligible for erase. [Tests and limits](src/reborn-retired-reclaim/README.md).


## Skeleton: cold ownership and Wind Lea

The pinned native Skeleton Reborn replay writes its own first-slot
record. Both desktop cores picked it from a battery containing a valid
Hexadragon record. mGBA completed Wind Lea and preserved the 55 XP,
Magnifier and updated Doll across another restart. Two nickname pages
and four tested diary records now render in English. Earlier Japanese
diary variants remain open. No campaign or reward mechanics were changed.
[Evidence](src/skeleton-doll-cycle/README.md).


## Griffin and Werewolf checkpoint binding

Independent native hatches with the same owner, nickname and generated
serial exposed a real collision in the earlier Reborn checkpoint. The
new tagged species key correctly distinguishes both Dolls in mGBA and
SkyEmu. Werewolf reaches Reborn at 100 coins without payment; a 99-coin
control does not select it. Both mGBA reward loops retained 55 XP and
Magnifier. Four naming replies are localized. The post-reward showcase issue is fixed in the separate lab below.
[Replays and compatibility limits](src/roster-doll-ownership/README.md).


## Wind Lea post-reward actor and English diary

The native return showcase now draws Griffin and Werewolf rather than
defaulting to Hexadragon. Verified on two desktop cores. Four diary
entries were localized. Native campaign bytes, current rewards, and
Doll ownership stayed intact. The game randomly generated different
next-trip settings during some matched syncs; the output is not
byte-identical outside the campaign bank. mGBA cold reopen of each
fixed result preserved the exact new Doll checkpoint and reward.
[Native screenshots, replays and scope](src/wind-lea-return-actor/README.md).


## Copy-only migration for known Reborn records

Five verified native bank/payload pairs upgrade without touching the old
file. Only the species tag and journal checksum change in each new
copy. Eleven negative fixtures refused. Skeleton, Griffin and Werewolf
restored the exact Doll in both desktop cores; two early Hexadragon
campaigns reached and departed on their first quest in mGBA. Migrated
Griffin kept 55 XP and a Magnifier across a cold restart. Other older
saves are not guessed or rewritten.
[Tool, replay details and screenshot](src/verified-reborn-migration/README.md).


## Parallel Wind Lea localization and gameplay pass

Corrected the entrance actor and removed the separate incorrect
Hexadragon face fallback in the verified report dialogue. Thirty
additional diary records were localized, preserving breaks and
palette pointers; checked at native size. Found and fixed a real
Harpy/Mermaid record collision unrelated to the display bug.
Harpy unlocked at 150 coins and Mermaid at 200 with no payment,
and both kept their native rewards through restart. Mixed and
wrong-only checkpoints were tested separately. The public BPS was
not changed.
[Replays and preview](src/wind-lea-parallel-qa/README.md).


## Gargoyle, three Wind Lea report paths, and older save formats

The existing Gargoyle gate was checked at 299/300 coins and with
eligibility disabled in a disposable control. The native reward
survived mGBA restart and both desktop cores restored the hatch.
Harpy, Mermaid and Gargoyle's tested reports are English, and all
seven tested profiles use their correct native arrival portraits.
Further randomized branches/regions remain open.

The unified copy tool retains the earlier five verified pairs and
handles an older renamed Hexadragon, Harpy/Mermaid's ambiguous previous
format with exact provenance, and two legacy settled returns on the
current lab. It never writes an input file. Unknown data still requires
proof. [Report QA](src/other-doll-reports/README.md) ·
[Save verification](src/unified-old-doll-upgrade/README.md).


## Middlesouth campaign checkpoint, Gold Pit and wider roster protection

A fresh desktop mGBA campaign reached native Reborn without the
accessory, ran to the Middlesouth field, saved through the game menu,
and reopened from the battery. The separate matched Giant Crab battle
now has English attack tickers and still awards 21 XP. The actual Gold
Pit failed report is English and retained its byte-identical save and
360 XP. The expanded stock audit found two more wrong-payload
restores; both are now refused, and seven known tags remain valid.
[Native replay evidence](src/gold-pit-coast-checkpoint/README.md).
