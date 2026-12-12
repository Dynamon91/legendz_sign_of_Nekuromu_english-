#include <assert.h>
#include "gba.h"
static sb_emu_state_t emu;
static gba_t gba;
static gba_scratch_t sc;
bool se_load_bios_file(const char* name,const char* path,const char* file,uint8_t* d,size_t n){return false;}
static void shot(const char *p){
  FILE *f=fopen(p,"wb"); assert(f);
  fprintf(f,"P6\n240 160\n255\n");
  for(int i=0;i<240*160;i++) fwrite(sc.framebuffer+4*i,1,3,f);
  fclose(f);
}
int main(int argc,char **argv){
  assert(argc==4);
  strcpy(emu.rom_path,argv[1]);strcpy(emu.save_file_path,argv[2]);
  emu.rom_data=sb_load_file_data(emu.rom_path,&emu.rom_size);assert(emu.rom_data);
  emu.screen_ghosting_strength=0;
  emu.run_mode=SB_MODE_RUN; assert(gba_load_rom(&emu,&gba,&sc));
  gba.rtc.initial_rtc_time=strtoll(argv[3],0,10);
  printf("type=%d lower=%02x upper=%02x journal=%02x\n",gba.cart.backup_type,gba.mem.cart_backup[0],gba.mem.cart_backup[0x10000],gba.mem.cart_backup[0x1b000]); fflush(stdout);
  char command[20],name[1024]; unsigned count, mask;
  for(;;){
    if(scanf("%19s", command)!=1)break;
    if(!strcmp(command,"run")){
      assert(scanf("%u %u",&count,&mask)==2);
      for(int i=0;i<SE_NUM_KEYBINDS;i++) emu.joy.inputs[i]=(i<16)&&(mask&(1u<<i))?1.f:0.f;
      for(unsigned j=0;j<count;j++){
        emu.render_frame=j+1==count;
        gba_tick(&emu,&gba,&sc);
        emu.audio_ring_buff.read_ptr=emu.audio_ring_buff.write_ptr;
        emu.frame++;
      }
      printf("frame=%d pc=%08x\n",emu.frame,gba.cpu.registers[15]);fflush(stdout);
    }else if(!strcmp(command,"shot")){
      assert(scanf("%1023s",name)==1);shot(name);
    }else if(!strcmp(command,"inspect")){
      unsigned zero=0, erased=0;
      for(unsigned i=65536;i<131072;i++){
        zero += gba.mem.cart_backup[i] == 0;
        erased += gba.mem.cart_backup[i] == 255;
      }
      printf("flash128=%d dirty=%d upper_zero=%u upper_erased=%u digest-bytes=%02x,%02x,%02x xp=%u active=%u\n",
        gba.cart.backup_type==GBA_BACKUP_FLASH_128K, gba.cart.backup_is_dirty, zero, erased,
        gba.mem.cart_backup[0x1b000],gba.mem.cart_backup[0x1d000],gba.mem.cart_backup[0x1d100],
        gba.mem.wram0[0x389d0] + (gba.mem.wram0[0x389d1]<<8),gba.mem.wram0[0x386ed]);
    }else if(!strcmp(command,"flush")){
      /* Reproduce the tagged Android/desktop SkyEmu save decision, not a forced dump. */
      assert(scanf("%1023s",name)==1);
      unsigned size=0;
      if(gba.cart.backup_type==GBA_BACKUP_FLASH_128K)size=131072;
      if(gba.cart.backup_type==GBA_BACKUP_FLASH_64K)size=65536;
      assert(size!=0 && gba.cart.backup_is_dirty);
      assert(sb_save_file_data(name,gba.mem.cart_backup,size));
      gba.cart.backup_is_dirty=false;
    }else if(!strcmp(command,"save")){
      assert(scanf("%1023s",name)==1);assert(sb_save_file_data(name,gba.mem.cart_backup,sizeof gba.mem.cart_backup));
    }else if(!strcmp(command,"ram")){
      assert(scanf("%1023s",name)==1);assert(sb_save_file_data(name,gba.mem.wram0,sizeof gba.mem.wram0));
    }else abort();
  }
}
