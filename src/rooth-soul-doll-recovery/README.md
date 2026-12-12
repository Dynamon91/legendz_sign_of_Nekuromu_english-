# Lakeside House, Nezad rentals and Soul Doll compatibility

Development only. **4/10 project milestones verified.** No new public patch. No game ROM, battery, saved state or private dump included.

## Campaign and English

- A two-segment, controller-only mGBA 0.10.5 replay from the verified Woods arrival explored the forest, entered Rooth Area and reached Lakeside House. Fell back from random battles without changing their rules. Spoke to Undine and Triton, used the native Save menu, then opened the battery in a new process. Native save output: 65,536 bytes, SHA-256 `ed318826165b1018b37388d51d3c3b41ad95ed9e9d9532ba5d2341258adcd5cf`. An earlier exploratory run reached the same spot but did not yield an identical file.
- `localize_rooth_recovery.py` removes the duplicate Japanese subtitle from the two field arrivals and preserves their English artwork. Visually checked both transitions at 240×160. An observed forest chest reward and some enemy/battle text still need review.
- `localize_rentals.py` translates the Nezad rental title, selection names, confirmation buttons and rented status. Runtimes naturally verified browsing, confirmation and the free ticket rental with 100 coins before and after. Some short species names are stock-width English aliases. The individual rental dialogue remains Japanese. A separate cancel/save check reached the same visible result with a 12-byte battery difference; no byte-parity claim.
- `rentals.txt` takes the exact Nezad pre-Leila native battery. Frame 6897 shows the list, 7840 the action choices, and 8510 the rented slot. Replace battery path placeholders in the tapes with local copies. Run via the [mGBA replay harness](../agadia-rescue-checkpoint/interactive.py), with fixed RTC epoch 1797111200 and TZ=UTC.

## Soul Doll

- The independent compatibility candidate makes desktop mGBA open 128 KiB at startup. Native disk reload used the same basename-matched-save loader as the desktop frontend; no late battery injection. Legacy lower-bank bytes were preserved and the new space was erased/blank. The patch issues bank selects only, not a byte program or erase.
- Genuine fresh Reborn wrote Ally's authentic Doll data. After cold Continue the native ownership check accepted it, and Wind Lea departed without the physical adapter. Another cold launch awarded **55 XP** (21→76); a fourth boot retained 76 with no repeat award and a byte-identical entire 128 KiB file. The disk-backed core also reopened that exact battery at 76 XP. [Detailed compatibility evidence](FLASH-QA.md).
- Old 64 KiB saves which never recorded an authentic Doll can continue their campaign but cannot recover that exact identity by expanding the file. The native ownership refusal remains in place. Do not copy Doll records between campaigns. On-phone and stock RetroArch frontend acceptance remain unverified.

## Integrated development check

`merge_candidates.py` accepts four exact inputs and refuses conflicting edits. Input SHA-256 values are pinned by the builders. Integrated candidate SHA-256: `c9b25a1602663384e9fa5fdbd18e91fd8feec70e24420da5cbf1d54bf80dd630`. Fresh mGBA cold rental replay and disk-backed 128 KiB reward reopen rechecked on this integrated build; the entire Auto-Quest playthrough was performed on the compatibility candidate before integration.

**Next milestone step:** Test a real phone emulator with native battery saves, then continue from Lakeside House toward Dermaiden and translate the remaining rental dialogue.
