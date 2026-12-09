"""Small BPS builder and checksum-checked round trip for this preview."""
from pathlib import Path
import argparse, re, struct, zlib

def integer(n):
    out=bytearray()
    while n>=128:
        out.append(n&127)
        n=(n>>7)-1
    out.append(n|128)
    return out

def crc(data):
    return struct.pack('<I',zlib.crc32(data))

def create(src,dst):
    if len(dst)<len(src):
        raise ValueError('This builder expects target to be at least as large as source')
    p=bytearray(b'BPS1'+integer(len(src))+integer(len(dst))+integer(0))
    def literal(data):
        if data:p.extend(integer(((len(data)-1)<<2)|1)+data)
    def source(n):
        if n:p.extend(integer((n-1)<<2))
    changes=[i for i,(a,b) in enumerate(zip(src,dst)) if a!=b]
    pos=0
    i=0
    while i<len(changes):
        start=end=changes[i]
        i+=1
        while i<len(changes) and changes[i]<=end+5:
            end=changes[i]
            i+=1
        source(start-pos)
        literal(dst[start:end+1])
        pos=end+1
    source(len(src)-pos)
    pos=len(src)
    tc=0
    # Match maximal byte runs in the expansion using the regex coordinates
    # relative to the unchanged beginning of the expansion.
    start_base=len(src)
    for m in re.finditer(rb'(.)\1{63,}',dst[start_base:],re.S):
        start=start_base+m.start()
        end=start_base+m.end()
        literal(dst[pos:start+1])
        delta=start-tc
        p.extend(integer(((end-start-2)<<2)|3))
        p.extend(integer((abs(delta)<<1)|int(delta<0)))
        tc=start+end-start-1
        pos=end
    literal(dst[pos:])
    p.extend(crc(src)+crc(dst))
    p.extend(crc(p))
    return p

def apply(src,p):
    if p[:4]!=b'BPS1' or crc(p[:-4])!=p[-4:] or crc(src)!=p[-12:-8]:
        raise ValueError('Patch or source checksum mismatch')
    pos=4
    def read():
        nonlocal pos
        data=0
        shift=1
        while pos<len(p)-12:
            cur=p[pos];pos+=1
            data+=(cur&127)*shift
            if cur&128:return data
            shift*=128
            data+=shift
        raise ValueError('Truncated patch')
    ns,nt,m=read(),read(),read()
    if ns!=len(src):raise ValueError('Source length mismatch')
    pos+=m
    out=bytearray()
    sc=tc=0
    while len(out)<nt:
        cmd=read()
        act,n=cmd&3,(cmd>>2)+1
        if n+len(out)>nt:raise ValueError('Oversized patch command')
        if act==0:
            out.extend(src[len(out):len(out)+n])
        elif act==1:
            out.extend(p[pos:pos+n]);pos+=n
        else:
            d=read()
            d=-(d>>1) if d&1 else d>>1
            if act==2:
                sc+=d
                out.extend(src[sc:sc+n])
                sc+=n
            else:
                tc+=d
                if tc<0 or tc>=len(out):raise ValueError('Invalid target copy')
                block=out[tc:]
                q,r=divmod(n,len(block))
                out.extend(block*q+block[:r])
                tc+=n
    if len(out)!=nt or pos!=len(p)-12 or crc(out)!=p[-8:-4]:
        raise ValueError('Target checksum mismatch')
    return out

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('action',choices=['create','apply'])
    a.add_argument('source',type=Path)
    a.add_argument('second',type=Path)
    a.add_argument('output',type=Path)
    p=a.parse_args()
    src=p.source.read_bytes()
    b=p.second.read_bytes()
    if p.action=='create':
        result=create(src,b)
        assert apply(src,result)==b
    else:
        result=apply(src,b)
    with p.output.open('xb') as f:f.write(result)
