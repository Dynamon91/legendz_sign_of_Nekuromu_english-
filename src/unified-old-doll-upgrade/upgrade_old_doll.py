#!/usr/bin/env python3
"""Verify and copy-upgrade known old Legendz Doll checkpoints on any Python 3 host."""
import argparse
from hashlib import sha256
from pathlib import Path
import struct
VERIFIED={
    ("ba17dfff1b061fef73db614d5add50b239c881435ebfa603aa5619ad5b9f8d38",
     "11a9d00b6485c0f11e5acb9e6263276a817e5e484805fa94b673425d0d997548"):(0,"Hexadragon"),
    ("e41d40449c93bf0c7df0870821ab0f0cb751735a9fb5e7af9ac41de1e2812bc1",
     "556511e552b10f076d058beea3bab449d35d5677ed6849e57c9c0b53bbf0fdbf"):(0,"Hexadragon (SkyEmu export)"),
    ("9fd8cc62fbed76df5c1544c8139113590f597c19320f8fdc3670133dfe863581",
     "a5d1f55298f15e18e72ab838d2572100a432c2e12d694f75f213fac8b666cd0b"):(1,"Werewolf"),
    ("b198ffe3d5f0990199e1f72cef5b93c80cc312400bbb7dbc9e876940ed2db2d3",
     "a7f1ffc9d4b99d896f815de803526b9ba461d39c1d7e4513aeebf649dec800dc"):(3,"Griffin"),
    ("7276426b02f5c0e4046de2bdeb9915e7a10689cd0b94bb774c5b7f18adbba808",
     "d8ca17068b29f24e1147ff3bb461ae559b8716b0913b0664f8bce5c3cb17440d"):(6,"Skeleton"),
}

# Native bank + complete old DQR1 body (old key + exact encoded Doll).
# Class 2 has two distinct actor tags; never accept an 0x8002 key by itself.
EXTRA_REBORN={
    "5aac7d298a18e36c03c5484cbe8e1489420a7d7fce8670bb17d47c5ba9c57de1":
        ("fd6e1a9387e20900084d93f53798911446740adfc2817bf5245711207f4cce22",1,0x8000,"Hexadragon (renamed export)"),
    "bf3676622889aa9788c02380eb6251c407329bf3c9eb3543b9fc1cec6b394d4a":
        ("d65ce2b4915707c4b8bf10546a02a4a71c064e900eaa324f7c5de244ebe93735",0x8002,0x8256,"Harpy"),
    "a8d06dcf34bc2cfe2674d50e97fdbdf84f18887fc170c310b3db473d332e9e4c":
        ("5b956653b13f3eae14e23f4238a0cad9204a9418fdb309901f6f0d514879da5b",0x8002,0x8218,"Mermaid"),
}
# Native bank + complete authenticated DQS1 row + exact native return timestamp.
SETTLED={
    "83c6d54e2a820c3b28e660e44c01b789b31017f3fb84fd4c54cf1fb37f29ec9f":
        ("58cb96b642129556e45b3026b8f5d6fb555962831a2e462100fdc9015dbadf6f",
         "f41aaf32781eaf32dc77b032","mGBA settled Doll"),
    "ba1ac5e767d2cc255e79d21e3dc1b72c98734e0c34dc6c754b00c14613160093":
        ("e473fcf527d32008f503a7bf3c57434307c09653cf0f17582ba2e4e921c981cb",
         "f41aaf32781eaf322086b032","SkyEmu settled Doll"),
}
MIRRORS=(0x4458,0x4638,0xa458,0xa638)
JOURNAL=range(0x1d000,0x1f000,256)
ERASED=b"\xff"*256

class Refuse(ValueError):
    """Unsafe or unsupported migration, with no writes."""

def fnv(data):
    h=2166136261
    for v in data:
        h=((h^v)*16777619)&0xffffffff
    return h

def digest(b):
    return sha256(b).hexdigest()

def u16(b,o):
    return struct.unpack_from("<H",b,o)[0]

