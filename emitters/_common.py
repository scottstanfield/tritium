"""Shared helpers for the app-port emitters (ghostty, nvim, lightline).

Each emitter reads the generator's own output (tritium-<variant>.json) —
never tritium.py internals — so they stay consumers of the published
palette, same as any third-party port would be.
"""
import json
import os

VARIANTS = ("dark", "black", "light", "white")
ANSI = ["bg_1", "red", "green", "yellow", "blue", "magenta", "cyan", "dim_0",
        "bg_2", "br_red", "br_green", "br_yellow", "br_blue", "br_magenta",
        "br_cyan", "fg_1"]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(variant):
    with open(os.path.join(ROOT, f"tritium-{variant}.json")) as f:
        data = json.load(f)
    return {name: v["hex"] for name, v in data["palette"].items()}


def load_all():
    return {v: load(v) for v in VARIANTS}


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", newline="\n") as f:
        f.write(text)
    return full
