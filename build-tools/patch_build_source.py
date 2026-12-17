#!/usr/bin/env python3
"""Apply a narrow, verified pre-build correction to the archived SOLARA source."""
from pathlib import Path
import sys

if len(sys.argv) != 2:
    raise SystemExit("Usage: patch_build_source.py <extracted-source-directory>")

root = Path(sys.argv[1]).resolve()
css = root / "src" / "style.css"
if not css.is_file():
    raise SystemExit(f"Expected stylesheet not found: {css}")

text = css.read_text(encoding="utf-8")
broken = "rgba(4,11,16,.42)}.topbar"
fixed = "rgba(4,11,16,.42))}.topbar"

if fixed in text:
    print("CSS gradient correction already present; no change needed.")
elif broken in text:
    css.write_text(text.replace(broken, fixed, 1), encoding="utf-8")
    print("Applied verified CSS gradient correction.")
else:
    raise SystemExit("Expected CSS fragment not found; refusing to make an unverified edit.")
