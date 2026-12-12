# Greedo defeated: native transition to Muspel

Starting from the native post-defeat rematch save, level-9 Ally defeated level-14 Greedo with Flood in one continuous desktop mGBA controller replay. No adapter, edited stats, cloned Doll data, or save states were used in the verification run. The game immediately started the native level-16 Muspel phase. The first fight did not consume the Mystic Vial or Power Stone.

## Battle localization

A separate disposable branch used Mystic Vial and Power Stone. The first player-name ticker now reads **“[Name] used an item!”** instead of Japanese. The Power Stone's bottom ticker and gold on-character graphic both read **“Attack up!”**. The actor token, tile palette, positional animation, and attack boost were left untouched. In the exact matched Power Stone comparison, changed pixels were confined to the two text regions. Both builds consumed the same item and exported byte-identical native batteries. This is a separate item test; the boss replay does not consume the items.

![Native mGBA screenshots](../../preview/greedo-clear-muspel.png)

## Reproduction

1. Rebuild the [verified retry and HP recovery ROM](../greedo-retry-route/README.md), SHA-256 `bd48c415b81937141deb3cd41aab9a3bddb052610c3d86add8dc5a18756f6e77`. Apply `localize_item_use.py` (SHA-256 `6c9d044b1e879afb4cec96837344e04cd2308e702cb02fbee7dc938fc15aa57c`), `localize_power_boost_art.py` (SHA-256 `3b5259da409cb04bf2e18ccd04b3ffd402e716a9b543da9d5cd97b374b58019e`), and `localize_attack_ticker.py` (SHA-256 `5529d5f94a5ebb983c49d5949a153bffccbd079e993dbf27824093cb854d96f8`). The artwork builders require Pillow and the specified DejaVu fonts.
2. Run `greedo-win.txt` with the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) at UTC epoch 1797111200. Use the exact native boss-room export from the previous checkpoint for `@BOSS_BATTERY@`, SHA-256 `c9f6dd88188cc6bdfa86ad8d1053231704fdb1434feee4978e1ee698590434d2`. The control and final builds both reached Muspel with matching captures.
3. For item localization, use `item-use.txt` on the control and item-ticker builds. Use `power-use.txt` on the item-ticker and final builds for the Attack up! paired check. These use the same starting battery; they are independent of `greedo-win.txt`.

No ROMs, batteries, or emulator states are included. The public patch has not changed.

**Next step:** Defeat Muspel, then verify the reward and Nezad handoff.
