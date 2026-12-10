# Harpy and Mermaid: class-2 checkpoint separation

Harpy hatches at 150 coins, Mermaid at 200. Native Reborn labels and
sprites remain unchanged; neither gate spends coins. In matched
mGBA controls, each selection denied one coin below threshold and
granted exactly at threshold. The test starts from a copied
100-coin Middlesouth fixture and changes only the disposable
emulator RAM wallet before invoking the native in-game selection.
Below-threshold controls verify denial of the selected profile, not
that the native default Reborn result is blocked.

## What was wrong

The saved field at offset +88 is a **class**, not a unique creature
identifier. Harpy and Mermaid both set it to 2. Two genuine native
hatches used the same nickname, owner, and serial, and published the
same old DQR1 key 0x8002 despite different encoded 128-byte payloads.
A cold boot on the previous lab with the swapped row restored the
wrong payload in both directions. The map sprite still reflects the
campaign, so that sprite alone cannot test payload ownership.

The identity routine now checks class 2 against the native actor byte
at +40. Harpy 0x56 uses 0x8256; Mermaid 0x18 uses 0x8218. These
tags are disjoint from all existing 0x8000–0x80ff keys. Untested
class-2 actors do not receive a key. The layout, payload, checksum,
full serial, nickname, owner, and existing non-class-2 keys remain
unchanged. Old ambiguous 0x8002 rows are not guessed or erased.
No general proof of uniqueness for remaining classes is implied.

## Verified outcomes

- Native Reborn: Harpy 149/150, Mermaid 199/200 control pairs.
  Expected selected species at threshold and no coin deduction.
- Cold Auto-Quest: both desktop mGBA and SkyEmu v4 selected the
  exact correct row even with the opposite new record and an
  older 0x8002 row in the same battery. Opening the quest interface
  left those batteries byte-identical.
- Wrong-only and ambiguous old-tag-only controls were refused in
  desktop mGBA; the batteries stayed unmodified.
- Separate desktop mGBA processes for departure, Wind Lea return
  and a final cold reopen preserved Harpy's 50 XP/no item (native
  failed encounter) and Mermaid's 55 XP plus Magnifier (native
  clear); no duplicate reward. Updated Doll records matched the
  stored settled checkpoint, and balances stayed 150 and 200.
- Verified native 240×160 screenshots of the named Reborn, cold
  quest interface, reward card and correct post-reward showcase
  for both profiles. Other journal and diary text can still contain
  Japanese. No mobile test or full-campaign verification.

## Reproduce

Build from Wind Lea lab ROM SHA-256
`74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9`
with Keystone 0.9.2:
```sh
python build_split_class_two.py reward-actor.gba split-class-two.gba
# SHA-256 e3112020d26ce9f85ab37d1cf8b7d2764bab1de7c763e1794bdaca80098e89de
```

Layered ROMs require the guarded `--layer` flag; use it only if other
independent patches did not edit the identity bank or its entry hook.
From a new temporary directory with copies of these scripts, the
pinned Linux `mgba_libretro.so` and `fixed_rtc.so`, run
`prepare_wallet_replay.py <prior telemetry.py> <prior hatch_profile.sh>`
as found in the prior Wind Lea and roster labs. Use the private native
Skeleton Middlesouth battery (SHA-256
`6c77f52432ccac9e7ef20b8919661f98e2a4e2eb2596ef8ac86e6d2da39fcfae`).
For each row, invoke
`TEST_ROM=ROM bash hatch_wallet.sh OUTPUT SEED BUTTONS QA_COINS`:

| ROM | Output dirs | Buttons | QA coins |
|---|---|---|---|
| reward-actor.gba | harpy149, harpy150 | 2,10,4 | 149, 150 |
| reward-actor.gba | mermaid199, mermaid200 | 2,5 | 199, 200 |
| split-class-two.gba | newHarpy149, newHarpy150 | 2,10,4 | 149, 150 |
| split-class-two.gba | newMermaid199, newMermaid200 | 2,5 | 199, 200 |

Run `make_class_two_controls.py` and the existing `roster_cold.sh`
with `cold-$case loadbattery "$PWD/$case.sav"` for its eight output
fixtures. Use the original build for old-cross, the patched build
for new cases. Rerun the two new mixed fixtures in SkyEmu with
`replay_skeleton_sky.py`, yielding sky-harpy and sky-mermaid. For
both mixed fixtures run the prior `first_profile_quest.sh` (outputs
depart-harpy and depart-mermaid), then `diary_return.sh` on those
completion batteries, then cold-check the returns using
`QUEST_TEST_EPOCH=1797112000`. Use the filenames in `verify_class_two.py`
and run `make_class_two_preview.py` if needed. Do not publish any
ROM, battery, state, or raw RAM file.

![Native Harpy and Mermaid Reborn, cold ownership and Wind Lea rewards](../../preview/harpy-mermaid-ownership.png)
