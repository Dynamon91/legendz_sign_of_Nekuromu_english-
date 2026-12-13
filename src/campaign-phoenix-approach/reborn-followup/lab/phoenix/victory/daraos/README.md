# Fisha ferry and Daraos cold Continue

Continued from the real Kraken win along the shrine’s lower ledges and back to Fisha. The merchant recognized that the monster was defeated. Declining kept the party on the pier; the offer stayed available. Yes started the crossing. In [Daraos](daraos-arrival.png), the original scene introduced the [strange illness](illness-lead.png).

- The [return and crossing tape](kraken-to-daraos.sky) appends immediately after the final flush in the [Kraken victory tape](../kraken/kraken-win.sky). Initial A/B close the Save result and menu. Native controller input only; no states, flag edits, or accessory.
- Exact pinned campaign ROM `3790568d…`, unmodified SkyEmu v4, RTC 1797113400 (UTC). Native Save wrote one 131,072-byte battery. Independent [cold Continue](daraos-cold.png) resumed at (170,162); it changed no bytes on disk. The entire upper 64 KiB matches the pre-Kraken checkpoint.
- The pinned run still shows a Japanese merchant and old-woman nameplate. Only source, inputs, and screenshots are backed up here. No ROMs, saves, states, or release patch.

**[████░░░░░░] 4/10 milestones verified.**

**Next milestone step:** Follow Daraos’s illness lead to Mydous, then verify the Riverside story route.

## Separate English nameplate candidate

Run [the guarded builder](localize_ferry.py) on the previously verified 6ff7cdea… Fisha/Shrine title candidate. Output SHA-256 `5fbb0153f8655bd5eb41c6b5708e67c88c377a8f3c20a9be43cdabcded3852a8`. A separate normal replay rendered [Merchant](merchant-en.png) and [Old Woman](old-woman-en.png), with matched pixel differences only inside the nameplates: (72,103)–(134,114) and (72,101)–(142,114). The original dialogue, boat choice, and illness lead are unchanged in those captures. The Daraos banner is included but has not yet been rendered on this exact rebase. No whole-save parity claim; the established campaign build stays pinned.
