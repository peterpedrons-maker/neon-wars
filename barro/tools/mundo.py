#!/usr/bin/env python3
"""Mundo aberto do BARRO: relevo com erosao, biomas, estradas e pistas (perfil com rampas/drops/bermas). uso: mundo.py <saida> [previa.png]
eixos: x leste, z sul, y altura (m). grade N x N com CEL metros."""
import sys, json, zlib, numpy as np
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from numba import njit
OUT = sys.argv[1]; N = 1024; CEL = 4.; W = N * CEL; rng = np.random.default_rng(11)
X, Z = np.meshgrid((np.arange(N) + .5) * CEL, (np.arange(N) + .5) * CEL)          # [linha z, coluna x]
def vn(x, z, seed):
    a_ = .55 + seed * 2.399; x, z = x * np.cos(a_) - z * np.sin(a_) + 97, x * np.sin(a_) + z * np.cos(a_) + 97; r = np.random.default_rng(seed).random((256, 256)); xi, zi = np.floor(x).astype(int), np.floor(z).astype(int); fx, fz = x - xi, z - zi; u, v = fx ** 3 * (fx * (fx * 6 - 15) + 10), fz ** 3 * (fz * (fz * 6 - 15) + 10); g = lambda a, b: r[(zi + b) & 255, (xi + a) & 255]
    return (g(0, 0) * (1 - u) + g(1, 0) * u) * (1 - v) + (g(0, 1) * (1 - u) + g(1, 1) * u) * v
def fbm(L, seed, o=5, g=.5, x=None, z=None):
    x = X if x is None else x; z = Z if z is None else z; s = 0; a = 1; t = 0
    for k in range(o): s = s + a * (vn(x / L * 2 ** k + 13.7 * k, z / L * 2 ** k + 7.1 * k, seed + k) * 2 - 1); t += a; a *= g
    return s / t
