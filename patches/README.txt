Legendz: Sign of Nekuromu | Surf Tor Monument English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Surf-Tor-Monument-English-Preview.bps Legendz-English.gba

Translated 31 pages covering Surf Tor's hilltop monument, what
happens with or without the Emerald Pearl, and the linked path
and treasure reports. The Guide still uses the real Legendz
nickname. Original gates and reward logic are unchanged.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Surf-Tor.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.

In mGBA, reached Surf Tor from Clearbay and verified that the
monument remains inactive without the Pearl. The full battery
save was identical before and after the patch in the matched
replay. All 31 pages were checked at native resolution. The
Pearl activation and lake-path pages were display-only checks;
a legitimate Pearl-to-Ruby-Peaks run remains to be verified.

Rebuild on the previous Clearbay Readability Hotfix ROM using
Python, Pillow, and Liberation Sans Regular:
  py build_monument.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
1a2df64a5846087004dae98b453be0b44433465b2c2d2f971d73eb32ec3ca14a  monument.gba
03f2658d816d342981beecfbe165a03bd3fd19c9e001c152d45a31d3cdcb52b5  monument-lab.gba
