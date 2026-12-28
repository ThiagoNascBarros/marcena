#!/usr/bin/env python3
"""Prepara a fonte da empresa: corta pesos fixos de uma fonte variável, ou só converte uma fixa.
uso: fontes.py fonte.woff2 PASTA_PROJETO Titulo=620 Forte=780 Texto=500 [--opsz 96]
Cada papel vira fontes/PAPEL.ttf e entra em marca.json. Sem os papéis, só lista os eixos."""
import json, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
args = sys.argv[1:]; opsz = None
if "--opsz" in args: i = args.index("--opsz"); opsz = float(args[i + 1]); del args[i:i + 2]
src = args[0]; f = TTFont(src); eixos = {x.axisTag: (x.minValue, x.maxValue) for x in f["fvar"].axes} if "fvar" in f else {}
faltam = [c for c in "áàãâçéêíóõôúÁÃÇÉÍÓÕÚ@?!" if ord(c) not in f.getBestCmap()]
print("eixos:", eixos or "fonte fixa", "| acentos que faltam:", faltam or "nenhum")
if len(args) > 2:
    p = Path(args[1]); (p / "fontes").mkdir(exist_ok=True); m = json.loads((p / "marca.json").read_text())
    for par in args[2:]:
        papel, peso = par.split("="); g = TTFont(src)
        if eixos:
            fixa = {t: g_ for t, g_ in ((x.axisTag, x.defaultValue) for x in g["fvar"].axes)}
            if "wght" in fixa: fixa["wght"] = max(eixos["wght"][0], min(eixos["wght"][1], float(peso)))
            if "opsz" in fixa: fixa["opsz"] = max(eixos["opsz"][0], min(eixos["opsz"][1], opsz or (16 if papel == "Texto" else 96)))
            g = instancer.instantiateVariableFont(g, fixa)
        g.flavor = None; g.save(p / "fontes" / f"{papel}.ttf"); m.setdefault("fontes", {})[papel] = f"fontes/{papel}.ttf"
    (p / "marca.json").write_text(json.dumps(m, ensure_ascii=False, indent=1)); print("ok:", m["fontes"])
