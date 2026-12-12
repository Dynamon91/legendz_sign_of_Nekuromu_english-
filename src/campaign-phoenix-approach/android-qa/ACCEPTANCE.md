# Android: stand-alone virtual Doll cartridge save acceptance

Status: **APK and phone not yet tested**. Existing SkyEmu v4 evidence uses the
upstream Linux GBA engine and a native cartridge battery. The eventual Android
test must use the official APK, not a Linux result or a save state.

## Isolated setup

- Use the exact development ROM SHA-256
  `8dc435498b3b8b4bcd10acea53fafb71cf2472b69be75b631a17019963f0005c`,
  under a unique test basename that cannot overwrite a live game.
- Pin SkyEmu v5 to commit `46efbcbdb3b902373a09f4724e6d3b1a5acc4af3`.
  [Official v5 APK](https://github.com/skylersaleh/SkyEmu/releases/expanded_assets/v5)
  SHA-256: `7cbfaf3e3e22d3c6e0b866c31248415c400533112b4ccacb3204f9be646981f4`.
  Use a disposable Android profile/AVD; record Android version, ABI, and app
  version. The build source declares API 24 minimum and x86_64/arm64 among
  its supported architectures. Do not treat an AVD pass as a physical phone pass.
- On the loaded test ROM, **Located Files → Save File** takes a copy via
  the Android file picker. It replaces that test ROM's destination battery
  and requests a reset. Use a disposable copy of the exact 176 XP native
  fixture `3b1124cf04a7780270ba70a17b1d59b8400396feef4ebf4b558d3463df2606a2`
  or a genuine pending derivative; do not import over anyone’s live save.
  Disable savestate autoload and cloud sync for every trial.

## Two separate pass criteria

1. **Same-app restart.** Continue normally and capture Doll identity, XP,
   quest status and the current story location. In the 176 XP fixture,
   start the Wind Lea XP tip and leave sufficient real time for the native
   timer; the earlier ten-minute pinned Linux run produced 112 XP. Claim
   once, use the normal in-game Save, let the app continue rendering
   before exit, close and reopen the same ROM without re-import. Verify
   the same Doll and story, retained XP, and no repeated reward. Start a
   second departure. Record actual time elapsed and observed XP change
   rather than assuming a pinned-clock result on a phone.
2. **Portable battery.** Retrieve the actual file written by the app,
   record its length and SHA-256, and open it as the sole battery in a
   clean profile or desktop engine. Verify the same Doll, quest status,
   XP and story location. A 128 KiB length or a same-app reopen alone
   is not proof of portable save support. In v5 the Recently Played
   Export Save control is only compiled for web. If only a lab extraction
   is possible, label it accordingly instead of claiming native Android export.

Sources for behavior: [v5 tagged checkout](https://github.com/skylersaleh/SkyEmu/tree/46efbcbdb3b902373a09f4724e6d3b1a5acc4af3);
in `src/main.c` the replacement/reset callback is at 1028, the
backup-size and disk dispatch at 2593, web-only Export Save at 5193,
periodic dirty writes at 5344, and Located Files at 6242.

The cloud Linux computer currently has no Android SDK, adb, emulator,
or /dev/kvm. No APK installation, phone access, user-device changes,
or Android runtime pass is claimed. Keep the campaign job and release
hold unchanged.

### Avoid accidentally verifying the import copy

The Android Java picker stages the selected file under its own display name
in SkyEmu’s app-specific external files directory. Give the fixture a
basename distinct from the test ROM’s output. After test play, use the
actual path reported by **Located Files → Save File**. The C loader first
checks a same-basename battery beside the imported ROM and then checks its
configured save directory; do not assume one location universally. An
operator-controlled AVD may be able to read the app-specific external output
after a clean exit for the laboratory portability check. That is not a
claim that an ordinary Android file manager can export it.

For the desktop-side portability check, prefer the pinned SkyEmu v5 test
engine first. Stock mGBA's BLVJ RTC override is a separate open issue and
can make an otherwise valid 128 KiB battery look like a broken quest timer.
Do not use the mGBA clock failure as evidence against an Android write,
and do not continue a campaign from an inflated test reward.

## Desktop v5 control on the current campaign build

The unmodified v5 GBA engine at the pinned commit passed on Linux using
the controller-only disk probe and exact 8dc43549… ROM. No custom core,
backfilled bank, memory write or savestate was used. The four processes
each opened the same test path with the last actual disk output:

| Step | Outcome |
| --- | --- |
| Wind Lea XP tip, initial departure | 176 XP, pending; normal 131,072-byte save |
| Pinned ten-minute return | 112 XP credited once, 288 XP total, no pending quest |
| Independent cold Continue | 288 XP, no pending quest, no write; file unchanged |
| Second departure after another independent launch | 288 XP, pending; normal 131,072-byte save |

The original DQR1 Doll record (0x1d000–0x1d0ff) was byte-identical across
all files. The only modified upper-bank pages in those three writes were
0x1b300 (first departure), 0x1d400 (return), and 0x1b400 (second departure).
The v5 claimed battery output was byte-identical to the saved v4 reference.

- Pending: `14fab591a4c34d452c3a9b747daae031544e0a156882e1a1910fa0c5e93794b3`
- Claimed and reopened: `46dcf0d8c5bd3ecb7a97be822769e2e2327f57d2f648a859ba884da5f28f7fb1`
- Second pending: `db4efeea029588819ba184e58943716856dbb4153abec34c2fb6a46e55241be2`

Build the existing `fire-den-standalone-recovery/sky_disk_probe.c` with
`cc -D_GNU_SOURCE -DSE_AUDIO_SAMPLE_RATE=48000 -std=gnu11 -O3 -I SkyEmu/src … -lm`
against the exact v5 checkout. Use `replay-skyemu-v5.sh` to repeat in a
new empty directory. Results are backend evidence, not the APK lifecycle, UI
file-picker, or Android export checks above.
