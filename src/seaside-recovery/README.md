# Recovered campaign: Middlesouth to Seaside Path

This branch resumes from the freshly rebuilt Middlesouth battery, not the
missing late-game Twin Peaks battery. It preserves the native route through
the shallows and into Seaside Path. Tested in desktop mGBA 0.10.5, without
the Soul Doll Adapter and with ordinary controller inputs.

## Campaign and display checks

- The Seaside Path arrival reused the existing English heading and removed
  only the duplicate Japanese subtitle. The paired native 240×160 arrival
  frames differed only inside `(132,146,223,160)` (half-open rectangle).
  The other five captured frames in the route matched pixel for pixel.
- Both builds wrote the same native 64 KiB Seaside Path save
  (`516e5dddafbe7843695f27fd7557c790e1e4c59985e733b2b32e15f8457d64ba`).
  The updated build cold-continued inside the cave from that unmodified
  export. This does not certify virtual Doll data in a separate flash bank.
- A separate natural Wisp encounter near the entrance gave **16 XP**
  without the adapter. The ordinary attack notice in the recovered
  preview still mixed Japanese with the actor name, so the existing
  English attack-caption fix was rebuilt with separate tile space from
  the new No move caption. The player notice rendered “Ally attacks!”.
  Both Wisp runs earned 16 XP and produced byte-identical native saves
  (SHA-256 `b365d03f16d1d66c7cdf85f730d22eeae5323d208811d7ac83b924239b023f56`).
  The updated Wisp save also reopened after a full mGBA restart. The
  opponent attack notice was not captured in this one-hit encounter.

![Seaside Path recovery and display comparison](../../preview/seaside-recovery-preview.png)

## Reproduce

1. Build the [fitted-caption development ROM](../no-move-battle-qa/README.md).
2. Run `python rebuild_coastal.py FIT.gba COAST.gba`. This calls the existing
   [coastal cleanup](../coastal-banner-cleanup/README.md) with the recovered
   build pinned by SHA-256. The underlying pointer and tile guards remain
   in force.
3. For the attack captions, run
   `python rebuild_attack_cues.py COAST.gba ATTACKS.gba --font /usr/share/fonts/truetype/liberation2/LiberationSans-BoldItalic.ttf`.
   They are independent of the actual depleted-move trigger.
4. Use the [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py),
   [arrival tape](seaside-replay.txt), and [cold tape](seaside-cold.txt).
   Replace the battery placeholders with your matching disposable inputs
   and run from separate working directories.
5. The [Wisp tape](wisp-victory-replay.txt) starts from the same Middlesouth
   battery. To match the test timing, compile
   `cc -shared -fPIC -O2 fixed_rtc.c -o fixed_rtc.so` and set
   `TZ=UTC QUEST_TEST_EPOCH=1797111200 LD_PRELOAD=/absolute/path/fixed_rtc.so`
   for that run.

The full late build, actual depleted-move trigger, and Twin Peaks reward
remain unverified in this recovery pass. The public patch is unchanged.

**Next milestone step:** Continue from the recovered Seaside Path save through
the remaining cave rooms to the village and ferry, while restoring the exact
Twin Peaks test inputs.
