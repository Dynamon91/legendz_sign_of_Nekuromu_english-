# Parallel localization and Soul Doll checks

## Battle notices (lab only)

The standalone `localize_field_power_lab.py` builds exactly on the forest-banner ROM (before the two temple nameplate changes). It translates **Field changed!** and the Fire, Wind, Water, Earth, Light, and Dark power-max messages. It changes no combat values or logic. In a separate mGBA renderer test, the Field and Fire lines fit at native 240×160 when routed through the stock battle ticker. Those screenshots were display-only tests; a natural Shift E changed the field but did not call those message slots. The other five variants passed source and width checks but were not seen during native gameplay. This lab is not included in the live temple candidate or the public patch.

## Genuine native legacy save (desktop mGBA)

- The exact pre-forest campaign build (`5529d5f9…`) cold-opened the genuine 64 KiB Muspel save. A new in-game Save exported a native 64 KiB file (SHA-256 `d52d0bf9bd12b54749862169dbf37b904655f96314286a83f0cef87677ea1faa`). In another mGBA process, it reopened with the same room, level, item and key-item screens and did not change when re-exported. The core reported 65,536 bytes, including after native Save.
- On a disposable copy, the migration helper preserved all original campaign bytes and prepared matching 128 KiB copies from the short and zero-filled inputs. It refused overwrite and repeat preparation; all four unit tests passed. Even with the ROM's existing Flash1M marker, the exact campaign build's mGBA harness rejected a full 128 KiB import with only 64 KiB exposed.
- After cold Continue, Auto-Quest still said **“This Doll isn't one you raised.”** No save bytes changed in that check. Lossless padding is not proof of persistent Doll ownership. Continue to use the native 64 KiB campaign save for this checkpoint; the desktop test does not certify phone emulators.

No cartridge images or save files are distributed here.
