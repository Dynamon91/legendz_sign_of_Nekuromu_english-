# Phoenix cleared on the continuous campaign

Level-13 Ally defeated level-20 Phoenix with **Twin Claw**, one Power
Stone, one Mystic Vial, and one Dew Vial. This was an independent
controller-only replay from the same 128 KiB campaign, not an imported
state or a change to combat. The ordinary game awarded HP Essence and
Volcano confirmed that the trial was passed. The Command Emblem and
Elemental Drive tutorial followed. Dino then directed the party to the
boat in Dermaiden for Marinova.

[Victory](victory.png) · [Emblem dialogue](command-emblem.png) ·
[Elemental Drive](elemental-drive.png) · [Dino's ferry instructions](dino-ferry.png)

The ordinary Save completed in Fire Den. A new SkyEmu v4 process reopened
in Volcano's chamber. Volcano gave his post-trial rest dialogue rather
than restarting combat. The file stayed **131,072 bytes** and the entire
upper half was identical to the native battle input, including the
virtual Soul Doll journals. No peripheral, separate accessory file,
patch stacking, or ROM/save upload is involved.

[Post-trial dialogue after restart](volcano-after-restart.png)

## Reproduce

Use the [Phoenix Reborn lab build](../README.md) (SHA-256
`3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`),
stock desktop SkyEmu v4 and epoch `1797113400`. Start
`phoenix-clear-and-save.sky` from the exact [native equipped checkpoint](../equip/README.md)
(SHA-256 `1e3b6a7dee236bf9ae812a795ba50999c6a5c3a178f630b0881709c365c64f69`).
Load the resulting ordinary battery on the independent cold replay
`phoenix-cleared-cold.sky`. This trial leaves the public patch unchanged.

**Progress:** [████░░░░░░] 4/10 project milestones verified.  
**Next milestone step:** Take the Dermaiden ferry to Marinova and keep
going toward the campaign ending.

## English reward caption

The separate `localize_phoenix_loot.py` candidate turns the original
Japanese drop label into [Found: HP Essence](hp-essence-loot-en.png).
The identical winning replay reaches the correct native reward.
The complete English label fits on the 240×160 display. No item or
battle record changes. Loot-only development ROM SHA-256:
`1e337d74809c212b932447ee1127441b35893eb756794a996d86f54b85fe4011`.
