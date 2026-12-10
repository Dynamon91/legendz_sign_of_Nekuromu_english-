# Mystic Vial checkpoint

Cold-continue from the Blow crystal, return indoors, and descend the left rope to the rectangular middle terrace. Follow it to the eastern chest. The native chest awards one **Mystic Vial**. The pickup now uses its established English inventory name. Save and restart to continue by the open chest with the item retained, without the adapter. A separate disposable check used that one Vial, healed Ally, and showed the item was consumed. The durable checkpoint still has the unused Vial.

The item lookup changes only the display name for item 5 in the native field pickup script family. It preserves stock item properties and delegates other calls to the existing lookup.

## Verification

- Both uninterrupted controller replays open and save at the same chest in desktop mGBA 0.10.5, without injected game values.
- The pickup frame changes only the lower caption area. Inventory, Save, and cold Continue captures are pixel-identical. The native batteries differ in ten bytes; do not treat them as byte-identical.
- The item’s stock description says it restores 50% HP to all equipped Legendz. The use check here verifies the visible HP increase for the one equipped Ally and consumption of the item, not a multi-Doll heal test.
- The lower doorway and boss encounter are not yet verified.

1. Reconstruct the verified [Dwarf's Mine arrival ROM](../dwarf-mine-checkpoint/README.md).
2. Run `python localize_mystic_vial.py MINE.gba VIAL.gba`.
3. Replay each ROM with `python replay_vial.py ../agadia-rescue-checkpoint/interactive.py ROM BLOW_BATTERY RTC_SHIM OUT`, using the same desktop mGBA core and fixed clock as previous checkpoints.
4. Verify with `python verify_vial_frames.py CONTROL LOCALIZED`.

- Input ROM SHA-256: `1b31a567c42d9e4cab150e8c5372598c35f6b916fc5a037c1512ccef068a06af`
- Localized ROM SHA-256: `b8e504f37e588c24287ea5c09102fd74b1b4b439328946d7dc10ccb15874ccce`
- Initial Blow battery SHA-256: `5c57ad17acdd4f2cb30a423949bffd48de055ec574fdd1e7b9d9abe9c30be841`
- Final Vial battery SHA-256: `d9da5b2e80c83f3f9c5e98150b0e132a69a460069ea581779c93a76c4a7ac020`

[In-game captures](../../preview/mystic-vial-checkpoint.png). ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Reach the lower doorway in the Dwarf's Mine and verify the boss encounter and story reward.
