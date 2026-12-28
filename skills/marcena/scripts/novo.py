#!/usr/bin/env python3
"""Cria a pasta de um filme novo a partir do modelo, já com as bibliotecas. uso: novo.py PASTA"""
import shutil, subprocess, sys
from pathlib import Path
aqui = Path(__file__).resolve().parent; p = Path(sys.argv[1])
if p.exists() and any(p.iterdir()): sys.exit(f"{p} já existe e não está vazia.")
shutil.copytree(aqui.parent / "assets" / "modelo", p, dirs_exist_ok=True)
subprocess.run(["npm", "i", "--silent", "--no-fund", "--no-audit", "three@0.147.0", "cannon-es@0.20.0", "@fontsource/sora@5", "@fontsource/jetbrains-mono@5"], cwd=p, check=True)
n = p / "node_modules"; (p / "lib").mkdir(exist_ok=True); (p / "fontes").mkdir(exist_ok=True)
shutil.copy(n / "three/build/three.min.js", p / "lib"); shutil.copy(n / "three/examples/js/loaders/SVGLoader.js", p / "lib")
for papel, peso in (("Titulo", 600), ("Forte", 800), ("Texto", 400)): shutil.copy(n / f"@fontsource/sora/files/sora-latin-{peso}-normal.woff2", p / f"fontes/{papel}.woff2")
shutil.copy(n / "@fontsource/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2", p / "fontes/Mono.woff2")
print(f"Pronto: {p}. Troque marca.json, roteiro.txt, marcos.json, cenas.js e trilha.py pelos da empresa.")
