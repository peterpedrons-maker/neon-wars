#!/usr/bin/env python3
"""Ciclista a partir do corpo base CC0 do MakeHuman: homem/mulher, morphs de rosto, cabelos, roupa de MTB gerada pela malha 'tights'.
uso: humano.py <makehuman/data> <pasta proxies/skins do makehuman-data> <saida>"""
import sys, json, os, re, numpy as np
from PIL import Image
MH, PX, OUT = sys.argv[1:4]
V = []; UV = []; F = {}; g = None
for l in open(MH + '/3dobjs/base.obj'):
    p = l.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'vt': UV.append([float(x) for x in p[1:3]])
    elif p[0] == 'g': g = p[1]
    elif p[0] == 'f': F.setdefault(g, []).append([[int(y) - 1 for y in x.split('/')[:2]] for x in p[1:]])
V = np.array(V); UV = np.array(UV); NV = len(V)
def target(f):
    D = np.zeros_like(V)
    for l in open(f'{MH}/targets/{f}.target'):
        if l[0] in '#\n': continue
        p = l.split(); D[int(p[0])] = [float(x) for x in p[1:4]]
    return D
# ---------------------------------------------------------------- ossos reduzidos
sk = json.load(open(MH + '/rigs/default.mhskel')); wj = json.load(open(MH + '/rigs/default_weights.mhw'))['weights']
B = ['hips', 'spine', 'chest', 'neck', 'head', 'clavL', 'armL', 'foreL', 'handL', 'clavR', 'armR', 'foreR', 'handR', 'thighL', 'calfL', 'footL', 'thighR', 'calfR', 'footR']
PAR = [-1, 0, 1, 2, 3, 2, 5, 6, 7, 2, 9, 10, 11, 0, 13, 14, 0, 16, 17]
HEAD = dict(hips='spine05', spine='spine04', chest='spine02', neck='neck01', head='head', clav='clavicle', arm='upperarm01', fore='lowerarm01', hand='wrist', thigh='upperleg01', calf='lowerleg01', foot='foot')
def red(b):
    s = b[-1] if b[-2:] in ('.L', '.R') else ''; n = b[:-2] if s else b
    R = [('root|pelvis|spine05', 'hips'), ('spine04|spine03', 'spine'), ('spine02|spine01|breast', 'chest'), ('neck', 'neck'), ('clavicle|shoulder', 'clav'), ('upperarm', 'arm'), ('lowerarm', 'fore'), ('wrist|metacarpal|finger', 'hand'), ('upperleg', 'thigh'), ('lowerleg', 'calf'), ('foot|toe', 'foot')]
    for k, r in R:
        if re.match(k, n): return B.index(r + (s if r in ('clav', 'arm', 'fore', 'hand', 'thigh', 'calf', 'foot') else ''))
    return 4
W = np.zeros((NV, len(B)))
for b, L in wj.items():
    a = np.array(L)
    if len(a): W[a[:, 0].astype(int), red(b)] += a[:, 1]
semw = W.sum(1) < 1e-4; print('sem peso', semw.sum(), 'faixa', np.where(semw)[0][[0, -1]] if semw.any() else '')
from scipy.spatial import cKDTree
if semw.any(): t = cKDTree(V[~semw]); W[semw] = W[~semw][t.query(V[semw])[1]]
W /= W.sum(1, keepdims=True)
def joint(P, n): return P[sk['joints'][n]].mean(0)
def corpo(sexo):
    p = 'male' if sexo == 'm' else 'female'
    P = V + target(f'macrodetails/caucasian-{p}-young') + .72 * target(f'macrodetails/universal-{p}-young-averagemuscle-averageweight') + .28 * target(f'macrodetails/universal-{p}-young-maxmuscle-averageweight')
    pr = [f for f in os.listdir(MH + '/targets/macrodetails/proportions') if f.startswith(p + '-young-averagemuscle-averageweight') and 'ideal' in f]
    if pr: P = P + (.5 if sexo == 'm' else .6) * target('macrodetails/proportions/' + pr[0][:-7])
    return P
