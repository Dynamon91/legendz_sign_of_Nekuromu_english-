# Fire Den to Golem Forest after the Fire Trial

From the same adapter-free post-trial campaign, Ally climbed out of
Fire Den, retraced Undersea Way and crossed Galeria to Golem Forest.
A native Seahorse victory raised Ally from level 13 to **level 14**.
A later native Wyrm victory awarded Antidote. No item or level was injected.

[Back outside at Galeria](back-to-galeria.png) ·
[Wyrm's native reward](wyrm-defeated.png)

A separate text-only build showed [Found: Dew Vial](seahorse-dew-english.png)
on the same Seahorse replay. The matched native 240×160 difference was
entirely in the bottom caption, x60–238 and y145–159. The builder filters
item 2 and the battle Found script, leaving field pickups and battle
behavior alone. This is not a new patch release.

## Reproduce

Use the [Phoenix Reborn lab build](../../README.md), stock SkyEmu v4
and UTC epoch `1797113400`. Start `forest-return-save.sky` from the exact
native Fire Den rope-room return battery, SHA-256
`c5dc8ab3050386142d4f9de6e0b076cde6b0df9c698cb905548d61294ddc3517`.
The normal output reopens at (212,32) in Golem Forest in a new process.
The full 128 KiB file and its original upper bank remain unchanged.
[Native cold checkpoint](forest-return-cold.png).

The Dew Vial caption is captured by `dew-vial-replay.sky` on a separate
copy of the same starting battery; run `localize_dew_vial_loot.py` on
the base lab build. Text-only candidate SHA-256:
`bd4445ffb12e1658ba287d10b432d1edca774913bb9796a9c936f5e3c0e012f2`.

**Progress:** [████░░░░░░] 4/10 project milestones verified.  
**Next milestone step:** Leave Golem Forest by the main trail and take
Dino's ferry from Dermaiden to Marinova.
