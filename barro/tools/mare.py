# A PRIMEIRA SUBIDA DA MARÉ (depois do Guardião). Não roda sozinho: mundo.py executa em duas etapas.
#   'm_ilha': a ilhota da lanterna (vê-se da praia desde o começo; só se chega de bote, quando ele boia)      'm_agua': as águas novas
# Toda água tem m: 0 = só antes da subida, 1 = só depois, sem m = sempre. 'de' = quanto ela sobe (o jogo anima). Os níveis estão repetidos em codigo/mare.js.
IX, IZ = -3., 63.; MAR1, GOELA1, LANT1, FORTE1, PRESOS1 = .85, 1.12, 1.90, 4.24, 1.86
def ilha(x, z): # altura do rochedo: cais ao norte, uma rampa que dá quase a volta inteira, e o alto com a lanterna
    x, z = np.asarray(x, float), np.asarray(z, float); u, v = x - IX, z - IZ; r = np.hypot(u, v); t = np.degrees(np.arctan2(u, -v)) % 360; t = np.where(t > 338, t - 360, t)
    P = 1.2 + 4.9 * lim((t - 28) / 222.); cais = t < 28; rampa = (t >= 28) & (t < 250); R = np.where(cais, 9.2, np.where(rampa, 8.3 - .5 * np.sin(np.radians(t * 3)), 4.7)); h = np.where(cais, 1.2 - .0 * r, P); h = np.where(r < 4.25, 6.1, h)
    fora = lim((r - R) / np.where(cais, 4.2, 1.15)); return h - (h + 3.4) * fora ** np.where(cais, 1.25, .8)
