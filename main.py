#!/usr/bin/env python3
"""Copy the entry image to the output directory named by the environment.

The picture sits beside this script as entry.png. Nothing else happens.
"""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
TARGET = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
TARGET.mkdir(parents=True, exist_ok=True)
TARGET.joinpath("entry.png").write_bytes((BASE / "entry.png").read_bytes())
print("copied entry.png to", TARGET)
