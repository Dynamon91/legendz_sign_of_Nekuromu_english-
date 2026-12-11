# Fisha Village and Small Shrine

Starting from the native Jogjaga shore battery in desktop mGBA, reached Fisha, spoke with the Elder, crossed the southern shore, entered Small Shrine, saved through the field menu, and used Continue in a fresh process. No physical accessory or virtual accessory plugin was attached. Controller replays are provided for the parent and updated builds; neither uses emulator states. Replace `@BATTERY@` with your own matching fixture. Fixed RTC: `1797131000`, UTC.

- The arrival overlay changes `FEESHA VILL` to `FISHA VILLAGE` and `SMALL CAVE` to `SMALL SHRINE`, matching the English dialogue and field names, and hides both redundant Japanese subtitles.
- In paired 240×160 arrival captures the central scene (rows 18–142 inclusive) was pixel-identical. The Elder's dialogue was also pixel-identical. The two arrival titles fit at native size, with no overlapping or clipped characters.
- The builds took slightly different controller timings near the second approach, so the resulting campaign exports are not asserted to match byte for byte. The source change is limited to the two banner rows and reserved text bytes.
- The mGBA libretro test harness exported 64 KiB. For the cold check, the unchanged upper bank from the same input fixture was reattached to that export. This verifies the campaign checkpoint, not automatic expanded-save persistence or phone compatibility.
- The shrine encounter and ferry to Daraos remain unverified. Fisha’s optional Doll rental flow was found during scouting but is not certified by this checkpoint.

[Native screenshots](../../preview/fisha-small-shrine.png) · [Updated controller replay](patched-replay.txt) · [Parent controller replay](baseline-replay.txt) · [Cold Continue replay](cold-replay.txt)

Development build SHA-256: `1eb67b83d5e486f8341735b11af43fbd34a7c237b68e2f9eaca0a6112bd01f45`.

## Next milestone step

Clear the Small Shrine encounter without the adapter, verify the reward, then confirm the ferry handoff to Daraos. No public patch is published by this checkpoint.
