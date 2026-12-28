#!/usr/bin/env python3
"""Corpos (base CC0 do MakeHuman) reduzidos a ~1000 triângulos com textura 128 assada: afogado, guardião, velho e as mãos do jogador.
uso: gente.py <makehuman/data> <pasta skins> <texturas> <saida int>  -> gente.npz + camadas em tex.npz"""
import sys, json, re, numpy as np
from PIL import Image
from scipy.spatial import cKDTree
from malha import *
MH, SK, TX, OUT = sys.argv[1:5]; SO_ = sys.argv[5:]
V0 = []; UV0 = []; FB = []; g = None
for l in open(MH + '/3dobjs/base.obj'):
    p = l.split()
    if not p: continue
    if p[0] == 'v': V0.append([float(x) for x in p[1:4]])
    elif p[0] == 'vt': UV0.append([float(x) for x in p[1:3]])
    elif p[0] == 'g': g = p[1]
    elif p[0] == 'f' and g == 'body': FB.append([[int(y) - 1 for y in x.split('/')[:2]] for x in p[1:]])
V0 = np.array(V0); UV0 = np.array(UV0); FB = np.array(FB); NV = len(V0)
def tg(f, k=1.):
    D = np.zeros_like(V0)
    for l in open(f'{MH}/targets/{f}.target'):
        if l[0] not in '#\n': p = l.split(); D[int(p[0])] = [float(x) for x in p[1:4]]
    return D * k
sk = json.load(open(MH + '/rigs/default.mhskel')); wj = json.load(open(MH + '/rigs/default_weights.mhw'))['weights']
B = ['hips', 'spine', 'chest', 'neck', 'head', 'clavL', 'armL', 'foreL', 'handL', 'clavR', 'armR', 'foreR', 'handR', 'thighL', 'calfL', 'footL', 'thighR', 'calfR', 'footR']; ib = B.index
PAR = [-1, 0, 1, 2, 3, 2, 5, 6, 7, 2, 9, 10, 11, 0, 13, 14, 0, 16, 17]
HEAD = dict(hips='spine05', spine='spine04', chest='spine02', neck='neck01', head='head', clav='clavicle', arm='upperarm01', fore='lowerarm01', hand='wrist', thigh='upperleg01', calf='lowerleg01', foot='foot')
def red(b):
    s = b[-1] if b[-2:] in ('.L', '.R') else ''; n = b[:-2] if s else b
    for k, r in [('root|pelvis|spine05', 'hips'), ('spine04|spine03', 'spine'), ('spine02|spine01|breast', 'chest'), ('neck', 'neck'), ('clavicle|shoulder', 'clav'), ('upperarm', 'arm'), ('lowerarm', 'fore'), ('wrist|metacarpal|finger', 'hand'), ('upperleg', 'thigh'), ('lowerleg', 'calf'), ('foot|toe', 'foot')]:
        if re.match(k, n): return ib(r + (s if r in ('clav', 'arm', 'fore', 'hand', 'thigh', 'calf', 'foot') else ''))
    return 4
W0 = np.zeros((NV, len(B)))
for b, L in wj.items():
    a = np.array(L)
    if len(a): W0[a[:, 0].astype(int), red(b)] += a[:, 1]
W0 /= np.maximum(W0.sum(1, keepdims=True), 1e-6)
J = lambda P, b, e='head': P[sk['joints'][sk['bones'][b][e]]].mean(0)
def ossos(P): return np.array([J(P, HEAD[b.rstrip('LR') if b[-1] in 'LR' else b] + (('.' + b[-1]) if b[-1] in 'LR' else '')) for b in B])
def rot(ax, a): ax = ax / np.linalg.norm(ax); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
FECHA = ((2, (52, 72, 48)), (3, (60, 76, 50)), (4, (66, 78, 50)), (5, (70, 78, 50)), (1, (22, 30, 34)))
GARRA = ((2, (14, 34, 30)), (3, (22, 38, 34)), (4, (28, 44, 36)), (5, (30, 48, 40)), (1, (6, 14, 22)))
def mao(P, s, dedos):
    P0 = P.copy(); P = P.copy(); j = lambda b, e='head': J(P0, f'{b}.{s}', e); w0 = j('metacarpal2'); across = j('finger2-1') - j('finger5-1'); along = j('finger3-1') - w0; palm = np.cross(along, across) * (1 if s == 'L' else -1)
    for f, ang in dedos:
        M = np.eye(4); 
        for k in range(3):
            b = f'finger{f}-{k + 1}'; h = j(b); d = j(b, 'tail') - h; ax = np.cross(d, palm if f > 1 else palm * .25 - across); R = rot(ax, np.radians(ang[k])); T = np.eye(4); T[:3, :3] = R; T[:3, 3] = h - R @ h; M = M @ T; a = np.array(wj[f'{b}.{s}']); i = a[:, 0].astype(int); P[i] += a[:, 1:2] * ((P0[i] @ M[:3, :3].T + M[:3, 3]) - P0[i])
    return P
