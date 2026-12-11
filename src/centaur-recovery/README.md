# Recovered campaign: Centaur, the Proof, and Triton's gate

This checkpoint starts from the recovered **Rockwall Cave entrance**
battery, not the opened-chest branch. A controller-only replay wins
Centaur without the adapter, receives the **Centaur Arrow**, speaks to
Odo, chooses Shu, and saves at the Lighthouse. A fresh mGBA process
reopens that save and shows the Arrow's **Proof of the Saga** description
under Key Items. The continuous replay and the exploratory run produced
the same 64 KiB Lighthouse battery:
`d8a0b72bea0d28c36174c32cd3a4ecef7d373626f590184adabc45aa792059a2`.

A separate native Lighthouse replay confirms Triton refuses entry before
the hand-in. After Mia accepts the Proof, Triton lets the party through.
The Road build wrote a native save just past Triton and reopened there
after a full restart (SHA-256
`601b8f4a37b29b446c64c336a84c06165484e1f7051af04bc2e8cb44d0c7a5d0`).
This verifies **the road gate**, not an arrival in Agadia Village: the
old village-arrival tape reaches an additional encounter on this
recovered campaign.

## Readability

- Reapplied the earlier 59-name battle Items fix to a battle-only table.
  The native Cait Sith comparison showed **Spirit Dew** in the English
  build. The update preserves item amounts, effects, Help text, and field
  inventory data. The other 58 names passed the code checks, not 58
  individual gameplay tests.
- Restored **Odo** after Centaur and **Messenger** during Mia's hand-in,
  both captured at native resolution. Reapplied the Rigor and Agadia
  banner fixes; the Agadia banner still needs a native capture on this
  recovered route.

![Native battle, item and story screenshots](../../preview/centaur-recovery-preview.png)

## Rebuild and replay

1. Rebuild the [Rockwall candidate](../rockwall-recovery/README.md)
   (`f6d03d579ea036e412a0e840c0944b5e01d3e5870272ad13da0e31d71a4d4548`).
2. Run `python build_centaur_recovery.py ROCKWALL.gba ROAD.gba`. Its default
   output is SHA-256
   `7851542ecee171006dfc0851e936ddf586cafb05e72ab9bbce1a1f23ebbe3092`.
   Use `--through-lighthouse` for the campaign tape below:
   `1c7cd09032a22b31a194e18ca23129dcd366869db837e4a7eb77684b5ad89c82`.
3. With the [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at `1797111200` UTC,
   feed it [centaur-replay.txt](centaur-replay.txt) against the Lighthouse
   build and the exact Rockwall entrance battery (SHA-256
   `9a38aa8e9ca8b6534f5894afec44c46dfad9789473ff64bc0f1017f89edd60ff`).
   Substitute the battery path for `@ROCKWALL_BATTERY@`, then use
   [lighthouse-cold.txt](lighthouse-cold.txt) in a fresh process with
   the exported battery.
4. For the pre-hand-in refusal, use `replay_to_agadia.py --before-mia`
   following the [earlier replay guide](../marinova-agadia-road/README.md).
   For the successful hand-in, use [road-replay.txt](road-replay.txt)
   with the default Road build and the Lighthouse battery. Use
   [road-cold.txt](road-cold.txt) on the unmodified checkpoint export.

The checks do not certify the separate 128 KiB Doll record bank, the
real depleted-move trigger, or Twin Peaks. ROMs, batteries and states are
not in Git. Public patch artifacts are unchanged.

**Next milestone step:** Finish the Agadia approach and cold-continue in
the village on the recovered campaign.
