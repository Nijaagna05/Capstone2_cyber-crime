#!/usr/bin/env python3
"""Calculate SHA-256 for a file; optionally compare against an expected digest."""
import argparse
import hashlib
from pathlib import Path

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expected", help="Expected SHA-256 hex digest")
    args = parser.parse_args()
    if not args.file.is_file():
        parser.error(f"Not a file: {args.file}")
    actual = sha256(args.file)
    print(f"File:   {args.file}")
    print(f"SHA256: {actual}")
    if args.expected:
        ok = actual.lower() == args.expected.lower()
        print("Result: " + ("MATCH" if ok else "MISMATCH"))
        raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()