def punho(P, s): # onde o cabo passa: centro e eixo (do mínimo ao indicador), e o lado da palma
    a = np.mean([J(P, f'finger{f}-1.{s}') for f in (2, 3, 4, 5)], 0); b = np.mean([J(P, f'finger{f}-3.{s}') for f in (2, 3, 4, 5)], 0); c = (a + b) / 2; e = J(P, f'finger2-1.{s}') - J(P, f'finger5-1.{s}'); return c, e / np.linalg.norm(e)
def nrm(P, Q): n = np.zeros_like(P); fn = np.cross(P[Q[:, 2]] - P[Q[:, 0]], P[Q[:, 3]] - P[Q[:, 1]]); [np.add.at(n, Q[:, i], fn) for i in range(4)]; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
exec(open((__file__.rsplit('/', 1)[0] if '/' in __file__ else '.') + '/detalhe.py').read()) # ruido, costura, relevo, pendentes
tex = lambda n: np.asarray(Image.open(f'{TX}/{n}/d.jpg').convert('RGB').resize((512, 512), Image.LANCZOS), np.float32) / 255
def tri3(im, p, n, e): # foto projetada pelos três lados
    k = np.abs(n).argmax(1); a = np.where(k == 0, p[:, 2], p[:, 0]); b = np.where(k == 1, p[:, 2], p[:, 1]); h = im.shape[0]; return im[(np.floor(-b * e % 1 * h).astype(int)) % h, (np.floor(a * e % 1 * h).astype(int)) % h]
Q3 = FB[:, :, 0]; T3 = FB[:, :, 1]
class Corpo:
    def __init__(s, P): s.P = P; s.y0 = P[:13380, 1].min(); s.P = (P - [0, s.y0, 0]) / 10; s.R = ossos(s.P); s.N = nrm(s.P, Q3); s.L = []; s.S = []
    def lado(s): # 0 no ombro/quadril .. 1 punho/tornozelo
        X = s.P * 1.; X[:, 0] = np.abs(X[:, 0]); r = lambda b: s.R[ib(b)]
        def al(a, b, c): l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b); t1 = (X - a) @ (b - a) / l1; t2 = (X - b) @ (c - b) / l2; return np.where(t2 > 0, l1 + t2, np.minimum(t1, l1)) / (l1 + l2)
        return al(r('armL'), r('foreL'), r('handL')), al(r('thighL'), r('calfL'), r('footL')), W0[:, [6, 7, 8, 10, 11, 12]].sum(1), W0[:, 13:19].sum(1)
    def casca(s, sel, d, cor, tri, liso=0, extra=None):
        """camada de roupa/armadura: corpo empurrado para fora na região sel (vértices)"""
        f = Q3[sel[Q3].all(1)]; X = s.P + s.N * (d if np.isscalar(d) else d[:, None])
        for _ in range(liso):
            A = np.zeros_like(X); c = np.zeros(NV)
            for i in range(4): a, b = f[:, i], f[:, (i + 1) % 4]; np.add.at(A, a, X[b]); np.add.at(A, b, X[a]); np.add.at(c, a, 1); np.add.at(c, b, 1)
            k = c > 0; X[k] = X[k] * .4 + (A[k] / c[k][:, None]) * .6
        if extra is not None: X = extra(X)
        s.L.append((X, np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]), W0, cor, tri, None))
    def pele(s, sel, im, cor, tri):
        m = sel[Q3].all(1); f, t = Q3[m], T3[m]; k = np.unique(np.stack([f.ravel(), t.ravel()], 1), axis=0, return_inverse=True); q = k[1].reshape(-1, 4); s.L.append((s.P[k[0][:, 0]], np.concatenate([q[:, [0, 1, 2]], q[:, [0, 2, 3]]]), W0[k[0][:, 0]], cor, tri, (UV0[k[0][:, 1]], im)))
    def peca(s, V, F, osso, cor, tri): W = np.zeros((len(V), len(B))); W[:, ib(osso)] = 1; s.L.append((np.asarray(V, float), np.asarray(F, int), W, cor, tri, None))
    def solto(s, osso, r, d, mole=1., cone=.9):
        """pendente: nasce no ponto r, preso ao osso, e aponta para d quando em repouso. Devolve a coluna dos pesos"""
        s.S.append([ib(osso), *np.asarray(r, float), *np.asarray(d, float), mole, cone]); assert len(s.S) <= NPEN; return len(B) + len(s.S) - 1
    def fecha(s, nome, con=1.15, sat=1., cor=(1, 1, 1), Rz=128, pag=1, tri_=1.6, pag_=None, rel=1.):
        mao_ = nome.startswith('mao')
        if (SO_ and nome not in SO_) or (mao_ and nome not in SO_): return # as mãos do jogador só quando pedidas: já estão aprovadas
        if nome in ENF['EXTRA']: sinc_(s)['EXTRA'][nome]()
        pag = pag if mao_ else (pag_ or pag + (2 if pag > 1 else 1)); n0 = s.R[ib('neck')]; L_ = Lupa(n0[1] + .02, n0[1] + .12, 1.0 if mao_ else 1.75, s.R[ib('head')])
        VV, FF, WW, PP, CC, NN = [], [], [], [], [], []; o = 0
        for il_, (V, F, W, cf, tri, uv) in enumerate(s.L):
            if not len(F) or not np.isfinite(V[F]).all() or np.ptp(V[F].reshape(-1, 3), axis=0).max() < 1e-6: print('CAMADA RUIM', nome, il_, len(F), tri); continue
            u, i = np.unique(F, return_inverse=True); V, W, F = V[u], W[u], i.reshape(-1, 3); W = np.pad(W, ((0, 0), (0, len(B) + NPEN - W.shape[1]))); im = np.zeros((2, 2, 3), np.float32) if uv is None else uv[1]; t = np.zeros((len(V), 2)) if uv is None else np.stack([uv[0][u, 0], 1 - uv[0][u, 1]], 1); V0_, F0_ = V, F; cheio = tri >= 9000 # peça já no ponto: não reduz
            if uv is None and not mao_ and not cheio: V, F, W = d8dobra_borda_(V, F, W); t = np.zeros((len(V), 2))
            ar_ = V[F]; ar_ = np.linalg.norm(np.cross(ar_[:, 1] - ar_[:, 0], ar_[:, 2] - ar_[:, 0]), axis=1).sum() / 2; p, n, c = pontos([(V, t, F, im)], 130000 if mao_ else int(np.clip(ar_ * 170000, 260, 190000))); c = cf(p, n, c); lz = np.clip(.82 + .28 * n[:, 1], .55, 1.12)[:, None]; tri = tri if mao_ or cheio else int(tri * tri_)
            if uv is None and not mao_ and not cheio: c = d8costura_(p, V0_, F0_, c)
            if len(F) > tri: v2, f2 = reduz([(L_.vai(V), t, F, im)], tri, 6); v2 = L_.volta(v2)
            else: v2, f2 = V, F
            w2 = W if v2 is V else W[cKDTree(V).query(v2, k=3)[1]].mean(1)
            VV.append(v2); FF.append(f2 + o); WW.append(w2); o += len(v2); PP.append(p); NN.append(n); CC.append(np.clip(c * lz, 0, 1)); 
        V, F, W, P, C = np.concatenate(VV), np.concatenate(FF), np.concatenate(WW), np.concatenate(PP), np.concatenate(CC)
        if not mao_ and rel: q_ = np.random.default_rng(1).permutation(len(P))[:420000]; P = P[q_]; C = np.clip(d8relevo_(P, np.concatenate(NN)[q_], C[q_], rel), 0, 1)
        vm, I, U, PG = desdobra(L_.vai(V), F, Rz, pag); PG = np.where(PG >= pag, 0, PG); T = nivel(assa(V[vm], I, U, PG, pag, P, C, Rz), con, sat, cor); nw = 2 if mao_ else 4
        W = W[vm]; i = np.argsort(-W, 1)[:, :nw]; w = np.take_along_axis(W, i, 1); z_ = ~(w.sum(1) > 1e-6); z_.any() and print('SEM PESO', nome, z_.sum()); i[z_] = 0; w[z_] = [1] + [0] * (nw - 1); w /= w.sum(1, keepdims=True); i = np.where(i >= len(B), i + 16, i)
        SAI.update({nome + '.v': V[vm], nome + '.f': I, nome + '.u': U, nome + '.p': PG, nome + '.i': i, nome + '.w': w, nome + '.r': s.R}); s.S and SAI.update({nome + '.s': np.array(s.S)}); TEX.update({nome if pag == 1 and mao_ else f'{nome}~{k}': paleta(t, 72) for k, t in enumerate(T)}); print(nome, len(I), 'tri', len(vm), 'vert', pag, 'pag', len(s.S), 'soltos', np.round(np.ptp(V, axis=0), 2), flush=True)
