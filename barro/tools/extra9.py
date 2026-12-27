#!/usr/bin/env python3
"""Texturas do Lazareto e da Sala de Leitura: azulejo de hospital, lençol, janela pintada, folhas soltas. uso: extra9.py <int>   (junta em tex.npz)"""
import sys, numpy as np; from PIL import Image, ImageDraw
from scipy.ndimage import zoom, gaussian_filter
INT = sys.argv[1]; T = dict(np.load(INT + '/tex.npz')); r = np.random.default_rng(909); N = 128; Y, X = np.mgrid[0:N, 0:N]
def nz(n, s): a = np.random.default_rng(s).random((n, n)); return zoom(np.pad(a, ((0, 1), (0, 1)), 'wrap'), N / n, order=3)[:N, :N]
def pal(a, k=34): return np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).quantize(k, method=0, dither=0).convert('RGB'))
mis = lambda a, b, k: a * (1 - k[..., None]) + np.array(b, float) * k[..., None]; lim = lambda x, a=0., b=1.: np.clip(x, a, b)
def ladr(h, cor, var=14, junta=(58, 62, 58), larg=16, amarra=1): # ladrilho comprido de hospital, com lascas e brilho em cima
    li = Y // h; x = (X + (li % 2) * larg // 2 * amarra) % N; co = x // larg; v = np.random.default_rng(5).normal(size=(N, N))[li, co]; a = np.ones((N, N, 3)) * cor + (v * var)[..., None]; bx, by = x % larg, Y % h; a[by == 1] *= 1.12; a[by == h - 2] *= .86; a[bx == 1] *= 1.05; j = (bx == 0) | (by == 0); a = np.where(j[..., None], np.array(junta, float) * (.8 + .5 * nz(16, 8))[..., None], a); q = np.random.default_rng(31).random((N, N))[li, co] < .07; return np.where((q & ~j)[..., None], np.array([92, 88, 78]) * (.8 + .4 * nz(32, 4))[..., None], a)
su = nz(5, 1) * .6 + nz(11, 2) * .4; esc = lim(nz(16, 7) * 1.5 - .75) * lim(nz(4, 12) * 1.6 - .3) # sujeira larga e escorridos
esco = lim(np.repeat(nz(24, 3)[:1], N, 0) * 2.2 - 1.25) * lim(1.1 - Y / 118)
par = ladr(8, (176, 184, 170)); par = mis(par, (104, 98, 74), lim(su * 1.5 - .62) * .62); par = mis(par, (86, 70, 46), esco * .75); T['lazazul'] = pal(par)
bx = ladr(16, (74, 104, 96), 9, (36, 46, 42)); bx = mis(bx, (40, 44, 32), lim(su * 1.6 - .6) * .6); bx = mis(bx, (150, 156, 148), esc * 1.2); T['lazverde'] = pal(bx) # barra verde de baixo
u, v = X % 16, Y % 16; ch = np.ones((N, N, 3)) * (158, 158, 146) + (r.normal(size=(8, 8))[Y // 16, X // 16] * 9)[..., None]; pt = ((X // 16 + Y // 16) % 2 == 0); ch[pt] = ch[pt] * [.50, .56, .55]; ch[(u == 0) | (v == 0)] = (64, 62, 54); ch = mis(ch, (84, 70, 48), lim(su * 1.7 - .7) * .7); ch = mis(ch, (72, 30, 22), lim(nz(7, 44) * 2.6 - 1.9) * .62); T['lazchao'] = pal(ch)
d = .5 + .5 * np.sin(X / N * 6.2832 * 4 + nz(4, 9) * 1.7 + np.sin(Y / N * 6.2832) * .35); le = np.ones((N, N, 3)) * (196, 192, 178) * (.66 + .38 * d ** .7)[..., None] * (.93 + .12 * nz(40, 6))[..., None]; le = mis(le, (150, 128, 84), lim(nz(4, 21) * 2.3 - 1.25) * .55); le = mis(le, (116, 58, 40), lim(nz(6, 23) * 3 - 2.3) * .5); T['lencol'] = pal(le)
im = Image.new('RGB', (N, N), (58, 46, 34)); D = ImageDraw.Draw(im); D.rectangle((7, 5, 120, 122), fill=(98, 150, 176)) # janela que alguém pintou na parede: sol, mar, um barquinho
for k in range(5): D.rectangle((7, 5 + k * 11, 120, 16 + k * 11), fill=(236 - k * 14, 178 + k * 6, 96 + k * 22))
D.ellipse((44, 24, 82, 62), fill=(250, 226, 128)); D.ellipse((50, 30, 76, 56), fill=(255, 244, 182))
for k in range(12): a = k / 12 * 6.283; D.line((63 + 23 * np.cos(a), 43 + 23 * np.sin(a), 63 + 31 * np.cos(a), 43 + 31 * np.sin(a)), fill=(248, 206, 104), width=3)
D.rectangle((7, 66, 120, 122), fill=(48, 104, 128))
for k in range(7): D.line([(7 + i * 9, 72 + k * 8 + (3 if i % 2 else 0)) for i in range(14)], fill=(94, 156, 166), width=2)
D.polygon([(88, 78), (112, 78), (106, 87), (94, 87)], fill=(92, 56, 34)); D.polygon([(99, 76), (99, 54), (111, 74)], fill=(226, 218, 196)); D.rectangle((60, 5, 66, 122), fill=(112, 82, 52)); D.rectangle((7, 60, 120, 65), fill=(112, 82, 52)); D.rectangle((7, 5, 120, 122), outline=(112, 82, 52), width=6)
sp = np.asarray(im).astype(float) * (.80 + .34 * nz(30, 2))[..., None]; fa = nz(18, 14) * .6 + nz(40, 15) * .4 > .74; sp[fa] = np.array([150, 144, 126]) * (.8 + .3 * nz(30, 5))[fa][:, None]; T['solpint'] = pal(sp, 40)
fo = Image.new('RGB', (N, N), (62, 46, 32)); D = ImageDraw.Draw(fo); rr = np.random.default_rng(77) # páginas pregadas umas por cima das outras
for k in range(46):
    x, y, w, h = rr.uniform(-12, 118), rr.uniform(-12, 118), rr.uniform(20, 30), rr.uniform(26, 36); a = rr.normal() * .16; c = tuple(int(q) for q in np.array([206, 190, 150]) * rr.uniform(.72, 1.06)); f = lambda p, q: (x + p * np.cos(a) - q * np.sin(a), y + p * np.sin(a) + q * np.cos(a)); D.polygon([f(0, 0), f(w, 0), f(w, h), f(0, h)], fill=c, outline=(70, 54, 36))
    for m in range(4, int(h) - 3, 3): D.line((f(3, m), f(3 + (w - 6) * rr.uniform(.5, 1), m)), fill=(96, 78, 56))
T['folhas'] = pal(np.asarray(fo).astype(float) * (.84 + .3 * nz(9, 3))[..., None], 36)
np.savez(INT + '/tex.npz', **T); print(len(T))
if len(sys.argv) > 2: a = [Image.fromarray(T[k][..., :3]).resize((256, 256), 0) for k in ('lazazul', 'lazverde', 'lazchao', 'lencol', 'solpint', 'folhas')]; o = Image.new('RGB', (1536, 256)); [o.paste(b, (i * 256, 0)) for i, b in enumerate(a)]; o.save(sys.argv[2])
