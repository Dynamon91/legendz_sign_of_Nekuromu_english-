# Guarded Reborn save lab

The earlier lab wrote the campaign first and then tried to save the Doll.
When both journal sectors were full, the campaign advanced while the
Doll record was missing. The new guard stages the authentic native DQR1
Doll **before** the campaign write. If it cannot safely do that, it shows
a Reborn-specific recovery screen and allows only a guarded restart.
It does not erase any sector to make room.

## Tested in desktop emulators

- **Full storage (mGBA):** Using the same full 32-record fixture, the
  earlier build advanced without creating the starter record. The
  guarded build refused the save and left all 128 KiB unchanged.
  Holding A did not confirm the restart; A+B was ignored; B went back.
  Confirming restart reopened the previous campaign at **2,918 XP**.
- **Clean cartridge (mGBA):** A new 128 KiB erased image reached Ally's
  first Reborn save with the same battery bytes as the unguarded build.
  The blank-lower-bank exception tests the entire lower bank and
  requires the known Sanyo 1M Flash ID after bank selection. Established
  cartridges use the existing TAKA and mirror guard.
- **Operation-boundary cuts (SkyEmu v4):** From separate battery exports,
  closed/reopened before the first Doll write, partway through the tag,
  partway through the body, immediately after publishing the Doll,
  and immediately after the first native campaign sector erase. All
  five reopened the previous field save with **2,921 XP**. Reopening
  changed none of the captured bytes. Before the native erase, every
  byte of the prior campaign bank was intact. After that erase, the
  native mirror still loaded the campaign. These are emulator flash
  command boundaries, not physical partial-sector erase tests.
- **Retry (SkyEmu v4):** With the complete matching key and exact
  programmed prefix, a partial body resumed into the same final battery
  as the uninterrupted run. A torn tag had no proven full key and was
  refused on this full-sector layout. A retry from an earlier published
  record generated different native Doll bytes under the same key,
  so it was safely refused rather than attaching the earlier Doll.
  A deliberately conflicting valid-checksum row was also refused.
- **Regression (mGBA):** The same ordinary Wind Lea return still wrote
  the exact previous result battery, including the 50-XP award.

![Full Reborn storage, the confirmation page, and the previous campaign reopening](../../preview/reborn-save-guard.png)

## Build

Start from [the six-page starter lab](../starter-doll-persistence/README.md)
ROM SHA-256 `cc86f16f0930fb069a122c11d94a912486b4f5ea050a740cb19b956469e40f7c`.
With Keystone, Pillow, and DejaVu Sans regular/bold installed:

```sh
python build_reborn_guard.py starter-six.gba guarded.gba
```

Output SHA-256:
`a22b24df8ad98f6714d6bb20845fc2fc750824a4b7195dac2c6bcfa1c856a857`.

The hook at the existing shared save dispatch receives the already
encoded Doll payload. It only stages this base starter when the three
native quest timestamps are zero and the starter identity is valid.
The native quest-return dispatch remains intact. It publishes only
after the body; it never replaces a committed conflicting row.
The recovery screens use the existing release-between-presses restart
flow and do not write to cartridge storage.

## Replay

No ROM, save, or emulator state is included. Work on disposable copies
with the same [mGBA runner and clock shim](../starter-doll-persistence/README.md).
Use the earlier Reset/Reborn test batteries from the legacy migration lab.

- `make_full_fixture.py <mGBA-reset> <mGBA-starter-battery> full.sav`
  builds the synthetic full journal. Name the earlier unguarded ROM
  `base.gba`. Use the earlier
  [Reborn replay](../title-reborn-check/replay_reborn.sh) for
  `full-before` (base ROM) and `full-final` (guarded ROM).
  Run `bash replay_full_warning.sh guarded.gba full.sav full-warning`
  for confirmation and Continue evidence. Replay both ROMs from the
  all-FF battery in `clean-base` and `clean-final`.
- On the pinned SkyEmu v4 source tree, copy `gba.h` into a scratch
  directory with `skyemu_v4_probe.c` from the
  [migration lab](../save-migration/skyemu_v4_probe.c), naming the latter
  `sky_cut_probe.c`. Run `prep_trace.py` against those local copies.
  Build with the same probe command, adding the SkyEmu source include
  directory. Pipe `reborn_inputs.py` from the
  [Reset/Reborn lab](../reset-reborn-english/reborn_inputs.py) into the
  instrumented probe at epoch `1797111200`. Run with the unguarded and
  guarded ROMs from the same SkyEmu reset battery in `baseline` and
  `guarded-sky`. This yields the five operation-boundary snapshots.
  Pipe `cold_cuts.py` into a new probe for each cut in `cold-<name>`.
  For each partial/published retry, run the normal Reborn inputs again
  starting from the captured battery in `retry-<name>`. Use
  `make_conflict.py guarded-sky/published.sav conflict.sav` for the
  separate bad-identity-data replay directory `conflict`.
- Replay the earlier genuine Wind Lea departure battery on this guard
  using `diary_return.sh` from the first-Auto-Quest lab and output
  directory `quest-return`. Use `verify_guard.py <SkyEmu-reset-save>
  <previous-Wind-Lea-result>` to verify these artifacts.

This does not reclaim dead starter storage or resolve a same-identity,
different-result retry. The public patch, mobile, and real hardware remain
unchanged or unverified.
