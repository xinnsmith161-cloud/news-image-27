"""Entrypoint for the news-image-20261127 entry.

Copies the pre-rendered entry.png beside this file to the output
directory. Standard library only; no network access; deterministic:
the same bytes are written on every run.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")
