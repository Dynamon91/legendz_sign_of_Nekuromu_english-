# Fisha Elder and village title QA

The same adapter-free campaign crossed Jogjaga and entered Fisha. The [Elder](fisha-elder.png) gave the Small Shrine lead. Native Save wrote one 131,072-byte battery; independent [cold Continue](fisha-elder-cold.png) resumed on the island outside Fisha at (412,560), without changing a byte. The upper 64 KiB matches the incoming Jogjaga battery exactly.

- Credit and reproduction: [controller tape](jogjaga-to-elder.sky) starts on the genuine Jogjaga checkpoint, exact Phoenix development build `3790568d…`, unmodified SkyEmu v4, RTC 1797113400 (UTC). [Cold tape](elder-cold.sky) starts on the resulting battery. No loaded emulator states or hardware adapter.
- On a separate test copy, [the guarded title candidate](localize_fisha.py) rebases the previously tested arrival-title changes onto this campaign build. Old `FEESHA VILL` became [FISHA VILLAGE](fisha-village-preview.png); the redundant Japanese line is gone. Matched 240×160 screenshots have no differences outside the title bands. The Small Shrine title change is included but has not yet been rendered on this exact build. Candidate SHA-256 `6ff7cdea9c890646bd1a8ba4e5e9331e2c3858873814ca5764d44e9e960cb9ad`.
- The ongoing campaign still uses its pinned build. This backup includes no ROMs or saves, and does not change the release patch.

**[████░░░░░░] 4/10 milestones verified.**

**Next milestone step:** Reach the Small Shrine through the southern shallows, defeat Kraken and verify the ferry to Daraos.
