#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes one square 1024x1024 picture: a house cat sitting calmly beside a
freshly knocked-over coffee mug, coffee spilled, wearing total innocence.
Version 6: cleaner frame — silver tabby raises one coffee-stained paw
in a "wasn't me" denial (the smoking gun), huge innocent eyes on
camera, white mug toppled on its side pouring a glossy puddle, and
a trail of coffee paw prints leading straight to the culprit.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(HERE, "picture.jpg")


def main() -> int:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(HERE, "output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(PICTURE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    size = os.path.getsize(dest)
    with open(dest, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        print("entry.png is not a whole JPEG", file=sys.stderr)
        return 1
    if size == 0 or size > 1_048_576:
        print(f"entry.png size {size} outside gate", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
