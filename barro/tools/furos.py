#!/usr/bin/env python3
"""PENTE FINO DO CENÁRIO, parte 2: anda pelo mapa inteiro e olha para todo lado atrás de face que falta (coisa transparente de um lado).
uso: furos.py <solta.npz feito por solta.py> <lugares.json: [[x,y,z]..] de onde se começa a andar> <saida.json> [parte/total]"""
import sys, json, numpy as np, trimesh, collections
from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
import os; AQ = os.path.dirname(os.path.abspath(__file__)); D = os.environ.get('DADOS', AQ + '/../dados'); J = json.load(open(D + '/mundo.json')); B = open(D + '/mundo.bin', 'rb').read()
Z = np.load(sys.argv[1]); T = Z['T'].astype(float); W = Z['W']; TAG = Z['tag']; GR = Z['g']; pa, to = map(int, (sys.argv[4] if len(sys.argv) > 4 else '0/1').split('/'))
def arr(n): o, k, t = J['a'][n]; return np.frombuffer(B, t, k, o)
mk = lambda t: RI(trimesh.Trimesh(t.reshape(-1, 3), np.arange(len(t) * 3).reshape(-1, 3), process=False)); C = arr('col').reshape(-1, 3, 3) / 256.; RC = mk(C)
nrm = lambda t: (lambda n: n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9))(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])); NC, N = nrm(C), nrm(T)
ps = .7; X, Z_ = np.meshgrid(np.arange(-113, 126, ps) + .37, np.arange(-127, 118, ps) + .41, indexing='ij'); o = np.stack([X.ravel(), np.full(X.size, 60.), Z_.ravel()], 1); loc, ir, it = RC.intersects_location(o, np.tile([0, -1., 0], (len(o), 1)), multiple_hits=True); ok = NC[it][:, 1] > .5; P, cel = loc[ok], ir[ok]
h = RC.intersects_first(P + [0, .3, 0], np.tile([0, 1., 0], (len(P), 1))); t = np.where(h >= 0, (C[h, 0, 1] - P[:, 1]), 99); L = RC.intersects_location(P + [0, .3, 0], np.tile([0, 1., 0], (len(P), 1)), multiple_hits=False); up = np.full(len(P), 99.); up[L[1]] = L[0][:, 1] - P[L[1], 1]; P, cel = P[up > 1.5], cel[up > 1.5]
liv = np.ones(len(P), bool) # o corpo do jogador tem .3 de raio: lugar colado na parede não vale
for an in range(12):
    for e in (.5, 1., 1.6): L = RC.intersects_location(P + [0, e, 0], np.tile([np.sin(an * .5236), 0, np.cos(an * .5236)], (len(P), 1)), multiple_hits=False); liv[L[1][np.linalg.norm(L[0] - P[L[1]] - [0, e, 0], axis=1) < .29]] = False
P, cel = P[liv], cel[liv]; nz = Z_.shape[1]; od = np.argsort(cel, kind='stable'); P, cel = P[od], cel[od]; ini = np.searchsorted(cel, np.arange(X.size + nz + 2)); E = []
for d in (1, nz, nz + 1, nz - 1):
    a = np.repeat(np.arange(len(P)), 1); n0, n1 = ini[cel + d], ini[cel + d + 1]; k = n1 - n0; i = np.repeat(a, k); j = np.concatenate([np.arange(x, y) for x, y in zip(n0, n1) if y > x]) if k.sum() else np.zeros(0, int); m = np.abs(P[i, 1] - P[j, 1]) < 2.7; E.append(np.c_[i[m], j[m]])
