#!/usr/bin/env python3
"""Bike de downhill, capacetes, oculos e pedras. Modelagem por SDF (numpy) -> marching cubes -> decimacao. Materiais por vertice (mat).
espaco da bike: +z frente, +y cima, +x esquerda, origem no chao embaixo do movimento central. uso: modelos.py <pasta ph> <humano.json/bin dir> <saida>"""
import sys, json, numpy as np
from skimage.measure import marching_cubes
import fast_simplification as fs
from scipy.spatial import cKDTree
PH, HU, OUT = sys.argv[1:4]
buf = bytearray(); man = {}
PRETO, TINTA, TINTA2, METAL, BORR, OURO, BRANCO, DISCO = range(8)
def put(k, a, t):
    a = np.ascontiguousarray(a, t)
    while len(buf) % 4: buf.append(0)
    man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
Q = 16000.
def mesh(nm, V, F, m):
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; n = np.cross(b - a, c - a); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], n)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
    put(nm + '.pos', np.round(V * Q), 'i2'); put(nm + '.nor', np.round(N * 127), 'i1'); put(nm + '.mat', m, 'u1'); put(nm + '.idx', F, 'u2'); print(nm, len(V), len(F), V.min(0).round(2), V.max(0).round(2), flush=True)
# ---- primitivas
def cap(P, a, b, r0, r1=None, ex=1., ey=1.):
    """capsula com raio variavel; ex achata em x (tubo hidroformado)"""
    a, b = np.array(a, float), np.array(b, float); s = np.array([1 / ex, 1 / ey, 1]); p, A, B = P * s, a * s, b * s; d = B - A; t = np.clip(((p - A) @ d) / (d @ d), 0, 1); r1 = r0 if r1 is None else r1
    return np.linalg.norm(p - A - t[..., None] * d, axis=-1) - (r0 + (r1 - r0) * t)
def poli(P, pts, r, **k): return np.minimum.reduce([cap(P, pts[i], pts[i + 1], r[i] if np.ndim(r) else r, r[i + 1] if np.ndim(r) else r, **k) for i in range(len(pts) - 1)])
def ell(P, c, r): q = (P - np.array(c)) / np.array(r); l = np.linalg.norm(q, axis=-1); return (l - 1) * min(r)
def box(P, c, h, r=.004, R=None):
    p = P - np.array(c); p = p if R is None else p @ np.array(R).T; q = np.abs(p) - np.array(h) + r; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def cyl(P, c, ax, h, r, e=.002):
    p = P - np.array(c); ax = np.array(ax, float) / np.linalg.norm(ax); t = p @ ax; d = np.linalg.norm(p - t[..., None] * ax, axis=-1) - r; z = np.abs(t) - h; q = np.stack([d + e, z + e], -1); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - e
