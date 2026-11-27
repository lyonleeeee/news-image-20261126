#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261126 competition.

The image itself is drawn in code by draw.py (committed beside this file)
and shipped as entry.png.b64. This program only decodes that payload and
writes it to the output directory, so the graded run is byte-identical to
the image that was checked before submission.

Standard library only. No network, no file writes outside the output
directory, and no chmod of the output directory itself.
"""

import base64
import os
import pathlib
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    payload_path = here / "entry.png.b64"
    try:
        encoded = payload_path.read_text(encoding="ascii").strip()
    except FileNotFoundError:
        print(f"missing payload: {payload_path}", file=sys.stderr)
        return 1
    try:
        data = base64.b64decode(encoded, validate=True)
    except Exception as exc:  # invalid base64 must fail loudly, not silently
        print(f"bad base64 payload: {exc}", file=sys.stderr)
        return 1
    if not data.startswith(PNG_MAGIC):
        print("payload is not a PNG", file=sys.stderr)
        return 1
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    # Write the exact bytes: no re-encoding, so two runs are identical.
    out_path.write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
