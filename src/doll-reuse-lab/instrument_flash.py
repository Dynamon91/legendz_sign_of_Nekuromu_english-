"""Generate a test-only SkyEmu header and probe with exact flash checkpoints."""
from pathlib import Path
from argparse import ArgumentParser

parser = ArgumentParser(description=__doc__)
parser.add_argument("gba_header", type=Path)
parser.add_argument("probe", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
args.output.mkdir()
header = args.gba_header.read_text()
probe = args.probe.read_text()

def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one occurrence of {old!r} in pinned SkyEmu source")
    return text.replace(old, new)

needle = "static FORCE_INLINE void gba_process_flash_state_machine("
header = replace_once(header, needle, "static void cut_capture(gba_t*, int, unsigned, uint8_t);\n"+needle)
needle = "case FLASH_ERASE_4KB:for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff; break;"
header = replace_once(header, needle, """case FLASH_ERASE_4KB:
            cut_capture(gba, 0, erase_4k_off, data);
            for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff;
            cut_capture(gba, 1, erase_4k_off, data);
            break;""")
needle = "      gba->mem.cart_backup[gba->cart.flash_bank*64*1024+baddr] &= data;"
header = replace_once(header, needle, """      cut_capture(gba, 2, gba->cart.flash_bank*64*1024+baddr, data);
      gba->mem.cart_backup[gba->cart.flash_bank*64*1024+baddr] &= data;
      cut_capture(gba, 3, gba->cart.flash_bank*64*1024+baddr, data);""")
probe = replace_once(probe, '#include "gba.h"', '#include "gba_cut.h"')
probe = replace_once(probe, 'static gba_scratch_t sc;', '''static gba_scratch_t sc;
static void emit_cut(const gba_t *g, const char *name) {
  char path[128];
  snprintf(path, sizeof(path), "%s.sav", name);
  assert(sb_save_file_data(path,g->mem.cart_backup,sizeof g->mem.cart_backup));
  printf("Cut: %s at frame %d\\n", name, emu.frame); fflush(stdout);
}
static void cut_capture(gba_t *g, int phase, unsigned offset, uint8_t value) {
  const char *route = getenv("LEGENDZ_CUT_ROUTE");
  if (!route) return;
  if (!strcmp(route,"return")) {
    if (offset==0x1e000 && phase==0) emit_cut(g,"before-reclaim");
    if (offset==0x1e000 && phase==1) emit_cut(g,"after-reclaim");
    if (offset==0x1e020 && phase==3) emit_cut(g,"partial-payload");
    if (offset==0x1e000 && value==0x44 && phase==2) emit_cut(g,"before-commit");
    if (offset==0x1e000 && value==0x44 && phase==3) emit_cut(g,"after-commit");
  } else if (!strcmp(route,"reset")) {
    if (offset==0x1d000 && value==0 && phase==2) emit_cut(g,"before-reset");
    if (offset==0x1d000 && value==0 && phase==3) emit_cut(g,"partial-reset");
    if (offset==0x1e000 && value==0 && phase==3) emit_cut(g,"after-tombstones");
    if (offset==0x1c000 && phase==1) emit_cut(g,"after-pending-reset");
  }
}''')
(args.output/"gba_cut.h").write_text(header)
(args.output/"probe.c").write_text(probe)
