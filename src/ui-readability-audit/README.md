# Native-size visual checks

At 240 × 160, check actual game captures before judging an enlarged
preview. Look for letters blending into the background, clipped first
or last pixel rows, and unintended gaps between letters. Exercise
every mode that shares the changed graphics. For fixed-size tiles,
compare before/after frames: label pixels should stay inside the
approved region. Inspect an animation across several frames so a
blinking cursor or scrolling label is not misidentified as corruption.

For this checkpoint: the checks covered all four Skill List sorts,
Doll Care, Soul Doll Details, XP Sharing, title, name entry, Lindblum,
Giant Crab entrance/HUD/Help and Wisp entrance/HUD. Giant Crab was
beaten in mGBA; Victory, 21 XP and Spirit Dew were compared with the
prior preview. Not a complete campaign run.

Compare paired PNGs with compare_audit.py from a folder containing a
qa/ directory populated with old-<case>.png and new-<case>.png captures.
The scripted input replay, ROMs and savestates are not distributed.
