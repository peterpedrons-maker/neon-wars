#!/usr/bin/env python3
"""O mundo de VAZANTE: praia, caverna, fortaleza afundada. Constrói a geometria, assa a luz (sol nenhum: lua, tochas, bioluminescência, 2 rebatidas) e grava tudo.
uso: mundo.py <pasta int> <saida assets>      x leste, z sul, y cima; metros; mar em y=0"""
import sys, os, json, numpy as np
from PIL import Image
from skimage.measure import marching_cubes
from scipy.interpolate import RegularGridInterpolator as RGI
import trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector
INT, OUT = sys.argv[1:3]; TEX = dict(np.load(INT + '/tex.npz')); OBJ = dict(np.load(INT + '/obj.npz')); GEN = dict(np.load(INT + '/gente.npz'))
FERAS_ = ('roupeiro', 'banhista', 'vulto', 'violante', 'cozinheiro', 'retrato', 'par1', 'par2', 'beata', 'matias', 'santa', 'carregador', 'escudeiro', 'tratador', 'montador', 'enfaixado', 'costurado', 'enfermeira', 'cirurgiao', 'bibliotecario', 'figura', 'gancheiro', 'faria1', 'faria2', 'almirante', 'rosario', 'acendedor', 'lavadeira', 'marionete', 'afogadac') # gente de gente8.py: a textura vai em dados/feras.webp, não aqui (o total de camadas não pode passar de 256)
CAM = [k for k in TEX if not k.startswith(('livros', 'navio', 'vela', 'costa', 'lajedo', 'pedra2', 'mastro', 'escada', 'cavalo', 'taca', 'pedra4') + FERAS_)]; cam = {k: i for i, k in enumerate(CAM)}; rng = np.random.default_rng(11)
def ruido(P, f, seed=1, n=6):
    r = np.random.default_rng(seed); o = 0
    for k in range(n): d = r.normal(size=3); d /= np.linalg.norm(d); o = o + np.sin(P @ d * f * r.uniform(.55, 1.6) + r.uniform(0, 6.28))
    return o / n
lim = lambda x, a=0, b=1: np.clip(x, a, b)
RAPIDO = bool(os.environ.get('RAPIDO')) # só para conferir formas: luz tosca, metade do tempo
def suave(a, b, x): t = lim((x - a) / (b - a)); return t * t * (3 - 2 * t)
# ================================================================== coletor de triângulos
G = {}      # grupo -> listas (P n,3,3  U n,3,2  L n  N n,3,3  col n  luz n  peça quebrável n)
QB = []; _QB = [-1] # peças que se quebram no jogo (codigo/quebra.js): ficam no mapa como as outras até a hora da luz e só então viram objetos separados
def poe(P, U, L, N=None, col=True, g='mundo', luz=1.):
    P = np.asarray(P, float); n = len(P)
    if n == 0: return
    if np.isnan(P).any(): print('SEM CHÃO: peça não posta', L if isinstance(L, str) else ''); return # não havia chão nem teto onde ela ia: não existe (nunca vai parar em y = 0)
    if N is None: q = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); q /= np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-9); N = np.repeat(q[:, None], 3, 1)
    G.setdefault(g, []).append((P, np.asarray(U, float), np.full(n, cam[L]) if isinstance(L, str) else np.asarray(L), N, np.full(n, col), np.full(n, luz), np.full(n, _QB[0] if g == 'mundo' else -1)))
def quads(Q, U, L, **k): Q, U = np.asarray(Q, float), np.asarray(U, float); poe(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([U[:, [0, 1, 2]], U[:, [0, 2, 3]]]), L if isinstance(L, str) else np.concatenate([L, L]), **k)
def nsuave(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); u, i = np.unique(np.round(V, 4), axis=0, return_inverse=True); i = i.ravel(); A = np.zeros((len(u), 3)); [np.add.at(A, i[F[:, k]], n) for k in range(3)]; A /= np.maximum(np.linalg.norm(A, axis=1, keepdims=True), 1e-9); return A[i]
def ry(a): c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rx(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def malha(V, F, U, L, M=np.eye(3), t=(0, 0, 0), e=1., **k): V = (np.asarray(V, float) * e) @ M.T + t; N = nsuave(V, F); poe(V[F], np.asarray(U, float)[F], L, N[F], **k)
def objeto(n, t, M=np.eye(3), e=1., **k):
    if n in FEITO: return FEITO[n](np.array(t, float), M, e)
    pg = OBJ[n + '.p']; F = OBJ[n + '.f']; many = pg.max() > 0; malha(OBJ[n + '.v'], F, OBJ[n + '.u'], np.array([cam[f'{n}{p}'] for p in pg[F[:, 0]]]) if many else n, M, t, e, **k)
def torno(perf, n, x, y, z, L, a0=0., a1=2 * np.pi, uv=(2., 2.), dentro=False, **k):
    if np.isnan(np.array(perf, float)).any() or np.isnan(x + y + z): return print('SEM CHÃO: torno não posto', L)
    p = np.array(perf, float); an = np.linspace(a0, a1, n + 1); rm = max(p[:, 0].max(), .01); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); Q, U = [], []; sg = -1 if p[-1, 1] < p[0, 1] else 1 # a textura anda pelo contorno (nas partes deitadas também), senão vira risco
    vol = max(1, round(rm * abs(a1 - a0) / uv[0])); P = lambda i, j: [x + p[j, 0] * np.sin(an[i]), y + p[j, 1], z + p[j, 0] * np.cos(an[i])]; T = lambda i, j: [i / n * vol, -(y + p[0, 1] + s[j] * sg) / uv[1]]
    for i in range(n):
        for j in range(len(p) - 1): o = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; o = o[::-1] if dentro else o; Q.append([P(*a) for a in o]); U.append([T(*a) for a in o])
    quads(Q, U, L, **k)
def caixa(a, b, L, passo=1.2, M=None, t=(0, 0, 0), uv=2., faces='xXyYzZ', **k):
    a, b = np.array(a, float), np.array(b, float)
    for ch in faces:
        e = 'xyz'.index(ch.lower()); v = b[e] if ch.isupper() else a[e]; i, j = [(2, 1), (0, 2), (0, 1)][e]; ni, nj = max(1, int(np.ceil((b[i] - a[i]) / passo))), max(1, int(np.ceil((b[j] - a[j]) / passo))); si, sj = np.linspace(a[i], b[i], ni + 1), np.linspace(a[j], b[j], nj + 1); Q, U = [], []; fl = (ch in 'xYZ')
        for p in range(ni):
            for q in range(nj):
                o = [(p, q), (p + 1, q), (p + 1, q + 1), (p, q + 1)]; o = o if fl ^ (ch in 'yY') ^ (ch in 'yY') else o[::-1]; r = []; u = []
                for (m, n) in o: w = np.zeros(3); w[e] = v; w[i] = si[m]; w[j] = sj[n]; r.append(w); u.append([si[m] / uv, (-1 if e != 1 else 1) * sj[n] / uv])
                Q.append(r); U.append(u)
        Q = np.array(Q); 
        n = np.cross(Q[0, 1] - Q[0, 0], Q[0, 2] - Q[0, 0])[e]
        if (n > 0) != ch.isupper(): Q = Q[:, ::-1]; U = [x[::-1] for x in U]
        if M is not None: Q = Q @ M.T
        quads(Q + np.array(t), U, L, **k)
FEITO = {}
def _girado(V, M, t): return np.asarray(V) @ M.T + t
def caixote(w, h, d): # caixote de tábuas com moldura e tampa meio solta
    def f(t, M, e):
        W, H, D = w * e / 2, h * e, d * e / 2; b = .055 * e
        caixa((-W + .01, 0, -D + .01), (W - .01, H - .03, D - .01), 'tabua2', .8, M=M, t=t, uv=1.1)
        for sx in (-1, 1):
            for sz in (-1, 1): caixa((min(sx * W, sx * (W - b)), 0, min(sz * (D + .012), sz * (D - b))), (max(sx * W, sx * (W - b)), H, max(sz * (D + .012), sz * (D - b))), 'tabua', 2, M=M, t=t, uv=1.1, col=False)
        for y0 in (0., H - b): 
            for sz in (-1, 1): caixa((-W, y0, min(sz * (D + .02), sz * D)), (W, y0 + b, max(sz * (D + .02), sz * D)), 'tabua', 2, M=M, t=t, uv=1.1, col=False); caixa((min(sz * (W + .02), sz * W), y0, -D), (max(sz * (W + .02), sz * W), y0 + b, D), 'tabua', 2, M=M, t=t, uv=1.1, col=False)
        R = M @ ry(.09); caixa((-W - .02, H, -D - .02), (W + .02, H + .04 * e, D + .02), 'tabua2', .9, M=R, t=t, uv=1.1)
    return f
def tonel(t, M, r=.30, h=.86): # barril de aduelas com aros, em qualquer inclinação
    pf = [(r * .80, 0), (r * .95, h * .22), (r, h * .5), (r * .95, h * .78), (r * .80, h)]; n = 11; an = np.linspace(0, 2 * np.pi, n + 1); q = lambda R, y, a: _girado([R * np.sin(a), y, R * np.cos(a)], M, t)
    for (r0, y0), (r1, y1) in zip(pf[:-1], pf[1:]): quads([[q(r0, y0, an[i]), q(r0, y0, an[i + 1]), q(r1, y1, an[i + 1]), q(r1, y1, an[i])] for i in range(n)], [[[i * .17, 1 - y0 / h * .5], [(i + 1) * .17, 1 - y0 / h * .5], [(i + 1) * .17, 1 - y1 / h * .5], [i * .17, 1 - y1 / h * .5]] for i in range(n)], 'tabua2')
    for y0, r0 in ((h * .10, .89), (h * .34, .985), (h * .62, .985), (h * .86, .89)): quads([[q(r * r0 + .012, y0, an[i]), q(r * r0 + .012, y0, an[i + 1]), q(r * r0 + .012, y0 + .045, an[i + 1]), q(r * r0 + .012, y0 + .045, an[i])] for i in range(n)], [[[i * .2, .1], [(i + 1) * .2, .1], [(i + 1) * .2, .05], [i * .2, .05]]] * n if False else [[[i * .2, .1], [(i + 1) * .2, .1], [(i + 1) * .2, .05], [i * .2, .05]] for i in range(n)], 'ferrugem', col=False)
    for y, sg in ((h - .03, 1), (.03, -1)): T_ = [[q(r * .81, y, an[i]), q(r * .81, y, an[i + 1]), q(0, y, 0), q(0, y, 0)] for i in range(n)]; U_ = [[[np.sin(a) * .3, np.cos(a) * .3], [np.sin(b) * .3, np.cos(b) * .3], [0, 0], [0, 0]] for a, b in zip(an[:-1], an[1:])]; T_, U_ = (T_, U_) if sg > 0 else ([x[::-1] for x in T_], [x[::-1] for x in U_]); quads(T_, U_, 'tabua')
def tres_barris(t, M, e): tonel(t + M @ [-.34, 0, -.1], M); tonel(t + M @ [.32, 0, -.22], M @ ry(1.)); tonel(t + M @ [-.36, .30, .56], M @ rz(-np.pi / 2) @ ry(.4), .29, .8)
FEITO.update(caixa=caixote(.52, .40, .40), caixa2=caixote(.62, .52, .62), barris=tres_barris, barril=lambda t, M, e: tonel(t, M, .31 * e, .92 * e))
def carta(p, larg, alt, ang, L, u=1., v=1., col=False, g='duplo', nx=1, ny=1, incl=0, **k): # p = centro do topo
    M = ry(ang) @ rx(incl); Q, U = [], []
    for i in range(nx):
        for j in range(ny): f = lambda a, b: (M @ [(a / nx - .5) * larg, -b / ny * alt, 0]) + p; o = [(i, j + 1), (i + 1, j + 1), (i + 1, j), (i, j)]; Q.append([f(*a) for a in o]); U.append([[a / nx * u, b / ny * v] for a, b in o])
    quads(Q, U, L, col=col, g=g, **k)
LUZ = []; CHAMA = []; ENT = []; AGUA = []; FEIXE = []
def luz(x, y, z, cor, r, i=1., f=0): np.isnan(x + y + z) or LUZ.append((np.array([x, y, z], float), np.array(cor, float) * i, r, f))
FOGO = (1., .50, .17); MAR = (.16, .72, .62); LUA = (.36, .50, .68); FRIO = (.35, .85, .95)
# ================================================================== PRAIA + CAVERNA (campo de distância -> marching cubes grosso)
def mirante(x, z): return 2.9 * suave(-4.6, -10.6, x) * suave(9.6, 7.6, z) * suave(-19.6, -17.2, x) # sobe pela beira do penhasco e dá vista para o casco e para o portão
PEDROES = [(4.7, 13.9, 1.7, 4.6), (10.9, 15.6, 2.1, 6.2), (10.2, 8.2, 1.45, 5.4), (-7.6, 23.4, 1.3, 2.6)]
def praia(x, z): return mirante(x, z) + 1.75 - 2.05 * suave(6, 27, z) - 2.4 * suave(25, 44, z) + .35 * suave(8, 1, z) + .55 * suave(14, 25, np.abs(x)) * suave(30, 10, z) - .62 * suave(7.5, 2.5, np.hypot(x + 23.2, z - 3.5))
def enseada(x, z): # >0 dentro da enseada
    a = 1 - np.sqrt((x / 25.) ** 2 + ((z - 20) / 21.) ** 2); w = np.where(z > 20, 1 - np.abs(x) / (25 + (z - 20) * .55), a); return np.maximum(np.where(z > 20, w, a) * 21, 4.6 - np.hypot(x + 22.8, z - 5.))
