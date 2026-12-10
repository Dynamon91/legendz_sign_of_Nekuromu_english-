# Gargoyle: Reborn and complete Wind Lea follow-through

Verified on the combined lab image, SHA-256
`a9c31ef59894478cba4de1343c3fdbe9e569f06a0599a9b97782dccda67e4f2d`.
No production code change was needed.

- The existing selector (Select+L+Down when confirming Reborn) denied
  Gargoyle at 299 coins and granted him at 300. Both were matched tests
  on the same eligible, copied Middlesouth fixture; only the disposable
  emulator RAM wallet was set for each boundary. A positive grant reached
  real native Reborn with the native Gargoyle sprite and nameplate. It did
  not spend coins. At 299 the selected profile was denied; the original
  fallback was not modified.
- At the same 300 coins the selector was not invoked when only its existing
  Reborn eligibility flag was cleared immediately beforehand
  (`02036302 & 0x20`). This control was synthetic, RAM-only, and stopped
  before naming; the dumped battery was byte-identical to the source.
  It verifies the actual shared gate but does not map the exact campaign
  event that sets the flag. The positive tests did not edit this flag or
  any other story data.
- Gargoyle's actor is `0x1f`, saved class is 4, and its journal tag is
  `0x8004`. Desktop mGBA and SkyEmu v4 both cold-loaded the exact encoded
  Doll payload from the hatch. Opening Auto-Quest did not write the
  battery in either core.
- A separate mGBA departure, Wind Lea return, and cold reopen kept 300
  coins, 55 XP and a Magnifier. The native payload matched the settled
  DQT row after reboot, with no duplicate reward. The arrival full sprite,
  later diary-map portrait, and post-reward showcase all depict Gargoyle.
  The earliest arrival text boxes have no left portrait; there is no
  substituted wrong species in those frames. Separate diary-text QA
  found Japanese in the base trace; this gameplay verification doesn't
  certify diary localization or a full campaign.

## Reproduce

Use the private genuine Skeleton Middlesouth battery (SHA-256
`6c77f52432ccac9e7ef20b8919661f98e2a4e2eb2596ef8ac86e6d2da39fcfae`).
In a new temporary directory with pinned Linux `mgba_libretro.so` and
`fixed_rtc.so` use the prior lab telemetry and native hatch script:

```sh
python prepare_gargoyle_replay.py prior/telemetry.py prior/hatch_profile.sh
export TEST_ROM=/absolute/path/to/combined.gba
bash hatch_wallet.sh gargoyle299 "$SEED" 2,10,5 299
bash hatch_wallet.sh gargoyle300 "$SEED" 2,10,5 300
bash gargoyle_no_eligibility.sh "$TEST_ROM" "$SEED"
bash prior/roster_cold.sh cold loadbattery "$PWD/gargoyle300/end.sav"
bash prior/first_profile_quest.sh depart loadbattery "$PWD/gargoyle300/end.sav"
bash prior/diary_return.sh return "$PWD/depart/end.sav"
QUEST_TEST_EPOCH=1797112000 bash prior/roster_cold.sh reopen loadbattery "$PWD/return/end.sav"
```

Cold-run the same fresh hatch using the existing SkyEmu probe and
`replay_skeleton_sky.py` at epoch 1797111200 with outputs in `sky`.
Run `python verify_gargoyle.py "$SEED"` against those captures. To reproduce
the preview, run the return replay once more with its capture cutoff
increased to 10800, into `return-captures`; compare both final batteries
before running `make_gargoyle_preview.py`. Do not publish any ROMs,
save files, states or RAM captures. No phone or real-hardware test.

![Native Gargoyle gate, report and reward checks](../../preview/gargoyle-roster-proof.png)

The [follow-up report lab](../other-doll-reports/README.md) localizes the
tested report and uses the already verified map portrait in the earlier
arrival panel as well.
