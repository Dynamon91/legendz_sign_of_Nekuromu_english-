Legendz: Sign of Nekuromu | Doll List English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Doll-List-English-Preview.bps Legendz-English.gba

The Doll List heading, previously Japanese creature labels, Default
and Level sort labels, and the Equip Doll popup's Details and Equip
actions are now English. The existing English names, Element and
Name sort labels, owned count, and button graphics are unchanged.
Both Doll List and Equip Doll were opened normally in mGBA, and all
four list sort modes were cycled with Select. The Skill List sort
labels, Soul Doll Details, Doll Care, naming and the battle frames
were unchanged in the regression checks. This is a display patch,
not a new unlock or a change to equipment behavior.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Doll-List.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Soul Doll Species English Preview, run
build_doll_list.py with Pillow installed.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
4e347c340d59e38c17ca4f02859d8dfd97442848bc57cf10caed7e88d37c12ec  dolls.gba
1b5a43fa46a676df255dc45908f9e06766246e54cff4599b0aa3f8bdc1a41bbb  dolls-lab.gba
