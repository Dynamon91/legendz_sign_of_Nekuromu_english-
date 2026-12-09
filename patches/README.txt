Legendz: Sign of Nekuromu | Support Effects English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Support-Effects-English-Preview.bps Legendz-English.gba

The longer battle Help descriptions for all 50 active Soul Doll
support effects, plus the no-effect entry, are now in English.
This includes the original percentages, stat trade-offs, terrain
conditions and the 20% XP bonus for winning battles. The short Help
for XP Up now shows that value. Guard move Help describes the
original wording as a success rate. Game logic and rewards are unchanged.

Rendered all 51 entries in mGBA's native battle Help pane by routing
the text lookup in disposable display fixtures. No full roster or
combat-effect test is implied. The ordinary Giant Crab Help screen
was pixel-identical before and after the patch in a normal replay.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Support-Effects.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Support Help English Preview, use
build_support_full.py and adjacent traits_labels.py.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
4df700689d7135bf70747dd09828e5d8f93fed845ae6b18afd3553a705afb19e  full.gba
0ccf7334bc3084f6d7abfc1140d6814e4b5feb47ef870fd1675e8e78ff1595b9  full-lab.gba