def fechar_mao(P):
    """dobra os dedos em volta do punho (assa a pose nos vertices)"""
    P = P.copy()
    def rot(ax, a): ax = ax / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
    for s in 'LR':
        J = lambda b, e: joint(P0, sk['bones'][f'{b}.{s}'][e]); P0 = P.copy()
        w0 = J('metacarpal2', 'head'); across = J('finger2-1', 'head') - J('finger5-1', 'head'); along = J('finger3-1', 'head') - w0; palm = np.cross(along, across); palm *= 1 if s == 'L' else -1
        for f, ang in ((2, (52, 72, 48)), (3, (60, 76, 50)), (4, (66, 78, 50)), (5, (70, 78, 50)), (1, (22, 30, 34))):
            M = np.eye(4); seg = [f'finger{f}-{k}' for k in (1, 2, 3)]; Ms = []
            for k, b in enumerate(seg):
                h = J(b, 'head'); d = J(b, 'tail') - h; ax = np.cross(d, palm if f > 1 else palm * .25 - across * 1.0); R = rot(ax, np.radians(ang[k])); T = np.eye(4); T[:3, :3] = R; T[:3, 3] = h - R @ h; M = M @ T; Ms.append(M.copy())
            D = np.zeros_like(P); tot = np.zeros(NV)
            for b, M_ in zip(seg, Ms):
                a = np.array(wj[f'{b}.{s}']); i = a[:, 0].astype(int); D[i] += a[:, 1:2] * ((P0[i] @ M_[:3, :3].T + M_[:3, 3]) - P0[i])
            P += D
    return P
def normals(P, Q):
    n = np.zeros_like(P); a, b, c, d = [P[Q[:, i]] for i in range(4)]; fn = np.cross(c - a, d - b)
    for i in range(4): np.add.at(n, Q[:, i], fn)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
# ---------------------------------------------------------------- tights subdividida (Catmull-Clark) = base das roupas
TQ = np.array([[c[0] for c in f] for f in F['helper-tights']]); ids = np.unique(TQ); mp = -np.ones(NV, int); mp[ids] = np.arange(len(ids)); TQ = mp[TQ]
def subd(Q, n):
    """matriz esparsa S (novos x n) e novos quads"""
    from scipy.sparse import coo_matrix
    E = np.sort(np.stack([Q, np.roll(Q, -1, 1)], 2).reshape(-1, 2), 1); ue, inv, cnt = np.unique(E, axis=0, return_inverse=True, return_counts=True); inv = inv.ravel(); nf = len(Q); ne = len(ue)
    I, J, D = [], [], []
    def add(i, j, d): I.append(i); J.append(j); D.append(np.broadcast_to(d, i.shape).astype(float))
    fi = n + ne + np.arange(nf); [add(fi, Q[:, k], .25) for k in range(4)]
    ei = n + np.arange(ne); bd = cnt == 1; s = np.where(bd, .5, .25); add(ei, ue[:, 0], s); add(ei, ue[:, 1], s)
    fe = np.repeat(np.arange(nf), 4); ok = ~bd[inv]
    for k in range(4): add(n + inv[ok], Q[fe[ok], k], .0625)
    val = np.zeros(n); np.add.at(val, ue.ravel(), 1); bv = np.zeros(n, bool); bv[ue[bd].ravel()] = True; vi = np.arange(n); vv = np.maximum(val, 1)
    add(vi, vi, np.where(bv, .75, (vv - 2.5) / vv + 0 * vv)); m = ~bv
    # F/n + 2R/n + (n-3)P/n
    for k in range(4):
        r = m[Q[:, k]]
        for q in range(4): add(Q[r, k], Q[r, q], .25 / vv[Q[r, k]] ** 2)
    for a, b in ((0, 1), (1, 0)): r = m[ue[:, a]]; add(ue[r, a], ue[r, a], .5 * 2 / vv[ue[r, a]] ** 2); add(ue[r, a], ue[r, b], .5 * 2 / vv[ue[r, a]] ** 2)
    for a, b in ((0, 1), (1, 0)): r = bd; add(ue[r, a], ue[r, b], .125)
    S = coo_matrix((np.concatenate(D), (np.concatenate(I), np.concatenate(J))), (n + ne + nf, n)).tocsr(); d = np.asarray(S.sum(1)).ravel(); from scipy.sparse import diags; S = diags(1 / d) @ S
    ei = inv.reshape(-1, 4) + n; NQ = np.concatenate([np.stack([Q[:, k], ei[:, k], fi, ei[:, (k - 1) % 4]], 1) for k in range(4)]); return S, NQ
