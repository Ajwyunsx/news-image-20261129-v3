#!/usr/bin/env python3
"""Build the entry image for make.fun competition news-image-20261129.

Deterministic and dependency-free: copies the committed poster render
(entry.png, 1024x1024) to /output/entry.png, creating /output if needed.
Running it twice produces byte-identical output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = "/output"
DST = os.path.join(OUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        sys.stderr.write("missing source image: %s\n" % SRC)
        return 1

    os.makedirs(OUT_DIR, exist_ok=True)
    # copy2 preserves nothing variable: source bytes are written verbatim.
    shutil.copyfile(SRC, DST)

    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(DST)
    if src_size != dst_size:
        sys.stderr.write("size mismatch: %d != %d\n" % (src_size, dst_size))
        return 1

    sys.stdout.write("wrote %s (%d bytes)\n" % (DST, dst_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
