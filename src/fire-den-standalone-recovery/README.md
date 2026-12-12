# Fire Den, Cure, rental text, and single-file Soul Doll verification

**4/10 project milestones verified.** Public patch unchanged. No ROM, native battery, emulator state, compiled core or app is distributed.

## Normal standalone battery saves

The unmodified **SkyEmu v4 save backend** opened a genuine 128 KiB save with the same virtual Doll at 76 XP. An in-game Save wrote a single ordinary battery file. A fresh process accepted the Doll, departed on a second Wind Lea quest, then cold-returned and awarded 50 XP (126 total). A further restart retained 126 with no duplicate. No repeated conversion, companion save, save state, or custom core was used. The Android app itself was not tested; this is its shared backend on Linux, not Android storage or pause/quit verification. The existing stock RetroArch warning still applies to the tested mGBA 0.10.5 frontend pair. A genuinely missing old Doll record cannot be reconstructed by padding. [Method, limits, and replay source](STANDALONE-QA.md).

## Fire Den

- A naturally opened chest awarded **Crit Stone**. The field-pickup label now agrees with the existing inventory. Matched controller runs on the prior and patched lookup produced byte-identical actual 64 KiB saves, SHA-256 `bdcf3410305b06f75bca72a7f584a164d8376a7c4282433091fc57deb22e9d77`; the item remained after a separate restart.
- Equipped **Cure** through Talisdam and cast it in a real Humbaba encounter. Its move screen showed a cost of 8 MP and the native cast activated the existing **HP up!** cue. This was an ordinary button replay, not an injected battle or item. Did not defeat the Den boss. The other two target chest labels, HP Essence and Fire Crystal, are carried forward as guarded source but not live-verified on this recovery branch.
- Source: `localize_den_pickups.py` from the exact Undersea route ROM SHA-256 `c76259d147bd5fb1e68d6d3ddb417995a92f68c9005e1e508649ed38a1474328`; output `84ec3decaf356ec6f1d65d9137cbbb1740f72a312fc6200d2410934b29280735`. For the earlier isolated Cure replay use `--without-crit` (SHA-256 `bb100cc32612951c6b59fae5b5abddd16ae5f3af5a0297572e33453390e4ca0d`). Both start from the native Den entry SHA-256 `ced6c56cd214c90dd8c58f9693b116430586857776828a314b6e1f50443f52b4`.
- Use the controller tapes with TZ=UTC, fixed RTC epoch 1797111200 and the [mGBA runner](../agadia-rescue-checkpoint/interactive.py). Freezes or other defects beyond the pictured test paths are not certified.

## Additional English

- Wisp and Ifrit now have English rental nameplates. Ifrit’s two dialogue pages were translated as well. Verified native transactions on the isolated rental build over all three tested choices: Carbuncle, Wisp, and Ifrit; each kept the wallet at 100 coins. The full English Carbuncle portrait name did not fit safely, so its original portrait nameplate remains unchanged and its English dialogue is retained.
- `localize_ifrit_and_speaker_names.py`: exact input `e9ee36f657876cc378f5629e884f3b19f8bddbe4a51554427d296b4ba382dd07`, output `b7573147d80857ffbd90abff83a65bddd378d8c091c37332f3ceadcff9062d85`. This is a separate verified development candidate, not a claim that the latest campaign and save backends were tested together end to end.

[Fire Den and rental screenshots](../../preview/fire-den-standalone-recovery.png) · [Standalone save screenshots](../../preview/standalone-skyemu-v4.png)

**Next milestone step:** Verify HP Essence and Fire Crystal in this route, continue through the Den, and test the single-save workflow in the actual Android app.
