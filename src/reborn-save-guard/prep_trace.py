from pathlib import Path
p=Path("gba.h");s=p.read_text()
a="static FORCE_INLINE void gba_process_flash_state_machine("
s=s.replace(a,'''static unsigned trace_frame;
static unsigned trace_edge;
static void trace_dump(gba_t* gba, const char* name) {
  FILE *fp=fopen(name,"wb");
  assert(fp);
  assert(fwrite(gba->mem.cart_backup,1,sizeof gba->mem.cart_backup,fp)
         == sizeof gba->mem.cart_backup);
  fclose(fp);
}
'''+a)
a="case FLASH_ERASE_4KB:for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff; break;"
s=s.replace(a,'''case FLASH_ERASE_4KB:
            printf("erase frame=%u sector=%05x pc=%08x lr=%08x\u005cn",trace_frame,
                   erase_4k_off,gba->cpu.registers[15],gba->cpu.registers[14]);
            if (trace_frame>23000 && erase_4k_off<0x10000 && !trace_edge)
              trace_dump(gba,"before-first-native-erase.sav");
            for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff;
            if (trace_frame>23000 && erase_4k_off<0x10000 && !trace_edge++) {
              trace_dump(gba,"after-first-native-erase.sav");
            }
            break;''')
a="      gba->mem.cart_backup[gba->cart.flash_bank*64*1024+baddr] &= data; "
s=s.replace(a,'''      {
      unsigned off=gba->cart.flash_bank*65536+baddr;
      if (off>=0x1d000 && off<0x1f000 && trace_frame>23000) {
        printf("program frame=%u off=%05x value=%02x pc=%08x lr=%08x\u005cn",
          trace_frame,off,data,gba->cpu.registers[15],gba->cpu.registers[14]);
        if ((off&255)==1) trace_dump(gba,"before-doll-write.sav");
      }
'''+a+'''
      if (off>=0x1d000 && off<0x1f000 && trace_frame>23000) {
        if ((off&255)==2) trace_dump(gba,"partial-tag.sav");
        if ((off&255)==48) trace_dump(gba,"partial-body.sav");
        if ((off&255)==0 && data==0x44) trace_dump(gba,"published.sav");
      }
      }
''')
p.write_text(s)
p=Path("sky_cut_probe.c");s=p.read_text()
s=s.replace("        gba_tick(&emu,&gba,&sc);","        trace_frame=emu.frame;\n        gba_tick(&emu,&gba,&sc);")
p.write_text(s)