if ETAPA == 'm_ilha':
    def ar_ilha(P): x, y, z = P.T; return (y - ilha(x, z) - ruido(P * [1, 0, 1], .8, 31) * .10) * .5 + ruido(P, .85, 32) * np.where((np.hypot(x - IX, z - IZ) > 6.9) | (np.hypot(x - IX, z - IZ) < 4.9) & (y < 5.6), .32, .04)
    h_ = .62; q_ = [np.arange(IX - 13, IX + 13.1, h_), np.arange(-3.8, 8.6, h_), np.arange(IZ - 15, IZ + 13.1, h_)]; X_ = np.stack(np.meshgrid(*q_, indexing='ij'), -1); S_ = ar_ilha(X_.reshape(-1, 3)).reshape(X_.shape[:3])
    V, F, N, _ = marching_cubes(S_, 0.); V = V * h_ + [q_[0][0], q_[1][0], q_[2][0]]; g_ = [RGI(q_, k, bounds_error=False, fill_value=0) for k in np.gradient(S_, h_)]; N = np.stack([k(V) for k in g_], 1); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); c = V[F]; k = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); s = (k * N[F].mean(1)).sum(1) < 0; F[s] = F[s][:, ::-1]
    m = V[F].mean(1); F = F[(m[:, 1] > -3.2)]; pedra(V, N, F); print('ilhota', len(F), 'tri')
    # o fundo do mar parava de repente na frente da praia, com a borda em pé dentro da água: agora continua até sumir no escuro, passando por baixo da ilhota
    xs_, zs_ = np.concatenate([[-70, -58, -50], np.arange(-45, 40, 3.), [43.]]), np.concatenate([[26, 32, 37, 41, 43.4, 45.9], np.arange(48, 76, 3.), [80, 86, 94]]); X_, Z_ = np.meshgrid(xs_, zs_, indexing='ij'); P0 = np.stack([X_, 0 * X_, Z_], -1).reshape(-1, 3)
    Y_ = (np.minimum(praia(X_, np.minimum(Z_, 46.)), -2.6) - .05 - .2 * suave(43.5, 40, Z_) * suave(-46, -44, X_) - .42 * suave(47, 54, Z_) - 7. * suave(74, 92, Z_) - 3. * suave(-46, -66, X_)) + (ruido(P0, .16, 71) * .5).reshape(X_.shape) * suave(46.5, 52, Z_); V = np.stack([X_, Y_, Z_], -1)
    n0, n1 = X_.shape; I = np.arange(n0 * n1).reshape(n0, n1); a_, b_, c_, d_ = (I[:-1, :-1].ravel(), I[1:, :-1].ravel(), I[1:, 1:].ravel(), I[:-1, 1:].ravel()); ok = (X_.ravel()[b_] < 44) & (X_.ravel()[a_] < 34) & (X_.ravel()[a_] > -46) | (Z_.ravel()[a_] > 40) & (X_.ravel()[b_] < 44) | (X_.ravel()[a_] < -44); a_, b_, c_, d_ = a_[ok], b_[ok], c_[ok], d_[ok]; F = np.concatenate([np.stack([a_, d_, c_], 1), np.stack([a_, c_, b_], 1)])
    dx, dz = np.gradient(Y_, xs_, zs_); N = np.stack([-dx, 1 + 0 * dx, -dz], -1).reshape(-1, 3); N /= np.linalg.norm(N, axis=1, keepdims=True); pedra(V.reshape(-1, 3), N, F, col=False); _tri = None; PISO(0, 20)
    b_ = [(43., Y_[-1, k], zs_[k]) for k in range(n1) if zs_[k] > 43]; [caixa((42.6, min(p[1], q_[1]) - 9., p[2]), (43., min(p[1], q_[1]) + .02, q_[2]), 'rocha', 2.5, col=False, faces='XY') for p, q_ in zip(b_, b_[1:])] # e o barranco do lado do Boa Hora
    pol = lambda t, r: (IX + r * np.sin(np.radians(t)), IZ - r * np.cos(np.radians(t))); q = np.random.default_rng(77); at = lambda *a: np.array(a, float)
    # cais de tábuas, com a sineta de chamar o bote
    for k in range(13): z = IZ - 12.2 + k * .42; caixa((IX - .95 + q.uniform(-.05, .05), 1.12, z), (IX + .95 + q.uniform(-.08, .08), 1.20, z + .38), 'tabua' if k % 3 else 'tabua2', 1.4)
    for x in (-.85, .85):
        for z in (-12.1, -9.6, -7.6): pau((IX + x, -2.6, IZ + z), (IX + x + q.uniform(-.05, .05), 1.9 if z < -12 else 1.35, IZ + z), .10, 'tabua2', 6)
    pau((IX - 1.5, 1., IZ - 6.4), (IX - 1.5, 3.3, IZ - 6.4), .08); pau((IX - 1.6, 3.2, IZ - 6.4), (IX - .8, 3.2, IZ - 6.4), .055); torno([(.17, -.02), (.18, .02), (.12, .10), (.10, .22), (.06, .29), (0, .30)], 9, IX - .95, 2.84, IZ - 6.4, 'sino', col=False)
    # o alto: a guarita que caiu, o mastro e a lanterna que ninguém apagou
    for k, t in enumerate(range(118, 262, 11)): x, z = pol(t, 3.7); h = (.5, 1.5, .9, 1.9, .6, 1.2, .35)[k % 7]; caixa((-.42, -.3, -.20), (.42, h, .20), 'parede_m' if k % 2 else 'parede', 1.2, M=ry(-np.radians(t)), t=(x, 6.05, z))
    mx, mz = IX - 1.7, IZ - 2.3; pau((mx, 5.8, mz), (mx, 10.9, mz), .11, 'tabua2', 7); pau((mx, 10.5, mz), (mx + .95, 10.8, mz - .2), .06); pau((mx, 9.7, mz), (mx + .7, 10.7, mz - .15), .04); objeto('lampiao', (mx + .85, 9.55, mz - .2), ry(.3), 1.9, col=False); luz(mx + .85, 9.9, mz - .2, FOGO, 15., 2.0, 1); luz(mx + .6, 7.4, mz - .6, FOGO, 6., .8, 1); CHAMA.append(dict(t='tocha', p=[mx + .85, 9.92, mz - .2], s=.42)); prop('banco', IX + .7, IZ - 3.0, 0., y=12.); prop('barril', mx - .5, mz + .9, .4, y=9.); prop('balde', mx + .5, mz + .8, 0, 1.1, y=9.)
    # a bagagem de quem ficou esperando o segundo barco, em fila pela rampa
    for t, r, n_, a, e in ((62, 7.3, 'caixa', .3, 1.5), (74, 7.5, 'barril', 0, 1.), (96, 7.2, 'caixa2', 1.1, 1.1), (108, 7.6, 'jarro', 0, 1.2), (124, 7.3, 'caixa', .8, 1.7), (133, 7.5, 'banco', 2.2, 1.), (150, 7.4, 'caixa2', .2, 1.2), (163, 7.6, 'balde', 0, 1.2), (176, 7.2, 'barris', 1.7, .7), (196, 7.4, 'caixa', 2.4, 1.6), (207, 7.6, 'vaso', 0, 1.), (222, 7.2, 'caixa2', .6, 1.1), (236, 7.0, 'banco', .9, 1.)): x, z = pol(t, r); prop(n_, x, z, a, e, -.04, y=9.)
    for t, r in ((84, 7.4), (141, 7.3), (187, 7.5), (229, 7.4)): # trouxas de pano amarradas
        x, z = pol(t, r); y = PISO(x, z, 9.); torno([(0, 0), (.30, .02), (.36, .18), (.24, .38), (.07, .44), (.13, .54), (0, .52)], 8, x, y - .03, z, str(q.choice(['pano', 'linho'])))
    for t in (112, 158, 214): x, z = pol(t, 6.75); y = PISO(x, z, 9.); [caixa((-.05 + s * .09, 0, -.13), (.05 + s * .09, .08, .13), 'couro', 2., M=ry(q.uniform(-.4, .4) + np.radians(-t)), t=(x, y, z), col=False) for s in (-1, 1)] # sapatos
    for x, z, n_, a, e in ((IX + 5.6, IZ - 9.2, 'pedra1', .3, 1.1), (IX - 5.4, IZ - 7.6, 'pedra5', 1.2, 1.), (IX - 7.6, IZ + 2.4, 'pedra1', 2.2, 1.5), (IX + 9.2, IZ + 4.5, 'pedra5', .5, 1.3)): objeto(n_, (x, -.35, z), ry(a), e, col=False) # sem colisão: senão dá para pular nelas e não voltar
    prop('bau', *pol(200, 2.4), .35, y=9.) if False else None; ENT.append(dict(t='bote', p=[5.2, round(float(PISO(5.2, 20., 3.)), 2), 20.])); ENT.append(dict(t='nico', p=[IX + .2, round(float(PISO(IX + .2, IZ - 2.35, 9.)), 2), IZ - 2.35]))
