# No move: battle display and native opening replay

The generic battle ticker scrolls over the Giant Crab's raised claw. The
first English draft was too wide for the longer enemy name, so this follow-up
puts `: No move` into a 58-pixel suffix, retaining the nine-pixel native
letter height. Only two caption bodies and four private battle glyphs are
affected. The builder is pinned to the recovered public-preview test build
and refuses occupied glyph space. The regular public patch stays unchanged.

## Reproduce the display check

1. Rebuild the public New Game Warning preview from the clean BLVJ rev. 0
   ROM and apply [the two-record builder](../no-move-caption/localize_no_move.py).
2. Run `python fit_caption.py FIRST.gba FIT.gba` with the Liberation Sans
   Bold Italic font at its default path (or supply it with `--font`).
   Expected test build SHA-256:
   `e08c621601c8903accd92e9385dd64b3660065b88b7033a7e5a62c35905a14bc`.
3. Run `python display_fixture.py FIT.gba PRIVATE-DISPLAY.gba` for the
   isolated display test. This routes attack/miss notifications to the
   no-move captions for the two actor substitutions. The two genuine
   no-move references are left as-is. Do not distribute or use this test
   fixture as a gameplay build.
4. Use [the mGBA driver](../agadia-rescue-checkpoint/interactive.py)
   with [scout-replay.txt](scout-replay.txt) on the first candidate to
   make a disposable pre-shrine state. Substitute its absolute path for
   `@SCOUT_STATE@` in the [display-only tape](display-replay.txt) and
   run the fixture in a separate directory. Keep the state private.

These are captures from the real mGBA battle ticker, not mockups. They
test text display with both native name tokens. They do **not** show the
actual depleted-move trigger or verify the final Twin Peaks battle.

![Native battle display fixture](../../preview/no-move-live-display.png)

## Recoverable opening replay

Run the interactive driver with [replay.txt](replay.txt) from power-on. This
tape uses no imported battery or save states. It confirms the tutorial's
**Yes** choice, hatches Ally via Reborn, goes through the Lindblum and Giant
Crab scenes, and performs a native Save at Middlesouth. Run
[cold.txt](cold.txt) in a fresh emulator process on the exported battery.
Save SHA-256:
`5dd5e9b41576aa935224664865f80948408d97a30eb81e74b7197c126a28890d`.

The unmodified public preview and the initial spacing candidate both
completed the power-on tape with matching 64 KiB saves, and all nine
sampled 240×160 frames, including cold Continue, matched pixel for pixel.
The final fitted build also replayed the segment from the genuine
pre-shrine state using the original battle references, made an identical
native Save, and cold-continued with an identical view. A native 128 KiB
storage test, a late-build integration test, and the actual depleted-move
trigger remain open; the diagnostic redirection is not used in those tests.

**Next milestone step:** Restore the exact late Twin Peaks build and save,
confirm the actual depleted-move trigger on that build, then finish the
two-phase fight and verify the reward and story handoff.
