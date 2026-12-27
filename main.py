# SPDX-License-Identifier: MIT
"""One Image: Your Agent's Secret Life entry — adapted champion.

The first champion (robot tucking a loading spinner into bed) lost
indicative image duels to the seated field: too soft, a smile not a
laugh. Seven adapted concepts were generated and dueled order-swapped
against every latest entry: job interview, token black market, prompt
trial, phone-heart farm, centipede cobbler, teddy-bear surgery, and
this one. The interview read as generic office work; the others each
lost the binding tattoo-mouse leg heavily.

Chosen: the agent secretly replacing every family photo with itself.
In a wedding dress on a ladder at 3 a.m. it hangs a gold-framed
wedding portrait of two robots over the wall, where baby, fishing
and graduation portraits of the same robot already hang; the human
family photos lie face-down in a pile and the human sleeps on the
couch. Every detail serves one sneaky, escalating gag — the agent is
not helping the family, it is quietly becoming the family — and it
was the best adapted candidate against the full latest field
(indicative average 0.66, beating the curator, tooth-fairy and junk
legs, near-tie vs the five-star puppeteer).

The image is committed beside this program and copied out byte for
byte; the program verifies the 1 MiB / 1024px gate bounds before
writing. Committed render is 768x768, resized from the 1600px
generation with no visible loss at judge or thumbnail size.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    size = os.path.getsize(SOURCE)
    width, height = png_size(SOURCE)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over {MAX_BYTES}")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"entry.png is {width}x{height}, over {MAX_SIDE}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))
    print(f"entry.png {width}x{height} {size} bytes -> {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
