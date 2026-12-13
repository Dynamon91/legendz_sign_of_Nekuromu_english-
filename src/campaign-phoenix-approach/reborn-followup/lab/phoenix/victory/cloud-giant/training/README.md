# Cloud Giant preparation: two native Surf Tor rounds

From the same Cloud Giant arena checkpoint, Ally took two normal Surf Tor Auto-Quests with the XP tip and no quest item. Both paid 194 XP even though the exploration objective failed, no item was awarded, and there was exactly one claim each. Total **+388 XP**, visible level **22 → 24**, ordinary cold Continue from the same arena with chest open and healing supplies intact.

- Round 1: departure RTC 1797120600, return RTC 1797121500. [Reward](surf-xp194.png), [level 23](level23.png), [arena after reload](level23-cold.png). Saved XP 3654 at departure → 3848 after claim. Departure appended DQM at 0x1bc00, claim appended DQT1 at 0x1dd00.
- Round 2: departure RTC 1797121500, return RTC 1797122400. [Reward](surf-xp194-second.png), [level 24](level24.png), [arena after reload](level24-cold.png). Saved XP 3848 → 4042; departure appended DQM at 0x1bd00, claim DQT1 at 0x1de00.
- Both fresh processes continued with the 128 KiB result unchanged and no pending quest. The original Soul Doll DQR1 stayed byte-identical across both rounds. No changes were made to stats, story flags, or save bytes outside ordinary gameplay.

Pinned development ROM SHA-256 3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653, stock SkyEmu v4. Start from the exact arena input in the parent README. Use the same `surf-repeat-depart.sky` and `surf-repeat-claim.sky` for both rounds, followed by `surf-cold.sky`. Lv23 battery SHA-256 7375b5b3f14becd332ae1600ae1f0e98f7d57f3768b588a496e88ebd47d6b3ee; Lv24 e061f1af311cbae6431b0dc24064f10b9d2f6989f3672e897e54fcd97f26f9b1. Files here are controller instructions and screenshots only, not saves or a release patch.

**Next milestone step:** Clear the Cloud Giant from level 24, then return to Peryton and continue through Wind Command.
