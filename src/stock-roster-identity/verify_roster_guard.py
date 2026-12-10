#!/usr/bin/env python3
"""Verify local mGBA checkpoints. Never publishes or modifies ROMs or saves."""
import argparse
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('old_hexadragon_save', type=Path)
p.add_argument('--runs', type=Path, default=Path('.'))
a = p.parse_args()
r = a.runs
START, SECOND = 0x1d000, 0x1d100
ERASED = b'\xff'*128

def battery(run):
    result = (r/run/'end.sav').read_bytes()
    assert len(result) == 128*1024, run
    return result

def key(data, offset):
    assert data[offset:offset+4] == b'DQR1'
    return int.from_bytes(data[offset+20:offset+22], 'little')

def payload(data, offset):
    return data[offset+36:offset+164]

def link(run, frame='3155'):
    return (r/run/f'{frame}.state').read_bytes()[0x60bc0:0x60c40]

for label, tag in dict(werewolf=0x8001, griffin=0x8003, skeleton=0x8006, harpy=0x8256,
                       mermaid=0x8218, gargoyle=0x8004).items():
    fresh, cold = battery('live-'+label), battery('cold-'+label)
    assert key(fresh, SECOND) == tag
    assert payload(fresh, SECOND) != ERASED
    assert payload(fresh, SECOND) == link('cold-'+label)
    print(f'PASS {label}: native Reborn stores and cold load restores tag {tag:04x}')

old = a.old_hexadragon_save.read_bytes()
assert key(battery('fresh-hexa'), START) == key(old, START) == 0x8000
assert payload(old, START) == link('hexa-old-reopen', '2380') != ERASED
print('PASS hexadragon: new Reborn and exact pre-guard battery recovery')

assert battery('test-guard-0a')[SECOND:SECOND+256] == b'\xff'*256
for label, origin in [('class4', 'test-old-0a'), ('class7', 'test-old-01')]:
    cross = (r/f'{label}-cross.sav').read_bytes()
    assert payload(cross, SECOND) != payload(battery(origin), SECOND)
    assert key(cross, SECOND) == key(battery(origin), SECOND)
    assert link(f'cold-old-{label}-cross') == payload(cross, SECOND)
    assert link(f'cold-guard-{label}-cross') == ERASED
    assert battery(f'cold-old-{label}-cross') == battery(f'cold-guard-{label}-cross') == cross
    print(f'PASS {label}: old restore is wrong, guarded restore declines and leaves battery untouched')