def ridge(L, seed, o=5, x=None, z=None):
    x = X if x is None else x; z = Z if z is None else z; s = 0; a = 1; t = 0; p = 1
    for k in range(o): n = 1 - np.abs(vn(x / L * 2 ** k + 3.1 * k, z / L * 2 ** k + 9.7 * k, seed + k) * 2 - 1); n = n * n; s = s + a * n * p; t += a; p = np.clip(n * 1.6, 0, 1); a *= .5
    return s / t
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def seg(ax, az, bx, bz, x=None, z=None):
    x = X if x is None else x; z = Z if z is None else z; dx, dz = bx - ax, bz - az; t = np.clip(((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz), 0, 1); return np.hypot(x - ax - t * dx, z - az - t * dz)
# ================================================================ relevo
wx, wz = X + 90 * fbm(420, 21), Z + 90 * fbm(420, 31)
costa = Z - (3560 + 90 * np.sin(X / 310) + 120 * fbm(700, 41)) - np.clip((X - 2150) * .55, 0, 900)
h = 48 + 16 * fbm(620, 1) + 5 * fbm(150, 5)
h = h - np.clip((Z - 2500) / 900, 0, 1) * 34 * (X < 2900)
def monte(cx, cz, R, H, tipo, seed, ax=1., az=1., rot=0.):
    c, s = np.cos(rot), np.sin(rot); q_ = 150 if tipo == 'mesa' else 0; dx, dz = wx - cx + q_ * fbm(520, seed + 31, 3) * 1.6, wz - cz + q_ * fbm(520, seed + 41, 3) * 1.6; r = np.hypot((dx * c + dz * s) / ax, (-dx * s + dz * c) / az) / R; f = np.clip(1 - r, 0, 1)
    if tipo == 'alpe': m = f ** 1.12 * (.62 + .62 * ridge(520, seed, 5)) + .04 * f * fbm(90, seed + 9)
    elif tipo == 'moor': m = ss(0, 1, f) ** .92 * (.80 + .30 * ridge(640, seed, 4)) + .03 * f * fbm(120, seed + 9)
    elif tipo == 'mata': m = ss(0, 1, f) * (.78 + .34 * fbm(330, seed, 4)) + .03 * f * fbm(80, seed + 9)
    elif tipo == 'mesa': q = f ** .8 * (.86 + .36 * ridge(380, seed, 4)); k = q * 5.2; t = np.floor(k) + ss(.52, .98, k - np.floor(k)); m = .28 * q + .72 * t / 5.2
    else: m = ss(0, 1, f) * (.9 + .16 * fbm(160, seed))
    return H * np.clip(m, 0, None)
M = dict(brasil=(720, 1560, 640, 330, 'mata', 100), ness=(760, 560, 820, 440, 'moor', 200), black=(1830, 560, 700, 520, 'alpe', 300), mega=(2560, 420, 820, 760, 'alpe', 400), whis=(3420, 1060, 760, 470, 'mata', 500), utah=(3480, 2820, 720, 300, 'mesa', 600), santos=(1240, 3180, 250, 172, 'morro', 700), leste=(3980, 1900, 520, 260, 'mata', 800), arx=(1080, 2520, 420, 74, 'morro', 900))
for k, v in M.items(): h = np.maximum(h, 0) + monte(*v)
borda = np.minimum(np.minimum(X, W - X), Z); h += 210 * ss(260, 0, borda) * (.6 + .7 * ridge(420, 950, 4)) * (Z < 3300)
h += 170 * ss(300, 0, W - Z) * (.6 + .7 * ridge(420, 960, 4)) * ss(2500, 2900, X)
# vila plana, lago, mar
VILA = (2060, 2330); r = np.hypot(X - VILA[0], (Z - VILA[1]) * 1.05); f = ss(420, 230, r + 40 * fbm(200, 71)); h = h * (1 - f) + (54 + 1.5 * fbm(300, 72)) * f
f = ss(330, 130, seg(1020, 3050, 1500, 3420) + 30 * fbm(180, 73)) * (np.hypot(X - 1240, Z - 3180) > 0); m_ = monte(*M['santos']); h = np.where(True, h * (1 - f) + (5 + m_) * f, h)
f = ss(1.25, .72, np.hypot((X - 2790) / 330, (Z - 1720) / 190) + .28 * fbm(230, 74)); LAGO = 38.; h = np.where(np.hypot(X - 2790, Z - 1720) < 640, np.maximum(h, LAGO + 2.5), h); h = h * (1 - f) + (LAGO - 9) * f
f = ss(-60, 170, costa); h = h * (1 - f) - 16 * f; h = np.where(costa > -200, np.minimum(h, np.maximum(-costa * .10 + 1.6, -30) + 400 * ss(-60, -260, costa)), h)
# ---- erosao por gotas
@njit(cache=True)
def erodir(h, n, seed, cap_k, dep, ero, evap, passos):
    np.random.seed(seed); H, L = h.shape
    for _ in range(n):
        x = np.random.random() * (L - 3) + 1; y = np.random.random() * (H - 3) + 1; dx = dy = 0.; v = 1.; w = 1.; s = 0.
        for k in range(passos):
            i, j = int(y), int(x); u, t = x - j, y - i; a, b, c, d = h[i, j], h[i, j + 1], h[i + 1, j], h[i + 1, j + 1]
            gx = (b - a) * (1 - t) + (d - c) * t; gy = (c - a) * (1 - u) + (d - b) * u; hh = a * (1 - u) * (1 - t) + b * u * (1 - t) + c * (1 - u) * t + d * u * t
            if hh < 1.: break
            dx = dx * .08 - gx * .92; dy = dy * .08 - gy * .92; l = (dx * dx + dy * dy) ** .5
            if l < 1e-6: break
            dx /= l; dy /= l; nx, ny = x + dx, y + dy
            if nx < 1 or ny < 1 or nx >= L - 2 or ny >= H - 2: break
            i2, j2 = int(ny), int(nx); u2, t2 = nx - j2, ny - i2; h2 = h[i2, j2] * (1 - u2) * (1 - t2) + h[i2, j2 + 1] * u2 * (1 - t2) + h[i2 + 1, j2] * (1 - u2) * t2 + h[i2 + 1, j2 + 1] * u2 * t2; dh = h2 - hh; cp = max(-dh, .02) * v * w * cap_k
            if s > cp or dh > 0:
                q = min(dh, s) if dh > 0 else (s - cp) * dep; s -= q; h[i, j] += q * (1 - u) * (1 - t); h[i, j + 1] += q * u * (1 - t); h[i + 1, j] += q * (1 - u) * t; h[i + 1, j + 1] += q * u * t
            else:
                q = min((cp - s) * ero, -dh)
                for a1 in range(-1, 3):
                    for b1 in range(-1, 3):
                        ii, jj = i + a1, j + b1
                        if ii < 0 or jj < 0 or ii >= H or jj >= L: continue
                        g = max(0., 1.9 - ((b1 - u) ** 2 + (a1 - t) ** 2) ** .5) / 7.2; h[ii, jj] -= q * g
                s += q
            v = (max(0., v * v - dh * .8)) ** .5; w *= 1 - evap; x, y = nx, ny
            if v < .02: break
h0 = h.copy(); mesa = ss(1., .75, np.hypot(X - 3480, Z - 2820) / 760); erodir(h, 420000, 5, 1.6, .25, .30, .015, 70); h = h * (1 - .72 * mesa) + h0 * .72 * mesa; h = ndi.gaussian_filter(h, .7)
print('altura', h.min().round(1), h.max().round(1), {k: round(float(h[int(v[1] / CEL) - 12:int(v[1] / CEL) + 12, int(v[0] / CEL) - 12:int(v[0] / CEL) + 12].max())) for k, v in M.items()}, flush=True)
def amostra(H, x, z, o=1): return ndi.map_coordinates(H, [np.asarray(z) / CEL - .5, np.asarray(x) / CEL - .5], order=o, mode='nearest')
# ================================================================ biomas
# 0 campo 1 mata atlantica 2 cerrado 3 highland 4 alpino 5 neve(alta) 6 floresta norte 7 deserto 8 litoral/cidade 9 vila
sl = np.hypot(*np.gradient(h, CEL)); jx = 80 * fbm(170, 81); D = {k: np.hypot(X - v[0] + jx, Z - v[1] + jx) / v[2] for k, v in M.items()}
B = np.zeros((N, N), np.uint8); B[(D['brasil'] < 1.12)] = 1; B[D['arx'] < 1.25] = 2; B[(X < 1300 + jx) & (Z < 1180 + jx) & (D['brasil'] > .95)] = 3; B[(np.minimum(D['black'], D['mega'] * .98) < 1.02) & (B != 1)] = 4; B[(np.minimum(D['whis'], D['leste']) < 1.18)] = 6; B[(D['utah'] < 1.22) | ((X > 3000 + jx * 2) & (Z > 2350 + jx * 2))] = 7; B[(D['santos'] < 1.9) | (costa > -170)] = 8; B[np.hypot(X - VILA[0], Z - VILA[1]) < 230] = 9
B[(B == 4) & (h > 470 + 45 * fbm(110, 83))] = 5
nz, nz2 = fbm(140, 85, 4), fbm(46, 87, 3); dens = np.zeros((N, N))
for b, d0, k in ((0, .16, .55), (1, .92, .25), (2, .22, .5), (3, .05, .32), (4, .80, .5), (5, 0, 0), (6, .92, .28), (7, .03, .12), (8, .20, .5), (9, .10, .3)): m = B == b; dens[m] = (d0 + k * nz + .25 * k * nz2)[m]
dens *= ss(1.15, .75, sl); dens[(B == 4)] *= ss(455, 360, h + 40 * nz)[B == 4]; dens[h < 1.5] = 0; dens[(h < LAGO + 1.2) & (np.hypot(X - 2790, Z - 1720) < 420)] = 0; dens = np.clip(dens, 0, 1)
# ================================================================ caminhos (dijkstra com inclinacao alvo)
def rota(a, b, alvo, tol, passo=8, sob=6., margem=260, evita=None, ruido=.5, seed=1, H=None, curva=None):
    H = h if H is None else H; k = int(passo / CEL); xs = [a[0], b[0]] + ([] if curva is None else [q[0] for q in curva]); zs = [a[1], b[1]] + ([] if curva is None else [q[1] for q in curva])
    x0, x1, z0, z1 = [int(np.clip(v / CEL, 0, N - 1)) // k for v in (min(xs) - margem, max(xs) + margem, min(zs) - margem, max(zs) + margem)]; G = ndi.gaussian_filter(H, k * .7)[z0 * k:z1 * k + 1:k, x0 * k:x1 * k + 1:k]; nh, nw = G.shape; id = np.arange(nh * nw).reshape(nh, nw)
    r_ = 1 + ruido * np.random.default_rng(seed).random(G.shape); r_ = ndi.gaussian_filter(r_, 1.2) if ruido else r_
    if evita is not None: r_ = r_ + evita[z0 * k:z1 * k + 1:k, x0 * k:x1 * k + 1:k]
    r_ = r_ + 60 * (G < 1.2); I, J, C = [], [], []
    viz = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if np.gcd(a, b) == 1 and (alvo is not None or max(abs(a), abs(b)) < 3)]
    for dz, dx in viz:
        s0 = (slice(max(0, -dz), nh - max(0, dz)), slice(max(0, -dx), nw - max(0, dx))); s1 = (slice(max(0, dz), nh + min(0, dz)), slice(max(0, dx), nw + min(0, dx))); L = np.hypot(dx, dz) * passo; g = (G[s0] - G[s1]) / L      # g>0 = desce
        c = L * (1 + (np.maximum(np.abs(g - alvo) - tol * .3, 0) / tol * 1.5) ** 2) if alvo is not None else L * (1 + (np.abs(g) / tol) ** 2.2)
        if alvo is not None: c = c + L * sob * (g < -.01)
        I.append(id[s0].ravel()); J.append(id[s1].ravel()); C.append((c * (r_[s0] + r_[s1]) * .5).ravel())
    A = coo_matrix((np.concatenate(C), (np.concatenate(I), np.concatenate(J))), (nh * nw, nh * nw)).tocsr(); pt = lambda p: id[int(np.clip(p[1] / passo - z0, 0, nh - 1)), int(np.clip(p[0] / passo - x0, 0, nw - 1))]
    _, pr = dijkstra(A, indices=pt(a), return_predecessors=True); q = pt(b); P = []
    while q >= 0 and q != -9999: P.append(q); q = pr[q]
    P = np.array(P[::-1]); P = np.stack([(P % nw + x0) * passo + CEL / 2, (P // nw + z0) * passo + CEL / 2], 1).astype(float); P[0] = a; P[-1] = b; return P
def suave(P, ds, it=3, sig=0.):
    for _ in range(it): Q = np.empty((len(P) * 2, 2)); Q[0] = P[0]; Q[-1] = P[-1]; Q[1:-1:2] = P[:-1] * .75 + P[1:] * .25; Q[2:-1:2] = P[:-1] * .25 + P[1:] * .75; P = Q
    P = reamostra(P, ds)
    if sig: e = P[[0, -1]].copy(); P = np.stack([ndi.gaussian_filter1d(P[:, i], sig / ds, mode='nearest') for i in (0, 1)], 1); P[0], P[-1] = e; P = reamostra(P, ds)
    return P
def reamostra(P, ds): L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); s = np.linspace(0, L[-1], max(3, int(round(L[-1] / ds)) + 1)); return np.stack([np.interp(s, L, P[:, i]) for i in (0, 1)], 1)
def curvat(P, ds, sig=3.):
    d = np.gradient(P, axis=0); a = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); return ndi.gaussian_filter1d(np.gradient(a) / ds, sig / ds)
# camada sup: 3 terra 4 terra vermelha 5 lama 6 pedra 7 pedra vermelha 9 neve 10 areia 11 asfalto 12 paralelepipedo 13 cascalho 14 concreto
PISTAS = {}; CAM = []; 
def carimbar(P, y, w, bl, peso=1.):
    """encaixa o relevo base no caminho"""
    global h
    T = np.zeros_like(h); S = np.zeros_like(h); n = int((w + bl) / CEL) + 2; ix, iz = (P[:, 0] / CEL).astype(int), (P[:, 1] / CEL).astype(int); best = np.full_like(h, 1e9); hy = np.zeros_like(h)
    for dz in range(-n, n + 1):
        for dx in range(-n, n + 1):
            a, b = np.clip(iz + dz, 0, N - 1), np.clip(ix + dx, 0, N - 1); d = np.hypot((b + .5) * CEL - P[:, 0], (a + .5) * CEL - P[:, 1]); o = np.argsort(-d); a, b, d2, y2 = a[o], b[o], d[o], y[o]; m = d2 < best[a, b]; best[a[m], b[m]] = d2[m]; hy[a[m], b[m]] = y2[m]
    k = ss(w + bl, w, best) * peso; h = h * (1 - k) + hy * k; dens[best < w + 1.5] = 0; return best
# ---------------------------------------------------------------- pistas
class Pista:
    def __init__(s, id, P, larg, sup, vel=11., ds=1., alis=22., fecha=False, plano=(10, 26)):
        s.id = id; s.ds = ds; s.P = P; n = s.n = len(P); s.k = curvat(P, ds, 4.); y = amostra(h, P[:, 0], P[:, 1]); y = ndi.gaussian_filter1d(y, alis / ds, mode='nearest')
        if not fecha: y = np.minimum.accumulate(y + 0 * y); y = ndi.gaussian_filter1d(y, 8 / ds, mode='nearest')
        a, b = plano
        if a: y[:a] = y[a] + (a - np.arange(a)) * .03
        if b: y[-b:] = y[-b] - np.arange(b) * .02
        s.base = y; s.dl = np.zeros(n); s.w = np.full(n, larg); s.sup = np.full(n, sup); s.bump = np.full(n, .02); s.f = []; s.oc = np.zeros(n, bool); s.oc[:a + 14] = True; s.oc[-b - 6:] = True
        s.vel = vel; b_ = np.clip(np.abs(s.k) * vel * vel / 9.8 * .62 - .05, 0, .72) * np.sign(s.k); s.bank = ndi.gaussian_filter1d(b_, 3 / ds); s.w += np.abs(s.bank) * 1.9; s.nome = id
    def livre(s, i, n, kmax=.022):
        j = min(s.n - 1, i + n); return i > 0 and i + n < s.n - 4 and not s.oc[i:j].any() and np.abs(s.k[i:j]).max() < kmax
    def ocupa(s, i, n, t, h=0): s.oc[max(0, i - 4):i + n + 9] = True; s.f.append([t, i, n, round(float(h), 2)]); s.bank[i:i + n] *= .3
    def mesa(s, i, h, sobe=7, topo=7, desce=9, vao=False):
        t = np.arange(sobe + topo + desce + 1) * 1.; u = np.clip(t / sobe, 0, 1); y = h * (u ** 1.75); d = np.clip((t - sobe - topo) / desce, 0, 1); y = np.where(t > sobe + topo, h * (1 - ss(0, 1, d) * 1), y)
        if vao: m = (t > sobe + .4) & (t < sobe + topo - .8); y = np.where(m, h * .12, y); y = np.where((t >= sobe + topo - .8) & (t <= sobe + topo), h * .98, y)
        s.dl[i:i + len(t)] += y; s.w[i:i + len(t)] = np.maximum(s.w[i:i + len(t)], 2.7); s.ocupa(i, len(t), 'vao' if vao else 'mesa', h)
    def drop(s, i, h, sub=18): s.dl[i:i + sub] += h * ss(0, 1, np.arange(sub) / (sub - 1.)); s.dl[i + sub:i + sub + 1] += h * .25; s.ocupa(i, sub + 10, 'drop', h)
    def rolos(s, i, q, h, l): n = q * l; t = np.arange(n) / l; s.dl[i:i + n] += h * (.5 - .5 * np.cos(t * 2 * np.pi)); s.ocupa(i, n, 'rolos', h)
    def trecho(s, i, n, t, amp, sup=None): s.bump[i:i + n] = np.maximum(s.bump[i:i + n], amp * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / 4)); s.ocupa(i, n, t, amp); s.sup[i:i + n] = s.sup[i:i + n] if sup is None else sup
    def lancar(s, plano, ate=None):
        """plano: lista (tipo, args) colocada em ordem nos trechos livres"""
        i = 26; falta = []
        for t, a in plano:
            L = dict(mesa=lambda: sum(a[1:4]) + 3, vao=lambda: sum(a[1:4]) + 3, drop=lambda: 30, rolos=lambda: a[0] * a[2], pedras=lambda: a[0], raizes=lambda: a[0], lama=lambda: a[0], esp=lambda: 0)[t](); km = .05 if t in ('pedras', 'raizes', 'lama') else .024
            if t == 'esp': i += a[0]; continue
            j = i
            while j < s.n - L - 34 and not s.livre(j, L, km): j += 1
            if j >= s.n - L - 34: falta.append(t); continue
            if t == 'mesa': s.mesa(j, *a)
            elif t == 'vao': s.mesa(j, *a, vao=True)
            elif t == 'drop': s.drop(j, *a)
            elif t == 'rolos': s.rolos(j, *a)
            elif t == 'pedras': s.trecho(j, a[0], 'pedras', a[1], a[2] if len(a) > 2 else None)
            elif t == 'raizes': s.trecho(j, a[0], 'raizes', a[1])
            elif t == 'lama': s.trecho(j, a[0], 'lama', .03, 5)
            i = j + L + 6
        print(f'  {s.id}: {s.n * s.ds:.0f} m, desnivel {s.base[0] - s.base[-1]:.0f} m, media {100 * (s.base[0] - s.base[-1]) / (s.n * s.ds):.0f}%, {len(s.f)} elementos, nao coube {falta}', flush=True)
    def fim(s, bl=9.):
        t = s.P[::3]; dd = np.hypot(t[:, None, 0] - t[None, :, 0], t[:, None, 1] - t[None, :, 1]); ii = np.arange(len(t)); dd[np.abs(ii[:, None] - ii[None]) < 14] = 99; print('   dist minima entre pernas %.1f' % dd.min(), 'curva max %.2f' % np.abs(s.k).max())
        s.y = s.base + s.dl; s.dist = carimbar(s.P, s.base, float(s.w.max()) + .6, bl); PISTAS[s.id] = s
def pico(cx, cz, r): a = (slice(int((cz - r) / CEL), int((cz + r) / CEL)), slice(int((cx - r) / CEL), int((cx + r) / CEL))); i = np.unravel_index(h[a].argmax(), h[a].shape); return ((i[1] + a[1].start + .5) * CEL, (i[0] + a[0].start + .5) * CEL)
def dh(id, a, b, alvo, tol, larg, sup, vel, via=None, sig=9., passo=24, onda=0., **k):
    pts = [a] + (via or []) + [b]; P = np.concatenate([rota(pts[i], pts[i + 1], alvo, tol, passo=passo, seed=len(id) * 7 + i)[(1 if i else 0):] for i in range(len(pts) - 1)]); P = suave(P, 1., 2, sig)
    if onda: s = np.arange(len(P)); d = np.gradient(P, axis=0); nrm = np.stack([-d[:, 1], d[:, 0]], 1); nrm /= np.linalg.norm(nrm, axis=1, keepdims=True); P = P + nrm * (onda * np.sin(s / 11.) * np.clip(np.minimum(s, s[::-1]) / 40, 0, 1) * (.6 + .4 * np.sin(s / 67.)))[:, None]; P = reamostra(ndi.gaussian_filter1d(P, 2.2, axis=0, mode='nearest'), 1.)
    return Pista(id, P, larg, sup, vel, **k)
print('pistas:', flush=True)
E_ = {}
p = dh('escola', (2230, 2090), (2085, 2215), .07, .08, 2.3, 3, 9, sig=8, onda=1.2, plano=(8, 14)); p.lancar([('rolos', (3, .45, 7)), ('mesa', (.8, 6, 4, 7)), ('raizes', (10, .05))]); p.fim()
a = pico(720, 1560, 220); p = dh('brasil', a, (1180, 1800), .205, .06, 2.0, 4, 11, via=[(850, 1340), (1050, 1500)], sig=9, onda=2.0); p.lancar([('raizes', (18, .09)), ('mesa', (1.2, 7, 5, 8)), ('lama', (26,)), ('drop', (1.1,)), ('rolos', (4, .55, 8)), ('raizes', (22, .10)), ('vao', (1.4, 7, 6, 9)), ('lama', (30,)), ('mesa', (1.5, 8, 7, 9)), ('drop', (1.4,)), ('pedras', (18, .10)), ('mesa', (1.6, 8, 8, 10)), ('rolos', (3, .6, 8)), ('mesa', (1.8, 8, 9, 11))]); p.fim()
a = pico(760, 560, 260); p = dh('ness', a, (1290, 1010), .19, .06, 2.2, 13, 12, via=[(930, 760), (1130, 700)], sig=10, onda=1.6); p.lancar([('pedras', (30, .13, 6)), ('drop', (1.2,)), ('pedras', (34, .15, 15)), ('rolos', (3, .6, 9)), ('drop', (1.6,)), ('pedras', (26, .14, 6)), ('lama', (28,)), ('raizes', (24, .1)), ('esp', (30,)), ('mesa', (1.7, 8, 8, 10)), ('mesa', (1.9, 8, 9, 11)), ('vao', (1.8, 8, 9, 11)), ('mesa', (2.1, 9, 10, 12)), ('mesa', (2.3, 9, 12, 13))]); p.fim()
a = pico(1830, 560, 230); p = dh('black', a, (2010, 1200), .23, .06, 1.9, 3, 10.5, via=[(1590, 690), (1860, 900)], sig=8, onda=2.2); p.lancar([('raizes', (26, .12)), ('drop', (1.3,)), ('pedras', (22, .13, 6)), ('raizes', (30, .13)), ('drop', (1.7,)), ('lama', (24,)), ('raizes', (28, .13)), ('mesa', (1.4, 7, 6, 9)), ('drop', (1.5,)), ('pedras', (26, .15, 6)), ('raizes', (30, .12)), ('vao', (1.7, 8, 7, 10)), ('drop', (1.9,)), ('mesa', (1.8, 8, 8, 11))]); p.fim()
a = pico(2560, 420, 260); p = dh('mega', a, (2330, 1500), .215, .06, 3.0, 9, 14, via=[(2230, 560), (2520, 800), (2250, 960), (2500, 1180), (2290, 1290)], sig=14, onda=1.4); nv = p.base > 455; p.sup[:] = np.where(nv, 9, np.where(p.base > 300, 13, 3)); p.w[nv] += 1.6; p.lancar([('rolos', (5, .8, 13)), ('drop', (1.5,)), ('rolos', (4, .7, 12)), ('mesa', (1.8, 9, 9, 12)), ('pedras', (34, .13, 6)), ('drop', (1.6,)), ('pedras', (28, .13, 6)), ('mesa', (1.7, 8, 8, 11)), ('rolos', (4, .6, 10)), ('raizes', (30, .11)), ('lama', (34,)), ('drop', (1.4,)), ('mesa', (1.8, 8, 9, 11)), ('raizes', (28, .1)), ('lama', (30,)), ('mesa', (2., 9, 10, 12)), ('mesa', (2., 9, 10, 12))]); p.fim()
a = pico(3420, 1060, 230); p = dh('whis', a, (3010, 1560), .15, .05, 2.8, 3, 12.5, sig=13, onda=0.); p.lancar([('rolos', (3, .6, 9))] + [('mesa', (1.5 + .09 * (i % 6), 8, 7 + i % 4, 10 + i % 3)) for i in range(9)] + [('vao', (2., 9, 9, 12))] + [('mesa', (1.8 + .1 * (i % 5), 9, 9 + i % 3, 12)) for i in range(9)]); p.fim()
a = pico(3480, 2820, 260); p = dh('utah', a, (3010, 3270), .27, .08, 2.2, 7, 12, sig=9, onda=1.2, alis=12.); p.lancar([('drop', (2.4,)), ('mesa', (1.9, 8, 8, 11)), ('drop', (3.2,)), ('vao', (2.4, 9, 13, 13)), ('drop', (2.8,)), ('mesa', (2.3, 9, 10, 12)), ('drop', (3.6,)), ('vao', (2.6, 9, 15, 14)), ('drop', (2.4,)), ('mesa', (2.4, 9, 11, 13))]); p.fim()
a = pico(1240, 3180, 90); p = dh('santos', a, (1420, 3390), .24, .05, 1.75, 14, 8.5, sig=5, onda=0., passo=16, alis=9., plano=(9, 40)); s_ = p; i = 22; esc = []
while i < p.n - 60:
    L = int(rng.integers(16, 30)); esc.append((i, L)); p.f.append(['escada', i, L, 0]); i += L + int(rng.integers(6, 11))
p.lancar([('esp', (16,)), ('mesa', (1.2, 6, 5, 8)), ('drop', (1.3, 10)), ('esp', (20,)), ('mesa', (1.5, 6, 7, 9)), ('drop', (1.5, 10)), ('mesa', (1.6, 7, 8, 10))]); p.sup[-46:] = 12; p.escada = [e for e in esc if not any(f[0] != 'escada' and f[1] - 3 < e[0] + e[1] and e[0] < f[1] + f[2] + 3 for f in p.f)]; p.f = [f for f in p.f if f[0] != 'escada'] + [['escada', a_, b_, 0] for a_, b_ in p.escada]; p.fim(5.)
# circuito XC (fechado)
C = [(1290, 2290), (1190, 2230), (1040, 2270), (930, 2390), (960, 2540), (1080, 2600), (1150, 2510), (1090, 2420), (1180, 2370), (1300, 2420), (1390, 2370)]; P = np.concatenate([rota(C[i], C[(i + 1) % len(C)], None, .16, passo=8, seed=50 + i)[:-1] for i in range(len(C))]); P = np.concatenate([P[-8:], P, P[:8]]); Q_ = suave(P, 1., 2, 9.); i0 = np.argmin(np.hypot(*(Q_[:200] - C[0]).T)); d_ = np.hypot(*(Q_ - Q_[i0]).T); d_[:len(Q_) // 2] = 1e9; i1 = np.argmin(d_); Q_ = Q_[i0:i1 + 1]; Q_ = reamostra(np.concatenate([Q_, Q_[:1]]), 1.)
p = Pista('araxa', Q_, 2.4, 4, 9, alis=10., fecha=True, plano=(0, 0)); p.oc[:30] = p.oc[-30:] = True; p.base[-14:] = np.linspace(p.base[-14], p.base[0], 14); p.lancar([('rolos', (3, .5, 8)), ('pedras', (20, .09, 6)), ('mesa', (.9, 6, 4, 8)), ('raizes', (16, .06)), ('drop', (.8, 12)), ('lama', (22,)), ('mesa', (1.1, 7, 5, 8)), ('pedras', (18, .09, 6)), ('rolos', (3, .5, 8))]); p.fecha = True; p.fim(7.)
# ================================================================ estradas (asfalto/terra) da vila ate cada base e trilhas de subida
if len(sys.argv) > 3: raise SystemExit
ev = np.zeros((N, N))
for q in PISTAS.values(): ev += 5 * (q.dist < 14)
OFI = (2075, 2330); EST = []; 
def estrada(nome, a, b, w, sup, tol, passo=16, sig=26, H=None):
    P = suave(rota(a, b, None, tol, passo=passo, margem=420, evita=ev, ruido=.25, seed=len(EST) + 3), 4., 3, sig); y = ndi.gaussian_filter1d(amostra(h, P[:, 0], P[:, 1]), 5, mode='nearest'); y = np.maximum(y, 2.2); EST.append([nome, P, y, w, sup])
fimP = {k: tuple(v.P[-1] + (v.P[-1] - v.P[-8]) / 7 * 16) if not getattr(v, 'fecha', 0) else tuple(v.P[0]) for k, v in PISTAS.items()}
# ruas da vila
for nm, a, b in (('rua', (1900, 2330), (2250, 2330)), ('rua', (2060, 2170), (2060, 2500)), ('rua', (1920, 2430), (2230, 2430)), ('rua', (1960, 2240), (2190, 2240)), ('rua', (1960, 2240), (1920, 2430)), ('rua', (2190, 2240), (2230, 2430))): P = reamostra(np.array([a, b], float), 4.); EST.append([nm, P, ndi.gaussian_filter1d(amostra(h, P[:, 0], P[:, 1]), 5, mode='nearest'), 3.6, 12])
R = [('araxa', (1900, 2330), 3.4, 11), ('brasil', (1920, 2300), 3.0, 3), ('ness', (1960, 2240), 3.2, 11), ('black', (2060, 2170), 3.4, 11), ('mega', (2060, 2170), 3.0, 13), ('whis', (2190, 2240), 3.4, 11), ('utah', (2250, 2330), 3.4, 11), ('santos', (2060, 2500), 3.6, 11), ('escola', (2060, 2170), 1.8, 3)]
for k, a, w, s in R: estrada('para_' + k, a, fimP[k], w, s, .10 if k != 'escola' else .15)
for a, b, w, s in (('araxa', 'santos', 2.2, 3), ('brasil', 'ness', 2., 3), ('black', 'mega', 2., 13), ('mega', 'whis', 2.2, 13), ('whis', 'utah', 2.6, 3)): estrada('liga', fimP[a], fimP[b], w, s, .13)
for k in ('brasil', 'ness', 'black', 'whis', 'utah', 'santos'): estrada('sobe_' + k, fimP[k], tuple(PISTAS[k].P[0]), 1.5 if k != 'santos' else 2.6, 12 if k == 'santos' else 13, .17, passo=8, sig=12)
dist = np.full((N, N), 1e9)
for nm, P, y, w, s in EST: dist = np.minimum(dist, carimbar(P, y, w + 1., 9.) - w)
for q in PISTAS.values(): q.dist = carimbar(q.P, q.base, float(q.w.max()) + .6, 7. if q.id != 'santos' else 4.)       # pistas por ultimo: mandam nas estradas
print('estradas', sum(len(e[1]) * 4 for e in EST) / 1000, 'km', flush=True)
dtri = np.min([q.dist for q in PISTAS.values()], 0)
# ================================================================ saida
lo, hi = -40., 860.; q16 = np.round((h - lo) / (hi - lo) * 65535).clip(0, 65535).astype(np.uint16); d = np.diff(q16.astype(np.int32), axis=1, prepend=0).astype(np.int16); blob = np.concatenate([(d.view(np.uint16) & 255).astype(np.uint8).ravel(), (d.view(np.uint16) >> 8).astype(np.uint8).ravel()])
# oclusao de horizonte grosseira (AO) e umidade
ao = np.clip(1 - np.maximum(ndi.gaussian_filter(h, 10) - h, 0) / 26, .45, 1); lp = ndi.gaussian_filter(h, 5) - h; umid = np.clip(.35 + lp / 8 + .3 * fbm(120, 99), 0, 1)
raw = blob.tobytes() + B.tobytes() + (dens * 255).astype(np.uint8).tobytes() + (ao * 255).astype(np.uint8).tobytes() + (umid * 255).astype(np.uint8).tobytes(); z = zlib.compress(raw, 9); open(OUT + '/mundo.bin', 'wb').write(z); print('mundo.bin', len(z) // 1024, 'KB')
r2 = lambda a, n=2: [round(float(v), n) for v in a]
J = dict(n=N, cel=CEL, lo=lo, hi=hi, lago=[2790, 1720, 430, LAGO], vila=list(VILA), oficina=list(OFI), pistas={}, estradas=[])
for k, q in PISTAS.items(): J['pistas'][k] = dict(ds=q.ds, x=r2(q.P[:, 0]), z=r2(q.P[:, 1]), y=r2(q.y), b=r2(q.base), w=r2(q.w), k=r2(q.bank), s=[int(v) for v in q.sup], r=r2(q.bump, 3), f=q.f, fecha=bool(getattr(q, 'fecha', 0)), fim=r2(fimP[k]))
for nm, P, y, w, s in EST: J['estradas'].append(dict(n=nm, x=r2(P[:, 0], 1), z=r2(P[:, 1], 1), y=r2(y), w=w, s=int(s)))
json.dump(J, open(OUT + '/mundo.json', 'w'), separators=(',', ':'))
# ================================================================ mapa ilustrado (UI) + previa
from PIL import Image, ImageDraw
K = 2; H2 = ndi.zoom(h, K, order=1); gz, gx = np.gradient(ndi.gaussian_filter(H2, 1), CEL / K); n = np.stack([-gx, np.ones_like(gx), -gz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.array([-.55, .62, -.56]); L /= np.linalg.norm(L); sh = np.clip(n @ L, 0, 1)
cor = np.array([[134, 156, 88], [58, 104, 62], [186, 128, 74], [132, 126, 84], [104, 138, 84], [232, 238, 244], [62, 106, 74], [206, 128, 80], [196, 184, 140], [176, 168, 140]], float); C_ = np.stack([ndi.gaussian_filter(cor[B][..., i], 3) for i in range(3)], -1); C_ = np.stack([ndi.zoom(C_[..., i], K, order=1) for i in range(3)], -1); dn = ndi.zoom(ndi.gaussian_filter(dens, 1), K, order=1)[..., None]; C_ = C_ * (1 - .42 * dn) + np.array([30, 58, 40]) * .42 * dn; rk = ss(.75, 1.3, np.hypot(gx, gz))[..., None]; C_ = C_ * (1 - .5 * rk) + 120 * .5 * rk; C_ = C_ * (.42 + .82 * sh[..., None])
ag = (H2 < .3) | ((H2 < LAGO) & (np.hypot(ndi.zoom(X, K, order=1) - 2790, ndi.zoom(Z, K, order=1) - 1720) < 560)); pr = np.clip(-H2 / 16, 0, 1)[..., None]; C_ = np.where(ag[..., None], np.array([74, 138, 150]) * (1 - pr * .45), C_); cv = np.abs(((H2 / 40) + .5) % 1 - .5) * 40 / np.maximum(np.hypot(gx, gz) * (CEL / K), .08); C_ = np.where((cv < .5)[..., None] & ~ag[..., None], C_ * .84, C_)
im = Image.fromarray(np.clip(C_, 0, 255).astype(np.uint8)); im = im.resize((N * K, N * K)); dr = ImageDraw.Draw(im); e = K / CEL
for nm, P, y, w, s in sorted(EST, key=lambda a: a[4] in (11, 12)):
    pts = [(a * e, b * e) for a, b in P]; f = s in (11, 12); dr.line(pts, fill=(40, 36, 30), width=6 if f else 4, joint='curve'); dr.line(pts, fill=(238, 226, 196) if f else (196, 160, 116), width=4 if f else 2, joint='curve')
im.save(OUT + '/mapa.webp', quality=82, method=5); im.resize((1100, 1100), Image.LANCZOS)
if len(sys.argv) > 2:
    for k, q in PISTAS.items(): dr.line([(a * e, b * e) for a, b in q.P], fill=(255, 70, 20), width=5)
    im.resize((1200, 1200), Image.LANCZOS).save(sys.argv[2])
