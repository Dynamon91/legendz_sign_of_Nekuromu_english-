# Recovered campaign: Agadia and Chimera

The recovered campaign reaches Agadia Village without the Soul Doll Adapter.
The English arrival was captured at 240×160. From a cold native entrance
battery, three separate Hellhound fights clear the square, then Chimera
appears in front of the temple. The Chief's post-victory conversation
points to Muspel beyond the eastern volcano. The native Chief's-house save
was reopened in a fresh mGBA process.

## Localization checks

- Restored 59 battle item Help descriptions. Fourteen were shortened to
  fit the native two-line panel. Spirit Dew's Help was captured in a
  natural Cait Sith encounter, preserving its **30% HP** recovery text.
  The other entries passed the builder's checks, not 58 separate live tests.
- Restored the Chief's English nameplate. The portrait and event script
  are unchanged.
- In a separate genuine Chimera battle capture, the reward was **38 XP
  and a Flame Card**. The stock reward mixed Japanese and English. The
  recovered build now displays **Found: Flame Card** in a compact font;
  the item remained in inventory after restart. The narrow hook handles
  that one name only in the battle reward display; field item lookups and
  the reward selection are untouched.
- The continuous route on the final candidate gave **Silver Stone**
  instead. The tests do not imply that Flame Card is a guaranteed drop
  or that the two complete runs produced byte-identical saves. The
  separate battle display captures use the same genuine encounter state.

![Native-size captures, shown at 2×](../../preview/agadia-recovery-preview.png)

## Rebuild and replay

1. Build the [Centaur road candidate](../centaur-recovery/README.md),
   SHA-256 `7851542ecee171006dfc0851e936ddf586cafb05e72ab9bbce1a1f23ebbe3092`.
2. Run `python build_agadia_recovery.py ROAD.gba AGADIA.gba`; it verifies
   each stage and refuses to overwrite an existing output. Expected
   SHA-256 `f0ed60d423609fa67446801676f4b50648fa946c2ef612c2a71eeca9d2d6707b`.
3. With the [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at `1797111200` UTC,
   feed it [agadia-rescue-replay.txt](agadia-rescue-replay.txt). Replace
   `@AGADIA_BATTERY@` with the exact native Agadia entrance battery
   (`8b598d14ca41e14720f0ff53a062faefe61b7cf75f8f531ecf2f4dc32c4afa39`).
   It can be recovered with the [existing Lighthouse-to-village route](../marinova-agadia-road/README.md)
   on the **Centaur road** candidate and its native Lighthouse battery;
   the different baseline without the arrival edits needs a different
   cadence for its extra encounter.
4. Use [agadia-cold.txt](agadia-cold.txt) with the unmodified Chief's-house
   export in a new emulator process. The recovered native Chief's-house
   fixture has SHA-256
   `e5fac4da1dde44121d1adfc5de6bfbbb0e1e191b41c1d6c05977bdadef819881`.
   No ROMs, batteries or emulator state files are in Git.

The 128 KiB virtual-Doll storage behavior, real depleted-move trigger,
and Twin Peaks remain open. No new public patch was released.

**Next milestone step:** Report to Mia, verify Triton's eastern-volcano
handoff, and save at the volcanic passage.
