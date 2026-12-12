# Single battery file: unmodified SkyEmu v4 backend

The official SkyEmu release includes a native Android build:
https://github.com/skylersaleh/SkyEmu/releases/tag/v4.
The Android APK was not run in this environment. These are Linux results
from its tagged, unmodified shared GBA core and file I/O, not touchscreen,
storage permissions, or Android lifecycle checks.

Inputs: guarded Rooth integrated ROM SHA-256
c9b25a1602663384e9fa5fdbd18e91fd8feec70e24420da5cbf1d54bf80dd630;
real native mGBA 128 KiB returned Wind Lea save SHA-256
89015471d2f78bd16aa3e0b83a87c241cb9da056de8ee30237bbf3d363af6a26;
real native 64 KiB Lakeside SHA-256
ed318826165b1018b37388d51d3c3b41ad95ed9e9d9532ba5d2341258adcd5cf.
No physical adapter, memory injection, save state or custom core was used.

Use upstream v4 commit 36771a16bfde7eb5c1c0315877b5e465e6f38858. Build:
```sh
cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 \
    -I SkyEmu/src sky_disk_probe.c -lm -o sky_disk_probe
```
The tiny probe invokes the actual `gba_load_rom` / `gba_tick` and uses the
upstream file writer only after the native dirty flag and correct FLASH backup
type, as in `se_write_save_to_disk` in the Android-shared `main.c`. Feed the
controller replay commands at TZ=UTC and the pinned fixture epochs. The
`sb_save_file_data` writer uses `fopen(...,"wb")`, so this does **not** certify
power loss while an Android or desktop frontend is writing its disk file.
The game journal's flash-transaction tests do not guarantee frontend or OS
durability; retain a backup.

- Native 128 KiB loads without truncation. A normal in-game Save produces
  one ordinary .sav, and its entire upper bank is byte-for-byte unchanged.
  Cold Continue retained 76 XP and no active quest. Reopening did not require
  a conversion, recovery screen, secondary file, or custom core.
- Native Auto-Quest again recognized the same Doll and accepted Wind Lea.
  The second departure changed exactly one upper-row slot (DQM2 at 0x1b100).
- A real older 64 KiB battery opens and keeps its native campaign, but the
  SkyEmu loader zero-pads its missing upper bytes. The one-time copy-only
  preparation fills that bank with erased FF; the corresponding Lakeside
  screenshots are pixel-identical. An older save with no recorded Doll cannot
  restore that Doll. New games without a battery file start with FF by default.
- All sampled campaign bytes in sectors 0x0000–0xe000 are occupied in all 50
  64 KiB campaign saves. 0xf000 is visibly blank in those snapshots, but this
  does not prove stock code never uses it. One observed spare sector is
  insufficient to guarantee safe automatic dual-sector reclamation.

For a new playthrough, use an ordinary .sav with the stock Save menu, then
Continue after reopening. On a copied 128 KiB import, verify the expected
same-basename .sav path; the app first looks beside the ROM, and otherwise
uses the configured save path. A new playthrough needs no import step.
Mobile app storage and pause/quit flush remain to be tested physically.

Full second cycle: a cold restart while the quest was pending ran the normal
diary and credited 50 XP (76 → 126). The native return changed exactly one
additional upper-row slot (DQT1 at 0x1d200), then ordinary file output saved
the new 128 KiB result. The next restart showed 126 XP and no active quest,
left the save clean, and did not add another reward.
