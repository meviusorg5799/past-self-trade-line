#!/usr/bin/env python3
"""Write the bounty entry to /output/entry.txt after validating gate limits."""
import os
import sys
from pathlib import Path


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: entry source missing: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry source is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    entry = text.rstrip("\n")
    if "\n" in entry or "\r" in entry:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not entry.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(entry) <= 280:
        print(f"error: entry must be 1-280 characters, got {len(entry)}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not str(out_dir).strip():
        print("error: output directory must not be empty", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes directly so output is byte-identical across runs/platforms.
    (out_dir / "entry.txt").write_bytes(entry.encode("utf-8") + b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
