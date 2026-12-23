#!/usr/bin/env python3
"""Capacete integral de downhill, óculos e lente. Cada peça é uma malha própria (casco, borracha, viseira, grades...) para a divisa entre cores ser um encaixe de verdade, sem serrilhado.
Troca as peças 'integral', 'oculos' e 'lente' dentro de modelos.bin/json. uso: capacete.py <pasta assets>"""
import sys, json, numpy as np
from skimage.measure import marching_cubes
import fast_simplification as fs
A = sys.argv[1]; J = json.load(open(A + '/modelos.json')); B = open(A + '/modelos.bin', 'rb').read(); Q = J['q']
PRETO, TINTA, TINTA2, METAL = range(4)
ler = lambda k: np.frombuffer(B, J['a'][k][2], J['a'][k][1], J['a'][k][0])
C = ler('cabeca')[:3].astype(float)
def cap(P, a, b, r0, r1=None, ex=1., ey=1.):
    a, b = np.array(a, float), np.array(b, float); s = np.array([1 / ex, 1 / ey, 1]); p, A_, B_ = P * s, a * s, b * s; d = B_ - A_; t = np.clip(((p - A_) @ d) / (d @ d), 0, 1); r1 = r0 if r1 is None else r1
    return np.linalg.norm(p - A_ - t[..., None] * d, axis=-1) - (r0 + (r1 - r0) * t)
def poli(P, pts, r, **k): return np.minimum.reduce([cap(P, pts[i], pts[i + 1], r[i] if np.ndim(r) else r, r[i + 1] if np.ndim(r) else r, **k) for i in range(len(pts) - 1)])
def ell(P, c, r):
    r = np.array(r); q = (P - np.array(c)) / r; k0 = np.linalg.norm(q, axis=-1); k1 = np.linalg.norm(q / r, axis=-1); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def box(P, c, h, r=.004): q = np.abs(P - np.array(c)) - np.array(h) + r; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def su(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -su(-a, -b, k)
def malha(f, lo, hi, res, tris):
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / res).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * res for i in range(3)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = np.empty(n, np.float32)
    for i in range(0, n[0], 24): D[i:i + 24] = f(P[i:i + 24])
    V, F, _, _ = marching_cubes(D, 0); V = V * res + lo; F = F[:, ::-1]
    # assenta os vértices na superfície exata (tira o degrau do marching cubes)
    for _ in range(3):
        e = 5e-4; d = f(V); g = np.stack([(f(V + np.eye(3)[i] * e) - f(V - np.eye(3)[i] * e)) / (2 * e) for i in range(3)], -1); l = (g * g).sum(-1); V = V - np.clip(d / np.maximum(l, .2), -res * .4, res * .4)[:, None] * g
    if len(F) > tris: V, F = fs.simplify(V.astype(np.float32), F.astype(np.int32), target_count=tris, agg=2)
    e = 6e-4; N = np.stack([f(V + np.eye(3)[i] * e) - f(V - np.eye(3)[i] * e) for i in range(3)], -1); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    if np.einsum('ij,ij->i', np.cross(b - a, c - a), N[F].mean(1)).sum() < 0: F = F[:, ::-1]
    return V, F, N
XA = lambda P: np.concatenate([np.abs(P[..., :1]), P[..., 1:]], -1)
# ---- casco (tudo relativo ao centro do crânio C)
def cheio(p):
    X = XA(p); s = ell(p, [0, .012, -.012], (.129, .140, .153)); s = su(s, ell(p, [0, -.040, -.030], (.125, .108, .136)), .05)
    s = su(s, poli(X, [[.098, -.070, -.02], [.100, -.092, .060], [.070, -.104, .135], [.026, -.108, .178], [0, -.108, .184]], [.030, .0265, .0225, .0205, .0205], ey=1.55), .034)       # queixeira
    s = su(s, cap(X, [.034, .147, .045], [.030, .128, -.105], .010, .006), .022)                                                                                                        # nervuras do topo
    s = su(s, cap(X, [.098, .030, -.070], [.062, .048, -.142], .010, .012), .03)                                                                                                        # aba traseira
    return s