# trechos da caverna: (a, b, raio, altura) nos pés
TR = [((18, -2.6, 31.5), (38, -3.1, 31.5), 1.75, 2.7), ((15.5, -1.5, 29.6), (20.5, -2.6, 31.3), 2.5, 3.6), ((6, 1.7, 4), (8, 1.2, -6), 1.9, 3.4), ((8, 1.2, -6), (11, .7, -12), 1.7, 3.0), ((11, .7, -12), (13, .55, -17), 3.4, 4.2), ((13, .55, -17), (15.5, .55, -20), 5.6, 6.0),
      ((12, .6, -21), (5, 1.0, -24), 1.45, 2.7), ((5, 1.0, -24), (0, 1.05, -26), 3.6, 3.7), ((16, .7, -23), (18.5, 1.6, -29), 1.7, 3.2), ((18.5, 1.6, -29), (16, 2.6, -36), 4.6, 9.5), ((16, 2.6, -36), (13.2, 3.0, -39), 4.2, 8.), ((13.2, 3.0, -39), (6.6, 3.95, -43.0), 2.5, 4.1), ((6.6, 3.95, -43.0), (4.5, 4.0, -48), 2.35, 3.8)]
SEG = [((0, 1.05, -26), (-6.2, 1.05, -27.4), 1.25, 2.3), ((-6.2, 1.05, -27.4), (-9.5, 1.0, -28), 2.7, 3.2)]
POCAS = [(17.8, -17.6, 3.6, 1.35), (20.2, -34.5, 3.4, 1.5), (-10.8, -28.6, 1.2, .5)]
def capsulas(P, lista):
    d = np.full(len(P), -9.)
    for a, b, r, h in lista:
        a, b = np.array(a, float), np.array(b, float); ab = b - a; t = lim(((P[:, [0, 2]] - a[[0, 2]]) @ ab[[0, 2]]) / (ab[[0, 2]] @ ab[[0, 2]])); c = a + t[:, None] * ab; piso = c[:, 1]
        for x, z, R, f in POCAS: piso = piso - f * lim(1.25 - np.hypot(P[:, 0] - x, P[:, 2] - z) / R) ** 1.0
        k = h * .30; e = np.sqrt((P[:, 0] - c[:, 0]) ** 2 + (P[:, 2] - c[:, 2]) ** 2 + ((P[:, 1] - c[:, 1] - k) * r / (h - k)) ** 2); q = np.minimum(r - e + ruido(P, .95, 5) * .55 * min(1, r / 2.2) + ruido(P, 2.3, 6) * .22, P[:, 1] - piso + ruido(P * [1, 0, 1], 1.3, 8) * .10); m = 5.; d = np.maximum(d, q)
    return d
MOLA = [(83.6, 3.0, .7, 1.0), (78.6, -17.6, .7, 1.1)]; CHAPEU = (82.4, -20.4, 3.3, 2.2, .5) # cogumelos-mola (iguais em codigo/entranhas.js) e o chapéu que se alcança com eles
AQUI = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'; ETAPA = 'e_campo'; exec(open(AQUI + '/entranhas.py').read())
def ar(P, segredo=True):
    x, y, z = P.T; b = praia(x, z) + ruido(P * [1, 0, 1], .9, 2) * .16; e = enseada(x, z) + ruido(P, .33, 3) * 2.6 + ruido(P, .95, 4) * .9 - lim(y, 0, 16) * -.10; e = np.maximum(e, 4.3 - np.hypot(x + 22.9, z - 4.8) + ruido(P, .95, 4) * .5); topo = 12.5 + ruido(P * [1, 0, 1], .22, 9) * 3.2 + suave(4, -8, z) * 3
    fora = np.minimum(y - b, np.maximum(e, y - topo))
    for x_, z_, r_, h_ in PEDROES: fora = np.minimum(fora, np.maximum(np.hypot(x - x_, z - z_) - r_ * (1.12 - .5 * lim(y / h_, 0, 1.2)) + ruido(P, 1.1, 14) * .42, (y - h_) * .8 + ruido(P, .9, 15) * .3))
    a_, b_ = np.array([10.8, 5.3, 15.2]), np.array([10.3, 4.7, 8.4]); t_ = lim((P - a_) @ (b_ - a_) / ((b_ - a_) @ (b_ - a_))); fora = np.minimum(fora, np.linalg.norm(P - (a_ + t_[:, None] * (b_ - a_)) - np.stack([0 * t_, .9 * np.sin(np.pi * t_), 0 * t_], 1), axis=1) - 1.0 + ruido(P, 1.1, 16) * .3)
    return np.maximum(np.maximum(fora, capsulas(P, TR + (SEG if segredo else []))), entranhas(P))
H = .86; gx, gy, gz = np.arange(-37, 127.4, H), np.arange(-3.6 - 21 * H, 21, H), np.arange(-50, 48.1, H); X = np.stack(np.meshgrid(gx, gy, gz, indexing='ij'), -1); fo = X.shape[:3]
def cubos(seg):
    S = ar(X.reshape(-1, 3), seg).reshape(fo); V, F, N, _ = marching_cubes(S, 0.); V = V * H + [gx[0], gy[0], gz[0]]; g = [RGI((gx, gy, gz), q, bounds_error=False, fill_value=0) for q in np.gradient(S, H)]; N = np.stack([q(V) for q in g], 1); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); c = V[F]; k = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); s = (k * N[F].mean(1)).sum(1) < 0; F[s] = F[s][:, ::-1]; return V, N, F
def pedra(V, N, F, g='mundo', col=True, luz=1.):
    P = V[F]; m = P.mean(1); k = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); k /= np.maximum(np.linalg.norm(k, axis=1, keepdims=True), 1e-9); fora = enseada(m[:, 0], m[:, 2]) > -3; ab = np.abs(k); ch = k[:, 1] > .62; al = ab.argmax(1); U = np.where((ab[:, 0] > ab[:, 2])[:, None, None], P[:, :, [2, 1]] * [1, -1], P[:, :, [0, 1]] * [1, -1]); U = np.where((ab[:, 1] > .62)[:, None, None], P[:, :, [0, 2]], U) / 2.
    # 200..204 = pedra e chão misturados: quem escolhe a textura é o desenho (motor.js), pixel a pixel, para não haver corte reto entre triângulos
    alt = m[:, 1]; L = np.where(fora, 200, 201); degrau = fora & (alt > praia(m[:, 0], m[:, 2]) + 1.0); Lc = np.where(fora, np.where(degrau, 204, 202), 203); poe(P, U, np.where(ch, Lc, L), N[F], col, g, luz)
V, N, F = cubos(True); m = V[F].mean(1)
SAL = (-16, 8, -66, -46) # átrio
some = ((m[:, 2] < -46.05) & (m[:, 0] < 9)) | ((np.abs(m[:, 0] + 23.5) < 1.75) & (m[:, 2] < 2.2) & (m[:, 1] > 1.55) & (m[:, 1] < 6)) | (m[:, 1] > 19.6) | (m[:, 2] > 46) | ((m[:, 2] < -14) & (m[:, 1] > 13)) | ((enseada(m[:, 0], m[:, 2]) < -11) & (m[:, 1] > 11)) | (np.abs(m[:, 0]) > 35.8) & ((m[:, 2] > 9) | (m[:, 1] > 3) & ~((m[:, 0] > 34) & (m[:, 0] < 56) & (m[:, 2] > -9) & (m[:, 2] < 8) & (m[:, 1] < 6.5))) | (m[:, 1] < -3.3) & (m[:, 2] > 9) | cortaE(m) | ((m[:, 0] > 11.7) & (m[:, 0] < 14.3) & (m[:, 1] > 7.7) & (m[:, 1] < 10.2) & (m[:, 2] > -44) & (m[:, 2] < -39.4))
pedra(V, N, F[~some])
# parede falsa: o que existe na caverna fechada e não existe na aberta
V2, N2, F2 = cubos(False); m2 = V2[F2].mean(1); from scipy.spatial import cKDTree; d = cKDTree(m).query(m2)[0]; k = (d > .02) & (m2[:, 0] > -5) & (m2[:, 0] < -1.) & (np.abs(m2[:, 2] + 26.6) < 3.2) & (m2[:, 1] < 5); pedra(V2, N2, F2[k], g='segredo', col=True); print('caverna', len(F) - some.sum(), 'tri; parede falsa', k.sum(), np.round(m2[k].mean(0), 1)); SEGREDO = m2[k].mean(0)
# ================================================================== ALVENARIA em células de 1 m
CEL = {}; FURO = set(); POCO = {(i, j) for i in (28, 29) for j in (-99, -98, -97)}; AQUI = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'
def _fixa(h, x0, z0, x1, z1): # a altura é calculada NA HORA e guardada: um nome reaproveitado em outro arquivo já apagou as paredes da capela
    V = {(x, z): h(x, z) for x in range(int(x0), int(x1) + 1) for z in range(int(z0), int(z1) + 1)}
    def k(x, z):
        v = V.get((x, z)); return h(x, z) if v is None else v
    k.V, k.h = V, h; return k
def sala(x0, z0, x1, z1, piso, teto, mp='piso', mw='arenito', mt='teto', base=None, aberto=False):
    f = piso if callable(piso) else (lambda x, z, p=piso: p); c = teto if callable(teto) else (lambda x, z, p=teto: p)
    f, c = _fixa(f, x0, z0, x1, z1), _fixa(c, x0, z0, x1, z1)
    for i in range(int(x0), int(x1)):
        for j in range(int(z0), int(z1)): CEL[i, j] = (f, c, mp, mw, mt, base, aberto)
def abob(eixo, c0, meia, h, f): # abóbada: baixa nas beiradas
    return lambda x, z: f(x, z) + h - 1.15 * (abs((x if eixo == 'x' else z) - c0) / meia) ** 2.2
# átrio afundado
sala(-16, -66, 8, -46, 4., 7.4, 'piso', 'arenito', 'teto', 'arenito_m'); sala(-9, -66, 1, -46, 4., 11., 'xadrez', 'arenito', 'teto', 'arenito_m'); sala(-7, -62, -1, -50, 2.7, 11., 'mosaico', 'limo', 'teto')
sala(8, -57, 9, -55, 4., 6.4, 'laje', 'arenito', 'teto', 'arenito_m'); sala(9, -60, 15, -53, 4., 7., 'laje', 'reboco', 'teto', 'arenito_m')   # abrigo da concha (leste): porta estreita, onde a Mirra se esconde
# guarda
sala(-19, -58, -16, -55, 4., 6.8, 'piso', 'parede', 'teto', 'parede_m'); sala(-31, -62, -19, -50, 4., 8.2, 'laje', 'parede', 'tabua', 'parede_m')
for k_ in range(3): sala(-31 + k_ * 4, -66, -28 + k_ * 4, -62, 4., 6.8, 'laje', 'limo', 'teto')                                  # celas ao norte
# a passagem de volta à praia está em voltas.py
# antecâmara e ligação com a comporta
sala(-6, -67, -2, -66, 4., 8.6, 'xadrez', 'arenito', 'arenito', 'arenito_m'); sala(-8, -74, 0, -67, 4., lambda x, z: 8.6 - 2. * (abs(x + 4) / 4) ** 2, 'piso', 'arenito', 'teto', 'arenito_m'); sala(-6, -79, -2, -74, 4., lambda x, z: 8. - 1.6 * (abs(x + 4) / 2) ** 2, 'xadrez', 'arenito', 'teto', 'arenito_m')
sala(-7, -106, -1, -101, 4., 11., 'leque', 'arenito', 'arenito', 'arenito_m')
FECHA = set(); ABRE = {}; CAMADA = 'base'; SEMCHAO = set(); PELE = {} # SEMCHAO: células sem piso (camada, i, j). PELE: textura que cada parede com vão tinha. ABRE: (camada, i, j, di, dj) -> (y0, y1), vão na parede. FECHA: parede entre duas salas vizinhas da mesma camada
ETAPA = 'celas'; exec(open(AQUI + '/cidade.py').read()); exec(open(AQUI + '/paco.py').read()); ETAPA = 'v_celas'; exec(open(AQUI + '/voltas.py').read()); ETAPA = 'w_celas'; exec(open(AQUI + '/voltas2.py').read()); ETAPA = 'r_celas'; exec(open(AQUI + '/rodas.py').read()); ETAPA = 'e_celas'; exec(open(AQUI + '/entranhas.py').read()); ETAPA = 'c_celas'; exec(open(AQUI + '/cais.py').read()); ETAPA = 'k_celas'; exec(open(AQUI + '/canil.py').read()); ETAPA = 'z_celas'; exec(open(AQUI + '/lazareto.py').read()); ETAPA = 'n_celas'; exec(open(AQUI + '/cemiterio.py').read()); ETAPA = 's_celas'; exec(open(AQUI + '/segredos.py').read()); ETAPA = 't_celas'; exec(open(AQUI + '/termas.py').read())
AR = (-4., 4., -90., 13.) # arena: centro x, piso, z, raio
def alvenaria():
    fu = lambda p: [p[0] / 2, p[2] / 2]
    for (i, j), (f, c, mp, mw, mt, base, ceu_) in CEL.items():
        x0, x1, z0, z1 = i, i + 1, j, j + 1; dentro = f(i, j) > 0 and np.hypot(i + .5 - AR[0], j + .5 - AR[2]) < AR[3] - .7
        if dentro: continue
        q = [[x0, f(x0, z1), z1], [x1, f(x1, z1), z1], [x1, f(x1, z0), z0], [x0, f(x0, z0), z0]]; (i, j) in POCO and f(i, j) > -9 or (CAMADA, i, j) in SEMCHAO or quads([q], [[fu(p) for p in q]], mp); q = [[x0, c(x0, z0), z0], [x1, c(x1, z0), z0], [x1, c(x1, z1), z1], [x0, c(x0, z1), z1]]; mt and quads([q], [[fu(p) for p in q]], mt)
        for di, dj, a, b in ((0, -1, (x0, z0), (x1, z0)), (0, 1, (x1, z1), (x0, z1)), (-1, 0, (x0, z1), (x0, z0)), (1, 0, (x1, z0), (x1, z1))):
            v = CEL.get((i + di, j + dj)) if (CAMADA, i, j, di, dj) not in FECHA else None; u0, u1 = ((a[0], b[0]) if di == 0 else (a[1], b[1])); fa, fb, ca, cb = f(*a), f(*b), c(*a), c(*b)
            if (i, j, di, dj) in FURO: continue
            if v is not None and ceu_ and v[6]: v = (v[0], lambda x, z, k=c: k(x, z)) + v[2:]
            if v is None and f(i, j) > 0 and np.hypot(i + di + .5 - AR[0], j + dj + .5 - AR[2]) < AR[3]: continue
            fx = [(fa, fb, ca, cb)] if v is None else [z for z in ((fa, fb, max(fa, v[0](*a)), max(fb, v[0](*b))), (min(ca, max(fa, v[1](*a))), min(cb, max(fb, v[1](*b))), ca, cb)) if max(z[2] - z[0], z[3] - z[1]) > .02]
            vao = ABRE.get((CAMADA, i, j, di, dj))
            if vao: PELE[CAMADA, i, j, di, dj] = lambda h, mw=mw, base=base, i=i, j=j, y0=min(vao): base if base and h < 2 and v is None else mw(i + .5 - di * .4, y0 + h, j + .5 - dj * .4) if callable(mw) else mw; fx = [w for ya, yb, ta, tb in fx for w in ((ya, yb, min(ta, vao[0]), min(tb, vao[0])), (max(ya, vao[1]), max(yb, vao[1]), ta, tb)) if max(w[2] - w[0], w[3] - w[1]) > .02]
            for ya, yb, ta, tb in fx:
                n = max(1, int(round(max(ta - ya, tb - yb))))
                for s in range(n):
                    l = lambda p, q, t: p + (q - p) * t; q = [[a[0], l(ya, ta, s / n), a[1]], [b[0], l(yb, tb, s / n), b[1]], [b[0], l(yb, tb, (s + 1) / n), b[1]], [a[0], l(ya, ta, (s + 1) / n), a[1]]]; mid = np.mean(q, 0); L = (base if base and mid[1] < min(f(*a), f(*b)) + 2 and v is None else mw(mid[0] - di * .4, mid[1], mid[2] - dj * .4) if callable(mw) else mw)
                    uv = [[(u / 2), -(y - (min(fa, fb) if L.endswith('_m') else 0)) / 2] for u, y in zip((u0, u1, u1, u0), (p[1] for p in q))]
                    if v is None and dj == 1 and j == -47 and i >= 1: # parede sul do átrio: arrombada pela caverna
                        t = np.array(mid)[None] + [0, 0, .5]
                        if capsulas(t, TR)[0] > .42: continue
                        quads([q[::-1]], [uv[::-1]], L)
                    if v is None and i < 0 and f(i, j) > 0 and (j == 1 and dj == 1 or j == -106 and dj == -1): continue # boca para a praia e varanda
                    quads([q], [uv], L)
                if v is None and not vao and min(ta - ya, tb - yb) > 1.6 and not (i < 0 and f(i, j) > 0 and (j == 1 and dj == 1 or j == -106 and dj == -1)) and not (dj == 1 and j == -47): PAREDE[i, j, di, dj] = (np.array([a[0], a[1]], float), np.array([b[0], b[1]], float), max(ya, yb), min(ta, tb), CEL[i, j][3] if isinstance(CEL[i, j][3], str) else '')
