# Daraos to Mydous: native Entry Pass
[████░░░░░░] **4/10 verified project milestones**

- Followed the Daraos illness lead through Codcolis, fled one native GoldWyrm encounter, and met Leon and Shu at Riverside Hut. Wolfin gave the [Entry Pass](pass-get.png) through the original story.
- The Mydous guard [accepted the pass](guard-read.png) and let the party [inside](inner-town.png). [Native Save](saved.png) followed by [cold Continue](cold.png) worked using only the ordinary 128 KiB battery.
- The entire upper bank matched Daraos byte for byte. The complete result was unchanged by cold Continue. No adapter, edited flags, save states, or release patch changes.

## Reproduce
On stock SkyEmu v4 (36771a16bfde7eb5c1c0315877b5e465e6f38858), RTC epoch 1797113400 UTC and campaign lab ROM SHA-256 3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653, run `daraos-to-mydous.sky` from the exact Daraos native save (cd0d611d676ef4ebdd06340facc0ef82c6fdf1e6a9c5634fe1a1805d735c21c2). Start a new process with the result battery (51c1b38fc0a72bb100bdfe3e7df8e42f67e79f192270bd633987d0b6ee469540) and run `mydous-cold.sky`. This is a desktop save test, not an Android frontend result. No ROMs or saves are distributed.

**Next milestone step:** Use the Mydous temple's Transfer Gate, follow the illness investigation, and clear the quarantine sequence.
