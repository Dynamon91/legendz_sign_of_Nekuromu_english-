# Nezad temple handoff and Celeqiurs Woods

- Positive case: from the native post-Muspel battery, returned through Ancient City and both Desert Path rooms to Nezad, spoke to Leila, then entered the eastbound forest. Leila’s Dragon Kings clue is in English. Desktop mGBA ran the complete controller tape without a Soul Doll Adapter, with no edited save flags or injected inventory.
- Negative case: from the same battery, reached Nezad but skipped the temple conversation. At the same forest entrance, Feel insisted on returning to Nezad. The woods did not open.
- Removed the duplicate Japanese arrival subtitle. Kept the original English **Celeqiurs Woods** title, and changed the field Command label from **Celekias** to **Celeqiurs** to match. The centered before/after banner differs only in the subtitle band. The menu label was checked at native resolution after a separate cold Continue.
- Paired native full replays produce byte-identical campaign saves. The cold Continue opens the woods with Ally, coins, and inventory intact. The Dwarf food return has not been separately verified by this test.

![Desktop mGBA evidence](../../preview/nezad-temple-celeqiurs-woods.png)

## Reproduction

1. Build on [the Muspel victory development ROM](../muspel-victory-checkpoint/README.md), SHA-256 `103e11662d6e508078f14e1e9c9590cb1349436622d9af22af21719bbf420e74`. Run `python localize_celeqiurs.py BEFORE.gba AFTER.gba`: SHA-256 `c9143f84429060d94396629ab10eddb249de974cd40ee3077a82bd983b03da88`.
2. Run `temple-and-woods.replay` on BEFORE and AFTER with [the controller runner](../agadia-rescue-checkpoint/interactive.py), fixed UTC epoch `1797131000`, and the native Muspel victory battery SHA-256 `c0783a57f99e40ea9a6e1f15f273631166b43447dc6471d5dc7531b3812d01a5` substituted for `@BATTERY@`. The two native 64 KiB exports hash to `1f44129b9762305f54e9f0894a3821526994db84d6ccda44281e3b384a696d10`. Separately, `without-temple.replay` from the same battery verifies the gate stays closed.
3. For this fixture only, append the unchanged exact input’s upper bank to the campaign export before `cold-continue.replay`. Combined fixture SHA-256: `6972b83728118cf05e3f3064aed07e0d56092776c6c58c75d55839c8cd5377a5`. This is a campaign and inventory cold check, not validation of the frontend keeping the upper Doll bank.

**Next step:** Cross Celeqiurs Woods toward Dermaiden and verify the town handoff. No ROM, battery or snapshot is included. The public patch has not changed.