def su(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def SU(L, k):
    r = L[0]
    for x in L[1:]: r = su(r, x, k)
    return r
def ssub(a, b, k): h = np.maximum(k - np.abs(-b - a), 0) / k; return np.maximum(a, -b) + h * h * k * .25
def build(nm, f, lo, hi, res, tris, half=False):
    """f(P)->(sdf, [(mat, sdf)...]) ; material = parte mais proxima"""
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / res).astype(int) + 1; ax = [lo[i] + np.arange(n[i]) * res for i in range(3)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = np.empty(n, np.float32)
    for i in range(0, n[0], 24): D[i:i + 24] = f(P[i:i + 24])[0]
    V, F, _, _ = marching_cubes(D, 0); V = V * res + lo; F = F[:, ::-1]
    if len(F) > tris: V, F = fs.simplify(V.astype(np.float32), F.astype(np.int32), target_count=tris, agg=3)
    ms = f(V)[1]; m = np.array([a for a, _ in ms])[np.argmin(np.stack([d for _, d in ms], -1), -1)]
    a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    if np.einsum('ij,ij->i', np.cross(b - a, c - a), a).sum() < 0: F = F[:, ::-1]; b, c = c, b
    # fronteira de cor nitida: duplica vertices por material da face
    mf = np.array([np.bincount(m[t]).argmax() for t in F]); key = F.astype(np.int64) * 16 + mf[:, None]; u, inv = np.unique(key, return_inverse=True); V2 = V[u // 16]; F2 = inv.reshape(-1, 3)
    # normais suaves apesar da duplicacao: usa as do original
    n_ = np.cross(b - a, c - a); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, F[:, i], n_)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12); N2 = N[u // 16]
    put(nm + '.pos', np.round(V2 * Q), 'i2'); put(nm + '.nor', np.round(N2 * 127), 'i1'); put(nm + '.mat', u % 16, 'u1'); put(nm + '.idx', F2, 'u2'); print(nm, len(V2), len(F2), V2.min(0).round(2), V2.max(0).round(2), flush=True)
# ================================================================ BIKE
S = np.sin(np.radians(63.5)); Co = np.cos(np.radians(63.5)); EIXO = np.array([0, S, -Co]); RW = .372
RA = np.array([0, RW, -.445]); FA = np.array([0, RW, .81]); A0 = FA - .044 * np.array([0, Co, S]); BB = np.array([0, .345, 0]); at = lambda t: A0 + EIXO * t
HT0, HT1 = at(.578), at(.69)
def quadro(P):
    dt = poli(P, [HT0 + [0, .012, -.006], [0, .70, .40], [0, .47, .135], BB + [0, .035, .02]], [.037, .040, .042, .040], ex=.82)
    tt = poli(P, [HT1 + [0, -.018, -.01], [0, .845, .24], [0, .74, .02], [0, .70, -.07]], [.030, .026, .022, .021], ex=.95)
    st = cap(P, BB + [0, .03, -.03], [0, .76, -.125], .026, .021); ht = cap(P, HT0 - EIXO * .012, HT1 + EIXO * .012, .031, .029)
    gus = cap(P, [0, .73, -.10], [0, .725, .035], .013); bb = cyl(P, BB, [1, 0, 0], .043, .029); mt = cap(P, [0, .455, .11], [0, .50, .07], .022, ex=1.3); piv = cyl(P, [0, .42, -.055], [1, 0, 0], .036, .020); lk = cyl(P, [0, .615, -.075], [1, 0, 0], .036, .017)
    c = SU([dt, tt, st, ht, gus, bb, mt, piv, lk], .03)
    cn = [cyl(P, HT1 + EIXO * .012, EIXO, .006, .034), cyl(P, HT0 - EIXO * .012, EIXO, .006, .035)]; sp = cap(P, [0, .755, -.125], [0, .865, -.152], .0155); col = cyl(P, [0, .762, -.127], [0, 1, -.26], .011, .023); prot = cap(P, [0, .44, .10], [0, .60, .285], .036, .034, ex=.78) + .0
    prot = np.maximum(prot, -(dt + .0015)); prot = np.where((P @ np.array([0, -.66, .75])) > -.115 + 0 * P[..., 0], cap(P, [0, .425, .112], [0, .60, .305], .037, .035, ex=.8), 9)
    d = np.minimum.reduce([c, *cn, sp, col, prot]); faixa = np.maximum(c, .0) + np.where((P[..., 1] < .56) & (P[..., 2] < .16), 0, .01)
    return d, [(TINTA, c), (METAL, cn[0]), (METAL, cn[1]), (OURO, sp), (PRETO, col), (PRETO, prot), (TINTA2, faixa - .0005)]
build('quadro', quadro, (-.075, .28, -.21), (.075, 1.03, .56), .0036, 7000)
def balanca(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); L = []
    cs = poli(X, [[.030, .42, -.055], [.047, .405, -.17], [.066, .378, -.33], RA + [.071, .0, .0]], [.018, .0165, .0145, .015], ey=1.25); ss = poli(X, [[.030, .615, -.075], [.044, .585, -.15], [.064, .47, -.32], RA + [.071, .018, .01]], [.013, .012, .011, .012])
    br = cap(X, [0, .43, -.10], [.04, .42, -.105], .015); br2 = cap(X, [0, .60, -.115], [.04, .60, -.113], .012); dr = cyl(X, RA + [.071, 0, 0], [1, 0, 0], .008, .021); c = SU([cs, ss, br, br2, dr], .02)
    rk = np.minimum(cap(X, [.042, .615, -.075], [.036, .655, .03], .013), cap(X, [.036, .655, .03], [.0, .655, .03], .010)); ax = cyl(P, RA, [1, 0, 0], .087, .0085)
    pin = np.minimum(cyl(X, [.05, .615, -.075], [1, 0, 0], .004, .013), cyl(X, [.05, .42, -.055], [1, 0, 0], .004, .015)); cal = box(P, RA + [.062, .075, .055], (.013, .032, .016), .006)
    return np.minimum.reduce([c, rk, ax, pin, cal]), [(TINTA, c), (TINTA2, rk), (METAL, ax), (METAL, pin), (PRETO, cal)]
build('balanca', balanca, (-.10, .31, -.49), (.10, .69, .06), .0036, 5200)
def garfo(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); f = .044 * np.array([0, Co, S]); ox = np.array([.066, 0, 0]); st = cap(X, at(.30) + ox, at(.80) + ox, .0188)
    cr = SU([cap(X, at(.553), at(.553) + ox, .017, .022, ey=1.25), cyl(X, at(.553) + ox, EIXO, .019, .0265)], .02); cr2 = SU([cap(X, at(.728), at(.728) + ox, .013, .018), cyl(X, at(.728) + ox, EIXO, .013, .0255)], .02); ste = cap(P, at(.54), at(.79), .0145)
    hs = cyl(X, at(.803) + ox, EIXO, .006, .0195)
    stem = SU([cyl(X, at(.775) + [.022, 0, 0], EIXO, .013, .021), cap(X, at(.782) + [0, 0, 0], at(.785) + [.018, .010, .045], .013), cyl(X, at(.79) + [.024, .012, .048], [1, 0, 0], .012, .021)], .014)
    B = at(.79) + [0, .012, .048]; bar = poli(X, [B, B + [.07, .0, .0], B + [.15, .030, -.008], B + [.40, .036, -.038]], [.0158, .0152, .0125, .0112]); gr = cap(X, B + [.272, .0335, -.0232], B + [.398, .036, -.038], .0158); lk = np.minimum(cyl(X, B + [.270, .0335, -.023], [1, 0, -.12], .005, .0185), cyl(X, B + [.400, .036, -.038], [1, 0, -.12], .005, .0185))
    lev = np.minimum(poli(X, [B + [.225, .028, .0], B + [.235, .018, .035], B + [.30, .012, .052], B + [.355, .012, .045]], [.008, .007, .0052, .0056]), SU([cap(X, B + [.225, .030, -.018], B + [.19, .022, .012], .0095), cap(X, B + [.19, .022, .012], B + [.13, .024, .022], .0105)], .01))
    num = box(P, B + [0, .035, .055], (.085, .062, .0035), .003, R=[[1, 0, 0], [0, .93, .36], [0, -.36, .93]]); L = [(OURO, st), (PRETO, cr), (PRETO, cr2), (PRETO, ste), (METAL, hs), (PRETO, stem), (METAL, bar), (BORR, gr), (TINTA, lk), (METAL, lev), (BRANCO, num)]
    return np.minimum.reduce([a for _, a in L]), L
build('garfo', garfo, (-.42, .60, .34), (.42, 1.15, .66), .0040, 9000)
def bengala(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); f = .044 * np.array([0, Co, S]); ox = np.array([.066, 0, 0]); lo = cap(X, at(-.005) + ox, at(.352) + ox, .0215, .0262); ar = poli(X, [at(.335) + ox + f * .5, at(.375) + [.052, 0, 0] + f * 1.0, at(.392) + [.0, 0, 0] + f * 1.1], .0125)
    dr = SU([cap(X, at(0) + ox, FA + ox, .019), cyl(X, FA + ox, [1, 0, 0], .012, .020)], .015); sl = cyl(X, at(.356) + ox, EIXO, .006, .0275); c = SU([lo, ar, dr], .02); ax = cyl(P, FA, [1, 0, 0], .083, .009); cal = box(P, FA + [.066, .085, -.05], (.013, .036, .017), .006); L = [(TINTA2, c), (PRETO, sl), (METAL, ax), (PRETO, cal)]
    return np.minimum.reduce([a for _, a in L]), L
build('bengala', bengala, (-.12, .33, .60), (.12, .80, .88), .0038, 5000)
def selim(P):
    c = np.array([0, .885, -.165]); p = P - c; z = np.clip((p[..., 2] + .125) / .265, 0, 1); w = .068 * (1 - z) ** 1.3 + .019 + .008 * np.sin(z * 3.1); y0 = .010 + .012 * (z - .5) ** 2 * 4 + .012 * (1 - z) ** 3; q = np.stack([p[..., 0] / w, (p[..., 1] - y0) / .017, (p[..., 2] - .008) / .137], -1); l = np.linalg.norm(np.abs(q) ** 1.35, axis=-1); s = (l - 1) * .013
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); tr = poli(X, [c + [.02, 0, .1], c + [.021, -.024, .04], c + [.021, -.024, -.05], c + [.034, 0, -.1]], .0036); cl = box(P, c + [0, -.026, -.012], (.027, .010, .020), .005); fx = np.where(np.abs(p[..., 0]) < .008, s, 9) - .0004; L = [(PRETO, s), (METAL, tr), (METAL, cl), (TINTA, fx)]
    return np.minimum.reduce([s, tr, cl]), L
