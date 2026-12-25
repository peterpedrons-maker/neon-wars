#!/usr/bin/env python3
"""Logotipo da tela de início: letras de bronze velho comidas pelo sal, em pixel do jogo (1 pixel da imagem = 1 pixel da tela de 270 linhas).
uso: logo.py "<NOME>" <fonte.ttf> <saida.png> [altura das maiúsculas]   (fonte usada: IM Fell Double Pica SC, OFL, pacote npm @fontsource/im-fell-double-pica-sc)"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

nome, fonte, saida = sys.argv[1:4]; ALT = int(sys.argv[4]) if len(sys.argv) > 4 else 34; Q = 8
rng = np.random.default_rng(7)
f = ImageFont.truetype(fonte, 400); cap = -f.getbbox('H', anchor='ls')[1]; f = ImageFont.truetype(fonte, int(400 * ALT * Q / cap))
# iniciais maiores, o resto em versalete; um pouco de ar entre as letras
x, L = 30 * Q, []
for i, c in enumerate(nome):
    if c == ' ': x += ALT * Q * .42; continue
    L.append((c, x)); x += f.getlength(c) + ALT * Q * .075
W, H = int(x + 30 * Q), int(ALT * Q * 2.3); base = int(ALT * Q * 1.75); im = Image.new('L', (W, H)); d = ImageDraw.Draw(im)
for c, u in L: d.text((u, base), c, font=f, fill=255, anchor='ls')
a = np.asarray(im).astype(float) / 255
# borda roída pelo sal
def ruido(e, s): n = nd.zoom(rng.random((H // e + 3, W // e + 3)), e, order=1)[:H, :W]; return (n - .5) * s
a = nd.gaussian_filter(a, Q * .28) + ruido(Q, .20) + ruido(Q * 3, .16); m = (a > .5).astype(float); m = nd.binary_dilation(m, iterations=Q // 4).astype(float)
h, w = H // Q, W // Q; k = m[:h * Q, :w * Q].reshape(h, Q, w, Q).mean((1, 3)); M = k > .46
M = nd.binary_opening(M, np.ones((1, 2))) | (k > .62); lb, n = nd.label(M); t = nd.sum(M, lb, range(1, n + 1)); M &= ~np.isin(lb, [i + 1 for i in range(n) if t[i] < 5])
# relevo: luz fria por trás e por cima (a lua), bronze quente embaixo, sal nas pontas
D = np.minimum(nd.distance_transform_edt(M), 3.2); gy, gx = np.gradient(nd.gaussian_filter(D, .7)); luz = np.clip(.5 + gy * .75 + gx * .35, 0, 1)
y = (np.arange(h)[:, None] - (base / Q - ALT)) / ALT * np.ones((1, w)); y = np.clip(y, -.3, 1.05); g = nd.gaussian_filter(rng.random((h, w)), .6); g = (g - g.min()) / (g.max() - g.min())
R = np.array([[46, 30, 26], [86, 54, 36], [132, 88, 50], [178, 131, 74], [214, 178, 112], [240, 220, 168], [253, 246, 219]], float)
v = np.clip(luz * 5.2 - y * 1.7 + 1.9 + (g - .5) * 1.7, 0, 6); v = np.floor(v + .5).astype(int); C = R[v]
z = (y > .74) & (g > .48); C[z] = C[z] * .45 + np.array([78, 128, 118]) * .55          # azinhavre na parte que fica na água
C[(g > .80) & (y < .5) & (luz > .45)] = (250, 248, 232)
o = np.zeros((h, w, 4), np.uint8); B = nd.binary_dilation(M, np.ones((3, 3))); B2 = nd.binary_dilation(B, [[0, 1, 0], [1, 1, 1], [0, 1, 0]]); o[B2] = (6, 9, 13, 150); o[B] = (9, 11, 15, 255); o[M] = np.c_[C[M], np.full(M.sum(), 255)].astype(np.uint8)
ys, xs = np.where(B2); Image.fromarray(o[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(saida, optimize=True); print(saida, xs.max() - xs.min() + 1, ys.max() - ys.min() + 1)