S1, Q1 = subd(TQ, len(ids)); TW = S1 @ W[ids]; nT = S1.shape[0]; print('tights', nT, len(Q1))
def lap(Q, n):
    from scipy.sparse import coo_matrix, diags
    E = np.stack([Q, np.roll(Q, -1, 1)], 2).reshape(-1, 2); E = np.concatenate([E, E[:, ::-1]]); A = coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), (n, n)).tocsr(); A.data[:] = 1; d = np.asarray(A.sum(1)).ravel(); return diags(1 / np.maximum(d, 1)) @ A
L1 = lap(Q1, nT)
def noise(P, f, seed):
    r = np.random.default_rng(seed); o = 0
    for k in range(6): d = r.normal(size=3); d /= np.linalg.norm(d); o = o + np.sin(P @ d * f * r.uniform(.7, 1.5) + r.uniform(0, 6.28))
    return o / 6
def roupas(P):
    T = S1 @ P[ids]; J = {b: joint(P, sk['bones'][HEAD[b.rstrip('LR') if b[-1] in 'LR' else b] + (('.' + b[-1]) if b[-1] in 'LR' else '')]['head']) for b in B}
    wr = J['handL']; el = J['foreL']; sh = J['armL']; hip = J['thighL']; kn = J['calfL']; an = J['footL']
    # parametros ao longo do braco/perna (0 ombro/quadril .. 1 pulso/tornozelo)
    def along(T, a, b, c):
        X = T.copy(); X[:, 0] = np.abs(X[:, 0]); l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b); t1 = (X - a) @ (b - a) / l1; t2 = (X - b) @ (c - b) / l2; return np.where(t2 > 0, l1 + t2, np.minimum(t1, l1)) / (l1 + l2)
    aT = along(T, sh, el, wr); lT = along(T, hip, kn, an); braco = TW[:, [6, 7, 8, 10, 11, 12]].sum(1); perna = TW[:, [13, 14, 15, 16, 17, 18]].sum(1)
    n = normals(T, Q1); 
    def infl(d, it):
        X = T + n * d[:, None]
        for _ in range(it): X = X * .4 + (L1 @ X) * .6
        # nao deixa entrar no corpo
        nn = normals(T, Q1); s = ((X - T) * nn).sum(1); X = X + nn * np.maximum(d * .62 - s, 0)[:, None]; return X
    y = T[:, 1]; cintura = J['spine'][1]; quad = hip[1]
    dj = .17 + .06 * np.clip((aT - .1) / .5, 0, 1) * (braco > .5) + .10 * np.clip((cintura + 1.2 - y) / 2, 0, 1) * (braco < .5); dj = np.where((braco > .5) & (aT > .8), .13, dj)
    camisa = infl(dj, 7); nz = noise(T * [1, 2.2, 1], 5.5, 3); camisa += n * (nz * .045)[:, None]
    ds = .16 + .16 * np.clip(lT / .5, 0, 1); calca = infl(ds, 6); calca += n * (noise(T * [1, 1.6, 1], 4.5, 5) * .05)[:, None]
    meia = infl(np.full(nT, .06), 1); joel = infl(np.full(nT, .34), 5); jd = np.linalg.norm((np.abs(T) * [1, 0, 0] + T * [0, 1, 1]) - (kn + [0, -.25, .35]), axis=1); joel += n * (np.clip(1.1 - jd, 0, 1) * .16)[:, None]
    return T, J, aT, lT, braco, perna, dict(camisa=camisa, calca=calca, meia=meia, joelheira=joel), jd, cintura, quad
G = {s: fechar_mao(corpo(s)) for s in 'mf'}; RP = {s: roupas(G[s]) for s in 'mf'}
# selecao de faces pela malha masculina (mesma topologia nos dois)
T, J, aT, lT, braco, perna, R_, jd, cintura, quad = RP['m']; y = T[:, 1]
fa = lambda c: Q1[np.all(c[Q1], 1)]
SEL = dict(camisa=fa((perna < .62) & (y > quad - .55) & ~((braco > .5) & (aT > .97)) & (TW[:, 3] + TW[:, 4] < .52)), calca=fa((braco < .3) & (y < cintura + .75) & (lT < .985)), meia=fa((perna > .9) & (lT > .62)), joelheira=fa((perna > .9) & (jd < 1.25)))
print({k: len(v) for k, v in SEL.items()}, 'altura', {s: round(float(np.ptp(G[s][:13380, 1])) / 10, 2) for s in 'mf'})
# ---------------------------------------------------------------- escrita binaria
buf = bytearray(); man = {}
def put(k, a, t):
    a = np.ascontiguousarray(a, t);
    while len(buf) % 4: buf.append(0)
    man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
