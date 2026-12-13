# Original staff roll: read-only audit

BLVJ revision 0 contains a dedicated, byte-oriented credits stream at file offsets `0x9d81f8..0x9d8a60` inclusive. The 2,153-byte region ends in `FF`; its SHA-256 is `f9702e55f7192c38131f563c6d660e0b52c5aca525180f74aaaadf07104775fd`. The start address appears in an aligned literal at `0x0f0998`. A second aligned word at `0xbaafe4` matches an address inside the stream; it looks like packed data, but its role is not proved. Do not repoint or overwrite it blindly.

Run `python audit_stock_roll.py STOCK.gba` with the matching clean Japanese cartridge image. The audit checks the build, stream bounds, tag counts, two unique encoded name probes, and the two aligned words. It writes no files. The stock credits are separate from translated ending dialogue. The observed `FD`, `F1`, `F2`, and `F3` bytes must retain their native behavior; their exact rendering semantics are not yet certified.

## Name checks and localization

Use the [Japanese GBA staff-roll reference](https://raido.moe/staff/gba/gba_legendz_2.html) to cross-check native order and kana, not as evidence of game behavior. [Bandai](https://tamashiiweb.com/topics/detail/t_kokkaku_92.html?wovn=en) corroborates Kenji Watanabe, [VIZ](https://www.viz.com/copyrights) corroborates Makoto Haruno and Rin Hirai, and [TMS](https://www.tms-e.co.jp/global/alltitles/2010s/672101.html) corroborates the components of Akitaro Daichi. [Fuji TV](https://www.fujitv.co.jp/b_hp/legendz/index.html) corroborates the theme personnel and KYOKO billing. Retain the GBA's original historical company billing. Mark kana-based readings as such until individually corroborated. Preserve staff groups and order; use mixed case, and prefer fitting complete names over squeezing or abbreviating them.

**[████░░░░░░] 4/10 milestones verified.** No credits insertion, ROM/battery upload, or public patch update.

**Next milestone step:** Trace the credits renderer and its width/spacing controls, then verify every group through the complete roll and cold-reopen clear data with the same Soul Doll at the actual campaign ending.
