# Skeleton Doll persistence and Wind Lea English

The first-slot identity check works for a second species without changing
ownership rules. Native field Reborn named a Skeleton, and a battery-only
restart restored that exact Doll. In a separate mixed-record control with
a valid Hexadragon record still present, **mGBA and SkyEmu v4** both
loaded the Skeleton, not the Hexadragon, and left both records unchanged.

The mGBA Wind Lea run used three separate battery-only launches for
departure, timed return and reopen. It awarded **55 XP and a Magnifier**.
The updated Doll and **55 total XP** survived the last restart without an
extra reward or any writes during that reopen.

The input for Reborn itself is an older native Skeleton scene checkpoint
after the virtual profile had already been selected. This verifies
persistence and the native first-slot handoff, not a new game with a
Skeleton starting option or automatic replacement of an existing
campaign's main Doll. The prologue's native Hexadragon route is
unchanged. Other species, multiple independently authored save slots,
and mobile builds are still open.

## Localization

- Two previously Japanese responses after nickname entry now read
  naturally in sentence case. The live eight-character name still
  appears in the first message; no script control positions changed.
- Four verified Wind Lea variants (late boss, encounter, win, ending)
  use the polished diary font at the original 240×160 size. Existing
  palette variants and glyphs are retained. Earlier diary lines in the
  same Skeleton run still contain Japanese.
- The nickname results were byte-identical. The English diary returned
  the same 55 XP, Magnifier and campaign bytes; only bytes inside the
  encoded returned Doll and its checksum differed between the replays.
  The English build also restored its own exact updated record on cold
  reopen and did not add XP again.

![Native Skeleton naming, diary, and reward](../../preview/skeleton-doll-cycle.png)

## Build and test

Start with the exact [retired journal reuse lab ROM](../reborn-retired-reclaim/README.md)
SHA-256 `11709afed1f01e5798b99209837e82b2993d48269bb4ee1694ab6a53d39e7155`.
Use Python 3, Pillow, and the same DejaVu Sans Bold file as the earlier
Wind Lea lab.

```sh
python localize_skeleton.py current.gba skeleton-english.gba
python localize_skeleton_diary.py ../first-auto-quest-from-reborn/wind_lea_first_diary.py \
    skeleton-english.gba skeleton-full-lab.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
```

The two outputs are
`1cf9d3487b26d8ec22cb6a44011bb0293bbb42349b6b73002127bb367aa1dccf`
and `1b69ea5712f4853a9df1b85368e953cff94f6c02ea361e3b692526c3519677d2`.

Use the existing pinned mGBA harness, RTC shim, `telemetry.py`,
`diary_return.sh` and `menu_returned.sh` from the earlier labs.
The archived private starting scene is `bonus3150.state` from the
earlier Reborn Training Bonus QA; the seed is the verified
`retired-reclaim-first-hatch.sav`. No ROMs, batteries or states are
distributed here.

```sh
bash replay_skeleton_hatch.sh current.gba retired-reclaim-first-hatch.sav bonus3150.state skeleton
bash replay_skeleton_hatch.sh skeleton-english.gba retired-reclaim-first-hatch.sav bonus3150.state skeleton-english
ln -s current.gba lab.gba
QUEST_TEST_EPOCH=1797111200 bash menu_returned.sh skeleton-cold loadbattery skeleton/end.sav
QUEST_TEST_EPOCH=1797111200 bash first_quest.sh skeleton-depart loadbattery skeleton/end.sav
TEST_ROM=current.gba bash diary_return.sh skeleton-return skeleton-depart/end.sav
QUEST_TEST_EPOCH=1797112000 bash menu_returned.sh skeleton-reopen loadbattery skeleton-return/end.sav
python make_mixed_control.py skeleton/end.sav retired-reclaim-first-hatch.sav skeleton-with-hexa.sav
QUEST_TEST_EPOCH=1797111200 bash menu_returned.sh mixed-cold loadbattery skeleton-with-hexa.sav
TEST_ROM=skeleton-full-lab.gba bash diary_return.sh skeleton-english-return skeleton-depart/end.sav
ln -sfn skeleton-full-lab.gba lab.gba
QUEST_TEST_EPOCH=1797112000 bash menu_returned.sh skeleton-english-reopen loadbattery skeleton-english-return/end.sav
```

Use the earlier SkyEmu v4 probe (upstream commit
`36771a16bfde7eb5c1c0315877b5e465e6f38858`) to replay the same mixed save:

```sh
mkdir sky-skeleton
(cd sky-skeleton; python ../replay_skeleton_sky.py | ../sky-probe ../skeleton-full-lab.gba ../skeleton-with-hexa.sav 1797111200 > log)
python verify_skeleton.py
```

The [release checklist](../../RELEASE_CHECKLIST.md) distinguishes checked
lab work from unfinished whole-project milestones. Public patch unchanged.
