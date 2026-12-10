# Ancient City fire gate and Muspel nameplate

Two continuous mGBA controller tests, no adapter: the native post-Wisp save reached the flames but was sent back to the stairs without the Pendant. The native post-Gorgon save returned from Gray Cave, crossed the stream, and extinguished the flames with the Wind Pendant. A native save and a cold Continue reopened Muspel’s room and retained the Pendant.

Localized Muspel’s field nameplate only. Before/after captures differ within the nameplate bounds (72, 103, 118, 114) at native resolution. The matching battery exports are byte-identical. No boss victory or public preview release is claimed.

![mGBA evidence](../../preview/muspel-fire-gate-checkpoint.png)

Build on the Gray Cave Stone Cure development ROM, SHA-256 `43ff992e3b6dc60c4dcbf6cdc914aa977410e563973eb2cb8955dcc1f458a42b`. Run `python localize_muspel_name.py BASE.gba OUT.gba`: output SHA-256 `4501f0963c8db2c623676c80f4182a46f99574656c9fbe1f242b59eeded15d6c`. Use the [mGBA replay runner](../agadia-rescue-checkpoint/interactive.py) at fixed UTC epoch 1797119820. Replace `@BATTERY@` with the local input. Blocked input SHA-256: `540be8fb4e8ffc7296cb363aa5546f6bc2bc84f96762d1d13cb09059fdcbb174`. Positive input: `b92f5e2e32c97a662687a173a046b88ec724c513d150caf2f3f5359796ace1e7`.

Positive case native 64 KiB export SHA-256: `0e8f8b82b54be2a3deaf2b17e12b070cfd46437b9b53398272a138b438d18be5`. For the cold checks, append the unchanged upper bank of that exact positive input; combined fixture SHA-256 `f46b1bb8ecc78289ad0091b17c405669ceae9bb25cc73da7db4d6d20d2e6e8a9`. This verifies the campaign checkpoint and inventory, not frontend retention of the upper Doll bank. No ROMs, saves, or snapshots included.

**Next step:** Beat Muspel, verify the native reward and next story gate, then continue toward Nezad.