Q = 16000.  # int16: metros*Q
chao = {}
def cm(P, s):   # decimetro->metro, pes no chao
    return (P - [0, chao[s], 0]) / 10
for s in 'mf': chao[s] = G[s][:13380, 1].min()
def top4(W):
    i = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, i, 1); w = w / w.sum(1, keepdims=True); q = np.round(w * 255).astype(int); q[:, 0] += 255 - q.sum(1); return i.astype(np.uint8), q.astype(np.uint8)
def tri(Qd): return np.concatenate([Qd[:, [0, 1, 2]], Qd[:, [0, 2, 3]]])
# corpo: separa vertices por uv
def split(faces):
    key = {}; ov = []; ou = []; T3 = []
    for f in faces:
        q = []
        for v, u in f:
            k = (v, u)
            if k not in key: key[k] = len(ov); ov.append(v); ou.append(u)
            q.append(key[k])
        T3 += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]
    return np.array(ov), np.array(ou), np.array(T3)
bd = F['body']; dom = W.argmax(1); fd = np.array([[c[0] for c in f] for f in bd]); hand = np.all(np.isin(dom[fd], [8, 12]), 1); foot = np.all(np.isin(dom[fd], [15, 18]), 1); cab = np.all(np.isin(dom[fd], [3, 4]), 1) | (np.any(np.isin(dom[fd], [3]), 1))
Yb = G['m'][:, 1]; tronco = np.all(np.isin(dom[fd], [0, 1, 2]), 1) & ~cab; alto = Yb[fd].min(1) > J['clavL'][1] - 1.0; tronco &= ~alto
pele = [f for f, h, t, p in zip(bd, hand, tronco, foot) if not h and not t and not p]; luva = [f for f, h in zip(bd, hand) if h]
print('faces pele', len(pele), 'luva', len(luva))
for nm, fs in (('pele', pele), ('luva', luva)):
    ov, ou, t3 = split(fs); put(nm + '.ref', ov, 'u2'); put(nm + '.uv', UV[ou], 'f4'); put(nm + '.idx', t3, 'u2'); i, w = top4(W[ov]); put(nm + '.si', i, 'u1'); put(nm + '.sw', w, 'u1')
for s in 'mf':
    put(f'{s}.pos', np.round(cm(G[s], s) * Q), 'i2'); put(f'{s}.joints', np.array([cm(RP[s][1][b][None], s)[0] for b in B]), 'f4')
    tip = [joint(G[s], sk['bones'][n]['tail']) for n in ('head', 'finger3-1.L', 'finger3-1.R', 'toe1-2.L', 'toe1-2.R')]; put(f'{s}.tips', np.array([cm(t[None], s)[0] for t in tip]), 'f4')
for s in 'mf':   # pegada: centro do punho, eixo do guidao (polegar->mindinho) e direcao do antebraco->mao
    g_ = []
    for l in 'LR':
        Jt = lambda b, e: cm(joint(G[s], sk['bones'][f'{b}.{l}'][e])[None], s)[0]
        k = [Jt(f'finger{f}-2', 'head') for f in (2, 3, 4, 5)]; m_ = [Jt(f'finger{f}-1', 'head') for f in (2, 3, 4, 5)]; e_ = [Jt(f'finger{f}-3', 'tail') for f in (2, 3, 4, 5)]
        g_ += [np.mean(k + m_ + e_, 0), np.array(m_[3]) - m_[0], np.mean(m_, 0) - Jt('wrist', 'head')]
    put(f'{s}.grip', np.array(g_), 'f4')
