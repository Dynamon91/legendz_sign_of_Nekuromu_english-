# Woods compatibility probe (not a release)

Inputs: Woods a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60,
the exact New Game Warning BPS result efd5c65c1829ee0fdbec50372d699f35480d6d83dbbb570555555d4ded43f6e2
and the already-tested historical guarded Reborn image
a22b24df8ad98f6714d6bb20845fc2fc750824a4b7195dac2c6bcfa1c856a857.

1. Produce `flash.gba`: `python build_flash_probe.py WOODS.gba flash.gba --offset 0x1feb000 --expected-sha a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60`.
   Output 7619effbe3435d211a211e98031ee63d34422aeaca48a673da5b5c5785c8d658.
2. Run `python merge_guarded_probe.py public.gba guarded.gba flash.gba combined.gba`.
   Output e1ac0397a7f0dc3958277d32c9df6fe05bd7ee12b71bd889967b1844a369e8b5.
   Every changed byte must match the old ancestor or already have the exact fix.
3. For reproducible historic guard rebuild, see upstream doll-reuse-lab → doll-bound-lab →
   doll-recovery-screen → reset-reborn-english → starter-doll-persistence
   (six diary pages) → reborn-save-guard. No underlying save or game is distributed.

The flash probe is in the startup path and only sends AA/55/B0 Flash bank
selection commands: bank 1, then bank 0 before the native entry starts. It
does not send erase or byte-program commands. The native entry/header/BPS
base is validated; the entry branch and one previously blank ROM range change.
This is a runtime probe, not a way to increase the physical capacity of 64 KiB hardware.

Using pinned desktop mGBA libretro (1ebfd9fe60ead75a5f949b617775a38febffd0cc13ac4f0eef14ab9cc1b6602f):
- Original Woods runtime stays 65536 despite the existing FLASH1M marker.
- Probe reports 131072 after the first frame. Genuine old Woods campaign lower
  bytes stay identical, newly mapped upper bytes are FF.
- Separate 128 KiB cold lab copy contained an added 16-byte sentinel in the
  upper bank. Its entire battery was unchanged after Continue; captures
  matched the same native 64 KiB import pixel-for-pixel.
- At frame zero this core still reports 65536, even on the probe. For 128 KiB
  only, our Python libretro runner waits one frame before importing all bytes.
  This runner adjustment does not establish automatic compatibility with
  every mGBA frontend, RetroArch version, phone app, or physical flash device.
- Genuine late Woods 64 KiB import continues and stays intact, but still refuses
  Auto-Quest: all three builds have an all-FF native accessory link at ownership
  testing. No authentic Doll record is present in this legacy battery; no
  copy-padding or mechanical-width fix alone can supply it. Do not copy a
  Doll from another campaign or disable the game's ownership check.
- Genuine fresh starter on combined build reaches Reborn normally; its saved
  DQR1 bytes match the 128-byte native link. The independent next-launch
  quest track uses no save state, RAM injection, or fabricated Doll.

All inputs/outputs discussed here are local test copies. Do not publish a ROM,
raw game battery, memory dump, emulator state, or an exact test copy.

## Completion evidence

The combined lab's fresh Reborn link was restored byte-for-byte in an independent
cold Continue, and Wind Lea departed through the native ownership check.
The pending DQM2 record and Reborn DQR1 were accompanied by a DQT1 return
after the next cold launch. Ally earned 55 XP (21 → 76); another fresh Continue
retained 76 XP, no active quest, and the complete 128 KiB save unchanged.
Not every Wind Lea diary branch is already English.

`native_disk_probe.c` also used unmodified mGBA tag 0.10.5, commit
26b7884bc25a5933960f3cdcd98bac1ae14d42e2, and the same `mCoreAutoloadSave`
file API used by the desktop front end. Use same-name .gba and .sav in an
isolated directory and only on copies. No delayed load was required on this
native path. The full 128 KiB returned file retained every byte and native
Continue reported 76 XP, no active Auto-Quest and the same return timestamp.
The 64 KiB Woods disk copy expanded with no changes to the first bank.
A native core API test is not a GUI/RetroArch/phone or cartridge test.

`verify_flash_cycle.py /private/path/woods.sav` validates the local traces
bit-for-bit, only once the real fresh/first/returned/again harness runs have
been made. Never include these private trace files in the repository.