PAREDE = {}
def marcas(): # rachas, limo escorrido, água suja e raízes, coladas 1 cm à frente da parede
    r = np.random.default_rng(12)
    for (i, j, di, dj), (a, b, y0, y1, mat) in PAREDE.items():
        if r.random() > .30: continue
        d = b - a; viz = [(i + int(e * d[0]), j + int(e * d[1]), di, dj) in PAREDE for e in (-1, 1)]; k = str(r.choice(['limo_d', 'escorre', 'racha', 'raiz_d'], p=[.36, .30, .20, .14])); fr = .98; w = r.uniform(.9, 1.7) if all(viz) else .96; w = min(w, 1.9); u = .5 + (r.uniform(-1, 1) * (1.45 - w / 2) if all(viz) else 0)
        h = min(w * r.uniform(1.0, 1.7), (y1 - y0) * .9); top = y1 - .02 if k in ('limo_d', 'raiz_d') or r.random() < .5 else r.uniform(y0 + h, y1); n = np.array([-di, 0, -dj]) * .014; p = lambda t, y: np.array([a[0] + d[0] * t, y, a[1] + d[1] * t]) + n; e = r.random() < .5; ua, ub = (.999, 0) if e else (0, .999)
        if mat not in ('arenito', 'arenito_m', 'parede', 'parede_m', 'limo', 'lasca', 'reboco', 'pedra', 'tabua'): continue # limo e água suja em parede de sal, azulejo, papel ou vidro não fazem sentido
        if mat in ('reboco', 'tabua'): k = 'escorre' if k != 'racha' or mat == 'tabua' else k
        if k != 'racha': # escorre e pende de algum lugar: do teto ou de uma saliência, nunca do meio da parede
            c_ = p(u, y1 - .25) + n * 5; t_ = topo_(*c_)
            if not t_ - y1 < .35: continue
            top = y1 - .02
        quads([[p(u - w / 2, top - h), p(u + w / 2, top - h), p(u + w / 2, top), p(u - w / 2, top)]], [[[ua, .999], [ub, .999], [ub, 0], [ua, 0]]], k, col=False)
alvenaria(); CEL_1 = CEL
FURO_1 = FURO
for E_ in ('fundo', 'alto'): CEL = {}; ETAPA = E_; FURO = set() if E_ == 'fundo' else FURO_1; exec(open(AQUI + '/fundo.py').read()); alvenaria()
CEL = {}; ETAPA = CAMADA = 'sup'; FURO = set(); exec(open(AQUI + '/voltas.py').read()); alvenaria()
CEL = {}; ETAPA = 'w_sup'; CAMADA = 'sup2'; FURO = set(); exec(open(AQUI + '/voltas2.py').read()); alvenaria()
CEL = {}; ETAPA = 'r_sup'; CAMADA = 'rod'; FURO = set(); exec(open(AQUI + '/rodas.py').read()); alvenaria()
CEL = {}; ETAPA = 'e_min2'; CAMADA = 'min2'; FURO = set(); exec(open(AQUI + '/entranhas.py').read()); alvenaria()
for E_ in ('f1', 'f2', 'f3', 'f4', 'topo'):
    CEL = {}; ETAPA = E_; FURO = set(); exec(open(AQUI + '/paco.py').read())
    if E_ in ('f1', 'f4'): ETAPA = 'w_' + E_; exec(open(AQUI + '/voltas2.py').read())
    alvenaria()
CEL = {}; ETAPA = 'k_can'; CAMADA = 'can'; FURO = set(); exec(open(AQUI + '/canil.py').read()); alvenaria()
CEL = {}; ETAPA = 'k_alto'; CAMADA = 'can2'; FURO = set(); exec(open(AQUI + '/canil.py').read()); alvenaria()
CEL = {}; ETAPA = 'z_laz'; CAMADA = 'laz'; FURO = set(); exec(open(AQUI + '/lazareto.py').read()); alvenaria()
CEL = {}; ETAPA = 'z_alto'; CAMADA = 'laz2'; FURO = set(); exec(open(AQUI + '/lazareto.py').read()); alvenaria()
CEL = {}; ETAPA = 's_seg'; CAMADA = 'seg'; FURO = set(); exec(open(AQUI + '/segredos.py').read()); alvenaria()
for E_ in ('t_ter', 't_ter2'): CEL = {}; ETAPA = E_; CAMADA = E_[2:]; FURO = set(); exec(open(AQUI + '/termas.py').read()); alvenaria()
CEL = CEL_1; FURO = FURO_1
def escadinha(x0, x1, z0, z1, y0, y1, eixo, n): # degraus para a piscina do átrio, com rampa invisível
    for k in range(n):
        t0, t1 = k / n, (k + 1) / n; y = y0 + (y1 - y0) * t1
        if eixo == 'x': caixa((x0 + (x1 - x0) * t0 if x1 > x0 else x0 + (x1 - x0) * t1, min(y0, y1) - .1, z0), (x0 + (x1 - x0) * t1 if x1 > x0 else x0 + (x1 - x0) * t0, y, z1), 'laje', 1.5, col=False)
        else: caixa((x0, min(y0, y1) - .1, min(z0 + (z1 - z0) * t0, z0 + (z1 - z0) * t1)), (x1, y, max(z0 + (z1 - z0) * t0, z0 + (z1 - z0) * t1)), 'laje', 1.5, col=False)
    a = [[x0, y0, z0], [x0, y0, z1], [x1, y1, z1], [x1, y1, z0]] if eixo == 'x' else [[x0, y0, z0], [x1, y0, z0], [x1, y1, z1], [x0, y1, z1]]; q = np.array(a, float); n_ = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n_[1] > 0 else q[::-1]; quads([q], [[[0, 0]] * 4], 'laje', g='invisivel')
escadinha(-5.5, -2.5, -52.2, -50, 2.7, 4., 'z', 6); escadinha(-5.5, -2.5, -59.8, -62, 2.7, 4., 'z', 6)
# colunas, arcos e molduras do átrio
def coluna(x, z, y0, y1, r=.52, L='arenito', L0='arenito_m'):
    torno([(r * 1.55, 0), (r * 1.55, .22), (r * 1.35, .34), (r * 1.12, .46), (r, .6), (r, 2.)], 10, x, y0, z, L0); n = max(1, int((y1 - y0 - 3) / 1.2)); torno([(r, 2 + (y1 - y0 - 3.) * k / n) for k in range(n + 1)] + [(r * 1.18, y1 - y0 - .85), (r * 1.2, y1 - y0 - .7), (r * 1.7, y1 - y0 - .3), (r * 1.75, y1 - y0)], 10, x, y0, z, L)
def arco(a, b, y, fl, esp=.62, alt=.75, L='arenito', n=8): # arco ogival entre dois pontos do chão
    a, b = np.array(a, float), np.array(b, float); d = b - a; c = np.linalg.norm(d); d /= c; lado = np.array([-d[1], d[0]]); f = lambda t: fl * (1 - (abs(2 * t - 1)) ** 1.9) ** .8; Q, U = [], []
    p = lambda t, s, h: [a[0] + d[0] * c * t + lado[0] * s, y + f(t) + h, a[1] + d[1] * c * t + lado[1] * s]; e = esp / 2
    for k in range(n):
        t, w = k / n, (k + 1) / n
        for q, v in (([p(t, -e, 0), p(w, -e, 0), p(w, e, 0), p(t, e, 0)], [[t * c / 2, 0], [w * c / 2, 0], [w * c / 2, .3], [t * c / 2, .3]]), ([p(t, e, 0), p(w, e, 0), p(w, e, alt), p(t, e, alt)], [[t * c / 2, .4], [w * c / 2, .4], [w * c / 2, 0], [t * c / 2, 0]]), ([p(w, -e, 0), p(t, -e, 0), p(t, -e, alt), p(w, -e, alt)], [[w * c / 2, .4], [t * c / 2, .4], [t * c / 2, 0], [w * c / 2, 0]])): Q.append(q); U.append(v)
    Q = np.array(Q); 
    if np.cross(Q[0, 1] - Q[0, 0], Q[0, 2] - Q[0, 0])[1] > 0: Q = Q[:, ::-1]; U = [u[::-1] for u in U]
    quads(Q, U, L, col=False)
CZ = (-49., -53.6, -58.2, -62.8)
for x in (-8.6, .6):
    for z in CZ: coluna(x, z, 4., 8.6, .50); torno([(.34, 0), (.34, .12), (.19, .26), (.17, 1.75), (.30, 1.95), (.34, 2.45)], 8, x, 8.6, z, 'arenito', col=False) # em cima, coluna fina: a galeria precisa enxergar a nave
    for a, b in zip((-46.2,) + CZ, CZ + (-65.8,)): arco((x, a), (x, b), 10.1, .55, .36, .4)
for z in CZ: arco((-8.6, z), (.6, z), 9.7, .9, .4, .45, n=10); arco((-15.9, z), (-8.6, z), 5.9, 1.05, .5, .6); arco((.6, z), (7.9, z), 5.9, 1.05, .5, .6)
ARCOS = []
def moldura(x, z, larg, y0, alt, eixo='x', L='arenito', p=.55, s=.45, arq=True): # portal de pedra com verga em arco
    ARCOS.append((x, z, larg / 2, s, y0 + alt, eixo, p, .55 if arq else .12))
    M = np.eye(3) if eixo == 'x' else ry(np.pi / 2); t = (x, 0, z); w = larg / 2
    for e in (-1, 1): caixa((min(e * w, e * (w + s)), y0, -p / 2), (max(e * w, e * (w + s)), y0 + alt, p / 2), 'arenito_m' if L == 'arenito' else L, 1.2, M=M, t=t, faces='xXzZ')
    n = 8; Q, U = [], []
    for k in range(n):
        a, b = np.pi * k / n, np.pi * (k + 1) / n; f = lambda an, r, zz: [np.cos(an) * r, y0 + alt - (0 if arq else 0) + np.sin(an) * r * (.55 if arq else .12), zz]; r0, r1 = w, w + s
        for zz, o in ((p / 2, 1), (-p / 2, -1)): q = [f(a, r0, zz), f(a, r1, zz), f(b, r1, zz), f(b, r0, zz)]; Q.append(q if o > 0 else q[::-1]); u = [[a * w / 2, .3], [a * w / 2, 0], [b * w / 2, 0], [b * w / 2, .3]]; U.append(u if o > 0 else u[::-1])
        q = [f(a, r0, -p / 2), f(a, r0, p / 2), f(b, r0, p / 2), f(b, r0, -p / 2)]; Q.append(q); U.append([[a * w / 2, 0], [a * w / 2, .3], [b * w / 2, .3], [b * w / 2, 0]])
    quads(np.array(Q) @ M.T + t, U, L if L != 'arenito_m' else 'arenito')
