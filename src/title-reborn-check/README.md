# Existing-save New Game prompts and Reset → Reborn replay

The title screen had untranslated warnings when a player with a save
chose New Game. Thirteen pages now cover starting over, the Soul Doll
reset requirement, the active-quest warning, Yes/No, and the ensuing
save notices. The patch changes only the relevant dialogue pointers and
adds English text. It does not change how choices or saves work.

## Verified paths in mGBA

- Declined New Game on a copy of the reset battery. The existing
  Middlesouth campaign reopened, and its lower 64 KiB matched the input.
- With a quest already active, read the English interruption warning,
  used the native Yes choice on a disposable copy, and saw the two
  English save notices.
- On a **separate copy** of the reset battery, started New Game and
  played through the prologue. Opened **Talisdam → Reborn**, hatched
  the new Hexadragon and confirmed its default nickname, **Ally**. Ally
  appeared in the room afterward and was visible after a full restart
  and Continue. The battery's lower bank didn't change until Reborn
  saved the new campaign. New Game is not a way to keep both campaigns
  in one slot; use a separate save copy for this test.

## A lab-only regression fixed during the replay

Fresh Reborn and an Auto-Quest return use the same virtual write. The
capacity lab set “Doll save failed” before its quest-key check, so a
successful first Reborn incorrectly showed the failure warning. The
guard now checks for an actual quest key before setting that warning.
The revised run showed the normal synchronization result and produced
the same battery as the earlier lab. A real post-quest write failure
still showed the warning when its storage was deliberately blocked.

The public download contains **only the title text update** on the
existing Windhome preview. The post-return persistence and storage
lab remain experimental. The reboot test checked the newly named Doll
in the campaign, not a second campaign slot or Auto-Quest with the new
Doll. The core exported only 64 KiB for this particular path; that is
not an instruction to truncate an existing 128 KiB battery.

## Reproduce

Build the title update with `build_start_warning.py` from the exact
Windhome preview ROM, or from the documented capacity lab. The
`replay_reborn.sh` controller trace expects the project's mGBA libretro
runner and fixed-clock library in its working directory. Send a
disposable post-reset battery into the test. No ROM, battery or state
file is distributed with this code.
