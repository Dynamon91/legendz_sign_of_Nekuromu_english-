# The Wind Pendant opens Muspel’s flame gate

[████░░░░░░] **4/10 project milestones verified.** No release patch.

- ✅ Carried the original Wind Pendant back through Gray Cave into Ancient City. The normal scene used the Pendant and put out the flames.
- ✅ Cold-loaded beyond the gate at the empty outer red sigil. Found the northwest passage and cold-loaded the **next** room with Muspel on its red sigil. These are different rooms.
- ✅ Started the original Lv14 Greedo encounter without a physical Soul Doll. One Flood-only attempt ended in a normal loss; it did not alter the preserved pre-fight checkpoint. No victory is claimed for Greedo or Muspel here.
- ✅ Both new saves are normal 131,072-byte native files on this branch. Cold Continue in Muspel's room showed the original 288 Doll XP and no active quest; the upper bank remained byte-for-byte identical.

![Six native 240×160 captures](../../preview/muspel-flame-gate.png)

## Reproduction

Use SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, UTC epoch `1797113400`, unchanged development build `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`. Use a disposable copy of each cartridge battery.

| Stage | Controller replay | Native output SHA-256 |
| --- | --- | --- |
| Wind Pendant battery `929791d9…` through the original flames | [Pendant to flame gate](pendant-to-flame-gate.sky) | `e5220a674e7960762944b6863f9e47208660f4c77dab2bee530021425b57ed3e` |
| Outer red sigil, northwest passage, and Save in Muspel's room | [Flame gate to Muspel](flame-gate-to-muspel.sky) | `2c8311c7cb7f348c439a013655e920b80dd652217035987b5e72574b461f9669` |
| Cold (112,96), Muspel dialogue, and Greedo's opening | [Greedo opening](muspel-greedo-opening.sky) | No writes |

**Next milestone step:** Win both native boss fights, then verify the Nezad handoff.
