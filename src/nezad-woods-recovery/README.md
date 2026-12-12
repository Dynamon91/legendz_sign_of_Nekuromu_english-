# Recovered campaign: Nezad temple and Celeqiurs Woods

The native level-10 Muspel campaign returned through Ancient City and the two Desert Path rooms to **Nezad Village**, without the Soul Doll Adapter. Leila's English dialogue points the party toward the Dragon Kings. After that conversation, the original eastbound entrance admitted the party to **Celeqiurs Woods**. Starting from the same native Nezad arrival checkpoint and skipping the temple kept that same gate closed; Feel sends the player back to Nezad.

The existing English woods banner is preserved; only the duplicate Japanese subtitle is hidden. Command now says **Celeqiurs** to match. The two temple attendant nameplates now read **Acolyte** and **Priest**. The font has an eight-glyph clearing boundary, so labels are guarded to that limit. The new nameplates didn't leave a stray glyph when Leila's scene began. The optional rental menu still needs further localization.

A full mGBA restart reopened the Woods with Ally at level 10 and the Fire Crystals still in Items. The paired pre-temple arrival saves match byte for byte. The two forest-route exports don't; the visible checkpoint, progression and inventory checks matched. The route and label changes do not write story state. [Parallel battle text and legacy-save checks](PARALLEL-QA.md) are tracked separately and do not certify Doll ownership or phone compatibility.

![Native mGBA screenshots](../../preview/nezad-woods-recovery.png)

## Reproduction

1. Rebuild the [Muspel victory ROM](../muspel-victory-recovery/README.md), SHA-256 `5529d5f94a5ebb983c49d5949a153bffccbd079e993dbf27824093cb854d96f8`. Run `localize_celeqiurs.py` (SHA-256 `09077f61ed9801c05833841713b23798b3bb364b44a3ea6f74144c371b3e7a70`), then `localize_temple_attendants.py` (SHA-256 `a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60`).
2. Run `nezad-and-woods.txt` on control and final with [the input harness](../agadia-rescue-checkpoint/interactive.py) at UTC epoch 1797111200. Use the actual Muspel victory export for `@WIN_BATTERY@`, SHA-256 `33c8668a9800bbddc6621784083d2852425bf95aeb2874ba6aab8b2a246d6554`. Both arrive with SHA-256 `6f3a12fc667bc92372ef4491fb37a471c9a3df1e9fd991a50bdd1b0c7200ae90`; start there with `without-leila.txt` for the negative branch.
3. The final Woods export is SHA-256 `6ddcb80d8eb6eaec906c91ef9aadbf54b9e771f24b16eecdceffd0816013344e`; use it for `woods-cold.txt` in a fresh process. The control export is `9bc998ef8580e33f39daaca5e953deea4a114df8182b2c814661085705e349b5`. Paired native frames of Leila's lead and the save confirmation are pixel-identical. The nameplate differences are inside their respective boxes; the Woods banner difference is confined to the subtitle strip.

No ROMs, batteries, or emulator states are included. The public patch has not changed.

**Next step:** Cross Celeqiurs Woods to Rooth Area and continue tracing the separate Auto-Quest ownership failure.
