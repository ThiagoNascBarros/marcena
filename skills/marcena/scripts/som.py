"""Trilha e efeitos sintetizados em numpy, mais a mixagem com a voz. Nada é baixado: não há licença de música para resolver.

    from som import *
    A = tempos("tempos.json"); F = Filme(A["fim"], bpm=112, ancora=A["marca"], acordes=ACORDES["aberto"])
    F.fx(estrondo(), A["caiu"], 1.0); F.groove(A["marca"], A["fim"]-3); F.final(A["fim"]-3.5)
    F.mixa("voz.wav", A["voz_inicio"], "mix.wav", nome=[(A["marca"], A["marca"]+1.4)])
"""
import json, re, subprocess
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; _r = np.random.default_rng(7)
tempos = lambda f: json.load(open(f))
T = lambda d: np.arange(int(d * SR)) / SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
ruido = lambda d: _r.standard_normal(int(d * SR))
def filt(s, f, k="low", o=2): return sosfilt(butter(o, np.array(f) / (SR / 2), k, output="sos"), s)
rms = lambda s: np.sqrt((s ** 2).mean()) if len(s) else 0

# acordes em MIDI: baixo, depois as vozes. Mude o conjunto e o bpm para as marcas não soarem iguais
ACORDES = {
 "aberto":  [[47,59,62,66,69],[43,55,59,62,69],[50,57,62,66,69],[45,57,61,64,71]],  # Bm7 G D A: confiante
 "noturno": [[45,57,60,64,67],[41,53,57,60,64],[48,55,60,64,67],[43,55,59,62,69]],  # Am7 F C G: urbano
 "leve":    [[48,55,60,64,71],[45,57,60,64,67],[41,53,57,60,64],[43,55,60,62,67]],  # C Am F Gsus: simpático
 "tenso":   [[38,50,53,57,64],[34,53,58,62,65],[41,53,57,60,67],[36,52,55,60,64]],  # Dm Bb F C: épico
}
# ---- instrumentos
def sino(m, d=1.2, b=2.0):
    t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t + b*np.exp(-t*7)*np.sin(2*np.pi*f*3.01*t))*np.exp(-t*4.2) + .3*np.sin(4*np.pi*f*t)*np.exp(-t*7))*np.minimum(1, t/.002)
def marimba(m, d=.6):
    t = T(d); f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*8) + .35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26))*np.minimum(1, t/.0015)
def corda(m, d=.5):
    t = T(d); f = hz(m); return sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*(5+2.6*k)) for k in range(1, 9))*np.minimum(1, t/.002)*.6
def manto(ms, d, corte=900, a=.5, r=.6):
    t = T(d); s = np.zeros(len(t))
    for m in ms:
        for dt in (-.0018, .0015):
            ph = 2*np.pi*hz(m)*(1+dt)*t + _r.random()*6; s += sum(np.sin(k*ph)/k**1.25 for k in range(1, 8))
    return filt(s, corte)*np.minimum(1, t/a)*np.clip((d-t)/r, 0, 1)/len(ms)*.35
def baixo(m, d):
    t = T(d); f = hz(m); s = np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*8); return np.tanh(s*1.3)*np.minimum(1, t/.006)*np.clip((d-t)/.05, 0, 1)*np.exp(-t*1.2)
def bumbo(): t = T(.38); return np.sin(2*np.pi*(46*t+104/38*(1-np.exp(-38*t))))*np.exp(-t*9)+.25*filt(ruido(.38), 3500, "high")*np.exp(-t*260)
def palma():
    t = T(.28); e = sum(np.exp(-np.maximum(t-o, 0)*170)*(t >= o) for o in (0, .011, .022))*.5+np.exp(-t*24)*.7; return filt(ruido(.28), [900, 5200], "band")*e*.55
def chimbal(d=.03): t = T(.24); return filt(ruido(.24), 7800, "high")*np.exp(-t/d)*.3
# ---- efeitos. Em cada um, o comentário diz a que imagem ele pertence
def vento(d=.62, sobe=True, lo=350, hi=5200):          # troca de cena, objeto passando
    n = ruido(d); t = np.linspace(0, 1, len(n)); p = t if sobe else 1-t; s = np.zeros(len(n))
    for i in range(10): c = lo*(hi/lo)**(i/9); s += filt(n, [c*.8, min(c*1.25, 20000)], "band")*np.exp(-((p-i/9)/.13)**2)
    return s*np.sin(np.pi*t)**1.1*.9
