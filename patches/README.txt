Legendz: Sign of Nekuromu | Reborn Naming Hotfix

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Reborn-Naming-Hotfix.bps Legendz-English.gba

A fresh virtual Soul Doll no longer opens Reborn naming with the Japanese
placeholder. The editable default is now "Ally." The guard checks for
the exact stock placeholder, a virtual Doll, and an empty native
nickname field. It does not rewrite a saved name.

In mGBA, both the default and an edited name completed Doll sync and
appeared in dialogue on returning from Reborn. The opening clock and
Giant Crab display fixes still matched the previous build. This is
not a cross-save persistence change.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Reborn-Naming-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Giant Crab Display Hotfix, run build_polish.py
on that exact preview.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
4e2c54684ff130e2fe8f4d99e0323768ccb98bd0ea66db57b392cdf438bbea7e  polish3.gba
44f5cdd851160f8b6b2a7aaa4f152553b083c9cedb2bf8906e1ae76f4f4483a5  polish-lab.gba
