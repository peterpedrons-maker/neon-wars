#!/usr/bin/env python3
"""PENTE FINO DO CENÁRIO: monta o mapa (sem a luz) e procura o que está solto no ar.
uso: solta.py <pasta int> <saida.json> [folga em metros]
Junta tudo que se encosta em peças; o que não encosta em nada grande está flutuando. Acusa também chama sem nada embaixo ou atrás dela."""
import sys, os, json, re, numpy as np
INT, SAI = sys.argv[1:3]; FOLGA = float(sys.argv[3]) if len(sys.argv) > 3 else .10
AQUI_ = os.path.dirname(os.path.abspath(__file__)); src = open(AQUI_ + '/mundo.py').read(); src = src[:src.index("# ================================================================== LUZ\n")]
sys.argv = ['mundo.py', INT, '/dev/null']; TAGS = []; TT = {}
def marca():
    f = sys._getframe(2); r = []
    while f: r.append((f.f_code.co_name, f.f_lineno, f.f_globals.get('ETAPA', '-') if f.f_code.co_name == '<module>' else '')); f = f.f_back
    m = [x for x in r if x[0] == '<module>']; m = m[0]; fn = [x[0] for x in r[:r.index(m)] if x[0] not in ('quads', 'poe', '<listcomp>', '<lambda>', '<genexpr>')]
    return f"{m[2]}:{m[1]}:{'<'.join(dict.fromkeys(fn))[:60]}"
a = "    P = np.asarray(P, float); n = len(P)\n"; assert a in src; src = src.replace(a, a + "    _reg(P, g, luz) if n else None\n", 1); REG = []
def _reg(P, g, luz): REG.append((P.copy(), g, marca()))
g_ = dict(_reg=_reg, __name__='__main__', __file__=AQUI_ + '/mundo.py'); exec(compile(src, 'mundo.py', 'exec'), g_)
BOAS = ('mundo', 'duplo', 'segredo', 'tampa', 'jarro'); REG = [r for r in REG if r[1] not in ('longe', 'cidade', 'invisivel', 'torre')]
REG = [r for r in REG if not np.isnan(r[0]).any()]; T = np.concatenate([r[0] for r in REG]).astype(np.float32); W = np.concatenate([np.full(len(r[0]), i) for i, r in enumerate(REG)]); print('triângulos', len(T), 'chamadas', len(REG))
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree
u, i = np.unique(np.round(T.reshape(-1, 3) / .01).astype(np.int64), axis=0, return_inverse=True); i = i.ravel().reshape(-1, 3); n = len(u)
c = connected_components(coo_matrix((np.ones(len(i) * 2), (np.r_[i[:, 0], i[:, 1]], np.r_[i[:, 1], i[:, 2]])), (n, n)), directed=False)[1][i[:, 0]]
# amostras de cada triângulo a cada ~9 cm
e = np.maximum(np.linalg.norm(T[:, 1] - T[:, 0], axis=1), np.maximum(np.linalg.norm(T[:, 2] - T[:, 0], axis=1), np.linalg.norm(T[:, 2] - T[:, 1], axis=1))); k = np.clip(np.ceil(e / .09), 1, 40).astype(int); S, SC = [], []
for q in np.unique(k):
    w = np.where(k == q)[0]; a, b = np.meshgrid(np.arange(q + 1), np.arange(q + 1), indexing='ij'); m = a + b <= q; a, b = a[m] / q, b[m] / q
    S.append((T[w, 0][:, None] + (T[w, 1] - T[w, 0])[:, None] * a[None, :, None] + (T[w, 2] - T[w, 0])[:, None] * b[None, :, None]).reshape(-1, 3)); SC.append(np.repeat(c[w], len(a)))
S = np.concatenate(S); SC = np.concatenate(SC); _, d = np.unique(np.c_[np.round(S / .045).astype(np.int64), SC], axis=0, return_index=True); S, SC = S[d], SC[d]; print('amostras', len(S))
ar = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2; A = np.bincount(c, ar); KT = cKDTree(S); m = c.max() + 1; pq = np.where(A[SC] < 60)[0]; I, J = [], []
for lote in np.array_split(pq, max(1, len(pq) // 200000)):
    D, K = KT.query(S[lote], k=12, distance_upper_bound=FOLGA, workers=-1)
    ok = np.isfinite(D); a = np.repeat(SC[lote][:, None], 12, 1)[ok]; b = SC[K[ok]]; z = a != b; I.append(a[z]); J.append(b[z])
I, J = np.concatenate(I), np.concatenate(J); C2 = connected_components(coo_matrix((np.ones(len(I)), (I, J)), (m, m)), directed=False)[1]; cc = C2[c]; AR = np.bincount(cc, ar); out = []
AG = [(a['y'], a['x0'], a['z0'], a['x0'] + a['p'] * a['nx'], a['z0'] + a['p'] * a['nz']) for a in json.load(open(AQUI_ + '/../dados/mundo.json'))['agua']] # quem está com o pé na água boia ou afunda, não flutua
boia = lambda a, b: any(x0 <= (a[0] + b[0]) / 2 <= x1 and z0 <= (a[2] + b[2]) / 2 <= z1 and a[1] < y + .1 and b[1] > y - 9 for y, x0, z0, x1, z1 in AG)
for z in np.where((AR < 60) & (AR > .02))[0]:
    w = np.where(cc == z)[0]; P = T[w].reshape(-1, 3)
    if boia(P.min(0), P.max(0)): continue
    t = [REG[q][2] for q in np.unique(W[w])]; out.append(dict(area=round(float(AR[z]), 2), min=P.min(0).round(2).tolist(), max=P.max(0).round(2).tolist(), de=sorted(set(t))[:5]))
D, _ = KT.query([x['p'] for x in g_['CHAMA']]); ch = [dict(t=x['t'], p=np.round(x['p'], 2).tolist(), d=round(float(d_), 2)) for x, d_ in zip(g_['CHAMA'], D) if d_ > (.75 if x['t'] == 'brilho' else .35)]
json.dump(dict(solto=out, chama=ch), open(SAI, 'w')); print('peças soltas', len(out), 'chamas sem apoio', len(ch))
np.savez(SAI.replace('.json', '.npz'), T=T, W=W, tag=np.array([r[2] for r in REG]), g=np.array([r[1] for r in REG]))
