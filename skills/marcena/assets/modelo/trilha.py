#!/usr/bin/env python3
"""Som do filme. uso, dentro da pasta do projeto: python3 trilha.py voz.wav   (som.py vem da skill; ajuste PYTHONPATH)"""
import sys
from som import *
A = tempos("tempos.json"); F = Filme(A["fim"], bpm=108, ancora=A["marca"], acordes=ACORDES["leve"])
F.clima(0, A["ninguem"])
for k in ("terca", "quarta"): F.fx(tique(2300), A[k], .35)
F.fx(vento(.9, False), A["parada"]-.6, .3); F.fx(baque(36), A["parada"]+.1, .7)
F.troca(A["ninguem"]-.1); F.contido(A["ninguem"], A["marca"]-1); F.cresce(A["marca"]-1.2, A["marca"])
F.revela(A["marca"]); F.groove(A["marca"], A["cena"]+.3); F.troca(A["marca"]-.2)
for i, k in enumerate(("cor", "letra", "logo")): F.fx(baque(40+i*3), A[k]+.05, .7); F.fx(sino(72+i*4, .9), A[k], .15)
F.fx(baque(33), A["encaixa"]+.35, 1.1); F.fx(tapa(), A["encaixa"]+.35, .4)
F.fx(vento(.8), A["marca2"]-.6, .45); F.final(A["cena"]+.35)
F.mixa(sys.argv[1] if len(sys.argv) > 1 else None, A["voz_inicio"], "mix.wav", nome=[(A["marca"], A["marca"]+.8), (A["marca2"], A["marca2"]+.8)])
