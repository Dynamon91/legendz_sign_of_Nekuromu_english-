# Virtual Doll roster identity audit

This layer protects the seven validated Virtual Doll profiles from accepting
another native form's checkpoint. It does not expose a new Doll, re-key existing
records, touch physical Reborn or original campaign save logic, change native
eligibility, or alter coin thresholds, stats, quests or localization.

## Findings

BLVJ rev. 0 contains 105 usable selector entries: 88 direct accessory IDs and 17
regional ID/region pairs. These select 82 initializer rows across eight save-slot
classes. Class alone is not unique. Even the saved actor/class/actor-metadata
tuple is insufficient: accessory IDs 01 and 03 select native initializer rows
0f and 10; both save actor 0f, class 7, metadata 04. Their differing initializer
bytes are editable starting stats, not immutable identity. Also confirmed ID 0a
uses actor 19/class 4, sharing the class of tested Gargoyle (actor 1f).

Run `python audit_stock_roster.py /private/path/clean.gba > stock-roster.tsv`
to generate the local audit. Native selector table offsets are 0x64970c (direct)
and 0x649870 (regional); initializer at 0x3c0e40, 44-byte stride.

## Build and verification

With Python and keystone-engine, execute `python build_supported_roster_keys.py roster-final.gba guarded.gba`.
Pinned input SHA256 starts ebd020ab; output SHA256 is
a4146c61132a0090bb24499e83c9d0ced78027c265d7c758fa8fcdb7a4b148fa.
For layering, `--layer` relaxes whole-ROM pin only; the builder still requires
the entire original identity bank and entry hook to match.

The audit used the existing roster and campaign harnesses with mGBA libretro
SHA256 1ef09bf0aa2f21be62c487b8a9c102e5629d4dbc1f971fdc956819f71c45e479,
Pillow, fixed RTC epoch 1797111200/UTC, and copies of private batteries.
Run `prepare_actor_replay.py ORIGINAL_TELEMETRY.py telemetry.py` in a new
scratch directory with the core/RTC harness. `hatch_audit.sh ROM DIR SEED
BUTTON_MASK COINS` runs native field Reborn with the native selector.
For the field route we used the private 128 KiB Skeleton practice battery
(`skeleton-first-hatch.sav`, SHA256
6c77f52432ccac9e7ef20b8919661f98e2a4e2eb2596ef8ac86e6d2da39fcfae) and a
wallet override on its in-memory copy only; the original save was never edited.
Use the established field hotkeys and respective documented thresholds. Cold
routes use `TEST_ROM=ROM bash roster_cold.sh DIR loadbattery SAV`. The basic
Hexadragon uses the separate native fresh campaign and starter cold replay
harnesses already used in the campaign tests.

To reproduce collisions, `make_qa_templates.py` generates throwaway images
that change only Gargoyle's requested native Doll header; play its usual
optional-Reborn route at 300 coins on each eligible copy. QA images still
execute the stock story eligibility and initializer. `make_roster_collision_controls.py`
then makes two private cold-test batteries using two different genuine native
hatches apiece: Yeti-lab and Gargoyle (class 4), and accessory 01 and 03 (class 7).
Existing unguarded logic accepted the other Doll's entire encoded payload even
though it did not match the saved campaign's native form. Guarded logic
declined both, preserved all battery bytes, and left each unverified form's
native route intact without assigning a virtual journal identity. The seven
known profiles retained their exact tags and cold-loaded their original data.

`verify_roster_guard.py /private/path/old-hexadragon.sav --runs ...` checks the
nine native-positive or collision-negative traces bit-for-bit. No emulator
state, battery, original ROM or QA-derived ROM should be published. These
results cover desktop mGBA only and do not establish wider roster or mobile
compatibility.
