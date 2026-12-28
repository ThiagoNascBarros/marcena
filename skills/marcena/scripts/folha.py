#!/usr/bin/env python3
"""Folha de quadros para olhar antes de renderizar.
uso: folha.py PASTA 0.5,1.2,3 saida.jpg [colunas] [largura]   ou   folha.py PASTA 0:12:0.8 saida.jpg"""
import base64, io, sys, time
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
from comum import *
pasta, ts, out = sys.argv[1:4]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6
w = int(sys.argv[5]) if len(sys.argv) > 5 else 330
if ":" in ts:
    a, b, p = map(float, ts.split(":")); ts = [round(a + i * p, 3) for i in range(int((b - a) / p) + 1)]
else: ts = [float(v) for v in ts.split(",")]
marca, _ = projeto_js(pasta)
h = w * marca.get("altura", 1920) // marca.get("largura", 1080)
with sync_playwright() as pw:
    b = navegador(pw); g, erros = abre(b, serve(pasta), marca)
    S = Image.new("RGB", (cols * (w + 6), -(-len(ts) // cols) * (h + 6)), "#888"); d = ImageDraw.Draw(S); lento = 0
    for i, t in enumerate(ts):
        s = time.time()
        im = Image.open(io.BytesIO(base64.b64decode(g.evaluate(f"shot({t})").split(",")[1]))).resize((w, h))
        lento = max(lento, time.time() - s if i else 0)
        x, y = i % cols * (w + 6), i // cols * (h + 6)
        S.paste(im, (x, y)); d.rectangle((x, y, x + 46, y + 14), fill="#000"); d.text((x + 3, y + 1), f"{t:g}s", fill="#fff")
    S.save(out, quality=88); b.close()
if erros: sys.exit("Erro ao desenhar: " + " | ".join(dict.fromkeys(erros)))
print(f"{out}: {len(ts)} quadros, o mais lento levou {lento:.2f}s")
