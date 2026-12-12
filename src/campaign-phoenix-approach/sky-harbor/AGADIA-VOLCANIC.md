# Agadia rescue and the eastern volcano passage

[████░░░░░░] **4/10 project milestones verified.** This is a development checkpoint, not a release patch.

- ✅ Cleared Agadia and defeated Chimera through normal inputs. The Chief was rescued and pointed the party toward Muspel. A normal in-game Save opened in a new SkyEmu v4 process in the Chief's house.
- ✅ Took that campaign back to Mia in Marinova. She opened the eastern passage; Triton directed the party toward the Kalahari Desert.
- ✅ Reached Volcanic Path, defeated Salamand, reached Ally level 8 with a normal new-move notice, and saved inside the cavern. The exact native 131,072-byte battery cold-continued at (44,72) on the final local development build. The virtual Doll's upper bank stayed byte-identical across the route, and the cold Continue showed the original 288 Doll XP and no active quest. No adapter, saved state, manual bank merge, or altered story gates.
- ✅ Removed only the duplicate Japanese under the original English Park banner; localized Chimera's poison ticker as **Poison!** and added spacing before **appears!**. Matched native 240×160 changes for these comparisons stayed respectively in the banner subtitle, the bottom poison ticker, and the bottom appearance ticker. Poison damage and actor IDs are untouched.
- ✅ Crossed the remaining caves and reached Nezad Village on the same campaign. Wisp dropped English Antidote, and the natural Harpy encounter showed the corrected entrance spacing.
- ☐ Nezad investigation, Fire Trial on this branch, remaining campaign through the credits, and phone emulator QA.

![Six unretouched native 240×160 captures](../../preview/agadia-volcanic.png)

## Reproduction notes

Use the SkyEmu v4 core at `36771a16bfde7eb5c1c0315877b5e465e6f38858`, runner and commands from the previous checkpoint, and UTC epoch `1797113400`. Keep a verification copy of each cartridge battery. The tapes use only native controller inputs for gameplay; `inspect` and `shot` are observational, while `flush` follows a normal in-game Save. No ROMs or cartridge batteries are in this repository.

| Build stage | SHA-256 |
| --- | --- |
| Antidote campaign base | `8dc435498b3b8b4bcd10acea53fafb71cf2472b69be75b631a17019963f0005c` |
| `clean_park_banner.py` | `41a7ad0965199c4faf58cf42bb363e5b764f04870f898d51cbe73441d2dfa4e7` |
| `localize_poison_damage.py` | `f8910fabecc466068eb549c4e89d07aba4ee75c0f3db16b8376ed1ca1e5b664f` |
| `space_battle_intro.py` | `fd2b690d9183fe4e440ccf9310f13e51a932dde262307cae939bb3339160c6d2` |

- [Rescue tape](agadia-chimera.sky): starts from the native first-Hellhound battery `c44d24dfb160d904868b211737d1ca5457934cae2edb94f01aec45ed52404827`. The unmodified base and Park-only run produced identical `a543cfaf072f08463f55dff5407005d364ec418e661a20554cdcd43954d0e1b5` native saves. The Park frame changed only at x=0–41, y=24–44. Poison and entrance text variants also won and cold-loaded the Chief's house; their lower banks are not byte-identical because the fixed-input timing and battle outcomes varied. Their upper banks are byte-identical and the final candidate cold-loaded at (20,74) and 288 Doll XP. No claim of identical combat RNG.
- [Chief-to-Volcanic-Path tape](agadia-chief-to-volcanic-path.sky): the Park-only main continuation starts at the `a543cfa…` battery; native path entrance output: `a5f1b74178c14c3b50eecbcb91ab3e2ce3fcc33fab9200f84a2feeab76b60298`.
- [Path-to-inner-cavern tape](volcanic-path-to-inner.sky): Park-only route from `a5f1b74…`; native inner-cavern output `7f94d0706811be81b74efd9e7a1c17ce9421e26b69ed403b3ee78c3dd74bd927`, then reopened on the final build above. These cold legs did not require a separate accessory file.

- [Inner-cavern-to-Nezad tape](volcanic-inner-to-nezad.sky): final development build, from the exact `7f94d07…` battery. After the native encounters, the save was reopened in a new process at Nezad village entrance (272,240), Ally Lv8, 100 coins, unchanged upper bank, Doll 288 XP/no active quest. Native output `55ace588874a7b645f361fa469fecfe3fe4ba5d53b727757b04f29c6bd7f5a71`, 131,072 bytes. [Native Nezad arrival](../../preview/nezad-first-arrival.png) and [cold Continue](../../preview/nezad-first-cold.png).

**Next milestone step:** Hear the Elder's account in Nezad, trigger the original Dwarf sighting, then advance toward the mine.