for k, sel in SEL.items():
    u = np.unique(sel); m = -np.ones(nT, int); m[u] = np.arange(len(u)); put(f'{k}.idx', tri(m[sel]), 'u2'); i, w = top4(TW[u]); put(f'{k}.si', i, 'u1'); put(f'{k}.sw', w, 'u1')
    for s in 'mf': r = RP[s]; put(f'{k}.{s}.pos', np.round(cm(r[6][k][u], s) * Q), 'i2'); put(f'{k}.{s}.t', np.stack([np.where(r[4][u] > .35, np.clip(r[2][u], 0, 1), 0), np.clip(r[3][u], 0, 1)], 1), 'f4')
# morphs de rosto (diferencas esparsas)
def soma(L):
    D = np.zeros_like(V)
    for f, w in L: D += w * target(f)
    return D
MO = dict(
    afro=None, asia=None,
    quadrado=[('head/head-square', .9), ('chin/chin-width-incr', .5)], redondo=[('head/head-round', .9), ('head/head-fat-incr', .35)], fino=[('head/head-oval', .8), ('head/head-fat-decr', .5), ('chin/chin-width-decr', .4)],
    queixo=[('chin/chin-prominent-incr', .8), ('chin/chin-height-incr', .5)], narizG=[('nose/nose-scale-horiz-incr', .8), ('nose/nose-scale-vert-incr', .4)], narizP=[('nose/nose-scale-horiz-decr', .8), ('nose/nose-scale-depth-decr', .5)],
    aquilino=[('nose/nose-hump-incr', .9)], boca=[('mouth/mouth-upperlip-volume-incr', .8), ('mouth/mouth-lowerlip-volume-incr', .8), ('mouth/mouth-scale-horiz-incr', .3)],
    olhos=[('eyes/l-eye-scale-incr', .8), ('eyes/r-eye-scale-incr', .8)], macas=[('cheek/l-cheek-bones-incr', .9), ('cheek/r-cheek-bones-incr', .9)], idade=[('head/head-age-incr', .8)])
names = []
for k, L in MO.items():
    for s in 'mf':
        p = 'male' if s == 'm' else 'female'
        D = (target(f'macrodetails/{"african" if k == "afro" else "asian"}-{p}-young') - target(f'macrodetails/caucasian-{p}-young')) if L is None else soma(L)
        cabeca = W[:, 4] + W[:, 3] * .6; cabeca[13380:] = np.where(np.arange(13380, NV) < 15128, 1, cabeca[13380:]); D = D - (D[:13380][W[:13380, 4] > .97].mean(0) if L is None else 0) # traços mudam o rosto, não a altura da cabeça
        D = D * np.clip(cabeca, 0, 1)[:, None]
        i = np.where(np.abs(D).max(1) > 2e-3)[0]; put(f'morph.{k}.{s}.i', i, 'u2'); put(f'morph.{k}.{s}.d', np.round(D[i] / 10 * Q * 4), 'i2')
    names.append(k)
# ---------------------------------------------------------------- pecas ajustadas (cabelo, olhos, sobrancelhas, cilios, tenis)
def peca(nm, path):
    j = json.load(open(path)); fs = j['faces']; uv = np.array(j['uvs'][0]).reshape(-1, 2); i = 0; key = {}; ov = []; ou = []; T3 = []
    while i < len(fs):
        t = fs[i]; i += 1; n = 4 if t & 1 else 3; v = fs[i:i + n]; i += n
        if t & 2: i += 1
        if t & 4: i += 1
        u = [0] * n
        if t & 8: u = fs[i:i + n]; i += n
        if t & 16: i += 1
        if t & 32: i += n
        if t & 64: i += 1
        if t & 128: i += n
        q = []
        for a, b in zip(v, u):
            if (a, b) not in key: key[a, b] = len(ov); ov.append(a); ou.append(b)
            q.append(key[a, b])
        T3.append(q[:3]);
        if n == 4: T3.append([q[0], q[2], q[3]])
    ov = np.array(ov); r = np.array(j['ref_vIdxs']); w = np.array(j['weights']); o = np.array(j['offsets'])
    put(f'{nm}.r', r[ov], 'u2'); put(f'{nm}.w', w[ov], 'f4'); put(f'{nm}.o', o[ov] / 10, 'f4'); put(f'{nm}.uv', uv[ou], 'f4'); put(f'{nm}.idx', np.array(T3), 'u2')
    if nm.startswith('tenis'): i, w = top4(W[r[ov][:, 0]]); put(f'{nm}.si', i, 'u1'); put(f'{nm}.sw', w, 'u1')
    print(nm, len(ov), len(T3))
