"""Emit Ghostty theme files for all four Tritium variants.

Run: python3 emitters/ghostty.py
Writes ghostty/tritium-{dark,black,light,white} (no file extension,
matching Ghostty's own bundled theme files).
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import ANSI, load_all, write

for variant, p in load_all().items():
    lines = [f"palette = {i}={p[name]}" for i, name in enumerate(ANSI)]
    lines += [
        f"background = {p['bg_0']}",
        f"foreground = {p['fg_0']}",
        f"cursor-color = {p['fg_0']}",
        f"cursor-text = {p['bg_0']}",
        f"selection-background = {p['bg_1']}",
        f"selection-foreground = {p['br_cyan']}",
    ]
    out = write(f"ghostty/tritium-{variant}", "\n".join(lines) + "\n")
    print(f"wrote {out}")
