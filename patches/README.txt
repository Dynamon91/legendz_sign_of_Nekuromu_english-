Legendz: Sign of Nekuromu | Auto-Quest Rewards Preview

Back up your in-game battery save first. Use your own clean Japanese
BLVJ rev. 0 dump, not an earlier patched ROM:

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Rewards-Preview.bps Legendz-English.gba

The native Auto-Quest results card now displays XP, item names, and
clear/found/failed messages in English. Reward names match the
localized inventory labels. The diary freeze fixes are included.
The game still calculates and grants XP, items and unlocks as before.

To finish quests across an emulator restart, apply the included Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Rewards.bps Legendz-LAB.gba

Always use a copy of your battery save with the Lab, and begin the
quest in the Lab before shutting down. An in-flight quest begun in
the standard build does not carry the matching Lab Doll record.
The Lab uses 128 KiB flash and is still experimental on other
emulators, hardware, and untested save/reset combinations.

Verified in mGBA: two Wind Lea returns and a Clearbay Search Tip
return. The completed Wind Lea campaign has 126 XP and 100 coins
after another restart. No-item, failed, and key-item layouts were
checked with display-only samples. Some diary dialogue is still
Japanese. This archive contains patches and source, not a game ROM.

Rebuild using build_quest_rewards.py on the previous cumulative
Auto-Quest Playback Hotfix main or Lab ROM.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
71eed21000b3a35be206a9bf075881ad04de7fec8bcea6dd97978e294b57b12c  rewards.gba
005ddf5ca236789f7879de3595e6bc8549d0d778bd4ca48ca5f241869a23ae2f  rewards2-lab.gba
