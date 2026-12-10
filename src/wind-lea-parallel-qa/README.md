# Wind Lea: entrance, layout and Auto-Quest report polish

This is a combined lab checkpoint, not a replacement for the public BPS.
The [Harpy/Mermaid checks](../class-two-doll-ownership/README.md) are an
independent save-ownership fix included in this build.

## Visual and localization changes

- The native return entrance now resolves the same active first-slot
  actor as the diary and the earlier fixed post-reward showcase.
  The original path is retained for explicit actors, other scenes,
  and a nonmatching or unsupported record.
- The entrance used a second, separate Hexadragon fallback in its
  small portrait space even after the large actor was correct.
  In the dynamic returning-partner dialogue only, the native blank
  portrait transition now replaces this incorrect fallback for
  verified non-Hexadragon returns. The nameplate, dialogue box and
  correct animated in-game actor remain visible. Explicit character
  faces and the Hexadragon control stay unchanged.
- Localized 30 Wind Lea diary records through 38 references, including
  alternate duplicate rows, using seven native color themes.
  Native implicit wraps, explicit breaks, terminators, and all old
  glyph assets are preserved. The builder checks empty glyph-bank
  growth and no translated line wider than 115 pixels. Native
  240×160 screenshots were checked for glyph placement and line fit.
  This was a targeted localization pass, not a complete JP-text audit.

![Correct entrances, English diaries and unchanged Wind Lea rewards](../../preview/wind-lea-combined.png)

## Verified paths

Griffin and Werewolf now show correct native actors on arrival and
again after their reward. Both keep 55 XP and a Magnifier in mGBA.
SkyEmu v4 traced native actor 0x0e for Griffin and 0x0a for Werewolf
at both transitions in the entrance-only build; the complete
combined Griffin replay also exercised both transitions. Hexadragon
and Skeleton completed their paired mGBA control returns. The
localized-only run matched both output batteries exactly; in the
combined build current campaign banks and earned rewards still match,
but the game can reroll its next-trip setup during sync. Unrelated
records are unchanged.

The combined Harpy and Mermaid builds again picked the correct
payload from a mixed save, then completed a Wind Lea cycle and
cold reopen (50 XP/no item for Harpy's failed encounter; 55 XP and a
Magnifier for Mermaid; no coin deductions or duplicate awards).
The separate class-2 lab also verified both in SkyEmu cold ownership.

## Reproduce

From the [post-reward Wind Lea build](../wind-lea-return-actor/README.md)
`74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9`:
```sh
python build_entrance.py reward-actor.gba entrance.gba
python localize_early_quest_diary.py ../first-auto-quest-from-reborn/wind_lea_first_diary.py \
    entrance.gba localized.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
python build_diary_portrait.py localized.gba localized-portrait.gba
python ../class-two-doll-ownership/build_split_class_two.py localized-portrait.gba combined.gba --layer
```
The SHA-256 values are:
- entrance: `d67f7221c380c5cf247678b7d506054d17c0f924bd67b145f0ca2ed8460677d8`
- localized: `6723c091b0dccf12a149bcaf0a60297e586245fc4c126df5fe03866881d62088`
- localized and portrait: `d72a5a4ec598938c458e4887b1a3be955ae1fff7151b58c0348a90c6784ccd1b`
- combined: `a9c31ef59894478cba4de1343c3fdbe9e569f06a0599a9b97782dccda67e4f2d`

With pinned mGBA, `telemetry.py` and the fixed RTC shim, run
`bash diary_entrance.sh PREFIX DEPARTED_BATTERY ROM` from the replay
directory to catch the arrival phase and normal result frames. Use
`{griffin,werewolf,skeleton,starter}-stock` for the post-reward base
and `…-combined` for the new build. For Harpy/Mermaid, start with the
class-2 mixed saves and departure fixtures. Reopen using the prior
`roster_cold.sh` (epoch 1797112000) and the actual combined return
batteries. `python verify_wave.py CLASS_TWO_CONTROL_DIR` checks the
labels, widths and runtime saves. No ROM or personal save is in the repo.
