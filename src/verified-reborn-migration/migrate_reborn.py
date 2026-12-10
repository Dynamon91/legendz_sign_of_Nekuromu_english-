#!/usr/bin/env python3
"""Copy-only upgrade for verified first-slot old DQR1 lab records."""
import argparse
from hashlib import sha256
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

ROM="74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9"
MGBA="1ef09bf0aa2f21be62c487b8a9c102e5629d4dbc1f971fdc956819f71c45e479"
HARNESS="c20525d6e386aa8f954d567d8b6d40425f3c7c671e33c36e13fd062de2fa39b0"
# SHA-256 of exact native campaign bank, then old 32-byte key + 128-byte payload.
# Both halves must match the independent hatch capture, not just the species
# or the old nickname/serial (those can collide).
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

class Refuse(ValueError):
    """The input cannot be safely upgraded."""

def digest(data):
    return sha256(data).hexdigest()

def fnv(data):
    h=2166136261
    for v in data:
        h=((h^v)*16777619)&0xffffffff
    return h

def word(data, pos):
    return struct.unpack_from("<H",data,pos)[0]

def native_key(state):
    if len(state)!=462912:
        raise Refuse("Unexpected mGBA state format.")
    r=state[0x21000:0x61000]
    if (r[0x386ed]!=0 or any(r[0x3874c:0x38758]) or
            word(r,0x3b2e0)!=0 or word(r,0x389c8)!=1):
        raise Refuse("Not the supported first-slot campaign before its first Auto-Quest.")
    name=r[0x389d8:0x389e8]
    serial=r[0x389c8:0x389cc]
    owner=r[0x363c8:0x363d4]
    kind=word(r,0x38a20)
    if kind not in (0,1,3,6):
        raise Refuse("This creature is not in the verified migration set.")
    return name+serial+owner,kind

def attest(src,rom,core,harness,temp):
    src_copy=temp/"input.sav"
    src_copy.write_bytes(src)
    for path,filename,expected in ((rom,"test.gba",ROM),(core,"mgba_libretro.so",MGBA),
                                   (harness,"telemetry.py",HARNESS)):
        data=path.read_bytes()
        if digest(data)!=expected:
            raise Refuse(f"Expected the exact pinned {filename}.")
        (temp/filename).write_bytes(data)
    command=[sys.executable,str(temp/"telemetry.py"),str(temp/"test.gba"),"1700",
        f"0:loadbattery:{src_copy}","375:p:3","390:r","650:p:3","665:r",
        "850:p:8","858:r",f"1270:save:{temp/'warm.state'}",
        f"1570:save:{temp/'steady.state'}",f"1690:battery:{temp/'readback.sav'}"]
    try:
        run=subprocess.run(command,cwd=temp,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=45)
    except subprocess.TimeoutExpired as e:
        raise Refuse("Native campaign probe timed out.") from e
    if run.returncode:
        raise Refuse("Could not verify the native campaign with the pinned emulator.")
    readback=(temp/"readback.sav").read_bytes()
    if len(readback) not in (0x10000,0x20000) or readback!=src[:len(readback)]:
        raise Refuse("The native probe changed the cartridge save.")
    a,b=(native_key((temp/f"{n}.state").read_bytes()) for n in ("warm","steady"))
    if a!=b:
        raise Refuse("The native campaign did not give a stable identity.")
    return a

def prepare(data,key,kind):
    if len(data)!=0x20000 or len(key)!=32 or kind not in (0,1,3,6) or word(key,16)!=1:
        raise Refuse("Expected a complete verified 128 KiB first-slot battery.")
    tagged=key[:16]+struct.pack("<H",0x8000|kind)+key[18:]
    matches=[]
    for o in range(0x1d000,0x1f000,256):
        row=data[o:o+256]
        if row[4:36] not in (key,tagged):
            continue
        if row[:4]!=b"DQR1":
            raise Refuse("A matching record is retired, incomplete, or unknown.")
        if row[168:]!=b"\xff"*88 or struct.unpack_from("<I",row,164)[0]!=fnv(row[4:164]):
            raise Refuse("The matching record failed its journal integrity check.")
        matches.append((o,row))
    if len(matches)!=1:
        raise Refuse("Need exactly one live matching record; none or several were found.")
    o,row=matches[0]
    if row[4:36]!=key:
        raise Refuse("The matching record is already upgraded.")
    evidence=VERIFIED.get((digest(data[:0x10000]),digest(row[4:164])))
    if evidence is None or evidence[0]!=kind:
        raise Refuse("The exact campaign and old Doll record are not a verified pair.")
    out=bytearray(data)
    out[o+4:o+36]=tagged
    struct.pack_into("<I",out,o+164,fnv(out[o+4:o+164]))
    return bytes(out),o,evidence[1]

def known_identity(data):
    campaign=digest(data[:0x10000])
    profiles=[(expected,meta[0]) for (bank,expected),meta in VERIFIED.items()
              if bank==campaign]
    if len(profiles)!=1:
        raise Refuse("This exact campaign bank has not been verified for migration.")
    expected,kind=profiles[0]
    keys=set()
    for o in range(0x1d000,0x1f000,256):
        row=data[o:o+256]
        if word(row,20) not in (1,0x8000|kind):
            continue
        old_key=row[4:20]+b"\x01\x00"+row[22:36]
        if digest(old_key+row[36:164])==expected:
            keys.add(old_key)
    if len(keys)!=1:
        raise Refuse("The exact verified Doll record was not found in this campaign.")
    return keys.pop(),kind

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("battery",type=Path)
    p.add_argument("output",nargs="?",type=Path,help="new .sav path; omit to check only")
    for n in ("rom","core","harness"):
        p.add_argument("--"+n,type=Path,help="optional native audit; supply all three")
    a=p.parse_args()
    audit=(a.rom,a.core,a.harness)
    if any(audit) and not all(audit):
        p.error("Specify --rom, --core and --harness together.")
    try:
        source=a.battery.read_bytes()
        if len(source)!=0x20000:
            raise Refuse("The input must be an unwrapped 128 KiB battery, not a save state.")
        if a.output is not None and (a.output.exists() or a.output.is_symlink()):
            raise Refuse("Output already exists. Choose a new path; nothing will be overwritten.")
        key,kind=known_identity(source)
        result,offset,profile=prepare(source,key,kind)
        if all(audit):
            with tempfile.TemporaryDirectory(prefix="legendz-reborn-") as dirname:
                tested=attest(source,*audit,Path(dirname))
            if tested!=(key,kind):
                raise Refuse("The native campaign did not match the verified evidence.")
        if a.battery.read_bytes()!=source:
            raise Refuse("The input changed during verification. Close the emulator and retry.")
        if a.output is not None:
            with a.output.open("xb") as f:
                f.write(result)
        print(f"{profile}: verified journal row {offset:#x}. " +
              ("Wrote a new copy." if a.output is not None else "Check only; nothing written."))
    except (Refuse,OSError) as exc:
        p.exit(2,f"Not upgraded: {exc}\n")

if __name__=="__main__":
    main()
