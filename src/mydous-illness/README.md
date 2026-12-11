# Mydous illness investigation and quarantine gate

- Replayed the Mydous temple's Transfer Gate without the Soul Doll Adapter. The Priest allows the summoning, Leila and Dino arrive, and the party discusses Shu's illness. Dino leaves to check on Shu and Leila agrees to help investigate a cure. Native Save and cold Continue work in the temple room.
- Replayed the quarantine sequence from the cold temple checkpoint. The guards first stop the party, then take Leila for questioning. The General asks for proof and reopens the gate so the party can investigate. The route walked out to Codcolis and cold-continued outside the town.
- Localized three Japanese nameplates: Priest, Boy and General. The Priest and General matched scene comparisons changed only the nameplates. The boy was verified during normal infirmary dialogue, with no clipping; the compared frame also shows small animation differences. No script, story flags, requests or gate requirements were changed. Parent and patched lower-bank exports match byte for byte for both the temple and quarantine routes.

## Reproduce

Run `python localize_mydous_speakers.py BASE.gba OUT.gba` with the [Mydous Entry Pass build](../mydous-entry/README.md), SHA-256 `467358b43f2b25db8e8f700682b5d658bbdb84a54a9ffddc9298c4b213955019`. The output is `e1028d3323984faa3a9c3b2e072ca9875ab4b45e8ce0b88be3ac9794b9128dc8`.

Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) with fixed RTC epoch `1797131000` UTC. Substitute the fixture for `@BATTERY@` in each tape. Start the temple story from the inner Mydous native fixture. Use its saved temple fixture for the infirmary and quarantine tapes; use the corresponding native results for cold Continue. The 64 KiB exports were reassembled with the exact unchanged upper bank of the input, so this verifies campaign Continue, not phone or front-end retention of the upper bank. No ROMs, batteries or emulator state snapshots are in the repository.

[Native screens](../../preview/mydous-illness-and-gate.png)

**Next milestone step:** Return to Riverside Hut, check on Shu, and verify where the next lead takes the party. The full public patch remains on hold.
