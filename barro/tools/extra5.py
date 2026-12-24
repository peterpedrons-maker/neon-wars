#!/usr/bin/env python3
"""Paredes de ossos com relevo. Crânios, pontas de fêmur e gavetas são esculpidos (campo de distância), vistos de frente e gravados em duas coisas: a cor e a ALTURA de cada ponto.
O desenho (motor.js, relevo) anda dentro dessa altura, então o crânio sai mesmo da parede, tapa o vizinho e faz sombra.
ossos, ossos_b, ossos_c = 1 m x 1 m cada (3 variações sorteadas por metro); ossos_h = as três alturas em R, G e B. gavetas, gavetas_b = 2 m x 2 m; gavetas_h = as duas alturas em R e G.
uso: extra5.py <int> [folha.png]   (depois de extra4.py)"""
import sys, numpy as np
from PIL import Image
from malha import paleta
OUT = sys.argv[1]; r = np.random.default_rng(57); S, K = 128, 3; N = S * K
def nz(n): a = r.random((n, n)); a = np.pad(a, ((0, 1), (0, 1)), 'wrap'); return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((N + N // n, N + N // n), Image.BICUBIC), np.float32)[:N, :N] / 255
def oit(b, k=4): return sum(nz(b * 2 ** i) / 2 ** i for i in range(k)) / sum(1 / 2 ** i for i in range(k))
mn = lambda a, b, k: -np.log(np.exp(-k * a) + np.exp(-k * b)) / k   # união macia
mx = lambda a, b, k: -mn(-a, -b, k)
def eli(p, c, R): q = (p - c) / R; l = np.linalg.norm(q, axis=-1); return (l - 1) * min(R)
def cranio(p, o): # unidade: largura ~1.6, altura ~2.2, rosto para +z; y para cima
    m = p * [-1, 1, 1] if o['esp'] else p; ax = np.abs(p[..., 0])[..., None]; s = np.concatenate([ax, p[..., 1:]], -1)
    d = eli(p, [0, .34, -.10], [.80, .74, .92]); d = mn(d, eli(s, [.44, -.20, .42], [.30, .17, .26]), 12); d = mn(d, eli(p, [0, -.36, .30], [.40, .44, .46]), 10)     # abóbada, maçãs do rosto, maxilar
    d = mn(d, eli(s, [.27, .17, .66], [.30, .085, .15]), 14); d = mx(d, -eli(s, [.92, -.02, .35], [.26, .34, .40]), 12)                                              # sobrancelha e têmporas fundas
    d = mx(d, -eli(s, [.285, -.060, .80], [.215, .190, .62]), 22); d = mx(d, -eli(p, [0, -.32, .82], [.115 * o['nar'], .18, .42]), 24)                                  # órbitas e nariz
    if o['dente']: t = .5 + .5 * np.cos(p[..., 0] * 44); dd = eli(p, [0, -.68, .34], [.33, .17, .38]) + .018 * (1 - t); d = np.minimum(d, dd)
    if o['mand']: j = eli(p, [0, -.99, .24], [.36, .19, .44]); j = mx(j, -eli(p, [0, -.84, .16], [.27, .13, .42]), 20); d = np.minimum(d, mn(j, eli(s, [.43, -.66, -.02], [.08, .34, .20]), 12))
    if o['furo'] is not None: d = mx(d, -(np.linalg.norm(p - o['furo'], axis=-1) - .20), 20)
    return d
def rot(y, x, z): cy, sy, cx, sx, cz, sz = *(f(a) for a in (y,) for f in (np.cos, np.sin)), *(f(a) for a in (x,) for f in (np.cos, np.sin)), *(f(a) for a in (z,) for f in (np.cos, np.sin)); return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
yy, xx = (np.mgrid[0:N, 0:N] + .5) / N; g = oit(4); f = oit(24, 2); cr = np.abs(oit(5) - .5)
OSSO = np.array([[196, 176, 134], [178, 160, 126], [206, 192, 156], [168, 142, 100], [172, 168, 142], [152, 128, 92]]) / 255
class Placa:
    def __init__(s, fundo, h0): s.h = np.full((N, N), h0, np.float32); s.c = np.array(fundo, np.float32) * (.6 + .8 * g)[..., None]; s.f = np.zeros((N, N), np.float32)
    def poe(s, h, c, m, fu=0): m = m & (h > s.h); s.h = np.where(m, h, s.h); s.c = np.where(m[..., None], c, s.c); s.f = np.where(m, fu, s.f)
    def cranio(s, cx, cy, e, z0, z1, a=(0, 0, 0), **k): # centro e meia largura em fração do quadro; z0..z1 = quanto sai
        o = dict(esp=0, nar=r.uniform(.8, 1.3), dente=r.random() < .8, mand=r.random() < .3, furo=np.array([r.uniform(-.5, .5), .75, .5]) if r.random() < .22 else None); o.update(k); w = e * 1.30; i0, i1, j0, j1 = int((cx - w) * N), int((cx + w) * N) + 1, int((cy - w) * N), int((cy + w) * N) + 1; J, I = np.mgrid[j0:j1, i0:i1]; u, v = ((I + .5) / N - cx) / (e * .82), -((J + .5) / N - cy) / (e * .82); R = rot(*a).T; z = np.full(u.shape, 1.6); viv = np.ones(u.shape, bool)
        for _ in range(46): P = np.stack([u, v, z], -1) @ R.T; d = cranio(P, o); z = np.where(viv, z - np.clip(d * .85, -.05, .3), z); viv &= z > -1.
        ok = (z > -.55) & (np.abs(cranio(np.stack([u, v, z], -1) @ R.T, o)) < .05); P = np.stack([u, v, z], -1) @ R.T; H = np.where(ok, z0 + (z1 - z0) * np.clip((z + .55) / 1.55, 0, 1), -1)
        c = OSSO[r.integers(6)] * r.uniform(.80, 1.12); C = np.repeat(c[None, None], u.shape[0], 0).repeat(u.shape[1], 1) * (1 - .22 * np.clip((-P[..., 1] - .2) * 1.2, 0, 1))[..., None]; G, F = g[j0 % N:, :], f; t = np.ix_(np.arange(j0, j1) % N, np.arange(i0, i1) % N); C = C * (.78 + .44 * g[t])[..., None] * (1 - .30 * np.clip((f[t] - .60) * 6, 0, 1))[..., None]; C = np.where((cr[t] < .010)[..., None] & (P[..., 1:2] > .1), C * .45, C)
        A = np.abs(P[..., 0]); cav = np.minimum(np.hypot((A - .285) / .235, (P[..., 1] + .06) / .205), np.hypot(P[..., 0] / (.120 * o['nar']), (P[..., 1] + .32) / .18)); C = C * (1 - .86 * np.clip((1.08 - cav) * 4, 0, 1) * (P[..., 2] > .05))[..., None]
        if o['dente'] or o['mand']: q = (np.abs(P[..., 0]) < .32) & (P[..., 1] < -.56) & (P[..., 1] > -.95) & (P[..., 2] > .2); C = np.where((q & (np.cos(P[..., 0] * 44) < -.55))[..., None], C * .35, np.where(q[..., None], C * 1.10, C))
        h, col, fu = np.full((N, N), -1., np.float32), np.zeros((N, N, 3), np.float32), 0; h[t] = np.maximum(h[t], H); col[t] = C; s.poe(h, col, h > 0)
    def femur(s, cx, cy, w, z0, z1, a): # ponta de fêmur: dois côndilos com um vinco no meio
        dx, dy = (xx - cx + .5) % 1 - .5, (yy - cy + .5) % 1 - .5; u, v = (dx * np.cos(a) + dy * np.sin(a)) / w, (-dx * np.sin(a) + dy * np.cos(a)) / w; b = [1 - ((u - k * .44) / .60) ** 2 - ((v - .10 * k) / .82) ** 2 for k in (-1, 1)]; q = np.sqrt(np.clip(np.maximum(*b), 0, 1)) - .20 * np.exp(-(u / .16) ** 2) * (v > -.2); c = OSSO[r.integers(6)] * r.uniform(.66, 1.04); C = c * (.70 + .5 * g)[..., None] * (1 - .45 * np.clip((f - .56) * 6, 0, 1))[..., None]; s.poe(np.where(np.maximum(*b) > 0, z0 + (z1 - z0) * q, -1), C, np.maximum(*b) > 0)
    def longo(s, x0, x1, cy, w, z0, z1, tor): # osso deitado, com as duas cabeças
        L = x1 - x0; t = np.clip((xx - x0) / L, 0, 1); m = (xx >= x0) & (xx <= x1); R = w * (.62 + .55 * np.exp(-((t - .04) / .07) ** 2) + .55 * np.exp(-((t - .96) / .07) ** 2)) * np.minimum(1, np.minimum(t, 1 - t) * 40 + .3); v = (yy - cy - tor * np.sin(t * 3.14)) / R; q = np.sqrt(np.clip(1 - v * v, 0, 1)); c = OSSO[r.integers(6)] * r.uniform(.68, 1.02); s.poe(np.where(m & (np.abs(v) < 1), z0 + (z1 - z0) * q * (.55 + .45 * R / (w * 1.17)), -1), c * (.70 + .5 * g)[..., None] * (1 - .4 * np.clip((f - .56) * 6, 0, 1))[..., None], m & (np.abs(v) < 1))
    def sai(s, sujo=.55, n=36): # suja o que ficou fundo e reduz
        im = lambda a, b: np.asarray(Image.fromarray(np.pad(a, N // 4, 'wrap')).resize((b, b), Image.BOX).resize((N + 2 * (N // 4),) * 2, Image.BICUBIC))[N // 4:-(N // 4), N // 4:-(N // 4)]
        oc = np.clip(.5 + (s.h - im(s.h.astype(np.float32), 48)) * 2.6, 0, 1); c = s.c * (1 - sujo + sujo * oc * 1.35)[..., None] * (.30 + .70 * np.clip(s.h * 2.4, 0, 1))[..., None]; mus = np.clip((oit(4) - .57) * 7, 0, 1) * (1 - oc * .7) * .5; c = c * (1 - mus[..., None]) + np.array([.24, .30, .15]) * (.5 + g)[..., None] * mus[..., None]
        red = lambda a: a.reshape(S, K, S, K, -1).mean((1, 3)); return paleta(np.clip(red(c), 0, 1), n), (np.clip(red(s.h)[..., 0], 0, 1) * 255).astype(np.uint8)
def muro(k):
    p = Placa((.15, .115, .085), .05); q = lambda e: r.uniform(-e, e)
    for y0, y1 in ((0., .155), (.50, .655)): # feixes: pontas de fêmur, ou ossos deitados na variação c
        if k == 2 and y0 > 0: [p.longo(a + q(.01), b + q(.01), y0 + .025 + j * .050, .030, .12, .52 + q(.08), q(.012)) for j in range(3) for a, b in (((.01, .49), (.50, .99)) if j % 2 else ((.02, .60), (.61, .98)))]
        else: [p.femur((i + .5 * (j % 2) + .25) / 9 + q(.008), y0 + .028 + j * .050 + q(.006), r.uniform(.044, .056), .08, r.uniform(.34, .66), q(1.5)) for j in range(3) for i in range(9)]
    for j, cy in enumerate((.325, .825)):
        for j_, i in ((a, b) for a in (0, 1) for b in range(3)):
            v = r.random(); cx = (i + .5) / 3 + q(.012)
            if j_ == 0: p.cranio((i + 1.02) / 3 + q(.03), cy + q(.05), .165, .02, .34, (q(.8), q(.3), q(.8)), mand=0); continue                              # fila de trás, nos vãos
            if v < .07: p.cranio(cx, cy + .01, .180, .02, .62, (q(.4), .7, q(.5)), mand=0); continue            # recuado, olhando para baixo
            p.cranio(cx, cy + q(.012), r.uniform(.182, .204), .16, r.uniform(.82, 1.), (q(.55) if v > .35 else q(.15), q(.16) - .04, q(.20) if v > .25 else q(.7)))
    return p.sai()
def movel(k): # 3 x 3 gavetas de 67 cm: vão com crânio, tampa fechada, vão quebrado cheio de ossos; e a plaqueta de latão
    p = Placa((.40, .36, .28), .80); q = lambda e: r.uniform(-e, e); w = 1 / 3; T = [0, 1, 0, 2, 0, 0, 1, 0, 2] if k == 0 else [0, 0, 2, 1, 0, 0, 0, 2, 1]
    for n, t in enumerate(T):
        x, y = n % 3 * w, n // 3 * w; dx, dy = np.abs(xx - x - w / 2), np.abs(yy - y - w * .43); e = r.uniform(.85, 1.1); junta = (np.abs(xx - x) < .006) | (np.abs(yy - y) < .006); p.h = np.where(junta, .66, p.h); p.c = np.where(junta[..., None], p.c * .45, p.c); vao = (dx < .118) & (dy < .112); borda = (dx < .134) & (dy < .128) & ~vao; p.h = np.where(borda, .94, p.h); p.c = np.where(borda[..., None], np.array([.44, .40, .31]) * e * (.7 + .6 * g)[..., None], p.c)
        if t == 1: p.h = np.where(vao, .70, p.h); cz = (dx < .012) & (dy < .078) | (dy < .012) & (dx < .078) & (yy < y + w * .5); p.c = np.where(vao[..., None], np.array([.36, .32, .25]) * e * (.65 + .7 * g)[..., None], p.c); p.h = np.where(cz, .60, p.h); p.c = np.where(cz[..., None], p.c * .4, p.c)
        else:
            p.h = np.where(vao, .02, p.h); p.c = np.where(vao[..., None], np.array([.10, .08, .065]) * (.6 + .8 * g)[..., None], p.c); cx = x + w / 2; guarda = p.h.copy(), p.c.copy()
            if t == 0: [p.longo(cx - .105, cx + .100, y + w * .43 + .100 - j * .020, .012, .06 + .1 * j, .30 + .12 * j, q(.006)) for j in range(2)]; p.cranio(cx + q(.02), y + w * .43 + .008, .088, .08, .78, (q(.5), q(.15), q(.22)))
            else: [p.longo(cx - .112 + max(0, q(.05)), cx + .112 - max(0, q(.05)), y + w * .43 + .100 - j * .024, .014, .10, .40 + q(.15), q(.012)) for j in range(6)]
            p.h = np.where(vao, p.h, guarda[0]); p.c = np.where(vao[..., None], p.c, guarda[1])
        pl = (dx < .088) & (np.abs(yy - y - w * .895) < .024); p.h = np.where(pl, .98, p.h); let = pl & (np.abs(yy - y - w * .895) < .009) & ((np.floor((xx - x) * 92 + n) * 7.3 % 1) > .35) & (dx < .070); p.c = np.where(pl[..., None], np.array([.60, .46, .22]) * e * (.65 + .6 * g)[..., None], p.c); p.c = np.where(let[..., None], p.c * .35, p.c)
    return p.sai(.5, 44)
T = {}; M = [muro(k) for k in range(3)]; V = [movel(k) for k in range(2)]
for (c, _), n in zip(M + V, ('ossos', 'ossos_b', 'ossos_c', 'gavetas', 'gavetas_b')): T[n] = c
T['ossos_h'] = np.dstack([h for _, h in M]); T['gavetas_h'] = np.dstack([V[0][1], V[1][1], V[0][1] * 0])
a = dict(np.load(OUT + '/tex.npz')); a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(T), 'novas,', len(a), 'camadas')
if len(sys.argv) > 2: Image.fromarray(np.concatenate([np.concatenate([T[n] for n in ('ossos', 'ossos_b', 'ossos_c')] , 1), np.concatenate([T['gavetas'], T['gavetas_b'], np.repeat(M[0][1][..., None], 3, 2)], 1)])).resize((S * 12, S * 8), 0).save(sys.argv[2])
# crânio solto (esqueletos da fila, montes): o mesmo molde em malha; quem cai dentro do olho ou do nariz fica escuro
from skimage.measure import marching_cubes; import fast_simplification as fs
n = 44; G = np.stack(np.meshgrid(*[np.linspace(-1.35, 1.35, n)] * 3, indexing='ij'), -1); D = cranio(G, dict(esp=0, nar=1.1, dente=0, mand=1, furo=None)); P, F, _, _ = marching_cubes(D, 0); P = P / (n - 1) * 2.7 - 1.35
P, F = fs.simplify(P.astype(np.float32), F.astype(np.int32), target_count=210); c = P[F].mean(1); A = np.abs(c[:, 0]); esc = ((np.hypot((A - .285) / .22, (c[:, 1] + .06) / .20) < 1) | (np.hypot(c[:, 0] / .13, (c[:, 1] + .32) / .18) < 1)) & (c[:, 2] > .1); nr = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
if (nr * (c - [0, 0, 0])).sum() < 0: F = F[:, ::-1]
np.savez(OUT + '/cranio.npz', v=P, f=F, e=esc); print('crânio', len(F), 'tri', esc.sum(), 'escuros')
