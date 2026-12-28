#!/usr/bin/env python3
"""Transcreve com o tempo de cada palavra e compara com o roteiro. Serve para as tomadas e para a mixagem final.
uso: palavras.py roteiro.txt a.wav [b.wav ...]   (grava a.json ao lado de cada áudio)"""
import difflib, json, re, subprocess, sys, unicodedata
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel
n = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
alvo = [w for w in map(n, Path(sys.argv[1]).read_text().split()) if w]
m = WhisperModel("small", device="cpu", compute_type="int8")
for f in sys.argv[2:]:
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(b, np.float32); ws = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in m.transcribe(x, language="pt", word_timestamps=True)[0] for w in s.words]
    Path(f).with_suffix(".json").write_text(json.dumps(ws, ensure_ascii=False))
    ouv = [n(w[0]) for w in ws]; sm = difflib.SequenceMatcher(None, alvo, ouv, autojunk=False)
    print(f"\n{f}  {len(x) / 16000:.1f}s  igual ao roteiro: {sm.ratio():.0%}")
    print("  diferenças:", [(" ".join(alvo[a:b]), "->", " ".join(ouv[c:d])) for t, a, b, c, d in sm.get_opcodes() if t != "equal"] or "nenhuma")
    print("  " + " ".join(f"{w}@{a}" for w, a, _ in ws))
