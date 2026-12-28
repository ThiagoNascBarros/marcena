"""Peças que folha.py e render.py dividem: projeto.js, servidor local e navegador."""
import json, os, shutil, sys, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

def projeto_js(pasta):
    p = Path(pasta)
    marca = json.loads((p / "marca.json").read_text())
    t = p / "tempos.json"
    tempos = json.loads(t.read_text()) if t.exists() else {}
    falta = [f for f in marca.get("fontes", {}).values() if not (p / f).exists()]
    if falta: sys.exit(f"Fonte não encontrada: {falta}. Rode fontes.py ou corrija marca.json.")
    (p / "projeto.js").write_text("const MARCA=" + json.dumps(marca, ensure_ascii=False) + ";\nconst A=" + json.dumps(tempos) + ";\n")
    return marca, tempos

class _Quieto(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve(pasta):
    s = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(_Quieto, directory=str(pasta)))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{s.server_port}/index.html"

def navegador(pw):
    exe = next((e for e in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if e), None)
    args = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
    return pw.chromium.launch(executable_path=exe, args=args) if exe else pw.chromium.launch(args=args)

def abre(b, url, marca):
    g = b.new_page(viewport={"width": 1080, "height": 1920})
    erros = []
    g.on("pageerror", lambda e: erros.append(str(e)[:500]))
    g.goto(url)
    try: g.wait_for_function("window.pronto!==undefined", timeout=15000)
    except Exception: sys.exit("A página não carregou: " + " | ".join(erros))
    g.evaluate("window.pronto")
    if erros: sys.exit("Erro na página: " + " | ".join(erros))
    return g, erros
