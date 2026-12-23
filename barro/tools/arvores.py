#!/usr/bin/env python3
"""Árvores escaneadas -> malha leve: tronco/galhos reduzidos + copa em "nuvem de cartões" (cada cartão é a foto daquele pedaço da copa).
uso: arvores.py <pasta ph> <pasta tmp> <árvore>   (uma por processo)   ->  tmp/<nome>.npz ; depois arvores_junta.py"""
import sys, os, numpy as np
sys.argv, ARG = [sys.argv[0], sys.argv[1], sys.argv[2]], sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vegetacao import Model, splat
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
# nome: (modelo, nó, materiais da copa, nº de grupos, px por metro, achata y)
T = dict(fir=('fir_tree_01', 'fir_tree_01_a_LOD0', ('twig', 'dead', 'bark'), 46, 92, 1.9), fir2=('fir_tree_01', 'fir_tree_01_c_LOD0', ('twig', 'dead', 'bark'), 26, 92, 1.9), pine=('pine_tree_01', 'pine_tree_01_a_LOD0', ('twig', 'dead', 'bark'), 44, 84, 1.7),
         sap=('fir_sapling_medium', 'fir_sapling_medium_a_LOD0', ('twigs', 'branches', 'dead'), 30, 110, 1.9), jac=('jacaranda_tree', 'jacaranda_tree_LOD0', ('leaves', 'branches'), 62, 44, 1.25), leaf=('tree_small_02', 'tree_small_02_LOD0', ('leaves', 'branches'), 34, 150, 1.), isl=('island_tree_01', 'island_tree_01_LOD0', ('leaves', 'branches'), 34, 150, 1.))
nm = ARG[2]; k, no, mats, K, dens, ey = T[nm]; m = Model(k); rng = np.random.default_rng(5)
nd = next(x for x in m.g['nodes'] if x.get('name') == no); me = m.g['meshes'][nd['mesh']]; tod = me['primitives']
me['primitives'] = [p for p in tod if any(m.g['materials'][p['material']]['name'].endswith(s) or ('_' + s) in m.g['materials'][p['material']]['name'] for s in mats)]
print(nm, [m.g['materials'][p['material']]['name'] for p in me['primitives']])
P, C, N = m.points(no, 7_000_000); me['primitives'] = tod
# céu visível: profundidade ótica acima de cada ponto (grade de voxels)
lo = P.min(0); ext = np.ptp(P, 0).max(); v = ext / 56; g = ((P - lo) / v).astype(int); D = np.zeros(g.max(0) + 2, np.float32); np.add.at(D, tuple(g[::7].T), 1); D = np.minimum(D / np.percentile(D[D > 0], 70), 1.5); D = ndi.gaussian_filter(D, .8); up = np.cumsum(D[:, ::-1], 1)[:, ::-1] - D; up = ndi.gaussian_filter(up, (1.6, .5, 1.6)); ao = np.exp(-up * .30)[tuple(g.T)]
c0 = np.array([np.median(P[:, 0]), (P[:, 1].min() + P[:, 1].max()) / 2, np.median(P[:, 2])]); C = C * (.50 + .62 * ao[:, None])
S = P * np.array([1, ey, 1], np.float32); q = S[rng.integers(0, len(S), 40000)]; ce = q[rng.integers(0, len(q), K)]
for _ in range(25):
    i = cKDTree(ce).query(q)[1]
    for j in range(K):
        s = q[i == j]; ce[j] = s.mean(0) if len(s) else q[rng.integers(len(q))]
ic = cKDTree(ce).query(S, workers=2)[1]; R = []; im = []
H = P[:, 1].max(); rh = np.percentile(np.hypot(P[:, 0] - c0[0], P[:, 2] - c0[2]), 97)
for j in range(K):
    s = np.flatnonzero(ic == j)
    if len(s) < 3000: continue
    p = P[s]; o = p.mean(0); d = p - o; w, V = np.linalg.eigh(np.cov(d[::5].T)); a1, a2, a3 = V[:, 2], V[:, 1], V[:, 0]; vis = float(ao[s].mean())
    out = np.array([o[0] - c0[0], 0, o[2] - c0[2]]); out /= np.linalg.norm(out) + 1e-6
    for z, x in ((a3, a1), (a2, a1)):
        if z @ (out + [0, .6, 0]) < 0: z = -z
        y = np.cross(z, x); Q = np.stack([x, y, z]).astype(np.float32); e = d @ Q.T; bx = [*np.percentile(e[:, 0], [.3, 99.7]), *np.percentile(e[:, 1], [.3, 99.7])]; W, L = bx[1] - bx[0], bx[3] - bx[2]
        px = [int(np.clip(round(t * dens / 8) * 8, 24, 232)) for t in (W, L)]; t = s if len(s) < 700000 else rng.choice(s, 700000, False)
        c, _ = splat(P[t] - o, C[t], N[t], Q, bx, px, 2, occl=.35); al = c[..., 3]; al[:1] = al[-1:] = 0; al[:, :1] = al[:, -1:] = 0
        if al.mean() < 6: continue
        im.append(c.astype(np.uint8)); R.append([*o, *x, *y, *bx, vis])
np.savez(f'{ARG[1]}/{nm}.npz', R=np.array(R, np.float32), tam=np.array([[i.shape[1], i.shape[0]] for i in im]), px=np.concatenate([i.reshape(-1, 4) for i in im]), info=np.array([H, rh, *c0]))
print(nm, 'cartões', len(R), 'Mpx', sum(i.shape[0] * i.shape[1] for i in im) / 1e6, 'H', H, 'raio', rh)
