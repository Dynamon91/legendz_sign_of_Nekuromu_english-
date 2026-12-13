#!/usr/bin/env python3
"""Read-only SkyEmu v4 observer for the first native erase after staging."""
from pathlib import Path
import argparse

def replace_once(s, old, new):
    assert s.count(old)==1
    return s.replace(old,new)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("gba_header",type=Path)
    p.add_argument("disk_probe",type=Path)
    p.add_argument("destination",type=Path)
    a=p.parse_args()
    h=a.gba_header.read_text()
    k="static FORCE_INLINE void gba_process_flash_state_machine("
    h=replace_once(h,k,"static void audit_native_erase(const gba_t*, unsigned);\n"+k)
    k="case FLASH_ERASE_4KB:for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff; break;"
    h=replace_once(h,k,k.replace(":",":audit_native_erase(gba,erase_4k_off);",1))
    c=replace_once(a.disk_probe.read_text(),'#include "gba.h"','#include "gba_opcut.h"')
    c+='''
static void audit_native_erase(const gba_t *g, unsigned off) {
  static int captured = 0;
  if (off>=65536||memcmp(g->mem.cart_backup+0x1e000,"DQU1",4)||captured++) return;
  assert(sb_save_file_data("before-native-erase.sav",g->mem.cart_backup,sizeof g->mem.cart_backup));
  printf("Cut checkpoint after new Doll publication, before native erase @%x\\n",off);
}
'''
    a.destination.mkdir()
    (a.destination/"gba_opcut.h").write_text(h)
    (a.destination/"opcut.c").write_text(c)
