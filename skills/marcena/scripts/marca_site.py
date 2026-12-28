#!/usr/bin/env python3
"""Estuda o site da empresa: telas, cores, fontes, logos em vetor, textos e imagens.
uso: marca_site.py https://site.com PASTA_SAIDA [--idioma pt-BR]"""
import argparse, collections, io, json, re, sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
from comum import navegador
ap = argparse.ArgumentParser(); ap.add_argument("url"); ap.add_argument("saida"); ap.add_argument("--idioma", default="pt-BR"); a = ap.parse_args()
o = Path(a.saida); [(o / d).mkdir(parents=True, exist_ok=True) for d in ("fontes", "logos", "imagens")]
JS = """()=>{const cv=document.createElement('canvas').getContext('2d',{willReadFrequently:true}),hex=c=>{cv.clearRect(0,0,1,1);cv.fillStyle=c;cv.fillRect(0,0,1,1);const d=cv.getImageData(0,0,1,1).data;return d[3]<200?null:'#'+[0,1,2].map(i=>d[i].toString(16).padStart(2,'0')).join('')};
const fundo={},texto={},fontes={};for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e),r=e.getBoundingClientRect(),ar=Math.min(r.width*r.height,4e6);if(ar<=0)continue;const b=hex(c.backgroundColor);if(b)fundo[b]=(fundo[b]||0)+ar;const tx=[...e.childNodes].filter(n=>n.nodeType==3).map(n=>n.data.trim()).join('');if(tx){const k=hex(c.color);if(k)texto[k]=(texto[k]||0)+tx.length;const f=c.fontFamily.split(',')[0].replace(/"/g,'')+' | '+c.fontWeight;const v=fontes[f]=fontes[f]||{letras:0,maior:0};v.letras+=tx.length;v.maior=Math.max(v.maior,parseFloat(c.fontSize))}}
const top=(o,n)=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,n).map(v=>v[0]);
const svgs=[...document.querySelectorAll('svg')].map(s=>{const r=s.getBoundingClientRect();return{w:r.width,h:r.height,y:r.top+scrollY,marca:/logo|brand|marca/i.test((s.closest('[class],[aria-label],[id]')?.outerHTML||'').slice(0,400)),h_:s.outerHTML}}).filter(s=>s.w>16&&s.h_.length>200).sort((a,b)=>(b.marca-a.marca)||a.y-b.y).slice(0,12);
const mask=[...document.querySelectorAll('header *,nav *')].map(e=>getComputedStyle(e).maskImage||getComputedStyle(e).webkitMaskImage).filter(m=>m&&m!='none').slice(0,3);
return{fundos:top(fundo,14),textos:top(texto,8),fontes:Object.entries(fontes).sort((a,b)=>b[1].letras-a[1].letras).slice(0,8),svgs,mask,titulos:[...document.querySelectorAll('h1,h2,h3')].map(h=>h.innerText.trim()).filter(Boolean).slice(0,40),botoes:[...new Set([...document.querySelectorAll('a,button')].map(b=>b.innerText.trim()).filter(s=>s&&s.length<40))].slice(0,40),links:[...new Set([...document.querySelectorAll('a')].map(l=>l.href))].slice(0,80),meta:Object.fromEntries([...document.querySelectorAll('meta[content]')].map(m=>[m.name||m.getAttribute('property'),m.content]).filter(m=>/desc|title|theme|site_name/.test(m[0]||'')))}}"""
rec, telas = {}, []
with sync_playwright() as pw:
    b = navegador(pw); g = b.new_page(viewport={"width": 1280, "height": 800}, locale=a.idioma)
    def guarda(r):
        t = r.request.resource_type
        if t in ("font", "image") and r.ok and r.url.startswith("http"): rec[r.url] = (t, r)
    g.on("response", guarda)
    g.goto(a.url, wait_until="load", timeout=60000); g.wait_for_timeout(3500)
    for t in ("Recusar", "Rejeitar", "Decline", "Reject all", "Rejeitar tudo", "Somente necessários"):
        try: g.get_by_text(t, exact=True).first.click(timeout=600); break
        except Exception: pass
    for i in range(12):
        telas.append(Image.open(io.BytesIO(g.screenshot(type="jpeg", quality=85))).convert("RGB")); y = g.evaluate("scrollY")
        g.mouse.wheel(0, 720); g.wait_for_timeout(900)
        if i and g.evaluate("scrollY") == y: break
    info = g.evaluate(JS); (o / "textos.txt").write_text(g.inner_text("body"))
    for u, (t, r) in rec.items():
        try: corpo = r.body()
        except Exception: continue
        if t == "image" and len(corpo) < 4000: continue
        nome = re.sub(r"[^\w.-]+", "-", u.split("?")[0].rstrip("/").split("/")[-1])[-70:] or "arquivo"
        (o / ("fontes" if t == "font" else "imagens") / nome).write_bytes(corpo)
    b.close()
for i, s in enumerate(info.pop("svgs")): (o / "logos" / f"{i:02}{'-provavel-logo' if s['marca'] else ''}.svg").write_text(s["h_"])
C = 4; S = Image.new("RGB", (C * 486, -(-len(telas) // C) * 306), "#444")
for i, t in enumerate(telas): S.paste(t.resize((480, 300)), (i % C * 486, i // C * 306))
S.save(o / "telas.jpg", quality=85); (o / "relatorio.json").write_text(json.dumps(info, ensure_ascii=False, indent=1))
print(json.dumps({k: info[k] for k in ("fundos", "textos", "fontes", "titulos", "meta")}, ensure_ascii=False, indent=1)[:4000])
print("fontes:", [f.name for f in (o / "fontes").iterdir()], "\nlogos:", [f.name for f in (o / "logos").iterdir()], "\nimagens:", len(list((o / "imagens").iterdir())))
if info["mask"]: print("Há logo como máscara CSS no topo: veja 'mask' no relatorio.json.")
