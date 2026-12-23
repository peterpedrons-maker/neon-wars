#!/usr/bin/env python3
"""Torcida: corpos vestidos (os mesmos do ciclista) posados, com a pele fotografada passada para os vértices. Dois níveis de detalhe por pessoa.
mat: 0 pele, 1 camisa, 2 calça, 3 cabelo, 4 tênis, 5 boné/gorro, 6 olho, 7 celular. uso: torcida.py <pasta assets>"""
import sys, json, numpy as np
from PIL import Image
import fast_simplification as fs
from scipy.spatial import cKDTree
A = sys.argv[1]; J = json.load(open(A + '/humano.json')); B = open(A + '/humano.bin', 'rb').read(); q = J['q']; BN = J['bones']; PAR = J['par']; ib = BN.index
ler = lambda k: np.frombuffer(B, J['a'][k][2], J['a'][k][1], J['a'][k][0])
img = lambda n: np.asarray(Image.open(f'{A}/{n}.webp').convert('RGB'), np.float32) / 255
def amostra(im, uv): h, w = im.shape[:2]; x = np.clip(uv[:, 0] % 1 * w, 0, w - 1).astype(int); y = np.clip((1 - uv[:, 1] % 1) * h, 0, h - 1).astype(int); return im[y, x]
def normais(V, F):
    _, u, inv = np.unique(np.round(V, 5), axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); G = inv[F]; W = V[u]; n = np.cross(W[G[:, 1]] - W[G[:, 0]], W[G[:, 2]] - W[G[:, 0]]); N = np.zeros_like(W)
    for i in range(3): np.add.at(N, G[:, i], n)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); return N[inv]
def giro(a, b): # menor rotação de a para b
    a, b = a / np.linalg.norm(a), np.array(b, float) / np.linalg.norm(b); v = np.cross(a, b); c = a @ b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + c + 1e-6)