SAI = {}; TEX = {}
def torno(perfil, n=12, a0=0, a1=2 * np.pi, ex=1., ez=1.): # sólido de revolução em volta de y
    p = np.array(perfil, float); m = len(p); an = np.linspace(a0, a1, n + 1); V = np.array([[r * np.sin(a) * ex, y, r * np.cos(a) * ez] for a in an for r, y in p]); F = []
    for i in range(n):
        for j in range(m - 1): a, b, c, d = i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1; F += [[a, b, c], [a, c, d]]
    return V, np.array(F)
def sub(V, F, k=2): # afina a malha para a cor assar bem
    for _ in range(k):
        E = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1); u, i = np.unique(E, axis=0, return_inverse=True); i = i.ravel().reshape(3, -1) + len(V); V = np.concatenate([V, V[u].mean(1)]); F = np.concatenate([np.stack([F[:, 0], i[0], i[2]], 1), np.stack([F[:, 1], i[1], i[0]], 1), np.stack([F[:, 2], i[2], i[1]], 1), i.T])
    return V, F
pele_m = np.asarray(Image.open(f'{SK}/middleage_caucasian_male/textures/middleage_lightskinned_male_diffuse.png').convert('RGB').resize((1024, 1024), Image.LANCZOS), np.float32) / 255
ferr, limo, plan, coral, bron, rocha = tex('rusty_metal_04'), tex('mossy_rock'), tex('dark_wooden_planks'), tex('coral_fort_wall_02'), tex('green_metal_rust'), tex('rock_boulder_dry')
pano = tex('medieval_wall_02')
corpo_mask = np.zeros(NV, bool); corpo_mask[np.unique(Q3)] = True
mix = lambda a, b, t: a * (1 - t[:, None]) + b * t[:, None]; lim = lambda x: np.clip(x, 0, 1)
ENF = dict(globals()); exec(open((__file__.rsplit('/', 1)[0] if '/' in __file__ else '.') + '/enfeites.py').read(), ENF) # enfeites moram à parte: as receitas usam os mesmos nomes para outras coisas
def sinc_(s): # mostra aos enfeites o corpo que está sendo feito
    [ENF.setdefault(k, v) for k, v in list(globals().items())]; ENF.update(hd=s.R[ib('head')], pesc=s.R[ib('neck')][1], olho=np.stack([J(s.P, f'eye.{k}') for k in 'LR']), coxa=s.R[ib('thighL')][1], X=s.P, y=s.P[:, 1], cint=s.R[ib('spine')][1], c=s, cab=W0[:, 4]); ENF.update(zip(('br', 'pn', 'eb', 'ep'), s.lado())); return ENF
