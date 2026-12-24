# SEGUNDA REFORMA: Jardim de Sal, Torre, Ossário e Boa Hora. Não roda sozinho: mundo.py executa em etapas.
#   'w_celas': salas no chão   'w_sup': galeria do ossário (camada própria)   'w_f1','w_f4': terraço e esconderijo da torre   'w_coisas': pedra, luz, móveis
# Mesma regra da primeira: ponto alto com vista, mais de um caminho e um marco que se vê de longe. E cada lugar conta alguma coisa sem precisar de carta.
YP, YO, YT = 4.6, 2.4, 12.                                   # passeio do muro, galeria do ossário, terraço das amas
def rEst(x, z): return JM + (YP - JM) * lim((z + 76.) / 9.)   # rampa da estufa (sobe para o sul)
def rLar(x, z): return JM + (YP - JM) * lim((z + 74.) / 14.)  # rampa das laranjeiras (leste do jardim)
def rTer(x, z): return F1 + (YT - F1) * lim((z + 107.) / 4.)  # degraus do quarto das amas para o terraço
if ETAPA == 'w_celas':
    # ---------------- estufa das roseiras, a oeste do jardim: dois pisos e uma rampa que leva para cima do muro
    vd = lambda x, y, z: 'parede_m' if y < (JM if z < -70 else JB) + 1.3 else 'vidro'; ab = dict(mt=None, base=None, aberto=True)
    sala(74, -78, 84, -70, JM, 7.6, 'laje', vd, **ab); sala(74, -70, 84, -60, JB, 7.6, 'cascalho', vd, **ab); sala(78, -70, 81, -67, lambda x, z: JB + 1.5 * lim((-67 - z) / 3.), 7.6, 'laje', vd, **ab)
    for i in range(74, 84):
        for j in range(-67, -60): CEL[i, j] = CEL[i, j][:2] + ('leque' if 3.2 < np.hypot(i + .5 - 79, j + .5 + 64) < 4.6 or i in (78, 79) and j < -64 or i > 80 and j in (-62, -61) else 'cascalho',) + CEL[i, j][3:]
    vr = lambda x, y, z: 'parede_m' if y < rEst(x, z) + 1. else 'vidro'
    sala(72, -78, 74, -76, JM, 7.6, 'laje', vr, **ab); sala(72, -76, 74, -67, rEst, 7.6, 'laje', vr, **ab); sala(72, -67, 74, -60, YP, 7.6, 'laje', vr, **ab)
    # ---------------- passeio do muro, mirante e rampa das laranjeiras
    pa = dict(mp='laje', mw='arenito', mt=None, base=None, aberto=True); sala(72, -60, 74, -54, YP, YP + 1.15, **pa); sala(74, -57, 117, -54, YP, YP + 1.15, **pa)
    sala(117, -57, 125, -51, YP, YP + 1.15, 'mosaico', 'arenito', None, None, aberto=True); sala(122, -80, 125, -57, rLar, 7., 'laje', 'limo', None, None, aberto=True)
    for j in range(-78, -60): FECHA.update({('base', 83, j, 1, 0), ('base', 84, j, -1, 0)})
    for j, y in ((-77, JM), (-76, JM), (-62, JB), (-61, JB)): ABRE['base', 83, j, 1, 0] = ABRE['base', 84, j, -1, 0] = (y, y + 2.45)
    for j in range(-80, -57): FECHA.update({('base', 121, j, 1, 0), ('base', 122, j, -1, 0)})
    for j in (-79, -78): ABRE['base', 121, j, 1, 0] = ABRE['base', 122, j, -1, 0] = (JM, JM + 2.45)
    for j in (-75, -69, -63): ABRE['base', 122, j, -1, 0] = (rLar(0, j) + 1.05, rLar(0, j) + 2.3); ABRE['base', 121, j, 1, 0] = ABRE['base', 122, j, -1, 0] # seteiras que dão para o jardim
    # ---------------- ossário: porta lateral no patamar, corredor da galeria e a sala da fila
    sala(-40, -53, -38, -42, YO, YO + 2.7, 'laje', 'limo', 'teto', 'parede_m'); sala(-46, -44, -40, -42, YO, YO + 2.7, 'laje', 'limo', 'teto', 'parede_m')
    for j in (-44, -43): FURO.add((-46, j, -1, 0))
    for i in range(-64, -46): ABRE['base', i, -47, 0, 1] = (YO, YO + 2.9)
    for j in (-50, -49, -48): ABRE['base', -68, j, 1, 0] = (YO + .8, YO + 2.5)
    for x0 in (-59, -51): sala(x0, -41, x0 + 2, -40, OY, OY + 2.6, 'laje', 'limo', 'teto')
    sala(-62, -40, -48, -30, OY, lambda x, z: OY + 4.3 - .9 * (abs(x + 55) / 7) ** 2.2, 'laje', 'gavetas', 'teto', 'parede_m')
elif ETAPA == 'w_sup':
    sala(-64, -46, -46, -42, YO, YO + 3.2, 'laje', 'gavetas', 'teto', 'arenito_m'); sala(-67, -50, -64, -42, YO, YO + 3., 'tabua', 'parede', 'tabua', 'parede_m')
    for i in range(-64, -46): ABRE['sup2', i, -46, 0, -1] = (YO, YO + 2.9)
    for j in (-44, -43): ABRE['sup2', -47, j, 1, 0] = (YO, YO + 2.7)
    for j in (-50, -49, -48): ABRE['sup2', -67, j, -1, 0] = (YO + .8, YO + 2.5)
elif ETAPA == 'w_f1':
    sala(105, -108, 107, -107, F1, F1 + 2.7, 'laje', 'arenito', 'arenito'); FURO.update({(105, -107, 0, -1), (106, -107, 0, -1)}) if False else None
    sala(95, -107, 117, -98, YT, YT + 1.15, 'leque', 'arenito', None, None, aberto=True); sala(104, -107, 108, -103, rTer, F1 + 3.2, 'laje', 'arenito', None, None, aberto=True)
    for i in range(95, 117):
        if i in (105, 106): continue
        CEL[i, -107] = CEL[i, -107][:1] + (lambda x, z: F1 - .4,) + CEL[i, -107][2:] # dali para cima é a cornija da torre