E = np.concatenate(E); a, b = P[E[:, 0]], P[E[:, 1]]; y = np.maximum(a[:, 1], b[:, 1]); v = np.ones(len(E), bool)
for e in (.6, 1.4): p = np.stack([a[:, 0], y + e, a[:, 2]], 1); q = np.stack([b[:, 0], y + e, b[:, 2]], 1); d = q - p; l = np.linalg.norm(d, axis=1); L = RC.intersects_location(p, d / l[:, None], multiple_hits=False); s = np.full(len(E), 99.); s[L[1]] = np.linalg.norm(L[0] - p[L[1]], axis=1); v &= s > l
dy = b[:, 1] - a[:, 1]; SB = .5 if os.environ.get('PE') else 2.7 # PE=1: só o que se alcança andando (sobe meio metro, cai até 8)
u1, u2 = v & (dy < SB) & (dy > -8), v & (-dy < SB) & (-dy > -8); from scipy.spatial import cKDTree; SE = np.array(json.load(open(sys.argv[2]))); dd, k = cKDTree(P).query(SE); k = np.unique(k[dd < 1.6]); m = len(P); G_ = coo_matrix((np.ones(u1.sum() + u2.sum() + len(k)), (np.r_[E[u1, 0], E[u2, 1], np.full(len(k), m)], np.r_[E[u1, 1], E[u2, 0], k])), (m + 1, m + 1)).tocsr()
from scipy.sparse.csgraph import breadth_first_order; q = breadth_first_order(G_, m, return_predecessors=False); P = P[np.sort(q[q < m])]; os.environ.get('GUARDA') and np.save(os.environ['GUARDA'], P); P = P[pa::to]; print('lugares', len(P), flush=True)
naoceu = lambda o: (o[:, 1] < .4) & (o[:, 2] < 8) & ~((o[:, 0] > 14) & (o[:, 2] < -56) & (o[:, 1] > -8))
BO = np.isin(GR[W], ('duplo', 'jarro')); CT = np.round(T.mean(1), 2); u_, iv = np.unique(CT, axis=0, return_inverse=True); iv = iv.ravel(); so = np.zeros((len(u_), 3)); np.add.at(so, iv, N); cn = np.bincount(iv); BO |= ((so[iv] * N).sum(1) < .3) & (cn[iv] > 1) # face com irmã virada para o outro lado
R = mk(T); CE = T.mean(1); VZ = cKDTree(CE).query(CE, k=24, workers=2)[1]; n = 160; i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** .5) * i; S = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1); r = np.random.default_rng(pa); F = collections.defaultdict(lambda: [0, set(), None, None, 0, 0]); FO = 0
for lo in np.array_split(np.arange(len(P)), max(1, len(P) // 1500)):
    A = np.linalg.qr(r.normal(size=(3, 3)))[0]; d = np.tile(S @ A, (len(lo), 1)); o = np.repeat(P[lo] + [0, 1.6, 0], n, 0); f = R.intersects_first(o, d); g = f >= 0; f_ = np.where(g, f, 0); cs = (N[f_] * d).sum(1); bk = g & (cs > .03) & ~BO[f_]
    x = bk.reshape(-1, n).mean(1) > .30; FO += x.sum(); bk &= ~np.repeat(x, n) # olho dentro de coisa maciça
    k = np.where(bk)[0]; t0 = ((T[f[k], 0] - o[k]) * N[f[k]]).sum(1) / cs[k]; p2 = o[k] + d[k] * (t0 + .004)[:, None]; f2 = R.intersects_first(p2, d[k]); g2 = f2 >= 0; t2 = np.where(g2, ((T[np.where(g2, f2, 0), 0] - p2) * N[np.where(g2, f2, 0)]).sum(1) / np.where(np.abs((N[np.where(g2, f2, 0)] * d[k]).sum(1)) < 1e-6, 1e-6, (N[np.where(g2, f2, 0)] * d[k]).sum(1)), 99); k = k[np.abs(t2) > .12]
    vz = (f < 0) & (naoceu(o) | (d[:, 1] < -.2)) & ~np.repeat(x, n)
    q = VZ[f[k]]; p_ = (o[k] + d[k] * (((T[f[k], 0] - o[k]) * N[f[k]]).sum(1) / cs[k])[:, None])[:, None]; A_, B_, C_ = T[q, 0], T[q, 1], T[q, 2]; cr = lambda u, w: (np.cross(w - u, p_ - u) * N[q]).sum(-1) > -3e-3 # face irmã no mesmo plano, virada para o olho
    den = (np.abs(((p_ - A_) * N[q]).sum(-1)) < .04) & (np.einsum('ijk,ik->ij', N[q], d[k]) < -1e-4) & cr(A_, B_) & cr(B_, C_) & cr(C_, A_); k = k[~den.any(1)]
    for z in np.where(vz)[0]: q = F[-1 - int(o[z, 0] // 6 * 100 + o[z, 2] // 6)]; q[0] += 1; q[1].add(z // n); q[2] = q[2] or np.round(o[z], 1).tolist(); q[3] = q[3] or np.round(o[z] + d[z] * 5, 1).tolist()
    for z, t_ in zip(k, t0[np.isin(np.where(bk)[0], k)]):
        q = F[int(W[f[z]])]; q[0] += 1; w_ = 1 / (1 + abs(t_ - 2.5))
        if w_ > q[4]: q[4] = w_; q[2] = q[3] = None
        q[1].add(z // n + int(lo[0])); q[2] = q[2] or np.round(o[z], 1).tolist(); q[3] = q[3] or np.round(T[f[z]].mean(0), 1).tolist()
json.dump([[q[0], len(q[1]), str(TAG[w]) if w >= 0 else 'VAZIO', q[2], q[3], round(1 / max(q[4], .01), 1)] for w, q in sorted(F.items(), key=lambda x: -x[1][0])], open(sys.argv[3], 'w')); print('coisas vistas pelas costas', len(F), 'olhos dentro de pedra', FO)
