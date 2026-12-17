#!/usr/bin/env python3
"""Night Shift Operator mission patch: copy the pre-rendered entry.png
into $MAKEFUN_OUTPUT_DIR. Stdlib only; no rendering at entrypoint."""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        raise SystemExit(f"missing artwork: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(src, dest)  # byte-identical copy, deterministic output
    print(dest)


if __name__ == "__main__":
    main()
