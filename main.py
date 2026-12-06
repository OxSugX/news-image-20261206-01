#!/usr/bin/env python3
"""news-image-20261206 entry: write the day's news image to the output dir.

The image (entry.png) is pre-rendered and ships in this repository; this
program only copies it to the output directory, using the Python standard
library only (hashlib, os, shutil, sys). No third-party imports, no network.

Paths come from the environment: MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR,
falling back to /input and /output when the variables are absent. The input
directory is read but unused: this entry ships its image in the repository,
so it reads no input files.

The program never chmods, removes, renames or recreates the output root
itself. It only creates the output directory when it does not exist yet
(and chmods it 0755 in that case, immediately after creating it), and it
chmods the output file 0644. The copy is byte-for-byte deterministic: the
same input bytes produce the same output bytes on every run, verified here
by SHA-256.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "4e0392b72b3e31bfef1a7bb55424b99dd714260b34fae5e8599e179a701b563d"


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # The entry ships its image in the repository; no input files are read.
    _ = input_dir

    if not os.path.isfile(SRC):
        print(
            "error: entry.png not found next to main.py: %s" % SRC,
            file=sys.stderr,
        )
        return 1

    created = False
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        created = True
    if created:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass

    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    try:
        os.chmod(dest, 0o644)
    except OSError:
        pass

    digest = hashlib.sha256()
    with open(dest, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    got = digest.hexdigest()
    if got != EXPECTED_SHA256:
        print(
            "sha256 mismatch: got %s, expected %s" % (got, EXPECTED_SHA256),
            file=sys.stderr,
        )
        return 1
    print("wrote %s sha256=%s" % (dest, got))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
