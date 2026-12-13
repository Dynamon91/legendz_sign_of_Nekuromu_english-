# Twin Claw on the Phoenix checkpoint

The [Undersea Way experiment](../README.md) was extended to the same
continuous campaign's later level-13 save at the Fire Den's Phoenix
approach. This is still a narrow development build, not a release.

- The original Phoenix battery was **not overwritten**. On a copy,
  native Reborn learned Twin Claw and wrote one 128 KiB battery.
- On a separate cold replay, the native move menu showed **Twin Claw,
  Power 80, Hits twice**. [Native preview](phoenix-twin-claw.png).
- Another cold replay opened Auto-Quest and restored the exact updated
  128-byte Doll, without the adapter. The earlier upper-bank journals
  are unchanged. No XP reward, battle victory or story flag was forced.
- The narrower Undersea-only version had refused this save. The two
  native states share the same historical quest key and preserve the
  same old linked Doll, but the second native witness is 24 on this
  route, compared to 25 in the Undersea fixture. The builder now
  recognizes both observed states. Do not treat those bytes as a
  universally unique transaction version.

Lab ROM SHA-256:
`3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`.
Original Phoenix battery SHA-256:
`3539cffb62e28ea19daf4bd2147e1ab8dc0213765e7eda31fe0397c3055e9449`.
Battery produced by this matched lab run:
`47c3301bab74b89ca5e12781534509b8acc2be7a6b0822542a0a563a4f5841e5`.
Use the compiled build and the normal controller tapes
`../reborn-stage.sky`, `../cold-twin-claw.sky` and `../cold-link.sky`
at epoch 1797113400, on disposable copies only. Nothing here distributes
a ROM, a battery, or an emulator snapshot.

**Progress:** [████░░░░░░] 4/10 project milestones verified.  
**Next milestone step:** Equip Twin Claw and try the Phoenix rematch
in the original battle, then verify the native reward and ferry route.
