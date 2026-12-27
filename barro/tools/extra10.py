#!/usr/bin/env python3
"""Texturas das Termas do Rei: azulejo de estrelas, estuque molhado, mármore, mosaico do chão, chapa de caldeira, toalha. uso: extra10.py <int> [folha.png]   (junta em tex.npz)"""
import sys, numpy as np; from PIL import Image, ImageDraw
from scipy.ndimage import zoom, gaussian_filter
INT = sys.argv[1]; T = dict(np.load(INT + '/tex.npz')); N = 128; Y, X = np.mgrid[0:N, 0:N]; Q = 4 # desenha 4x maior e reduz
def nz(n, s): a = np.random.default_rng(s).random((n, n)); return zoom(np.pad(a, ((0, 1), (0, 1)), 'wrap'), N / n, order=3)[:N, :N]
def pal(a, k=34): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).quantize(k, method=0, dither=0).convert('RGB'))
mis = lambda a, b, k: a * (1 - k[..., None]) + np.array(b, float) * k[..., None]; lim = lambda x, a=0., b=1.: np.clip(x, a, b); red = lambda im: np.asarray(im.resize((N, N), Image.BOX)).astype(float)
su = nz(5, 41) * .6 + nz(12, 42) * .4; esco = lim(np.repeat(nz(26, 43)[:1], N, 0) * 2.3 - 1.3) * lim(1.15 - Y / 110)
def estrela(D, x, y, r, cor, n=8, k=.62, a0=0): D.polygon([(x + (r if i % 2 == 0 else r * k) * np.cos(a0 + i * np.pi / n), y + (r if i % 2 == 0 else r * k) * np.sin(a0 + i * np.pi / n)) for i in range(2 * n)], fill=cor)
# azulejo: estrelas de oito pontas num campo azul, rejunte claro, algumas peças caídas
im = Image.new('RGB', (N * Q, N * Q), (196, 186, 158)); D = ImageDraw.Draw(im); L = 32 * Q; r_ = np.random.default_rng(4)
for i in range(-1, 5):
    for j in range(-1, 5):
        x, y = i * L, j * L; e = r_.uniform(.88, 1.1) if 0 <= i < 4 and 0 <= j < 4 else 1.; az = tuple(int(c * e) for c in ((24, 84, 110) if (i + j) % 2 == 0 else (30, 116, 118)))
        D.polygon([(x + L / 2, y - L * .02), (x + L * 1.02, y + L / 2), (x + L / 2, y + L * 1.02), (x - L * .02, y + L / 2)], fill=az)
for i in range(-1, 6):
    for j in range(-1, 6): x, y = i * L, j * L; estrela(D, x, y, L * .47, (196, 186, 158)); estrela(D, x, y, L * .43, (222, 208, 172)); estrela(D, x, y, L * .25, (176, 112, 42)); D.ellipse((x - L * .10, y - L * .10, x + L * .10, y + L * .10), fill=(28, 72, 96)); x, y = x + L / 2, y + L / 2; estrela(D, x, y, L * .26, (228, 216, 182), 4, .45); estrela(D, x, y, L * .13, (150, 52, 36), 4, .55)