moldura(-4, -65.9, 4., 4., 3.2); moldura(-15.9, -56.5, 3., 4., 2., 'z', p=.6); moldura(-19., -56.5, 3., 4., 2., 'z', p=.5); moldura(-23.5, -50., 3., 4., 2.2, p=.5); moldura(8.05, -56, 2., 4., 1.75, 'z', p=.4, s=.34); moldura(-4, -74., 4., 4., 2.8, p=.5); moldura(-4, -77.2, 4., 4., 2.9, p=.9)
# tímpano que fecha a porta grande acima da altura das folhas
caixa((-6, 7.2, -66.4), (-2, 8.6, -66.1), 'arenito', faces='zZy')
# fachada da passagem na praia
for e in (-1, 1): caixa((-23.5 + (e * 1.5 if e > 0 else -3.1), .2, .2), (-23.5 + (3.1 if e > 0 else -1.5), 5.4, 2.4), 'parede_m', 1.1)
caixa((-26.6, 5.1, .2), (-20.4, 7.0, 2.4), 'parede', 1.1); caixa((-26.9, 7.0, .0), (-20.1, 7.35, 2.6), 'arenito', 1.3); moldura(-23.5, 2.38, 2.8, 1.8, 1.9, p=.5, s=.35)
objeto('leao', (-23.5, 5.45, 2.4), e=2.4); caixa((-25.05, 1.2, 1.85), (-21.95, 1.92, 3.7), 'laje', 1.2, faces='xXYZ') # soleira: tapa o vão entre o piso da passagem e a areia
# ---------------------------------------------------------------- arena da comporta
cx, py, cz, R = AR; n = 30; an = np.linspace(0, 2 * np.pi, n + 1)
def furo(a, y): x, z = cx + R * np.sin(a), cz + R * np.cos(a); return (z > cz and abs(x + 4) < 2.05 and y < 8.0) or (z < cz and abs(x + 4) < 3.0 and y < 11.)
for i in range(n):
    for k in range(9):
        y0, y1 = py + k, py + k + 1; a, b = an[i], an[i + 1]
        if furo((a + b) / 2, (y0 + y1) / 2): continue
        P = lambda q, y: [cx + R * np.sin(q), y, cz + R * np.cos(q)]; u = lambda q: q * R / 2; q = [P(b, y0), P(a, y0), P(a, y1), P(b, y1)]; quads([q], [[[u(b), -(y0 - py) / 2], [u(a), -(y0 - py) / 2], [u(a), -(y1 - py) / 2], [u(b), -(y1 - py) / 2]]], 'arenito_m' if k < 2 else ('coral' if k == 6 else 'arenito'))
torno([(R, 13), (R - .35, 13.2), (R - .4, 13.6), (R - .9, 15), (R - 3.2, 17.6), (R - 6.4, 19.4), (3.6, 20.4), (3.4, 21.6)], n, cx, 0, cz, 'arenito', dentro=True, col=False)
for r0, r1, L in ((0, 2.4, 'selo'), (2.4, 5.2, 'leque'), (5.2, 6., 'mosaico'), (6., 9.6, 'leque'), (9.6, 10.4, 'mosaico'), (10.4, R + .3, 'piso')):
    m = 24 if r0 else 12; a = np.linspace(0, 2 * np.pi, m + 1); f = lambda r, q: [cx + r * np.sin(q), py, cz + r * np.cos(q)]; g_ = lambda p: [(p[0] - cx) / 4.8 + .5, (p[2] - cz) / 4.8 + .5] if L == 'selo' else [p[0] / 2, p[2] / 2]
    for i in range(m): q = [f(r0, a[i]), f(r1, a[i]), f(r1, a[i + 1]), f(r0, a[i + 1])]; quads([q], [[g_(p) for p in q]], L)
for k in range(12):
    a = 2 * np.pi * (k + .5) / 12
    if k in (0, 11) or k in (5, 6): a += {0: .06, 11: -.06, 5: -.06, 6: .06}[k]
    x, z = cx + (R - .35) * np.sin(a), cz + (R - .35) * np.cos(a); coluna(x, z, py, 13.2, .46)
for x in (-7.6, -.4): coluna(x, -101.6, 4., 11.6, .6)
moldura(-4, -102.4, 6., 4., 6., p=.7, s=.5, arq=False)
# terraço final sobre a cidade afundada
caixa((-9, 3.4, -113), (1, 4., -106), 'leque', 1.2, faces='YzxX'); 
caixa((-9, 4, -113), (-8.6, 4.9, -106), 'arenito', 1.2)
caixa((-9, 4, -113), (1, 4.9, -112.6), 'arenito', 1.2); caixa((-9.6, 4, -106.2), (-7, 13, -105.8), 'arenito', 1.5); caixa((-1, 4, -106.2), (1.6, 13, -105.8), 'arenito', 1.5); caixa((-9.6, 11, -106.2), (1.6, 13, -105.8), 'arenito', 1.5)
# ================================================================== torres vistas da praia e cidade afundada (cenário)
def torre(x, y, z, r, h, n=8, L='lasca', g='longe', jan=3, seed=0, coroa=True):
    q = np.random.default_rng(seed); torno([(r * 1.12, 0), (r, h * .12), (r * .97, h * .5), (r * .95, h * .92), (r * 1.16, h * .95), (r * 1.16, h)], n, x, y, z, L, uv=(3, 3), col=False, g=g)
    if coroa: torno([(r * 1.1, h), (0, h + r * 2.1)], n, x, y, z, 'laje', uv=(3, 3), col=False, g=g)
    for k in range(jan): a = q.uniform(-1.1, 1.1); yy = y + h * q.uniform(.35, .85); w = [x + r * 1.0 * np.sin(a), yy, z + r * 1.0 * np.cos(a)]; CHAMA.append(dict(t='janela', p=w, s=r * .16))
torre(-9, 12, -20, 3.2, 21, jan=2, seed=1); torre(-1.5, 11, -30, 5., 32, 10, jan=3, seed=2); torre(8, 12, -26, 2.6, 15, jan=1, seed=3); torre(-18, 11, -30, 2.8, 17, jan=1, seed=5); caixa((-18, 10, -32), (8, 19, -29), 'lasca', 3, uv=3., faces='ZY', col=False, g='longe')
for x in np.arange(-17.5, 8, 2.2): caixa((x, 19, -29.8), (x + 1.2, 20.1, -29), 'lasca', 3, uv=3., faces='xXYZ', col=False, g='longe')
q = np.random.default_rng(5)
for k in range(46):
    a = q.uniform(-1.05, 1.05); d_ = q.uniform(24, 95); x, z = -4 + d_ * np.sin(a), -113 - d_ * np.cos(a); r = q.uniform(1.6, 4.2); h = q.uniform(8, 26) * (1 + (d_ > 60) * .6); torre(x, -26, z, r, h, int(q.integers(5, 8)), ['lasca', 'arenito', 'parede'][k % 3], g='cidade', jan=2, seed=100 + k, coroa=q.random() < .7)
torre(-4, -26, -190, 9, 58, 10, g='cidade', jan=6, seed=77)
# ================================================================== objetos, luzes, gente
def tocha(x, y, z, a, cor=FOGO, r=8.5, i=1.55, t='tocha', acesa=True):
    s, c = np.sin(a), np.cos(a); torno([(.05, -.34), (.035, .05), (.10, .16), (.13, .24), (.10, .24)], 6, x + s * .22, y, z + c * .22, 'ferrugem', col=False); caixa((-.045, -.14, -.02), (.045, -.05, .24), 'ferrugem', M=ry(a), t=(x, y, z), col=False)
    CHAMA.append(dict(t=t, p=[x + s * .22, y + .40, z + c * .22], s=.30)); luz(x + s * .42, y + .55, z + c * .42, cor, r, i, 1)
def fungo(x, y, z, n=4, r=4.2, i=.75):
    for k in range(n): a, d = rng.uniform(0, 6.28), rng.uniform(.05, .45); h = rng.uniform(.12, .34); torno([(.02, 0), (.018, h), (.0, h)], 4, x + d * np.cos(a), y - .03, z + d * np.sin(a), 'coral', col=False, luz=2.); torno([(h * .55, h * .8), (h * .4, h * 1.12), (0, h * 1.25)], 6, x + d * np.cos(a), y - .03, z + d * np.sin(a), 'bronze', col=False, luz=5.5)
    luz(x, y + .5, z, MAR, r, i); CHAMA.append(dict(t='brilho', p=[x, y + .28, z], s=.85))
def piso_em(x, z, y=30.): return PISO(x, z, y)
_tri = None
def PISO(x, z, y=30.):
    global _tri
    if _tri is None: P = np.concatenate([a[0][a[4]] for g_ in ('mundo', 'invisivel') for a in G[g_]]); _tri = RayMeshIntersector(trimesh.Trimesh(P.reshape(-1, 3), np.arange(len(P) * 3).reshape(-1, 3), process=False))
    if np.isnan(x + y + z): return float('nan')
    for _ in range(6): # face virada para baixo = a abóbada vista por cima: o chão de verdade está embaixo dela
        l, _r, i = _tri.intersects_location([[x, y, z]], [[0, -1, 0]], multiple_hits=False)
        if not len(l): return float('nan')
        t = _tri.mesh.triangles[i[0]]
        if np.cross(t[1] - t[0], t[2] - t[0])[1] > 0: return float(l[0][1])
        y = float(l[0][1]) - .01
    return float('nan')
def ch(x, z, y=None): return PISO(x, z, y if y is not None else (3.2 if z > -46 else 6.))
def topo_(x, y, z): PISO(0, 20); l = [] if np.isnan(x + y + z) else _tri.intersects_location([[x, y, z]], [[0, 1, 0]], multiple_hits=False)[0]; return float(l[0][1]) if len(l) else float('nan') # altura do teto acima do ponto
_mw = {}
for v_ in PAREDE.values(): _mw[v_[4]] = _mw.get(v_[4], 0) + 1
print('paredes', _mw); marcas()
_SOLTOS = dict(caixa=.34, caixa2=.42, barril=.3, barris=.6, balde=.2, jarro=.2, anfora=.2, banco=.3, canhao=.5)
def plano_em(x, z, y, r): # desnível do chão embaixo da peça, e se cabe uma pessoa em cima
    h = [ch(x + r * a, z + r * b, y) for a, b in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7))]
    return 9. if np.isnan(h).any() or not topo_(x, h[0] + .1, z) - h[0] > 1.15 and not np.isnan(topo_(x, h[0] + .1, z)) else max(h) - min(h)
# salas de chefe (as mesmas de codigo/salas.js): x0 x1 y0 y1 z0 z1. REGRA DO DONO: nada de barril, caixa ou banco no caminho da luta
ARENAS = dict(guardiao=(-18, 10, 2, 10, -104, -78.4), sineira=(48.3, 69.1, -8, 0, -83.6, -56), mae=(102.6, 126.5, -19, -11, -23.2, -1), moleiro=(-29.1, -17, 3, 9, -97.6, -87.2), matias=(37, 53.3, -9, -3, -7, 7), santa=(48.1, 60.4, -16.5, -12, -43.9, -32), capataz=(66.2, 81.8, -20.5, -14, -47.2, -32), jardineira=(84, 122, 3, 9, -97.2, -84.6), baile=(99, 113, 3, 9, -126, -109), prego=(99, 113, 25, 32, -127, -108.4), mare=(95, 113, 39, 46, -123, -105), cobrador=(-85, -65.8, -4, 2, -63, -45), matilha=(-90, -77.6, -5, -1.8, -24, -11.4), montador=(-70.2, -41.4, .6, 3.4, -28.2, -5.2), cirurgiao=(-15.6, -1.2, -13.5, -10, -41.1, -25.9), bibliotecario=(48.1, 65, -7, -2.5, -112, -98), faria=(79.4, 95.4, -5, -1, 31, 47.7), almirante=(85.2, 103.4, -17, -12.6, 84, 102), gaspar=(-18.3, -1, -8.5, -4.6, -22.5, -4.5), violante=(95.2, 114.8, -13.2, -9, -123.3, -103.7))
def na_arena(x, z, y): return next((k for k, b in ARENAS.items() if b[0] < x < b[1] and b[4] < z < b[5] and b[2] < y + .3 < b[3]), None)
QUEBRA = {'caixa', 'caixa2', 'barril', 'barris', 'balde', 'banco', 'mesa', 'jarro', 'vaso', 'anfora'}
def prop(n, x, z, a=0, e=1., dy=0., M=None, y=None, **k):
    r = _SOLTOS.get(n, 0) * e
    if r and M is None and plano_em(x, z, y, r) > .38: # em cima de barranco ou enfiada na parede: vai para o chão plano mais perto
        L = sorted((R_ + .02 * i, x + R_ * np.sin(i * .5236), z + R_ * np.cos(i * .5236)) for R_ in (.4, .8, 1.2, 1.6, 2.) for i in range(12)); L = [q_ for q_ in L if plano_em(q_[1], q_[2], y, r) < .25 and abs(ch(q_[1], q_[2], y) - ch(x, z, y)) < 2.5]
        print('AJEITADO' if L else 'TORTO', n, round(x, 1), round(z, 1), '->', [round(float(v), 1) for v in L[0][1:]] if L else '-')
        if L: x, z = L[0][1:]
    yv = ch(x, z, y); ar_ = na_arena(x, z, yv) if yv == yv else None
    if ar_ and (n in QUEBRA or n.startswith('pedra')): return print('FORA DA ARENA', ar_, n, round(x, 1), round(z, 1))
    if n in QUEBRA: _QB[0] = len(QB); QB.append(dict(n=n))
    objeto(n, (x, yv + dy, z), ry(a) if M is None else M, e, **k); _QB[0] = -1
FIOS = []; LAMPS = [] # coisas penduradas: o fio só é feito no fim, quando já existe o teto (e a viga) onde ele se prende
def fio(x, y, z, L='corda', r=.03, w=.22, pula=.03): np.isnan(x + y + z) or FIOS.append((x, y, z, L, r, w, pula)) # do alto da coisa até o que houver em cima
_obj0 = objeto
def objeto(n, t, M=np.eye(3), e=1., pe=0, **k): # pe=1: já está em cima de alguma coisa
    if n == 'lampiao' and not pe and not np.isnan(np.sum(t)): LAMPS.append((np.array(t, float), e))
    if n in ('barril', 'mesa', 'vaso', 'jarro', 'anfora') and _QB[0] < 0 and k.get('g', 'mundo') == 'mundo': # posta à mão, sem prop()
        _QB[0] = len(QB); QB.append(dict(n=n)); r_ = _obj0(n, t, M, e, **k); _QB[0] = -1; return r_
    return _obj0(n, t, M, e, **k)
