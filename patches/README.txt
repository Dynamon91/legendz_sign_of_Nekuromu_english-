Legendz: Sign of Nekuromu | UI Readability Audit

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-UI-Readability-Audit.bps Legendz-English.gba

Fixed excess spacing in the Wisp encounter banner and the Giant
Crab battle nameplate. Redrew the Skill List Sort heading and all
four modes: No., Element, Category, and Name. The previous high-
contrast Soul Doll Details fix is included.

Checked the live screens at native 240x160 in mGBA, including
the four sort modes, Wisp, Giant Crab and Help, Doll Care, XP
Sharing, Soul Doll Details, nickname entry, title and Lindblum.
Replayed the Giant Crab fight and confirmed Victory, 21 XP and
Spirit Dew. The earlier Wisp HUD and Giant Crab entrance banner
remain unchanged. This is a targeted pass, not a full campaign audit.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-UI-Readability-Audit.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Soul Doll Readability Hotfix, run
build_audit.py with Pillow and --font pointing at
DejaVuSansCondensed-BoldOblique.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
67f26a276d14c8ef6d0f69ba5c1baf69ca7cfb85adf11e2ca47fe8ca43e8e956  audit.gba
b581a97994e0d33115406bae27aaa5537c019f563c863ba48ae9c166e1f48c12  audit-lab.gba