if ETAPA == 'm_agua':
    fundoM = lambda x, z: np.maximum(praia(x, z), ilha(x, z))
    for w in AGUA:
        if w['n'] in ('poça', 'salão', 'átrio', 'presos', 'gruta', 'arena', 'mar'): w['m'] = 0
    def grade(n, x0, z0, x1, z1, p, y, m, de, t, f): xs, zs = np.arange(x0, x1 + 1e-6, p), np.arange(z0, z1 + 1e-6, p); A, B = np.meshgrid(xs, zs, indexing='ij'); AGUA.append(dict(n=n, t=t, y=y, x0=float(x0), z0=float(z0), p=p, nx=len(xs), nz=len(zs), m=m, de=de, d=[round(float(v), 2) for v in np.broadcast_to(f(A, B), A.shape).ravel()]))
    AGUA[:] = [w for w in AGUA if w['n'] != 'mar']
    for m, y in ((0, 0.), (1, MAR1)):
        grade('mar', -44, 6, 44, 76, 2., y, m, MAR1, 'mar', lambda x, z: y - fundoM(x, z)); grade('mar', -164, 76, 156, 196, 20., y, m, MAR1, 'mar', lambda x, z: 9. + 0 * x); grade('mar', -164, 6, -44, 76, 10., y, m, MAR1, 'mar', lambda x, z: 9. + 0 * x); grade('mar', 44, 46, 164, 76, 10., y, m, MAR1, 'mar', lambda x, z: 9. + 0 * x)
    n0 = len(AGUA); agua('gruta', 45, 16, 75, 44, MAR1, 1.); agua('poça', 5, -26, 25, -5, GOELA1, .7, dentro=lambda x, z: (21.6 - x) * .25); agua('goela', -6, -31, 6.4, -21, GOELA1, .7); agua('salão', 11, -43, 26, -28.4, LANT1, .8, dentro=lambda x, z: (22.4 - x) * .10); agua('presos', -31, -46, -19, -32, PRESOS1, .8)
    for w in AGUA[n0:]: w['m'] = 1; w['de'] = dict(gruta=MAR1, salão=.16).get(w['n'], .8)
    w = next(w for w in AGUA[n0:] if w['n'] == 'salão'); w['d'] = [round(v * float(lim((-28.2 - .5 * np.sin(k // w['nz'] * 1.9) - (w['z0'] + (k % w['nz']) * w['p'])) / 2.4)), 2) if v > 0 else v for k, v in enumerate(w['d'])] # na beirada ela vira fio e escorre
    # a fortaleza alaga pelo chão: tudo que está na altura do átrio e se liga a ele a pé
    p = .5; vis_, fila_, D = set(), [(-20, -110)], {}; ok = lambda x, z: -31 <= x <= 13.5 and -101.4 <= z <= -45.4 and not (x > .9 and z < -66.4 and z > -76)
    H_ = {}
    def alt_(i, j):
        if (i, j) not in H_: H_[i, j] = PISO(i * p, j * p, 6.)
        return H_[i, j]
    while fila_:
        i, j = fila_.pop()
        if (i, j) in vis_ or not ok(i * p, j * p): continue
        h = alt_(i, j)
        if h > FORTE1 + .02 or h < 2.4: continue
        if h < 3.85 and not (-7.4 < i * p < -.6 and -62.4 < j * p < -49.6): continue # escada que desce para fora: ali a água escorre
        vis_.add((i, j)); fila_ += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    D = {k: FORTE1 - alt_(*k) for k in vis_}
    for i, j in list(vis_):
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            k = (i + a, j + b)
            if k not in D and ok(k[0] * p, k[1] * p): h = alt_(*k); D[k] = .12 if h > FORTE1 + .5 or h < .5 else FORTE1 - h if h > FORTE1 else -.05
    for (nome, z0, z1) in (('átrio', -77., -45.), ('arena', -101.5, -77.)):
        xs, zs = np.arange(-31.5, 14.1, p) if nome == 'átrio' else np.arange(-18, 10.1, p), np.arange(z0, z1 + .01, p); AGUA.append(dict(n=nome, t='poca' if nome == 'átrio' else 'raso', y=FORTE1, x0=float(xs[0]), z0=float(z0), p=p, nx=len(xs), nz=len(zs), m=1, de=.82 if nome == 'átrio' else .17, d=[round(float(D.get((round(x / p), round(z / p)), -1.) * (1 if z > -99.5 else lim((z + 101.4) / 1.9))), 2) for x in xs for z in zs]))
    # onde há degrau ou ladeira, a água escorre: fita fina colada no chão
    def corre(n, eixo, larg, passo=.3, y0=6.):
        e = [np.array(q, float) for q in eixo]; L = np.cumsum([0] + [np.linalg.norm(b - a) for a, b in zip(e, e[1:])]); T_ = np.arange(0, L[-1], passo); C = np.stack([[np.interp(t, L, [q[k] for q in e]) for k in (0, 1)] for t in T_]); d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); W = np.linspace(-larg, larg, max(5, int(larg / .2) * 2 + 1)); P_, f, teto_ = [], [], y0
        for i, (c, u) in enumerate(zip(C, d)):
            hs = [PISO(c[0] - u[1] * w, c[1] + u[0] * w, teto_) for w in W]; teto_ = max(hs[len(W) // 2] + 1.7, -9); k = lim(i / 3 + .35) * lim((len(C) - 1 - i) / 6)
            for w, h in zip(W, hs): fora = not abs(h - hs[len(W) // 2]) <= .5; P_.append([round(float(c[0] - u[1] * w), 2), round(float((hs[len(W) // 2] if fora else h) + .035), 2), round(float(c[1] + u[0] * w), 2)]); f.append(round(float((.10 * k * (1 - (abs(w) / larg) ** 3 * 1.15) - .004) * (0 if fora else 1) - (.01 if fora else 0)), 3))
        A = np.array(P_); u = (C[-1] - C[0]) / np.linalg.norm(C[-1] - C[0]); AGUA.append(dict(n=n, t='corre', y=round(float(A[:, 1].max()), 2), x0=float(A[:, 0].min()), z0=float(A[:, 2].min()), p=1., nx=len(C), nz=len(W), m=1, de=.12, u=[round(float(v), 2) for v in u], P=[v for q in P_ for v in q], d=f)); print('corre', n, len(C), 'x', len(W), 'de', P_[len(W) // 2], 'até', P_[-len(W) // 2])
    corre('torre', ((.7, -70), (9.5, -70)), 1.05); corre('rodas', ((-8.4, -70), (-18.3, -70)), 1.); corre('guarda', ((-23.4, -45.2), (-23.4, -43.2), (-28., -43.2)), 1.); corre('subida', ((5.7, -45.8), (7.2, -43.2), (13.2, -39.), (15.2, -37.)), 1.1); corre('goela', ((18.4, -28.9), (17.2, -26.), (16.2, -22.6)), 1.3)