_tud = [None, None]
def tudo_(): # tudo que se vê (não só o que tem colisão), refeito a cada etapa
    k = (globals().get('ETAPA'), sum(len(a[0]) for a in G['mundo']) // 6000)
    if _tud[0] != k: R = np.concatenate([a[0] for g_ in ('mundo', 'duplo', 'tampa', 'segredo') for a in G.get(g_, [])]); _tud[:] = [k, RayMeshIntersector(trimesh.Trimesh(R.reshape(-1, 3), np.arange(len(R) * 3).reshape(-1, 3), process=False))]
    return _tud[1]
def ate(p, d, mx=9.): # quanto falta para encostar na parede nessa direção
    d = np.array(d, float); d /= np.linalg.norm(d); l = tudo_().intersects_location([p], [d], multiple_hits=False)[0]; k = float(np.linalg.norm(l[0] - p)) if len(l) else 1e9; return k if k < mx else None
def trave(a, b, r, L='tabua2', n=6, mx=9., **k): # viga que se estica até entrar na pedra dos dois lados
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); u, v = ate(a, -d, mx), ate(b, d, mx); (u is None or v is None) and print('TRAVE SOLTA', a.round(1), b.round(1), u, v); pau(a - d * ((u or 0) + .12), b + d * ((v or 0) + .12), r, L, n, **k)
def escora(p, d, r=.07, L='ferrugem', mx=3., sobra=.25): # eixo de uma coisa presa na parede mais próxima, para um lado ou para o outro
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); u, v = ate(p, d, mx) or 1e9, ate(p, -d, mx) or 1e9
    if min(u, v) > mx: print('EIXO SOLTO', p.round(1)); return
    d, u = (d, u) if u < v else (-d, v); pau(p - d * sobra, p + d * (u + .1), r, L, 6, col=False)
def cortina(x, y, z, w, h, a, L, nx=1, ny=1, f=.35, **k): # pano pendurado num varão preso na parede de trás
    M = ry(a); carta((x, y, z), w, h, a, L, nx=nx, ny=ny, **k); P = lambda u, v: M @ np.array([u, 0, v]) + [x, y + .02, z]; pau(P(-w / 2 - .12, 0), P(w / 2 + .12, 0), .035, 'ferrugem', 5, col=False)
    for s in (-1, 1): q_ = P(s * (w / 2 + .04), 0); t = ate(q_ - M @ np.array([0, 0, .03]), M @ np.array([0, 0, -1.]), 1.5); pau(q_, q_ - M @ np.array([0, 0, (t if t else f) + .06]), .025, 'ferrugem', 4, col=False); t or print('CORTINA SEM PAREDE', q_.round(1))
def timpano(): # o vão na parede é um retângulo até o teto e o arco só cobre a parte de baixo: fecha a parede acima do arco, com a mesma pedra dela
    _tud[0] = None; R = tudo_(); LY = np.concatenate([a[2] for g_ in ('mundo', 'duplo', 'tampa', 'segredo') for a in G.get(g_, [])]); novo = []
    def raio_(p, d, mx): l, _, i = R.intersects_location([p], [d], multiple_hits=False); k = float(np.linalg.norm(l[0] - p)) if len(l) else 1e9; return (k, int(LY[i[0]])) if k < mx else (None, None)
    def face_(p, d): # a camada da parede que está virada para quem olha (as duas faces ficam no mesmo plano)
        l, _, i = R.intersects_location([p], [d], multiple_hits=True); k = [(np.linalg.norm(q_ - p), int(LY[f_])) for q_, f_ in zip(l, i) if R.mesh.face_normals[f_] @ d < -.5]; k = min(k, default=(9, 0)); return k[1] if k[0] < 2.4 else None
    for x, z, w, sg, yv, eixo, p, ac in ARCOS:
        E_, N_ = (np.array([1., 0, 0]), np.array([0, 0, 1.])) if eixo == 'x' else (np.array([0, 0, 1.]), np.array([1., 0, 0])); topo = yv + ac * (w + sg); c = np.array([x, topo + .12, z], float)
        if raio_(c - N_ * .7 + E_ * .017 + [0, .013, 0], N_, 1.4)[0] is not None: continue
        d0, d1 = [min([u for u in np.arange(.05, w + sg + 1.2, .05) if raio_(c + [0, .02, 0] + E_ * sd * u - N_ * .7, N_, 1.4)[0] is not None] or [9e9], default=9e9) for sd in (-1, 1)]; d0, d1 = [min(d, raio_(c + [0, .02, 0], E_ * sd, 9.)[0] or 9e9) for d, sd in ((d0, -1), (d1, 1))]; alto = raio_(c, (0, 1., 0), 12.)[0]
        if alto is None or max(d0, d1) > w + sg + .75 or alto < .12: print('ARCO LIVRE', round(x, 1), round(topo, 1), round(z, 1), d0, d1, alto); continue
        L_ = [face_(c + E_ * (sd * (dd + .45)) + N_ * sn * 1.2, -sn * N_) for sn in (1, -1) for sd, dd in ((-1, d0), (1, d1))]; L_ = [L_[0] if L_[0] is not None else L_[1], L_[2] if L_[2] is not None else L_[3]]; L_ = [q_ if q_ is not None else L_[1 - k] for k, q_ in enumerate(L_)]; L_ = [int(q_) if q_ is not None else cam['parede'] for q_ in L_]
        us = np.linspace(-d0 - .01, d1 + .01, 11); rm = w + sg * .5; yb = [yv + ac * max(0, rm * rm - u * u) ** .5 for u in us]; yt = [c[1] + (raio_(c + E_ * float(np.clip(u, -d0 + .04, d1 - .04)), (0, 1., 0), 14.)[0] or alto) + .03 for u in us]
        for k in range(10):
            A_, B_ = c * [1, 0, 1] + E_ * us[k], c * [1, 0, 1] + E_ * us[k + 1]; o_ = x if eixo == 'x' else z
            for sn, ly in ((1, L_[0]), (-1, L_[1])):
                for g0 in range(m_ := max(1, int(np.ceil((yt[k] - yb[k]) / .9)))): # em fiadas, para a luz variar como no resto da parede
                    ya, yc_ = [[yb[i_] + (yt[i_] - yb[i_]) * f_ / m_ for i_ in (k, k + 1)] for f_ in (g0, g0 + 1)]; q = [A_ + N_ * sn * p * .1 + [0, ya[0], 0], B_ + N_ * sn * p * .1 + [0, ya[1], 0], B_ + N_ * sn * p * .1 + [0, yc_[1], 0], A_ + N_ * sn * p * .1 + [0, yc_[0], 0]]; uv = [[(o_ + u) / 2, -v[1] / 2] for u, v in zip((us[k], us[k + 1], us[k + 1], us[k]), q)]
                    nq = np.cross(q[1] - q[0], q[2] - q[0]); novo.append((q, uv, ly) if nq @ N_ * sn > 0 else (q[::-1], uv[::-1], ly))
        print('ARCO FECHADO', round(x, 1), round(topo, 1), round(z, 1), 'largura', round(d0 + d1, 1), 'altura', round(alto, 1))
    for q, uv, ly in novo: quads([q], [uv], np.array([ly]))
def amarra(): # nada fica solto no ar: lampião sem apoio embaixo ganha fio até o teto
    timpano(); _tud[0] = None; R = tudo_(); bate = lambda p, s: (lambda l: abs(float(l[0][1]) - p[1]) if len(l) else 1e9)(R.intersects_location([p], [[0, s, 0]], multiple_hits=False)[0])
    for t, e in LAMPS: min(bate(t + [dx, -.03, dz], -1) for dx, dz in ((0, 0), (.12 * e, 0), (-.12 * e, 0), (0, .12 * e), (0, -.12 * e))) > .16 and fio(t[0], t[1] + .35 * e, t[2], pula=.03 * e)
    for x, y, z, L, r, w, pula in FIOS:
        d = min(bate(np.array([x + dx, y + pula, z + dz]), 1) for dx, dz in ((0, 0), (.03, .02), (-.03, .02), (0, -.03)))
        if d > 16: print('SEM TETO', [round(float(v), 2) for v in (x, y, z)], L); continue
        d += pula; y1 = y + d
        if L == 'corrente': w = max(w, .36); [carta((x, y1 + .02, z), w, d + .02, a, 'corrente', 1, max(1, d / 1.05)) for a in (.4, .4 + np.pi / 2)]
        else: pau((x, y - .02, z), (x, y1 + .02, z), r, L, 4, col=False)
        d > .5 and torno([(.03, -.10), (.06, -.05), (.11, -.02), (.11, .04)][::-1], 6, x, y1, z, 'ferrugem', col=False)
# --- praia
def pau(a, b, r, L='tabua2', n=6, **kq):
    a, b = np.array(a, float), np.array(b, float); d = b - a; h = np.linalg.norm(d)
    if not h > 0: return
    d /= h; r = max(r, .024) if L == 'corda' else r; s = np.cross([0, 1, 0], d); s = s / max(np.linalg.norm(s), 1e-6) if np.linalg.norm(s) > 1e-3 else np.array([1., 0, 0]); M = np.stack([s, d, np.cross(s, d)], 1); m = max(1, int(h / 1.4)); an_ = np.linspace(0, 2 * np.pi, n + 1); Q = [[M @ [r * np.sin(an_[i + u]), h * (k + v) / m, r * np.cos(an_[i + u])] + a for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))] for i in range(n) for k in range(m)]; quads(Q, [[[(i + u) * .2, (k + v) * h / m / 2] for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))] for i in range(n) for k in range(m)], L, **kq)
def navio(t, M): # cavername: quilha, costelas e o que sobrou do tabuado
    r = np.random.default_rng(21); Lg, Wd, Dp = 10.5, 3.3, 4.6; meia = lambda u: Wd * (1 - abs(u) ** (2.2 if u < 0 else 3.4)) ** .8; alt = lambda u: Dp * (1 + .28 * u * u + .10 * u); base = lambda u: .55 * abs(u) ** 5 * Dp
    P = lambda u, s, e, o=0.: np.array([e * (meia(u) * np.sin(s * np.pi / 2) ** .62 + o), base(u) + (alt(u) - base(u)) * (1 - np.cos(s * np.pi / 2)) ** .85, u * Lg]); us = np.linspace(-.94, .94, 15)
    def viga(a, b, w, L='tabua2'): a, b = np.array(a), np.array(b); pau(M @ a + t, M @ b + t, w, L, 4)
    for u0, u1 in zip(us[:-1], us[1:]): viga([0, base(u0) - .1, u0 * Lg], [0, base(u1) - .1, u1 * Lg], .24)
    viga(P(.94, .05, 1), P(.99, 1.25, 1) * [0, 1.0, 1] + [0, .4, 1.0], .22); viga([0, base(-.94) - .4, -.94 * Lg + .1], [0, alt(-1) + .8, -Lg * .99], .24)
    tb = r.random((2, 14, 9)); 
    for i, u in enumerate(us):
        for e in (-1, 1):
            mx = 1.0 if e < 0 else (.72 + .3 * r.random()); ss = np.linspace(.06, mx, 7)
            for a, b in zip(ss[:-1], ss[1:]): viga(P(u, a, e, -.06), P(u, b, e, -.06), .105)
    Q, U = [], []
    for ie, e in enumerate((-1, 1)):
        for i, (u0, u1) in enumerate(zip(us[:-1], us[1:])):
            for k in range(9):
                s0, s1 = .05 + k * .105, .05 + (k + .96) * .105
                if (e > 0 and i in (7, 8) and k < 7) or tb[ie, i, k] < (.10 + .05 * k if e < 0 else .22 + .085 * k): continue
                if k == 0: pass
                f = r.uniform(-.02, .05); a = [P(u0, s0, e, .05 + f), P(u1, s0, e, .05), P(u1, s1, e, .05), P(u0, s1, e, .05 + f)]; uv = [[k * .125 + i * .37, u0 * Lg / 2], [k * .125 + i * .37, u1 * Lg / 2], [k * .125 + .12 + i * .37, u1 * Lg / 2], [k * .125 + .12 + i * .37, u0 * Lg / 2]]
                n = np.cross(a[1] - a[0], a[2] - a[0]); 
                if n[0] * e < 0: a, uv = a[::-1], uv[::-1]
                Q.append([M @ x + t for x in a]); U.append(uv); Q.append([M @ (x - [e * .07, 0, 0]) + t for x in a[::-1]]); U.append(uv[::-1])
    quads(Q, U, 'tabua2')
    for i, u in enumerate(us): # vaus e pedaço de convés à popa
        if i in (1, 2, 3, 4, 9, 11): viga(P(u, .82, -1), P(u, .82, 1), .10)
    for k in range(7): x = -2.4 + k * .72; caixa((x, 3.72, -9.3), (x + .66, 3.80, -5.2 + r.uniform(-1.2, .3)), 'tabua', 1.4, M=M, t=t)
    for k in range(5): caixa((-1.7 + k * .72, 4.6 if k % 4 else 3.8, -9.75), (-1.04 + k * .72, 6.0, -9.6), 'tabua2', 1.4, M=M, t=t)
navio(np.array([-12.2, .15, 18.2]), ry(.72) @ rz(.24) @ rx(.05))
def penhasco(x, z, r, h, sd): # pedra no mar
    n, m = 11, 8; V = []; q = np.linspace(0, 1, m)
    for i in range(n):
        for t in q: a = i / n * 6.283; R1 = r * (1 - t ** 2.2 * .72) * (1 + .1 * np.sin(t * 17)); V.append([x + R1 * np.sin(a), -2 + t * h if t else -10, z + R1 * np.cos(a)])
    V = np.array(V); V = V + (ruido(V, 1.6 / r, sd) * r * .5)[:, None] * [1, .25, 1]; V[m - 1::m] = V[m - 1::m].mean(0) + [0, h * .06, 0]; F = []
    for i in range(n):
        for j in range(m - 1): a, b = i * m + j, (i + 1) % n * m + j; F += [[a, b, b + 1], [a, b + 1, a + 1]]
    F = np.array(F); U = np.stack([V[:, 0] + V[:, 2], -V[:, 1]], 1) / 3; malha(V, F, U, 'rocha', col=False, g='longe')
