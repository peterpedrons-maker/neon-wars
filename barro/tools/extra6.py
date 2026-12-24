#!/usr/bin/env python3
"""Camadas da descida: paredes e chão de sal, cristal, cogumelos, tijolo de sal da vila. Tudo por código. uso: extra6.py <int> [folha.png]  (depois de extra5.py)"""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree
from malha import paleta
OUT = sys.argv[1]; r = np.random.default_rng(606); S = 128; T = {}; y, x = np.mgrid[0:S, 0:S] / S
def nz(n, m=None): m = m or n; a = r.random((n, m)); a = np.pad(a, ((0, 1), (0, 1)), 'wrap'); return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((S + S // m, S + S // n), Image.BICUBIC), np.float32)[:S, :S] / 255
def oit(b, k=4): return sum(nz(b * 2 ** i) / 2 ** i for i in range(k)) / sum(1 / 2 ** i for i in range(k))
cor = lambda c, l: np.array(c, float)[None, None] * l[..., None]; lim = lambda v: np.clip(v, 0, 1); mix = lambda a, b, t: a * (1 - t[..., None]) + b * t[..., None]
def rel(h, f=1.): return (np.roll(h, 1, 0) - h) * f + (np.roll(h, 1, 1) - h) * f * .5 # luz de cima
def celas(n, sd): q = np.random.default_rng(sd); p = q.random((n, 2)); P9 = np.concatenate([p + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)]); d, i = cKDTree(P9).query(np.stack([x.ravel(), y.ravel()], 1), k=2); return (d[:, 1] - d[:, 0]).reshape(S, S), (i[:, 0] % n).reshape(S, S), (np.stack([x.ravel(), y.ravel()], 1) - P9[i[:, 0]]).reshape(S, S, 2), q
# parede de sal-gema: camadas onduladas brancas, rosadas e cinza, com marcas de picareta
o = oit(3, 3); f = oit(16, 3); b = (y * 4 + .55 * np.sin(x * 6.2832) * .5 + .8 * (o - .5)) % 1; ca = np.floor((y * 4 + .275 * np.sin(x * 6.2832) + .8 * (o - .5)) % 4); C = np.array([[.70, .68, .66], [.66, .54, .49], [.74, .74, .74], [.52, .50, .51]])[ca.astype(int)]
h = .5 * f + .5 * oit(6, 3)
for _ in range(120): # lascas diagonais
    u, v, a, l = r.random(), r.random(), r.uniform(.5, 1.0), r.uniform(.03, .09); dx, dy = (x - u + .5) % 1 - .5, (y - v + .5) % 1 - .5; s, t = dx * np.cos(a) + dy * np.sin(a), -dx * np.sin(a) + dy * np.cos(a); h = h - .38 * lim(1 - np.abs(t) / .011) * (np.abs(s) < l)
T['salparede'] = paleta(lim(C * (.80 + .35 * (f - .5) + 1.0 * rel(h))[..., None] * (1 - .45 * lim(1 - np.minimum(b, 1 - b) / .035))[..., None]), 40)
# chão de sal pisado: sujo no meio, cristais nos cantos, pedrinhas
g = oit(5, 4); h = oit(10, 4); su = lim((oit(3, 3) - .45) * 4); a = mix(cor([.62, .60, .58], .86 + .5 * (g - .5)), cor([.33, .29, .26], .9 + .6 * (h - .5)), su * .85) * (1 + 1.6 * rel(h))[..., None]
bd, ic, dv, q = celas(260, 8); k = (q.random(260)[ic] < .16) & (bd > .012); a = np.where(k[..., None], a * 0 + cor([.80, .80, .80], .75 + 5 * (dv[..., 0] + dv[..., 1])), a); T['salchao'] = paleta(lim(a), 36)
# cristal: facetas grandes e claras
bd, ic, dv, q = celas(26, 5); an = q.uniform(0, 6.28, 26); T['cristal'] = paleta(lim(cor([.72, .86, .92], .72 + 1.5 * (dv[..., 0] * np.cos(an[ic]) + dv[..., 1] * np.sin(an[ic])) + .3 * (q.random(26)[ic] - .5) + .25 * lim(1 - bd / .02)) + cor([.2, .1, .12], .4 * (oit(3) - .5))), 28)
# chapéu de cogumelo: v = do centro para a beirada (em volta = u)
bd, ic, dv, q = celas(34, 11); mk = q.random(34)[ic] < .62; m_ = lim((.040 + .03 * q.random(34)[ic] - np.hypot(dv[..., 0], dv[..., 1])) * 60) * mk; g = oit(4, 4); a = mix(cor([.42, .16, .13], .9 + .5 * (g - .5)), cor([.30, .10, .12], .9 + .3 * (f - .5)), lim(y * 1.3 - .3)); a = a * (1 + .35 * (np.sin(x * 6.2832 * 16 + 2 * g) > .8) * (y > .6))[..., None]; T['chapeuc'] = paleta(lim(mix(a, cor([.86, .80, .66], .86 + .5 * (f - .5)), m_)), 32)
# lamelas (por baixo) e caule
la = .5 + .5 * np.sin(x * 6.2832 * 20 + 1.2 * np.sin(y * 9)); T['lamela'] = paleta(lim(cor([.62, .78, .70], .42 + .62 * la ** 1.4 + .2 * (g - .5))), 24)
fi = nz(4, 40); T['caule'] = paleta(lim(cor([.72, .68, .56], .62 + .5 * fi + .25 * (oit(5) - .5)) * (1 - .4 * lim((y - .75) * 4) * oit(8))[..., None] * mix(np.ones((S, S, 3)), np.tile([.62, .86, .66], (S, S, 1)), lim((oit(4) - .5) * 5))), 28)
# tijolo de sal da vila: blocos grandes, junta escura, quinas gastas
bh = 4; fy = y * bh; li = np.floor(fy); fx = x * 2 + .5 * (li % 2); px, py = fx % 1, fy % 1; j = np.minimum(np.minimum(px, 1 - px) * 2, np.minimum(py, 1 - py)) + .05 * (oit(16, 2) - .5); idb = (li * 2 + np.floor(fx) % 2).astype(int) % 8; t = r.uniform(.84, 1.08, 8)[idb]; h = oit(8, 4); a = cor([.66, .63, .60], t * (.86 + .55 * (h - .5)) + 1.0 * rel(h)); a = mix(a, cor([.60, .47, .42], .8 + .4 * (h - .5)), (r.random(8)[idb] < .3) * .6); a = a * (1 + .25 * lim(1 - np.abs(j - .08) / .03) * (py < .3))[..., None]; T['tijsal'] = paleta(lim(mix(a, cor([.20, .19, .19], np.ones((S, S))), lim((.045 - j) * 60))), 36)
a = dict(np.load(OUT + '/tex.npz')); a.update({k: (v if v.dtype == np.uint8 else (v * 255).astype(np.uint8)) for k, v in T.items()}); np.savez(OUT + '/tex.npz', **a)
if len(sys.argv) > 2: Image.fromarray(np.concatenate([np.tile(v, (2, 2, 1)) for v in T.values()], 1)).resize((len(T) * 256 * 1, 256)).save(sys.argv[2])
print({k: v.shape for k, v in T.items()})
