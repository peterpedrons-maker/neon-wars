#!/usr/bin/env python3
"""Sons da bike a partir de gravações CC0 (OpenGameArt), sem síntese: cascalho, areia, pancadas, vento, metal, torcida.
Loops de rolagem = milhares de grãos curtos de passos em cascalho/areia sobrepostos. uso: python3 -I sons.py <pasta snd> <saida>"""
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, resample
I, O = sys.argv[1:3]; SR = 32000; r = np.random.default_rng(4)
def le(f):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{I}/{f}', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); assert len(a) > 200, f; return a / (np.abs(a).max() + 1e-9)
def filt(a, t, f): return sosfiltfilt(butter(3, f, t, fs=SR, output='sos'), a)
def tom(a, k): return resample(a, max(8, int(len(a) / k)))   # k<1 = mais grave e lento
def fade(a, i=.002, f=.05): a = a.copy(); n, m = int(i * SR), int(f * SR); a[:n] *= np.linspace(0, 1, n); a[-m:] *= np.linspace(1, 0, m) ** 1.5; return a
def mix(n, *L):
    s = np.zeros(int(n * SR))
    for t, a, g in L: i = int(t * SR); a = a[:max(0, len(s) - i)]; s[i:i + len(a)] += a * g
    return s
def grava(n, a, pico=.9, loop=False, k=56):
    a = np.tanh(a / (np.abs(a).max() + 1e-9) * 1.25) / np.tanh(1.25) * pico
    if loop: e = int(.15 * SR); a = np.concatenate([a[-e:], a, a[:e]])   # toca de .15 a .15+dur
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{k}k', f'{O}/{n}.mp3'], input=a.astype(np.float32).tobytes(), check=True); print(n, round(len(a) / SR, 2), 's rms', round(float(np.sqrt((a ** 2).mean())), 3))
def graos(fontes, dur, dens, tam, k=(.8, 1.2), pot=.0):
    """tapete contínuo: pedacinhos das gravações, sorteados onde há energia, em volta (loop sem emenda)"""
    N = int(dur * SR); s = np.zeros(N); E = []
    for a in fontes: b = 640; e = np.sqrt((a[:len(a) // b * b].reshape(-1, b) ** 2).mean(1)); E.append(np.flatnonzero(e > np.percentile(e, 62)) * b)
    for _ in range(int(dur * dens)):
        j = r.integers(len(fontes)); a = fontes[j]; q = r.uniform(*k); n = int(r.uniform(*tam) * SR); i = int(np.clip(E[j][r.integers(len(E[j]))] - n * q / 2, 0, max(0, len(a) - n * q - 2))); g = np.interp(np.arange(n) * q, np.arange(len(a) - i), a[i:]); g = g * np.hanning(n); m = np.sqrt((g ** 2).mean()); g = g / (m + 1e-4) * r.lognormal(0, .35 + pot); p = r.integers(N); s[(p + np.arange(n)) % N] += g
    return s / np.sqrt((s ** 2).mean())
casc, areia = le('grv/g.mp3'), le('are/s.mp3'); fo = [le('pas/x/leaves01.ogg'), le('pas/x/leaves02.ogg')]; pedr = [le(f'rpg/x/item_stone_0{i}.ogg') for i in (1, 2, 3, 4)] + [le(f'bfh/x/bfh1_rock_falling_0{i}.ogg') for i in (4, 7, 8)]; rol = le('lop/x/rolling.ogg'); pan = le('bfh/x/bfh1_hit_02.ogg')
ticks = lambda d, n, v: sum((lambda s, a, p, g: (s.__setitem__((p + np.arange(len(a))) % len(s), s[(p + np.arange(len(a))) % len(s)] + a * g), s)[1])(np.zeros(int(d * SR)), fade(filt(pedr[r.integers(len(pedr))], 'high', 900)[:int(.09 * SR)], .001, .04), r.integers(int(d * SR)), r.lognormal(0, .6)) for _ in range(int(n * d))) * v
gr = graos([rol, pan], 3, 26, (.12, .24), (.55, .8)); grava('rola_terra', filt(graos([areia, areia, *fo], 3, 95, (.04, .11), (.45, .75)), 'low', 2600) * .8 + filt(gr, 'low', 420) * .9 + ticks(3, 7, .35), .8, True)
grava('rola_casc', filt(graos([casc], 3, 80, (.03, .09), (.7, 1.05), .2), 'high', 160) + filt(gr, 'low', 300) * .5 + ticks(3, 16, .7), .8, True)
rasp = np.concatenate([le('scr/s1.ogg')[int(.35 * SR):int(.95 * SR)], le('scr/s2.ogg')[int(.4 * SR):int(1. * SR)]]); grava('derrapa', graos([casc, areia], 2.4, 190, (.02, .06), (.75, 1.15), .15) + filt(graos([rasp], 2.4, 40, (.10, .2), (.7, .9)), 'low', 1500) * .7 + ticks(2.4, 26, .7), .85, True)
v = le('ven/v1.ogg'); x = int(.8 * SR); v = v[:len(v) // 1]; c = v[:-x].copy(); w = np.linspace(0, 1, x); c[:x] = c[:x] * np.sqrt(w) + v[-x:] * np.sqrt(1 - w); grava('vento', c + filt(graos([v], len(c) / SR, 14, (.3, .6), (1.4, 2.2)), 'high', 700) * np.sqrt((c ** 2).mean()) * .5, .85, True)
cl = [filt(le('rpk/x/OGG/metalClick.ogg'), 'high', 1500), filt(le('rpk/x/OGG/metalLatch.ogg'), 'high', 1700)]; cl = [a[max(0, np.abs(a).argmax() - 40):][:int(.022 * SR)] for a in cl]; cl = [fade(a, .0006, .014) / np.abs(a).max() for a in cl]
for n, h in (('catraca_0', 16), ('catraca_1', 40), ('catraca_2', 96)):
    N = 2 * SR; s = np.zeros(N); q = 2 * h
    for i in range(q): a = cl[0] * (.8 + .4 * (i % 3 == 0)) * r.uniform(.75, 1) + (tom(cl[1], 1.2)[:len(cl[0])] * .35 if i % 2 else 0) * 1. if i % 2 == 0 else cl[0] * r.uniform(.55, .8); s[(int(i * N / q + r.normal(0, 14)) + np.arange(len(a))) % N] += a
    grava(n, s, .7, True, 64)
cor = [le(f'rpg/x/chain_0{i}.ogg') for i in (1, 2, 3)]; grava('corrente', filt(graos(cor, 2, 34, (.03, .08), (1.1, 1.5)), 'high', 900), .6, True)
H = lambda i: le(f'bfh/x/bfh1_hit_{i:02d}.ogg'); T = lambda i: le(f'thw/x/PCM/thwack-{i:02d}.wav'); g = lambda t, n: casc[int(t * SR):int((t + n) * SR)]; em = np.argsort([-np.sqrt((casc[i:i + 3200] ** 2).mean()) for i in range(0, len(casc) - 9600, 3200)])[:12] * .1
for k in range(3): grava(f'pouso_{k}', mix(.7, (0, filt(tom(H(2), .8 + .1 * k), 'low', 500), .8), (0, filt(tom(T([3, 5, 8][k]), .75), 'low', 700), .6), (.012, fade(g(em[k], .32), .002, .2), .75), (.05, fade(tom(cor[k], 1.1)[:int(.25 * SR)], .002, .12), .13)))
for k in range(2): grava(f'pousao_{k}', mix(1.1, (0, filt(tom(H(7), .6), 'low', 420), 1), (0, tom(T([5, 8][k]), .55), .8), (.01, fade(g(em[4 + k], .3), .002, .2), 1), (.03, fade(tom(pedr[4 + k], .8), .002, .1), .5), (.10, fade(g(em[7 + k], .3), .01, .25), .5), (.04, fade(tom(cor[k], .9), .002, .15), .22)))
M = lambda i: le(f'bfh/x/bfh1_metal_falling_0{i}.ogg')
for k in range(2): grava(f'queda_{k}', mix(2.2, (0, tom(H(7), .6), 1), (0, tom(T(8), .7), .7), (.02, tom(M(1 + k), .75), .5), (.10, fade(g(em[k], .3), .01, .2), .9), (.28, tom(H(2), .9), .8), (.30, tom(M(5 - k), .7), .32), (.34, fade(np.concatenate([g(em[2 + k], .3), g(em[6], .3), g(em[7], .3)]), .02, .6), .75), (.62, tom(H(6), .7), .4), (.80, tom(cor[k], .8), .25)))
w = le('who/w.wav'); e = np.convolve(w ** 2, np.ones(3200) / 3200, 'same'); pk = int(e.argmax()); wh = lambda a, b: w[max(0, pk - int(a * SR)):pk + int(b * SR)]; env = lambda a, s=1.6: a * np.hanning(len(a)) ** s
sw = [le(f'swi/x/swishes/swish-{i}.wav') for i in (4, 9, 7)]
for k in range(3): grava(f'passa_{k}', env(filt(tom(wh(.35, .35), 1.25 + .18 * k), 'high', 220)) + 0, .8)
grava('turbo', mix(1.3, (0, env(tom(wh(.6, .9), .85), .9), 1), (.02, env(tom(v[:int(1.2 * SR)], 1.5), .8), .7), (0, filt(tom(H(2), .6), 'low', 260), .55)))
grava('salto', mix(.5, (0, filt(tom(H(2), 1.2), 'low', 600), .5), (0, fade(g(em[9], .18), .001, .14), .5), (.03, env(tom(le('rpk/x/OGG/cloth2.ogg'), .9)), .6), (.02, env(tom(wh(.2, .2), 1.2)), .5)))
for k in range(2): grava(f'manobra_{k}', mix(.6, (0, env(tom(sw[k], .5), .8), .5), (0, env(tom(wh(.25, .25), 1. + .15 * k)), .8), (.06, tom(le(f'rpk/x/OGG/cloth{k + 3}.ogg'), 1), .5)))
grava('ooo', le('ooo/o.ogg'), .8); grava('raspa', fade(np.concatenate([rasp]), .01, .3)[:int(.7 * SR)], .8)
