Legendz: Sign of Nekuromu | Auto-Quest Diary English Hotfix

Apply the cumulative BPS patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Diary-English-Hotfix.bps Legendz-English.gba

The Auto-Quest return card now reads "Quest Diary" in high-contrast
mixed-case English. The creature nickname, site name, animation, and
reward rules are unchanged. The Giant Crab entrance, commands, and
Help matched the preceding build in mGBA.

The caption was reached after a cold restart in the optional Flash
Lab, with a disposable battery save and an advanced emulator clock.
Returning from Auto-Quest remains experimental: the main build
rejected the returning Doll after restart, and in the Flash Lab both
tested playbacks stalled before rewards. This hotfix does not fix those
issues and does not award XP or items early.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Diary.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
The builder uses Python, Pillow and DejaVu Sans Bold. Start with the
verified Auto-Quest Regions English Preview ROM when rebuilding this pass.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
6dbda5ec1faee62b63b52ba03e91eb9e89e65d9298e814a45dcb3e5e8d5ac942  diary-packed.gba
008295b7ffc39a85d81456172ec19e6c2029edc7e89e3dd1bb3bb73588c7302e  diary-packed-lab.gba
