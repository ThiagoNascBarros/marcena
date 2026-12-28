#!/usr/bin/env python3
"""Renderiza o filme em partes paralelas, junta sem recomprimir e põe o som.
uso: render.py PASTA saida.mp4 [--fps 60] [--partes 2] [--som mix.wav] [--de 0 --ate 5]"""
import argparse, base64, os, subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from comum import *
ap = argparse.ArgumentParser(); ap.add_argument("pasta"); ap.add_argument("saida")
ap.add_argument("--fps", type=int, default=60); ap.add_argument("--partes", type=int, default=min(4, os.cpu_count() or 2))
ap.add_argument("--som"); ap.add_argument("--de", type=float, default=0); ap.add_argument("--ate", type=float); ap.add_argument("--_bloco")
a = ap.parse_args(); F = a.fps

def bloco(q0, q1, out):
    marca = json.loads((Path(a.pasta) / "marca.json").read_text())
    with sync_playwright() as pw:
        b = navegador(pw); g, erros = abre(b, serve(a.pasta), marca); tmp = out + ".tmp.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(F), "-i", "-",
            "-vf", "scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "17", "-threads", "1", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-video_track_timescale", "60000", tmp], stdin=subprocess.PIPE)
        for i in range(q0, q1):
            ff.stdin.write(base64.b64decode(g.evaluate(f"shot({i / F},.95)").split(",")[1]))
            if erros: sys.exit(f"quadro {i}: {erros[0]}")
        ff.stdin.close(); assert ff.wait() == 0, "ffmpeg falhou"
        os.replace(tmp, out); b.close()

if a._bloco:
    q0, q1, out = a._bloco.split(","); bloco(int(q0), int(q1), out); sys.exit()
_, tempos = projeto_js(a.pasta)
ate = a.ate or tempos.get("fim") or sys.exit("Falta 'fim' em tempos.json (ou use --ate).")
n0, n1 = round(a.de * F), round(ate * F); passo = -(-(n1 - n0) // a.partes)
base = str(Path(a.saida).with_suffix("")); partes, ps = [], []
for k, q in enumerate(range(n0, n1, passo)):
    out = f"{base}.parte{k}.mp4"; partes.append(out)
    ps.append(subprocess.Popen([sys.executable, __file__, a.pasta, a.saida, "--fps", str(F), "--_bloco", f"{q},{min(q + passo, n1)},{out}"]))
if any([p.wait() for p in ps]): sys.exit("Uma parte falhou; veja o erro acima.")
lista = base + ".lista.txt"; Path(lista).write_text("".join(f"file '{os.path.abspath(p)}'\n" for p in partes))
som = ["-ss", str(a.de), "-i", a.som, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"] if a.som else []
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, *som, "-c:v", "copy", "-movflags", "+faststart", a.saida], check=True)
for p in partes + [lista]: os.remove(p)
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate:format=duration,size", "-of", "compact", a.saida], capture_output=True, text=True).stdout)
