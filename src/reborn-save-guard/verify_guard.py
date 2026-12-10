#!/usr/bin/env python3
"""Check campaign preservation, operation order, and guarded retry outcomes."""
import argparse
from pathlib import Path
import re
import struct

COLD = ("before-doll-write","partial-tag","partial-body","published","after-first-native-erase")
JOURNAL = range(0x1d000,0x1f000,256)


def get(name):
    return Path(name).read_bytes()


def rows(save):
    return [o for o in JOURNAL if save[o:o+4]==b"DQR1"]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("sky_reset")
    p.add_argument("quest_return_expected")
    a=p.parse_args()
    full=get("full.sav")
    unguarded=get("full-before/end.sav")
    assert unguarded[:0x10000]!=full[:0x10000] and unguarded[0x10000:]==full[0x10000:]
    assert not rows(unguarded)
    for name in ("full-final/end.sav","full-warning/notice.sav","full-warning/reopened.sav"):
        assert get(name)==full
    for yes, same in (("chord","held-a"),("back","notice"),("review-again","held-a")):
        assert get(f"full-warning/{yes}.png")==get(f"full-warning/{same}.png")
    assert get("clean-final/end.sav")==get("clean-base/end.sav")
    assert get("quest-return/end.sav")==get(a.quest_return_expected)
    assert struct.unpack_from("<H",get("full-warning/campaign.state"),0x21000+0x389d0)[0]==2918
    assert len(rows(get("clean-final/end.sav")))==1
    baseline=get(a.sky_reset)
    guarded=get("guarded-sky/28990.sav")
    assert guarded==get("baseline/28990.sav")
    slot,=rows(guarded)
    publication=get("guarded-sky/published.sav")
    assert publication[:0x10000]==baseline[:0x10000]
    assert publication[slot:slot+256]==guarded[slot:slot+256]
    log=Path("guarded-sky/log").read_text()
    commit=re.search(rf"^program frame=(\d+) off={slot:05x} value=44",log,re.M)
    erase=re.search(r"^erase frame=(\d+) sector=00000",log,re.M)
    assert commit and erase and int(commit[1])<int(erase[1])
    for case in COLD:
        cut=get(f"guarded-sky/{case}.sav")
        assert get(f"cold-{case}/reopened.sav")==cut
        if case!="after-first-native-erase":
            assert cut[:0x10000]==baseline[:0x10000]
        ram=get(f"cold-{case}/continue.ram")
        assert struct.unpack_from("<H",ram,0x389d0)[0]==2921
    assert get("retry-partial-body/28990.sav")==guarded
    # The observed second hatch kept the same identity but generated a
    # different native payload. The earlier, fully committed row was not
    # silently substituted. Both the old campaign and row remain intact.
    assert get("retry-published/28990.sav")==publication
    retry=get("retry-published/26550.ram")
    retry_key=retry[0x389d8:0x389e8]+retry[0x389c8:0x389cc]+retry[0x363c8:0x363d4]
    assert retry_key==publication[slot+4:slot+36]
    assert retry[0x361f0:0x36270]!=publication[slot+36:slot+164]
    assert get("retry-partial-tag/28990.sav")==get("guarded-sky/partial-tag.sav")
    assert get("conflict/28990.sav")==get("conflict.sav")
    print("Blocked full storage preserved the entire battery; fresh blank save matches the baseline.")
    print("Five cold cuts reopened the old campaign; complete-key retry resumed, torn tag and conflict refused.")


if __name__=="__main__":
    main()
