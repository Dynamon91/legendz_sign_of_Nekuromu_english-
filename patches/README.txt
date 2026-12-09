Legendz: Sign of Nekuromu | Clearbay Readability Hotfix

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Clearbay-Readability-Hotfix.bps Legendz-English.gba

Re-lettered 26 pages: Triton's Clearbay clue, the Guide's follow-up,
the alternate failure pages, and three nearby quest report messages.
The letters now have explicit spacing and no heavy outlines on the
dark panel. All 26 pages were checked in mGBA at the native 240x160
resolution (23 in a normal replay, three as display-only samples).
This pass does not revise every screen or change quest progression.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Clearbay-Readability.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.
The Lab uses 128 KiB flash and is still experimental on other
emulators, hardware, and untested save/reset combinations.

A matched Clearbay cold return replay produced the same battery
save byte for byte, with the original Quest Tonic, XP and unlock.

Rebuild on the previous Clearbay Clue English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_clearbay_readable.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
5ebc0a56064a51605562e4faa3017da8196ccad12f0d479d5e45cacc08bee373  legible.gba
b9df0cacc61629716f18e6fd66919d41cc1ef510c98f79caef15dc61bd7dae84  legible-lab.gba
