"""Run every app-port emitter in this directory.

Run: python3 emitters/run_all.py
(after python3 tritium.py, since these read its tritium-<variant>.json output)
"""
import os
import runpy

here = os.path.dirname(os.path.abspath(__file__))
for name in ("ghostty", "lightline", "nvim"):
    print(f"== {name} ==")
    runpy.run_path(os.path.join(here, f"{name}.py"), run_name="__main__")
