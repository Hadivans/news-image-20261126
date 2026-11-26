"""Write the 26 November 2026 front page to the output directory.

The entry image is held in this repository as entry.png. This program
copies it, byte for byte, to <output>/entry.png, where <output> is the
directory named by the MAKEFUN_OUTPUT_DIR environment variable, or
"output" when that variable is not set. The copy is exact: the file
is never re-encoded, so repeated runs produce identical bytes. It
uses only the standard library, reads no network, and writes the
same bytes on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(os.getcwd(), out_dir)
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    print("wrote " + target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
