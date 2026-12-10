#!/usr/bin/env python3
"""Add a test-only actor-ID trace to the pinned SkyEmu v4 probe."""
import argparse
from pathlib import Path

MARK="      arm7_exec_instruction(&gba->cpu);"
LOG=r"""
      unsigned pc = gba->cpu.registers[15];
      if ((pc == 0x080af77c || pc == 0x080f8798) &&
          !gba->cpu.phased_op_id && ((gba->cpu.registers[16] >> 5) & 1)) {
        uint32_t *r = gba->cpu.registers;
        static unsigned last_f, last_pc, last_arg;
        if (last_f != emu->frame || pc != last_pc || last_arg != r[0]) {
          fprintf(stderr, "%d %08x %08x %08x %08x %08x LR %08x\n",
                  emu->frame, pc, r[0], r[1], r[2], r[3], r[14]);
          last_f = emu->frame;
          last_pc = pc;
          last_arg = r[0];
        }
      }
"""
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("source",type=Path)
p.add_argument("output",type=Path)
args=p.parse_args()
s=args.source.read_text()
if s.count(MARK)!=1:
    raise ValueError("Expected the pinned SkyEmu v4 execution loop.")
with args.output.open("x") as f:
    f.write(s.replace(MARK,LOG+MARK,1))
