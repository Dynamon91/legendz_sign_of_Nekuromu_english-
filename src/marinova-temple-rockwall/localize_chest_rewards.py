#!/usr/bin/env python3
"""Separate field chest names from the shared battle-only item glyph strings."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASE='2a878a45dd86fbf4ce94faea5e98c2067550f3fc4143d31dd416a1a26fee33d2'
ROM=0x08000000
ENTRY=0x108d00
CODE=0x1e99000
RECORDS=CODE+0x100
STRINGS=CODE+0x200
ITEMS=((1,'Spirit Dew'),(14,'Antidote'),(60,'Silver Stone'))

def encode(s):
    def code(c):
        if c==' ': return 0
        if 'A'<=c<='Z': return 0xa4+ord(c)-ord('A')
        if 'a'<=c<='z': return 0x2d5+ord(c)-ord('a')
        raise ValueError(c)
    return pack('<'+'H'*(len(s)+1),*(code(c) for c in s),0xffff)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified temple localization build.')
    d=bytearray(src)
    native=bytes.fromhex('00b5000401143f29')
    if src[ENTRY:ENTRY+8]!=native or unpack_from('<I',src,0x108d14)[0]!=ROM+0x151d000:
        raise ValueError('Unexpected native item lookup routine.')
    if unpack_from('<H',src,0x21e394+30)[0]!=0xffef:
        raise ValueError('Unexpected field pickup script.')
    data=bytearray()
    labels={}
    pending=[]
    def emit(w): data.extend(pack('<H',w))
    def mark(n): labels[n]=len(data)
    def lit(reg,n):
        pending.append((len(data),'literal',reg,n));emit(0x4800+reg*256)
    def branch(cond,n):
        pending.append((len(data),'branch',cond,n));emit(0xd000+cond*256)
    emit(0x4641) # mov r1,r8: original formatter input string
    lit(2,'first-pickup');emit(0x4291);branch(3,'native')
    lit(2,'end-pickup');emit(0x4291);branch(2,'native')
    for item,label in ITEMS:
        emit(0x2800+item);branch(0,f'item-{item}')
    mark('native')
    data.extend(native)
    lit(3,'native-tail');emit(0x4718) # bx r3, keeping original flags and LR
    for item,label in ITEMS:
        mark(f'item-{item}');lit(0,f'row-{item}');emit(0x4770) # bx lr
    while len(data)%4:emit(0x46c0)
    literals={'first-pickup':ROM+0x21e394,
              'end-pickup':ROM+0x21ed1e,
              'native-tail':ROM+ENTRY+9}
    def install(pos,old,new):
        if d[pos:pos+len(old)]!=old or len(old)!=len(new):
            raise ValueError(f'Unexpected byte range at {pos:#x}')
        d[pos:pos+len(new)]=new
    def blank(pos,new): install(pos,b'\xff'*len(new),new)
    p=STRINGS
    for n,(item,label) in enumerate(ITEMS):
        row=RECORDS+20*n
        # The formatter reads the first pointer. Keep all other row fields
        # verbatim so these display copies cannot change inventory/rewards.
        native_row=src[0x1ddd90+20*item:0x1ddd90+20*(item+1)]
        label_data=encode(label)
        blank(p,label_data);blank(row,pack('<I',ROM+p)+native_row[4:])
        p+=len(label_data)
        literals[f'row-{item}']=ROM+row
    for name,value in literals.items():
        mark(name);data.extend(pack('<I',value))
    for pos,kind,reg,n in pending:
        if kind=='literal':
            delta=labels[n]-((pos+4)&~3)
            assert delta%4==0 and 0<=delta<=1020
            op=0x4800+reg*256+delta//4
        else:
            delta=labels[n]-pos-4
            assert delta%2==0 and -256<=delta<=254
            op=0xd000+reg*256+(delta//2&0xff)
        pack_into('<H',data,pos,op)
    assert len(data)<0x100
    blank(CODE,data)
    install(ENTRY,native,pack('<HHI',0x4b00,0x4718,ROM+CODE+1))
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