# ================================================================== afogado: marujo magro, inchado de sal, com couraça enferrujada
P = V0 + tg('macrodetails/caucasian-male-old') + tg('macrodetails/universal-male-old-minmuscle-minweight', .9) + tg('head/head-fat-decr', .9) + tg('head/head-invertedtriangular', .5) + tg('head/head-age-incr', .6)
P = mao(mao(P, 'R', FECHA), 'L', GARRA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; cint = c.R[ib('spine')][1]; X = c.P; cab = W0[:, 3] + W0[:, 4]
rasgo = ruido(X, 34, 4) * .10; cal = (ep > .25) & (pn < .66 + rasgo) | ((y < cint + .02) & (y > c.R[ib('thighL')][1] - .02) & (eb < .1)); tor = (y > cint - .06) & (eb < .3) & (cab < .35) & (ep < .2)
olho = np.stack([c.R[ib('head')] + [.031 * s, .078, .085] for s in (1, -1)]); olho[:, :] = [J(c.P, f'eye.{s}') for s in 'LR']
def cor_pele(p, n, q):
    g = q.mean(1, keepdims=True); a = (g * .62 + q * .38) * [.70, .86, .76] * 1.02; z = ruido(p, 26, 2); a = mix(a, a * [.45, .62, .52], lim(z * 2.4 - .2) * .8); a = mix(a, tri3(limo, p, n, 2.2) * [.7, .9, .8], lim(ruido(p, 17, 9) * 3 - 1.1) * .8); d = np.min(np.linalg.norm(p[:, None] - olho[None], axis=2), 1); a = mix(a, a * .05, lim(2.0 - d / .019)); r = np.abs(np.sin(p[:, 1] * 105 + np.abs(p[:, 0]) * 30)); to = (np.abs(p[:, 0]) < .16) & (p[:, 1] > cint) & (p[:, 1] < c.R[ib('neck')][1] - .06) & (p[:, 2] > 0); a = a * lim(.80 + .55 * ruido(p, 70, 12) + .35 * ruido(p, 130, 13) + .0)[:, None]; a = mix(a, tri3(coral, p, n, 7) * [.8, .82, .74], lim(ruido(p, 12, 44) * 5 - 2.0) * (p[:, 1] > cint)); ve = np.abs(ruido(p, 42, 15)); a = mix(a, a * [.42, .55, .60], lim(1 - ve * 14) * .75); return mix(a, a * .42, lim(1 - r * 2.5) * to)
c.pele(corpo_mask & ~(cal & (pn < .55)) & ~(tor & (y < c.R[ib('neck')][1] - .10)), pele_m, cor_pele, 860)
c.casca(cal, .016 + .01 * lim(pn), lambda p, n, q: tri3(pano, p, n, 3.) * np.array([.62, .66, .74]) * lim(1.05 + ruido(p, 40, 3) * .5 - .5 * (np.abs(np.sin(p[:, 0] * 120)) < .10))[:, None], 260, 2, lambda X_: X_ + c.N * (ruido(X, 30, 6) * .020)[:, None])
c.casca(tor & (y > cint + rasgo * .4) & (y < c.R[ib('neck')][1] + .0), .024, lambda p, n, q: mix(tri3(ferr, p, n, 2.6) * [.95, .92, .9], tri3(limo, p, n, 3.) * .8, lim(ruido(p, 14, 5) * 3 - .7)) * lim(1.1 - .7 * (np.abs((p[:, 1] * 9) % 1 - .5) < .05))[:, None], 170, 3)
couro_ = lambda k=1.: (lambda p, n, q: np.array([.40, .26, .16]) * k * lim(.8 + .5 * ruido(p, 60, 61) + .3 * ruido(p, 140, 62))[:, None])
an_ = np.linspace(0, 2 * np.pi, 13); cq = c.P[(np.abs(y - cint + .015) < .02) & (eb < .05)]; ex, ez, cm = np.ptp(cq[:, 0]) / 2 + .022, np.ptp(cq[:, 2]) / 2 + .026, (cq.max(0) + cq.min(0)) / 2
V, F = sub(*torno([(1, -.030), (1.05, -.02), (1.05, .02), (1, .030)], 12, ex=ex, ez=ez), 1); c.peca(V + [cm[0], cint - .01, cm[2]], F, 'hips', couro_(), 70)
V, F = sub(*torno([(.0, -.03), (.045, -.025), (.05, .03), (.02, .055), (0, .058)], 7), 1); c.peca(V + [ex * .86, cint - .06, cm[2] + ez * .45], F, 'hips', couro_(.8), 40)
c.casca((eb > .5) & (br > .60) & (br < .86) & (X[:, 0] < 0), .012, lambda p, n, q: tri3(pano, p, n, 4) * [.72, .60, .52] * lim(1.1 - .6 * (np.abs((p[:, 1] * 26 + p[:, 0] * 9) % 1 - .5) < .10))[:, None], 60, 1)
ce, cx = punho(c.P, 'R'); SAI['afogado.g'] = np.array([ce, cx]); c.fecha('afogado', 1.45, .8, (.86, .92, .88), pag=2)
# ================================================================== guardião da comporta: enorme, placas de bronze comidas de craca
P = V0 + tg('macrodetails/caucasian-male-old') + tg('macrodetails/universal-male-young-maxmuscle-maxweight', .75) + tg('macrodetails/universal-male-young-maxmuscle-averageweight', .25); P = mao(mao(P, 'R', FECHA), 'L', FECHA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; X = c.P; cint = c.R[ib('spine')][1]; cab = W0[:, 3] + W0[:, 4]; neck = c.R[ib('neck')][1]
def bronze(k=1., e=2.):
    def f(p, n, q):
        v = ruido(p * [1, .35, 1], 30, 21); z = ruido(p, 9, 22); a = np.array([.36, .52, .47])[None] * lim(.72 + .5 * ruido(p, 55, 23) + .3 * ruido(p, 120, 24))[:, None]; a = mix(a, np.array([.36, .25, .13])[None] * lim(.8 + .7 * ruido(p, 38, 25))[:, None], lim(z * 2.6 - .55)); a = mix(a, a * .28, lim(v * 3.2 - .9)); a = mix(a, np.array([.62, .84, .74])[None] * np.ones_like(a), lim(ruido(p * [1, .5, 1], 24, 26) * 4 - 2.1)); a = mix(a, tri3(coral, p, n, 4.5) * [1.0, 1.0, .9], lim(ruido(p, 10, 33) * 5 - 2.3)); return a * k
    return f
c.pele(corpo_mask & ((eb > .5) & (br > .42) & (br < .86) | (cab > .5)), pele_m, lambda p, n, q: (q.mean(1, keepdims=True) * [.46, .58, .56]) * lim(1 + ruido(p, 24, 2) * .5)[:, None], 260)
c.casca((ep > .3) & (pn < .62) | ((y < cint + .02) & (eb < .1) & (ep > .02)), .03, lambda p, n, q: tri3(pano, p, n, 3) * [.42, .46, .52] * lim(.7 + .6 * (np.sin(p[:, 0] * 240) * np.sin(p[:, 1] * 240) > 0))[:, None], 200, 2)
c.casca((y > cint - .10) & (eb < .35) & (cab < .3) & (ep < .3), .055, lambda p, n, q: bronze(1.)(p, n, q) * lim(1.1 - .75 * (np.abs((p[:, 1] * 6.2) % 1 - .5) < .045) - .5 * (np.abs(p[:, 0]) < .012) + .35 * (np.abs((p[:, 1] * 6.2) % 1 - .62) < .05))[:, None], 520, 4)
c.casca((eb > .5) & (br > .62) & (br < .97), .032, bronze(.95, 3), 170, 2); c.casca((ep > .8) & (pn > .55), .034, bronze(.85, 3), 340, 2); c.casca(corpo_mask & (W0[:, 8] + W0[:, 12] > .6), .012, lambda p, n, q: tri3(ferr, p, n, 4) * [.5, .55, .6], 240, 0)
for s in (1, -1): # ombreiras: calotas em camadas com pontas de craca
    o = c.R[ib('armL' if s > 0 else 'armR')] + [s * .045, .055, .0]
    for k, (r, h, dy) in enumerate(((.215, .15, .02), (.235, .12, -.055), (.225, .10, -.125))): V, F = sub(*torno([(r, -.06), (r * .97, 0), (r * .8, h * .6), (r * .45, h * .92), (.0, h)], 10), 2); V = V @ rot(np.array([0, 0, 1.]), -s * (.5 + .22 * k)).T + o + [s * .035 * k, dy, 0]; V += (ruido(V, 60, 5 + k) * .008)[:, None] * [1, 1, 1]; c.peca(V, F, 'armL' if s > 0 else 'armR', bronze(1.05 - .1 * k, 2.5), 60)
    for (a, b, h) in ((.0, .2, .15), (.10, -.9, .12), (.10, 1.4, .13), (.16, .1, .11), (.15, 2.6, .10)): V, F = sub(*torno([(.034, -.02), (.024, h * .5), (.0, h)], 5), 2); V = V @ rot(np.array([0, 0, 1.]), -s * (.35 + a * 4)).T + o + [s * a, .15 - a * .5, np.sin(b) * .11]; c.peca(V, F, 'armL' if s > 0 else 'armR', lambda p, n, q: tri3(coral, p, n, 4) * [1.05, 1.05, .95], 10)
# elmo de escafandro: domo com grade, coleira e chama fria lá dentro
h = c.R[ib('head')] + [0, .085, .022]
gr = lambda p, n, q: bronze(1.05, 3)(p, n, q)
SAI['guardiao.g'] = np.array(punho(c.P, 'R')); SAI['guardiao.h'] = np.array(punho(c.P, 'L')); c.fecha('guardiao', 1.35, 1., pag=3)
# ================================================================== o velho: pescador cego de manto
P = V0 + tg('macrodetails/caucasian-male-old') + tg('macrodetails/universal-male-old-averagemuscle-minweight') + tg('head/head-age-incr', .8) + tg('head/head-invertedtriangular', .3); P = mao(mao(P, 'R', GARRA), 'L', GARRA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; X = c.P; cint = c.R[ib('spine')][1]; cab = W0[:, 4]; hd = c.R[ib('head')]; olho = np.stack([J(c.P, f'eye.{s}') for s in 'LR'])
velha = np.asarray(Image.open(f'{SK}/old_asian_male/textures/old_lightskinned_male_diffuse2.png').convert('RGB').resize((1024, 1024), Image.LANCZOS), np.float32) / 255
face = (cab > .4) & (X[:, 2] > hd[2] - .02); barba = face & (y < olho[0, 1] - .062) & (X[:, 2] > hd[2] + .0)
manto = lambda p, n, q: tri3(pano, p, n, 2.6) * np.array([.62, .60, .66]) * lim(1. + ruido(p * [3, .6, 3], 14, 8) * .7)[:, None]
def rosto(p, n, q): d = np.min(np.linalg.norm(p[:, None] - olho[None], axis=2), 1); return mix(mix((q * .55 + q.mean(1, keepdims=True) * [.50, .43, .36]) * .92, q.mean(1, keepdims=True) * [.62, .52, .46], lim(2 - d / .016) * .8), np.array([.80, .84, .84]) * np.ones_like(q), lim(1.25 - d / .0125) * (p[:, 2] > olho[0, 2]))
c.pele(corpo_mask & ((cab > .3) & (X[:, 2] > hd[2] - .05) | (W0[:, 8] + W0[:, 12] > .3) | (eb > .4) & (br > .62) | (pn > .62) & (ep > .5)), velha, rosto, 620)
c.casca(barba, .012, lambda p, n, q: np.array([.60, .58, .54]) * lim(.86 + .16 * np.sin(p[:, 0] * 420 + np.sin(p[:, 1] * 60) * 2) + .25 * ruido(p, 50, 3))[:, None], 130, 2, lambda Z: Z + (lim((olho[0, 1] - .07 - y) / .06) * .05)[:, None] * [0, -1.7, .55])
c.casca(corpo_mask & ((br < .9) | (eb < .1)) & (cab < .2) & (pn < .85) & (W0[:, 8] + W0[:, 12] < .3), .030 + .02 * lim(pn) + .018 * lim(br) * (eb > .4), manto, 440, 5)
c.casca((W0[:, 3] + cab > .35) & (X[:, 2] < hd[2] + .035) & (y > hd[1] - .09), .034, manto, 130, 5)
c.fecha('velho', 1.15, .95)
# ================================================================== saia/manto comprido: segue o quadril e um pouco as coxas
def saia(c, y0, y1, r0, r1, cor, tri, ez=.86, dob=.022, z=0., n=20):
    pf = [(r0 + (r1 - r0) * t ** .8, y0 + (y1 - y0) * t) for t in np.linspace(1, 0, 7)]; V, F = sub(*torno(pf, n, ez=ez), 1); t = lim((y0 - V[:, 1]) / (y0 - y1)); a = np.arctan2(V[:, 0], V[:, 2]); V = V + (np.sin(a * 9 + 1) * .6 + np.sin(a * 5) * .4)[:, None] * dob * t[:, None] * np.stack([np.sin(a), a * 0, np.cos(a)], 1); V[:, 2] += z; W = np.zeros((len(V), len(B))); k = t * .62; W[:, 0] = 1 - k; e = lim(V[:, 0] * 6 + .5); W[:, ib('thighL')] = k * e; W[:, ib('thighR')] = k * (1 - e); c.L.append((V, F, W, cor, tri, None))
def tecido(k, f=2.6, a=14, dob=.7): return lambda p, n, q: tri3(pano, p, n, f) * np.array(k) * lim(.96 + d8dobras_(p * [3, .5, 3], a, 8) * dob * 1.15)[:, None]
# ================================================================== Mirra: catadora, xale na cabeça, saia de retalhos
fem = np.asarray(Image.open(f'{SK}/old_caucasian_female/textures/old_lightskinned_female_diffuse.png').convert('RGB').resize((1024, 1024), Image.LANCZOS), np.float32) / 255
P = V0 + tg('macrodetails/caucasian-female-old') + tg('macrodetails/universal-female-old-averagemuscle-averageweight') + tg('head/head-age-incr', .3); P = mao(mao(P, 'R', GARRA), 'L', GARRA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; X = c.P; cint = c.R[ib('spine')][1]; cab = W0[:, 4]; hd = c.R[ib('head')]; pesc = c.R[ib('neck')][1]
c.pele(corpo_mask & ((cab > .3) & (X[:, 2] > hd[2] - .05) | (W0[:, 8] + W0[:, 12] > .3) | (eb > .4) & (br > .62) | (pn > .7) & (ep > .5)), fem, lambda p, n, q: (q * .45 + q.mean(1, keepdims=True) * [.58, .50, .44]) * [.92, .88, .84] * lim(1 + ruido(p, 60, 4) * .3)[:, None], 640)
blusa = tecido([.86, .66, .46], 3.); c.casca(corpo_mask & (cab < .2) & (y > cint - .12) & (br < .86), .026 + .022 * lim(br) * (eb > .4), blusa, 260, 4)
ret = lambda p, n, q: tri3(pano, p, n, 3) * np.stack([np.interp(np.floor(np.arctan2(p[:, 0], p[:, 2]) * 2.6 + np.floor(p[:, 1] * 7)) % 5, range(5), v) for v in ([.50, .78, .42, .86, .40], [.62, .40, .56, .70, .44], [.66, .34, .44, .46, .56])], 1) * lim(1.05 + .5 * ruido(p * [3, .5, 3], 14, 8))[:, None]
saia(c, cint + .02, .10, .165, .36, ret, 220); saia(c, cint + .03, cint - .10, .172, .20, couro_(), 50, dob=0)
xale = tecido([.42, .60, .62], 3.2, 18, .9); c.casca((W0[:, 3] + cab > .35) & (X[:, 2] < hd[2] + .045) & (y > pesc - .02), .038, xale, 150, 5); V, F = sub(*torno([(.30, -.24), (.27, -.12), (.19, -.02), (.125, .055), (.10, .10)], 14, ez=.78), 1); V[:, 2] -= .01; c.peca(V + [0, pesc, c.R[ib('neck')][2]], F, 'chest', xale, 120); SAI['mirra.g'] = np.array(punho(c.P, 'R')); c.fecha('mirra', 1.2, 1.05, pag=2)
# ================================================================== Tomé: ferreiro, avental de couro, barba curta
P = V0 + tg('macrodetails/caucasian-male-old', .4) + tg('macrodetails/caucasian-male-young', .6) + tg('macrodetails/universal-male-old-maxmuscle-maxweight', .6) + tg('macrodetails/universal-male-young-maxmuscle-averageweight', .4); P = mao(mao(P, 'R', FECHA), 'L', GARRA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; X = c.P; cint = c.R[ib('spine')][1]; cab = W0[:, 4]; hd = c.R[ib('head')]; pesc = c.R[ib('neck')][1]; olho = np.stack([J(c.P, f'eye.{s}') for s in 'LR'])
c.casca(corpo_mask & (ep > .5) & (pn > .70), .027, couro_(.7), 220, 1)
c.pele(corpo_mask & (ep < .1) & (y > cint - .02), pele_m, lambda p, n, q: q * [.86, .74, .66] * lim(1 + ruido(p, 40, 4) * .5)[:, None] * (1 - .5 * lim(ruido(p, 16, 77) * 4 - 1.2))[:, None], 640)
c.casca((cab > .4) & (y < olho[0, 1] - .050) & (X[:, 2] > hd[2] - .015), .014, lambda p, n, q: np.array([.24, .17, .12]) * lim(.8 + .6 * np.sin(p[:, 0] * 400 + np.sin(p[:, 1] * 70) * 2))[:, None], 70, 1)
c.casca((ep > .2) & (pn < .76) | ((y < cint + .02) & (eb < .1) & (ep > .02)), .020 + .012 * lim(pn), tecido([.44, .42, .48]), 240, 2)
ave = (X[:, 2] > c.R[ib('chest')][2] + .035) & (np.abs(X[:, 0]) < .145) & (y < pesc - .10) & (eb < .25) & (y > cint - .16); c.casca(ave, .030, couro_(.95), 90, 3)
V, F = sub(np.array([[x, cint - .02 - .44 * t, .165 + .03 * t - x * x * 1.6] for x in (-.19, -.10, 0, .10, .19) for t in (0, .33, .66, 1.)]), np.array([[i * 4 + j, i * 4 + j + 1, (i + 1) * 4 + j + 1] for i in range(4) for j in range(3)] + [[i * 4 + j, (i + 1) * 4 + j + 1, (i + 1) * 4 + j] for i in range(4) for j in range(3)]), 1); W = np.zeros((len(V), len(B))); W[:, 0] = 1; c.L.append((V, F, W, couro_(1.05), 400, None))
V, F = sub(*torno([(1, -.03), (1.05, -.02), (1.05, .02), (1, .03)], 12, ex=.200, ez=.165), 1); c.peca(V + [0, cint - .02, c.R[ib('hips')][2] + .01], F, 'hips', couro_(.6), 60); SAI['tome.g'] = np.array(punho(c.P, 'R')); c.fecha('tome', 1.25, 1., pag=2)
# ================================================================== Sineiro: monge sem cabeça (o sino é peça do jogo), hábito até o chão
P = V0 + tg('macrodetails/caucasian-male-old') + tg('macrodetails/universal-male-old-averagemuscle-minweight'); P = mao(mao(P, 'R', FECHA), 'L', GARRA); c = Corpo(P); br, pn, eb, ep = c.lado(); y = c.P[:, 1]; X = c.P; cint = c.R[ib('spine')][1]; pesc = c.R[ib('neck')][1]
hab = lambda p, n, q: tecido([.60, .50, .46], 3.)(p, n, q) * lim(1.05 - .85 * lim((.30 - p[:, 1]) / .3))[:, None] * lim(1 - .55 * lim(ruido(p * [2, .4, 2], 13, 71) * 4 - .9))[:, None]
c.pele(corpo_mask & ((W0[:, 8] + W0[:, 12] > .3) | (eb > .4) & (br > .62)), pele_m, lambda p, n, q: q.mean(1, keepdims=True) * [.78, .84, .78] * lim(1 + ruido(p, 60, 5) * .5)[:, None], 420)
c.casca(corpo_mask & (W0[:, 4] < .2) & (y > cint - .12) & (br < .93), .030 + .050 * lim(br - .2) * (eb > .4), hab, 380, 4); saia(c, cint + .03, .015, .185, .37, hab, 260, dob=.030)
V, F = sub(*torno([(1, -.028), (1.07, 0), (1, .028)], 12, ex=.205, ez=.178), 1); c.peca(V + [0, cint + .0, c.R[ib('hips')][2]], F, 'hips', lambda p, n, q: np.array([.62, .54, .36]) * lim(.8 + .4 * np.sin(p[:, 0] * 260 + p[:, 1] * 260))[:, None], 60)
V, F = sub(*torno([(.255, -.17), (.24, -.08), (.17, .0), (.10, .05)], 14, ez=.80), 1); c.peca(V + [0, pesc, c.R[ib('neck')][2]], F, 'chest', lambda p, n, q: hab(p, n, q) * .8, 90)
SAI['sineiro.g'] = np.array(punho(c.P, 'R')); c.fecha('sineiro', 1.2, .95, pag=2)
# ================================================================== mãos do jogador (antebraço + mão), origem no punho, dedos para -z
P = V0 + tg('macrodetails/caucasian-male-young') + tg('macrodetails/universal-male-young-averagemuscle-averageweight', .6) + tg('macrodetails/universal-male-young-maxmuscle-averageweight', .4)
for nome, s, dedos in (('mao_d', 'R', FECHA), ('mao_e', 'L', ((2, (4, 16, 14)), (3, (8, 20, 16)), (4, (13, 24, 20)), (5, (16, 28, 22)), (1, (-4, 6, 10))))):
    c = Corpo(mao(P, s, dedos)); br, pn, eb, ep = c.lado(); lad = (c.P[:, 0] > 0) == (s == 'L'); m = corpo_mask & lad & (eb > .5)
    c.pele(m & (br > .80), pele_m, lambda p, n, q: q * [.96, .92, .9] * lim(1 + ruido(p, 60, 4) * .22)[:, None], 640)
    pu = c.R[ib('hand' + s)]; el = c.R[ib('fore' + s)]; e = (pu - el) / np.linalg.norm(pu - el)
    c.casca(m & (br > .56) & (br < .955), .010, lambda p, n, q: (lambda t: np.where(((t > .955) | (np.abs(t - .80) < .02))[:, None], np.array([.30, .21, .13]) * .8, tri3(plan, p, n, 5) * [1.05, .82, .62] * lim(1.05 - .6 * (np.abs((t * 14) % 1 - .5) < .06))[:, None]))((np.linalg.norm(p - el, axis=1) / np.linalg.norm(pu - el)) * .5 + .5), 90, 2)
    c.casca(m & (br > .30) & (br < .72), .021, lambda p, n, q: tri3(pano, p, n, 4) * [.70, .62, .55] * lim(1 + ruido(p, 50, 8) * .4)[:, None], 70, 3, lambda Z: Z + c.N * (ruido(c.P, 45, 6) * .006)[:, None])
    # base: z = para o cotovelo, y = costas da mão
    kn = J(c.P, f'finger3-1.{s}'); k = np.mean([J(c.P, f'finger{f}-1.{s}') for f in (2, 5)], 0); ac = J(c.P, f'finger2-1.{s}') - J(c.P, f'finger5-1.{s}'); z = -e; yv = np.cross(ac, e) * (-1 if s == 'L' else 1); yv -= z * (yv @ z); yv /= -np.linalg.norm(yv); M = np.stack([np.cross(yv, z), yv, z]); ce, cx = punho(c.P, s); SAI[nome + '.g'] = np.array([(ce - pu) @ M.T, cx @ M.T]); 
    c.fecha(nome, 1.2, .95)
    if nome + '.v' in SAI: SAI[nome + '.v'] = (SAI[nome + '.v'] - pu) @ M.T
guarda_()