build('selim', selim, (-.10, .84, -.32), (.10, .93, 0), .0032, 2600)
def pedivela(P):       # centrado no movimento central, braco esquerdo (+x) para baixo e direito para cima
    def br(s): return SU([poli(P, [[s * .050, 0, 0], [s * .062, -s * .08, 0], [s * .068, -s * .165, 0]], [.017, .0125, .0135], ex=.62), cyl(P, [s * .050, 0, 0], [1, 0, 0], .012, .020), cyl(P, [s * .068, -s * .165, 0], [1, 0, 0], .009, .0135)], .012)
    a = np.minimum(br(1), br(-1)); ang = np.arctan2(P[..., 1], P[..., 2]); r = np.hypot(P[..., 1], P[..., 2]); teeth = .064 + .0022 * np.cos(ang * 32); cr = np.maximum(np.abs(P[..., 0] + .047) - .0024, r - teeth); hole = np.maximum(.034 - r, 0); cr = np.maximum(cr, -np.maximum(np.abs(np.abs(((ang * 5 / 6.2832) % 1) - .5) - 0) - .30, np.abs(r - .042) - .010)); e = cyl(P, [0, 0, 0], [1, 0, 0], .055, .0125)
    # corrente de protecao / guia
    L = [(PRETO, a), (OURO, cr), (METAL, e)]; return np.minimum.reduce([a, cr, e]), L
