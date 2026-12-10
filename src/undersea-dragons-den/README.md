# Undersea Path and Dragon's Den checkpoint

Verified on desktop mGBA from the Galeria native battery with fixed RTC epoch 1797131000 UTC and no adapter. The route crosses all four Undersea maps and uses the crystal to learn Cure. The next replay cold-continues at that crystal, exits via north Galeria, reaches Dragon's Den (field label: Fire Den), and uses native Save. Another core process cold-continues in Dragon's Den at (64, 192).

[Native 240×160 captures](../../preview/undersea-dragons-den.png)

## Reproduce

1. Build on the exact Golem/Galeria development ROM using `python localize_undersea.py BASE.gba OUT.gba`. Its input hash is checked by the script. Output SHA-256: `2449c1a1fe4eb46a80b5b854d660149fab13a696d01c10595bfe92c73a6e35e8`.
2. Run `route.txt` with the [existing interactive mGBA runner](../agadia-rescue-checkpoint/interactive.py). Substitute the private Galeria battery for the filename on the first line. All game inputs are controller inputs.
3. For each cold run, the current test harness exports only the lower 65,536 bytes; append the exact unchanged upper 65,536 bytes from the same Galeria input. Use the resulting crystal battery for `den-save.txt` and the resulting Den battery for `den-reopen.txt`. This is not a test of automatic upper-bank persistence.
4. The Den replay also passed on the parent build. Lifted Japanese subtitle rows change pixels only in rectangles (145,146)-(223,160) on Undersea Path and (153,146)-(231,160) on Dragon's Den. Den arrival/save succeeded on both builds; exports were not byte-identical. The full Undersea traversal diverged during a random encounter when replayed against the parent. Do not treat either result as byte-for-byte gameplay parity.

No story, battle logic, item rewards, or save code is changed by this patch. No ROM, battery, or emulator state is included. The Den boss, its reward, and later campaign progression are still open.
