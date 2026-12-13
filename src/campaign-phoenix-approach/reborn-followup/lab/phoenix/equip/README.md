# Native Twin Claw equip and Fire Trial

From the same saved Phoenix approach, **Talisdam → Skills → Equip** is
the toggle menu. Select Twin Claw, then press A: its marker changes
from orange to yellow. **Reorder** is a different menu and is not
required. Flood remains active. A normal field Save produces a single
128 KiB battery whose upper bank is byte-for-byte unchanged.

A fresh SkyEmu v4 run from that battery opened the original Fire Trial
and showed Flood and Twin Claw together under Fight. The eight-cell battle
label cuts off the final “w”; the actual move played and the attack
banner showed **Twin Claw!** in full. No moves, damage rules or stats
were injected.

[Equip menu](twin-equipped.png) · [Fight menu](twin-in-fight-menu.png) ·
[Attack banner](twin-in-action.png)

## Replay

Use the [Phoenix Reborn lab build](../README.md), stock SkyEmu v4 and epoch
`1797113400`. Treat all batteries as copies. Run `equip-and-save.sky` on
the verified Twin Claw Reborn battery. Load the resulting native
128 KiB `equipped.sav` in a fresh process for
`phoenix-twin-claw-trial.sky`.

The first Twin Claw reduced Phoenix's visible HP bar from 63 to 56
pixels; a Power Stone-boosted Twin Claw later reduced it from 56 to 44.
Ally brought Phoenix to 20 pixels in this opening, but healing and heavy
counterattacks later turned the battle around. This attempt ended in
the original defeat scene. The stocked pre-fight checkpoint was not
overwritten. The credits and final patch remain open.

**Progress:** [████░░░░░░] 4/10 project milestones verified.  
**Next milestone step:** Win the Fire Trial with the native loadout and
verify the reward after a cold restart.
