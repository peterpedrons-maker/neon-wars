"""ENFEITES: peças pequenas que se põem num corpo pronto (usa c, X, hd, pesc, olho, cint, eb, ep, br, pn, cab do corpo atual). Executado no fim de detalhe em gente.py.
mechas/barba_ = cabelo em mechas que balançam; farrapo = tira de pano pendente; brota = cracas, cristais, rebites sobre a pele ou a roupa; fivela, bolsa, corda_, remendos, rasga."""
INTEIRO = 9999
def _w(col, n, m=None): W = np.zeros((n, len(B) + NPEN)); W[:, col] = 1 if m is None else m; return W
def _peso_perto(V, k=4): return np.pad(W0[corpo_mask][_KD(c.P[corpo_mask]).query(V, k=k)[1]].mean(1), ((0, 0), (0, NPEN)))
def fita_(P, w, e, N, afina=1.0, chata=True):
    """tira seguindo os pontos P (m x 3): w = meia largura, e = altura do lombo, N = para fora. Três lados: borda, lombo, borda"""
    P = np.asarray(P, float); m = len(P); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True) + 1e-9; N = np.broadcast_to(N, P.shape); L = np.cross(T_, N); L /= np.linalg.norm(L, axis=1, keepdims=True) + 1e-9; N_ = np.cross(L, T_); t = np.linspace(0, 1, m); q = np.where(t < .25, 1 - .45 * (1 - t / .25) * (afina > .85), 1 - np.maximum(t - .25, 0) / .75 * afina)[:, None]; q = np.maximum(q, .05)
    V = np.stack([P - L * w * q - N_ * e * .3 * q, P + N_ * e * q, P + L * w * q - N_ * e * .3 * q], 1).reshape(-1, 3); F = []
    for i in range(m - 1):
        for k in range(3): a, b, d, f = i * 3 + k, i * 3 + (k + 1) % 3, (i + 1) * 3 + (k + 1) % 3, (i + 1) * 3 + k; F += [[a, b, d], [a, d, f]]
    F += [[0, 2, 1]]; F = np.array(F); a = V[F]; n = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); s = ((a.mean(1) - P[np.minimum(F.min(1) // 3, m - 1)]) * n).sum(1)
    return V, F if s.mean() > 0 else F[:, ::-1], t
def _cresce(p0, comp, passo, fora, cai, surf, sN, tree, seed):
    """caminho de uma mecha: escorre pela cabeça e pelos ombros sem entrar neles, depois cai"""
    p = p0.copy(); P = [p.copy()]; r = np.random.default_rng(seed); vento = r.normal(size=3) * .10; d = None
    for _ in range(int(comp / passo)):
        dist, j = tree.query(p); n = sN[j]; g = np.array([0, -1., 0]) + cai + vento; g = g - n * min(0, g @ n) if dist < fora * 2.4 else g; g /= np.linalg.norm(g) + 1e-9; d = g if d is None else d * .45 + g * .55; p = p + d / (np.linalg.norm(d) + 1e-9) * passo; dist, j = tree.query(p); h = (p - surf[j]) @ sN[j]
        if h < fora: p = p + sN[j] * (fora - h)
        P.append(p.copy())
    return np.array(P)
def _sup(): m = corpo_mask; return c.P[m], c.N[m], _KD(c.P[m])
def _espalha(Q, n, seed): # pontos bem espaçados
    r = np.random.default_rng(seed); i = [int(r.integers(len(Q)))]; d = np.linalg.norm(Q - Q[i[0]], axis=1)
    while len(i) < n: j = int(d.argmax()); i.append(j); d = np.minimum(d, np.linalg.norm(Q - Q[j], axis=1))
    return np.array(i)
def mechas(cor, n=26, comp=.22, w=.017, f=.03, ate=.06, base=True, seed=3, fora=.012, baixo=-.02, mole=1., tras=.35, solto=True, passo=.042, cone=.9, falha=0., testa=.12):
    """cabelo de verdade: casco fino pintado + mechas que saem do couro e escorrem. As pontas balançam em três partes (esquerda, direita, nuca)"""
    S_, N_, t = _sup(); casco = corpo_mask & (W0[:, 3] + cab > .35) & ((X[:, 2] < hd[2] + f) | (y > olho[0, 1] + ate)) & (y > hd[1] + baixo); base and c.casca(casco, .010, cor, 160, 3)
    Q = X[casco]; i = _espalha(Q, n, seed); r = np.random.default_rng(seed); cols = None
    if solto and comp > .10:
        r0 = [hd + [s * .085, .015, -.02] for s in (1, -1)] + [hd + [0, .01, -.095]]; cols = [c.solto('head', q, [0, -max(.12, comp * .7), 0], mole, cone) for q in r0]
    for k, j in enumerate(i):
        if r.random() < falha: continue
        p = Q[j]; al = (p[1] - hd[1]) / .2; P = _cresce(p + c.N[casco][j] * .004, comp * r.uniform(.72, 1.12) * (1 + .35 * lim(al)), passo, fora, np.array([np.sign(p[0]) * (1.5 if p[2] > hd[2] + .035 and r.random() > testa else .16), 0, -tras * lim((p[2] - hd[2] + .10) * 9)]), S_, N_, t, seed * 100 + k); V, F, s = fita_(P, w * r.uniform(.75, 1.15), .009, c.N[casco][j] if al > .5 else np.array([p[0], 0, p[2] - hd[2]]) + 1e-3, .92)
        W = _w(ib('head'), len(V))
        if cols: s4 = np.repeat(s, 3); yy = V[:, 1]; m = d8liso_((hd[1] + .045 - yy) / .11); a = np.array([lim(V[:, 0] / .06), lim(-V[:, 0] / .06), np.full(len(V), .0)]); a[2] = 1 - a[0] - a[1]; a = a ** 1.0; W[:, ib('head')] = 1 - m; [W.__setitem__((slice(None), cc), m * aa) for cc, aa in zip(cols, a)]
        c.L.append((V, F, W, cor, INTEIRO, None))
def barba_(cor, n=11, comp=.13, w=.017, seed=5, mole=.8, topo=.055, larg=.075, solto=True):
    """barba em mechas, presa no queixo; a ponta balança"""
    S_, N_, t = _sup(); m = corpo_mask & (cab > .5) & (y < olho[0, 1] - topo) & (y > olho[0, 1] - .135) & (X[:, 2] > hd[2] + .025) & (np.abs(X[:, 0]) < larg) & (c.N[:, 2] > -.1); Q = X[m]; i = _espalha(Q, n, seed); r = np.random.default_rng(seed); col = c.solto('head', [0, olho[0, 1] - .10, hd[2] + .07], [0, -max(.10, comp * .8), .02], mole, .6) if solto and comp > .09 else None; y0 = olho[0, 1] - .10
    for k, j in enumerate(i):
        p = Q[j]; ce = 1 - abs(p[0]) / larg; P = _cresce(p + c.N[m][j] * .003, comp * r.uniform(.7, 1.1) * (.55 + .6 * ce), .024, .008, np.array([-np.sign(p[0]) * .15, 0, .30]), S_, N_, t, seed * 100 + k); V, F, s = fita_(P, w * r.uniform(.8, 1.15), .009, np.array([p[0] * .6, 0, .1]), .9); W = _w(ib('head'), len(V))
        if col: q = d8liso_((y0 - V[:, 1]) / .09); W[:, ib('head')] = 1 - q; W[:, col] = q
        c.L.append((V, F, W, cor, INTEIRO, None))
def sobranc(cor, w=.0052, e=.006, alto=.020, raiva=.25):
    for s in (0, 1):
        o = olho[s]; sg = np.sign(o[0]); q = np.linspace(-1, 1, 5); P = np.stack([o[0] + sg * q * .021, o[1] + alto + q * raiva * .016 - q * q * .004, np.full(5, 0.)], 1); S_, N_, t = _sup(); P[:, 2] = S_[_KD(S_[:, :2]).query(P[:, :2], k=6)[1]][..., 2].max(1) + .001; V, F, _ = fita_(P, w, e, np.array([0, 0, 1.]), .75); c.L.append((V, F, _w(ib('head'), len(V)), cor, INTEIRO, None))
def farrapo(p, comp, w, cor, osso='hips', n=5, mole=1.1, cone=.8, col=None, d=(0, -1, 0), ponta=.35, N=None, e=.006, seed=0):
    """tira de pano, corda ou couro pendurada em p; devolve a coluna para outras tiras balançarem junto"""
    p = np.asarray(p, float); d = np.asarray(d, float); d = d / np.linalg.norm(d); r = np.random.default_rng(seed); N = np.array([p[0], 0, p[2] - c.R[ib(osso)][2]]) if N is None else np.asarray(N, float); N = N / (np.linalg.norm(N) + 1e-9); q = np.linspace(0, 1, n); P = p + d * comp * q[:, None] + N * (np.sin(q * 5 + r.uniform(0, 6)) * .010 * q)[:, None]; col = c.solto(osso, p, d * comp, mole, cone) if col is None else col; V, F, s = fita_(P, w, e, N, ponta); m = d8liso_(np.repeat(q, 3) * 3.); W = _w(ib(osso), len(V), 1 - m); W[:, col] = m; c.L.append((V, F, W, cor, INTEIRO, None)); return col
def brota(sel, n, perfil, cor, esc=(.7, 1.3), lados=6, seed=1, fundo=.004, junto=0, torto=.35, extra=0.):
    """cracas, cristais, rebites, espinhos: sólidos pequenos na superfície, virados para fora. junto > 0 = em cachos"""
    q = np.where(sel & corpo_mask)[0]; r = np.random.default_rng(seed); A = X[q]
    if junto: ce = _espalha(A, max(1, n // junto), seed); t = _KD(A); i = np.concatenate([t.query(A[z], k=min(len(A), junto * 5))[1][r.permutation(min(len(A), junto * 5))[:junto]] for z in ce])
    else: i = _espalha(A, n, seed)
    VV, FF, o = [], [], 0; WW = []
    for j in i:
        k = q[j]; nn = c.N[k] + r.normal(size=3) * torto; nn /= np.linalg.norm(nn); s = np.cross([.3, .2, .9], nn); s /= np.linalg.norm(s); M = np.stack([s, nn, np.cross(s, nn)], 1); V, F = torno(perfil, lados); z = r.uniform(*esc); V = (V * z) @ M.T + X[k] + c.N[k] * (extra - fundo); VV.append(V); FF.append(F + o); o += len(V); w = np.zeros(len(B) + NPEN); w[:len(B)] = W0[k]; WW.append(np.broadcast_to(w, (len(V), len(w))))
    if not VV: return
    c.L.append((np.concatenate(VV), np.concatenate(FF), np.concatenate(WW), cor, INTEIRO, None))
CRACA = [(.020, 0), (.013, .014), (.008, .019), (.005, .008)]; REBITE = [(.0115, 0), (.009, .007), (0, .010)]; CRISTAL = [(.011, 0), (.013, .028), (0, .048)]; ESPINHO = [(.010, 0), (.006, .022), (0, .046)]; BOLHA = [(.016, 0), (.014, .008), (0, .014)]
def caixa_(p, h, cor, osso, R=None, col=None):
    h = np.asarray(h, float); V = np.array([[x, y_, z] for x in (-1, 1) for y_ in (-1, 1) for z in (-1, 1)]) * h; F = np.array([[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [0, 2, 6], [0, 6, 4], [1, 5, 7], [1, 7, 3]]); V = V @ (np.eye(3) if R is None else R).T + np.asarray(p, float); c.L.append((V, F, _w(ib(osso) if col is None else col, 8), cor, INTEIRO, None))
def _frente(yy, x=0., f=.02, lado=1, faixa=.02): # z da superfície do corpo à altura yy
    m = corpo_mask & (np.abs(y - yy) < faixa) & (np.abs(X[:, 0] - x) < .035) & (eb < .3) & (X[:, 2] * lado > c.R[ib('spine')][2] * lado); return (X[m][:, 2].max() if lado > 0 else X[m][:, 2].min()) + f * lado if m.any() else .12 * lado
def fivela(cor, yy=None, x=0., f=.036, t=.030, osso='hips'):
    yy = cint - .01 if yy is None else yy; z = _frente(yy, x, f)
    for dx, dy, hx, hy in ((0, t * .8, t, .006), (0, -t * .8, t, .006), (t, 0, .006, t * .8), (-t, 0, .006, t * .8), (.004, 0, t * .7, .004)): caixa_([x + dx, yy + dy, z], [hx, hy, .006], cor, osso)
def bolsa(a, cor, yy=None, k=1., osso='hips', aba=None):
    """bolsinha de couro no cinto, no ângulo a (0 = frente), que balança um pouco"""
    yy = cint - .02 if yy is None else yy; m = corpo_mask & (np.abs(y - yy) < .02) & (eb < .1); cm = (X[m].max(0) + X[m].min(0)) / 2; e = np.ptp(X[m], axis=0) / 2 + .03; p = np.array([cm[0] + np.sin(a) * e[0], yy, cm[2] + np.cos(a) * e[2]]); col = c.solto(osso, p, [0, -.12 * k, 0], .5, .45); R = rot(np.array([0, 1., 0]), a); V, F = sub(*torno([(0, -.105), (.036, -.098), (.046, -.055), (.036, -.012), (.022, 0), (0, .002)], 8, ez=.62), 1); c.L.append(((V * k) @ R.T + p + [np.sin(a) * .018, 0, np.cos(a) * .018], F, _w(col, len(V)), cor, 60, None)); caixa_(p + np.array([np.sin(a), 0, np.cos(a)]) * .046 * k + [0, -.032 * k, 0], [.030 * k, .028 * k, .006], aba or cor, osso, R, col); return col
def corda_(P, r, cor, osso=None, pesos=None, lados=5):
    P = np.asarray(P, float); V, F, s = fita_(P, r, r, np.array([.31, .2, .93]), 0.); W = _w(ib(osso), len(V)) if osso else (_peso_perto(V) if pesos is None else pesos(V)); c.L.append((V, F, W, cor, INTEIRO, None))
def anel_corpo(yy, r, cor, giros=1, f=.02, osso=None, sel=None, incl=0., n=22): # corda enrolada em volta do corpo
    m = corpo_mask & (np.abs(y - yy) < .025) & (eb < .1) if sel is None else sel; cm = (X[m].max(0) + X[m].min(0)) / 2; e = np.ptp(X[m], axis=0) / 2 + f; a = np.linspace(0, 2 * np.pi * giros, n * giros + 1); corda_(np.stack([cm[0] + np.sin(a) * e[0], yy + a / (2 * np.pi) * r * 2.1 - giros * r + np.sin(a) * incl, cm[2] + np.cos(a) * e[2]], 1), r, cor, osso)
def remendos(f, n=7, seed=1, tam=.045, cores=((1.5, 1.25, 1.0), (.62, .62, .66), (1.2, 1.3, 1.35))):
    """retalhos costurados sobre um pano"""
    r = np.random.default_rng(seed); m = np.where(corpo_mask & (cab < .1))[0]; L = X[m[_espalha(X[m], n, seed)]]; T_ = r.uniform(.7, 1.3, n) * tam; A = r.uniform(-.5, .5, n)
    def g(p, nn, q):
        a = f(p, nn, q)
        for k in range(n):
            d = p - L[k]; h = np.sign(d[:, 0]) * np.hypot(d[:, 0], d[:, 2]); u = h * np.cos(A[k]) + d[:, 1] * np.sin(A[k]); v = -h * np.sin(A[k]) + d[:, 1] * np.cos(A[k]); perto = np.linalg.norm(d, axis=1) < T_[k] * 1.6; e = np.maximum(np.abs(u), np.abs(v)) / T_[k]; i = perto & (e < 1); a = np.where(i[:, None], a * np.array(cores[k % len(cores)]), a); bo = perto & (np.abs(e - 1) < .13); a = np.where((bo & (((u + v) * 70) % 1 < .5))[:, None], a * .30, np.where(bo[:, None], a * 1.35 + .05, a))
        return a
    return g
def listra(f, k, larg, cor, eixo=1): return lambda p, n, q: np.where((np.abs((p[:, eixo] * k) % 1 - .5) < larg)[:, None], np.array(cor) * np.ones_like(p), f(p, n, q))
def rasga(V, F, h=.10, seed=4, a=7):
    """barra comida: some com as faces abaixo de uma linha torta"""
    y0 = V[:, 1].min(); an = np.arctan2(V[:, 0], V[:, 2]); q = np.stack([np.sin(an), np.cos(an), an * 0], 1); L = y0 + h * lim(.5 + _ondas(q, a * .5, seed) * 1.6 + _ondas(q, a * 1.7, seed + 1) * .9); return F[(V[F].mean(1)[:, 1] > L[F].mean(1))]
def rasga_ultima(h=.10, seed=4, a=7): V, F, W, cr, tr, u = c.L[-1]; V, F2 = sub(V, F, 1); W = np.asarray(W)[_KD(c.L[-1][0]).query(V)[1]]; c.L[-1] = (V, rasga(V, F2, h, seed, a), W, cr, tr, u)

fioC = lambda k: (lambda p, n, q: np.array(k) * lim(.80 + .42 * np.sin(p[:, 0] * 250 + p[:, 2] * 230) + .3 * _ondas(p, 42, 3))[:, None])
couroC = lambda k=1.: (lambda p, n, q: np.array([.40, .26, .16]) * k * lim(.8 + .5 * ruido(p, 60, 61))[:, None])
ferroC = lambda k=1.: (lambda p, n, q: tri3(ferr, p, n, 4) * [.95, .96, 1.0] * k)
latao = lambda p, n, q: np.array([.74, .56, .26]) * lim(.85 + .5 * ruido(p, 50, 7))[:, None]
osseo = lambda p, n, q: tri3(coral, p, n, 5) * [1.05, 1.02, .92]
panoC = lambda k, a=16: (lambda p, n, q: tri3(pano, p, n, 3.) * np.array(k) * lim(.95 + d8dobras_(p * [3, .5, 3], a) * .9)[:, None])
lisoC = lambda k: (lambda p, n, q: np.array(k) * lim(.92 + d8dobras_(p * [3, .5, 3], 15) * .7 + ruido(p, 60, 4) * .15)[:, None])
def meio(yy, sel=None): m = corpo_mask & (np.abs(y - yy) < .025) & (eb < .1) if sel is None else sel; return (X[m].max(0) + X[m].min(0)) / 2, np.ptp(X[m], axis=0) / 2
def tiras(yy, L, cor, comp=.28, w=.036, f=.03, osso='hips', mole=1.1, cone=.8, ponta=.35, n=5): # L = ângulos (0 = frente); vizinhas a menos de 40 graus balançam juntas
    cm, e = meio(yy); ult = None
    for i, a in enumerate(L):
        a = np.radians(a); p = [cm[0] + np.sin(a) * (e[0] + f), yy, cm[2] + np.cos(a) * (e[2] + f)]; junto = ult is not None and abs((a - ult[0] + np.pi) % (2 * np.pi) - np.pi) < .75; col = farrapo(p, comp * (1 - .22 * (i % 3) / 2), w * (1 - .2 * (i % 2)), cor, osso, n, mole, cone, ult[1] if junto else None, ponta=ponta, seed=i); ult = (a, col)
def barra_rasgada(h=.10, seed=4, a=7, alto=.30): # come a barra das saias e mantos do corpo
    for i, (V, F, W, cr, tr, u) in enumerate(c.L):
        if u is None and tr < 9000 and np.ptp(V[np.unique(F)][:, 1]) > alto and V[F][:, :, 1].min() < coxa - .10 and np.abs(np.arctan2(V[F].mean(1)[:, 0], V[F].mean(1)[:, 2])).max() > 2.2 and W[:, [0, 13, 16]].sum(1).mean() > .8: V2, F2 = sub(V, F, 1); W2 = np.asarray(W)[_KD(V).query(V2)[1]]; c.L[i] = (V2, rasga(V2, F2, h, seed + i, a), W2, cr, tr, u)
def fileira(yy, xs, cor, r=.010, lado=1, osso=None, f=.014): # botões
    VV, FF, o, WW = [], [], 0, []
    for a, b in ([(x, q) for q in yy for x in xs]): z = _frente(a if False else b, a, f, lado, .018); V, F = torno([(r, -.003), (r * .85, .005), (0, .007)], 6); V = V @ rot(np.array([1., 0, 0]), np.pi / 2 * lado).T + [a, b, z]; VV.append(V); FF.append(F + o); o += len(V)
    V = np.concatenate(VV); c.L.append((V, np.concatenate(FF), _peso_perto(V) if osso is None else _w(ib(osso), len(V)), cor, INTEIRO, None))
def colar(cor, r=.010, n=22, caindo=.10, y0=.0, rx=.085, pingente=None): # contas no pescoço
    ne = c.R[ib('neck')]; a = np.linspace(-np.pi * .82, np.pi * .82, n); VV, FF, o = [], [], 0; S_, N_, t = _sup()
    for q in a:
        p = np.array([np.sin(q) * rx, pesc + y0 - caindo * (np.cos(q) * .5 + .5) ** 1.6, ne[2] + np.cos(q) * rx * .9]); d, j = t.query(p); p = S_[j] + N_[j] * (r + .022); V, F = torno([(0, -r), (r, 0), (0, r)], 5); VV.append(V + p); FF.append(F + o); o += len(V)
    V = np.concatenate(VV); c.L.append((V, np.concatenate(FF), _w(ib('chest'), len(V)), cor, INTEIRO, None)); m = VV[n // 2].mean(0)
    if pingente: caixa_(m - [0, .035, -.004], [.006, .032, .004], pingente, 'chest'); caixa_(m - [0, .026, -.004], [.018, .006, .004], pingente, 'chest')
    return m
def tufos(sel, n, comp, cor, w=.012, seed=6, cai=.55): # pelo: mechas curtas e duras
    q = np.where(sel & corpo_mask)[0]; i = _espalha(X[q], n, seed); r = np.random.default_rng(seed); VV, FF, WW, o = [], [], [], 0
    for j in i:
        k = q[j]; nn = c.N[k]; d = nn * (1 - cai) + [0, -cai, 0] + r.normal(size=3) * .15; d /= np.linalg.norm(d); l = comp * r.uniform(.7, 1.3); P = X[k] + nn * .018 + d * l * np.linspace(-.1, 1, 3)[:, None]; V, F, _ = fita_(P, w, w * .8, nn, .95); VV.append(V); FF.append(F + o); o += len(V); w_ = np.zeros(len(B) + NPEN); w_[:len(B)] = W0[k]; WW.append(np.broadcast_to(w_, (len(V), len(w_))))
    c.L.append((np.concatenate(VV), np.concatenate(FF), np.concatenate(WW), cor, INTEIRO, None))
def volta_ombro(r, cor, giros=2, s=1): # rolo de corda a tiracolo, do ombro s à cintura do outro lado
    ch = c.R[ib('chest')]; ar = c.R[ib('armL' if s > 0 else 'armR')]; S_, N_, t = _sup(); a = np.linspace(0, 2 * np.pi, 27); ce = np.array([0, (pesc + cint) / 2 - .01, ch[2]]); al = np.array([s * (abs(ar[0]) * .62), pesc - ce[1] - .0, -.0]); la = np.array([0, 0, .20])
    for g in range(giros): P = ce + np.sin(a)[:, None] * al + np.cos(a)[:, None] * la; d, j = t.query(P); P = S_[j] + N_[j] * (r + .024 + .004 * g) + np.array([s * .022 * g, .018 * g * -1, 0]); P = (P + np.roll(P[:-1], 1, 0)[np.r_[0:26, 0]] + np.roll(P[:-1], -1, 0)[np.r_[0:26, 0]]) / 3; P[-1] = P[0]; corda_(P, r, cor)
cordaC = lambda p, n, q: np.array([.56, .44, .27]) * lim(.72 + .45 * np.sin(p[:, 1] * 210 + p[:, 0] * 150 + p[:, 2] * 90) + .2 * _ondas(p, 60, 3))[:, None]
def frente_mais(cor_, mk): # pinta por cima de todas as camadas de roupa (manchas, tinta): mk(p, n) de 0 a 1
    for i, (V, F, W, cr, tr, u) in enumerate(c.L): c.L[i] = (V, F, W, (lambda cr: lambda p, n, q: mix(cr(p, n, q), np.asarray(cor_) * np.ones_like(p), lim(mk(p, n))))(cr), tr, u)
EXTRA = {}
exec(open((__file__.rsplit('/', 1)[0] if '/' in __file__ else '.') + '/enfeites_corpos.py').read())
