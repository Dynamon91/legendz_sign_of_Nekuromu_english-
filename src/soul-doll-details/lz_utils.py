"""GBA type-0x10 LZ77 helpers for repacking the Doll Care atlas."""
def unpack_lz(data,p):
    size=int.from_bytes(data[p+1:p+4],'little')
    assert data[p]==0x10 and size<=0x10000
    out=bytearray()
    p+=4
    while len(out)<size:
        flags=data[p]
        p+=1
        for bit in range(7,-1,-1):
            if len(out)==size:break
            if (flags>>bit)&1:
                a,b=data[p:p+2]; p+=2
                n,back=(a>>4)+3,((a&15)<<8)+b+1
                if back>len(out) or len(out)+n>size:
                    raise ValueError('Invalid LZ77 back-reference')
                for _ in range(n):out.append(out[-back])
            else:
                out.append(data[p]);p+=1
    return bytes(out)

def pack_literals(data):
    # Literal-only LZ77 is larger, but simple and legal. The new atlas is
    # allocated separately so no neighboring asset or data is overwritten.
    h=bytes([0x10])+len(data).to_bytes(3,'little')
    result=h+b''.join(b'\x00'+data[i:i+8] for i in range(0,len(data),8))
    return result+bytes((-len(result))%4)