fundo = lambda p: -(p[..., 1] + .134 + .20 * np.minimum(p[..., 2] + .02, 0))
porta = lambda p: box(p, [0, -.0085 + 0, .285], (.30, .0535, .245), .034) + .10 * 0
FEN = [([.052, -.098, .176], [.030, -.099, .200], .0085), ([.094, -.092, .100], [.078, -.097, .142], .0078), ([.030, .118, .095], [.036, .140, .058], .0085), ([.050, .118, -.075], [.044, .098, -.115], .0088), ([.0, -.098, .200], [.010, -.098, .200], .0085)]
def fendas(p): X = XA(p); return np.minimum.reduce([cap(X, a, b, r, ey=1.25 if a[1] < 0 else 1.) for a, b, r in FEN])
def casco(P):
    p = P - C; s = smax(cheio(p), fundo(p), .006); s = smax(s, -porta(p), .007); return smax(s, -fendas(p), .004)
def borracha(P):                   # friso em volta da abertura e da borda de baixo
    p = P - C; s = cheio(p); a = np.sqrt(np.maximum(0, s + .001) ** 2 + 0 + porta(p) ** 2 + np.minimum(s + .001, 0) ** 2) - .0036; b = np.sqrt((s + .0015) ** 2 + fundo(p) ** 2) - .0040; return np.minimum(a, b)
def forro(P):                      # espuma: fecha por baixo e em volta dos óculos
    p = P - C; s = cheio(p) + .013; f = np.maximum(s, -(p[..., 1] + .139 + .20 * np.minimum(p[..., 2] + .02, 0))); return smax(f, p[..., 2] - .118, .01)
def grades(P): p = P - C; return np.maximum(fendas(p) - .002, np.abs(cheio(p) + .0075) - .0025)
def viseira(P):
    p = P - C; x, y, z = p[..., 0], p[..., 1], p[..., 2]; t = np.clip((z - .045) / .205, 0, 1); yv = .121 + .034 * t - .014 * t * t - (3.6 - 1.4 * t) * x * x + .0065 * np.exp(-(x / .017) ** 2) * (1 - .3 * t) - .0045 * np.exp(-((np.abs(x) - .046) / .014) ** 2)
    larg = .101 - .020 * t; d = np.abs(y - yv) * .93 - .0026; d = smax(d, np.abs(x) - larg, .004); d = smax(d, z - (.252 - 2.7 * x * x), .004); d = smax(d, .058 + 1.5 * x * x * 0 - z, .004)
    X = XA(p) * np.array([1, 0, 1]); fu = cap(X, [.050, 0, .150], [.042, 0, .198], .0085); return smax(d, -fu, .003)
def parafuso(P): X = XA(P - C); return np.minimum(np.abs(np.linalg.norm(X - np.array([.0935, .0885, .078]), axis=-1)) - .0085, np.linalg.norm(X - np.array([.1255, -.050, .012]), axis=-1) - .0065)
def correia(P): p = P - C; s = cheio(p); return smax(np.abs(s - .0012) - .0014, smax(np.abs(p[..., 1] - .004 + .10 * p[..., 2]) - .0205, p[..., 2] - .058, .003), .0015)
# ---- óculos: moldura e lente seguem um cilindro que preenche a abertura
CG = np.array([0, -.0085, 0.])
sup = lambda p: ell(p, [0, -.012, -.004], (.1235, .150, .1555))
def janela(p, h, w): x, y = p[..., 0], p[..., 1] + .0085; q = np.stack([np.abs(x) - w + .030, np.abs(y - .010 * np.exp(-(x / .022) ** 2) * (y < 0)) - h + .030], -1); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - .030
def oculos(P): p = P - C; s = np.abs(sup(p) + .004) - .0075; d = smax(s, janela(p, .0520, .1130), .005); d = smax(d, -janela(p, .0365, .0860), .004); return smax(d, .02 - p[..., 2], .002)
def lente(P): p = P - C; return smax(smax(np.abs(sup(p) + .0015) - .0016, janela(p, .0400, .0895), .0015), .02 - p[..., 2], .002)
CX = (C - [.17, .19, .19], C + [.17, .20, .27]); novo = {}
def junta(nome, partes):
    V, F, N, M, o = [], [], [], [], 0
    for f, m, res, tr in partes: v, t, n = malha(f, *CX, res, tr); V.append(v); F.append(t + o); N.append(n); M.append(np.full(len(v), m)); o += len(v); print(nome, f.__name__, len(v), len(t), (v.min(0) - C).round(3), (v.max(0) - C).round(3), flush=True)
    V, F, N, M = map(np.concatenate, (V, F, N, M)); assert len(V) < 65536; novo[nome + '.pos'] = np.round(V * Q).astype('i2').ravel(); novo[nome + '.nor'] = np.round(N * 127).astype('i1').ravel(); novo[nome + '.mat'] = M.astype('u1'); novo[nome + '.idx'] = F.astype('u2').ravel()
