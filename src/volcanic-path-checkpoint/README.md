# Volcanic Path checkpoint

The route begins with the genuine Agadia Chief's-house battery save from the previous checkpoint. A native Continue in desktop mGBA 0.10.5 loads Ally without a Soul Doll Adapter. Head back through Rigor and Marinova, return to Mia, and follow her new assignment. She asks the party to check on Nezad and opens the passage through the volcano. Triton recognizes her authorization and steps aside. The route crosses that gate, wins the first wild encounter (Salamander on the control build; Hellhound on the localized build), enters the interior cavern, and saves through the game's menu. Restart and use Continue to reopen at the cavern entrance.

## Localization change

The arrival already says **VOLCANIC PATH** in English. A second, Japanese copy was visible at the bottom. The guarded builder redirects only the Japanese pointer in arrival row 12 to a native empty string. English lettering, art, timing, other labels and all campaign logic stay intact.

## Reproduce

1. Reconstruct the verified Agadia Fire Crystal development ROM; see the [previous checkpoint](../agadia-rescue-checkpoint/README.md).
2. Run `python localize_volcanic_banner.py AGADIA.gba VOLCANIC.gba`.
3. Replay each version with `python replay_volcanic_path.py ../agadia-rescue-checkpoint/interactive.py ROM CHIEF_BATTERY RTC_SHIM OUT`. Use the same mGBA core and fixed RTC fixture described in the previous checkpoint.
4. Compare the output images and battery exports with `python verify_volcanic_path.py CONTROL FINAL`. Run both replays and the verifier with `--entrance-only` for the parallel check before random encounters.

The input battery is the verified, prior native fixture; the replay uses no edited progress flags or injected Doll data. The core exposes the native lower 64 KiB bank after starting the game. This replay keeps the fixture's unchanged upper bank for the subsequent cold Continue check. It is not a general save migration tool.

- Input development ROM SHA-256: `712204fc3e4ae16aef0d57dce48215eec0eab933211afb89bf505b761f410df3`
- New development ROM SHA-256: `0b9da63d49b1988d63907354cc0267f93a72e099b04aba078262cb5c6c3858fe`
- Resulting localized cavern battery SHA-256: `615c625ab4b04348156a525a30fc0cead7817d586ac1370eadc78ec47962f8e4`
- Chief's-house battery SHA-256: `b1c2b1fc9a32344a539e39ddd101eb49db2186841e126e4eb7507180b2a03e26`

In both replays, 15 matched story, field, save, and Continue frames were pixel-identical. The arrival changed only in rectangle `(132,146)-(223,160)`. The first random battle differed across the full runs, so the resulting saves are not asserted to be byte-identical. Before that battle, both builds saved and cold-reopened at the same spot; the lower bank differed at six bytes, recorded by the verifier. Only two bytes of the ROM differ.

[In-game screenshot comparisons](../../preview/volcanic-path-checkpoint.png). ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Traverse the interior cavern, reach Nezad, and verify Mia's assignment there without the adapter. Check the arrival label and dialogue in gameplay.