def intact(row,magic,at):
    return (row[:4]==magic and row[at+4:]==ERASED[at+4:]
            and struct.unpack_from("<I",row,at)[0]==fnv(row[4:at]))

def reborn(data,expected,old,new,name):
    keys=set()
    for offset in JOURNAL:
        row=data[offset:offset+256]
        if u16(row,20) not in (old,new):
            continue
        key=row[4:20]+struct.pack("<H",old)+row[22:36]
        if digest(key+row[36:164])==expected:
            keys.add(key)
    if len(keys)!=1:
        raise Refuse("The expected old Doll body does not match this native campaign.")
    key=keys.pop()
    new_key=key[:16]+struct.pack("<H",new)+key[18:]
    related=[o for o in JOURNAL if data[o+4:o+36] in (key,new_key)]
    if len(related)!=1:
        raise Refuse("Multiple matching Doll rows; refusing to choose between them.")
    o=related[0]; row=data[o:o+256]
    if not intact(row,b"DQR1",164):
        raise Refuse("The matching Doll row is damaged, retired, or incomplete.")
    if row[4:36]==new_key:
        raise Refuse("This verified Doll is already upgraded.")
    out=bytearray(data)
    out[o+4:o+36]=new_key
    struct.pack_into("<I",out,o+164,fnv(out[o+4:o+164]))
    return name,o,bytes(out)

def settled(data,row_hash,key_hex,name):
    key=bytes.fromhex(key_hex)
    if any(data[o:o+12]!=key for o in MIRRORS):
        raise Refuse("The native save mirrors do not match the verified return.")
    related=[o for o in JOURNAL if data[o+4:o+12]==key[:8]]
    empty=next((o for o in JOURNAL if data[o:o+256]==ERASED),None)
    if len(related)!=1:
        raise Refuse("Missing, ambiguous, or already-upgraded settled Doll.")
    row=data[related[0]:related[0]+256]
    if not intact(row,b"DQS1",140) or digest(row)!=row_hash:
        raise Refuse("The old settled Doll was not recorded for this exact return.")
    if empty is None:
        raise Refuse("There is no erased journal slot. Nothing will be removed.")
    body=key+row[12:140]
    new=b"DQT1"+body+struct.pack("<I",fnv(body))+ERASED[148:]
    return name,empty,data[:empty]+new+data[empty+256:]

def plan(data):
    data=bytes(data)
    if len(data)!=0x20000:
        raise Refuse("Expected a raw 128 KiB cartridge battery, not a save state or partial save.")
    bank=digest(data[:0x10000])
    specs=[(row,1,0x8000|kind,name) for (b,row),(kind,name) in VERIFIED.items() if b==bank]
    if bank in EXTRA_REBORN:
        specs.append(EXTRA_REBORN[bank])
    match=[]
    errors=[]
    for spec in specs:
        try:
            match.append(reborn(data,*spec))
        except Refuse as e:
            errors.append(str(e))
    if bank in SETTLED:
        try:
            match.append(settled(data,*SETTLED[bank]))
        except Refuse as e:
            errors.append(str(e))
    if len(match)==1:
        return match[0]
    if len(match)>1:
        raise Refuse("More than one upgrade fits. No changes were made.")
    raise Refuse(" ".join(errors) or "No verified native campaign/record pair supports this battery.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("battery",type=Path)
    parser.add_argument("output",nargs="?",type=Path,help="new path only; omit to check")
    args=parser.parse_args()
    try:
        if args.output is not None and (args.output.exists() or args.output.is_symlink()):
            raise Refuse("Choose a new output path. Existing files are never overwritten.")
        original=args.battery.read_bytes()
        name,slot,result=plan(original)
        if args.battery.read_bytes()!=original:
            raise Refuse("Source changed during verification. Close the emulator and retry.")
        if args.output is not None:
            with args.output.open("xb") as f:
                f.write(result)
        print(f"{name}, verified row {slot:#x}. "+("Wrote a new copy." if args.output else "Dry run; nothing written."))
    except (OSError,ValueError) as e:
        parser.exit(2,f"Not upgraded: {e}\n")

if __name__=="__main__":
    main()