def eul(x, y, z): x, y, z = np.radians([x, y, z]); cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z); return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]) @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
# pose: braço/antebraço (direção, x para fora do corpo), tronco e cabeça em graus
CIMA = ((.32, .93, .12), (.10, .98, .15)); BAIXO = ((.20, -.97, -.04), (.14, -.95, .26)); CINT = ((.62, -.76, -.18), (-.74, -.50, .44)); PALMA = ((.34, -.72, .60), (-.62, .32, .72)); FOTO = ((.34, -.55, .76), (-.42, .72, .55)); SOCO = ((.62, .55, .30), (.05, .96, .26)); BOCA = ((.52, -.42, .74), (-.60, .70, .30))
POSES = [('m', CIMA, SOCO, (-6, 0, 0), (-8, 6, 0), .52, 'cabelo'), ('f', SOCO, BAIXO, (0, 6, 3), (0, 10, 0), .97, 'cabelo'), ('m', PALMA, PALMA, (6, 0, 0), (4, 0, 0), .97, 'bone'), ('f', FOTO, FOTO, (0, 0, 0), (4, 0, 0), .97, 'gorro'), ('m', BAIXO, BAIXO, (0, -6, 0), (0, 12, 0), .55, 'bone'), ('f', CINT, SOCO, (0, 0, -3), (0, -8, 0), .55, 'cabelo'), ('m', BOCA, BOCA, (12, 0, 0), (-8, 0, 0), .97, 'gorro'), ('f', CIMA, CIMA, (-8, 0, 0), (-10, 0, 0), .97, 'bone')]
def pessoa(sx, bL, bR, tr, cab, calca, topo):
    P = ler(sx + '.pos').reshape(-1, 3) / q; R = ler(sx + '.joints').reshape(-1, 3).astype(float); nb = len(BN); G = [np.eye(3)] * nb; Tq = eul(*tr); 
    for b in ('spine', 'chest', 'clavL', 'clavR'): G[ib(b)] = Tq
    G[ib('neck')] = Tq @ eul(*(np.array(cab) * .4)); G[ib('head')] = Tq @ eul(*cab)
    for s, k, (u, f) in (('L', 1, bL), ('R', -1, bR)):
        m = np.array([k, 1, 1.]); a, e, h = R[ib('arm' + s)], R[ib('fore' + s)], R[ib('hand' + s)]; G[ib('arm' + s)] = Tq @ giro(e - a, np.array(u) * m); G[ib('fore' + s)] = G[ib('hand' + s)] = Tq @ giro(h - e, np.array(f) * m)
        if u[1] > .3: G[ib('clav' + s)] = Tq @ eul(0, 0, 16 * k)
    Jp = np.zeros_like(R)
    for i in range(nb): Jp[i] = R[i] if PAR[i] < 0 else G[PAR[i]] @ (R[i] - R[PAR[i]]) + Jp[PAR[i]]
    GA = np.array(G)
    def pele_(V, si, sw): w = sw / sw.sum(1, keepdims=True); o = 0
    def posa(V, si, sw):
        w = sw.astype(float) / sw.sum(1, keepdims=True); o = np.zeros_like(V)
        for k in range(4): b = si[:, k]; o += w[:, k:k + 1] * (np.einsum('nij,nj->ni', GA[b], V - R[b]) + Jp[b])
        return o
    osso = lambda k: (ler(k + '.si').reshape(-1, 4).astype(int), ler(k + '.sw').reshape(-1, 4)); L = []; rig = lambda n, b: (np.full((n, 4), b), np.tile([255, 0, 0, 0], (n, 1)))
    # pele: sob a roupa entra; braços até a manga, pernas até a barra
    r = ler('pele.ref'); V = P[r]; F = ler('pele.idx').reshape(-1, 3).astype(int); si, sw = osso('pele'); N = normais(V, F); cor = amostra(img(f'pele_{sx}_cauc'), ler('pele.uv').reshape(-1, 2)); hd = R[ib('head')]
    X = np.abs(V[:, 0]); a, e, h = R[ib('armL')], R[ib('foreL')], R[ib('handL')]; hip, kn, an = R[ib('thighL')], R[ib('calfL')], R[ib('footL')]
    br = np.isin(si, [ib(b) for b in ('armL', 'foreL', 'handL', 'armR', 'foreR', 'handR')]) * sw; bt = br.sum(1) / 255 > .5; lb = np.linalg.norm(e - a) + np.linalg.norm(h - e); ta = np.linalg.norm(np.stack([X, V[:, 1], V[:, 2]], -1) - a, axis=1) / lb; tl = np.where(V[:, 1] > kn[1], (hip[1] - V[:, 1]) / (hip[1] - kn[1]) * .5, .5 + (kn[1] - V[:, 1]) / (kn[1] - an[1]) * .5); cob = np.where(bt, ta < .36, np.where(V[:, 1] < hip[1] + .05, tl < calca - .04, V[:, 1] < hd[1] - .13)); V = V - N * (.016 * cob)[:, None]; F = F[~cob[F].all(1)]
    cabm = (np.isin(si, [ib('head')]) * sw).sum(1) / 255 > .6; fh = cabm[F].all(1); vp = posa(V, si, sw); L += [(vp, F[fh], cor, 0, 1.25, None), (vp, F[~fh], cor, 0, .8, None)]
    # mãos: malha da luva, com cor de pele
    r = ler('luva.ref'); L.append((posa(P[r], *osso('luva')), ler('luva.idx').reshape(-1, 3).astype(int), amostra(img(f'pele_{sx}_cauc'), ler('luva.uv').reshape(-1, 2)), 0, .5, None))
    for nm, m, lim, k in (('camisa', 1, .40, 0), ('calca', 2, calca, 1)):
        V = ler(f'{nm}.{sx}.pos').reshape(-1, 3) / q; t = ler(f'{nm}.{sx}.t').reshape(-1, 2)[:, k]; F = ler(nm + '.idx').reshape(-1, 3).astype(int); F = F[(t[F] < lim).all(1)]; V = V + normais(V, F) * (.006 if m == 1 else .003); V[:, 1] -= .012 * (m == 1) * (t < .02); L.append((posa(V, *osso(nm)), F, np.ones((len(V), 3)), m, 1., None))
    def peca(nm): r, w, o = ler(nm + '.r').reshape(-1, 3), ler(nm + '.w').reshape(-1, 3), ler(nm + '.o').reshape(-1, 3); return o + (P[r] * w[..., None]).sum(1), ler(nm + '.idx').reshape(-1, 3).astype(int), ler(nm + '.uv').reshape(-1, 2)
    V, F, uv = peca('tenis'); L.append((posa(V, *osso('tenis')), F, np.clip(amostra(img('tenis'), uv) * 1.6, 0, 1), 4, .45, None))
    V, F, uv = peca('olhos'); cx = np.where(V[:, 0] > 0, V[V[:, 0] > 0, 0].mean(), V[V[:, 0] < 0, 0].mean()); cy = V[:, 1].mean(); d = np.hypot(V[:, 0] - cx, V[:, 1] - cy); L.append((posa(V, *rig(len(V), ib('head'))), F, np.where((d < .0062)[:, None], .03, .55) * np.ones((len(V), 3)), 6, .12, None))
    # cabelo/boné/gorro: casca sobre o couro cabeludo
    r = ler('pele.ref'); V0 = P[r]; F0 = ler('pele.idx').reshape(-1, 3).astype(int); N0 = normais(V0, F0); H = V0[cabm]; ty = H[:, 1].max(); zc = (H[H[:, 1] > ty - .09][:, 2].min() + H[H[:, 1] > ty - .09][:, 2].max()) / 2; dz = V0[:, 2] - zc; y = V0[:, 1] - ty
    lin = {'cabelo': -.052 - .11 * (dz < .02) - (.09 if sx == 'f' else 0) * (dz < -.02) + .0 * dz, 'bone': np.full(len(y), -.066) - .02 * (dz < 0), 'gorro': np.full(len(y), -.078) - .03 * (dz < .02)}[topo]; dentro = cabm & (y > lin) & (N0[:, 1] > -.75); F = F0[dentro[F0].all(1)]; esp = {'cabelo': .013 + .007 * np.sin(V0[:, 0] * 160 + V0[:, 1] * 90) * np.sin(V0[:, 2] * 130), 'bone': .011, 'gorro': .014}[topo]; V = V0 + N0 * (np.ones(len(V0)) * esp)[:, None]; tom = .75 + .5 * np.random.default_rng(3).random(len(V)); L.append((posa(V, *rig(len(V), ib('head'))), F, np.repeat(tom[:, None], 3, 1) if topo == 'cabelo' else np.ones((len(V), 3)), 3 if topo == 'cabelo' else 5, .5, None))
    if topo != 'cabelo': # cabelo que sobra embaixo, rente
        d2 = cabm & (y > -.115) & (y < lin + .02) & (dz < .015) & (N0[:, 1] > -.6); F = F0[d2[F0].all(1)]; V = V0 + N0 * .005; L.append((posa(V, *rig(len(V), ib('head'))), F, np.ones((len(V), 3)) * .9, 3, .12, None))
    if topo == 'bone':
        n, m = 11, 5; zf = H[H[:, 1] > ty - .085][:, 2].max(); g = np.array([[(i / (n - 1) * 2 - 1) * .074, ty - .062 - .020 * (i / (n - 1) * 2 - 1) ** 2 - .014 * j / (m - 1), zf - .030 * (i / (n - 1) * 2 - 1) ** 2 * 1.3 + (j / (m - 1)) * .078 * np.sqrt(max(.05, 1 - (i / (n - 1) * 2 - 1) ** 2 * .75))] for j in range(m) for i in range(n)]); t = [];
        for j in range(m - 1):
            for i in range(n - 1): p = j * n + i; t += [[p, p + n, p + 1], [p + 1, p + n, p + n + 1]]
        t = np.array(t); k = len(g); V = np.concatenate([g, g - [0, .004, 0]]); F = np.concatenate([t, t[:, ::-1] + k]); L.append((posa(V, *rig(len(V), ib('head'))), F, np.ones((len(V), 3)) * .8, 5, 0, None))
    if bL is FOTO: c = (posa(R[ib('handL')][None] + 0, *rig(1, ib('handL'))) + posa(R[ib('handR')][None] + 0, *rig(1, ib('handR'))))[0] / 2 + [0, .085, .03]; s = np.array([.075, .038, .005]); c8 = np.array([[x, y_, z] for x in (-1, 1) for y_ in (-1, 1) for z in (-1, 1)]) * s + c; F = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]); L.append((c8, F, np.ones((8, 3)), 7, 0, None))
    return L
