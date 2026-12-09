Legendz: Sign of Nekuromu | Talisdam Menu English Preview

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Talisdam-Menu-English-Preview.bps Legendz-English.gba

Doll Care now labels its controls "Polish" and "Switch Doll." The
Skill List sort hint is now in English in all four modes: No., Element,
Category, and Name. The native button icons remain in place.

I opened Doll Care and cycled all four modes with Select in mGBA.
The sort-screen differences were confined to the label. This is a
graphics-only update, not a change to sorting, polishing, unlocks,
or saves. The Doll Details stat labels are not part of this pass.
Prior Reborn and Giant Crab fixes are included.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Talisdam-Menu-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Reborn Names English Preview, run
build_talisdam.py with Pillow and --font pointing at
DejaVuSansCondensed-Bold.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
dbf0d96672bf8f2afb8461a7d42195407a4a553fbae8c8b5c0b8681d3504bea3  talisdam2.gba
e7c2e0966f42cf920cabca11effe6d0d8efa020217e300f337593617b4ccceb6  talisdam-lab.gba