pau((-9.5, 3.5, 16.5), (1.8, .6, 24.5), .23); pau((-3.0, 1.5, 19.0), (-1.4, 3.6, 26), .12); objeto('lampiao', (-13.6, ch(-13.6, 17.0, 2.6), 17.0), ry(.4), 1.3); luz(-13.4, 2.4, 17.2, FOGO, 6.5, .9, 1); CHAMA.append(dict(t='brasa', p=[-13.6, ch(-13.6, 17.0, 2.6) + .28, 17.0], s=.12)); pau((-11.7, ch(-11.7, 18.5, 2.6) - .3, 18.5), (-14.6, 10.8, 17.2), .24); pau((-16.6, 8.9, 18.6), (-11.4, 8.2, 16.1), .10)
carta((-4.2, 2.55, 20.6), 5.2, 3.4, -.62, 'pano', nx=5, ny=4, incl=-.75); carta((-14.0, 8.5, 17.45), 3.9, 3.8, -.45, 'pano', nx=3, ny=3)
for x, z, n_, a, e in ((7.5, 23, 'caixa', .4, 1.7), (8.6, 22.2, 'caixa', 1.2, 1.7), (3.2, 26.4, 'barril', .3, 1.), (-2.6, 14.4, 'barril', 1., 1.), (-4.8, 15.2, 'caixa2', .7, 1.2), (11, 19, 'balde', 0, 1.2), (-6.2, 25., 'caixa2', 2., 1.2)): prop(n_, x, z, a, e, -.10)
objeto('barril', (1.2, .46, 23.4), ry(.8) @ rx(1.5), 1.); objeto('canhao', (4.3, ch(4.3, 15.4) - .1, 15.4), ry(2.4) @ rz(.25), 1.); prop('tronco', 14.5, 21.5, .7, 1.8)
for x, z, n_, a, e in ((18.5, 24, 'pedra5', .3, 1.3), (21, 29, 'pedra1', 1.2, 1.4), (13, 31, 'pedra1', 2.2, 1.1), (-22, 30, 'pedra1', .4, 1.7), (12, 8, 'pedra3', .5, 1.2), (-19.5, 8.2, 'pedra3', 1.7, 1.4), (1.5, 5., 'pedra3', 2.7, .9), (15.5, 9.5, 'pedra5', 2.6, .9), (-7.5, 5.6, 'pedra5', 1.6, .7), (5, 38, 'pedra5', 1., 2.2), (-9, 41, 'pedra1', 3., 2.)): prop(n_, x, z, a, e, -.12 * e, y=5.)
for k_, (x, z, r_, h_) in enumerate(((27, 50, 3.4, 13), (31, 57, 2.2, 8), (-30, 62, 5., 19), (9, 78, 2.6, 9), (48, 84, 7, 24), (-52, 92, 8, 21), (20, 100, 5., 14), (47.5, 53, 5., 10))): penhasco(x, z, r_, h_, 40 + k_)
def altar(x, z, a, nome, y=None): # concha gigante: descanso
    y = ch(x, z, y); torno([(.95, -.2), (.95, .14), (.78, .16), (.78, .30), (.50, .36), (.40, .80), (.62, .95), (.62, 1.06), (0, 1.06)], 8, x, y, z, 'coral'); objeto('concha', (x, y + 1.02, z), ry(a) @ rz(.25), 6.2, luz=1.9); luz(x + np.sin(a) * .5, y + 1.75, z + np.cos(a) * .5, FRIO, 5., 1.0); CHAMA.append(dict(t='brilho', p=[x, y + 1.35, z], s=1.7)); ENT.append(dict(t='concha', p=[x, y, z], n=nome))
altar(1.2, 8.6, .4, 'Praia dos Ossos'); luz(6.6, 3.0, 5.2, FOGO, 0.01)
objeto('lampiao', (8.9, ch(8.9, 4.4), 4.4), ry(.6), 1.3); luz(8.8, ch(8.9, 4.4) + .7, 4.7, FOGO, 7.5, 1.0, 1); CHAMA.append(dict(t='brasa', p=[8.9, ch(8.9, 4.4) + .28, 4.4], s=.12))
# --- caverna
luz(13.2, 3.4, -16.4, LUA, 8, .55)
for x, z in ((9.6, -7.4), (10.2, -14.6), (18.6, -14.8), (17.0, -22.6), (9.0, -21.0), (21.6, -34.2), (12.6, -33.), (19.9, -38.2), (11.4, -40.6), (-9.0, -30.0)): y = ch(x, z); fungo(x, y, z)
for x, z, n_, a, e in ((9.4, -17, 'pedra3', 1., .9), (19.9, -21.4, 'pedra5', .3, .8), (13.6, -23.2, 'pedra3', 2., .7), (12.0, -35.2, 'pedra5', 2., .8), (12.2, -29.6, 'pedra3', .2, 1.), ): prop(n_, x, z, a, e, -.12)
for k in range(26): # estalactites
    t = TR[rng.integers(2, len(TR) - 1)]; x, y, z = np.array(t[0]) + (np.array(t[1]) - np.array(t[0])) * rng.random() + [rng.uniform(-.6, .6) * t[2], 0, rng.uniform(-.6, .6) * t[2]]; l = _tri.intersects_location([[x, y + 1.2, z]], [[0, 1, 0]], multiple_hits=False)[0]
    if len(l) and l[0][1] - y > 2.6 and not (10.5 < x < 17 and -42 < z < -36): h = rng.uniform(.5, 1.5) * min(1.6, (l[0][1] - y) / 4); torno([(0, -h), (h * .09, -h * .5), (h * .2, .15)], 5, x, l[0][1], z, 'rocha2', col=False)
# canto do velho
yv = ch(-.2, -27.); objeto('fogueira', (.6, yv + .06, -26.2), e=.95); luz(.6, yv + .8, -26.2, FOGO, 8.5, 1.9, 1); CHAMA.append(dict(t='fogueira', p=[.6, yv + .34, -26.2], s=.55)); prop('banco', -.3, -28.3, .2); prop('barril', 2.5, -27.75, 0, y=2.2); prop('caixa', 3.3, -27.2, .4, 1.6, y=2.2); prop('balde', 1.9, -23.9, 0); [pau((x, ch(x, z, 2.2) - .1, z), (x + dx, yv + 1.75, z), .045, 'tabua2', 5) for x, z, dx in ((-2.7, -26.6, .05), (-1.9, -28.5, .05))]; pau((-2.68, yv + 1.7, -26.5), (-1.82, yv + 1.7, -28.6), .03, 'corda', 4); carta((-2.25, yv + 1.68, -27.55), 1.9, 1.15, np.arctan2(2.1, .86), 'rede', nx=2, ny=2); prop('jarro', -1.2, -28.2, 1.); ENT.append(dict(t='velho', p=[-.3, yv, -28.3], a=.35))
# salão das medusas: fresta com lua
CX3 = (17.6, -34.2); FEIXE.append(dict(p=[CX3[0], ch(*CX3) + .1, CX3[1]], h=9, r0=.7, r1=1.9, c=LUA)); luz(CX3[0], ch(*CX3) + 6.5, CX3[1], LUA, 13, 2.2)
yf = ch(13.4, -37.2); torno([(.8, -.1), (.8, .5), (.62, .55), (.62, .7), (0, .7)], 8, 13.4, yf, -37.2, 'coral'); objeto('estatua', (13.4, yf + .66, -37.6), ry(.75), .95); luz(13.9, yf + 1.7, -36.5, (.7, .8, 1.), 4.5, .8); ENT.append(dict(t='item', id='centelha', p=[14.15, yf + .75, -36.45]))
# --- átrio
for x, y, z, a in ((-15.9, 5.9, -52.4, np.pi / 2), (-15.9, 5.9, -61.5, np.pi / 2), (7.9, 5.9, -50.8, -np.pi / 2), (7.9, 5.9, -61.5, -np.pi / 2), (-9.2, 6.1, -65.9, 0), (1.2, 6.1, -65.9, 0)): tocha(x, y, z, a)
luz(-4, 3.4, -56, MAR, 7.5, .8); luz(-4, 9.4, -56, LUA, 12, .7); FEIXE.append(dict(p=[-4, 3.4, -56], h=8, r0=.9, r1=2.1, c=LUA))
for x, z, n_, a, e in ((-12.6, -48.2, 'barris', 1.2, .72), (5.8, -64.2, 'caixa', .3, 1.7), (6.3, -63.2, 'barril', .3, 1.), (-14.6, -64.6, 'busto', .8, 1.6), (2.4, -46.8, 'pedra3', 2.4, .55), (-14.8, -47.4, 'anfora', 0, 1.6), (-14.2, -47.1, 'anfora', 2, 1.3)): prop(n_, x, z, a, e)
for x in (-8.6, .6):
    for z in (-51.2, -60.6): prop('estatua', x, z, np.pi / 2 if x < -4 else -np.pi / 2, .9)
altar(13.6, -56, -np.pi / 2, 'Átrio Afundado', 6.)
caixa((2.8, 3.5, -46.6), (9.4, 4.02, -45.3), 'laje', 1.2) # soleira onde a caverna arrombou a parede
caixa((7.6, 3.5, -46.75), (10.2, 9., -45.7), 'arenito_m', 1.2) # o que sobrou da parede, de um lado do rombo
# abrigo: fogo, cama, mercadoria na esteira; duas tochas e lenha empilhada marcam a porta por fora
for z in (-54.1, -57.9): tocha(7.9, 5.9, z, -np.pi / 2, r=7)
objeto('fogueira', (11.3, 4.05, -58.2), e=.8); luz(11.3, 4.9, -58.1, FOGO, 7.5, 1.7, 1); CHAMA.append(dict(t='fogueira', p=[11.3, 4.3, -58.2], s=.45))
caixa((9.15, 4., -59.9), (10.2, 4.34, -57.9), 'tabua2', 1.2); caixa((9.2, 4.34, -59.85), (10.15, 4.42, -58.0), 'linho', 1.2, col=False); caixa((9.3, 4.42, -59.8), (10.05, 4.54, -59.4), 'pano', 1., col=False)
caixa((9.7, 4., -54.1), (12.5, 4.025, -53.2), 'damasco', 1.4, faces='Y', col=False)
for x, z, n_, a, e in ((14.4, -53.6, 'barris', .4, .7), (9.6, -53.5, 'caixa', .2, 1.5), (13.2, -53.5, 'caixa2', .4, 1.), (14.5, -59.4, 'barril', .1, 1.), (13.5, -59.5, 'anfora', 0, 1.5), (12.6, -57.7, 'banco', 1.5, .9), (7.3, -59.3, 'barris', 1.2, .7), (7.4, -52.6, 'caixa', .3, 1.6), (7.2, -51.7, 'barril', 0, .95)): prop(n_, x, z, a, e)
objeto('lampiao', (12.2, 4., -53.5), ry(.4), 1.1); luz(12.1, 4.7, -54., FOGO, 4.5, .9, 1); CHAMA.append(dict(t='brasa', p=[12.2, 4.24, -53.5], s=.11)); carta((9.1, 6.9, -57.6), 1.6, 1.8, np.pi / 2, 'rede', incl=.1)
for x, y, z, w, h, a in ((-8.6, 10.7, -51.3, 1.9, 1.9, 1.57), (.6, 10.7, -55.9, 1.9, 1.7, 1.57), (-4, 10.9, -47.2, 4, 3.2, 0), (-13, 7.3, -58.2, 2.4, 1.7, 0), (4.6, 7.3, -53.6, 2.4, 1.6, 0), (6.2, 7.2, -46.3, 2.6, 1.8, 0)): carta((x, y, z), w, h, a, 'alga')
for x, z in ((-6.4, -53.6), (-1.6, -58.2)): fio(x, 6., z, 'corrente', w=.42)
# --- casa da guarda
for x, y, z, a in ((-30.9, 6., -56, np.pi / 2), (-20.5, 6., -61.9, 0)): tocha(x, y + (.7 if x < -28 else 0), z, a, r=8)
for x, z, n_, a, e in ((-28.6, -56.4, 'mesa', .1, 1.9), (-27.8, -56.1, 'banco', .4, 1.), (-29.6, -57.1, 'banco', 1.4, 1.), (-20.4, -51.2, 'barril', 0, 1.), (-21.3, -51., 'barril', 1, 1.), (-28.6, -50.8, 'caixa', .2, 1.7), (-29.0, -61.3, 'caixa2', .1, 1.1), (-20.2, -60.4, 'balde', 0, 1.)): prop(n_, x, z, a, e)
objeto('castical', (-28.6, ch(-28.6, -56.4, 7.4) + .0, -56.35), ry(.3), .55); luz(-28.6, 6.7, -56.3, FOGO, 6.5, 1.3, 1); CHAMA.append(dict(t='vela', p=[-28.6, ch(-28.6, -56.4, 7.4) + .5, -56.35], s=.08))
for k_ in (1, 2): x = -29.5 + 4 * k_; carta((x, 6.85, -62.), 3., 2.85, 0, 'grade', col=(k_ != 1), nx=2, ny=2)
objeto('escudo', (-30.85, 6.9, -58.6), ry(np.pi / 2), 1.1); objeto('chifre', (-23.5, 6.9, -61.95), e=1.5); luz(-25.5, 5.6, -64.4, MAR, 4, .5)
# --- passagem de volta
# (em voltas.py)
# --- antecâmara
tocha(-7.9, 6., -68.0, np.pi / 2); [tocha(x_, y_, -70.98, 0, r=8) for x_, y_ in ((4.6, 4.1), (12.6, -.8))]; tocha(-.1, 6., -68.0, -np.pi / 2); altar(-1.4, -72.6, -.8, 'Limiar da Comporta', 6.5); prop('busto', -7.2, -73.2, .6, 1.5)
# --- arena
FEIXE.append(dict(p=[cx, py, cz], h=17, r0=2.6, r1=3.6, c=LUA)); luz(cx, py + 11, cz, LUA, 21, 3.2); luz(cx, py + 2, cz, LUA, 10, .7)
for k in range(4):
    a = np.pi / 4 + k * np.pi / 2; x, z = cx + 10.6 * np.sin(a), cz + 10.6 * np.cos(a); torno([(.42, 0), (.30, .12), (.13, .3), (.12, .85), (.42, 1.12), (.55, 1.35), (.46, 1.35), (.38, 1.22), (0, 1.2)], 8, x, py, z, 'bronze'); ENT.append(dict(t='pira', p=[x, py + 1.4, z])); 
