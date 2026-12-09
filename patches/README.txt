Legendz: Sign of Nekuromu | Soul Doll Actions English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Soul-Doll-Actions-English-Preview.bps Legendz-English.gba

The Doll List's permanent Discard action now has three clear English
confirmation screens, each with No and Yes. The original safe choice
and confirm positions are unchanged. Remove still only unequips a Doll.
The Reborn sync instruction now reads "Wait for the Doll to sync."

In mGBA, hatched and named an extra Skeleton Doll without the adapter,
then unequipped it. On a disposable test session, No preserved both
Dolls at each stage. Confirming all three stages deleted just Skeleton;
the equipped starter and its stats were retained. No actual player save
was touched. A stray small glyph in the Reborn animation remains open.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Soul-Doll-Actions.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Doll List English Preview, run build_actions.py.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
a932f6e1e7f123ad6c1f40605ace2fde39133df59bcca66c2a4a7f2ea377b765  actions.gba
ec846d39402b80ce3ab6f1efd2e82dd6e22f2081ba4b6b3a3dc12c11327a418f  actions-lab.gba