elif ETAPA == 'w_f4': sala(111, -120, 113, -112, F4, F4 + 2.3, 'tabua', 'tabua2', 'tabua')
elif ETAPA == 'w_coisas':
    q = np.random.default_rng(77); LAMP = (1., .60, .26); VG = (.55, .95, .85); at = lambda x, y, z: np.array([x, y, z], float)
    def chapa(P4, L, u=1., v=1., **k): quads([P4], [[[0, v * .999], [u * .999, v * .999], [u * .999, 0], [0, 0]]], L, **{**dict(col=False, g='duplo'), **k}) # P4: baixo-esq, baixo-dir, cima-dir, cima-esq
    def plano(x, z, y, w, h, a, L, **k): M = ry(a); chapa([M @ at(-w / 2, 0, h / 2) + [x, y, z], M @ at(w / 2, 0, h / 2) + [x, y, z], M @ at(w / 2, 0, -h / 2) + [x, y, z], M @ at(-w / 2, 0, -h / 2) + [x, y, z]], L, **k)
    def parede_(x, y, z, a, w, h, L, **k): M = ry(a); chapa([M @ at(-w / 2, -h / 2, .03) + [x, y, z], M @ at(w / 2, -h / 2, .03) + [x, y, z], M @ at(w / 2, h / 2, .03) + [x, y, z], M @ at(-w / 2, h / 2, .03) + [x, y, z]], L, **k)
    def corda_(a, b, d=.35, n=6, r=.014, L='corda'): a, b = at(*a), at(*b); p = [a + (b - a) * k / n - [0, d * 4 * (k / n) * (1 - k / n), 0] for k in range(n + 1)]; [pau(p[k], p[k + 1], r, L, 3) for k in range(n)]; return p
    def barreira(a, b, y, h=1.): a, b = at(a[0], y, a[1]), at(b[0], y, b[1]); u = at(0, h, 0); quads([[a, b, b + u, a + u], [b, a, a + u, b + u]], [[[0, 0]] * 4] * 2, 'laje', g='invisivel')
    def pilha(x, z, y, n, e=1., s=0): # pilha torta de livros
        for k in range(n): w, d = q.uniform(.24, .34) * e, q.uniform(.17, .24) * e; h = q.uniform(.05, .09) * e; caixa((-w / 2, 0, -d / 2), (w / 2, h, d / 2), str(q.choice(['couro', 'veludo', 'tabua2', 'azul'])), 1.2, M=ry(q.uniform(-.5, .5) + s), t=(x + q.uniform(-.03, .03), y, z + q.uniform(-.03, .03)), faces='xXYzZ', col=False); caixa((-w / 2 + .012, .010, -d / 2 - .002), (w / 2 + .002, h - .010, d / 2 + .002), 'papel', 1.2, M=ry(0 + s), t=(x, y, z), faces='X', col=False); y += h
        return y
    CRAN = np.load(INT + '/cranio.npz'); NCRAN = nsuave(CRAN['v'], CRAN['f'])
    def caveira(x, y, z, a, e=1., tomb=0.):
        k = CRAN['v'] * [.115, .115, .115] * e; V_ = (k + [0, .070 * e, 0]) @ (ry(a) @ rx(tomb)).T + at(x, y, z); u = CRAN['v'][:, :2] * .22 + .5; F = CRAN['f']; esc = CRAN['e']
        for m, L, kw in ((~esc, 'osso', {}), (esc, 'laje', dict(luz=.03))): f_ = F[m]; poe(V_[f_], u[f_], L, NCRAN[f_] @ (ry(a) @ rx(tomb)).T, col=False, **kw)
    def ossinho(a, b, r=.022): pau(a, b, r, 'osso', 4)
    def esqueleto(x, z, y, a, bE=(.10, -.62, .18), bD=(.10, -.62, .18), cab=0., curva=.10): # em pé, magro, com a cabeça baixa; mãos em relação ao ombro
        M = ry(a); p = lambda u, v, w: M @ at(u, v, w) + [x, y, z]
        for s in (-1, 1): ossinho(p(s * .10, .04, .02), p(s * .11, .48, .05), .026); ossinho(p(s * .11, .48, .05), p(s * .09, .92, 0), .032); caixa((s * .10 - .045, 0, -.06), (s * .10 + .045, .06, .18), 'osso', 1.2, M=M, t=(x, y, z), col=False)
        caixa((-.13, .88, -.05), (.13, 1.02, .06), 'osso', 1.2, M=M, t=(x, y, z), col=False); ossinho(p(0, .98, 0), p(0, 1.46, curva), .028)
        for k in range(4): h = 1.12 + k * .085; r = .125 + .02 * (k % 3); caixa((-r, h - .016, curva * .5 - .075), (r, h + .016, curva * .5 + .11), 'osso', 1.2, M=M, t=(x, y, z), faces='xXzZyY', col=False)
        ossinho(p(-.21, 1.45, curva), p(.21, 1.45, curva), .024)
        for s, m in ((-1, bE), (1, bD)): o = at(s * .21, 1.44, curva); f = o + at(s * m[0], m[1], m[2]); c = (o + f) / 2 + at(s * .05, -.10, -.08); ossinho(p(*o), p(*c), .020); ossinho(p(*c), p(*f), .018); caixa(tuple(f - .032), tuple(f + .032), 'osso', 1.2, M=M, t=(x, y, z), col=False)
        caveira(*p(0, 1.52, curva + .02), a + q.uniform(-.25, .25), 1.05, .25 + cab); barreira((x - .16, z), (x + .16, z), y, 1.6); barreira((x, z - .16), (x, z + .16), y, 1.6)
    # ================================================================ JARDIM: ESTUFA
    U_ = lambda c: c / 2.
    for s in (-1, 1): # telhado de vidro em duas águas, com a cumeeira no meio
        for k in range(6): z0, z1 = -78 + 3 * k, -75 + 3 * k; xa, xb = (72, 78) if s < 0 else (84, 78); quads([[[xa, 7.6, z1], [xb, 9.9, z1], [xb, 9.9, z0], [xa, 7.6, z0]]], [[[0, .999], [2.999, .999], [2.999, 0], [0, 0]]], 'vidro', col=False, g='duplo', luz=1.15)
    for k in range(7): z = -78 + 3 * k; [pau((xa, 7.6, z), (78, 9.9, z), .07, 'ferrugem', 4) for xa in (72, 84)]; pau((72, 7.6, z), (84, 7.6, z), .05, 'ferrugem', 4) if 0 < k < 6 else None
    pau((78, 9.95, -78), (78, 9.95, -60), .09, 'ferrugem', 5); [pau((x, 7.6, -78), (x, 7.6, -60), .08, 'ferrugem', 4) for x in (72, 84)]; torno([(.16, 0), (.05, .3), (.12, .5), (0, .95)], 6, 78, 9.95, -60, 'bronze', col=False)
    for z, sg in ((-78., 1), (-60., 1)): poe([[[72, 7.6, z], [84, 7.6, z], [78, 9.9, z]]], [[[0, .999], [5.9, .999], [2.95, 0]]], 'vidro', col=False, g='duplo', luz=1.1)
    for z0, z1, y0 in ((-78, -77.02, 2.3), (-77.02, -74.98, 3.6), (-74.98, -70, 2.3), (-70, -66, .9), (-66, -62.02, .9), (-62.02, -60, 2.2)): n = max(1, round((z1 - z0) / 2)); chapa([[84.05, y0, z1], [84.05, y0, z0], [84.05, 7.6, z0], [84.05, 7.6, z1]], 'vidro', n, max(1, round((7.6 - y0) / 2)), luz=1.5) # fachada vista do jardim
    for z in (-78., -74., -70., -66., -63., -60.): caixa((84.02, JB if z > -70 else JM, z - .16), (84.24, 7.9, z + .16), 'arenito_m' if False else 'arenito', 1.5, faces='XzZY')
    caixa((83.9, 7.5, -78.1), (84.3, 7.75, -59.9), 'arenito', 1.6, col=False); chapa([[74, 4., -59.93], [84, 4., -59.93], [84, 7.6, -59.93], [74, 7.6, -59.93]], 'vidro', 5, 2, luz=1.4); chapa([[71.96, 4., -78], [71.96, 4., -60], [71.96, 7.6, -60], [71.96, 7.6, -78]], 'vidro', 9, 2, luz=1.2)
    moldura(84.05, -76., 2., JM, 1.95, 'z', p=.35, s=.30); moldura(84.05, -61., 2., JB, 1.95, 'z', p=.35, s=.30); degZ(78, 81, -67, -70, lambda x, z: JB + 1.5 * lim((-67 - z) / 3.), 5); degZ(72, 74, -76, -67, rEst, 14)
    balaustre((74.05, -75.4), (74.05, -60.1), 0.) if False else [balaustre((74.06, a), (74.06, b), rEst(0, a), .8 + (rEst(0, b) - rEst(0, a)) * .0, 'arenito') for a, b in ((-67, -60.1),)]
    for k in range(4): a, b = -75.6 + k * 2.15, -75.6 + (k + 1) * 2.15; pau((74.05, rEst(0, a) + .85, a), (74.05, rEst(0, b) + .85, b), .035, 'ferrugem', 4); pau((74.05, rEst(0, a) - .1, a), (74.05, rEst(0, a) + .9, a), .03, 'ferrugem', 4); a_, b_ = at(74.05, rEst(0, a), a), at(74.05, rEst(0, b), b); quads([[a_, b_, b_ + [0, 1, 0], a_ + [0, 1, 0]], [b_, a_, a_ + [0, 1, 0], b_ + [0, 1, 0]]], [[[0, 0]] * 4] * 2, 'laje', g='invisivel')
    def canteiro(x0, z0, x1, z1, y, n): # caixa de terra com roseiras mortas
        caixa((x0, y, z0), (x1, y + .55, z1), 'tabua2', 1.2, faces='xXzZ'); caixa((x0 + .06, y, z0 + .06), (x1 - .06, y + .48, z1 - .06), 'cascalho', 1.2, faces='Y'); lz = z1 - z0 > x1 - x0
        for k in range(n): t = (k + .5) / n; x, z = ((x0 + x1) / 2, z0 + (z1 - z0) * t) if lz else (x0 + (x1 - x0) * t, (z0 + z1) / 2); h = q.uniform(1.2, 1.9); [carta((x + q.uniform(-.1, .1), y + .45 + h, z + q.uniform(-.1, .1)), h * .9, h, a + q.uniform(-.3, .3), 'roseira') for a in (0., 1.57)]
    canteiro(75.2, -73.8, 77.4, -71.2, JM, 2); canteiro(81.4, -73.8, 83.4, -71.2, JM, 2); canteiro(75., -66.4, 76.2, -61., JB, 4); canteiro(82.2, -69.98, 83.98, -64.6, JB, 3)
    for x, z, a, y in ((79., -77.94, 0., JM), (75.6, -77.94, 0., JM), (77.2, -60.06, np.pi, JB), (80.6, -60.06, np.pi, JB), (72.06, -64., np.pi / 2, YP)): parede_(x, y + 1.7, z, a, 2.6, 3.3, 'roseira')
    # a rosa azul embaixo da redoma: a única coisa viva
    torno([(1.7, 0), (1.7, .16), (1.4, .16), (1.4, .30), (0, .30)], 14, 79, JB, -63.8, 'arenito_m'); torno([(.42, .3), (.42, .42), (.26, .52), (.22, 1.05), (.40, 1.16), (.40, 1.24), (0, 1.24)], 10, 79, JB, -63.8, 'arenito'); luz(79, JB + 1.75, -63.8, (.40, .62, 1.2), 6.5, 1.6); CHAMA.append(dict(t='brilho', p=[79, JB + 1.5, -63.8], s=.7)); ENT.append(dict(t='redoma', p=[79, JB + 1.24, -63.8]))
    mesa_(75.2, -77.4, 77.2, -76.4, JM, .84); [torno([(.10, 0), (.13, .18), (.15, .2), (.12, .2), (0, .15)], 7, x, JM + .84, z, 'telha', col=False) for x, z in ((75.5, -77.1), (75.9, -76.7), (76.5, -77.1), (76.9, -76.7))]; objeto('lampiao', (76.2, JM + .84, -76.8), e=.8, col=False); luz(76.4, JM + 1.9, -76.2, LAMP, 7, 1.4, 1); CHAMA.append(dict(t='brasa', p=[76.2, JM + 1.02, -76.8], s=.11))
    for x, z, n_, a, e, y in ((82.8, -77.2, 'barril', 0, .9, JM), (81.8, -77.3, 'balde', 1., 1., JM), (83.2, -63.6, 'anfora', 0, 1.2, JB), (77.6, -61., 'balde', 2., 1., JB)): prop(n_, x, z, a, e, y=y + 2.4)
    luz(78, 6.2, -74, LUA, 12, 1.2); luz(79, 5.2, -65, (.55, .85, .80), 12, 1.0); luz(73, YP + 2., -63, LUA, 8, .8); FEIXE.append(dict(p=[80.4, JB, -66.6], h=8.2, r0=.5, r1=1.2, c=LUA)); [carta((x, 7.5, z), .3, q.uniform(1.6, 2.4), .4, 'corrente', 1, 1.5) for x, z in ((76, -66), (82, -72))]
    for x, z in ((76, -66), (82, -72)): torno([(.05, 0), (.34, .1), (.42, .34), (.36, .34), (0, .2)], 9, x, 5.0, z, 'ferrugem', col=False); [carta((x, 5.9, z), .9, 1.5, a, 'roseira') for a in (0, 1.57)]
    # ================================================================ JARDIM: PASSEIO DO MURO, MIRANTE, RAMPA
    balaustre((84.1, -57.0), (117., -57.0), YP); balaustre((117., -56.95), (121.9, -56.95), YP); caixa((84, YP - .22, -57.12), (122, YP + .02, -56.9), 'arenito', 1.6, faces='zYy', col=False)
    for k, x in enumerate(range(88, 117, 7)): caixa((x - .3, YP, -54.42), (x + .3, YP + 1.6, -54.02), 'arenito_m', 1.4); torno([(.34, 1.6), (.40, 1.7), (.2, 1.82), (.24, 2.0), (0, 2.3)], 7, x, YP, -54.22, 'arenito'); (luz(x, YP + 2.5, -54.8, LAMP, 8, .9, 1), objeto('lampiao', (x, YP + 1.86, -54.5), e=.9, col=False), CHAMA.append(dict(t='brasa', p=[x, YP + 2.08, -54.5], s=.14))) if k % 2 == 0 else None
    for x, z, n_, a, e in ((76.4, -54.7, 'barril', 0, 1.), (77.3, -54.6, 'caixa', .3, 1.4), (86.2, -54.8, 'banco', .2, 1.), (99.2, -54.7, 'banco', 1.2, 1.), (106.4, -54.6, 'busto', np.pi, 1.6), (92.4, -54.6, 'busto', np.pi, 1.6), (113.6, -54.7, 'canhao', 0., .9)): prop(n_, x, z, a, e, y=YP + 2.)
    CX, CZ_ = 121., -53.9; torno([(3.05, 0), (3.05, .05), (0, .05)], 16, CX, YP, CZ_, 'mosaico', col=False)
    for k in range(8): a = k * np.pi / 4 + .39; torno([(.24, 0), (.24, .18), (.14, .3), (.12, 2.75), (.22, 2.95), (.24, 3.1)], 7, CX + 2.6 * np.sin(a), YP, CZ_ + 2.6 * np.cos(a), 'arenito')
    torno([(2.45, 3.08), (3.0, 3.05), (3.05, 3.3), (2.75, 3.42), (2.2, 4.3), (1.2, 5.0), (.5, 5.25), (.5, 5.9), (.7, 6.0), (.0, 6.6)], 16, CX, YP, CZ_, 'bronze', col=False); torno([(0, 4.4), (1.6, 3.9), (2.45, 3.08)], 16, CX, YP, CZ_, 'damasco', col=False, dentro=False); luz(CX, YP + 2.4, CZ_, VG, 10, 1.7, 1); CHAMA.append(dict(t='brilho', p=[CX, YP + 2.75, CZ_], s=1.1)); torno([(.02, 2.5), (.20, 2.6), (.24, 2.95), (.04, 3.2), (.02, 4.3)], 8, CX, YP, CZ_, 'ouro', col=False, luz=2.3); luz(CX, YP + 6.6, CZ_, VG, 9, 1.0)
    # luneta apontada para o mar, banco em volta
    torno([(.36, 0), (.30, .1), (.10, .2), (.08, 1.05), (.16, 1.12)], 8, 121.8, YP, -51.9, 'ferrugem'); M = ry(.15) @ rx(np.pi / 2 - .12); n = 9
    for r0_, r1_, y0, y1, L in ((.10, .12, -.7, .1, 'ouro'), (.13, .15, .1, .9, 'bronze')): an = np.linspace(0, 2 * np.pi, n + 1); quads([[M @ at(r0_ * np.sin(an[i + u] ), y0 if v == 0 else y1, r0_ * np.cos(an[i + u])) * [1, 1, 1] + [121.8, YP + 1.25, -51.9] for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))] for i in range(n)], [[[i * .2, 0], [i * .2 + .2, 0], [i * .2 + .2, .4], [i * .2, .4]] for i in range(n)], L, col=False, g='duplo')
    for x, z, a in ((118.6, -52.0, .8), (123.8, -55.4, -2.)): prop('banco', x, z, a, 1.2, y=YP + 2.)
    degZ(122, 125, -74, -60, rLar, 16) if False else None
    for z, s in ((-77.2, 1), (-71.4, 1), (-66., 1), (-60.6, 1)): y = rLar(0, z); torno([(.36, 0), (.42, .1), (.36, .2), (.46, .62), (.50, .72), (.42, .72), (.38, .55), (0, .55)], 9, 124.3, y, z, 'telha'); torno([(.05, .5), (.045, 1.5), (0, 1.6)], 5, 124.3, y, z, 'tabua2', col=False); torno([(.18, 1.35), (.52, 1.6), (.58, 1.95), (.36, 2.35), (0, 2.45)], 7, 124.3, y, z, 'sebe', col=False); [torno([(0, -.07), (.07, 0), (0, .07)], 5, 124.3 + .5 * np.sin(b), y + 1.75 + .2 * np.cos(b * 3), z + .5 * np.cos(b), 'sal', col=False) for b in (3.6, 4.5, 5.4)]
    moldura(122., -78., 2., JM, 1.95, 'z', p=.35, s=.3); luz(123.4, 5.4, -75., LUA, 9, 1.); luz(123.4, 6.4, -64., LUA, 9, 1.); tocha(124.95, 3.6, -74.2, -np.pi / 2, r=8); tocha(124.95, 6.2, -62.4, -np.pi / 2, r=8)
    # ================================================================ JARDIM: A ROSEIRA-MÃE (marco: vê-se de todo o jardim)
    RX, RZ = 106.6, -59.4; rm = np.random.default_rng(5)
    def galho(p, d, c, r, k): # árvore de sal, ramificando
        d = d / np.linalg.norm(d); e = p + d * c; pau(p, e, r, 'sal', 6 if k > 2 else 4)
        if k == 0: torno([(0, -.16), (.17, -.02), (.13, .13), (0, .2)], 5, *e, 'sal', col=False, luz=1.25); return
        for _ in range(3 if k > 2 else 2): v = d + rm.normal(size=3) * [.62, .30, .62] + [0, .18, 0]; galho(e, v, c * rm.uniform(.66, .84), r * .64, k - 1)
    torno([(1.15, -.1), (.72, .25), (.5, .9), (.40, 1.8)], 9, RX, JB, RZ, 'sal'); [pau((RX, JB + .5, RZ), (RX + 1.7 * np.sin(a), JB - .1, RZ + 1.7 * np.cos(a)), .15, 'sal', 5) for a in (.4, 1.7, 2.9, 4.1, 5.3)]; [galho(at(RX, JB + 1.6, RZ), at(np.sin(a) * .5, 1., np.cos(a) * .42), 1.75, .26, 4) for a in (.3, 2.4, 4.4)]
    luz(RX + 1.2, JB + 2.6, RZ - 1., VG, 9, 1.3); luz(RX, JB + 6.4, RZ, LUA, 11, 1.3)
    for a, h, l in ((.5, 4.4, 1.2), (1.9, 4.9, 1.5), (3.3, 4.2, 1.1), (4.6, 5.1, 1.7), (5.7, 4.5, 1.3)): x, z = RX + 1.35 * np.sin(a), RZ + 1.35 * np.cos(a); pau((x, JB + h, z), (x, JB + h - l, z), .012, 'corda', 3); torno([(.02, 0), (.12, .06), (.14, .2), (.03, .3)], 6, x, JB + h - l - .3, z, 'ouro', col=False, luz=2.4); CHAMA.append(dict(t='brilho', p=[x, JB + h - l - .15, z], s=.38))
    [pau((RX + s, JB + 3.6, RZ - 1.5), (RX + s, JB + .55, RZ - 1.5), .015, 'corda', 3) for s in (-.28, .28)] if False else None
    # ================================================================ JARDIM: CORETO E O QUE SOBROU DO BAILE
    BX, BZ = 114., -81.6; torno([(2.25, 0), (2.25, .26), (0, .26)], 8, BX, JM, BZ, 'tabua', a0=.39, a1=.39 + 2 * np.pi)
    for k in range(8): a = .39 + k * np.pi / 4; x, z = BX + 2.08 * np.sin(a), BZ + 2.08 * np.cos(a); torno([(.07, .26), (.05, .4), (.045, 2.7), (.10, 2.85)], 6, x, JM, z, 'tabua2')
    torno([(2.0, 2.85), (2.55, 2.72), (2.5, 2.95), (1.7, 3.5), (.5, 4.0), (.12, 4.2), (.16, 4.4), (0, 4.8)], 8, BX, JM, BZ, 'telha', a0=.39, a1=.39 + 2 * np.pi, col=False); torno([(0, 3.6), (2.0, 2.85)], 8, BX, JM, BZ, 'tabua', a0=.39, a1=.39 + 2 * np.pi, col=False)
    y = JM + .26; [cadeira(BX + 1.2 * np.sin(a), BZ + 1.2 * np.cos(a), a + np.pi + .2, y) for a in (2.5, 3.5, 4.6)]
    M = ry(.5) # harpa
    for a, b, r in (((-.32, .05, 0), (-.40, 1.75, 0), .055), ((-.32, .08, 0), (.42, 1.30, 0), .075), ((-.40, 1.72, 0), (.05, 1.62, 0), .05), ((.05, 1.62, 0), (.42, 1.30, 0), .045)): pau(M @ at(*a) + [BX + .5, y, BZ + .9], M @ at(*b) + [BX + .5, y, BZ + .9], r, 'ouro', 5)
    for k in range(7): t = (k + 1) / 8; a, b = at(-.32 + .74 * t, .08 + 1.22 * t, 0), at(-.40 + .45 * min(1, t * 1.5), 1.72 - .10 * t, 0); pau(M @ a + [BX + .5, y, BZ + .9], M @ b + [BX + .5, y, BZ + .9], .006, 'linho', 3)
    M = ry(-.9) @ rx(-.16); [pau(M @ at(*a) + [BX - .9, y, BZ - .3], M @ at(*b) + [BX - .9, y, BZ - .3], r, L, 5) for a, b, r, L in (((0, .1, 0), (0, .62, 0), .20, 'tabua'), ((0, .62, 0), (0, .95, 0), .16, 'tabua'), ((0, .95, 0), (0, 1.5, 0), .028, 'tabua2'))] # violoncelo
    for x, z, a in ((BX - .1, BZ + 1.0, 3.), (BX - 1.35, BZ + .55, 2.)): torno([(.18, 0), (.03, .05), (.02, .95)], 5, x, y, z, 'ferrugem', col=False); M = ry(a) @ rx(-.5); chapa([M @ at(-.22, 0, 0) + [x, y + .95, z], M @ at(.22, 0, 0) + [x, y + .95, z], M @ at(.22, .32, 0) + [x, y + .95, z], M @ at(-.22, .32, 0) + [x, y + .95, z]], 'papel')
    luz(BX, JM + 2.4, BZ, LAMP, 7.5, 1.5, 1); objeto('lampiao', (BX, JM + 2.35, BZ), e=.9, col=False); CHAMA.append(dict(t='brasa', p=[BX, JM + 2.58, BZ], s=.15)); plano(BX - .4, BZ - 1.1, y + .012, 1.1, 1.1, .4, 'papeis')
    # varal de lanternas de papel, de poste a poste
    LA_ = [(89.2, JM + 2.55, -78.6), (98.6, JM + 3.3, -77.6), (106.8, JM + 2.55, -77.4), (113., JM + 3.7, -79.4), (116.6, JM + 2.55, -78.2)]; torno([(.12, 0), (.05, .2), (.04, 3.2), (0, 3.35)], 6, 98.6, JM, -77.6, 'ferrugem')
    for a, b in zip(LA_, LA_[1:]):
        p = corda_(a, b, .55, 7)
        for k in range(1, 7): c = p[k]; e = (.95, .55, .30) if k % 3 == 0 else (.9, .8, .5); torno([(.03, -.34), (.13, -.27), (.15, -.16), (.11, -.05), (.02, 0)], 6, *c, 'papel' if k % 2 else 'ouro', col=False, luz=2.0 if k % 3 else .5); CHAMA.append(dict(t='brilho', p=[c[0], c[1] - .17, c[2]], s=.30)) if k % 3 else None
        m = p[3]; luz(m[0], m[1] - .4, m[2], LAMP, 6.5, .9, 1)
    # mesa de doces, com a toalha até o chão
    for x0, z0, x1, z1 in ((104.8, -83.4, 105.0, -83.2), (107.0, -83.98, 110.2, -83.0)): x1 - x0 > 1 and (caixa((x0, JM, z0), (x1, JM + .84, z1), 'linho', 1.2), [torno([(.17, 0), (.20, .03), (.05, .035), (0, .03)], 9, x, JM + .84, -83.5 + .2 * (-1) ** k, 'aco', col=False) for k, x in enumerate(np.arange(x0 + .4, x1, .62))], torno([(.42, 0), (.42, .16), (.30, .16), (.30, .32), (.18, .32), (.18, .48), (0, .50)], 10, 108.6, JM + .84, -83.5, 'sal', col=False), [objeto('castical', (x, JM + .84, -83.5), e=.5, col=False) for x in (107.4, 109.8)], [vela(x + d, JM + 1.3, -83.5, .06) for x in (107.4, 109.8) for d in (-.15, .15)], luz(108.6, JM + 1.9, -82.4, FOGO, 6, 1.1, 1))
    for x, z, a, d in ((103.9, -80.6, .6, 1), (92.9, -83.0, 1.9, 0), (117.8, -83.2, -.5, 0)): cadeira(x, z, a, JM) if not d else None
    for x, z, y, s in ((97.2, -75.0, JM, 1.6), (109.2, -77.4, JM, 1.8), (90.8, -64.0, JB, 1.4), (116.2, -58.6, JB, 1.5)): plano(x, z, y + .02, s, s, q.uniform(0, 6), 'papeis')
    for x, z, a, w in ((86.4, -96.94, 0, 3.4), (92.6, -96.94, 0, 3.4), (113.6, -96.94, 0, 3.4), (119.4, -96.94, 0, 3.4), (121.95, -88., -np.pi / 2, 4.), (121.95, -93., -np.pi / 2, 4.), (84.05, -91., np.pi / 2, 4.)): parede_(x, JA + 2.2, z, a, w, 4.2, 'roseira')
    for x, z, a, y in ((84.05, -58.8, np.pi / 2, JB), (121.95, -65.6, -np.pi / 2, JB), (92., -57.1, np.pi, JB), (100.4, -57.1, np.pi, JB), (113.6, -57.1, np.pi, JB)): parede_(x, y + 1.9, z, a, 3., 3.6, 'roseira')
    for x in (97.1, 108.9): parede_(x, JA + 3.9, -96.9, 0, 1.5, 3., 'estandarte')
    # balanço da menina, no canto do labirinto
    x, z = 119.4, -61.2; [pau((x + s * .9, JB, z + e), (x + s * .9, JB + 2.4, z), .06, 'tabua2', 5) for s in (-1, 1) for e in (-.45, .45)]; pau((x - 1.05, JB + 2.4, z), (x + 1.05, JB + 2.4, z), .06, 'tabua2', 5); [pau((x + s, JB + 2.4, z), (x + s, JB + .52, z + .16), .013, 'corda', 3) for s in (-.27, .27)]; caixa((x - .34, JB + .47, z + .04), (x + .34, JB + .52, z + .28), 'tabua', 1.2, col=False)
    # ================================================================ TORRE: QUARTO DAS AMAS
    # a maquete: a própria torre, de brinquedo, com uma janela acesa
    x, z = 111.6, -113.6; caixa((x - .55, F1, z - .55), (x + .55, F1 + .5, z + .55), 'tabua', 1.2); caixa((x - .34, F1 + .5, z - .34), (x + .34, F1 + 2.0, z + .34), 'lasca', 1.2, uv=.7); [caixa((x - .40, F1 + h, z - .40), (x + .40, F1 + h + .06, z + .40), 'arenito', 1.2, col=False) for h in (.85, 1.25, 1.65, 2.0)]; [caixa((x + u * .33 - .06, F1 + 2.06, z + v * .33 - .06), (x + u * .33 + .06, F1 + 2.2, z + v * .33 + .06), 'arenito', 1.2, col=False) for u in (-1, 0, 1) for v in (-1, 0, 1) if u or v]; caixa((x - .52, F1 + .5, z + .1), (x + .52, F1 + .78, z + .5), 'telha', 1.2, col=False); caixa((x - .36, F1 + 1.76, z - .06), (x - .335, F1 + 1.92, z + .06), 'ouro', 1.2, col=False, luz=3.); luz(x - .7, F1 + 1.85, z, (1., .66, .30), 3., 1.1); CHAMA.append(dict(t='brilho', p=[x - .38, F1 + 1.84, z], s=.22))
    # banheira das amas
    x, z = 101.6, -111.2; n = 14; an = np.linspace(0, 2 * np.pi, n + 1); pf = [(.55, .1), (.72, .25), (.80, .62), (.84, .64), (.76, .60), (.66, .30), (0, .26)]; V_ = [at(x + r * 1.35 * np.sin(c), F1 + h, z + r * .85 * np.cos(c)) for r, h in pf for c in an]; [quads([[V_[k * (n + 1) + i], V_[k * (n + 1) + i + 1], V_[(k + 1) * (n + 1) + i + 1], V_[(k + 1) * (n + 1) + i]] for i in range(n)], [[[i * .25, -k * .3], [(i + 1) * .25, -k * .3], [(i + 1) * .25, -(k + 1) * .3], [i * .25, -(k + 1) * .3]] for i in range(n)], 'bronze') for k in range(len(pf) - 1)]; plano(x, z, F1 + .52, 1.7, 1.05, 0, 'mare', luz=1.2); luz(x, F1 + 1.1, z, MAR, 4., 1.0); prop('balde', 100.1, -111.9, 0, 1.0, y=F1 + 2.); prop('jarro', 103.2, -110.4, 1., .9, y=F1 + 2.) if False else None
    # biombo, armário, cavalinho de pau, cama das amas, teias
    for k in range(4): x0, z0 = 103.9 + (k % 2) * .28, -112.6 + k * .74; M = ry(np.pi / 2 + (.38 if k % 2 else -.38)); caixa((-.40, .06, -.02), (.40, 1.85, .02), 'damasco', 1.2, M=M, t=(x0, F1, z0)); [caixa((s * .40 - .025, 0, -.03), (s * .40 + .025, 1.92, .03), 'tabua2', 1.2, M=M, t=(x0, F1, z0), col=False) for s in (-1, 1)]
    caixa((99.05, F1, -119.9), (99.8, F1 + 2.4, -118.6), 'lambri', 1.3, uv=1.6); caixa((99.03, F1 + 2.4, -120.), (99.9, F1 + 2.52, -118.5), 'tabua2', 1.2, col=False); [torno([(0, 0), (.03, .03), (0, .06)], 5, 99.84, F1 + 1.2, z, 'ouro', col=False) for z in (-119.35, -119.15)]
    x, z = 107.9, -113.4; M = ry(-.7); [pau(M @ at(*a) + [x, F1, z], M @ at(*b) + [x, F1, z], r, L, 5) for a, b, r, L in (((0, .62, -.34), (0, .62, .30), .15, 'tabua'), ((0, .66, .28), (0, 1.02, .46), .09, 'tabua'), ((0, 1.02, .42), (0, .94, .70), .075, 'tabua'), ((-.10, .55, .24), (-.16, .10, .34), .035, 'tabua2'), ((.10, .55, .24), (.16, .10, .34), .035, 'tabua2'), ((-.10, .55, -.28), (-.16, .10, -.38), .035, 'tabua2'), ((.10, .55, -.28), (.16, .10, -.38), .035, 'tabua2'), ((-.16, .20, -.56), (-.16, .05, 0), .03, 'tapete'), ((-.16, .05, 0), (-.16, .20, .56), .03, 'tapete'), ((.16, .20, -.56), (.16, .05, 0), .03, 'tapete'), ((.16, .05, 0), (.16, .20, .56), .03, 'tapete'))]
    for x, z in ((112.5, -118.0), (112.5, -120.6)) if False else (): pass
    caixa((111.3, F1, -110.6), (112.9, F1 + .45, -108.3), 'tabua', 1.2) if False else None
    for x, y, z, a, s in ((99.04, F1 + 3.8, -123.4, np.pi / 2, 1.1), (112.96, F1 + 3.8, -108.7, -np.pi / 2, 1.1), (99.04, F2 + 4.4, -121.6, np.pi / 2, 1.2), (99.04, F3 + 5.0, -123.2, np.pi / 2, 1.4), (100.04, F4 + 3.4, -120.4, np.pi / 2, 1.1)): parede_(x, y, z, a, s, s, 'teia')
    for k in range(9): a = q.uniform(0, 6); x, z = q.uniform(102, 111), q.uniform(-120.6, -110); caixa((-.07, 0, -.07), (.07, .14, .07), str(q.choice(['azul', 'veludo', 'tabua', 'ouro'])), 1.2, M=ry(a), t=(x, F1, z), col=False) # blocos de montar
    # ================================================================ TORRE: TERRAÇO DAS AMAS (vista do jardim e da janela acesa)
    degZ(104, 108, -103, -107, rTer, 7); moldura(106., -107.45, 2., F1, 2.05, p=.5, s=.35); caixa((94.6, YT - .7, -98.05), (117.4, YT + 1.3, -97.7), 'arenito', 1.8, faces='ZYyxX', col=False); [caixa((x0, YT - .7, -107.4), (x1, YT + 1.3, -97.7), 'arenito', 1.8, faces=fc + 'Y', col=False) for x0, x1, fc in ((94.6, 94.95, 'x'), (117.05, 117.4, 'X'))]
    [torno([(.30, 1.15), (.38, 1.25), (.38, 1.4), (.16, 1.5), (.20, 1.7), (0, 2.0)], 7, x, YT, -97.9, 'arenito', col=False) for x in (95.2, 100.6, 111.4, 116.8)]
    for x, z, r_, h in ((97.6, -105.4, .62, 2.6), (99.1, -105.6, .48, 2.0)): torno([(r_, 0), (r_, h), (r_ + .12, h + .05), (r_ + .12, h + .25), (r_ - .12, h + .25), (r_ - .14, h - .4)], 8, x, YT, z, 'parede', uv=(2, 2)); luz(x, YT + h + .5, z, FOGO, 4, .5, 1)
    p0, p1 = (109.6, YT + 2.0, -106.0), (116.4, YT + 2.1, -99.2); [torno([(.10, 0), (.05, .15), (.045, 2.05), (0, 2.1)], 5, a, YT, c, 'tabua2') for a, _, c in (p0, p1)]; p = corda_(p0, p1, .22, 8); ang = np.arctan2(-(p1[2] - p0[2]), p1[0] - p0[0])
    for k in range(1, 8): # vestidinhos azuis no varal, todos iguais
        c = p[k]; M = ry(ang + q.uniform(-.06, .06)); w = q.uniform(-.05, .05); V_ = [(-.13, 0), (.13, 0), (.10, -.30), (.30, -.82), (-.30, -.82), (-.10, -.30)]; R_v = [M @ at(a, b, w * -b * 2) + c for a, b in V_]; uv = [[.3 + a, -b] for a, b in V_]; L = 'azul' if k != 4 else 'linho'; [quads([[R_v[i] for i in o]], [[uv[i] for i in o]], L, col=False, g='duplo') for o in ((5, 2, 1, 0), (4, 3, 2, 5))]; [chapa([M @ at(s * .13, -.20, 0) + c, M @ at(s * .30, -.26, 0) + c, M @ at(s * .28, -.14, 0) + c, M @ at(s * .12, -.02, 0) + c], L) for s in (-1, 1)]
    x, z = 102.0, -99.0; caixa((x - .9, YT, z - .25), (x + .9, YT + .46, z + .25), 'arenito_m', 1.2); [torno([(.05, 0), (.05, .05), (0, .05)], 6, x + d, YT + .46, z, 'ouro', col=False) for d in (.5,)]; plano(x + 1.9, z - .2, YT + .015, .7, .7, .3, 'papeis')
    for x, z, n_, a, e in ((96., -99., 'busto', .8, 1.7), (116., -106.2, 'estatua', -2.4, .85), (112.4, -98.8, 'balde', 0, 1.), (113.4, -99.1, 'caixa', .3, 1.3), (96.2, -102.4, 'barril', 0, 1.)): prop(n_, x, z, a, e, y=YT + 2.)
    luz(106, YT + 2.6, -101, LUA, 12, 1.3); luz(97.5, YT + 2.4, -100, LUA, 9, .8); luz(114, YT + 2.4, -102, LUA, 9, .9); tocha(103.4, F1 + 1.9, -106.95, 0, r=8); tocha(108.6, F1 + 1.9, -106.95, 0, r=8)
    # ================================================================ TORRE: RELÓGIO (passarela e sótão do relojoeiro)
    H2 = F2 + 2.45; n = 11
    for k in range(n): xa, xb = 111. - 7. * k / n, 111. - 7. * (k + 1) / n; h = F2 + 2.45 * (k + 1) / n; caixa((xb, h - .10, -109.5), (xa, h, -108.05), 'tabua', 1.3, col=False)
    quads([[[111., F2, -108.02], [111., F2, -109.5], [104., H2, -109.5], [104., H2, -108.02]][::-1]], [[[0, 0]] * 4], 'laje', g='invisivel'); quads([[[111., F2 - .1, -109.5], [104., H2 - .1, -109.5], [104., H2 - .22, -109.5], [111., F2 - .1, -109.5]]], [[[0, 0], [3, 0], [3, .1], [0, .1]]], 'tabua2', col=False, g='duplo'); pau((111., F2 + .06, -109.45), (104., H2 - .05, -109.45), .07, 'tabua2', 4)
    a_, b_ = at(110.6, F2 + .1, -109.5), at(104., H2, -109.5); quads([[a_, b_, b_ + [0, .95, 0], a_ + [0, .95, 0]], [b_, a_, a_ + [0, .95, 0], b_ + [0, .95, 0]]], [[[0, 0]] * 4] * 2, 'laje', g='invisivel'); [pau((x, F2 + 2.45 * (111 - x) / 7, -109.47), (x, F2 + 2.45 * (111 - x) / 7 + .9, -109.47), .025, 'ferrugem', 4) for x in (110.2, 108.4, 106.6, 104.8)]; pau((110.4, F2 + 1.12, -109.47), (104., H2 + .9, -109.47), .03, 'ferrugem', 4)
    caixa((99.03, H2 - .16, -111.4), (104., H2, -108.03), 'tabua', 1.3); [torno([(.13, 0), (.10, .2), (.09, 2.3), (.16, 2.6)], 6, x, F2, z, 'tabua2') for x, z in ((103.8, -111.2), (99.3, -111.2))]; balaustre((99.1, -111.32), (103.9, -111.32), H2, .85, 'tabua2'); balaustre((103.92, -111.3), (103.92, -109.6), H2, .85, 'tabua2')
    caixa((99.15, H2, -109.2), (101.0, H2 + .38, -108.2), 'tabua2', 1.2); caixa((99.2, H2 + .38, -109.15), (100.95, H2 + .5, -108.25), 'linho', 1.2, col=False); mesa_(101.7, -108.8, 103.2, -108.1, H2, .74); [torno([(r_, -.03), (r_ + .03, 0), (r_, .03), (r_ - .05, 0)], 9, x, H2 + .78, z, L, col=False) for x, z, r_, L in ((101.95, -108.5, .13, 'bronze'), (102.3, -108.35, .09, 'ouro'), (102.9, -108.5, .16, 'bronze'))]; objeto('castical', (102.6, H2 + .74, -108.4), e=.45, col=False); vela(102.6, H2 + 1.12, -108.4, .06); luz(102.4, H2 + 1.3, -109., FOGO, 6.5, 1.5, 1); pilha(99.5, -110.6, H2, 6); pilha(99.95, -110.9, H2, 4)
    for x, y, z, r_, e in ((104.4, F2 + 4.1, -123.6, .8, 'z'), (108.3, F2 + 4.3, -123.6, .6, 'z'), (112.6, F2 + 3.6, -118.6, 1.1, 'x'), (112.6, F2 + 1.5, -120.4, .9, 'x')): roda(x, y, z, r_, e, 10)
    x, z = 109.2, -115.4; pau((x, F2 + 4.95, z), (x + .5, F2 + 1.5, z), .03, 'ferrugem', 4); torno([(0, -.32), (.36, -.12), (.40, 0), (.36, .12), (0, .32)], 10, x + .5, F2 + 1.3, z, 'ouro') # pêndulo parado
    for x, z, s in ((104.2, -120.8, 1.5), (102.4, -113.8, 1.2)): plano(x, z, F2 + .015, s, s, q.uniform(0, 6), 'papeis')
    # ================================================================ TORRE: SALÃO DE PREGO E ESCADAS
    for z, L in ((-119.4, 'ret_piloto'), (-113.6, 'ret_piloto')): # o mesmo retrato, riscado, dos dois lados
        for x, a in ((99.04, np.pi / 2), (112.96, -np.pi / 2)): quadro(x, F3 + 2.7, z, a, L, 1.5, .8); [pau((x + (.05 if a > 0 else -.05), F3 + 2.7 + d, z - .6), (x + (.05 if a > 0 else -.05), F3 + 2.5 + d, z + .6), .02, 'ferrugem', 3) for d in (-.3, .05, .4)]
    for x, z, h in ((102.2, -119., 2.6), (109.8, -119., 2.9), (102.6, -112.4, 3.1), (109.4, -112.4, 2.5)): carta((x, F3 + 6.6, z), .34, 6.6 - h, q.uniform(0, 3), 'corrente', 1, 3); torno([(.0, -.05), (.26, 0), (.30, .16), (.24, .16), (.20, .05), (0, .03)], 8, x, F3 + h - .1, z, 'ferrugem', col=False)
    for x in (103., 109.): parede_(x, F3 + 4.3, -123.94, 0, 1.7, 3.4, 'estandarte')
    for x, z in ((100.0, -110.2), (112.0, -110.4), (100.2, -118.), (111.9, -122.6)): # coroas que não serviram
        for k in range(4): M = rx(q.uniform(-.7, .7)) @ rz(q.uniform(-.7, .7)); u, v = x + q.uniform(-.28, .28), z + q.uniform(-.28, .28); n = 8; an = np.linspace(0, 2 * np.pi, n + 1); quads([[M @ at(.13 * np.sin(an[i]), 0, .13 * np.cos(an[i])) + [u, F3 + .10 + k * .05, v], M @ at(.13 * np.sin(an[i + 1]), 0, .13 * np.cos(an[i + 1])) + [u, F3 + .10 + k * .05, v], M @ at(.15 * np.sin(an[i + 1]), .16 if i % 2 else .09, .15 * np.cos(an[i + 1])) + [u, F3 + .10 + k * .05, v], M @ at(.15 * np.sin(an[i]), .09 if i % 2 else .16, .15 * np.cos(an[i])) + [u, F3 + .10 + k * .05, v]] for i in range(n)], [[[i * .1, .2], [i * .1 + .1, .2], [i * .1 + .1, 0], [i * .1, 0]] for i in range(n)], 'ouro', col=False, g='duplo')
    for x, y, z, a, L in ((114.05, 9.4, -115.6, np.pi / 2, 'ret_rainha'), (95.05, F1 + 5.6, -117.4, np.pi / 2, 'ret_iris'), (116.95, F2 + 6.4, -113.2, -np.pi / 2, 'ret_iris'), (95.05, F3 + 7.4, -118.6, np.pi / 2, 'ret_iris')): quadro(x, y, z, a, L, .95, .9)
    for x, y, z, a in ((116.95, F1 - .1, -110.0 - 3.4, -np.pi / 2),): parede_(x, y + 1.1, z, a, 1.2, 2.4, 'estandarte')
    # ================================================================ TORRE: ESCONDERIJO DA MENINA (atrás do papel de parede)
    for x, y, z, a, w in ((112.96, F4 + 1.2, -118.2, -np.pi / 2, 1.7), (112.96, F4 + 1.15, -115.4, -np.pi / 2, 1.8), (112., F4 + 1.2, -119.94, 0, 1.7), (111.04, F4 + 1.2, -116.6, np.pi / 2, 1.8)): parede_(x, y, z, a, w, w, 'desenhos')
    parede_(112.96, F4 + 1.35, -113.2, -np.pi / 2, 1.5, 1.5, 'riscos'); parede_(112., F4 + 1.3, -112.06, np.pi, 1.5, 1.5, 'riscos'); luz(112., F4 + 1.3, -117.4, FOGO, 6., 1.5, 1); luz(112., F4 + 1.2, -113.6, (.5, .75, 1.1), 4, .8); [torno([(.03, 0), (.03, h), (0, h)], 6, 112.6, F4, z, 'linho', col=False, luz=2.) or vela(112.6, F4 + h + .06, z, .06) for z, h in ((-119.2, .12), (-119.5, .2))]
    for k in range(7): # sete barquinhos, do maior para o menor
        s = .30 - k * .025; x, z = 111.7 + .12 * (k % 2), -118.9 + k * .52; M = ry(.3 + k * .4); caixa((-s * .35, 0, -s), (s * .35, s * .4, s), 'tabua', 1.2, M=M, t=(x, F4, z), col=False); chapa([M @ at(0, s * .45, -s * .1) + [x, F4, z], M @ at(0, s * .45, s * .8) + [x, F4, z], M @ at(0, s * .55, s * .1) + [x, F4, z], M @ at(0, s * 2., -s * .05) + [x, F4, z]], 'linho')
    caixa((111.2, F4, -114.9), (111.9, F4 + .16, -113.9), 'azul', 1.2, col=False); objeto('concha', (112.3, F4 + .02, -114.4), ry(1.), 3., col=False)
    # ================================================================ ALTO DA TORRE: estandartes no parapeito
    for a in (1.2, 2.0, 2.8, 3.6, 4.4, 5.2): x, z = TX + 9.35 * np.sin(a), TZ + 9.35 * np.cos(a); torno([(.09, 0), (.06, .2), (.05, 4.4), (.10, 4.5), (0, 4.8)], 6, x, FT, z, 'ferrugem'); carta((x - .5 * np.sin(a), FT + 4.35, z - .5 * np.cos(a)), 1.2, 2.5, a + np.pi / 2, 'estandarte'); pau((x, FT + 4.4, z), (x - 1.1 * np.sin(a), FT + 4.35, z - 1.1 * np.cos(a)), .03, 'ferrugem', 4)
    # ================================================================ OSSÁRIO: nave, monte e galeria
    def monte(x, z, y, r, h, n): # monte de ossos com crânios por cima
        torno([(r, -.05), (r * .82, h * .30), (r * .55, h * .66), (r * .22, h * .93), (0, h)], 11, x, y, z, 'ossos', uv=(1.3, 1.3))
        for k in range(n): a, t = q.uniform(0, 6.28), q.uniform(.05, .97); R1 = r * (1 - t) ** .72; yy = y + h * t ** .95; c, s = np.cos(a), np.sin(a); caveira(x + R1 * s, yy, z + R1 * c, a + q.uniform(-.7, .7), 1.25, q.uniform(-.2, .7)) if k % 2 else ossinho((x + R1 * s, yy + .05, z + R1 * c), (x + (R1 + .16) * s + .3 * c, yy - .02, z + (R1 + .16) * c - .3 * s), .032)
    monte(-55, -54, OY, 1.75, 2.5, 34); FEIXE.append(dict(p=[-55, OY + 2.2, -54], h=7.4, r0=.7, r1=1.5, c=(.55, .85, .62))); luz(-55, OY + 5.4, -54, (.6, .95, .7), 13, 2.0); [carta((-55 + a, OY + 9.7, -54 + b), .34, 5.2, a, 'corrente', 1, 4) for a, b in ((.5, .2), (-.4, -.4))]; torno([(1.2, 9.4), (1.2, 10.1)], 10, -55, OY, -54, 'teto', dentro=True, col=False); torno([(0, 10.05), (1.2, 10.05)][::-1], 10, -55, OY, -54, 'veludo', col=False, luz=.1)
    for a, b in ((-60.6, -55.), (-55., -49.4)):
        for z in (-58.4, -49.6): arco((a, z), (b, z), OY + 7.4, 1.2, .55, .6)
    for x0, x1 in ((-64, -62), (-57, -54), (-49, -46)): pass
    for x in (-63.9, -59.5, -55., -50.5, -46.1): coluna(x, -46.05, YO, YO + 2.95, .24)
    balaustre((-63.9, -46.05), (-46.1, -46.05), YO, .82, 'arenito'); caixa((-64, YO - .30, -46.2), (-46, YO + .02, -45.9), 'arenito', 1.5, faces='zYy', col=False); moldura(-39, -52.95, 2., YO, 1.9, p=.4, s=.3); tocha(-38.05, YO + 1.9, -48.6, -np.pi / 2, r=7); tocha(-43., YO + 1.9, -42.05, np.pi, r=7)
    for x, z, a in ((-61.4, -42.05, np.pi), (-52.4, -42.05, np.pi)): tocha(x, YO + 2.1, z, a, r=8.5)
    for x, w_ in ((-57., 2.6), (-48.4, 2.)): caixa((x - w_ / 2, YO, -43.0), (x + w_ / 2, YO + .62, -42.1), 'arenito_m', 1.2); caixa((x - w_ / 2 - .06, YO + .62, -43.06), (x + w_ / 2 + .06, YO + .74, -42.04), 'arenito', 1.2)
    for x in (-57.8, -57.2, -56.5): caveira(x, YO + .76, -42.5, np.pi + q.uniform(-.4, .4), 1.2)
    for x, z, h in ((-62.4, -60.8, 1.), (-47.4, -57., .7)): monte(x, z, OY, h * .95, h * .8, 9)
    # nicho de Inês: o único com uma vela acesa e a pintura azul
    caixa((-49.35, YO, -43.2), (-47.45, YO + .02, -42.0), 'azul', 1.2, col=False); vela(-49.1, YO + .86, -42.5, .08); torno([(.04, .74), (.035, .84), (0, .84)], 5, -49.1, YO, -42.5, 'linho', col=False, luz=2.); luz(-48.4, YO + 1.4, -43.4, FOGO, 4.5, 1.2, 1); caixa((-49.0, YO + .8, -42.09), (-47.8, YO + 2.0, -42.03), 'azul', 1.2, col=False); caixa((-48.9, YO + .9, -42.12), (-47.9, YO + 1.9, -42.06), 'placa', 1.2, col=False)
    # escrivaninha do ajudante, com janela sobre a Sala das Contas
    mesa_(-66.6, -46.6, -65.2, -45.4, YO, .78); cadeira(-65.9, -44.9, np.pi, YO); y = pilha(-66.4, -46.3, YO + .78, 4); objeto('castical', (-65.5, YO + .78, -46.2), e=.5, col=False); vela(-65.5, YO + 1.2, -46.2, .07); luz(-65.4, YO + 1.7, -46.8, FOGO, 6.5, 1.5, 1); [pilha(x, z, YO, n, 1.15) for x, z, n in ((-64.4, -42.5, 9), (-64.9, -42.4, 6), (-66.6, -42.6, 12), (-66.2, -43.1, 5))]; plano(-65.2, -48.2, YO + .015, 1.5, 1.5, .6, 'papeis'); parede_(-64.04, YO + 1.7, -48.4, -np.pi / 2, 1.6, 1.6, 'riscos'); [pau((-67., YO + .8, z), (-67., YO + 2.5, z), .03, 'ferrugem', 4) for z in (-49., -48.)]; caixa((-67.12, YO + .74, -50.), (-66.9, YO + .84, -47.), 'arenito_m', 1.3)
    # paredes invisíveis para quem tem o salto: vão atrás da estufa e telhado por cima do terraço
    barreira((82.8, -57.0), (84.9, -57.0), YP, 4.); barreira((84.02, -59.98), (84.02, -57.0), JB - .1, 9.); barreira((94.9, -106.6), (117.1, -106.6), YT + 3.4, 9.); barreira((124.96, -80.), (124.96, -57.), JM, 11.); [torno([(r_ - .1, h), (0, h + .02)], 8, x, YT, z, 'laje') for x, z, r_, h in ((97.6, -105.4, .62, 2.7), (99.1, -105.6, .48, 2.1))]; barreira((95.05, -107.), (95.05, -98.), YT + 1.2, 9.)
    # ================================================================ OSSÁRIO: A FILA
    for x in (-58., -50.): moldura(x, -40.95, 2., OY, 1.95, p=.4, s=.3)
    def cordao(x0, x1, z): # poste e corda de veludo
        n = max(1, round((x1 - x0) / 2.2)); X = np.linspace(x0, x1, n + 1); [torno([(.20, 0), (.18, .05), (.04, .10), (.035, .92), (.08, .98), (0, 1.06)], 7, x, OY, z, 'bronze', col=False) for x in X]; [corda_((a, OY + .9, z), (b, OY + .9, z), .16, 5, .035, 'veludo') for a, b in zip(X, X[1:])]; barreira((x0, z), (x1, z), OY, 1.05)
    cordao(-61.9, -51.4, -37.4); cordao(-58.6, -48.1, -34.8)
    F_ = [(-55.9, -38.1), (-54.6, -38.2), (-53.3, -38.0), (-52.0, -38.2), (-49.0, -37.6), (-48.9, -36.2), (-50.6, -35.5), (-52.1, -35.6), (-53.6, -35.5), (-55.2, -35.6), (-56.7, -35.5), (-60.6, -34.0), (-58.6, -34.1), (-57.2, -34.0)]; ro = [np.pi / 2] * 4 + [.2, 0.] + [-np.pi / 2] * 5 + [np.pi / 2] * 3 # a fila anda em direção ao guichê
    for k, ((x, z), a) in enumerate(zip(F_, ro)): kw = [dict(), dict(bD=(-.10, -.18, .34)), dict(cab=.35, curva=.16), dict(bE=(-.14, -.30, .26), bD=(-.14, -.30, .26)), dict(cab=-.2, bD=(.02, -.55, .30))][k % 5]; esqueleto(x, z, OY, a + q.uniform(-.2, .2), **kw)
    caixa((-54.4, OY, -31.3), (-49.4, OY + 1.05, -30.8), 'tabua2', 1.3); caixa((-54.5, OY + 1.05, -31.42), (-49.3, OY + 1.14, -30.7), 'tabua', 1.3); [pau((x, OY + 1.14, -31.0), (x, OY + 2.6, -31.0), .04, 'ouro', 5) for x in np.arange(-54.3, -49.2, .5)]; caixa((-54.5, OY + 2.6, -31.12), (-49.3, OY + 2.75, -30.9), 'tabua', 1.3, col=False); barreira((-54.4, -31.0), (-49.4, -31.0), OY, 3.2); quads([[[-52.7, OY + 2.75, -31.13], [-51.1, OY + 2.75, -31.13], [-51.1, OY + 3.35, -31.13], [-52.7, OY + 3.35, -31.13]][::-1]], [[[0, 0], [.999, 0], [.999, .999], [0, .999]][::-1]], 'placa', col=False, g='duplo')
    pilha(-53.6, -30.95, OY + 1.14, 7); objeto('sino', (0, 0, 0)) if False else sino(-51.2, OY + 1.14, -31.1, .28, .0); objeto('lampiao', (-52.4, OY + 1.14, -31.15), e=.9, col=False); CHAMA.append(dict(t='brasa', p=[-52.4, OY + 1.36, -31.15], s=.13)); luz(-52.2, OY + 2., -32.2, LAMP, 8, 1.8, 1)
    for x, z, a in ((-61.95, -38.6, np.pi / 2), (-48.05, -35.4, -np.pi / 2), (-61.95, -32.4, np.pi / 2)): tocha(x, OY + 2., z, a, r=8, i=1.4)
    luz(-55, OY + 3., -36.4, (.5, .85, .6), 10, 1.1); parede_(-57.6, OY + 1.7, -30.06, np.pi, 1.9, 1.9, 'riscos'); parede_(-60., OY + 1.7, -30.06, np.pi, 1.9, 1.9, 'riscos'); plano(-56.4, -32.2, OY + .015, 1.6, 1.6, 1., 'papeis'); [prop('banco', x, -30.7, q.uniform(0, 3), 1., y=OY + 2.) for x in (-58.6, -60.8)]
    # ================================================================ SALA DAS CONTAS: a balança (marco) e as montanhas de livros
    bx, bz = -75.5, -54.; Y = OY + 6.6; pau((bx, OY + 9.4, bz), (bx, Y, bz), .07, 'ferrugem', 5); M = rz(-.16); A_ = lambda u: M @ at(u, 0, 0) + [bx, Y, bz]; pau(A_(-3.1), A_(3.1), .11, 'bronze', 6); torno([(0, -.3), (.26, -.1), (.30, .12), (.12, .34), (0, .4)], 8, bx, Y, bz, 'ouro', col=False)
    for u, L in ((-3.0, 'ouro'), (3.0, 'osso')):
        c = A_(u); h = c[1] - 2.3; [pau(c, (c[0] + .85 * np.sin(a), h, bz + .85 * np.cos(a)), .016, 'ferrugem', 3) for a in (0, 2.09, 4.19)]; torno([(0, -.26), (.55, -.18), (.92, .02), (.96, .06), (.88, .04), (.5, -.10), (0, -.16)], 12, c[0], h, bz, 'bronze', col=False)
        if L == 'ouro': torno([(.72, -.04), (.5, .16), (.2, .30), (0, .34)], 9, c[0], h, bz, 'ouro', col=False)
        else: [caveira(c[0] + .34 * np.sin(a) * (k > 0), h + (0 if k else .2), bz + .34 * np.cos(a) * (k > 0), a, 1.5) for k, a in enumerate((0, 1., 2.2, 3.4, 4.7))]
    for x, z, n_ in ((-83.3, -61.2, 14), (-82.7, -61.4, 9), (-83.4, -60.6, 7), (-81.6, -61.5, 5), (-68.0, -61.4, 13), (-67.6, -60.7, 9), (-68.7, -61.5, 6), (-83.4, -46.8, 12), (-82.8, -46.5, 8), (-83.5, -47.5, 6), (-68.2, -46.6, 10), (-67.6, -47.2, 14), (-76.2, -61.6, 8), (-75.4, -61.5, 5), (-74.6, -46.5, 9)): pilha(x, z, OY, n_, 1.35)
    for x, z, a in ((-79.6, -61.94, 0), (-71.6, -61.94, 0), (-79.6, -46.06, np.pi), (-71.6, -46.06, np.pi)): parede_(x, OY + 3.4, z, a, 1.8, 1.8, 'riscos')
    for x, z, s in ((-80.4, -50.4, 1.8), (-71.2, -57.4, 1.8), (-77.4, -59., 1.6), (-73.4, -49.2, 1.5)): plano(x, z, OY + .015, s, s, q.uniform(0, 6), 'papeis')
    # ================================================================ BOA HORA: três conveses
    cz_ = lambda a, b, L='casco', **k: caixa(a, b, L, 1.4, uv=2.4, **k); X0, X1, Z0, Z1 = 51.5, 62.5, 28.5, 36.; YC, YD = -5., .7 # YC: piso do rancho; YD: tombadilho
    cz_((X0, YC, Z0), (X1, YD + .02, Z0 + .22)); cz_((X0, YC, Z1 - .22), (X1, YD + .02, Z1)); cz_((X1 - .22, YC, Z0), (X1, YD + .02, Z1)) # costados e popa
    cz_((X0, YC, Z0), (X0 + .22, YD + .02, 31.2)); cz_((X0, YC, 33.6), (X0 + .22, YD + .02, Z1)); cz_((X0, -2.4, 31.2), (X0 + .22, YD + .02, 33.6)) # proa partida, com outro rombo
    HX0, HX1, HZ1 = 51.9, 58., 30.35 # boca da escada no tombadilho
    for a, b in (((X0, HZ1), (X1, Z1)), ((HX1, Z0), (X1, HZ1)), ((X0, Z0), (HX0, HZ1)), ((HX0, Z0), (HX1, Z0 + .24))): cz_((a[0], YD - .24, a[1]), (b[0], YD, b[1]), 'tabua')
    rE = lambda x: YC + (YD - YC) * (62.1 - x) / 9.6; n = 18
    for k in range(n): xa = 62.1 - 9.6 * k / n; xb = 62.1 - 9.6 * (k + 1) / n; h = rE(xb); caixa((xb, h - .09, Z0 + .24), (xa, h, HZ1), 'tabua', 1.3, col=False)
    quads([[[62.1, YC, Z0 + .22], [62.1, YC, HZ1], [52.5, YD, HZ1], [52.5, YD, Z0 + .22]]], [[[0, 0]] * 4], 'laje', g='invisivel'); quads([[[62.1, YC, Z0 + .22], [62.1, YC, HZ1], [52.5, YD - .05, HZ1], [52.5, YD - .05, Z0 + .22]][::-1]], [[[0, 0], [0, 1], [5, 1], [5, 0]]], 'tabua2', col=False); caixa((51.9, YD - .24, Z0 + .24), (52.5, YD, HZ1), 'tabua', 1.3); pau((62.1, YC - .05, HZ1), (52.5, YD - .1, HZ1), .08, 'tabua2', 4)
    # rancho: redes de dormir, baús, mesa
    for x in (53.4, 56.4, 59.4, 62.1): pau((x, YC, 33.2), (x, YD - .2, 33.2), .10, 'tabua2', 5); pau((x, YD - .36, Z0 + .3), (x, YD - .36, Z1 - .2), .09, 'tabua2', 4)
    for k, (x, z, h) in enumerate(((54.9, 32.4, 1.9), (54.9, 34.5, 1.5), (57.9, 32.5, 1.6), (57.9, 34.6, 2.0), (60.7, 34.7, 2.4), (54.9, 34.5, 2.8), (57.9, 32.5, 2.8))): # rede: pano em barriga de poste a poste
        n = 6; L_ = 1.42; pr = [at(x - L_ + 2 * L_ * i / n, YC + h - .42 * np.sin(np.pi * i / n), z) for i in range(n + 1)]; lg = [.06 + .34 * np.sin(np.pi * i / n) for i in range(n + 1)]
        for s in (-1, 1): quads([[pr[i], pr[i + 1], pr[i + 1] + [0, .26 * np.sin(np.pi * (i + 1) / n), s * lg[i + 1]], pr[i] + [0, .26 * np.sin(np.pi * i / n), s * lg[i]]] for i in range(n)], [[[i * .4, 0], [i * .4 + .4, 0], [i * .4 + .4, .5], [i * .4, .5]] for i in range(n)], 'azul' if k == 6 else 'linho', col=False, g='duplo')
    mesa_(54.2, -1, 54.3, -1, 0) if False else mesa_(60.0, 31.0, 61.6, 32.2, YC, .74); [torno([(.05, 0), (.06, .10), (0, .10)], 6, x, YC + .74, z, 'aco', col=False) for x, z in ((60.3, 31.3), (61.2, 31.9), (61.3, 31.3))]; plano(60.8, 31.6, YC + .75, .8, .8, .5, 'papeis')
    for x, z, n_, a, e in ((52.6, 35.2, 'caixa2', .1, 1.1), (53.6, 35.3, 'caixa', .2, 1.3), (56.2, 35.4, 'barril', 0, .9), (59.0, 35.3, 'caixa', -.1, 1.4), (52.4, 30.9, 'balde', 0, 1.)): prop(n_, x, z, a, e, y=YC + 2.)
    luz(56.4, -2.2, 33, MAR, 9, 1.4); luz(60.8, -2.4, 32, (.95, .72, .42), 6, 1.2); fungo(53., YC, 34.4, 4, 4., .8); fungo(61.6, YC, 35.2, 4, 4., .8); fungo(52.6, YC, 31.6, 4, 4., .7)
    # casco por fora: cintas, portinholas com canhão, costelas partidas na proa, leme
    for y in (-8.2, -5.05, -2.6, .35):
        for z, fc in ((Z0 - .09, 'z'), (Z1 + .09, 'Z')): caixa((X0, y - .12, min(z, Z0 if fc == 'z' else Z1)), (X1 + .1, y + .12, max(z, Z0 if fc == 'z' else Z1)), 'tabua2', 1.6, faces=fc + 'yYxX', col=False)
        caixa((X1, y - .12, Z0), (X1 + .1, y + .12, Z1), 'tabua2', 1.6, faces='XyY', col=False)
    for x in (54.4, 57.4, 60.4):
        for z, s in ((Z0, -1), (Z1, 1)): caixa((x - .42, -4.3, z - .03), (x + .42, -3.5, z + .03), 'veludo', 1.2, col=False, luz=.12); caixa((x - .46, -3.5, z + min(0, s * .5)), (x + .46, -3.42, z + max(0, s * .5)), 'tabua', 1.2, col=False); M = ry(0 if s > 0 else np.pi); [quads([[M @ at(r_ * np.sin(b), r_ * np.cos(b), w_) + [x, -3.95, z] for b, r_, w_ in ((c, r0_, 0.), (c + 1.047, r0_, 0.), (c + 1.047, r1_, l_), (c, r1_, l_))][::-1] for c in np.arange(0, 6.2, 1.047)], [[[0, 0], [.2, 0], [.2, .5], [0, .5]]] * 6, 'ferrugem', col=False, g='duplo') for r0_, r1_, l_ in ((.17, .12, .85),)]
    for k, (z, h) in enumerate(((28.7, 2.6), (30., 1.2), (33.9, 1.6), (35.8, 3.0))): pau((X0, -9.3 + h, z), (X0 - 1.2 - .2 * k % 1, -9.6 + h * .4, z + .1), .12, 'tabua2', 5); pau((X0, YC + h * .6, z), (X0 - .8 - (k % 2) * .5, YC + h * .6 + .3, z), .10, 'tabua2', 5)
    caixa((X1 + .1, -9.6, 32.1), (X1 + .9, -1.2, 32.3), 'tabua2', 1.4); torno([(.30, -.4), (.30, .1), (.16, .4), (.13, 3.6), (.10, 3.65), (0, 3.66)], 8, 53.4, YD, 33.2, 'tabua2'); caixa((52.0, YD + 2.7, 33.1), (55.6, YD + 2.86, 33.3), 'tabua2', 1.4, M=np.eye(3), col=False); carta((54.6, YD + 2.72, 33.2), 1.7, 1.9, .1, 'pano')
    # amurada, cabine do capitão, prancha até a praia do imediato
    for a, b in (((X0 + .12, Z1 - .12), (56.2, Z1 - .12)), ((X0 + .12, HZ1 + .1), (X0 + .12, Z1 - .2)), ((58.1, Z0 + .14), (61.2, Z0 + .14)), ((53.3, HZ1 + .05), (57.9, HZ1 + .05))): balaustre(a, b, YD, .82, 'tabua2')
    KX, KZ = 56.2, 31.1; pw = lambda a, b: caixa(a, b, 'tabua', 1.3); cz_((KX, YD, KZ), (X1, YD + 2.5, KZ + .14)); cz_((KX, YD, Z1 - .16), (X1, YD + 2.5, Z1 - .02)); cz_((KX, YD, KZ), (KX + .14, YD + 2.5, 32.9)); cz_((KX, YD, 34.2), (KX + .14, YD + 2.5, Z1)); cz_((KX, YD + 2.05, 32.9), (KX + .14, YD + 2.5, 34.2)); cz_((KX - .25, YD + 2.5, KZ - .25), (X1 + .25, YD + 2.68, Z1 + .2), 'tabua2')
    cz_((X1 - .16, YD, KZ), (X1, YD + .85, Z1)); cz_((X1 - .16, YD + 1.95, KZ), (X1, YD + 2.5, Z1)); [caixa((X1 - .15, YD + .85, z - .06), (X1 - .01, YD + 1.95, z + .06), 'ouro', 1.2) for z in (31.2, 32.4, 33.6, 34.8, 35.9)]; barreira((X1 - .08, KZ), (X1 - .08, Z1), YD, 2.4)
    caixa((60.9, YD, 31.3), (62.3, YD + .5, 33.3), 'tabua2', 1.2); caixa((60.95, YD + .5, 31.35), (62.25, YD + .62, 33.25), 'veludo', 1.2, col=False); mesa_(58.4, 34.4, 60.6, 35.7, YD, .8); cadeira(59.4, 33.9, 0., YD); plano(59.5, 35.05, YD + .812, 1.25, .95, np.pi, 'cartamar', g='mundo'); objeto('castical', (60.3, YD + .8, 35.4), e=.5, col=False); vela(60.3, YD + 1.22, 35.4, .07); luz(59.8, YD + 1.8, 34.6, FOGO, 7.5, 1.9, 1); parede_(58.2, YD + 1.45, KZ + .15, 0, 1.6, 1.3, 'cartamar'); pilha(58.7, 34.7, YD + .8, 4); [prop(n_, x, z, a, e, y=YD + 2.) for x, z, n_, a, e in ((56.9, 35.3, 'barril', 0, .8), (62., 35.3, 'caixa', .1, 1.2))]; objeto('chapeu', (61.6, YD + .64, 32.9), ry(.6), 1., col=False) if False else None
    objeto('lampiao', (56.0, YD + 2.1, 31.0), e=1.2, col=False); luz(55.4, YD + 2.2, 30.8, LAMP, 9, 1.6, 1); CHAMA.append(dict(t='brasa', p=[56.0, YD + 2.38, 31.0], s=.22)); objeto('sino', (0, 0, 0)) if False else sino(54.6, YD + 1.9, 33.2, .42, .4)
    a_, b_ = at(62.3, YD - .02, 29.8), at(70.0, ch(70.0, 36.4, 1.6) + .06, 36.4); d = b_ - a_; c = np.linalg.norm(d); an_ = np.arctan2(d[0], d[2]); M = ry(an_) @ rx(-np.arcsin(d[1] / c)); caixa((-.62, -.10, 0), (.62, 0, c), 'tabua', 1.4, M=M, t=a_); [pau(M @ at(s * .55, -.1, t) + a_, (M @ at(s * .55, 0, t) + a_) * [1, 0, 1] + [0, -9.4, 0], .09, 'tabua2', 5) for s in (-1, 1) for t in (3.2, 6.4)]; [corda_(M @ at(s * .6, .9, t0) + a_, M @ at(s * .6, .9, t1) + a_, .14, 4, .02) for s in (-1, 1) for t0, t1 in ((0, 3.2), (3.2, 6.4), (6.4, 9.6))]; [pau(M @ at(s * .6, -.05, t) + a_, M @ at(s * .6, .95, t) + a_, .035, 'tabua2', 4) for s in (-1, 1) for t in (0, 3.2, 6.4, 9.5)]
    # ================================================================ GRUTA: a baleia (marco) e o que caiu do navio
    wx = lambda t: 65.6 + 6.6 * t; wz = lambda t: 29.2 - 11. * t; wy = lambda x, z: GY + .5 * np.sin(x * .7) * np.cos(z * .6); P_ = [at(wx(t), wy(wx(t), wz(t)) + .25 + .8 * np.sin(np.pi * min(1, t * 1.1)), wz(t)) for t in np.linspace(0, 1, 15)]
    [pau(P_[k], P_[k + 1], .17 - .008 * k, 'osso', 5) for k in range(14)]; di = at(6.6, 0, -11.) / 12.83; no = at(di[2], 0, -di[0])
    for k in range(2, 11): # costelas em arco: dá para passar por dentro
        c = P_[k]; h = 3.1 * np.sin(np.pi * (k - 1) / 11) + .5; w_ = 1.75 * np.sin(np.pi * (k - 1) / 11) + .35
        for s in (-1, 1): p = [c + no * s * w_ * np.sin(t * 1.9) * 1.05 + [0, (1 - np.cos(t * 1.9)) * h * .75, 0] for t in np.linspace(0, 1, 6)]; [pau(p[i], p[i + 1], .085 - .009 * i, 'osso', 4) for i in range(5)]
    hd = P_[0] - di * 1.5; M = ry(np.arctan2(-di[0], -di[2])); [quads([[M @ at(*v) + hd for v in o] for o in (((-.75, 0, -1.4), (.75, 0, -1.4), (.35, .15, 1.9), (-.35, .15, 1.9)), ((-.75, 0, -1.4), (-.35, .15, 1.9), (0, .75, 1.6), (0, 1.35, -1.2)), ((.75, 0, -1.4), (0, 1.35, -1.2), (0, .75, 1.6), (.35, .15, 1.9)), ((-.75, 0, -1.4), (0, 1.35, -1.2), (0, 1.35, -1.2), (.75, 0, -1.4)))], [[[0, 0], [1, 0], [1, 1], [0, 1]]] * 4, 'osso', g='duplo')]; [pau(hd + no * s * .8 + [0, -.05, 0], hd - di * 2.3 + no * s * .3 + [0, .05, 0], .10, 'osso', 5) for s in (-1, 1)]
    ax, az_ = 48.8, 20.6; y = ch(ax, az_, -5.); M = ry(.7) @ rz(.32); [pau(M @ at(*a) + [ax, y, az_], M @ at(*b) + [ax, y, az_], r_, 'ferrugem', 6) for a, b, r_ in (((0, -.2, 0), (0, 3.2, 0), .15), ((-.75, 2.8, 0), (.75, 2.8, 0), .10), ((0, .1, 0), (-1.05, .75, 0), .15), ((0, .1, 0), (1.05, .75, 0), .15), ((-1.05, .75, 0), (-1.2, 1.35, 0), .10), ((1.05, .75, 0), (1.2, 1.35, 0), .10))]; torno([(.26, -.05), (.32, 0), (.26, .05), (.2, 0), (.26, -.05)], 8, *(M @ at(0, 3.4, 0) + [ax, y, az_]), 'ferrugem', col=False) # âncora cravada
    p = [M @ at(0, 3.3, 0) + [ax, y, az_], at(51., -7.6, 23.), at(53., -8.9, 25.4), at(54.8, -9.35, 27.)]; [pau(a, b, .06, 'ferrugem', 4) for a, b in zip(p, p[1:])]
    for x, z, n_, a, e in ((52.6, 24.8, 'canhao', .8, 1.), (56.6, 26.0, 'barris', .4, .7), (63.4, 21.4, 'caixa', 1.2, 1.5), (61.6, 19.4, 'caixa2', .4, 1.1), (47.4, 33.4, 'anfora', 0, 1.3), (48.2, 35., 'barril', .3, 1.), (55.4, 39.6, 'canhao', 2.4, 1.), (64.0, 41.6, 'caixa', .5, 1.6), (59.0, 38.2, 'balde', 0, 1.2), (70.0, 21.6, 'pedra3', 1.2, 1.), (46.6, 27.6, 'pedra5', 2., .8), (66.2, 41.8, 'pedra1', .3, .9)): prop(n_, x, z, a, e, -.06, y=GY + 4)
    for x, z, a in ((46.6, 22., .2), (50.6, 17.6, 1.4), (58.6, 17., .4), (72.6, 26.6, 1.), (73.4, 31.0, .4), (46.4, 35.8, .9), (52.4, 42.6, .1), (65.4, 42.6, 1.8), (70.4, 18.0, .6)): h = q.uniform(4.5, 7.6); [carta((x + d, GY + h * e, z + d), 1.7, h * e, a + b, 'alga', 1, h * e / 2.2) for d, e, b in ((0, 1., 0.), (.35, .8, 1.5))]
    luz(68.6, GY + 3.2, 24., MAR, 10, 1.3); luz(49.4, GY + 3., 21.4, MAR, 8, 1.)
