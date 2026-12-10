# Desert Path checkpoint

A cold Continue from the native Nezad save reprises the Dwarf pursuit in desktop mGBA 0.10.5 without the Soul Doll Adapter. Use Spirit Dew on Ally, leave Nezad, and see the Dwarf hide near the southern cave. Approach him from the left with the shorter route to avoid the random encounter. Win the fight, hear that hostile Legendz took over the abandoned mine, and enter the newly accessible **Desert Path**. A native Save and cold Continue reopen inside the path.

## Localization

- Removed duplicate Japanese from the **Kalahari West** and **Desert Path** arrival banners; the existing English text is preserved.
- Removed the duplicate Japanese sprite tiles from the **Wasteland** battle header; English, art and battle meters are unchanged.
- Localized two observed branches of the Dwarf drop to their existing English item names, **Stone Cure** and **Power Stone**. The guarded lookup applies only to the native battle Found ticker and copies the original item's metadata. The previous reward hooks and field item handling remain in place.

## Reproduce

1. Rebuild the [Nezad development ROM](../nezad-investigation/README.md).
2. Run `python localize_desert_passage.py NEZAD.gba DESERT.gba`.
3. With the verified Nezad battery, the same mGBA core and fixed clock as the earlier checkpoints, run `python replay_dwarf.py ../agadia-rescue-checkpoint/interactive.py DESERT.gba NEZAD_BATTERY RTC_SHIM OUT --short`. This is the uninterrupted cold route verified on the final ROM and produced Power Stone.
4. The default `dwarf_route.txt` is the longer route on the Nezad input ROM. It includes a wild encounter and gave the alternate Stone Cure drop. For the matched final-ROM comparison, use `--dwarf-state` with the genuine `before-dwarf.state` from the default-route replay on the input ROM. Those state-based checks do not substitute for the short continuous replay.
5. The frame verifier compares matching 240×160 captures by the declared names. It checks the exact changed regions of the new captions and confirms the inventory and cold reopening images match for the paired tests. The resulting save files are not asserted to be byte-identical across builds; the replay uses the same native story progress and the reward appears in the inventory as expected.

## Integrity

- Input development ROM SHA-256: `8e2c1dd948ae4b97f51aaa00437f9568af16ee8722f03f38b894953d4e1360b8`
- Final development ROM SHA-256: `32c4f387d113f683da61a7a2189a4478a9703b60bfe34f6df07741cee4375394`
- Input 128 KiB fixture SHA-256: `013e27615edf17736f9201f456039178b6996f04749381f96d0672def155ed7b`
- Native final checkpoint SHA-256: `51d91321b93fb454fb554e5d4a9b24367a7b6a932a6c5a6e8bfb2b859d82e221`

[In-game screenshots](../../preview/desert-path-checkpoint.png). ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Cross Desert Path, reach the Dwarf’s Mine, and verify its next boss encounter without the adapter. A defeated-battle message is still Japanese and is queued for a later localization pass.
