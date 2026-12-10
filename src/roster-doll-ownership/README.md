# Griffin and Werewolf: species-bound Reborn saves

Two independently hatched test Dolls named Ally produced the same
previous 32-byte checkpoint key but different original encoded data.
Loading only the Werewolf record for a Griffin campaign on the previous
build put the Werewolf into the Auto-Quest scene. That was a live
collision, not just overlapping bytes in a static table.

The lab now binds the record to the saved native creature index.
The old key's constant first-slot token is replaced with a tagged
16-bit value; the nickname, native serial, owner, raw link record,
checksum cover and slot layout are unmodified. The binding is to the
actual saved creature field, **not HP or randomized stats**. Griffin
and Werewolf got distinct tagged keys at the same nickname, native
serial and owner. Native approval and coin selection are unchanged.

## Tested

- In **mGBA and SkyEmu v4**, a battery holding both valid records
  restored the correct Doll for both campaigns. All cold test batteries
  were unchanged. In mGBA, the wrong-species-only and untagged-only
  inputs yielded no link record rather than a different creature.
- Actual **Werewolf Reborn with 100 coins** completed without spending
  coins. A separate disposable 99-coin RAM control reached the stock
  threshold rejection. This was not a new game with a different default
  starter: both tests used the existing field Reborn command.
- Each Doll completed the native Wind Lea loop through cold departure,
  return and reopen in mGBA. Each run retained **55 XP and a Magnifier**;
  a second reopen kept the exact updated record and did not publish the
  reward again.
- Fresh Hexadragon still writes its new tagged checkpoint. A separate
  Skeleton hatch and cold Continue verified the new key for Skeleton.
- Four naming responses are now English, with variable nicknames
  intact. The UI text still fits in the native two-line window.
- **Open visual issue:** the diary displays the correct Griffin or
  Werewolf sprite, but the post-reward showcase still displays a
  Hexadragon. The persistent record, Auto-Quest sprite and reward were
  correct. Do not mark the entire roster or graphics milestone done.

![English nicknames and native cold boot for both Dolls](../../preview/roster-doll-ownership.png)

## Compatibility

Untagged earlier DQR checkpoints cannot prove which species owns them.
The current lab leaves their bytes in place and does not restore them
as first-slot Dolls. Existing native pending/settled journal paths are
unchanged. Safe migration of old DQR data, form transitions before the
first quest, multiple campaign slots, remaining profiles, mobile and
physical hardware are open. The public patch has not been replaced.

## Build and replay

Input is [the Skeleton Wind Lea lab](../skeleton-doll-cycle/README.md)
`1b69ea5712f4853a9df1b85368e953cff94f6c02ea361e3b692526c3519677d2`.
Use Keystone 0.9.2, the pinned mGBA harness, RTC shim and prior replay
scripts; no game ROM, battery or state is part of this source.

```sh
python build_species_key.py skeleton-full-lab.gba species-bound.gba
python localize_roster.py species-bound.gba roster-english.gba
```

Intermediate: `1d78e51ba8dd56756915d39d2d3fec320fb301df77ea046b3a520cbecc13d40f`.
Final: `9a7a7542fd8e9ade2b5f8c282cb9693d7409b00ad5e87e564c1799be91bdee93`.

Use the prior authentic field Skeleton battery as `seed.sav`:

```sh
bash hatch_profile.sh griffin seed.sav 2,11
bash hatch_profile.sh werewolf seed.sav 2,4
TEST_ROM=roster-english.gba bash hatch_profile.sh griffin-english seed.sav 2,11
TEST_ROM=roster-english.gba bash hatch_profile.sh werewolf-english seed.sav 2,4
bash replay_roster_checks.sh
```

- For the 99-coin control, run `open_reborn.sh open seed.sav` and
  `coin_control.py open/ready.state below.state`. With fixed epoch
  1797111200, load that snapshot in the new lab; at frame 20 press
  A+Select+Up and release at 140. Save the frame-500 snapshot as
  `below-final.state`. This is the only input whose coin count is edited.
- For SkyEmu use the pinned v4 probe and
  [the previous cold script](../skeleton-doll-cycle/replay_skeleton_sky.py)
  at epoch 1797111200 with the two mixed batteries, from their own
  output directories `sky-new-mixed-griffin` and `sky-new-mixed-werewolf`.
- Run the existing [Reborn replay](../title-reborn-check/replay_reborn.sh)
  from a fresh erased buffer in `hexa-regression`; and the
  [Skeleton replay](../skeleton-doll-cycle/replay_skeleton_hatch.sh)
  from its earlier native scene in `skeleton-regression`. The latter
  can be checked with a separate cold replay from the resulting battery.
- `verify_roster.py` checks the native buffers, guarded negative
  results, and battery-only reward chain.

See the [release checklist](../../RELEASE_CHECKLIST.md).
