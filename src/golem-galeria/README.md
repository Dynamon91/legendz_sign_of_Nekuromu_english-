# Golem Forest to Galeria checkpoint

The native route from Raji’s manor crosses northwestern Rooth Area, enters Golem’s Forest, and reaches Galeria without the adapter in desktop mGBA. From the room with the stone arch, take the upper-right trail; the arch leads to the separate Golem encounter for Raji’s stolen shaved-ice kit. The route and quest tapes both start from the native manor battery and do not load emulator states.

- Base development ROM SHA-256: `5ae1a9e180d8371a2e89c0dafaaa522d02495cd2b02b5adbaa88614dc5874e5f`.
- Build: `python localize_golem.py BASE.gba QA.gba`. QA ROM SHA-256: `054b5f5532f3f715bdf1edf3e057fc0c55996a68b8b76276cdeed0e25a8eb203`.
- Changed two duplicate Japanese subtitle pointers and the Galeria field label. Native English banner art is unchanged. The matched arrival-frame differences are confined to the bottom subtitle strip. Combat and progression opcodes are unchanged.
- [mGBA screenshot sheet](../../preview/golem-galeria-checkpoint.png). [Baseline traversal](baseline-route.txt) and [localized traversal](localized-route.txt) both save at the same Galeria entrance. The localized tape handles an additional wild encounter; the native battery outputs differ by 12 bytes and are not represented as byte-identical.
- [Optional quest branch](optional-quest.txt) confirms the English scene and level-20 Golem battle on the localized build. The kit is not yet recovered; the battle is not required for the eastern trail. Level or equipment changes are not part of this overlay.
- With `TZ=UTC`, `QUEST_TEST_EPOCH=1797131000` and the established fixed-RTC preload, run the tapes via [the mGBA harness](../agadia-rescue-checkpoint/interactive.py). Use the native manor battery, SHA-256 `f1eed009c3ce4aefc54e51ed7a9108d62b6699b58abc8ea72a25270f373ee894`. For [cold Continue](continue.txt), the harness exports 64 KiB; the input’s original upper 64 KiB was appended unchanged in each case. Both cold boots returned to (1104,504) at Galeria with Ally level 23, HP 136, and 100 coins. This is not a test of frontend retention of the upper bank. The localized private checkpoint SHA-256 is `3186ad6631941aacb7c1dd48ffe32704f80a5c3e8d20c07a70646b465a004076`.
- No ROM, battery or state is committed. The public patch is unchanged.

**Next milestone step:** Reach the Undersea Path and verify the route into Fire Den. Recovering Raji’s kit remains an open side-quest check.