build('pedivela', pedivela, (-.095, -.19, -.075), (.095, .19, .075), .0034, 3600)
def pedal(P):
    b = box(P, [0, 0, 0], (.050, .0085, .052), .004); f = np.minimum(box(P, [0, 0, .028], (.036, .02, .013), .003), box(P, [0, 0, -.028], (.036, .02, .013), .003)); c = np.maximum(b, -f); ax = cyl(P, [0, 0, 0], [1, 0, 0], .058, .008); X = np.abs(P); pi = np.minimum.reduce([cap(X, [x, .006, z], [x, .0125, z], .0021) for x, z in ((.044, .046), (.022, .047), (0, .047), (.045, .018), (.012, 0))]); L = [(TINTA2, c), (METAL, ax), (METAL, pi)]
    return np.minimum.reduce([c, ax, pi]), L
build('pedal', pedal, (-.065, -.02, -.06), (.065, .02, .06), .0026, 1600)
# ---- roda (centro na origem, eixo x): malha direta
def roda():
    V, F, M = [], [], []
    def add(v, f, m): o = sum(len(x) for x in V); V.append(np.array(v, float)); F.append(np.array(f, int) + o); M.append(np.full(len(v), m))
    def lathe(prof, seg, m, fech=True):
        n = len(prof); a = np.arange(seg) * 2 * np.pi / seg; v = np.array([[x, r * np.cos(t), r * np.sin(t)] for t in a for x, r in prof]); f = []
        for i in range(seg):
            for k in range(n if fech else n - 1): p, q = i * n + k, i * n + (k + 1) % n; p2, q2 = ((i + 1) % seg) * n + k, ((i + 1) % seg) * n + (k + 1) % n; f += [[p, p2, q], [q, p2, q2]]
        add(v, f, m)
    R = .356; th = np.linspace(-2.5, 2.5, 11); lathe([(.0285 * np.sin(t), R - .026 + .0275 * np.cos(t)) for t in th], 56, BORR); lathe([(.0185, .316), (.0185, .338), (-.0185, .338), (-.0185, .316), (-.009, .306), (.009, .306)], 48, PRETO)
    for xo in (.0158, -.0158): lathe([(xo + .0032 * np.sign(xo), .311), (xo + .0034 * np.sign(xo), .3325), (xo + .0029 * np.sign(xo), .3325), (xo + .0027 * np.sign(xo), .311)], 48, TINTA)
    # cravos
    def cravo(x, a, h, w, l, tl):
        c, s = np.cos(a), np.sin(a); er, et = np.array([0, c, s]), np.array([0, -s, c]); ax = np.array([1., 0, 0]); nx = np.array([np.sin(tl), 0, 0]) + er * np.cos(tl); tx = ax * np.cos(tl) - er * np.sin(tl); base = er * (R - .026 + .0265 * np.cos(tl)) + ax * (.0275 * np.sin(tl)); v = []
        for k, e in ((0, 1.15), (h, .82)):
            for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)): v.append(base + nx * k + tx * i * w * e + et * j * l * e)
        add(v, [[4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]], BORR)
    n = 44
    for i in range(n):
        a = i * 2 * np.pi / n; b = a + np.pi / n
        for s in (-1, 1): cravo(0, a, .0062, .0040, .0062, s * .17); cravo(0, b, .0060, .0052, .0052, s * .60); cravo(0, a + .01, .0066, .0046, .0068, s * 1.08)
    lathe([(.055, .009), (.055, .019), (.030, .021), (.027, .031), (.022, .031), (.018, .017), (-.018, .017), (-.022, .029), (-.027, .029), (-.030, .019), (-.055, .019), (-.055, .009)], 20, METAL)
    for i in range(32):
        s = 1 if i % 2 else -1; a0 = i * 2 * np.pi / 32 + (.42 if i // 2 % 2 else -.42); a1 = i * 2 * np.pi / 32; p, q = np.array([s * .0245, .0285 * np.cos(a0), .0285 * np.sin(a0)]), np.array([s * .004, .307 * np.cos(a1), .307 * np.sin(a1)]); d = q - p; d /= np.linalg.norm(d); u = np.cross(d, [1, 0, 0]); u /= np.linalg.norm(u); w = np.cross(d, u); r = .00125
        add([e + r * (np.cos(t) * u + np.sin(t) * w) for e in (p, q) for t in (0, 2.094, 4.189)], [[0, 1, 4], [0, 4, 3], [1, 2, 5], [1, 5, 4], [2, 0, 3], [2, 3, 5]], METAL)
    # disco de freio com janelas
    seg = 60; r0, r1 = .074, .1; v = []; f = []
    for x in (.0405, .0385):
        for i in range(seg): a = i * 2 * np.pi / seg; rr = r1 + .0016 * np.cos(a * 12); v += [[x, r0 * np.cos(a), r0 * np.sin(a)], [x, rr * np.cos(a), rr * np.sin(a)]]
    for s_ in (0, 1):
        o = s_ * seg * 2
        for i in range(seg):
            if i % 5 == 2: continue
            p, q, r, s = o + i * 2, o + i * 2 + 1, o + (i + 1) % seg * 2, o + (i + 1) % seg * 2 + 1; f += [[p, r, q], [q, r, s]] if s_ else [[p, q, r], [q, s, r]]
    add(v, f, DISCO)
    for i in range(6):
        a = i * np.pi / 3; p = np.array([.0395, .02 * np.cos(a), .02 * np.sin(a)]); q = np.array([.0395, .076 * np.cos(a + .35), .076 * np.sin(a + .35)]); d = q - p; t = np.cross(d, [1, 0, 0]); t = t / np.linalg.norm(t) * .0032; add([p - t, p + t, q + t, q - t], [[0, 1, 2], [0, 2, 3], [2, 1, 0], [3, 2, 0]], DISCO)
    V, F, M = np.concatenate(V), np.concatenate(F), np.concatenate(M); mesh('roda', V, F, M)
    # LOD: sem cravos
roda()
# mola do amortecedor traseiro (coil) de (0,.655,.03) ate (0,.50,.07)... helice
def mola():
    a, b = np.array([0, .650, .030]), np.array([0, .488, .082]); d = b - a; L = np.linalg.norm(d); d /= L; u = np.array([1., 0, 0]); w = np.cross(d, u); V, F, M = [], [], []
    def tubo(pts, r, k, m):
        o = sum(len(x) for x in V); n = len(pts); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); up = np.cross(t, [.3, .2, .93]); up /= np.linalg.norm(up, axis=1, keepdims=True); bi = np.cross(t, up); v = [pts[i] + r * (np.cos(q) * up[i] + np.sin(q) * bi[i]) for i in range(n) for q in np.arange(k) * 2 * np.pi / k]; f = []
        for i in range(n - 1):
            for j in range(k): p, q = i * k + j, i * k + (j + 1) % k; f += [[p, q, p + k], [q, q + k, p + k]]
        V.append(np.array(v)); F.append(np.array(f) + o); M.append(np.full(len(v), m))
    s = np.linspace(0, 1, 110); tubo(np.array([a + d * (L * (.2 + .62 * x)) + .0225 * (np.cos(x * 6.2832 * 6.5) * u + np.sin(x * 6.2832 * 6.5) * w) for x in s]), .0046, 6, TINTA2); tubo(np.array([a + d * L * x for x in np.linspace(0, 1, 5)]), .0085, 8, METAL); tubo(np.array([a + d * L * x for x in np.linspace(.55, .95, 4)]), .0165, 10, PRETO)
    mesh('mola', np.concatenate(V), np.concatenate(F), np.concatenate(M))
