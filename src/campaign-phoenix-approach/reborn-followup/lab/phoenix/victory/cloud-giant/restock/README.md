# Cloud Giant: normal restock route

After an ordinary battle loss, the game returned Ally to the Mydous inn. None of the already-cleared story battles had to be replayed. A native visit to the pharmacy sold one Miracle Shard for 500 coins, then bought 10 Dew Vials at 50 each. No healing was used in the loss that leads into this tape. Ally's original two Dew Vials, Mystic Vial, two Silver Stones, and Rental Ticket were retained.

[Purchase](buy-dew-filled.png) · [ordinary save](town-save.png) · [fresh inventory: 12 Dew Vials](cold-inventory.png)

Used the normal in-game Save at Mydous (212,144), Ally level 24, authentic original Soul Doll, 4042 XP, no active quest. The whole 128 KiB result (SHA-256 `309696c9d3610e5c5605fa5cc88ec60d86ad7401941c7bdbd0e5d6c82b36a1e8`) was unchanged by a new Continue; upper bank byte-for-byte identical to the level-24 arena starting point.

Pinned campaign ROM SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`, SkyEmu v4, RTC 1797122400. Start from the documented level-24 arena battery. `flood-equip-and-save.sky` equips Flood alongside Cure, Sturl and Twin Claw and creates native output `43c37976a01cc3cd7ee2858daa66e70f58f7f5baca6de050be1285d20d5aa674`. Use that result for `native-arena-to-stocked-town.sky`, then use `stocked-cold.sky` on a copy of the stocked result. No ROMs, batteries, states, or release patch changes.

**Next milestone step:** Bring the supplies to the Cloud Giant, verify the victory save, and proceed to Wind Command.
