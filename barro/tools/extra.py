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
bl = lambda h, q: np.asarray(Image.fromarray((np.clip(h, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(q)), np.float32) / 255
def riscos(d, N, n, c, a=(-.12, .12), w=2, L=(.05, .4)): # arranhões finos ao longo da lâmina
    for _ in range(n): X, Y, l, i = r.uniform(0, N), r.uniform(0, N), N * r.uniform(*L), r.uniform(*a); d.line([(X, Y), (X + np.sin(i) * l, Y + np.cos(i) * l)], fill=c, width=w)
# aço: faixa clara de fio, meio azulado, arranhões e poucas pintas de ferrugem (u atravessa a lâmina, v ao longo)
rs = des(lambda d, N: (d.rectangle([0, 0, N, N], fill=(128, 128, 128)), riscos(d, N, 70, (216,) * 3, w=3), riscos(d, N, 46, (52,) * 3, w=3)))[..., 0]; fio = np.exp(-((x - .5) / .035) ** 2)
fx = nz(3, 9); fe = np.clip((oit(9) - .66) * 8, 0, 1); ma = np.clip((oit(9) - .58) * 6, 0, 1); T['aco'] = paleta(np.clip(cor([.45, .50, .57], .80 + .42 * (fx - .5) + .55 * (rs - .5) + .18 * fio + .25 * (g - .5)) * (1 - .55 * fe)[..., None] + cor([.34, .20, .11], .55 * fe), 0, 1), 32)
T['ouro'] = paleta(np.clip(cor([.68, .48, .22], .82 + .7 * (g - .5) + .5 * (rs - .5) + .2 * (nz(5, 12) - .5)) * (1 - .45 * ma)[..., None] + cor([.10, .14, .08], .5 * ma), 0, 1), 32)
# couro: liso, gasto nas dobras, com vincos e costura
vi = np.abs(oit(5, 3) - .5); vc = np.clip(1 - vi / .018, 0, 1); T['couro'] = paleta(np.clip(cor([.46, .30, .19], .86 + .75 * (g - .5) + .10 * (f - .5) - .34 * vc + .22 * np.roll(vc, -2, 0) + .22 * np.clip((oit(7) - .56) * 5, 0, 1)), 0, 1), 32)
# corda enrolada: voltas inclinadas com fio torcido e sombra entre as voltas
v = (y * 10 + x * 1.0) % 1; to = .5 + .5 * np.sin((x * 14 - y * 26) * 2 * np.pi); T['corda'] = paleta(np.clip(cor([.60, .49, .33], .42 + .72 * np.sin(np.clip(v, 0, 1) * np.pi) ** .7 + .20 * (to - .5) + .3 * (g - .5)), 0, 1), 32)
# ferro velho: escuro, com crostas de ferrugem, buraquinhos e um pouco de metal vivo nas partes gastas
c1 = np.clip((oit(5, 4) - .44) * 5, 0, 1); c2 = np.clip((oit(12, 3) - .56) * 7, 0, 1); po = nz(44) > .86; T['ferrugem'] = paleta(np.clip(cor([.29, .30, .33], .86 + .8 * (g - .5) + .35 * (rs - .5) + .30 * np.clip((nz(8, 20) - .72) * 5, 0, 1)) * (1 - c1)[..., None] + cor([.40, .23, .13], (.78 + .7 * (f - .5) + relevo(oit(12, 3), 1.6)) * c1) * (1 + .35 * c2)[..., None] - (.10 * po * (.3 + c1))[..., None], 0, 1), 34)
# topo do tronco: anéis, rachas e borda escura (uv radial: v = 0 no centro)
T['topo'] = paleta(np.clip(cor([.52, .37, .23], .98 + .22 * np.sin(y * 2 * np.pi * 7 + 2.6 * (nz(5, 3) - .5)) - .30 * y ** 3 - .5 * (np.abs(((x * 5) % 1) - .5 + .05 * (nz(9, 9) - .5)) < .035 * (y - .2)) * (np.floor(x * 5) % 2 == 0) + .3 * (g - .5)), 0, 1), 32)
# tecidos: trama visível, dobras largas e barra; nada de manchas
te = .5 + .5 * np.sin(x * 2 * np.pi * 42) * np.sin(y * 2 * np.pi * 42); do = .5 + .5 * np.sin(x * 2 * np.pi * 4 + 1.6 * np.sin(y * 2 * np.pi) + 2 * nz(3)); du = .5 + .5 * np.sin(x * 2 * np.pi * 9 + 1.1 * np.sin(y * 4 * np.pi) + 3 * nz(3))
T['linho'] = paleta(np.clip(cor([.63, .58, .48], .74 + .16 * te + .20 * (do - .5) + .14 * (du - .5) + .5 * (g - .5) - .28 * np.clip((oit(6) - .60) * 6, 0, 1)), 0, 1), 32)
T['veludo'] = paleta(np.clip(cor([.17, .29, .47], .80 + .12 * te + .52 * (do - .5) + .30 * (du - .5) + .35 * (g - .5)) + cor([.24, .22, .16], .5 * np.clip((nz(26, 8) - .80) * 9, 0, 1)), 0, 1), 34)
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
# placas de armadura: lâminas sobrepostas com quina clara, sombra embaixo da de cima, rebites e amassados
q = (y * 4) % 1; am = oit(7, 3); b = .80 + .30 * (1 - q) - .55 * (q < .07) + .62 * np.exp(-((q - .93) / .035) ** 2) - .62 * (q > .975) + relevo(am, 2.2); rb = np.hypot((x * 8) % 1 - .5, (q - .20) * 2); rbl = np.hypot((x * 8) % 1 - .46, (q - .175) * 2)
fe = np.clip((oit(8) - .60) * 7, 0, 1) * (.4 + .6 * (q < .3)); T['placa'] = paleta(np.clip(cor([.33, .39, .41], b + .30 * (rs - .5) + .30 * (g - .5) + .55 * (rbl < .12) - .5 * ((rb > .16) & (rb < .24))) * (1 - .65 * fe)[..., None] + cor([.36, .21, .11], .6 * fe), 0, 1), 36)
# escudo pintado: tábuas verticais, tinta azul gasta só nas quinas e lascas
tb = (x * 5) % 1; la = nz(9, 34) > .84; T['azul'] = paleta(np.clip(cor([.19, .32, .44], .86 + .4 * (g - .5) + .32 * (nz(4, 60) - .5) + .22 * (np.floor(x * 5) % 2 - .5) - .75 * (tb < .06) + .3 * ((tb > .06) & (tb < .13))) * (1 - la * .9)[..., None] + cor([.36, .27, .18], .85 * la), 0, 1), 36)
# escamas da moreia: fiadas sobrepostas, dorso escuro e ventre amarelado
M = 14; e = np.full((S, S), 9.); lu = np.zeros((S, S)); to = np.zeros((S, S))
for j in range(M, -2, -1): # de baixo para cima, para a de cima cobrir
    for i in range(-1, M + 1):
        cx, cy = (i + .5 + (j % 2) * .5) / M, (j + .1) / M; dd = np.hypot((x - cx) * 1.0, (y - cy) * .86) * M; k = (dd < .74) & (y > cy - .02); e[k] = dd[k]; lu[k] = ((y - cy) * M)[k]; to[k] = r.uniform(-.13, .13) + (.35 if ((i * 7 + j * 13) % 11 == 0) else 0)
ba = np.clip(1 - np.abs(y - .5) * 3.4, 0, 1); T['moreia'] = paleta(np.clip(cor([.24, .34, .25], .62 + .34 * lu + to + .35 * (g - .5) - .55 * (e > .64) + .30 * ((e > .50) & (e < .64) & (lu > .3))) * (1 - ba * .55)[..., None] + cor([.62, .56, .30], ba * .6 * (.62 + .34 * lu - .5 * (e > .64))), 0, 1), 40)
# recife: coral vivo em bolotas com miolo escuro e poros
from scipy.spatial import cKDTree
pt = r.random((72, 2)); P9 = np.concatenate([pt + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)]); dv, iv = cKDTree(P9).query(np.stack([x.ravel(), y.ravel()], 1), k=2); d1 = (dv[:, 0] * 8.5).reshape(S, S); bo = np.clip((dv[:, 1] - dv[:, 0]) * 14, 0, 1).reshape(S, S); tm = (r.random(72)[iv[:, 0] % 72]).reshape(S, S)
T['recife'] = paleta(np.clip(cor([.66, .36, .30], .50 + .62 * bo ** .6 - .28 * d1 + .22 * (tm - .5) - .45 * (d1 < .16) + .35 * ((d1 > .16) & (d1 < .30)) * (y * 0 + 1) + .25 * (g - .5) + relevo(bo, 1.1)), 0, 1), 32)
# ------------------------------------------------------------------ marcas nas paredes e no chão (recortadas)
def marca(f, k=4): im = Image.new('RGBA', (S * k, S * k), (0, 0, 0, 0)); f(ImageDraw.Draw(im), S * k); return np.asarray(im.resize((S, S), Image.BOX), np.float32) / 255
def ramo(d, N, X, Y, an, w, L, c, prof=0, lz=(150, 142, 126, 255)):
    while L > 0 and w > 1.2:
        nx, ny = X + np.sin(an) * 14, Y + np.cos(an) * 14; d.line([(X + 3, Y + 4), (nx + 3, ny + 4)], fill=lz, width=int(w * 1.1) + 1); d.line([(X, Y), (nx, ny)], fill=c, width=int(w) + 1); X, Y = nx, ny; an = an * .97 + r.normal() * .22; w *= .985; L -= 14
        if r.random() < .07 and prof < 3: ramo(d, N, X, Y, an + r.choice([-1, 1]) * r.uniform(.5, 1.1), w * .62, L * .6, c, prof + 1, lz)
def fim(a, lim=.45, n=24): return np.dstack([paleta(a[..., :3] / np.maximum(a[..., 3:], .02), n), (a[..., 3] > lim).astype(np.uint8) * 255])
r = np.random.default_rng(31)
def rachar(d, N):
    for k in (0, 1, 2): ramo(d, N, N * (.5 + .02 * k), N * .02, (-.10, .55, -.60)[k], (13, 8, 7)[k], N * (.92, .5, .42)[k], (20, 19, 20, 255))
T['racha'] = fim(marca(rachar), .40)
def tufo(d, N, itens, c0): # manchas de limo que escorrem
    for _ in range(itens):
        X = N * np.clip(r.normal(.5, .19), .06, .94); Y = N * r.uniform(.02, .30); L = N * r.uniform(.05, .62) * (1 - abs(X / N - .5) * 1.4); w = r.uniform(7, 24); q = np.array(c0) * r.uniform(.6, 1.35)
        for t in np.linspace(0, 1, 26): ww = w * (1 - t * .8) * (1 + .3 * np.sin(t * 21 + X)); d.ellipse([X - ww + np.sin(t * 6 + X) * 7, Y + t * L - ww * .7, X + ww + np.sin(t * 6 + X) * 7, Y + t * L + ww * .7], fill=(*np.clip(q * (1.22 - .55 * t), 0, 255).astype(int), 255))
T['limo_d'] = fim(marca(lambda d, N: tufo(d, N, 95, (66, 84, 48))), .5, 28)
def esc(d, N):
    for _ in range(46): X = N * np.clip(r.normal(.5, .2), .05, .95); L = N * r.uniform(.2, .95); w = r.uniform(2, 8); q = int(r.uniform(26, 62)); d.polygon([(X - w, N * .01), (X + w, N * .01), (X + w * .5, L * .7), (X + 1, L), (X - 1, L), (X - w * .5, L * .7)], fill=(q, int(q * 1.02), int(q * .98), 255))
T['escorre'] = fim(marca(esc) * np.dstack([np.ones((S, S, 3)), (nz(50, 30) > .22).astype(float)]), .5, 16)
def raizes(d, N):
    for _ in range(9): ramo(d, N, N * r.uniform(.1, .9), 0, r.normal() * .2, r.uniform(6, 15), N * r.uniform(.4, .95), (70, 54, 38, 255), 1, (34, 26, 20, 255))
T['raiz_d'] = fim(marca(raizes), .45)
a = dict(np.load(OUT + '/tex.npz')); a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(T), 'novas,', len(a), 'camadas')
if len(sys.argv) > 2: L_ = [v[..., :3] if v.shape[2] == 3 else (v[..., :3] * (v[..., 3:] > 0) + 90 * (v[..., 3:] == 0)).astype(np.uint8) for v in T.values()]; L_ += [np.zeros((S, S, 3), np.uint8)] * (-len(L_) % 8); Image.fromarray(np.concatenate([np.concatenate(L_[i:i + 8], 1) for i in range(0, len(L_), 8)])).resize((S * 16, S * 2 * (len(L_) // 8)), 0).save(sys.argv[2])