mola()
# ================================================================ CAPACETES (espaco relativo ao osso da cabeca do homem)
h = json.load(open(HU + '/humano.json')); hb = open(HU + '/humano.bin', 'rb').read(); get = lambda k: np.frombuffer(hb, h['a'][k][2], h['a'][k][1], h['a'][k][0])
P_ = get('m.pos').reshape(-1, 3) / h['q']; J = get('m.joints').reshape(-1, 3); hd = J[4]; pr = get('pele.ref'); si = get('pele.si').reshape(-1, 4); sw = get('pele.sw').reshape(-1, 4); isH = ((si == 4) * sw).sum(1) > 200; H = P_[np.unique(pr[isH])] - hd; cran = H[H[:, 1] > np.percentile(H[:, 1], 45)]; lo, hi = cran.min(0), cran.max(0)
topo = H[:, 1].max(); w = np.percentile(np.abs(cran[:, 0]), 90); zc = (np.percentile(cran[:, 2], 1) + np.percentile(cran[:, 2], 99)) / 2; dz = (np.percentile(cran[:, 2], 99) - np.percentile(cran[:, 2], 1)) / 2; print('cabeca topo', topo, 'larg', w, 'zc', zc, 'dz', dz, 'queixo', H[:, 1].min(), 'nariz', H[:, 2].max())
C = np.array([0, topo - .118, zc]); 
def base_shell(P, e, corte):
    s = ell(P, C + [0, .004, -.004], (.106 + e, .122 + e, .124 + e)); return s
