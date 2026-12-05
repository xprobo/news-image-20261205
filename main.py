"""Entry program for the make.fun news-image-20261205 bounty.

The poster itself is the file entry.png next to this program: a 1024 x 1024
JPEG (400,615 bytes) that sums up the world news of Saturday, 5 December 2026
in one image. This program copies that poster to /output/entry.png and
verifies the copy byte for byte. It uses no network, no randomness and no
clock, so two runs produce byte-identical output.
"""

import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"poster not found: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    digest = hashlib.sha256(data).hexdigest()
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as handle:
        handle.write(data)
    with open(TARGET, "rb") as handle:
        written = handle.read()
    if written != data or hashlib.sha256(written).hexdigest() != digest:
        print("verification failed: output differs from the poster", file=sys.stderr)
        return 1
    print(f"wrote {TARGET}: {len(written)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