for a in (.9, 2.2, 4., 5.4): carta((cx + 12 * np.sin(a), 13., cz + 12 * np.cos(a)), 2.6, 3., a, 'alga')
for a in (1.2, 5.1): carta((cx + 9 * np.sin(a), 18., cz + 9 * np.cos(a)), .6, 9., a, 'corrente', 1, 8)
luz(-4, 7, -109, LUA, 12, 1.6)
ETAPA = 'coisas'; exec(open(AQUI + '/cidade.py').read())
ETAPA = 'coisas2'; exec(open(AQUI + '/fundo.py').read())
ETAPA = 'coisas3'; exec(open(AQUI + '/paco.py').read())
ETAPA = 'v_coisas'; exec(open(AQUI + '/voltas.py').read())
ETAPA = 'w_coisas'; exec(open(AQUI + '/voltas2.py').read())
ETAPA = 'r_coisas'; exec(open(AQUI + '/rodas.py').read())
ETAPA = 'cenario'; exec(open(AQUI + '/cenario.py').read())
ETAPA = 'e_coisas'; exec(open(AQUI + '/entranhas.py').read())
ETAPA = 'm_ilha'; exec(open(AQUI + '/mare.py').read())
ETAPA = 'c_coisas'; exec(open(AQUI + '/cais.py').read())
ETAPA = 'e_conchas'; exec(open(AQUI + '/entranhas.py').read())
ETAPA = 'k_coisas'; exec(open(AQUI + '/canil.py').read())
ETAPA = 'a_coisas'; exec(open(AQUI + '/acampamento.py').read()) # o acampamento do capitão, na praia
ETAPA = 'z_coisas'; exec(open(AQUI + '/lazareto.py').read())
ETAPA = 'n_coisas'; exec(open(AQUI + '/cemiterio.py').read())
ETAPA = 's_coisas'; exec(open(AQUI + '/segredos.py').read())
ETAPA = 't_coisas'; exec(open(AQUI + '/termas.py').read())
# ================================================================== água (malha com profundidade)
def agua(nome, x0, z0, x1, z1, y, passo=1., tipo='poca', dentro=None):
    xs, zs = np.arange(x0, x1 + 1e-6, passo), np.arange(z0, z1 + 1e-6, passo); X_, Z_ = np.meshgrid(xs, zs, indexing='ij'); o = np.stack([X_.ravel(), np.full(X_.size, y + .02), Z_.ravel()], 1); l, ir, _ = _tri.intersects_location(o, np.tile([0, -1., 0], (len(o), 1)), multiple_hits=False); D = np.full(len(o), 9. if tipo == 'mar' else -1.); D[ir] = y + .02 - l[:, 1]
    if dentro: v_ = dentro(o[:, 0], o[:, 2]); D = np.where(v_, D, -1.) if v_.dtype == bool else np.minimum(D, v_) # número = teto de fundura (a água vai rareando até ali)
    D = np.nan_to_num(D.reshape(X_.shape), nan=-1.); AGUA.append(dict(n=nome, t=tipo, y=y, x0=x0, z0=z0, p=passo, nx=len(xs), nz=len(zs), d=[round(float(v), 2) for v in D.ravel()]))
amarra(); CHAMA = [c for c in CHAMA if not np.isnan(c['p']).any()]; ENT = [e for e in ENT if not np.isnan(e['p']).any()]
_tri = None; PISO(0, 20)
if tipo_mar := True:
    xs, zs = np.arange(-44, 44.1, 2.), np.arange(6, 70.1, 2.); X_, Z_ = np.meshgrid(xs, zs, indexing='ij'); AGUA.append(dict(n='mar', t='mar', y=0., x0=-44, z0=6, p=2., nx=len(xs), nz=len(zs), d=[round(float(v), 2) for v in (-praia(X_, Z_)).ravel()]))
agua('poça', 11, -25, 25, -12, .22, .8, dentro=lambda x, z: x < 20.4); agua('salão', 13, -42, 26, -28, 1.75, .8, dentro=lambda x, z: (21.6 - x) * .09); agua('átrio', -7, -62, -1, -50, 3.42, 1.); agua('canal', 26.6, -121, 31.4, -86.2, PB - .5, .8); agua('subida', 61.6, -99.6, 71.2, -95.4, -11.6, .8); agua('cisterna', 3, -105, 17, -85, -8.3, 1.); agua('fonte', 26, -77, 32, -71, PB + .38, .5, dentro=lambda x, z: np.hypot(x - 29, z + 74) < 2.62); agua('presos', -30, -41, -22, -34, 1.42, 1.); agua('gruta', 45, 16, 75, 44, 0., 1.); [agua('jardim%d' % k, x - 1.6, z - 1.6, x + 1.6, z + 1.6, JM + .32, .4, dentro=lambda a, b, x=x, z=z: np.hypot(a - x, b - z) < 1.36) for k, (x, z) in enumerate(((94.4, -73.8), (112.8, -73.9)))]; agua('arena', -17.6, -103.6, 9.6, -76.4, 4.07, 1.7, 'raso')
ETAPA = 'r_agua'; exec(open(AQUI + '/rodas.py').read())
ETAPA = 'e_agua'; exec(open(AQUI + '/entranhas.py').read())
ETAPA = 'm_agua'; exec(open(AQUI + '/mare.py').read())
ETAPA = 'c_agua'; exec(open(AQUI + '/cais.py').read())
ETAPA = 'z_agua'; exec(open(AQUI + '/lazareto.py').read())
ETAPA = 'n_agua'; exec(open(AQUI + '/cemiterio.py').read())
ETAPA = 's_agua'; exec(open(AQUI + '/segredos.py').read())
ETAPA = 't_agua'; exec(open(AQUI + '/termas.py').read())
# ================================================================== LUZ
print('triângulos', {k: sum(len(a[0]) for a in v) for k, v in G.items()}, 'luzes', len(LUZ))
J = {k: [np.concatenate(z) for z in zip(*v)] for k, v in G.items()}
def separa(): # tira do mapa as peças quebráveis. Quem segura lampião, vela, papel ou outra coisa fixa continua no lugar; quem segura outra quebrável leva a de cima junto
    P, tg = J['mundo'][0], J['mundo'][6].copy(); PD = J['duplo'][0]; lo, hi = P.min(1), P.max(1); cy = P[..., 1].mean(1); lo2, hi2 = PD.min(1), PD.max(1); fx = 0
    for i, o in enumerate(QB):
        k = tg == i
        if not k.any(): continue
        a, b = lo[k].min(0), hi[k].max(0); o.update(a=a, b=b, col=bool(J['mundo'][4][k].any()), s=[], P=P[k])
        em = lambda l, h, c: (l[:, 0] > a[0] - .1) & (h[:, 0] < b[0] + .1) & (l[:, 2] > a[2] - .1) & (h[:, 2] < b[2] + .1) & (l[:, 1] > b[1] - .07) & (l[:, 1] < b[1] + .5)
        w = em(lo, hi, cy) & ~k; t = set(tg[w].tolist()); o['s'] = sorted(int(v) for v in t if v >= 0)
        o['fixa'] = -1 in t or em(lo2, hi2, None).any() or any(a[0] - .1 < c['p'][0] < b[0] + .1 and a[2] - .1 < c['p'][2] < b[2] + .1 and b[1] - .1 < c['p'][1] < b[1] + .8 for c in CHAMA)
    for i, o in enumerate(QB): # em cima de uma fixa ou embaixo dela: vale a de baixo
        if o.get('fixa'): tg[tg == i] = -1; fx += 1
    q = tg >= 0; J['queb'] = [v[q] for v in J['mundo']]; J['queb'][6] = tg[q]; J['mundo'] = [v[~q] for v in J['mundo']]; ids = sorted(set(tg[q].tolist())); pos = {v: j for j, v in enumerate(ids)}; S_ = []
    for v in ids:
        o = QB[v]; a, b = o['a'], o['b']; xz = o['P'].reshape(-1, 3)[:, [0, 2]]; cx = []
        if o['col']: # caixas de colisão: a peça torta vira uma fileira de quadrados ao longo do comprimento
            c = xz.mean(0); w_, V_ = np.linalg.eigh(np.cov((xz - c).T)); d, s = V_[:, 1], V_[:, 0]; u, t = (xz - c) @ d, (xz - c) @ s; L_, W_ = np.ptp(u), np.ptp(t); c = c + d * (u.max() + u.min()) / 2 + s * (t.max() + t.min()) / 2
            if L_ < W_ * 1.35 or max(abs(d)) > .97: hx, hz = ((b[0] - a[0]) / 2, (b[2] - a[2]) / 2) if max(abs(d)) > .97 else (np.sqrt(L_ * W_) / 2 * .94,) * 2; cx = [[(a[0] + b[0]) / 2 - hx, a[1], (a[2] + b[2]) / 2 - hz, (a[0] + b[0]) / 2 + hx, b[1], (a[2] + b[2]) / 2 + hz]]
            else:
                n_ = int(np.ceil(L_ / W_)); h_ = W_ / 2 * .92
                for j in range(n_): m = c + d * (-L_ / 2 + h_ + (L_ - 2 * h_) * (j / max(1, n_ - 1))); cx.append([m[0] - h_, a[1], m[1] - h_, m[0] + h_, b[1], m[1] + h_])
        S_.append(dict(n=o['n'], a=[round(float(v_), 2) for v_ in a], b=[round(float(v_), 2) for v_ in b], c=[[round(float(v_), 3) for v_ in q_] for q_ in cx], s=[pos[k_] for k_ in o['s'] if k_ in pos]))
    from collections import Counter; print('quebráveis', len(S_), dict(Counter(o['n'] for o in S_)), 'fixas porque seguram algo', fx); return S_
QUEB = separa(); ALB = np.array([TEX[k][..., :3].mean((0, 1)) / 255 for k in CAM]) ** 1.6
bl = [k for k in ('mundo', 'segredo', 'tampa', 'queb') if k in J]; TP = np.concatenate([J[k][0] for k in bl]); TL = np.concatenate([J[k][2] for k in bl]); TN = np.concatenate([J[k][3].mean(1) for k in bl]); TN /= np.maximum(np.linalg.norm(TN, axis=1, keepdims=True), 1e-9)
R_ = RayMeshIntersector(trimesh.Trimesh(TP.reshape(-1, 3), np.arange(len(TP) * 3).reshape(-1, 3), process=False)); DL = np.array([.38, .80, .46]); DL /= np.linalg.norm(DL)
def vis(o, d, dist): h = R_.intersects_first(o, d); r = np.ones(len(o)); k = h >= 0; n = TN[h[k]]; c = TP[h[k], 0]; t = ((c - o[k]) * n).sum(1) / np.where(np.abs((d[k] * n).sum(1)) < 1e-6, 1e-6, (d[k] * n).sum(1)); r[k] = np.abs(t) > dist[k] - .06; return r
CID = lambda o: (o[:, 0] > 14) & (o[:, 2] < -56) & (o[:, 1] > -8) | (o[:, 0] > 70) & (o[:, 2] < -44) & (o[:, 1] > -5.3) | (o[:, 0] < -33) & (o[:, 0] > -93) & (o[:, 2] > -29) & (o[:, 2] < 10.5) & (o[:, 1] > .9)
def geo_n(P): n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
TN = geo_n(TP)
def direta(o, n, am=4, lua=True):
    C = np.zeros((len(o), 3)); Fk = np.zeros(len(o)); r = np.random.default_rng(1)
    for p, c, R0, f in LUZ:
        k = np.where(np.linalg.norm(o - p, axis=1) < R0)[0]
        if not len(k): continue
        v = np.zeros(len(k))
        for s in range(am): q = p + r.normal(size=3) * .12 - o[k]; d = np.linalg.norm(q, axis=1); q /= d[:, None]; v += vis(o[k], q, d)
        q = p - o[k]; d = np.linalg.norm(q, axis=1); q /= d[:, None]; w = lim(1 - (d / R0) ** 2) ** 2 / (1 + .32 * d * d) * 2.1; w = w * (lim((q * n[k]).sum(1) * .8 + .2) if n is not None else .55) * v / am; e = w[:, None] * c; C[k] += e; Fk[k] += f * e.sum(1)
    if lua:
        v = vis(o, np.tile(DL, (len(o), 1)), np.full(len(o), 1e9)) * ((enseada(o[:, 0], o[:, 2]) > -14) | CID(o)); C += (np.array(LUA) * .80)[None] * (v * (lim((n @ DL)) if n is not None else .5))[:, None]
    return C, Fk
