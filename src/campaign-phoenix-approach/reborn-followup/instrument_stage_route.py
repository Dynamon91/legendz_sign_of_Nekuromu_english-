#!/usr/bin/env python3
"""Generate a read-only SkyEmu v4 probe for the pinned common save hook."""
from argparse import ArgumentParser
from pathlib import Path

def once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected exactly one occurrence of {old!r}")
    return source.replace(old,new)

def generate(header, probe):
    # The observer writes neither emulated memory nor save data.
    call = "      arm7_exec_instruction(&gba->cpu);"
    header=once(header,call,
        "      if (gba->cpu.registers[15] == 0x09802bc4) audit_stage(gba);\n"+call)
    marker="static FORCE_INLINE void gba_process_flash_state_machine("
    header=once(header,marker,"static void audit_stage(const gba_t*);\n"+marker)
    probe=once(probe,'#include "gba.h"','#include "gba_reborn_trace.h"')
    probe+='''
static void audit_stage(const gba_t *g) {
  static int last_frame = -1;
  if (last_frame == emu.frame) return;
  last_frame = emu.frame;
  printf("stage frame=%d mode=%u pending=%u lr=%08x key=", emu.frame,
         g->mem.wram0[0x26c60], g->mem.wram0[0x386ed], g->cpu.registers[14]);
  for (int i=0; i<12; ++i) printf("%02x",g->mem.wram0[0x3874c+i]);
  int diff = 0;
  for (int i=0; i<128; ++i)
    diff += g->mem.wram0[0x361f0+i] != g->mem.wram0[0x3fbc0+i];
  printf(" payload_delta=%d\\n",diff);
  fflush(stdout);
}
'''
    return header,probe

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("gba_header",type=Path)
    p.add_argument("probe",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    h,c=generate(a.gba_header.read_text(),a.probe.read_text())
    a.output.mkdir()
    (a.output/"gba_reborn_trace.h").write_text(h)
    (a.output/"stage_trace.c").write_text(c)
