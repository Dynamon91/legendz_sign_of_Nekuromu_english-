Legendz: Sign of Nekuromu | Reborn Graphics Hotfix

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.
After patching, start the emulator normally and load an in-game save;
an old savestate made during a hatch may still contain the old graphics.

  py bps_patch.py apply original.gba Legendz-Reborn-Graphics-Hotfix.bps Legendz-English.gba

The Reborn attendant now has the shorter nameplate "Guide." The old
nine-letter name used one sprite too many. Its last letter spilled
into the portrait tiles and showed up as a stray "t" during the hatch.
This patch changes only the name record, not sprite or hatch code.

Replayed the adapter-free starter and Skeleton hatches in mGBA.
The stray letter no longer appears beside the portrait, under the
crystal, or in the hatch reveal. The starter still reaches nickname
entry and the game reports the Doll sync complete. The separate
Japanese bonus banner during extra hatches is not part of this fix.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Reborn-Graphics.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Soul Doll Actions English Preview,
run build_reborn_graphics.py.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
ae5ddc2e0c191d44a3c251bd611c54b155f4e11b39c00952b1fd0909d9a81f1d  reborn-graphics.gba
1492135a7fc43624a5d41ad3e3ca418dcf8f68f1c8a3141dcd581b70d9e30029  reborn-graphics-lab.gba
