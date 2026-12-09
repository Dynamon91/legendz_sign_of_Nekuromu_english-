"""Localize 87 short location names in the field Command menu only."""
import argparse
import csv
import hashlib
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE_HASH = 'a1a9aa8a6340a63ed756204ae5cefe58a5dfdd8d1ffc9ab931f4af1774891bbe'
ROM = 0x08000000
REF = 0xc2464
STOCK = 0xfc78bc
TABLE = 0x17ac800
COUNT = 87
TABLE_BYTES = COUNT * 12
POOL = 0x17acd00
END = 0x17ad800
LIMIT = 12  # Native character buffer/drawing limit, confirmed in mGBA.
GLYPHS = {' ': 0, "'": 0xe9}
GLYPHS.update({chr(65+i): 0xa4+i for i in range(26)})
GLYPHS.update({chr(97+i): 0x2d5+i for i in range(26)})
GLYPHS.update({chr(48+i): 0xc9+i for i in range(10)})

def read_rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    assert len(rows) == COUNT
    assert len({row['English_label'] for row in rows}) == COUNT
    return rows

def u32(data, off):
    return unpack_from('<I', data, off)[0]

def patch(src, rows):
    assert hashlib.sha256(src).hexdigest() == BASE_HASH
    assert u32(src, REF) == ROM + STOCK
    assert src[TABLE:END] == b'\xff'*(END-TABLE)
    table = bytearray(src[STOCK:STOCK+TABLE_BYTES])
    text = bytearray()
    for i, row in enumerate(rows):
        label = row['English_label']
        assert i == int(row['id'])
        assert label == label.strip() and 1 <= len(label) <= LIMIT, label
        assert set(label) <= GLYPHS.keys(), label
        assert u32(table, i*12+4) == ROM + int(row['native_pointer'], 16)
        pack_into('<I', table, i*12+4, ROM+POOL+len(text))
        text.extend(pack('<'+'H'*(len(label)+1), *(GLYPHS[c] for c in label), 0xffff))
    assert TABLE + len(table) <= POOL and POOL + len(text) <= END
    out = bytearray(src)
    out[TABLE:TABLE+len(table)] = table
    out[POOL:POOL+len(text)] = text
    pack_into('<I', out, REF, ROM+TABLE)
    # The other two call sites keep the stock table, and the other two
    # languages in every row of the cloned table retain their pointers.
    for ref in (0xbe030, 0x10e4a4):
        assert u32(out, ref) == ROM+STOCK
    for i in range(COUNT):
        for slot in (0, 8):
            assert u32(out, TABLE+i*12+slot) == u32(src, STOCK+i*12+slot)
    return out

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--labels', type=Path, default=Path(__file__).with_name('locations.tsv'))
    a = p.parse_args()
    patched = patch(a.source.read_bytes(), read_rows(a.labels))
    with a.output.open('xb') as f:
        f.write(patched)
