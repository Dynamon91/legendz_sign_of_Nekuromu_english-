# No usable move: battle-caption candidate

When the equipped move has no remaining Element Power, the old message can
still appear in Japanese. This candidate replaces both player- and
opponent-name variants with **“[name]: No move”**. The actor token and
terminator are unchanged. The English message occupies the same nine cells as
the original suffix; the builder does not touch pointers, battle logic, save
data, or the game outside these two records.

## Checked

- Correct native records and unique references on BLVJ rev. 0 and the cumulative
  New Game Warning preview.
- Both records edited in place; every byte outside their text bodies matched.
  The tests also reject a wrong revision, shifted pointer, duplicate reference,
  changed text/token/terminator, or already-patched input.

```sh
python test_no_move.py INPUT.gba
python localize_no_move.py INPUT.gba PRIVATE-TEST.gba
```

## Opening regression in mGBA

The patched and unchanged public preview produced 16 pixel-identical
240×160 screenshots from cold New Game through the English name screen.
This checks for unintended changes outside battle. The
[controller tape](smoke-tape.txt) can be fed to the existing
[interactive runner](../agadia-rescue-checkpoint/interactive.py) in a fresh
working directory for each build. Use mGBA 0.10.5 and no imported battery.

![Opening smoke test at native resolution](../../preview/no-move-opening-regression.png)

This is source for a development test, not a release patch. Native battle
legibility and behavior are **not verified**. Capture both actor variants at
240×160 and compare the turn result with the same move, resources and input in
the unmodified development build before promoting this change.

## Resume Twin Peaks

Use the [previous verified battle checkpoint](../shiron-harpy/README.md) with
the exact upper-ridge native battery (SHA-256
`d2a2d7da25f09dec05b6cf7442b24f178dc7464e0dff032df8c794ab60d93e83`)
and final V Drive development build (SHA-256
`31f9479cc032e024c9bdf7577e42001dbb96487c7f6fa7f834864758915747a3`).
The public cumulative archive SHA-256 for its rebuilt ROM is
`efd5c65c1829ee0fdbec50372d699f35480d6d83dbbb570555555d4ded43f6e2`;
it is not that battle build and does not replace the required late-game
fixture. The clean Japanese dump and the public preview can be restored; the
late development overlays and campaign battery are still needed to resume
this replay. Keep ROMs, batteries, and emulator states out of Git.

**Next milestone step:** Restore the exact Twin Peaks test inputs, reproduce
the depleted-move notice on the development build, then finish the two-phase
fight with ordinary controller input and verify the reward and story handoff.
