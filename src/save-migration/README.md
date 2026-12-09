# Prepare a legacy battery save for the Virtual Doll patch

Use this before leaving on the first new Auto-Quest if your emulator imports
a 64 KiB battery save into a zero-filled upper flash bank. A native 128 KiB
Virtual Doll save with a nonzero upper bank should be used as-is.

1. Close the emulator and make a backup of your original battery save
   (`.sav` or `.srm`), not an emulator save state.
2. Run `py -3 prepare_save.py "original.sav" "prepared.sav"` on Windows
   or `python3 prepare_save.py "original.sav" "prepared.sav"` elsewhere.
   Use Python 3.9 or later. The prepared filename must not exist.
3. Import the prepared file as the battery save for the patched ROM.
   If your emulator loads save files by name, use the same basename as that
   ROM and the save extension your emulator expects. Keep the backup in a
   different folder. Start with **Continue** from the game title.

The first 64 KiB are preserved byte-for-byte. The tool fills only a missing
upper bank, or one that consists entirely of zeroes, with erased flash bytes
(`FF`). It never overwrites its input or changes existing virtual Doll
records. It checks size and the Legendz save header, not whether the
campaign is intact. Do not truncate a current 128 KiB save to use this tool.
It cannot recover an Auto-Quest that was never recorded; if you're stuck
after a failed departure, use a backup from before that departure.

## Developer reproduction

`skyemu_v4_probe.c` drives the unmodified SkyEmu v4 GBA core and native
save loader, using its bundled BIOS. Build from the tagged source:

```sh
cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 \
    -I /path/to/SkyEmu/src skyemu_v4_probe.c -lm -o skyemu_probe
TZ=UTC ./skyemu_probe patch.gba copy.sav 1796937000
```

Stdin commands: `run FRAMES KEYMASK` (SkyEmu's key bits: A=1,
Down=32, Start=1024), `shot file.ppm`, `ram file.bin`, and
`save file.sav`. Use a different output filename so the input remains
untouched. No game files or proprietary emulator states are included.
