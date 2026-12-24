# OS CAIS E O RIO DE BAIXO: a viagem de bote. Não roda sozinho: mundo.py executa em etapas.
#   'c_celas': abertura no passeio do muro   'c_coisas': cais do muro, rio, lanternas   'c_agua': águas
# O bote (codigo/bote.js) só encosta onde há lanterna de barqueiro. Entre um cais e outro ele passa pelo rio, que corre por baixo de tudo. O caminho do rio está em RIO e vai para o jogo dentro de mundo.json.
RY_, QY, QA = -36., -1.7, -2.4                                 # água do rio; pedra do cais do muro; mar embaixo do muro
RIO = [(-51., 2.), (-57., 9.), (-65.5, 13.5), (-70., 22.), (-78., 29.5), (-88., 31.), (-97.5, 26.), (-103., 17.), (-103.6, 6.), (-99., -4.), (-90., -10.)]
if ETAPA == 'c_celas':
    for i in (103, 104): ABRE['base', i, -55, 0, 1] = (YP, YP + 3.)
elif ETAPA == 'c_coisas':
    q = np.random.default_rng(909); at = lambda *a: np.array(a, float); LAMP = (1., .60, .26)
    # ------------------------------------------------ o rio de baixo: túnel de pedra -> galeria de arcos -> caverna das costelas
    rai = [2.9, 3.0, 3.1, 4.1, 4.2, 4.2, 4.6, 7.6, 7.8, 3.6]; alt_r = [5.6, 5.8, 6.4, 8.2, 8.4, 8.4, 9., 14., 14., 6.]
    T_R = [((a[0], RY_ - 2.1, a[1]), (b[0], RY_ - 2.1, b[1]), r_, h_) for a, b, r_, h_ in zip(RIO[:-1], RIO[1:], rai, alt_r)]; T_R += [((-103.4, RY_ - 1.2, 8.), (-108.5, RY_ - .4, 10.), 5., 9.)]
    h_ = .8; g3_ = [np.arange(-116, -44, h_), np.arange(RY_ - 5., RY_ + 17, h_), np.arange(-18, 41, h_)]; X_ = np.stack(np.meshgrid(*g3_, indexing='ij'), -1); S_ = capsulas(X_.reshape(-1, 3), T_R).reshape(X_.shape[:3])
    V, F, N, _ = marching_cubes(S_, 0.); V = V * h_ + [g3_[0][0], g3_[1][0], g3_[2][0]]; g_ = [RGI(g3_, k, bounds_error=False, fill_value=0) for k in np.gradient(S_, h_)]; N = np.stack([k(V) for k in g_], 1); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); c = V[F]; k = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); s = (k * N[F].mean(1)).sum(1) < 0; F[s] = F[s][:, ::-1]; pedra(V, N, F, col=True); print('rio', len(F), 'tri'); _tri = None; PISO(0, 20)
    P_ = np.array(RIO); C_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); rio_ = lambda s: at(np.interp(s, C_, P_[:, 0]), np.interp(s, C_, P_[:, 1])); dir_ = lambda s: (lambda d: d / np.linalg.norm(d))(rio_(s + 1.2) - rio_(s - 1.2)); lado_ = lambda s, w: (lambda c, d: c + at(-d[1], d[0]) * w)(rio_(s), dir_(s)); ang_ = lambda s: (lambda d: np.arctan2(d[0], d[1]))(dir_(s)); print('rio comprimento', round(C_[-1], 1), 'trechos', np.round(C_, 1))
    def dente(x, z, h, L='rocha2'): # só no teto: embaixo passa o bote
        t = topo_(x, RY_ + .3, z); h = min(h, max(.3, t - RY_ - 2.7)); torno([(0, -h), (h * .06, -h * .62), (h * .12, -h * .25), (h * .22, .25)], 6, x, t, z, L, col=False)
    # 1. pedra crua: brilho verde embaixo d'água, dentes no teto, raízes
    for s, w, cor, i in ((3, -1.8, MAR, 1.5), (9, 1.9, FRIO, 1.4), (15, -2., MAR, 1.6), (21, 1.9, MAR, 1.5), (26, -2.2, FRIO, 1.2)):
        x, z = lado_(s, w); fungo(x, ch(x, z, RY_ + 1.), z, 7, 3., .4); luz(x, RY_ + .7, z, cor, 7.5, i); CHAMA.append(dict(t='brilho', p=[x, RY_ - .3, z], s=1.5))
    for s in np.arange(1.5, 27, 1.15): w = q.uniform(-2.2, 2.2); x, z = lado_(s, w); dente(x, z, q.uniform(.5, 1.4))
    for s, w in ((6, 1.6), (12.5, -1.4), (18.4, 1.5), (24, .9)): x, z = lado_(s, w); t_ = topo_(x, RY_ + .5, z); carta((x, t_ + .15, z), 1.5, 1.7, ang_(s) + .5, 'raiz_d')
    # 2. a galeria: alguém construiu um canal aqui embaixo, com uma lanterna em cada arco e um santo em cada vão
    for n_, s in enumerate(np.arange(30.5, 58, 4.4)):
        a, b = lado_(s, -3.15), lado_(s, 3.15); [coluna(c[0], c[1], RY_ - 2.2, RY_ + 2.5, .40, 'limo', 'limo') for c in (a, b)]; arco(a, b, RY_ + 2.4, 2.3, .75, .7, n=12); x, z = rio_(s)
        if n_ % 2 == 0: ly = RY_ + 3.35; pau((x, ly + .5, z), (x, RY_ + 4.75, z), .018, 'corrente' if False else 'ferrugem', 3); objeto('lampiao', (x, ly, z), ry(n_), 1.35, col=False, luz=2.4); CHAMA.append(dict(t='brasa', p=[x, ly + .26, z], s=.22)); luz(x, ly - .1, z, LAMP, 11, 2.0, 1)
        if s < 55: m_ = lado_(s + 2.2, (-1) ** n_ * 3.0); objeto(('estatua', 'busto', 'leao')[n_ % 3], (m_[0], RY_ - (.9 if n_ % 3 == 0 else -.15), m_[1]), ry(ang_(s + 2.2) - (-1) ** n_ * np.pi / 2), (1.15, 2.2, 1.9)[n_ % 3], col=False); n_ % 3 and torno([(.55, -2.4), (.50, 0), (.62, .05), (.62, .16), (0, .16)], 8, m_[0], RY_, m_[1], 'limo', col=False); luz(m_[0] * .7 + rio_(s + 2.2)[0] * .3, RY_ + .5, m_[1] * .7 + rio_(s + 2.2)[1] * .3, MAR, 5, .7)
    for s, w, h in ((34, 2.6, 2.4), (41.5, -2.7, 2.8), (49, 2.5, 2.2), (55, -2.6, 2.6)): x, z = lado_(s, w); carta((x, topo_(x, RY_ + .5, z) - .2, z), 1.1, h, ang_(s), 'alga', 1, h / 2.2)
    # 3. a caverna das costelas: o rio passa por dentro de um bicho; em volta, os barcos que não chegaram
    sc = C_[7] + 6.6; x, z = rio_(sc); costela(x, z, RY_ - .4, ang_(sc), 4.7, 9, .24); [luz(x + a, RY_ + 6.4, z + b, LUA, 15, 2.2) for a, b in ((0, 0),)]; FEIXE.append(dict(p=[x - 3.6, RY_, z + 1.], h=10.5, r0=.8, r1=2.3, c=LUA)); luz(x - 3.6, RY_ + 3., z + 1., LUA, 10, 1.8)
    escaler(at(x - 5.2, RY_ - .75, z + 3.6), ry(.5) @ rz(.32), 2.7, .95); escaler(at(x + 4.6, RY_ - .9, z - 5.2), ry(2.4) @ rz(-.4), 2.6, .9); pau((x - 5.4, RY_ - 1, z - 3.4), (x - 4.2, RY_ + 5.4, z - 4.4), .13, 'tabua2', 6); pau((x - 5.9, RY_ + 3.4, z - 4.9), (x - 3.4, RY_ + 3.9, z - 3.2), .07, 'tabua2', 5); carta((x - 4.6, RY_ + 3.7, z - 4.0), 2.2, 2.3, 1., 'rede', nx=2, ny=2)
    for a, b, c_, i in ((5.4, 2.6, FRIO, 1.4), (-5.8, -1.8, MAR, 1.5), (3.6, -7.4, MAR, 1.2), (-3.4, 8.2, FRIO, 1.2)): fungo(x + a, ch(x + a, z + b, RY_ + 1.), z + b, 8, 3., .4); luz(x + a, RY_ + .8, z + b, c_, 8.5, i); CHAMA.append(dict(t='brilho', p=[x + a, RY_ - .2, z + b], s=1.8))
    for _ in range(26): a, d = q.uniform(0, 6.28), 6.6 * q.random() ** .5; dente(x + d * np.sin(a), z + d * np.cos(a), q.uniform(1., 3.4))
    for s in (C_[-2] + 1., C_[-2] + 6): X_, Z_ = lado_(s, 1.7); luz(X_, RY_ + .9, Z_, MAR, 8, 1.4); CHAMA.append(dict(t='brilho', p=[X_, RY_ - .3, Z_], s=1.4))
    ENT.append(dict(t='rio', p=[0, RY_, 0], R=RIO))
    # ------------------------------------------------ cais do muro: escada pela face de fora do passeio, pedra e um trapiche
    for x0, x1 in ((71.6, 103.), (105., 117.)):
        caixa((x0, -5.2, -54.), (x1, -1.0, -53.62), 'limo', 1.6, faces='xXZY', col=False); caixa((x0, -1.0, -54.), (x1, YP + 1.1, -53.70), 'parede', 1.6, faces='xXZ'); caixa((x0, YP + 1.05, -54.06), (x1, YP + 1.24, -53.6), 'arenito', 1.6, faces='xXyYZz'); caixa((x0, YP - .45, -54.), (x1, YP - .2, -53.58), 'arenito_m', 1.6, faces='yYZ', col=False)
    caixa((103., -5.2, -54.), (105., YP, -53.7), 'parede', 1.6, faces='Z', col=False)
    for a, b, fc in (((116.7, -5.2, -53.7), (117., 0, -50.65), 'xZ'), ((116.7, -5.2, -51.), (125.4, 0, -50.65), 'xXZ'), ((125., -5.2, -57.), (125.4, 0, -50.65), 'XZ')): caixa((a[0], -5.2, a[2]), (b[0], -1., b[2]), 'limo', 1.6, faces=fc, col=False); caixa((a[0], -1., a[2]), (b[0], YP + 1.16, b[2]), 'parede', 1.6, faces=fc + 'Y', col=False)
    escadinha(92.5, 103., -53.7, -52.0, QY, YP, 'x', 21); caixa((103., QY, -53.7), (105., YP, -52.0), 'laje', 1.5); caixa((92.4, -5.2, -53.7), (105., QY - .05, -51.96), 'limo', 1.6, faces='xXZ', col=False)
    caixa((85.6, -5.2, -53.7), (92.6, QY - .32, -49.6), 'limo', 1.5, faces='xXZ', col=False); caixa((85.5, QY - .34, -53.7), (92.7, QY, -49.5), 'laje', 1.5, faces='xXYZy')
    for k in range(9): caixa((103. - 1.17 * k - .06, QY + 6.3 * (1 - 1.17 * k / 10.5) - .1, -52.1), (103. - 1.17 * k + .06, QY + 6.3 * (1 - 1.17 * k / 10.5) + .85, -51.98), 'ferrugem', 2, col=False)
    pau((103., YP + .8, -52.04), (92.9, QY + .95, -52.04), .035, 'corda', 5); pau((103., YP + .8, -52.04), (105., YP + .8, -52.04), .035, 'corda', 5); pau((105., YP, -52.04), (105., YP + .95, -52.04), .06, 'ferrugem', 5)
    for k in range(9): z = -49.6 + k * .42; caixa((87.3 + q.uniform(-.06, .04), QY - .10, z), (89.2 + q.uniform(-.04, .06), QY - .02, z + .37), 'tabua' if k % 3 else 'tabua2', 1.4)
    for x in (87.4, 89.1):
        for z in (-49.0, -46.2): pau((x, -5., z), (x + q.uniform(-.05, .05), QY + (.75 if z > -47 else .08), z), .10, 'tabua2', 6)
    torno([(.20, 0), (.16, .1), (.13, .42), (.22, .5), (.20, .58), (0, .6)], 9, 92.0, QY, -50.1, 'ferrugem'); torno([(.36, .0), (.38, .05), (.36, .10), (.22, .10), (.20, .05), (.22, 0)], 14, 91.1, QY, -50.2, 'corda', col=False)
    _tri = None; PISO(0, 20)
    for x, z, n_, a, e in ((86.2, -53.1, 'barris', .4, .9), (87.6, -53.2, 'caixa', .3, 1.4), (91.8, -53.2, 'barril', 0, .95), (88.6, -53.3, 'anfora', .5, 1.1)): prop(n_, x, z, a, e, y=QY + 1.)
    carta((90.2, YP - .5, -53.64), 1.5, 3.6, 0, 'rede', nx=2, ny=3); luz(89.4, QY + 2.4, -52.6, LAMP, 8, 1.3, 1); objeto('lampiao', (89.4, QY + 2.2, -53.3), e=1.1, col=False, luz=2.); pau((89.4, QY + 2.62, -53.7), (89.4, QY + 2.62, -53.25), .03, 'ferrugem', 4); CHAMA.append(dict(t='brasa', p=[89.4, QY + 2.42, -53.3], s=.15)); luz(99., 3.4, -51.4, LUA, 9, .9)
    # ------------------------------------------------ onde o bote encosta (p), para onde aponta (a, 0 = norte), a lanterna (l) e onde se desce (d)
    for k, n_, p, a, l, d in (('praia', 'Praia dos Ossos', (5.2, .85, 21.9), np.pi, (3.3, 18.7, 2.4), (3.9, 19.4)), ('ilha', 'Ilhota da Lanterna', (IX + 1.9, .85, IZ - 13.0), 0., None, (IX, IZ - 10.6)), ('atrio', 'Átrio Afundado', (-2.35, 4.24, -54.6), 0., (-.15, -56., 6.), (-.2, -55.)),
        ('cego', 'Jardim Cego', (82.6, -16.5, -7.0), np.pi / 2, (88.0, -7.4, -13.), (86.9, -6.2)), ('rua', 'Rua dos Sinos', (28.7, PB - .5, -106.9), 0., (26.1, -108.9, PB + 1.), (26.1, -107.0)), ('muro', 'Jardim de Sal', (90.9, QA, -46.3), np.pi, (89.6, -50.2, QY + 1.), (88.5, -47.8))):
        ENT.append(dict(t='cais', k=k, n=n_, p=list(p), a=round(float(a), 3), l=l and [l[0], round(ch(l[0], l[1], l[2]), 2), l[1]], d=list(d)))
    print('cais', [(e['k'], e['l']) for e in ENT if e['t'] == 'cais'])
elif ETAPA == 'c_agua':
    agua('rio', -115, -17, -45, 40, RY_, 1.); w = AGUA[-1]; D_ = np.array(w['d']); w['d'] = [round(float(v), 2) if v < 3 else -1. for v in D_]
    xs, zs = np.arange(72, 128.1, 2.), np.arange(-54, -27.9, 2.); A, B = np.meshgrid(xs, zs, indexing='ij'); cx_ = lambda x, z, a, b, c, d: np.hypot(np.maximum(np.maximum(a - x, x - b), 0), np.maximum(np.maximum(c - z, z - d), 0)); dd = np.minimum(cx_(A, B, 60, 130, -60, -53.7), cx_(A, B, 116.7, 125.4, -57, -50.6)); AGUA.append(dict(n='mar do muro', t='mar', y=QA, x0=72., z0=-54., p=2., nx=len(xs), nz=len(zs), be=[72., -54., 128., -28.], d=[round(float(v), 2) for v in np.minimum(2.6, .5 + dd * .9).ravel()]))
