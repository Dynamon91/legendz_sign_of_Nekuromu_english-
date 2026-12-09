"""Small two-pass assembler for the Thumb-1 subset used by name_codec.asm."""
import struct,re

def assemble(src,base):
    code=[]; labels={}; fixes=[]; literals={}
    def reg(t):
        m=re.fullmatch(r'r(\d+)',t)
        if not m or int(m[1])>15:raise ValueError(t)
        return int(m[1])
    def num(x):return int(x.removeprefix('#'),0)
    def f(op,*args):
        if op in ('ldr','b','bhs','blo','blt','bne'):
            fixes.append((len(code),op,args))
            return 0
        if op=='bx':
            return 0x4700|reg(args[0])<<3
        if op in ('strh','ldrh','ldrb','strb'):
            d,a=map(reg,args)
            return {'strh':0x8000,'ldrh':0x8800,'ldrb':0x7800,'strb':0x7000}[op]|a<<3|d
        if op in ('mov','movs','cmp'):
            d=reg(args[0]);y=args[1]
            if op=='mov':
                return 0x4600|((d&8)<<4)|(reg(y)<<3)|(d&7)
            if y.startswith('#'):
                return (0x2000 if op=='movs' else 0x2800)|(d<<8)|num(y)
            assert op=='cmp'
            return 0x4280|reg(y)<<3|d
        if op=='lsls':
            d,s,i=args
            return num(i)<<6|reg(s)<<3|reg(d)
        if op in ('adds','subs'):
            d=reg(args[0])
            if len(args)==2:return (0x3000 if op=='adds' else 0x3800)|d<<8|num(args[1])
            s=reg(args[1]);y=args[2]
            if y.startswith('#'):
                assert 0<=num(y)<=7
                return (0x1c00 if op=='adds' else 0x1e00)|num(y)<<6|s<<3|d
            return (0x1800 if op=='adds' else 0x1a00)|reg(y)<<6|s<<3|d
        raise ValueError(f'Unsupported instruction: {op}')
    for row in src.splitlines():
        row=row.split(';')[0].strip()
        if not row or row=='.ltorg':continue
        if row.endswith(':'):
            labels[row[:-1]]=len(code)*2
        else:
            op,_,tail=row.partition(' ')
            args=[x.strip() for x in tail.replace('[','').replace(']','').split(',')]
            code.append(f(op,*args))
    if len(code)%2:code.append(0x46c0)
    for i,op,args in fixes:
        if op=='ldr':
            d,v=args
            v=int(v.removeprefix('='),0)
            if v not in literals:
                literals[v]=len(code)*2
                code.extend((v&65535,v>>16))
            delta=literals[v]-(((base+i*2+4)&~3)-base)
            assert delta%4==0 and 0<=delta<=1020
            code[i]=0x4800|reg(d)<<8|delta//4
        else:
            delta=(labels[args[0]]-(i*2+4))//2
            assert -128<=delta<=127
            code[i]=(0xe000|delta&0x7ff) if op=='b' else {'bhs':0xd200,'blo':0xd300,'blt':0xdb00,'bne':0xd100}[op]|delta&255
    return struct.pack(f'<{len(code)}H',*code)