def baque(m=38, g=1):                                    # bloco assentando, peça encaixando
    t = T(.35); f = hz(m); return (np.sin(2*np.pi*(f*t+f*.03*(1-np.exp(-30*t))))*np.exp(-t*13)+.5*filt(ruido(.35), 2200)*np.exp(-t*70))*g
def tique(f=2600): t = T(.03); return np.sin(2*np.pi*f*t)*np.exp(-t*220)          # lista girando, digitação, clique
def tapa(): t = T(.2); return filt(ruido(.2), [500, 6500], "band")*np.exp(-t*42)*1.1+np.sin(2*np.pi*170*t)*np.exp(-t*40)*.6   # fita, carta, adesivo
def subida(d): n = ruido(d); t = np.linspace(0, 1, len(n)); return filt(n, 2600, "high")*t**2.6*.5+np.sin(2*np.pi*np.cumsum(180+900*t**2)/SR)*t**3*.18  # expectativa antes da revelação
def estrondo(): t = T(1.8); return np.sin(2*np.pi*(34*t+10*(1-np.exp(-7*t))))*np.exp(-t*2.2)+.4*filt(ruido(1.8), 900)*np.exp(-t*7)   # impacto, revelação
def vibra(d=.46): t = T(d); return filt(np.sign(np.sin(2*np.pi*152*t))*.4+np.sin(2*np.pi*304*t)*.3, 900)*(.6+.4*np.sin(2*np.pi*26*t))*np.minimum(1, t/.01)*np.clip((d-t)/.02, 0, 1)   # celular tocando

