# Recovered campaign: Muspel defeated

From the same native Ancient City rematch save, level-9 Ally beat level-14 Greedo and level-16 Muspel in one continuous desktop mGBA 0.10.5 replay. Ally used Flood and a Mystic Vial at the start of the second fight. The replay uses ordinary controller inputs and requires no adapter, emulator states, edited stats, or injected inventory.

- Muspel's normal drop was **one Fire Crystal**. Ally reached **level 10**. A full emulator restart reopened the cleared room with Fire Crystal ×3, the Wind Pendant, and Power Stone still present. The Mystic Vial was correctly consumed.
- A separate continuation with a seven-frame delay before the final attack dropped **one Flame Card** instead. Both native reward names were checked at 240×160. The separate Flame Card test stops at the award screen, not at a cold save.
- The post-battle story points the party back to **Nezad Village** to find Leila. The native dialogue progresses normally and returns control.
- The replay on the final build and on the control build without the optional Power Stone ticker edit produced byte-identical native saves. No battle text or mechanics needed to change for this checkpoint.

![Native mGBA screenshots](../../preview/muspel-victory-recovery.png)

## Reproduction

1. Rebuild the [Greedo checkpoint](../greedo-clear-muspel/README.md). Final SHA-256 `5529d5f94a5ebb983c49d5949a153bffccbd079e993dbf27824093cb854d96f8`; control (Power boost artwork but no Attack ticker edit) SHA-256 `3b5259da409cb04bf2e18ccd04b3ffd402e716a9b543da9d5cd97b374b58019e`.
2. Run `both-bosses-and-save.txt` with the [controller harness](../agadia-rescue-checkpoint/interactive.py) at UTC epoch 1797111200. For `@BOSS_BATTERY@`, use the exact native Greedo rematch export from the previous checkpoint: SHA-256 `c9f6dd88188cc6bdfa86ad8d1053231704fdb1434feee4978e1ee698590434d2`.
3. Both runs export SHA-256 `33c8668a9800bbddc6621784083d2852425bf95aeb2874ba6aab8b2a246d6554`. Start a fresh process with that export for `muspel-cold.txt`. Run `alternate-flame-card.txt` independently from the original boss-room battery on the final build to reproduce the other drop.

No ROMs, batteries, or emulator states are included. The public patch has not changed.

**Next step:** Return to Nezad, speak to Leila, and verify the forest gate.
