# Small Shrine victory and the Daraos ferry

- From the native Small Shrine battery, reached Kraken through the lower ledge route, won with Ally in desktop mGBA, and saw the Silver Stone drop and the boat-clearance dialogue. Native Save and a fresh Continue preserved the cleared room and increased the Silver Stone count from one to two.
- From the native cleared battery, walked back to Fisha, chose Yes, arrived at Daraos and heard the town's illness lead. The Daraos save reopened in a fresh mGBA process.
- Two chest labels now display Aim Stone and Skull Card, matching field inventory. Each item survived a separate cold Continue. The Merchant and Old Woman nameplates now display in English; the arrival title is Daraos Village and the duplicate Japanese subtitle is hidden. Pixel comparisons confine the nameplate changes to the labels and the Daraos banner changes to the top/bottom title bands.

The matched parent and modified 64 KiB exports were byte-identical for each chest, Kraken victory and the ferry. Both replays use native controller input from battery data; no emulator states or device are used. The existing upper 64 KiB of each input fixture is reattached before cold Continue because this harness only exported the lower bank. This does not certify automatic expanded-save persistence or phone compatibility. No ROMs, batteries or emulator states are in the repository.

## Reproduce

1. Apply `localize_shrine.py` to the verified Fisha development build (`1eb67b83d5e486f8341735b11af43fbd34a7c237b68e2f9eaca0a6112bd01f45`).
2. Apply `localize_ferry.py` to the resulting shrine build (`3eec66d9165794ee3987c932f6c6f109557fe3ee3be826b0beb074a2dda6fcb1`). The output is `dac6ae3a03088eb33664c75af3ec3aab42c4d940bb8f021a1830a1047c6c1f9f`.
3. With the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) and fixed RTC epoch `1797131000` UTC, replace `@BATTERY@` in the controller tapes. Use the original Small Shrine fixture for Aim Stone, Skull Card and Kraken; use the matching chest, cleared or Daraos output for each cold test. Start the ferry tape with the cleared native fixture.
4. See the [native screenshot sheet](../../preview/kraken-daraos.png).

## Open checks

The Japanese magic-defense buff ticker in Kraken's fight and the crowded Mermaid battle entrance caption on the coastal return are still outstanding. This checkpoint does not certify the full battle UI or Daraos dialogue. No public patch is published.

**Next milestone step:** Follow Daraos’s illness lead toward Mydous and retest the two battle captions after localization.
