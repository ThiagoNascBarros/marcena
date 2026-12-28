#!/usr/bin/env python3
"""Casa os marcos das cenas com as palavras faladas e grava tempos.json.
uso: tempos.py PASTA voz.json
marcos.json: {"voz_inicio":0.35, "sobra":3.3, "marcos":[["caiu","caiu"],["dom2","domingo"],["tela",{"palavra":"ai","ajuste":0.3}],["extra",12.5]]}
Escreva os marcos na ordem da fala: cada um procura a próxima ocorrência depois do anterior. Números saem como a transcrição escreveu ("18")."""
import json, re, sys, unicodedata
from pathlib import Path
n = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
p = Path(sys.argv[1]); ws = json.loads(Path(sys.argv[2]).read_text()); M = json.loads((p / "marcos.json").read_text()); o = M.get("voz_inicio", .35)
A, i, faltam = {"voz_inicio": o}, 0, []
for nome, v in M["marcos"]:
    if isinstance(v, (int, float)): A[nome] = v; continue
    v = {"palavra": v} if isinstance(v, str) else v; alvo = n(v["palavra"])
    k = next((j for j in range(i, len(ws)) if n(ws[j][0]) == alvo), None)
    if k is None: faltam.append((nome, v["palavra"])); continue
    A[nome] = round(ws[k][1] + o + v.get("ajuste", 0), 3); i = k + 1
if faltam: sys.exit(f"Não achei na fala, a partir do marco anterior: {faltam}. Veja como a transcrição escreveu em {sys.argv[2]}.")
A["voz_fim"] = round(ws[-1][2] + o, 3); A["fim"] = round(A["voz_fim"] + M.get("sobra", 3.3), 2)
(p / "tempos.json").write_text(json.dumps(A, indent=1)); print(json.dumps(A))
