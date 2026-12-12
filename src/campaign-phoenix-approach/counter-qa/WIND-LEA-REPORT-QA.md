# Wind Lea report cleanup and stock SkyEmu disk check

The exact integrated campaign build was rechecked with the unmodified SkyEmu v4 GBA engine and its normal disk import/write routines on Linux. Started Wind Lea from the genuine 126 XP battery and closed the emulator with the native pending quest. The next process returned 50 XP, then saved **176 XP** in one ordinary **131,072-byte** file. A third process reopened it unchanged, with the same Doll and no second reward. This did not need a core override or RTC trailer. The byte-identical reopened battery SHA-256 was 3b1124cf04a7780270ba70a17b1d59b8400396feef4ebf4b558d3463df2606a2. This tests the same save engine used on phones, not a physical phone app's storage or lifecycle.

The genuine report also exposed two untranslated Japanese passages. The patch translates the field scent/nap and encounter/victory entries at 0x9ee104 and 0x9ee602. The complete native mGBA disk replay displayed both in sentence case at 240×160, preserved both record lengths, control tokens, and every previous glyph and width. Its matched final battery was byte-identical to the untranslated run, with **50 XP and a Spirit Dew**. Other report paths and the wider stock mGBA RTC issue remain open.

Build from the exact integrated campaign image (SHA-256 ca3c620fa60c680ad6a5534d3dc8694971f233f5414556545f568b3bca7023d3) using `python localize_two_wind_lea.py BASE.gba OUT.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`. Final candidate SHA-256 edcb650f76875442ece0b5a0c50abfd4cfaa5c17d3444245c875212a344edd9b. Run `verify_diary_patch.py BASE.gba OUT.gba`, then use `wind-lea-localized.in` on a copy of the exact native mGBA pending battery at epoch 1797112600, with `--flash1m` as described in the disk QA instructions.

[Localized native captures](../../../preview/wind-lea-two-passages.png)

**Next milestone step:** Continue the Fire Trial with normal training while closing the remaining stock mGBA clock issue. The full patch is still on hold.