P = PX + '/proxies/'; find = lambda d: d + '/' + [f for f in sorted(os.listdir(d)) if f.endswith('.json')][0]
HAIR = dict(short01='short01', short02='short02', short03='short03', short04='short04', afro01='afro01', bob01='bob01', bob02='bob02', long01='long01', ponytail01='ponytail01', braid01='Braid01')
for k, d in HAIR.items(): peca('cabelo.' + k, find(P + 'hair/' + d))
for k in ('001', '006', '008', '009', '012'): peca('sobr.' + k, find(P + 'eyebrows/eyebrow' + k))
peca('olhos', find(P + 'eyes/Low-Poly')); peca('cilios', find(P + 'eyelashes/Eyelashes01' if os.path.exists(P + 'eyelashes/Eyelashes01') else P + 'eyelashes/Eyelashes_01')); peca('tenis', find(P + 'clothes/shoes06'))
open(OUT + '/humano.bin', 'wb').write(buf); json.dump(dict(q=Q, bones=B, par=PAR, morphs=names, a=man), open(OUT + '/humano.json', 'w'), separators=(',', ':'))
print('bin', len(buf) // 1024, 'KB')
# texturas
def tex(src, dst, sz, **k): im = Image.open(src); im = im.convert(k.get('mode', im.mode)); im.resize((sz, sz), Image.LANCZOS).save(f'{OUT}/{dst}.webp', quality=k.get('q', 84), method=5, exact=True)
for s, p in (('m', 'male'), ('f', 'female')):
    for e in ('caucasian', 'african', 'asian'):
        d = f'{PX}/skins/young_{e}_{p}/textures/'; f = max((d + x for x in os.listdir(d) if 'diff' in x.lower() and 'suit' not in x), key=os.path.getsize); tex(f, f'pele_{s}_{e[:4]}', 1536, mode='RGB')
A = Image.new('RGBA', (2048, 1024 + 512))
for n, (k, d) in enumerate(HAIR.items()):
    t = P + 'hair/' + d + '/textures/'; im = Image.open(t + max(os.listdir(t), key=lambda x: os.path.getsize(t + x))).convert('RGBA').resize((512, 512), Image.LANCZOS); A.paste(im, (n % 4 * 512, n // 4 * 512))
A.save(OUT + '/cabelo.webp', quality=84, method=5, exact=True)
A = Image.new('RGBA', (1024, 768))
for n, k in enumerate(('001', '006', '008', '009', '012')):
    t = P + f'eyebrows/eyebrow{k}/textures/'; A.paste(Image.open(t + max(os.listdir(t), key=lambda x: os.path.getsize(t + x))).convert('RGBA').resize((512, 256), Image.LANCZOS), (n % 2 * 512, n // 2 * 256))
t = os.path.dirname(find(P + 'eyelashes/Eyelashes01' if os.path.exists(P + 'eyelashes/Eyelashes01') else P + 'eyelashes/Eyelashes_01')) + '/textures/'; A.paste(Image.open(t + max(os.listdir(t), key=lambda x: os.path.getsize(t + x))).convert('RGBA').resize((512, 256), Image.LANCZOS), (512, 512)); A.save(OUT + '/pelos.webp', quality=88, method=5, exact=True)
t = P + 'clothes/shoes06/textures/'; tex(t + max(os.listdir(t), key=lambda x: os.path.getsize(t + x)), 'tenis', 512, mode='RGB'); print(os.listdir(P + 'eyes/Low-Poly/textures'), os.listdir(P + 'eyes/HighPolyEyes/textures'))
# ---------------------------------------------------------------- torcida: corpo vestido decimado em 4 poses (mat: 0 pele 1 camisa 2 calca 3 cabelo 4 tenis)
import fast_simplification as fs
def pose_braco(P, W_, J, s, rot1, rot2):
    from scipy.spatial.transform import Rotation as Ro
    i = B.index('arm' + s); f = i + 1; h_ = i + 2; k = 1 if s == 'L' else -1; R1 = Ro.from_euler('xyz', [rot1[0], rot1[1] * k, rot1[2] * k], degrees=True).as_matrix(); R2 = Ro.from_euler('xyz', [rot2[0], rot2[1] * k, rot2[2] * k], degrees=True).as_matrix(); a, e = J[B[i]], J[B[f]]
    w1 = W_[:, [i]] + 0; w2 = W_[:, [f, h_]].sum(1, keepdims=True); X1 = (P - a) @ R1.T + a; e2 = (e - a) @ R1.T + a; X2 = (P - e) @ (R1 @ R2).T + e2; return P * (1 - w1 - w2) + X1 * w1 + X2 * w2
buf2 = bytearray(); man2 = {}
def put2(k, a, t):
    a = np.ascontiguousarray(a, t)
    while len(buf2) % 4: buf2.append(0)
    man2[k] = [len(buf2), int(a.size), t]; buf2.extend(a.tobytes())
fb = np.array([[c[0] for c in f] for f in F['body']]); POS = [((0, 0, 100), (0, 0, 25)), ((0, 0, 118), (0, 0, -10)), ((-20, 0, -38), (-95, 0, 0)), ((0, 0, -46), (0, 0, 0))]
for n_, (s, p0, p1) in enumerate([('m', 0, 1), ('f', 0, 0), ('m', 1, 3), ('f', 2, 2), ('m', 3, 3), ('f', 3, 1)]):
    P = G[s].copy(); T_, J_, aT_, lT_, *_ , R_c, jd_, ci_, qd_ = RP[s]; nb = np.zeros_like(P); tq = tri(fb); fn = np.cross(P[tq[:, 1]] - P[tq[:, 0]], P[tq[:, 2]] - P[tq[:, 0]]); [np.add.at(nb, tq[:, i], fn) for i in range(3)]; nb /= np.maximum(np.linalg.norm(nb, axis=1, keepdims=True), 1e-9)
    dm = W.argmax(1); mt = np.zeros(NV, int); an = J_['footL'][1]; cam_ = np.isin(dm, [1, 2, 5, 6, 9, 10]) | ((dm == 0) & (P[:, 1] > J_['thighL'][1] + .2)); mt[cam_] = 1; mt[np.isin(dm, [0, 13, 16, 14, 17]) & ~cam_] = 2; mt[np.isin(dm, [15, 18])] = 4; topo_ = P[:13380, 1].max(); cab_ = (dm == 4) & ((P[:, 1] > topo_ - .72) & (P[:, 2] < J_['head'][2] + .95) | (P[:, 2] < J_['head'][2] + .05) & (P[:, 1] > topo_ - (1.5 if s == 'm' else 2.6))); mt[cab_] = 3
    P = P + nb * np.select([mt == 1, mt == 2, mt == 3, mt == 4], [.16, .15, .22, .14], 0)[:, None]; P = pose_braco(P, W, J_, 'L', *POS[p0]); P = pose_braco(P, W, J_, 'R', *POS[p1]); V_ = cm(P[:13380], s).astype(np.float32); f_ = tri(fb); V3, F3 = fs.simplify(V_, f_.astype(np.int32), target_count=640, agg=6); q_ = cKDTree(V_).query(V3)[1]; m3 = mt[q_]; mf = np.array([np.bincount(m3[t]).argmax() for t in F3]); key = F3.astype(np.int64) * 8 + mf[:, None]; u, inv = np.unique(key, return_inverse=True); V4 = V3[u // 8]; F4 = inv.reshape(-1, 3); a_, b_, c_ = V3[F3[:, 0]], V3[F3[:, 1]], V3[F3[:, 2]]; fn = np.cross(b_ - a_, c_ - a_); N_ = np.zeros_like(V3); [np.add.at(N_, F3[:, i], fn) for i in range(3)]; N_ /= np.maximum(np.linalg.norm(N_, axis=1, keepdims=True), 1e-9)
    put2(f't{n_}.pos', np.round(V4 * Q), 'i2'); put2(f't{n_}.nor', np.round(N_[u // 8] * 127), 'i1'); put2(f't{n_}.mat', u % 8, 'u1'); put2(f't{n_}.idx', F4, 'u2')
open(OUT + '/torcida.bin', 'wb').write(buf2); json.dump(dict(q=Q, a=man2), open(OUT + '/torcida.json', 'w'), separators=(',', ':')); print('torcida', len(buf2) // 1024, 'KB')
