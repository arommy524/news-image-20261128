"""Entry program for news-image-20261128.

Copies the pre-rendered front page (entry.png) to the output directory.
Standard library only; no network, no third-party imports. Deterministic:
both grading runs write the same bytes.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "out"
    # An empty-string output dir would write beside the repo; fall back to out.
    if not out_dir.strip():
        out_dir = "out"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
