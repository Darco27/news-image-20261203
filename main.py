"""Copy the entry image to the make.fun output directory.

Stdlib only: the grader image is plain Python 3.13, so no third-party
imports. The image itself (entry.png, actually JPEG bytes — the format is
told by its first bytes) lives in this repository next to this script.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT / "entry.png")