a = red(im); a *= (.90 + .2 * nz(4, 44))[..., None]; a[(Y % 32) == 0] *= .80; a[(X % 32) == 0] *= .84; a = mis(a, (112, 120, 96), lim(su * 1.5 - .72) * .55); a = mis(a, (206, 200, 178), esco * .45); ca = np.random.default_rng(9).random((8, 8))[Y // 16, X // 16] < .045; a[ca] = np.array([128, 108, 82]) * (.75 + .5 * nz(30, 45))[ca][:, None]; T['termazul'] = pal(a, 44)
# estuque quente, manchado de vapor, com uma faixa de letras gastas
a = np.ones((N, N, 3)) * (186, 142, 98) * (.80 + .34 * nz(6, 46) * .7 + .10 * nz(40, 47))[..., None]; a = mis(a, (108, 74, 52), lim(su * 1.8 - .85) * .8); a = mis(a, (86, 92, 72), lim(nz(5, 48) * 2.4 - 1.5) * .6); a = mis(a, (222, 196, 156), esco * .5); q = nz(20, 49); a[np.abs(q - .52) < .012] *= .62; T['estuque'] = pal(a)
# mármore molhado: placas grandes, veios, brilho d'água
v = np.abs(np.sin((X * .8 + Y * .5) / N * 6.2832 + nz(5, 50) * 7 + nz(13, 51) * 2.2)); a = np.ones((N, N, 3)) * (196, 180, 164) * (.86 + .22 * nz(4, 52))[..., None]; a = mis(a, (120, 92, 88), lim(1 - v * 5) * .75); a = mis(a, (232, 222, 208), lim(nz(9, 53) * 2.4 - 1.5) * .7); a[(X % 64 == 0) | (Y % 64 == 0)] = (92, 78, 68); a[(X % 64 == 1) | (Y % 64 == 1)] *= 1.12; a = mis(a, (104, 116, 98), lim(su * 1.7 - .95) * .5); T['marmore'] = pal(a)
# chão: escamas de pedrinhas em onda
im = Image.new('RGB', (N * Q, N * Q), (66, 58, 50)); D = ImageDraw.Draw(im); R = 16 * Q; r_ = np.random.default_rng(6)
for j in range(9, -2, -1):
    for i in range(-1, 6):
        x, y = i * 2 * R + (j % 2) * R, j * R
        for k, (c, rr) in enumerate((((206, 192, 160), 1.0), ((44, 96, 112), .80), ((206, 192, 160), .58), ((172, 104, 48), .40), ((60, 122, 122), .22))): D.ellipse((x - R * rr, y - R * rr, x + R * rr, y + R * rr), fill=c)
a = red(im); te = (X % 4 == 0) | (Y % 4 == 0); a[te] *= .74; a *= (.82 + .36 * np.random.default_rng(8).random((32, 32))[Y // 4, X // 4])[..., None]; a = mis(a, (72, 66, 54), lim(su * 1.8 - .9) * .7); T['termchao'] = pal(a, 40)
# chapa de caldeira: bronze escuro, rebites, zinabre escorrido, ferrugem quente
a = np.ones((N, N, 3)) * (128, 78, 40) * (.74 + .5 * nz(7, 54) * .7)[..., None]; a = mis(a, (54, 34, 24), lim(nz(5, 55) * 2 - 1) * .8); a = mis(a, (70, 128, 104), lim(np.repeat(nz(18, 56)[:1], N, 0) * 2 - 1.1) * lim(nz(6, 57) * 2 - .6) * .85); a[(X % 64 < 2) | (Y % 64 < 2)] *= .42; a[(X % 64 == 2) | (Y % 64 == 2)] *= 1.35
for i in range(0, N, 8):
    for c in (0, 64):
        for (x, y) in ((i + 4, c + 6), (c + 6, i + 4)): d = np.hypot((X - x + 64) % N - 64, (Y - y + 64) % N - 64); a[d < 2.3] = np.array([176, 116, 62]); k = (d < 2.3) & (Y > y); a[k] *= .55
T['caldeira'] = pal(a)
# toalha: linho grosso com listras tingidas
a = np.ones((N, N, 3)) * (208, 198, 176); f = Y % 64
for y0, y1, c in ((6, 12, (150, 42, 34)), (15, 17, (30, 82, 102)), (20, 26, (150, 42, 34)), (38, 40, (176, 122, 52))): a[(f >= y0) & (f < y1)] = c
a *= (.80 + .16 * ((X + Y) % 2) + .12 * nz(30, 58))[..., None]; a *= (.84 + .26 * (.5 + .5 * np.sin(X / N * 6.2832 * 5 + nz(4, 59) * 2)))[..., None]; a = mis(a, (120, 104, 78), lim(su * 1.6 - .9) * .6); T['toalha'] = pal(a)
# carvão: pedras pretas com brasa nas frestas
gr = nz(14, 60) + .35 * nz(30, 61); b_ = lim(1 - np.abs(nz(9, 62) - .5) * 9); a = np.ones((N, N, 3)) * (44, 38, 40) * (.55 + .8 * gr)[..., None]; a = mis(a, (232, 92, 24), b_ * lim(nz(4, 63) * 2 - .7)); T['carvao'] = pal(a)
# queda d'água: fios verticais claros com vãos (canal de transparência)
f_ = np.repeat(nz(22, 70)[:1], N, 0) * .55 + np.repeat(nz(48, 71)[:1], N, 0) * .45; q = nz(9, 72); on = np.stack([np.roll(f_[:, x], 0) for x in range(N)], 1); b_ = lim((on - .30) * 2.6 + (zoom(np.pad(np.random.default_rng(73).random((5, 26)), ((0, 1), (0, 1)), 'wrap'), (N / 5, N / 26), order=3)[:N, :N] - .5) * 1.1); a = mis(np.ones((N, N, 3)) * (74, 116, 120), (222, 236, 230), b_ ** 1.6); T['queda'] = np.dstack([pal(a, 14), np.where(b_ > .20, 255, 0).astype(np.uint8)])
np.savez(INT + '/tex.npz', **T); print(len(T))
if len(sys.argv) > 2: K = ('termazul', 'estuque', 'marmore', 'termchao', 'caldeira', 'toalha'); o = Image.new('RGB', (1536, 512)); [o.paste(Image.fromarray(np.tile(T[k][..., :3], (2, 1, 1))).resize((256, 512), 0), (i * 256, 0)) for i, k in enumerate(K)]; o.save(sys.argv[2])
