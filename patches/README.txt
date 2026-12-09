Legendz: Sign of Nekuromu | Clearbay Clue English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Clearbay-Clue-English-Preview.bps Legendz-English.gba

Triton's Clearbay Search Tip scene and the Guide's follow-up are
now in readable English. The clue explains where to offer the
Emerald Pearl and how that opens the way to Ruby Peaks. This pass
localizes 23 pages including the shared failure messages.
The original site requirements, rewards, and progression are unchanged.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Clearbay-Clue.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.
The Lab uses 128 KiB flash and is still experimental on other
emulators, hardware, and untested save/reset combinations.

Verified with a live Clearbay Search Tip report after cold restart in
mGBA. Matched before/after runs produced byte-identical battery
saves. The hint found and Clearbay reward screens still appeared.
Placement of the Emerald Pearl at the monument was not tested here.

Rebuild on the previous Auto-Quest Readability Hotfix main or Lab ROM
with Python, Pillow, and Liberation Sans Bold:
  py build_clearbay.py previous.gba output.gba --font /path/to/LiberationSans-Bold.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
dd9f324e9d1b5357c769a2e850c6b6da534cf4644ddaa4b952170f671aecfd38  clue2.gba
1cfef8108a3f9fe1f5c50d5d393b9e40ba1ab3c50650ade2898f1afcbf957640  clue2-lab.gba
