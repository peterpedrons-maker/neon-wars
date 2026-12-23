#!/usr/bin/env python3
"""Copa das árvores de perto: fotos nítidas de raminhos (512 px por ~1,3 m) + onde cada raminho fica na copa do modelo escaneado.
uso: ramos.py <pasta ph> <tmp> <árvore>   (um processo por árvore)   ->  tmp/r_<nome>.npz
     ramos.py junta <tmp> <saida>   ->  ramos.webp ramos.bin ramos.json"""
import sys, os, json, numpy as np
ARG = sys.argv[1:]; NM = ['fir', 'fir2', 'pine', 'sap', 'jac', 'leaf', 'isl']
if ARG[0] == 'junta':
    from PIL import Image
    A = np.zeros((512 * 7, 2048, 4), np.uint8); J = {}; o = 0
    with open(ARG[2] + '/ramos.bin', 'wb') as f:
        for i, n in enumerate(NM):
            z = np.load(f'{ARG[1]}/r_{n}.npz')
            for k in range(4): A[i * 512:i * 512 + 512, k * 512:k * 512 + 512] = z['im'][k]
            R = z['R'].astype(np.float32); f.write(R.tobytes()); J[n] = [o, len(R), *[round(float(v), 3) for v in z['info']]]; o += R.size
    Image.fromarray(A, 'RGBA').save(ARG[2] + '/ramos.webp', quality=84, alpha_quality=85, method=5, exact=True); json.dump(J, open(ARG[2] + '/ramos.json', 'w')); print(J); sys.exit()
sys.argv = [sys.argv[0], ARG[0], ARG[1]]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vegetacao import Model, splat
from scipy.spatial import cKDTree
from scipy import ndimage as ndi
# modelo, nó, materiais, escala no jogo, nº de raminhos, tamanho real (m), folhosa?
T = dict(fir=('fir_tree_01', 'fir_tree_01_a_LOD0', ('twig',), .92, 460, 1.35, 0), fir2=('fir_tree_01', 'fir_tree_01_c_LOD0', ('twig',), .95, 360, 1.3, 0), pine=('pine_tree_01', 'pine_tree_01_a_LOD0', ('twig',), .85, 460, 1.3, 0),
         sap=('fir_sapling_medium', 'fir_sapling_medium_a_LOD0', ('twigs', 'branches'), .9, 260, 1.0, 0), jac=('jacaranda_tree', 'jacaranda_tree_LOD0', ('leaves', 'branches'), .66, 950, 1.55, 1), leaf=('tree_small_02', 'tree_small_02_LOD0', ('leaves', 'branches'), 2.5, 680, 1.45, 1), isl=('island_tree_01', 'island_tree_01_LOD0', ('leaves', 'branches'), 1.6, 480, 1.15, 1))
nm = ARG[2]; k, no, mats, e, NC, tam, folh = T[nm]; m = Model(k); rng = np.random.default_rng(11); S = tam / e
nd = next(x for x in m.g['nodes'] if x.get('name') == no); me = m.g['meshes'][nd['mesh']]; tod = me['primitives']; mn = lambda p: m.g['materials'][p['material']]['name']
def so(ms): me['primitives'] = [p for p in tod if any(mn(p).endswith(s) or '_' + s in mn(p) for s in ms)]
so(mats[:1]); Q, _, _ = m.points(no, 500_000); lo = Q.min(0); ext = np.ptp(Q, 0).max(); v = ext / 48; g = ((Q - lo) / v).astype(int)
D = np.zeros(g.max(0) + 2, np.float32); np.add.at(D, tuple(g.T), 1); D = np.minimum(D / np.percentile(D[D > 0], 70), 1.5); D = ndi.gaussian_filter(D, .8)
up = np.cumsum(D[:, ::-1], 1)[:, ::-1] - D; up = ndi.gaussian_filter(up, (1.5, .5, 1.5)); aoG = np.exp(-up * .26)
cx, cz = np.median(Q[:, 0]), np.median(Q[:, 2]); H = Q[:, 1].max(); y0 = np.percentile(Q[:, 1], .5); rh = np.percentile(np.hypot(Q[:, 0] - cx, Q[:, 2] - cz), 97)
def fora(p):  # direção de crescimento do raminho
    r = np.array([p[0] - cx, 0, p[2] - cz]); d = np.linalg.norm(r) / rh; r /= np.linalg.norm(r) + 1e-6; t = (p[1] - y0) / (H - y0)
    o = r + np.array([0, (.15 + 1.1 * t * t) if folh else (-.22 + .9 * max(0, t - .75) * 4), 0]); return o / np.linalg.norm(o), d, t