def integral(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); y, z = P[..., 1] - C[1], P[..., 2] - C[2]
    s = base_shell(P, .026, 0); s = su(s, ell(P, C + [0, -.02, -.03], (.124, .118, .128)), .03); s = np.maximum(s, -(y + .118 + .25 * np.minimum(z + .02, 0)))
    ch = poli(X, [C + [.122, -.075, .0], C + [.108, -.098, .075], C + [.070, -.112, .140], C + [.0, -.116, .172]], [.024, .021, .020, .021], ey=1.45); s = SU([s, ch], .035)
    port = box(P, C + [0, -.022, .165], (.120, .049, .115), .035); s = ssub(s, port, .012)
    cav = np.minimum(ell(P, C + [0, 0, 0], (.102, .116, .120)), poli(P, [C + [0, -.03, 0], C + [0, -.16, .012]], [.096, .094])); cav = np.minimum(cav, ell(P, C + [0, -.10, .075], (.083, .062, .075))); s = ssub(s, cav, .006)
    for (cx, cy, cz, ax, r) in ((.036, .115, .062, (0, .5, 1), .013), (.040, .131, -.02, (0, 1, .1), .013), (.040, .105, -.09, (0, .6, -1), .013), (.118, -.108, .05, (1, 0, .3), .0), (.030, -.118, .172, (0, 0, 1), .009), (.0, -.118, .175, (0, 0, 1), .010)):
        if r: d = np.array(ax, float); d /= np.linalg.norm(d); c0 = C + [cx, cy, cz]; s = ssub(s, cap(X, c0 - d * .02 + [0, 0, -.010], c0 + d * .03 + [0, 0, .010], r), .006)
    # viseira
    t = np.clip((P[..., 2] - (C[2] + .07)) / .145, 0, 1); yv = C[1] + .112 + .060 * t - .035 * t * t; vx = .083 - .012 * t; dome = -.55 * P[..., 0] ** 2 / .083; v = np.maximum(np.abs(P[..., 1] - yv - dome * .35) - .0035, np.maximum(np.abs(P[..., 0]) - vx, np.maximum(C[2] + .062 - P[..., 2], P[..., 2] - (C[2] + .213 - 2.6 * P[..., 0] ** 2)))) ; v = np.maximum(v, -np.maximum(np.abs(np.abs(P[..., 0]) - .040) - .012, np.maximum(C[2] + .115 - P[..., 2], P[..., 2] - C[2] - .165)))
    d = np.minimum(s, v); dentro = np.minimum(ell(P, C, (.108, .122, .126)), cav) ; faixa = np.where((np.abs(np.abs(P[..., 0]) - .058 - .10 * np.abs(z)) < .012) & (y > .0), s, 9); L = [(TINTA, s), (TINTA2, v - .0003), (PRETO, np.maximum(s, dentro - .003) - .0006), (TINTA2, faixa - .0004), (PRETO, np.where(y < -.108 + .1 * 0, s, 9) - .0003)]
    return d, L
