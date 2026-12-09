"""Rebuild both scoped Auto-Quest big-text changes."""
from argparse import ArgumentParser
from pathlib import Path
import larger_rewards, larger_diary
if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    small=larger_rewards.patch(p.source.read_bytes(),p.font)
    large=larger_diary.patch(small,p.font)
    with p.output.open('xb') as f:f.write(large)
