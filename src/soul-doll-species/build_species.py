"""Install a width-limited English title lookup for Soul Doll Details."""
import argparse,csv,hashlib,struct,string
from pathlib import Path
BASE_HASH='67f26a276d14c8ef6d0f69ba5c1baf69ca7cfb85adf11e2ca47fe8ca43e8e956'
ROM=0x08000000
STOCK,END=0x3c9b20,0x3cb500
TABLE,POOL,LIMIT=0x17a4000,0x17a6000,0x17a8000
READER=0xda068
GLYPHS={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPHS.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
GLYPHS.update({c:0xc9+i for i,c in enumerate(string.digits)})
GLYPHS[' ']=0
# Keep the longer forms when they fit. This screen lives in a clipped
# banner, so its labels have a stricter 12-cell maximum than dialogue.
LONG={
 'Berserk Blaze Dragon':'Berserk Blz', 'Command Blaze Dragon':'Cmd. Blaze',
 'Command Blaze Dragon V':'Cmd. Blaze V','Will-o\'-the-Wisp':'Wisp',
 'Berserk Wind Dragon':'Berserk Wind','Command Wind Dragon':'Cmd. Wind',
 'Command Wind Dragon B':'Cmd. Wind B','Devour Crocodile':'Devour Croc',
 'Volcano Dragon King':'Volcano King','Earthquake Dragon King':'Quake King',
 'Tornado Dragon King':'Tornado King','Storm Dragon King':'Storm King',
 'Giant Scorpion':'G. Scorpion','Killer Rafflesia':'Rafflesia','Snow Scorpion':'Snow Scorp.',
 'Desert Mantis':'D. Mantis','Strange Flower':'Strange Fl.','Spiritual Wind Dragon':'Spirit Wind',
 "Michi's Legendz":"Michi's L.",'Channeled Wind Dragon':'Chan. Wind',
 'Channeled Blaze Dragon':'Chan. Blaze','Channeled Wind Dragon T':'Chan. Wind T',
 'Channeled Blaze Dragon V':'Chan.Blaze V','Channeled Wind Dragon S':'Chan. Wind S',
 'Channeled Blaze Dragon Z':'Chan.Blaze Z','Armed Bigfoot C':'Bigfoot C',
 'Zan-Armed Griffin':'Zan Griffin','Chibi Ranshiin':'Ch. Ranshiin','True Wind Dragon':'True Wind',
 'Spiritual Dragon King':'Spirit King','Nekuromu Dragon King':'Nekuromu',
 'Armed Jabberwock':'Armed Jabber','Channeled Shiron':'Chan. Shiron',
 'Cmd Hexa':'Command Hexa','Chan Hexa':'Chan. Hexa','CmdShiro':'Cmd. Shiron',
}
def words(*v):
    return struct.pack(f'<{len(v)}H',*v)
def patch(src,rows):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    assert struct.unpack_from('<I',src,READER)[0]==ROM+STOCK
    assert src[TABLE:LIMIT]==b'\xff'*(LIMIT-TABLE)
    out=bytearray(src)
    end=TABLE+END-STOCK
    assert end<=POOL
    out[TABLE:end]=src[STOCK:END]
    cursor=POOL; cache={}; applied={}
    for pos,full,short in rows:
        rec=int(pos,16)
        assert STOCK<=rec<=END-0x1c and (rec-STOCK)%0x1c==0 and rec not in applied
        native=struct.unpack_from('<I',src,rec)[0]
        assert ROM<=native<ROM+len(src)
        label=LONG.get(full,full)
        assert label and len(label)<=12,(full,label)
        if label not in cache:
            blob=words(*(GLYPHS[c] for c in label),0xffff)
            assert cursor+len(blob)<=LIMIT
            cache[label]=cursor
            out[cursor:cursor+len(blob)]=blob
            cursor+=len(blob)
        struct.pack_into('<I',out,TABLE+rec-STOCK,ROM+cache[label])
        applied[rec]=label
    struct.pack_into('<I',out,READER,ROM+TABLE)
    assert src[STOCK:END]==out[STOCK:END]
    assert len(applied)==189
    print(f'{len(applied)} entries; {len(cache)} unique labels.')
    return out,applied
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    arg=p.parse_args()
    with Path(__file__).with_name('reborn_names.tsv').open(newline='',encoding='utf-8') as f:
        out,_=patch(arg.source.read_bytes(),csv.reader(f,delimiter='\t'))
    with arg.output.open('xb') as f:f.write(out)