build('integral', integral, C - [.165, .20, .175], C + [.165, .19, .235], .0042, 7000)
def aberto(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); y, z = P[..., 1] - C[1], P[..., 2] - C[2]; s = su(base_shell(P, .024, 0), ell(P, C + [0, .0, -.035], (.120, .112, .122)), .03); s = np.maximum(s, -(y - .028 + .42 * np.minimum(z, 0) * 1.0 + .06 * np.maximum(z, 0)) - .0)
    s = ssub(s, ell(P, C, (.104, .118, .122)), .005)
    for x in (.0, .036, .070):
        for (z0, z1) in ((.10, .035), (.01, -.05), (-.072, -.115)):
            f = lambda zz: C + [x, np.sqrt(max(0, 1 - (zz / .15) ** 2 - (x / .13) ** 2)) * .148, zz]; s = ssub(s, cap(X, f(z0), f(z1), .0095 + (.002 if x == 0 else 0)), .006)
    t = np.clip((P[..., 2] - (C[2] + .10)) / .09, 0, 1); yv = C[1] + .072 + .012 * t; v = np.maximum(np.abs(P[..., 1] - yv + .9 * P[..., 0] ** 2) - .0032, np.maximum(np.abs(P[..., 0]) - .085, np.maximum(C[2] + .085 - P[..., 2], P[..., 2] - (C[2] + .185 - 4 * P[..., 0] ** 2)))); st = poli(X, [C + [.104, .02, .03], C + [.092, -.06, .02], C + [.05, -.118, .035], C + [0, -.128, .045]], .0042); st = np.minimum(st, cap(X, C + [.100, .01, -.05], C + [.092, -.06, .02], .0042)); L = [(TINTA, s), (TINTA2, v), (PRETO, st), (PRETO, np.maximum(s, ell(P, C, (.111, .125, .129))) - .0005)]
    return np.minimum.reduce([s, v, st]), L
