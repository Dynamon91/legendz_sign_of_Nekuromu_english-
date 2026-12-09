Legendz: Sign of Nekuromu | Capekeep Bridge English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Capekeep-Bridge-English-Preview.bps Legendz-English.gba

Translated 47 pages for the Yeti bridge quest and the related
Timber and Water Crystal reports. The Guide explains to pack Timber
before departure. The Yeti nameplate is in English. Timings, nickname
substitution, item requirements and rewards are unchanged.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Capekeep-Bridge.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.

Matched mGBA cold-return tests kept the same XP, site state and
battery save. A live Capekeep retry encountered Yeti without Timber;
the bridge remained closed. All 47 pages fit their native textboxes.
Timber gathering, giving Timber, and crossing the repaired bridge
were checked for text layout only, not as one continuous playthrough.

Rebuild on the previous Surf Tor Monument English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_yeti.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
43ded316f99a9c2efbbfd00600b59983af268dacfbcea37fe590d40d2b9057c3  yeti.gba
2153fe44ae6d75291bd49ac84a9566b27abe21824b493a0ffa9ceca3cf7d5d52  yeti-lab.gba
