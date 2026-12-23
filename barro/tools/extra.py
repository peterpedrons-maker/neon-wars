#!/usr/bin/env python3
"""Camadas novas da segunda leva: metais, couro, linho, telhado, estante, vitral, janela, sino, papel. Tudo por código. uso: extra.py <int>  (depois de cartas.py e gente.py)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from malha import paleta, nivel
OUT = sys.argv[1]; r = np.random.default_rng(23); S = 128; T = {}
def nz(n, m=None): m = m or n; a = r.random((n, m)); a = np.pad(a, ((0, 1), (0, 1)), 'wrap'); return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((S + S // m, S + S // n), Image.BICUBIC), np.float32)[:S, :S] / 255
def oit(b, k=4): return sum(nz(b * 2 ** i) / 2 ** i for i in range(k)) / sum(1 / 2 ** i for i in range(k))
cor = lambda c, l: np.array(c, float)[None, None] * l[..., None]; y, x = np.mgrid[0:S, 0:S] / S
def relevo(h, f=1.): return (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * f + (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * f * .6
def des(f, k=4, fundo=(0, 0, 0)): im = Image.new('RGB', (S * k, S * k), fundo); f(ImageDraw.Draw(im), S * k); return np.asarray(im.resize((S, S), Image.LANCZOS), np.float32) / 255
g = oit(4); f = oit(24, 2); ris = nz(128, 6)
T['aco'] = paleta(cor([.60, .64, .68], .74 + .5 * (g - .5) + .26 * (ris - .5) - .5 * (nz(40) > .955)) + cor([.12, .02, -.05], np.clip((oit(6) - .56) * 5, 0, 1)), 40)
T['ouro'] = paleta(cor([.80, .60, .30], .80 + .8 * (g - .5) + .22 * (f - .5)) * (1 - .45 * np.clip((oit(9) - .55) * 6, 0, 1))[..., None], 36)
gr = nz(34); gr2 = nz(60); T['couro'] = paleta(cor([.47, .31, .20], .80 + .7 * (g - .5) + relevo(gr, .6) + relevo(gr2, .3) - .25 * (gr < .16)), 36)
te = .5 + .5 * np.sin(x * 2 * np.pi * 32) * np.sin(y * 2 * np.pi * 32); T['linho'] = paleta(cor([.62, .58, .50], .74 + .26 * te + .8 * (g - .5) + .2 * (f - .5)), 36)
T['osso'] = paleta(cor([.80, .74, .60], .84 + .5 * (g - .5) + .3 * (f - .5) - .5 * (np.abs(oit(5) - .5) < .008)), 32)
T['papel'] = paleta(cor([.78, .70, .54], .92 + .5 * (g - .5) + .12 * (f - .5) - .5 * (((y * 16) % 1 < .22) & (x > .12) & (x < .88) & (y > .10) & (y < .92) & (nz(26, 64) > .34))), 32)
# telhas de ardósia em fiadas
l = np.zeros((S, S)); c = np.zeros((S, S)); 
for j in range(8):
    for i in range(9):
        t = r.uniform(.72, 1.1); q = (y * 8 >= j) & (y * 8 < j + 1); u = (x * 8 + (j % 2) * .5) % 8; k = q & (u >= i) & (u < i + 1); fy = y * 8 - j; fx = u - i; l[k] = (t * (1.05 - .35 * (1 - fy)) - .5 * (fy > .90 + .1 * np.abs(fx - .5)) - .35 * (np.abs(fx - .5) > .46))[k]
T['telha'] = paleta(cor([.34, .40, .46], np.clip(l + .5 * (g - .5) + .25 * (f - .5), 0, 2)) * (1 - np.clip((oit(5) - .55) * 5, 0, .6))[..., None] + cor([.10, .16, .08], np.clip((oit(7) - .55) * 4, 0, .8)), 44)
# estante de livros: 4 prateleiras
def est(d, N):
    d.rectangle([0, 0, N, N], fill=(26, 18, 12))
    for j in range(4):
        y0 = N * j / 4; X = N * .02; d.rectangle([0, y0 + N * .225, N, y0 + N * .25], fill=(92, 62, 38)); d.rectangle([0, y0 + N * .225, N, y0 + N * .230], fill=(140, 100, 64))
        while X < N * .95:
            w = N * r.uniform(.022, .055); h = N * r.uniform(.13, .20); q = [(96, 44, 34), (52, 70, 62), (110, 86, 48), (58, 50, 74), (82, 66, 52), (40, 58, 78)][r.integers(6)]; e = r.uniform(.6, 1.15); q = tuple(int(v * e) for v in q)
            if r.random() < .10: X += w * 2.4; continue
            d.rectangle([X, y0 + N * .225 - h, X + w, y0 + N * .225], fill=q); d.line([X + 3, y0 + N * .225 - h, X + 3, y0 + N * .225], fill=tuple(min(255, int(v * 1.7)) for v in q), width=4)
            for t in (.2, .75): d.rectangle([X, y0 + N * .225 - h * t - 5, X + w, y0 + N * .225 - h * t], fill=(176, 142, 78) if r.random() < .6 else tuple(int(v * .6) for v in q))
            X += w + 3
    d.rectangle([0, 0, N * .02, N], fill=(92, 62, 38)); d.rectangle([N * .98, 0, N, N], fill=(70, 46, 28))
T['estante'] = paleta(np.clip(des(est, 6) * (.8 + .5 * g)[..., None], 0, 1), 56)
# janela apagada, com caixilho e veneziana; e vitral da capela
def jan(d, N):
    d.rectangle([0, 0, N, N], fill=(58, 60, 58)); d.rounded_rectangle([N * .16, N * .05, N * .84, N * .97], 60, fill=(26, 32, 36))
    for i in range(3):
        for j in range(5): a = N * (.20 + .205 * i); b = N * (.10 + .172 * j); c = r.uniform(.5, 1.3); d.rectangle([a, b, a + N * .185, b + N * .15], fill=(int(40 * c), int(62 * c), int(74 * c))); d.line([a + 8, b + N * .14, a + N * .1, b + 8], fill=(int(70 * c), int(98 * c), int(110 * c)), width=6)
    d.rectangle([N * .10, N * .955, N * .90, N], fill=(112, 112, 102)); d.rectangle([N * .10, N * .955, N * .90, N * .967], fill=(160, 160, 146))
T['janela'] = paleta(np.clip(des(jan) * (.8 + .45 * g)[..., None], 0, 1), 40)
def vit(d, N):
    d.rectangle([0, 0, N, N], fill=(14, 14, 16)); P = [(40, 120, 150), (30, 84, 130), (180, 140, 60), (150, 60, 44), (60, 140, 110), (200, 180, 120)]
    for j in range(9):
        for i in range(6):
            a, b = N * i / 6, N * j / 9; q = P[int(r.integers(6))] if (i in (0, 5) or j in (0, 8)) else P[int(r.integers(2))]; e = r.uniform(.6, 1.2); d.polygon([(a + 8, b + 8), (a + N / 6 - 8, b + 8), (a + N / 6 - 8, b + N / 9 - 8), (a + 8, b + N / 9 - 8)], fill=tuple(int(min(255, v * e)) for v in q))
    c = N / 2; d.ellipse([c - N * .20, N * .16, c + N * .20, N * .56], fill=(14, 14, 16)); d.ellipse([c - N * .18, N * .18, c + N * .18, N * .54], fill=(214, 184, 96)); d.polygon([(c - N * .06, N * .28), (c + N * .06, N * .28), (c + N * .12, N * .46), (c - N * .12, N * .46)], fill=(120, 70, 36)); d.ellipse([c - N * .03, N * .45, c + N * .03, N * .50], fill=(90, 50, 30))
    d.polygon([(c - N * .15, N * .92), (c, N * .58), (c + N * .15, N * .92)], fill=(228, 222, 200)); d.line([(c, N * .6), (c, N * .92)], fill=(14, 14, 16), width=12)
T['vitral'] = paleta(np.clip(des(vit) * (.85 + .3 * g)[..., None], 0, 1), 56)
# bronze de sino: faixas em relevo e escorrido verde
h = np.zeros((S, S)); 
for a, w in ((.10, .02), (.16, .01), (.42, .015), (.78, .02), (.84, .01), (.90, .03)): h += (np.abs(y - a) < w) * 1.
h += (np.abs(y - .60) < .10) * (np.abs(((x * 8) % 1) - .5) < .10) * .8; h += (np.abs(y - .28) < .07) * (np.hypot(((x * 6) % 1 - .5) / 6, y - .28) < .055) * .8; h = np.asarray(Image.fromarray((np.clip(h, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)), np.float32) / 255
ve = np.clip((nz(3, 40) * .6 + nz(8) * .4 - .50) * 5, 0, 1) * (.35 + .65 * y); T['sino'] = paleta(cor([.52, .39, .22], .84 + .6 * (g - .5) + .2 * (f - .5) + relevo(h, .55)) * (1 - ve)[..., None] + cor([.30, .52, .46], (.8 + .5 * (f - .5)) + relevo(h, .4)) * ve[..., None], 48)
# placas de armadura com rebites
q = (y * 5) % 1; b = .86 + .25 * q - .7 * (q > .93) + .25 * (q < .08); rb = np.hypot(((x * 10) % 1 - .5), (q - .2) * 2) < .17; T['placa'] = paleta(np.clip(cor([.42, .50, .50], b + .5 * (g - .5) + .3 * (f - .5) + .5 * rb) * (1 - .5 * np.clip((oit(6) - .52) * 5, 0, 1))[..., None] + cor([.30, .19, .10], .8 * np.clip((oit(6) - .55) * 5, 0, 1)), 0, 1), 44)
T['azul'] = paleta(np.clip(cor([.20, .34, .44], .8 + .3 * (g - .5) + .4 * (nz(4, 64) - .5) - .6 * ((x * 5) % 1 < .05)) + cor([.30, .25, .18], .8 * (nz(20, 30) > .70)), 0, 1), 40)
mn = nz(9); mm = nz(18); T['moreia'] = paleta(np.clip(cor([.26, .34, .26], .8 + .5 * (g - .5) + .25 * (f - .5)) + cor([.42, .36, .14], np.clip((mn - .60) * 9, 0, 1) * (mm > .30)) - .16 * (np.abs(oit(8) - .5) < .012)[..., None] + cor([.16, .20, .16], np.clip(1 - np.abs(y - .5) * 5, 0, 1)), 0, 1), 44)
a = dict(np.load(OUT + '/tex.npz')); a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(T), 'novas,', len(a), 'camadas')
if len(sys.argv) > 2: Image.fromarray(np.concatenate([np.concatenate((list(T.values()) + [np.zeros((S, S, 3), np.uint8)] * 7)[i:i + 7], 1) for i in range(0, 14, 7)])).resize((S * 14, S * 4), 0).save(sys.argv[2])
