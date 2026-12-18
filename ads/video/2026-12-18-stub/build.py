#!/usr/bin/env python3
"""src/template.html + src/clips.txt(찢긴 가장자리 clip-path) → index.html (9:16)."""
import pathlib
R = pathlib.Path(__file__).resolve().parent
top, stub, cp = (R / "src/clips.txt").read_text().split("\n")[:3]
t = (R / "src/template.html").read_text().replace("{{CLIP_TOP}}", top).replace("{{CLIP_STUB}}", stub).replace("{{CLIP_CP}}", cp)
(R / "index.html").write_text(t); print("index.html", len(t))