def hemis(o, n, S, amb, NR=72, mx=60.):
    NR = max(4, NR // 9) if RAPIDO else NR
    r = np.random.default_rng(3); C = np.zeros((len(o), 3)); A = np.zeros(len(o))
    for s in range(NR):
        d = r.normal(size=(len(o), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True)
        if n is not None: d = n + d * .98; d /= np.linalg.norm(d, axis=1, keepdims=True)
        h = R_.intersects_first(o, d); k = h >= 0; c = np.zeros((len(o), 3)); fr = (TN[h] * d).sum(1) < 0; c[k] = (S[h] * fr[:, None])[k]; ceu = ~k & ((o[:, 2] > -4) | (o[:, 2] < -104) | CID(o)) & ~naE(o) & (d[:, 1] > -.1); c[ceu] = np.array([.13, .20, .33]) * (.6 + .8 * lim(d[ceu, 1:2])); C += c
        t = np.full(len(o), 9.); t[k] = np.abs(((TP[h[k], 0] - o[k]) * TN[h[k]]).sum(1) / np.where(np.abs((d[k] * TN[h[k]]).sum(1)) < 1e-6, 1e-6, (d[k] * TN[h[k]]).sum(1))); A += lim(t / 2.2) ** .7
    return C / NR, A / NR
ALB = np.concatenate([ALB, np.zeros((205 - len(ALB),) + ALB.shape[1:])]); ALB[200:205] = [(ALB[cam[p]] + ALB[cam[q]]) / 2 for p, q in (('rocha', 'rocha2'), ('rocha', 'rocha2'), ('areia', 'areia2'), ('seixos', 'cascalho'), ('rocha3', 'rocha2'))]; ce = TP.mean(1) + TN * .04; D0, _ = direta(ce, TN, 1); S = D0 * ALB[TL] * 1.5; I1, _ = hemis(ce, TN, S, 0, 24); S2 = (D0 + I1 * 1.3) * ALB[TL] * 1.5; print('luz base pronta', flush=True)
def assa(P, N, luzv, rapido=False):
    v, n = P.reshape(-1, 3), N.reshape(-1, 3); ch_ = np.concatenate([np.round(v, 3), np.round(n, 1)], 1); u, a, b = np.unique(ch_, axis=0, return_index=True, return_inverse=True); b = b.ravel(); g_ = np.repeat(geo_n(P), 3, 0)[a]; cen = np.repeat(P.mean(1), 3, 0)[a]; o = v[a] + (cen - v[a]) * .04 + g_ * .05
    # ponta de tábua enfiada numa viga media a luz de DENTRO da viga e o casco inteiro ficava preto: quem nasce dentro de um sólido anda para o meio da face
    def preso(q, n_): h, d_ = R_.intersects_first(q, n_), .0; k = h >= 0; r = np.zeros(len(q), bool); r[k] = ((TN[h[k]] * n_[k]).sum(1) > 0) & (np.abs(((TP[h[k], 0] - q[k]) * TN[h[k]]).sum(1)) < .5); return r
    ruim = np.where(preso(o, g_))[0]
    for f_ in (.2, .4, .65):
        if not len(ruim): break
        q = v[a][ruim] + (cen[ruim] - v[a][ruim]) * f_ + g_[ruim] * .05; s_ = ~preso(q, g_[ruim]); o[ruim[s_]] = q[s_]; ruim = ruim[~s_]
    C, Fk = direta(o, n[a]); I, A = hemis(o, n[a], S2, 0, 24 if rapido else 72); amb = np.array([.032, .040, .050]); T = C * (.55 + .45 * A[:, None]) + I * 1.35 + amb * A[:, None] * 1.6; f = lim(Fk / np.maximum(C.sum(1) + I.sum(1) * 1.3 + .05, 1e-6)); T = T * (.96 + .42 * ruido(v[a], .42, 51) + .22 * ruido(v[a], 1.3, 52))[:, None] * (1 - .30 * (lim(n[a][:, 1]) * (o[:, 2] > 3)))[:, None]; return (T[b] * np.repeat(luzv, 3)[:, None]).reshape(-1, 3, 3), f[b].reshape(-1, 3)
SA = {}; TOT = 0
for k in J:
    if k == 'invisivel': continue
    P, U, L, N, col, lz, _t = J[k]
    if k in ('longe', 'cidade', 'torre'): n = N.reshape(-1, 3); d = np.array([.45, .5, .72]) if k != 'cidade' else np.array([.2, .75, -.2]); d = d / np.linalg.norm(d); c = (np.array(LUA) * .85)[None] * lim(n @ d)[:, None] + np.array([.05, .075, .12]); c = c * (lim((P.reshape(-1, 3)[:, 1] + 26) / 34) * .9 + .1)[:, None] if k == 'cidade' else c; SA[k] = (P, U, L, c.reshape(-1, 3, 3), np.zeros((len(P), 3)))
    else:
        if k == 'duplo': m = P.mean(1); N = N.copy()
        c, f = assa(P, N, lz); SA[k] = (P, U, L, c, f)
    print(k, len(P), 'luz média', np.round(SA[k][3].mean((0, 1)), 3), flush=True)
# sondas para objetos móveis
from scipy.ndimage import uniform_filter
SONDAS = []
for sx, sy, sz in ((np.arange(-33, 82, 2.), np.arange(-17.2, 12, 2.2), np.arange(-124, 42, 2.)), (np.arange(71, 127, 2.), np.arange(-1.6, 46, 2.2), np.arange(-127, -49, 2.)), (np.arange(-85, -33, 2.), np.arange(-3.4, 9, 2.2), np.arange(-77, -28, 2.)), (np.arange(37, 77, 2.), np.arange(-12.2, 6, 2.2), np.arange(15, 46, 2.)), (np.arange(20, 126, 2.), np.arange(-23.4, 4, 2.2), np.arange(-54, 11, 2.)), (np.arange(-114, -45, 2.), np.arange(-37.4, -25, 2.2), np.arange(-16, 39, 2.)), (np.arange(72, 127, 2.), np.arange(-3.2, 7, 2.2), np.arange(-54.4, -43, 2.)), (np.arange(-93, -33, 2.), np.arange(-3.0, 11, 2.2), np.arange(-34, 12, 2.)), (np.arange(-47, -32, 2.), np.arange(3.0, 8, 2.2), np.arange(-54, -28, 2.)), (np.arange(63, 126, 2.), np.arange(-20.4, 6, 2.2), np.arange(29, 125, 2.)), (np.arange(82, 126, 2.), np.arange(-13.4, 6, 2.2), np.arange(-126, -58, 2.))):
    pg = np.stack(np.meshgrid(sx, sy, sz, indexing='ij'), -1).reshape(-1, 3); C, _ = direta(pg, None, 1); I, A = hemis(pg, None, S2, 0, 40); SO = C * 1.0 + I * 1.5 + np.array([.02, .026, .034]) * 1.4
    # espalha para fora das paredes (sonda dentro da pedra = escura)
    h = R_.intersects_first(pg, np.tile([0, -1., 0], (len(pg), 1))); ruim = (h >= 0) & (TN[h] @ [0, 1, 0] < 0) | (h < 0); g3 = SO.reshape(len(sx), len(sy), len(sz), 3); w = (~ruim).astype(float).reshape(g3.shape[:3])
    for _ in range(3): a = np.stack([uniform_filter(g3[..., c] * w, 3) for c in range(3)], -1); b = uniform_filter(w, 3); k = (w == 0) & (b > .01); g3[k] = a[k] / b[k][:, None]; w[k] = 1
    SONDAS.append((sx, sy, sz, g3))
# ================================================================== GRAVA
buf = bytearray(); man = {}
def put(k, a, t):
    a = np.ascontiguousarray(a, t)
    while len(buf) % 4: buf.append(0)
    man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
enc = lambda c: np.round(np.sqrt(lim(c / 3.)) * 255)
def malha_bin(nome, P, U, L, C, Fk, bloco=12., chave=None):
    c = P.mean(1); X_, Y_, Z_ = c.T; lz_ = (Y_ < -.25) & (Y_ > -13.6) & (Z_ > -64.4) & (Z_ < -23) & (X_ > -18.8) & (X_ < np.where(Z_ < -48.8, 29.3, 17.8)); sl_ = (X_ > 48.02) & (X_ < 65.6) & (Z_ > -112.6) & (Z_ < -97.4) & (Y_ > -6.1) & (Y_ < 4.2); ce_ = (X_ > 60) & (Z_ > 50) & (Y_ < 9); nn_ = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); XS, YS, ZS = (c + nn_ / np.maximum(np.linalg.norm(nn_, axis=1, keepdims=True), 1e-9) * .10).T; se_ = np.minimum(sum((k + 1) * ((XS > b[0] - .01) & (XS < b[3] + .01) & (YS > b[1]) & (YS < b[4]) & (ZS > b[2] - .01) & (ZS < b[5] + .01) & ~((k == 8) & (XS > -25) & (YS > .3))) for k, b in enumerate(ESCS.values())), 9); te_ = (XS > 80.9) & (ZS < -58.9) & (YS < -1.0) & (YS > -14.6) | (XS > 80.9) & (XS < 84.01) & (ZS > -104.01) & (ZS < -85.9) & (YS < 7.2) & (YS > -6) | (XS > 121.99) & (ZS < -100.9) & (YS < 7.2) & ((ZS > -123.1) & (YS < qR(0, ZS) + 3.2) & (YS > qR(0, ZS) - .4)); ck = np.column_stack([np.floor(c[:, [0, 2]] / bloco).astype(int), lz_ + 2 * sl_ + 4 * ce_ + 8 * se_ + 128 * te_]); # hospital e sala de leitura em blocos só deles: quem está no salão de cima não desenha o que está embaixo
    if chave is not None: ck = chave[:, None]
    u, i = np.unique(ck, axis=0, return_inverse=True); i = i.ravel(); LI = []
    v = P.reshape(-1, 3) + ([0, 0, 130] if nome == 'cidade' else [0, 0, 0]); vu = U - np.floor(U.min(1, keepdims=True)); D = np.concatenate([np.round(v * 256), np.round(vu.reshape(-1, 2) * 1024), np.repeat(L, 3)[:, None], enc(C.reshape(-1, 3)), np.round(lim(Fk.reshape(-1, 1)) * 255), np.repeat(i, 3)[:, None]], 1).astype(np.int64); w, a = np.unique(D, axis=0, return_inverse=True); a = a.ravel().reshape(-1, 3); vb = w[:, -1]; ordv = w
    put(nome + '.pos', ordv[:, :3], 'i2'); put(nome + '.uv', ordv[:, 3:5], 'i2'); put(nome + '.lay', ordv[:, 5], 'u1'); put(nome + '.cor', ordv[:, 6:10], 'u1'); o = np.argsort(i, kind='stable'); put(nome + '.idx', a[o], 'u4'); n = np.bincount(i, minlength=len(u)); s = np.concatenate([[0], np.cumsum(n)])
    for k in range(len(u)): p = P[o[s[k]:s[k + 1]]].reshape(-1, 3); LI.append([int(s[k] * 3), int(n[k] * 3), *[round(float(x), 2) for x in (*p.min(0), *p.max(0))]])
    print(nome, len(w), 'vért', len(P), 'tri', len(u), 'blocos'); return LI
BL = {k: malha_bin(k, *SA[k], chave=J[k][6] if k == 'queb' else None) for k in SA}; QBL = BL.pop('queb')
# colisão: triângulos simplificados, só os que contam
CP = np.concatenate([J[k][0][J[k][4]] for k in ('mundo', 'invisivel', 'duplo')]); put('col', np.round(CP.reshape(-1) * 256), 'i2'); put('colseg', np.round(J['segredo'][0].reshape(-1) * 256), 'i2'); print('colisão', len(CP))
[put('sonda%d' % k, enc(v[3]).reshape(-1), 'u1') for k, v in enumerate(SONDAS)]
def solto(nome, V, F, U, lay, i=None, w=None):
    put(nome + '.pos', V, 'f4'); put(nome + '.uv', U, 'f4'); put(nome + '.lay', lay, 'u1'); put(nome + '.idx', F, 'u2')
    if i is not None: put(nome + '.bi', i, 'u1'); put(nome + '.bw', np.round(w * 255), 'u1')
OBJ = dict(OBJ); OBJ['punhal.f'] = OBJ['punhal.f'][OBJ['punhal.v'][OBJ['punhal.f']][:, :, 0].min(1) < .035] # sem a bainha
for n_ in ('sabre', 'punhal', 'maca', 'espada', 'bau', 'bau_t', 'concha', 'busto', 'chifre', 'chapeu', 'jarro', 'escudo', 'anfora', 'lampiao', 'vaso', 'castical'): solto(n_, OBJ[n_ + '.v'], OBJ[n_ + '.f'], OBJ[n_ + '.u'], np.full(len(OBJ[n_ + '.v']), cam[n_]))
for n_ in ('afogado', 'guardiao', 'velho', 'mirra', 'tome', 'sineiro', 'mao_d', 'mao_e', 'maov', 'iris', 'cortesa', 'cortesao', 'ama', 'alabardeiro', 'valenca', 'duarte', 'quiteria', 'prego', 'cobrador', 'ossada', 'jardineira', 'mare3', 'mineiro', 'capataz', 'zulmira'): pg_ = GEN[n_ + '.p']; m_ = pg_.max() > 0; solto(n_, GEN[n_ + '.v'], GEN[n_ + '.f'], GEN[n_ + '.u'], np.array([cam[f'{n_}{p}'] if m_ or f'{n_}0' in cam else cam[n_] for p in pg_]), GEN[n_ + '.i'], GEN[n_ + '.w']); put(n_ + '.osso', GEN[n_ + '.r'], 'f4')
PG = {k[:-2]: np.round(GEN[k], 4).tolist() for k in GEN if k.endswith('.g')}
for a in AGUA: a['d'] = [-1. if v != v else v for v in a['d']] # sem chão embaixo = sem água
def _semnumero(v, p=''): # NaN no arquivo faz a página não abrir
    if isinstance(v, float): assert v == v, 'sem número em ' + p
    elif isinstance(v, dict): [_semnumero(x, p + '.' + str(k)) for k, x in v.items()]
    elif isinstance(v, (list, tuple)): [_semnumero(x, p) for x in v]
[_semnumero(v, k) for k, v in (('agua', AGUA), ('ent', ENT), ('chama', CHAMA), ('feixe', FEIXE))]
json.dump(dict(cam=CAM, a=man, bl=BL, qbl=QBL, queb=QUEB, chama=[{**c, 'p': [round(float(x), 2) for x in c['p']]} for c in CHAMA], ent=[{**e, 'p': [round(float(x), 2) for x in e['p']]} for e in ENT], agua=AGUA, feixe=[{**f, 'p': [round(float(x), 2) for x in f['p']]} for f in FEIXE], sonda=[[float(a[0]), float(b[0]), float(c[0]), 2., 2.2, 2., len(a), len(b), len(c)] for a, b, c, _ in SONDAS], punho=PG, segredo=[round(float(x), 2) for x in SEGREDO], tampa=TAMPAS, sinetas=SIN, arena=AR), open(OUT + '/mundo.json', 'w'), separators=(',', ':')); open(OUT + '/mundo.bin', 'wb').write(buf)
W = 12; H_ = -(-len(CAM) // W); A = np.zeros((H_ * 128, W * 128, 4), np.uint8); A[..., 3] = 255
for i, k in enumerate(CAM): t = TEX[k]; A[i // W * 128:i // W * 128 + 128, i % W * 128:i % W * 128 + 128, :t.shape[2]] = t
Image.fromarray(A).save(OUT + '/tex.webp', lossless=True, quality=100, method=6, exact=True); import os; print('bin', len(buf) // 1024, 'KB  tex', os.path.getsize(OUT + '/tex.webp') // 1024, 'KB', len(CAM), 'camadas')
