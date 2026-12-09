Legendz: Sign of Nekuromu | Auto-Quest Playback Hotfix

Back up your battery save. Use your own clean Japanese BLVJ rev. 0
ROM, not an older English preview. Apply this cumulative patch first:

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Playback-Hotfix.bps Legendz-English.gba

The main patch fixes the diary playback crashes and keeps the normal
save format. To finish Auto-Quests across a full emulator restart,
also apply the optional Flash Lab patch to that output:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Playback.bps Legendz-LAB.gba

Use a COPY of your in-game battery save with the Lab, and begin the
quest in the Lab before shutting down. An in-flight quest begun in
the main build does not carry the matching Lab Doll record. The Lab
uses a 128 KiB flash save and remains experimental, especially for
Reset Doll, long-term use, and other emulators. Do not mix Lab and
standard battery saves without a separate backup.

Two consecutive Wind Lea quests completed after full mGBA restarts
from battery saves, awarding 55 and 50 native XP and their normal
items. Clearbay's Search Tip also played through to the field. The
diary and reward screen still contain some Japanese. No story gates,
encounter rules, or reward amounts were changed.

Only patches and build source are distributed. To rebuild the fix on
top of the previous cumulative Diary Hotfix (main or Lab), use
repair_diary_font.py with Python, Pillow and DejaVu Sans (--font).
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
92567d7354bea847555822bf50f5528b2f6fa1cb5be74a8511dce560dc87ce4c  packedfix.gba
b8220618011c66393a0c8733e2833f85755e4bd4eee220f4c48ecb6be93213be  packedfix-lab.gba
