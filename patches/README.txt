Legendz: Sign of Nekuromu | Emerald Pearl and Anna English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Emerald-Pearl-and-Anna-English-Preview.bps Legendz-English.gba

Added 11 English text pages for Anna's sighting of a floating
island and its alternate quest reports. All were checked at the
original 240x160 resolution using a display fixture.

For Auto-Quests that finish across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Emerald-Pearl-and-Anna.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

In mGBA, retried Dark Sea with the Battle Tip after the previous
loss. Scylla surrendered, the results showed the Emerald Pearl
and 330 XP, and Spriggan subsequently lent the Pearl at Calm Lea.
The route used a disposable map-opening fixture inherited from
earlier testing, not any injected items or altered battle stats.
The before/after battery saves matched exactly. The natural map
unlock chain, using the Pearl at Surf Tor, and reaching Anna
on the normal map are not verified in this pass.

Rebuild on the Spriggan and Scylla English Preview ROM with
Python, Pillow, and Liberation Sans Regular:
  py build_anna.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
321129a9ccd5b19ed30d1beeb63b8d7bee69e7d42dc7952dfc9403bad7e1fc15  anna.gba
0a97efbfc15bd2783d3b1d8265339c8af539b3cdacd0b965cba748d92ee5b2c2  anna-lab.gba
