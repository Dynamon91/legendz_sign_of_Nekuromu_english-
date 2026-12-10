#!/usr/bin/env python3
"""Add the two failure pages to the pinned Wind Lea diary font rebuild."""
import argparse
from hashlib import sha256
from pathlib import Path
import sys

EXTRA = (
    (0x9f013c, (0xfd1f9c,), 47, (
        "Ugh...", "I lost...", "But hey,", "it was", "close!",
        "That boss", "could turn into", "a good rival!")),
    (0x9f0308, (0xfd1fb4,), 56, (
        "Oh, no...", "This time,", "my quest", "didn't go well...",
        "Next time", "I'll try hard.", "Please let", "me go exploring", "again!")),
)


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous_builder",type=Path)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--font",required=True,type=Path)
    a=p.parse_args()
    # Execute only the known prior project's builder, not arbitrary modules.
    path=a.previous_builder.resolve()
    module=path.read_bytes()
    if sha256(module).hexdigest() != "8de02a38eb9acb7c564bc236aff79e94224444327cb4f8ba4b404c358f623777":
        sys.exit("Unexpected previous Wind Lea builder.")
    env={"__name__":"wind_lea_first_diary"}
    exec(compile(module,str(path),"exec"),env)
    env["RECORDS"] += EXTRA
    data=env["build"](a.source.read_bytes(),a.font)
    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())
