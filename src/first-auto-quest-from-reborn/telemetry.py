import ctypes as C,sys
from pathlib import Path
from PIL import Image
U=C.c_uint;P=C.c_void_p;S=C.c_size_t;B=C.c_bool
root=Path(__file__).resolve().parent
core=C.CDLL(str(root/'mgba_libretro.so'))
class Game(C.Structure):
 _fields_=[('path',C.c_char_p),('data',P),('size',S),('meta',C.c_char_p)]
def cb(r,*a):return C.CFUNCTYPE(r,*a)
raw=None;fmt=0;keys=0;sysdir=str(root).encode()
@cb(B,U,P)
def env(c,p):
 global fmt
 if c==10:fmt=C.cast(p,C.POINTER(C.c_int))[0];return True
 if c in (9,30,31):C.cast(p,C.POINTER(C.c_char_p))[0]=sysdir;return True
 if c==17:C.cast(p,C.POINTER(B))[0]=False;return True
 return c in (11,16,18,35,37,42,36|65536,51|65536)
@cb(None,P,U,U,S)
def video(p,w,h,stride):
 global raw
 if p:raw=(C.string_at(p,h*stride),(w,h),stride,fmt)
@cb(None,C.c_int16,C.c_int16)
def audio(a,b):pass
@cb(S,P,S)
def batch(p,n):return n
@cb(None)
def poll():pass
@cb(C.c_int16,U,U,U,U)
def key(port,dev,idx,id):return 0 if port or dev!=1 else keys if id==256 else bool(keys&1<<id)
for n,f in zip(('environment','video_refresh','audio_sample','audio_sample_batch','input_poll','input_state'),(env,video,audio,batch,poll,key)):
 getattr(core,'retro_set_'+n)(f)
core.retro_init();core.retro_load_game.argtypes=[C.POINTER(Game)];core.retro_load_game.restype=B
p=Path(sys.argv[1]).resolve(); d=p.read_bytes()
if len(sys.argv)>3 and sys.argv[3].startswith('region='):
 i=int(sys.argv.pop(3).split('=')[1]); assert 0<=i<=2
 d=bytearray(d)
 for t in (0xfd1aa0,0xfd1aac):
  d[t:t+4]=d[t+i*4:t+i*4+4]
 d=bytes(d)
buf=C.create_string_buffer(d)
assert core.retro_load_game(C.byref(Game(str(p).encode(),C.cast(buf,P),len(d),None)))
core.retro_serialize_size.restype=S
core.retro_serialize.argtypes=[P,S]; core.retro_serialize.restype=B
core.retro_unserialize.argtypes=[P,S]; core.retro_unserialize.restype=B
core.retro_get_memory_data.argtypes=[U];core.retro_get_memory_data.restype=P
core.retro_get_memory_size.argtypes=[U];core.retro_get_memory_size.restype=S
events={}
for v in sys.argv[3:]:
 n,c,*a=v.split(':',2);events.setdefault(int(n),[]).append((c,a))
previous_size = None
for f in range(int(sys.argv[2])+1):
 size = core.retro_get_memory_size(0)
 if size != previous_size:
  print('save-size', f, size, flush=True)
  previous_size = size
 for c,a in events.get(f,[]):
  if c=='p':keys=sum(1<<int(k) for k in a[0].split(','))
  if c=='r':keys=0
  if c=='save':
   st=C.create_string_buffer(core.retro_serialize_size())
   assert core.retro_serialize(st,len(st)); Path(a[0]).write_bytes(st.raw)
  if c=='load':
   st=C.create_string_buffer(Path(a[0]).read_bytes()); assert core.retro_unserialize(st,len(st)-1)
  if c=='loadbattery':
   b=Path(a[0]).read_bytes(); size=core.retro_get_memory_size(0); print('loadbattery',len(b),size); assert len(b)<=size
   C.memmove(core.retro_get_memory_data(0),b,len(b))
  if c=='battery':
   Path(a[0]).write_bytes(C.string_at(core.retro_get_memory_data(0),core.retro_get_memory_size(0)))
  if c=='s':
   data,wh,stride,fmt=raw
   Image.frombytes('RGB',wh,data,'raw',{0:'BGR;15',1:'BGRX',2:'BGR;16'}[fmt],stride,1).save(a[0])
 core.retro_run()
core.retro_unload_game();core.retro_deinit()
