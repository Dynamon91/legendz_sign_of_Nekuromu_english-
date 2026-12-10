# Wind Lea: Harpy, Mermaid and Gargoyle reports

Adds English to 44 native diary records through 52 table references
(29 distinct text translations plus stock repeats). This covers the
sampled Wind Lea Harpy failure and Mermaid/Gargoyle clear paths, not
every randomized diary path or other region. The existing reward card
text was already English and has not been replaced.

The entrance now uses the same native portrait as the later map
conversation for all seven tested virtual profiles, instead of leaving
the mismatch area blank. The stock ties are Werewolf 0x1fe, Griffin
0x202, Mermaid 0x20c, Skeleton 0x212, Gargoyle 0x213 and Harpy 0x24a.
Bounds and the verified active first-slot identity checks still apply.
Untested actor forms keep the blank fallback, and Hexadragon keeps its
original portrait. The small red-haired Harpy on this report is the
native actor form and has its matching native portrait.

![Native portraits and readable English diary samples](../../preview/three-doll-reports.png)

## Verified

- The localized-only mGBA returns matched the old lab batteries
  byte-for-byte on the three tested routes. The merged visual and
  text build still matches the native campaign bank; Harpy's later
  native next-trip randomness can change, which is not the reward.
- Harpy's failed encounter awarded 50 XP and no item. Mermaid and
  Gargoyle each received 55 XP and a Magnifier. All three kept the
  exact updated Doll payload and wallet after a cold mGBA reopen and
  received no second reward. [Gargoyle's separate cold/gate tests](../gargoyle-roster/README.md)
  also verified the exact hatch in SkyEmu v4.
- Line and stop codes, input slots, original glyph assets, and seven
  theme palette pointers were preserved. One bank moved to verified
  erased ROM space to fit its new English glyphs. Native 240×160
  screenshots were checked for legibility and clipping. The native
  vertical scroll still slides text through the viewport boundary.

## Build and replay

From the [combined Wind Lea lab](../wind-lea-parallel-qa/README.md)
`a9c31ef59894478cba4de1343c3fdbe9e569f06a0599a9b97782dccda67e4f2d`:

```sh
python localize_other_doll_reports.py ../first-auto-quest-from-reborn/wind_lea_first_diary.py \
  combined.gba all-reports-en.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
python build_matching_portraits.py all-reports-en.gba roster-final.gba
```

Text-only SHA-256 `11a1029890f1e80dad87d1a3002295bb017de3c85eeb8ee7a21172f6e83b1db6`.
Merged SHA-256 `ebd020abce30d6264b54dde0dac2e97768a218a986121e829420ca60ed56efd3`.
Use the pinned desktop tools, save fixtures, RTC epochs and
`diary_entrance.sh` from the linked profile and combined labs.
Run with outputs named `{harpy,mermaid,gargoyle}-final`, and follow with
`roster_cold.sh` for `{harpy,mermaid,gargoyle}-final-reopen`.
The four earlier roster controls use the portrait helper with the
Harpy/Mermaid-only text candidate (or use the fully combined ROM),
with outputs `{griffin,werewolf,skeleton,starter}-match`.
Then run `python verify_other_reports.py combined.gba roster-final.gba
PRIOR_COMBINED_REPLAYS GARGOYLE_GATE_REPLAYS`. No ROMs or personal save
files are part of this source. The public BPS is unchanged.
