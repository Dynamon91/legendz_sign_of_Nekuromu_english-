#!/usr/bin/env python3
"""Replay the same Wisp and field item paths against two ROMs in mGBA."""
import argparse
from pathlib import Path
import subprocess
import sys
from PIL import Image,ImageChops


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('telemetry','before','after','battle_state','field_state','out'):
        p.add_argument(a,type=Path)
    a=p.parse_args()
    o=a.out.resolve()
    o.mkdir(exist_ok=True,parents=True)
    for k,r in (('before',a.before),('after',a.after)):
        battle_result=o/f'{k}-after.state'
        def wrap(n,ev):
            subprocess.run([sys.executable,str(a.telemetry),str(r),str(n),*ev],check=True)
        def shot(f,s):
            return f'{f}:s:{o}/{k}-{s}.png'
        wrap(1800,[f'0:load:{a.battle_state}','100:p:5','109:r','200:p:8','211:r',shot(350,'battle-items'),
                   '400:p:11','408:r',shot(450,'battle-help'),'480:p:0','490:r',
                   '550:p:8','560:r','780:p:8','790:r',shot(950,'recover'),
                   f'1770:save:{battle_result}'])
        wrap(590,[f'0:load:{battle_result}','85:p:5','95:r','170:p:8','180:r',shot(480,'after-use')])
        wrap(600,[f'0:load:{a.field_state}','90:p:5','97:r','160:p:8','170:r',shot(300,'field-items')])

    def diff(s):
        return ImageChops.difference(Image.open(o/f'before-{s}.png'),Image.open(o/f'after-{s}.png')).getbbox()
    assert diff('battle-items')==(32,98,163,110),diff('battle-items')
    assert diff('battle-help')==(32,98,163,110),diff('battle-help')
    assert diff('recover') is None,diff('recover')
    assert diff('after-use')==(32,98,67,110),diff('after-use')
    assert diff('field-items') is None,diff('field-items')
    print('Battle name pixels only; matched recovery and field inventory.')
if __name__=='__main__':main()
