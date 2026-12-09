"""Generate read-only native save ordering instrumentation for SkyEmu v4."""
from pathlib import Path
from argparse import ArgumentParser

p = ArgumentParser(description=__doc__)
p.add_argument("gba_header", type=Path)
p.add_argument("probe", type=Path)
p.add_argument("out", type=Path)
a = p.parse_args()
a.out.mkdir()
h = a.gba_header.read_text()
c = a.probe.read_text()

def replace_once(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

n = "static FORCE_INLINE void gba_process_flash_state_machine("
h = replace_once(h, n, "static void order_capture(gba_t*, int, unsigned, uint8_t);\n"+n)
n = "case FLASH_ERASE_4KB:for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff; break;"
h = replace_once(h, n, "case FLASH_ERASE_4KB: order_capture(gba,0,erase_4k_off,data); for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff; break;")
n = "      gba->mem.cart_backup[gba->cart.flash_bank*64*1024+baddr] &= data;"
h = replace_once(h,n,"      order_capture(gba,1,gba->cart.flash_bank*64*1024+baddr,data);\n"+n)
h = replace_once(h, "      arm7_exec_instruction(&gba->cpu);",
    "      if (gba->cpu.registers[15]==0x080d6b54 && gba->cpu.registers[0]==0x020361f0) order_before_link(gba);\n      arm7_exec_instruction(&gba->cpu);")
h = replace_once(h, "static void order_capture(gba_t*, int, unsigned, uint8_t);",
    "static void order_capture(gba_t*, int, unsigned, uint8_t);\nstatic void order_before_link(const gba_t*);")
c = replace_once(c,'#include "gba.h"','#include "gba_order.h"')
n = "static gba_scratch_t sc;"
c = replace_once(c,n,n+'''
static unsigned seen_low, seen_reclaim, seen_publish;
static void checkpoint(const gba_t *g, const char *name, unsigned offset) {
  char path[128];
  snprintf(path,sizeof path,"%s.ram",name);
  assert(sb_save_file_data(path,g->mem.wram0,sizeof g->mem.wram0));
  snprintf(path,sizeof path,"%s.iwram",name);
  assert(sb_save_file_data(path,g->mem.wram1,sizeof g->mem.wram1));
  snprintf(path,sizeof path,"%s.sav",name);
  assert(sb_save_file_data(path,g->mem.cart_backup,sizeof g->mem.cart_backup));
  printf("Checkpoint %s frame %d flash %05x PC %08x LR %08x SP %08x\\n",
         name,emu.frame,offset,g->cpu.registers[15],g->cpu.registers[14],g->cpu.registers[13]);
  fflush(stdout);
}
static void order_before_link(const gba_t *g) {
  checkpoint(g,"before-native-doll-write",0);
}
static void order_capture(gba_t *g, int write, unsigned offset, uint8_t value) {
  if (!write && offset<0x10000) {
    char name[64];
    snprintf(name,sizeof name,"native-erase-%05x",offset);
    checkpoint(g,name,offset);
  }
  if (write && offset<0x10000 && !seen_low++)
    checkpoint(g,"first-native-write",offset);
  if (!write && offset==0x1e000 && !seen_reclaim++)
    checkpoint(g,"before-reclaim",offset);
  if (write && offset==0x1e000 && value==0x44 && !seen_publish++)
    checkpoint(g,"before-publish",offset);
}''')
(a.out/"gba_order.h").write_text(h)
(a.out/"probe.c").write_text(c)
