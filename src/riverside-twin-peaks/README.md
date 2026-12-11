# Riverside Hut to Twin Peaks

From the native Codcolis checkpoint, returned to Shu’s bedside, replayed his clue and the group’s discussion, and followed Harpy from the Mydous gate to the south ridge. A separate native replay entered Twin Peaks and watched Harpy climb ahead. Three ropes were traversed with the native controls; the upper ridge reopened in a fresh desktop mGBA process. All replays ran without the Soul Doll Adapter.

The new display change hides the duplicate Japanese subtitle on the Twin Peaks arrival screen, leaving the stock English banner untouched. The paired native captures differ only within the subtitle band at (136,145)–(223,160). The English Spirit Dew chest caption was already readable and is unchanged. The new pickup remained in inventory after a fresh Continue.

The parent and modified pursuit and entrance exports matched byte for byte. The chest exports did not match byte for byte, and the longer upper-ridge replay was verified on the modified build only: it includes a normal flee from the Troll encounter. This checkpoint does not yet verify the Harpy encounter or its reward.

## Reproduce

Run `python localize_twin_peaks.py BASE.gba OUT.gba` with the [Mydous quarantine checkpoint](../mydous-illness/README.md), SHA-256 `e1028d3323984faa3a9c3b2e072ca9875ab4b45e8ce0b88be3ac9794b9128dc8`. The output is `08eb9a17143969b312d585e79984d3787ea4ca8ed0ed0a15ae073b34f120d42e`.

Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) and fixed RTC epoch `1797131000` UTC. Substitute the fixture for `@BATTERY@` in the tapes: Codcolis for `riverside-pursuit.txt`, South Ridge for `twin-entry.txt`, and the foothill fixture for the rope and chest replays. Use the resulting native saves for the cold checks. The harness exported a 64 KiB battery; cold checks reattach the unchanged upper bank of the input. This verifies campaign reload in this harness, not phone or front-end retention of the upper bank. No ROMs, batteries or emulator state snapshots are in the repository.

[Native screens](../../preview/riverside-to-twin-peaks.png)

**Next milestone step:** Follow Harpy across the upper ridge, verify the encounter and any reward, then confirm the return to Mydous. The full public patch remains on hold.