def junta(L, tot):
    pesos = sum(l[4] for l in L); VV, NN, CC, MM, FF, o = [], [], [], [], [], 0
    for V, F, c, m, p, _ in L:
        u, inv = np.unique(F, return_inverse=True); V, c, F = V[u], c[u], inv.reshape(-1, 3); _, a, b = np.unique(np.round(V, 5), axis=0, return_index=True, return_inverse=True); Vs, Fs = V[a], b.ravel()[F]; Fs = Fs[(Fs[:, 0] != Fs[:, 1]) & (Fs[:, 1] != Fs[:, 2]) & (Fs[:, 0] != Fs[:, 2])]; cs = c[a]; Ns = normais(Vs, Fs); alvo = int(tot * p / pesos) if p else 9999
        if len(Fs) > alvo: V2, F2 = fs.simplify(Vs.astype(np.float32), Fs.astype(np.int32), target_count=max(8, alvo), agg=6)
        else: V2, F2 = Vs, Fs
        k = cKDTree(Vs).query(V2, k=min(3, len(Vs)))[1]; N2 = Ns[k[:, 0]]; c2 = cs[k].mean(1) if m == 0 else cs[k[:, 0]]; VV.append(V2); NN.append(N2); CC.append(c2); MM.append(np.full(len(V2), m)); FF.append(F2 + o); o += len(V2)
    return map(np.concatenate, (VV, NN, CC, MM, FF))
buf = bytearray(); man = {}
def put(k, a, t):
    a = np.ascontiguousarray(a, t)
    while len(buf) % 4: buf.append(0)
    man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
Q = 12000.
for i, p in enumerate(POSES):
    L = pessoa(*p)
    for s, tot in (('', 3400), ('l', 640)):
        V, N, C, M, F = junta(L, tot); V[:, 1] -= V[:, 1].min(); put(f't{i}{s}.pos', np.round(V * Q), 'i2'); put(f't{i}{s}.nor', np.round(N * 127), 'i1'); put(f't{i}{s}.mat', M, 'u1'); put(f't{i}{s}.cor', np.round(np.clip(C, 0, 1) * 255), 'u1'); put(f't{i}{s}.idx', F, 'u2'); print(i, s, len(V), len(F), V.min(0).round(2), V.max(0).round(2), flush=True)
open(A + '/torcida.bin', 'wb').write(buf); json.dump(dict(q=Q, n=len(POSES), a=man), open(A + '/torcida.json', 'w'), separators=(',', ':')); print(len(buf) // 1024, 'KB')
