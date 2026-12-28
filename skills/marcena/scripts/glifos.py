#!/usr/bin/env python3
"""Tira o contorno das letras da fonte para o 3D. uso: glifos.py PASTA_PROJETO "caiu" [papel=Forte]"""
import json, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
p = Path(sys.argv[1]); papel = sys.argv[3] if len(sys.argv) > 3 else "Forte"
f = TTFont(p / json.loads((p / "marca.json").read_text())["fontes"][papel]); gs, cm, k = f.getGlyphSet(), f.getBestCmap(), 1000 / f["head"].unitsPerEm
from fontTools.pens.transformPen import TransformPen
out = {}
for c in dict.fromkeys(sys.argv[2].replace(" ", "")):
    g = gs[cm[ord(c)]]; a, b = SVGPathPen(gs), BoundsPen(gs)
    g.draw(TransformPen(a, (k, 0, 0, k, 0, 0))); g.draw(TransformPen(b, (k, 0, 0, k, 0, 0)))
    out[c] = dict(d=a.getCommands(), b=b.bounds, adv=g.width * k)
(p / "glifos.json").write_text(json.dumps(out)); (p / "palavra.txt").write_text(sys.argv[2]); print("glifos.json:", list(out))