build('aberto', aberto, C - [.16, .15, .175], C + [.16, .19, .20], .0042, 5200)
def oculos(P):
    X = P.copy(); X[..., 0] = np.abs(X[..., 0]); c = C + [0, -.026, 0]; q = P - c; r = np.hypot(q[..., 0] * 1.0, q[..., 2] - .01); sh = np.abs(r - .113) - .008; el = np.maximum(np.abs(q[..., 1] + .010 * np.exp(-(q[..., 0] / .02) ** 2) * -1) - .043, np.maximum(np.abs(q[..., 0]) - .078, -q[..., 2])); f = np.maximum(sh, el); inn = np.maximum(np.abs(q[..., 1]) - .034, np.abs(q[..., 0]) - .069); f = ssub(f, inn, .005)
    str_ = np.maximum(np.abs(ell(P, C + [0, -.004, -.014], (.1345, .154, .1525))) - .0012, np.maximum(np.abs(q[..., 1] - .010) - .019, q[..., 2] - .055)); return np.minimum(f, str_), [(TINTA2, f), (PRETO, str_)]
build('oculos', oculos, C - [.16, .10, .185], C + [.16, .06, .16], .0036, 3000)
def lente(P): c = C + [0, -.026, 0]; q = P - c; r = np.hypot(q[..., 0], q[..., 2] - .01); d = np.maximum(np.abs(r - .1125) - .002, np.maximum(np.abs(q[..., 1]) - .037, np.maximum(np.abs(q[..., 0]) - .072, -q[..., 2]))); return d, [(PRETO, d)]
build('lente', lente, C - [.10, .09, -.05], C + [.10, .05, .15], .0034, 700)
put('cabeca', np.array([*C, topo]), 'f4')
# ================================================================ PEDRAS (geometria decimada dos escaneamentos CC0)
def gl(k, node):
    g = json.load(open(f'{PH}/{k}/m.gltf')); nd = next(n for n in g['nodes'] if n.get('name') == node); p = g['meshes'][nd['mesh']]['primitives'][0]; b = np.fromfile(f'{PH}/{k}/' + g['buffers'][0]['uri'], np.uint8)
    def acc(i): a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; t, n = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a['componentType']], {'SCALAR': 1, 'VEC3': 3}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return b[o:o + a['count'] * n * t().nbytes].view(t).reshape(-1, n)
    return acc(p['attributes']['POSITION']).astype(float), acc(p['indices']).reshape(-1, 3).astype(int)
for i, (k, n) in enumerate([('rock_moss_set_01', f'rock_moss_set_01_rock0{j}') for j in (1, 2, 4, 5)] + [('boulder_01', 'boulder_01'), ('namaqualand_boulder_02', None)]):
    if n is None: n = json.load(open(f'{PH}/{k}/m.gltf'))['nodes'][0]['name']
    V, F = gl(k, n); _, u, inv = np.unique(np.round(V, 4), axis=0, return_index=True, return_inverse=True); V, F = V[u], inv.ravel()[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; V, F = fs.simplify(V.astype(np.float32), F.astype(np.int32), target_count=420, agg=5); V = V - (V.min(0) + V.max(0)) / 2; V /= np.abs(V[:, [0, 2]]).max(); mesh(f'pedra{i}', V, F, np.zeros(len(V)))
man_ = dict(q=Q, a=man, eixo=EIXO.tolist(), A0=A0.tolist(), RA=RA.tolist(), FA=FA.tolist(), BB=BB.tolist(), RW=RW, punho=(at(.79) + [.335, .012 + .035, .048 - .031]).tolist()); open(OUT + '/modelos.bin', 'wb').write(buf); json.dump(man_, open(OUT + '/modelos.json', 'w'), separators=(',', ':')); print(len(buf) // 1024, 'KB')
