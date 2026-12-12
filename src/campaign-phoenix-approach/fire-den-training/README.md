# Fire Den training and 128 KiB campaign replay

**4/10 project milestones verified. Phoenix and the credits remain open.**

## Fire Den

A second native Salamand win yielded **Clear Mind** (item 18). The battle reward was still Japanese while the bag already used the English name. The scoped caption patch now shows **Found: Clear Mind** without altering the drop, item effect, enemies, or known field text. The matched native mGBA captures differ only within the reward label. Both 65,536-byte Save exports were identical, SHA-256 7560c1b5639f9deb6e1a0c83b7e736b855319d14cb51ad879e48713e831c1979, and the patched cold Continue preserved every byte. This was an ordinary win with Flood; the Fire Trial boss is not cleared.

## A faster native training path

On unmodified SkyEmu v4’s Linux GBA save engine, the same native 176 XP Doll chose **XP** at the Wind Lea prompt. The return at ten minutes rewarded **112 XP**, to 288, and a separate eight-hour fixture rewarded 123 XP, to 299. A zero-elapsed comparison gave no XP. The first two legitimate rewards survived separate restarts and did not repeat. These are native test-clock cases, not changes to reward rates, save stats, timers, or gates. They are separate from the level-10 Fire Den campaign battery.

The 288 XP battery then traveled normally from Middlesouth to Seaside Path, used the original Save menu, and cold-continued inside the cave on **one 128 KiB file**. Its original 65,536-byte Doll bank was byte-identical across the campaign save. XP remained 288 and no quest was pending. Stock mGBA’s clock issue and the actual Android app remain unverified here.

## Reproduce

Run the caption builder against exact clear-mind.gba SHA-256 50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d or the current integrated diary build edcb650f76875442ece0b5a0c50abfd4cfaa5c17d3444245c875212a344edd9b. Output hashes respectively d79a0135f310d52c2f812b856f855bea5d83ca5626703ca53a476259f20cfa33 and c011e107d973dc681ccf46cb3d48868e32240468f5d06a2105a821bbb164db85. Use den-salamand.txt from the verified inn-rested battery at the pinned mGBA epoch 1797111200.

Wind Lea tapes run with the upstream SkyEmu v4 engine and the existing disk replay harness. Use the genuine 176 XP battery 3b1124cf04a7780270ba70a17b1d59b8400396feef4ebf4b558d3463df2606a2 with the diary build, depart at 1797112800, and return at 1797113400 (short) or 1797141600 (long). The short output 46dcf0d8c5bd3ecb7a97be822769e2e2327f57d2f648a859ba884da5f28f7fb1 is the input to the Seaside tape on the integrated caption build. Seaside cold output: fe29184c2403213751a39db3d17c17c20b07ea9258c44904b5b543cf2a63d40e.

[Native 240×160 captures](../../../preview/fire-training-and-xp.png)

**Next milestone step:** Continue the Fire Trial as a normal battle and keep verifying the separately owned 128 KiB Doll through story checkpoints. Do not mix the two campaign saves.