junta('integral', [(casco, TINTA, .0030, 8000), (borracha, PRETO, .0020, 3600), (forro, PRETO, .0045, 1200), (grades, PRETO, .0022, 900), (viseira, TINTA2, .0021, 3000), (parafuso, METAL, .0026, 500), (correia, PRETO, .0016, 1600)])
junta('oculos', [(oculos, PRETO, .0026, 2200)]); junta('lente', [(lente, PRETO, .0020, 1200)])
# ---- disco de freio inteiro (o antigo era um anel tracejado): anel ondulado com furos e seis braços finos
def disco():
    DISCO = 7; V = ler('roda.pos').reshape(-1, 3) / Q; N = ler('roda.nor').reshape(-1, 3); M = ler('roda.mat'); F = ler('roda.idx').reshape(-1, 3).astype(int); F = F[~np.all(M[F] == DISCO, 1)]; u, inv = np.unique(F, return_inverse=True); V, N, M, F = V[u], N[u], M[u], inv.reshape(-1, 3); vs, ns, fs_, o = [V], [N], [F], len(V); seg = 96
    def fita(P, tri, nx):
        nonlocal o
        P = np.array(P, float); vs.append(P); ns.append(np.tile([nx * 127, 0, 0], (len(P), 1))); fs_.append(np.array(tri) + o); o += len(P)
    a = np.arange(seg) * 2 * np.pi / seg; r0, r1, r2, r3 = .0745, .0815, .0915, .0985 + .0014 * np.cos(a * 12)
    for x, nx in ((.0405, 1), (.0385, -1)):
        P = [[x, r * np.cos(t), r * np.sin(t)] for k, t in enumerate(a) for r in (r0, r1, r2, r3[k])]; T = []
        for i in range(seg):
            for b in range(3):
                if b == 1 and i % 4 == 0: continue            # furos de refrigeração
                p, q, r, s = i * 4 + b, i * 4 + b + 1, (i + 1) % seg * 4 + b, (i + 1) % seg * 4 + b + 1; T += [[p, q, r], [q, s, r]] if nx > 0 else [[p, r, q], [q, r, s]]
        fita(P, T, nx)
        for i in range(6):
            t = i * np.pi / 3; p, q = np.array([x, .020 * np.cos(t), .020 * np.sin(t)]), np.array([x, .0765 * np.cos(t + .45), .0765 * np.sin(t + .45)]); d = q - p; n = np.cross(d, [1, 0, 0]); n = n / np.linalg.norm(n) * .0034; fita([p - n, p + n, q + n, q - n], [[0, 1, 2], [0, 2, 3]] if nx < 0 else [[2, 1, 0], [3, 2, 0]], nx)
    V, N, F = np.concatenate(vs), np.concatenate(ns), np.concatenate(fs_); M = np.concatenate([M, np.full(len(V) - len(M), DISCO)]); novo['roda.pos'] = np.round(V * Q).astype('i2').ravel(); novo['roda.nor'] = N.astype('i1').ravel(); novo['roda.mat'] = M.astype('u1'); novo['roda.idx'] = F.astype('u2').ravel(); print('roda', len(V), len(F))
disco()
buf = bytearray(); man = {}
for k, (o, n, t) in J['a'].items():
    a = novo[k] if k in novo else ler(k)
    while len(buf) % 4: buf.append(0)
    man[k] = [len(buf), int(a.size), t]; buf.extend(np.ascontiguousarray(a, t).tobytes())
J['a'] = man; open(A + '/modelos.bin', 'wb').write(buf); json.dump(J, open(A + '/modelos.json', 'w'), separators=(',', ':')); print(len(buf) // 1024, 'KB')
