# Reset Doll lab: settled records

**Developer-only experiment.** The public patch has not changed. Use
only disposable save copies. Fresh Reborn after this reset, interrupted
reset behavior, and mobile emulators have not been verified.

## Reproduced in mGBA

The earlier lab reset cleared the pending quest journal, but its two
post-return Doll records remained valid. A full relaunch with no running
quest could still load the old Level 20 Doll, undoing the visible reset.

The revised lab extends the exact reset-template path that already clears
the pending quest journal. It marks each valid, committed `DQS1` record
invalid by clearing the first magic byte. The remaining bytes stay in
place, but the normal reader can no longer load that Doll. The new path
does not erase any additional flash sectors.

| Native choice | Result |
| --- | --- |
| No at “Are you sure?” | Entire 128 KiB save remained identical. The restored Doll could start Auto-Quest after reopening. |
| No at “Ready to reset?” | Entire 128 KiB save remained identical. |
| Yes through “Ready to reset?” | Existing quest-journal reset matched the prior lab. Both completed records were invalidated. Campaign sector bytes were unchanged and Continue loaded the same field. |
| Reopen after confirmed reset | The old Doll stayed blank and the native ownership check rejected it. The save stayed unchanged. |
| Reset with mixed data | The two valid records were invalidated; unfamiliar data, an invalid-checksum record and an uncommitted record were left byte-for-byte unchanged. |

With the two-entry fixture, exactly two bytes differed from the previous
lab's reset output: the commit bytes at 0x1D000 and 0x1D100. The normal
campaign and pending-journal bytes matched. This is data invalidation
for gameplay, not secure deletion.

## Build and test

With Python 3 and `keystone-engine==0.9.2`, supply the exact cumulative
Windhome Alternate Diary Preview ROM to `build_lab.py`. The output is a
new experimental ROM. The builder does not touch any ROM or save in place.
`replay_reset.sh` contains the controller trace. With the same project's
mGBA libretro runner and clock shim, its three choices are `cancel`,
`late-cancel` and `confirm`. Use a fresh process for every tested branch.
`verify_reset.py` compares the clean fixture and six generated battery
files, including cold reopens. No game ROM, save or save state is included.

## Before release

Tombstones use up slots; there is still no automatic reclamation or
user-facing write-failure warning. The lab has not proved that every
settled record is invalid after power loss during a reset, and the tester
must not take the native “Doll reset” prompt as proof in a storage-failure
case. Add safe reclamation and failure reporting, then verify fresh Reborn,
other save slots, another emulator core and a phone app.
