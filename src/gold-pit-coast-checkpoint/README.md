# Gold Pit report, battle cues and Middlesouth campaign checkpoint

This is a combined lab checkpoint; the public BPS is unchanged.

## Tested in desktop mGBA

- **Campaign:** a blank battery reached native Reborn without an
  adapter, then the original opening route reached Middlesouth. A
  native field battle was followed by the game's own Save command and
  a cold Continue. The native party record, 100-coin total and campaign
  location persisted. Neither debug flags nor story edits were used.
  The replay stops at Middlesouth; it does not certify the boat to
  Marinova or any later chapter.
- **Battle language:** the player and enemy attack tickers now use the
  native name substitution followed by “attacks!” in English. Separate
  matched mGBA replays of a Giant Crab battle showed both full tickers,
  the same 21 XP and exactly matching campaign memory after the battle.
  The native horizontal scrolling is unchanged. The Giant Crab proof
  starts from a real battle checkpoint, separate from the continuous
  Middlesouth save route, whose encounter can vary with timing.
- **Auto-Quest:** translated five observed Gold Pit failure-report
  pages. A genuine separate battery-only return gave 360 XP, no item
  and level 19 in both builds, with all 131,072 battery bytes identical.
  Verified actual cyan diary glyphs and preserved the original seven
  theme banks, control markers and line breaks. The tested Windhome
  report was already English and did not need rewriting.
- **Identity protection:** the separate [roster audit](../stock-roster-identity/README.md)
  proved two additional wrong-Doll restores. The guarded version
  retains the seven verified tags and refuses unverified actor/class
  pairs without touching native Reborn or the story.

![Native Reborn, cold campaign, battle tickers, and the localized Gold Pit report](../../preview/gold-pit-campaign-checkpoint.png)

## Build

Start from the [other Doll report lab](../other-doll-reports/README.md) ROM
SHA-256 `ebd020abce30d6264b54dde0dac2e97768a218a986121e829420ca60ed56efd3`:

```sh
python localize_gold_pit_diary.py ../first-auto-quest-from-reborn/wind_lea_first_diary.py \
  roster-final.gba gold-pit-en.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
python localize_attack_cues.py gold-pit-en.gba attack-gold.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
python ../stock-roster-identity/build_supported_roster_keys.py attack-gold.gba integrated.gba --layer
```

Gold Pit text only SHA-256 `2f77590a9cc9a2f00c3293fc245b401c3b842489b24ddff8bdbfd06505fcebdf`.
Merged lab SHA-256 `6278a146890506b15fe3f1893d4a8ebd1568941cfe59fb1a8bdb69cf6dbb7ff6`.

Use the pinned desktop core, `telemetry.py`, fixed RTC shim, and
`replay_reborn.sh` (using the telemetry harness as `replay.py`) with a
128 KiB erased battery. Then run `replay_coast.py ROM fresh/end.sav coast`
followed by `cold_checkpoint.py ROM fresh/end.sav coast`. The latter
recombines the unchanged upper bank ONLY for this field fixture if
mGBA exports just the native 64 KiB bank. It does not repair arbitrary
partial saves. Run `replay_attack_fixture.py ROM coast/fight-06.state out`
against the real pre-attack Giant Crab fixture on each build; an
unmodified earlier replay can supply that checkpoint. For Gold Pit,
reuse the genuine mining departure battery with `diary_return.sh`
in separate baseline and comparison runs at epoch 1796934570. See
`verify_coast_checkpoint.py` for the expected output names and byte
comparisons. No ROMs, batteries or save states are distributed.
