# Mount Laproll chest: Nerve Cure
The chest's item name was still Japanese although the English inventory already showed **Nerve Cure**. The guarded development builder only replaces the label for native item 16 when the field-pickup script is rendering it. The item record's mechanics, counts, inventory label, font, and other lookup paths are unchanged. This is not a public release patch.

- Input campaign SHA-256: `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`.
- Candidate SHA-256: `e2191c4cecd5b184cf7ebb8561ff74fb03c103953d6e14dbc8ae6c8cc0285389`.
- SkyEmu v4, epoch 1797120600, initial native Mount Laproll entry battery documented in the checkpoint README. Run `nerve-cure-pickup-qa.sky` on separate copies. [Original](nerve-cure-chest-ja.png) and [candidate](nerve-cure-chest-en.png) screenshots at 240×160 differ only in the lowest dialogue strip (x72–227, y140–157). The new name fits the line without clipping.
- Both in-game saves reached (20,128), full 128 KiB. Their entire upper banks are byte-for-byte identical. The lower banks are not claimed byte-identical (10 differing bytes across repeated header/checksum and native per-save words). The candidate [cold-continued with Nerve Cure ×1](nerve-cure-cold-inventory.png) and the existing paralysis help; its complete disk battery was unchanged by reload.
- No ROM, battery, or save state is in this checkpoint.

**Next milestone step:** Integrate the guarded caption fix only after the remaining campaign and localization checks.
