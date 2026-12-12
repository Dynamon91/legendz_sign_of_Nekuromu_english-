# RetroArch 128 KiB save compatibility (development only)

Tested **actual Linux desktop RetroArch 1.21.0** at git `baee906ef35b99283f9a1a060a2ce5ac86159b63` with headless drivers. The original repo test saves were not opened for writing. The exact guarded game candidates were:

| ROM SHA-256 | CRC32 |
|---|---|
| e1ac0397a7f0dc3958277d32c9df6fe05bd7ee12b71bd889967b1844a369e8b5 | 6DECB0C5 |
| c9b25a1602663384e9fa5fdbd18e91fd8feec70e24420da5cbf1d54bf80dd630 | 2F1A23DA |
| 3a0115a026dce1b1243e3ff756709df1d137e705d6b39bb494541f00195d8327 | 95755F7B |

The original mGBA 0.10.5 libretro core hardcodes the retail Japanese game to
64 KiB with RTC. RetroArch asks the core before the first game frame and
[truncates the incoming file to the returned size](https://github.com/libretro/RetroArch/blob/v1.21.0/save.c#L344-L387).
The ROM itself expands to 128 KiB after the first frame, too late to recover
the discarded data. On exit, stock RetroArch wrote a **128 KiB** file whose
upper bank was entirely erased bytes. File size alone did not expose the loss.

The opt-in source patch for mGBA 0.10.5 (git
26b7884bc25a5933960f3cdcd98bac1ae14d42e2) changes the
[BLVJ hardcoded behavior](https://github.com/mgba-emu/mgba/blob/0.10.5/src/gba/overrides.c)
only if the game ID, complete CRC, expanded ROM length, and existing FLASH1M
marker all match a verified patched cartridge. It preserves RTC and does not
change retail, arbitrary ROMs, user-forced alternate save types, or non-guarded
Legendz previews. It does not force a reported memory size independent of what
mGBA allocates.

Run `bash retroarch_disk_check.sh RETROARCH STOCK_CORE EXACT_CORE GUARDED_ROM RETURNED128 LEGACY64 CLEAN_ROM`
in an empty working directory. Load the genuine saved Wind Lea return
(SHA-256 89015471d2f78bd16aa3e0b83a87c241cb9da056de8ee30237bbf3d363af6a26)
and a genuine 64 KiB Muspel copy. The test makes copies before running and
refuses evidence that is not from the intended path. Results:

| Native disk input | Original core | Exact-matched opt-in core |
|---|---|---|
| 128 KiB Wind Lea return | Cut at 64 KiB; exits with upper bank erased | Full 128 KiB byte-identical |
| 64 KiB Muspel | Lower bank exact; upper bank blank | Lower bank exact; upper bank blank |
| Retail with 64 KiB save | retail reference | original 64 KiB preserved, not reclassified |

The pre-frame libretro harness also cold-continued the actual returned
battery on the fixed core: protagonist XP was 76, no quest remained due, and
byte-for-byte battery comparison passed. This is separate from the desktop
mGBA native file-loader test; the native loader already preserved the entire
file without requiring the custom libretro core.

**Warning:** Keep separate backups before opening this 128 KiB build in
stock RetroArch. A ROM patch on its own cannot prevent that frontend from
discarding the data before the ROM executes. Linux desktop actual frontend
verified; Android/phone and other core/frontends are untested. Prefer the
verified standalone mGBA desktop path until matching mobile tests exist.
No proprietary ROMs, saves, states, or custom binary cores are included.

The five-case disk matrix was repeated on the Delmaiden and rental dialogue integrated build (`95755F7B`). The earlier integrated build also ran real RetroArch controller input into Wind Lea with the fixed core. Reported loss applies to the pinned stock core/frontend pair, not every release. The custom core patch is source only and is not an Android installation guide.
