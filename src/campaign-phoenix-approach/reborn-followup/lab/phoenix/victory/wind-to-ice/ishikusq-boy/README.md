# Ishikusq boy nameplate

The boy who asks for help near the southwest stalls still had a Japanese nameplate over English dialogue. This guarded standalone builder replaces the stock Boy nameplate reference with **Boy**. It verifies the source ROM SHA, original label and pointer, and free destination before writing.

- Exact campaign base SHA-256 `3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653`; candidate `e35f544216c39d56b4d0e0f04c354ff79e411c5442f8532b65c630f2cf1a6fae`.
- At 240×160, the [original](boy-base.png) and [translated](boy-en.png) pictures differ only in x72–111, y103–113 inside the nameplate. Dialogue, portrait and field stay identical.
- Reproduce with `proof.sky` on separate cold copies of the Ishikusq arrival save (42ba7d15…), RTC 1797122400. The whole 128 KiB input remains unchanged. This display check does not claim the candidate completed the full route.
- The main continuous verified build and public patch are unchanged. No ROMs, batteries or states are included.