# --- fotos: vários recortes, fica com os 4 melhores
so(mats[:1] if folh else mats); cand = []; ex = Q[np.hypot(Q[:, 0] - cx, Q[:, 2] - cz) > rh * .5]
def foto(c0, R, n, ss):
    P, C, N = m.points(no, n, clip=lambda c: np.abs(c - c0).max(1) < S * .72)
    if len(P) < 5000: return None
    q = (P - c0) @ R.T; a = np.arctan2(q[:, 1], q[:, 0]); bor = S * (.44 + .035 * np.sin(a * 3 + 1) + .025 * np.sin(a * 7)); s = (np.hypot(q[:, 0], q[:, 1] * .96) < bor) & (np.abs(q[:, 2]) < S * (.13 if nm == 'jac' else .34 if folh else .30))
    if s.sum() < 3000: return None
    im, _ = splat((P - c0)[s], C[s], N[s], R, [-S / 2, S / 2, -S / 2, S / 2], (512 // (3 - ss),) * 2, ss, occl=.5); im = np.asarray(im).copy(); al = im[..., 3]; al[:2] = al[-2:] = 0; al[:, :2] = al[:, -2:] = 0; return im
for _ in range(18):
    p = ex[rng.integers(len(ex))]; o, d, t = fora(p); c0 = p - o * S * .28; z = np.array([0, 1., 0]) + rng.normal(0, .35, 3); z -= o * (z @ o); z /= np.linalg.norm(z); R = np.stack([np.cross(o, z), o, z]).astype(np.float32); im = foto(c0, R, 350_000, 1)
    if im is None: continue
    al = im[..., 3] > 60; h = al.shape[0]; quad = [al[a:a + h // 2, b:b + h // 2].mean() for a in (0, h // 2) for b in (0, h // 2)]; cand.append((abs(al.mean() - (.40 if folh else .44)) + (max(quad) - min(quad)) * .35, al.mean(), c0, R))
cand.sort(key=lambda t: t[0]); ims = []; ch = []
for _, _, c0, R in cand[:4]:
    im = np.clip(foto(c0, R, 5_000_000, 2), 0, 255).astype(np.uint8); im[..., :3] = np.clip(im[..., :3] * (np.array([.80, 1.16, .74]) if nm == 'pine' else 1), 0, 255); w = im[..., 3] > 60; ch.append(round(float(w.mean()), 2)); ix = ndi.distance_transform_edt(~w, return_distances=False, return_indices=True); im[..., :3] = im[..., :3][ix[0], ix[1]]; ims.append(im)
print(nm, 'candidatos', len(cand), 'cheio', ch)
# --- posições: amostragem espaçada, com mais raminhos na casca da copa
q = Q[rng.permutation(len(Q))[:60000]]; rr = np.hypot(q[:, 0] - cx, q[:, 2] - cz); a, b = .02 * S, 2 * S
def poe(d):
    t = cKDTree(q); viv = np.ones(len(q), bool); L = []
    for i in range(len(q)):
        if viv[i]: L.append(i); viv[t.query_ball_point(q[i], d)] = False
        if len(L) > NC * 2: break
    return L
for _ in range(9):
    d = (a + b) / 2; L = poe(d)
    if len(L) > NC: a = d
    else: b = d
L = poe(b); R = []
for i in L:
    p = q[i]; o, d, t = fora(p); o = o + rng.normal(0, .30 if folh else .16, 3); o /= np.linalg.norm(o); z = rng.normal(0, .55, 3) + np.array([0, .75 if folh else 1., 0]) + .35 * fora(p)[0]; z -= o * (z @ o); z /= np.linalg.norm(z); gi = np.clip(((p - lo) / v).astype(int), 0, np.array(aoG.shape) - 1); s = S * (.78 + .5 * rng.random())
    if not folh: s *= .62 + .55 * (1 - t) ** .7
    R.append([*(p - o * s * .18), *o, *z, float(aoG[tuple(gi)]) * (.55 + .45 * min(1, d)), rng.integers(4), s])
R = np.array(R)[rng.permutation(len(R))]; np.savez(f'{ARG[1]}/r_{nm}.npz', im=np.array(ims), R=R, info=np.array([H, rh, cx, y0, cz])); print(nm, 'raminhos', len(R), 'S', S)