class Filme:
    def __init__(s, dur, bpm=112, ancora=0, acordes=None):
        s.dur, s.N, s.B, s.anc, s.ac = dur, int(SR*dur), 60/bpm, ancora, acordes or ACORDES["aberto"]
        s.m = np.zeros((s.N+SR*4, 2)); s.e = np.zeros((s.N+SR*4, 2))
    def _p(s, b, x, t, g, pan):
        i = int(t*SR)
        if 0 <= i < s.N:
            x = x[:len(b)-i]; b[i:i+len(x), 0] += x*g*np.cos((pan+1)*np.pi/4)*1.414; b[i:i+len(x), 1] += x*g*np.sin((pan+1)*np.pi/4)*1.414
    def mus(s, x, t, g=1, pan=0): s._p(s.m, x, t, g, pan)
    def fx(s, x, t, g=1, pan=0): s._p(s.e, x, t, g, pan)
    def compasso(s, t): return s.ac[int(np.floor((t-s.anc)/(4*s.B)+1e-6)) % len(s.ac)]
    def tempos(s, a, b, passo=1.0):
        k = int(np.ceil((a-s.anc)/(s.B*passo)-1e-6))
        while s.anc+k*s.B*passo < b-1e-6: yield k, s.anc+k*s.B*passo; k += 1
    def clima(s, a, b, g=.55, corte=700): s.mus(manto(s.ac[0], b-a+.1, corte, .05, .12), a, g)
    def contido(s, a, b):          # problema: música manca, sem bateria cheia
        for k, t in s.tempos(a, b, .5):
            c = s.compasso(t); s.mus(corda(c[1+(k*2) % 4], .3), t, .17, .3*(-1)**k)
            if k % 4 == 0: s.mus(baixo(c[0]-12, s.B*1.4), t, .33)
            if k % 8 == 5: s.mus(chimbal(), t, .4)
    def cresce(s, a, b):           # do problema até a revelação em b
        for k, t in s.tempos(a, b-.06, .25):
            p = (t-a)/(b-a); s.mus(corda(s.compasso(t)[1+k % 4]+12*(p > .55), .28), t, .07+.13*p, .45*np.sin(k))
        for _, t in s.tempos(a, b-.5): s.mus(bumbo(), t, .24)
        d = min(1.5, b-a); s.mus(subida(d), b-d, .55)
    def groove(s, a, b):           # solução: bateria, baixo e acordes
        for k, t in s.tempos(a, b):
            s.mus(bumbo(), t, .72)
            if k % 2: s.mus(palma(), t, .42)
        for k, t in s.tempos(a, b, .5):
            s.mus(chimbal(.10 if k % 2 else .03), t, .42 if k % 2 else .25, .25); c = s.compasso(t)
            if (1, 0, 1, 1, 0, 1, 0, 1)[k % 8]: s.mus(baixo(c[0]-(12 if c[0] > 45 else 0), s.B*.46), t, .42)
        for k, t in s.tempos(a, b, .25):
            if (1, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0)[k % 16]: s.mus(corda(s.compasso(t)[2+(k//3) % 3]+12, .32), t, .12, .5*(-1)**k)
        for _, t in s.tempos(a-1e-6, b, 4): s.mus(manto(s.compasso(t)[1:], min(4*s.B+.3, b-t+.25), 1500, .03, .3), t, .4)
    def revela(s, t):              # a logo aparece. Grave baixo de propósito: é aqui que a voz diz o nome
        s.fx(estrondo(), t-.02, .38)
        for j, m in enumerate(s.ac[0][1:]): s.fx(sino(m+7, 2.2), t+j*.06, .08)
    def final(s, t):               # acorde que fica soando no cartão final
        s.fx(estrondo(), t, .6)
        for j, m in enumerate(sorted(s.ac[2])+[s.ac[2][-1]+12]): s.mus(sino(m, 3.4, 1.2), t+j*.03, .17, (-.5, .5)[j % 2])
        s.mus(manto(s.ac[2], max(.6, s.dur-t), 1600, .02, 1.4), t, .6)
    def troca(s, t, notas=3):      # som da transição assinatura
        s.fx(vento(.66), t-.34, .42)
        for i in range(notas): s.fx(baque(41+i*4, .45), t-.16+i*.075, .42, -.4+.4*i)
    def mixa(s, voz, inicio, saida, nome=(), lufs=-14):
        """nome = trechos (a, b) em que a voz fala o nome da empresa: música e efeitos abrem mais espaço ali."""
        ir = [ruido(1.3)*np.exp(-T(1.3)*5.5) for _ in "12"]; ir = [i/np.sqrt((i**2).sum()) for i in ir]
        rev = lambda b, w: (b+w*np.stack([fftconvolve(filt(b.mean(1), 250, "high"), i)[:len(b)] for i in ir], 1))[:s.N]
        mus, fx = rev(s.m, .16), rev(s.e, .14); vv = np.zeros(s.N); act = np.zeros((s.N, 1)); tt = np.arange(s.N)/SR
        if voz:
            b = subprocess.run(["ffmpeg", "-v", "error", "-i", voz, "-af", "highpass=f=70,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
            v = np.frombuffer(b, np.float32); o = int(inicio*SR); v = v[:s.N-o]; vv[o:o+len(v)] = v
            q = np.abs(vv); e = sosfilt(butter(2, 6/(SR/2), output="sos"), q); a = np.clip(e/(.12*np.percentile(q[q > 1e-3], 95)), 0, 1)
            act = np.clip(sosfilt(butter(1, 3/(SR/2), output="sos"), np.maximum(a, np.roll(a, -int(.05*SR)))), 0, 1)[:, None]
            vv *= .13/rms(vv[np.abs(e) > .02*e.max()])
        cheio = np.sqrt(np.convolve((mus**2).mean(1)[::480], np.ones(200)/200, "same")).max(); mus = mus*(.125/max(cheio, 1e-9))
        pico = max(np.abs(vv).max(), .3); fx = np.tanh(fx/max(np.abs(fx).max(), 1e-9)*2.3)/.98*.95*pico
        for a, b in nome:
            n = np.clip(np.minimum((tt-a+.05)/.12, (b-tt)/.25), 0, 1); mus = mus*(1-.55*n[:, None]); fx = fx*(1-.5*n[:, None]); vv = vv*(1+.22*n)
        mus *= 1-.68*act; fx *= 1-.45*act; mix = mus+fx+vv[:, None]; n = int(.5*SR); mix[-n:] *= (np.linspace(1, 0, n)**1.5)[:, None]
        db = lambda x, i: 20*np.log10(rms(x[int(i*SR):int((i+2)*SR)])+1e-6)
        print("trecho   voz    música  efeitos (dB; a voz deve ficar 5 dB ou mais acima da música)")
        for i in range(0, int(s.dur), 2): print(f"{i:3}-{i+2:<3}s {db(vv, i):6.1f} {db(mus, i):6.1f} {db(fx, i):6.1f}")
        tmp = saida+".pre.wav"; sf.write(tmp, mix, SR, subtype="FLOAT")
        med = lambda f: float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-i", f, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr)[-1])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={lufs-med(tmp):.2f}dB,aresample=192000,alimiter=limit=0.86:attack=3:release=60:level=false,aresample=48000", "-c:a", "pcm_s16le", saida], check=True)
        subprocess.run(["rm", tmp]); print(f"{saida}: {s.dur:.1f}s, {med(saida)} LUFS")
