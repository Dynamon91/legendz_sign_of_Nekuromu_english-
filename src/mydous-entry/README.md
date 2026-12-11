# Daraos to inner Mydous, with battle-caption fixes

Three desktop mGBA tests use the published controller tapes and private native battery fixtures without the Soul Doll Adapter.

1. **Negative gate:** Follow the Daraos illness lead through Codcolis and approach Mydous without the Entry Pass. The guard stops the party to prevent the fever spreading. The test saves at the gate and cold-continues at that checkpoint.
2. **Positive gate:** From Daraos, speak to Leon at Riverside Hut, meet Shu and receive the Entry Pass from Wolfin. Return to Mydous. The guard examines the pass and lets the party through. Native Save and cold Continue reopen inside the town. The approach was scouted with the [original player walkthrough](https://bbs.newwise.com/thread-124437-1-1.html); the gate, item and story behavior were verified in the local replay.
3. **Battle display:** The new space before `appears!` in the Mermaid encounter is visible at native 240×160, with differences confined to the caption. The fresh Kraken fight shows `M. Def. up!` using the game's existing color palette, with changes confined to the original 64×32 sprite. Kraken still drops Silver Stone and the mGBA save export is byte-identical to the parent. The Mermaid/ferry replay exports are also byte-identical.

The Codcolis and Riverside Hut English titles are preserved. The Mydous arrival title now matches the dialogue and map; all three duplicate Japanese subtitles are hidden. The aligned Codcolis and Mydous shots are pixel-identical in the central scene. The father and guard lines were also pixel-identical. The no-pass route exports differed by 14 bytes; full save parity is not claimed for that route.

## Build and evidence

Apply these builders in order to the [verified Kraken/Daraos checkpoint](../kraken-daraos/README.md): `localize_entrance.py`, `localize_mydous.py`, `localize_buff.py`, `localize_hut.py`. The buff builder uses Pillow and DejaVu Sans Bold Oblique. The finished development build has SHA-256 `467358b43f2b25db8e8f700682b5d658bbdb84a54a9ffddc9298c4b213955019`.

[Native screenshots](../../preview/mydous-entry-and-captions.png)

Run the tapes with the [mGBA runner](../agadia-rescue-checkpoint/interactive.py), fixed RTC epoch `1797131000` UTC, and replace `@BATTERY@` with the appropriate fixture. Use the Daraos arrival battery for the no-pass and Entry Pass replays, the Small Shrine entrance battery for Kraken, and the cleared Kraken battery for the Mermaid/ferry replay. The cold tape uses the corresponding route's resulting native lower 64 KiB plus the unchanged upper 64 KiB of that input. This verifies campaign reload in this harness, not phone or front-end retention of the upper bank. No ROMs, batteries or emulator state snapshots are in the repository.

**Next milestone step:** Visit the Mydous temple and verify the illness investigation and next story gate. The full public patch remains on hold.
