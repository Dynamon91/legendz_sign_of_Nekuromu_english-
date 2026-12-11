# Recovered campaign: Mia and Volcanic Path

Continued from the recovered **Agadia Chief's-house** battery. The
controller-only replay returns to Marinova, crosses the market and temple
yard, and reaches Mia. She sends the party to Nezad via the Kalahari
Desert. Triton recognizes the new assignment and opens the eastern
route. The party enters Volcanic Path without the Soul Doll Adapter,
passes a native Salamander encounter, and saves in the inner cavern.
A full mGBA restart reopens there with Ally at level 5 and 100 coins.

## What changed

The established Volcanic Path banner edit was rebuilt on the recovered
branch. It changes exactly **two ROM bytes**, both in the pointer for the
duplicate Japanese subtitle. The rest of the scene and existing English
title remain untouched. In the matched native 240×160 arrival capture,
only rectangle `(132,146,223,160)` changed (half-open bounds). Fifteen
of the 22 paired frames matched pixel for pixel. The full baseline
replay encountered a different battle path and did not save inside the
cavern; no identical-save comparison is claimed.

![Native volcano-route screenshots, displayed at 2×](../../preview/volcano-recovery-preview.png)

## Rebuild and replay

1. Build the [Agadia rescue candidate](../agadia-recovery/README.md),
   SHA-256 `f0ed60d423609fa67446801676f4b50648fa946c2ef612c2a71eeca9d2d6707b`.
2. Run `python rebuild_volcanic_banner.py AGADIA.gba VOLCANO.gba`.
   Output SHA-256:
   `99e2336fc8a265ec0458a3f8850ce42d93576ae38bb9d6c612b0159d71fe54ff`.
3. With the [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at `1797111200` UTC,
   feed it [volcano-replay.txt](volcano-replay.txt). Replace
   `@CHIEF_BATTERY@` with the exact native Agadia Chief's-house battery
   (SHA-256 `e5fac4da1dde44121d1adfc5de6bfbbb0e1e191b41c1d6c05977bdadef819881`).
   This tape contains just controller inputs and screenshot/save commands.
4. Use [volcano-cold.txt](volcano-cold.txt) in a fresh emulator process on
   the unmodified native `native.sav` export, SHA-256
   `76f665c152c75e9b7d6c8e91f05df9c2162b2993cdcbdb6226c4c70274e42ba5`.
   This is a 64 KiB campaign save; this test does not certify virtual Doll
   data stored in a separate flash bank.

Nezad, the actual depleted-move trigger, and Twin Peaks remain open on
the recovered campaign. ROMs, batteries and emulator states are not in
Git. Public patch artifacts remain unchanged.

**Next milestone step:** Cross the inner cavern and verify Nezad's arrival
and the Elder's conversation.
