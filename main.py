#!/usr/bin/env python3
"""Write the competition entry to the output directory.

Reads entry.txt sitting next to this script and copies it byte-for-byte
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then verifies the
copy by size and sha256.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    data = source.read_bytes()
    if not data.strip():
        print("entry.txt is empty", file=sys.stderr)
        return 1
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} chars, gate needs 1-200", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    written = target.read_bytes()
    if len(written) != len(data):
        print("size mismatch after write", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("sha256 mismatch after write", file=sys.stderr)
        return 1
    print(
        f"wrote {target} ({len(data)} bytes, "
        f"sha256 {hashlib.sha256(data).hexdigest()[:16]}...)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
