"""Add two captures to the existing test-only SkyEmu flash recorder."""
from pathlib import Path

p=Path("gba.h")
src=p.read_text()
needle="            for(int i=0;i<4096;++i)gba->mem.cart_backup[erase_4k_off+i]=0xff;"
use="            if (trace_frame>23000 && (erase_4k_off==0x1d000 || erase_4k_off==0x1e000))"
assert src.count(needle)==1
p.write_text(src.replace(needle,use+'\n              trace_dump(gba,"before-reclaim.sav");\n'+needle+'\n'+
                          use+'\n              trace_dump(gba,"after-reclaim.sav");'))
