# Mydous after Twin Peaks: General handoff and Siren encounter
[████░░░░░░] **4/10 verified project milestones**

Descended from Twin Peaks using the original ropes, fled two normal encounters, and [reported back to the General](general-return.png) without replaying Shiron or the Twin Peaks Harpy fight. [Leila sensed another threat](general-9.png), and the native plot led to [Siren in the plaza](bb27.png). The campaign now has an ordinary [cold-verified save in the plaza](plaza-cold.png), before speaking to Siren. All 128 KiB survived restart unchanged, and the upper bank is identical to the Twin Peaks victory.

In the separate unsaved test, [Siren summoned another level 26 Harpy](town-harpy.png). Twin Claw and a Crit Stone got through Harpy and opened [Siren's own phase](crit-twin4.png). Sturl landed [110 damage](siren-sturl-b.png) in one observed action; the attempt ended with a [normal loss and retry dialogue](siren-sturl4.png), not a crash. Neither that result nor the spent Crit Stone is in the new plaza save.

In a separate display candidate, [General](general-return-en.png) replaces the Japanese nameplate on the return scene. With matching input, only (72,103)–(126,114) differs in the native 240×160 shot. Use the existing [nameplate formatter](../mydous-quarantine/GENERAL.md) and `general-return-caption.sky`; no release patch change. Also reverified [Harpy's English Dew Vial drop](../shiron-harpy-clear/DEW-VIAL.md) with a complete matching native battle replay and identical final battery.

Use stock SkyEmu v4, exact campaign ROM SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653` and UTC epoch 1797120600. `twin-peaks-to-plaza.sky` starts from `9fef4d5feff6f0b41f0cec4d561dcde6d7aece9fc8239d1ff70714e2ed617494`; the native plaza result is `c7ca2a773373cda5b44b5d7849cf197c8dc5229581b27fd30bb5226267951ab5`. Cold verify with `plaza-cold.sky`. No ROMs, batteries, states, or release patch updates.

**Next milestone step:** Clear both phases of the Siren encounter from the plaza save, then verify the northwest gate.
