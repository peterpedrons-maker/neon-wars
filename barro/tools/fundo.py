# LUGARES DOS PODERES: Bairro Afundado (guelra), câmara seca, sótão e pontos altos (salto). Não roda sozinho: mundo.py executa em etapas.
#   'fundo': salas embaixo da cidade   'alto': salas em cima das casas   'coisas2': móveis, luz e água
FB = -15.; CS = -11.; SS = -11.6 # chão do bairro, chão da câmara seca, água da subida
def rSub(x, z=0): return FB + (CS - FB) * lim((x - 62) / 8.)
if ETAPA == 'fundo':
    sala(28, -99, 30, -96, FB, PB - 1.6, 'seixos', 'limo', None)
    sala(30, -99, 36, -96, FB, lambda x, z: FB + 3.4 - .9 * (abs(z + 97.5) / 1.5) ** 2.2, 'seixos', 'limo', 'teto')
    sala(36, -108, 62, -88, FB, lambda x, z: FB + 7.6 - 2.4 * (abs(z + 98) / 10) ** 2.6, 'areia', 'limo', 'teto')
    sala(45, -114, 51, -108, FB, FB + 3.6, 'mosaico', 'coral', 'teto', 'limo')
    sala(62, -99, 70, -96, rSub, lambda x, z: rSub(x) + 3.3 - .9 * (abs(z + 97.5) / 1.5) ** 2.2, 'laje', 'limo', 'teto')
    sala(70, -104, 80, -91, CS, lambda x, z: CS + 5.2 - 1.8 * (abs(z + 97.5) / 6.5) ** 2.2, 'xadrez', 'arenito', 'teto', 'arenito_m')
elif ETAPA == 'alto':
    sala(36, -96, 44, -91, 1., lambda x, z: 3.72 - .12 * abs(x - 39.), 'tabua', 'reboco', 'tabua', 'tabua2')
elif ETAPA == 'coisas2':
    w = np.random.default_rng(9)
    # ---------------- bairro afundado
    navio(np.array([50.4, FB + .25, -98.6]), ry(np.pi / 2 + .12) @ rz(.30) @ rx(.04))
    for x in (38.4, 60.): 
        for z in (-105.8, -90.2): coluna(x, z, FB, -8.6, .6, 'limo', 'limo')
    for x in (38.4, 60.): arco((x, -105.8), (x, -90.2), FB + 4.2, 2.6, .8, .9, n=10, L='limo')
    PB_ = PB; PB = FB
    for x, a, z in ((40.6, 0, -107.95), (55.4, 0, -107.95), (41., np.pi, -88.05), (47.4, np.pi, -88.05), (56.6, np.pi, -88.05)): porta_c(x, z, a)
    for x, z, a, y in ((43.2, -107.95, 0, 1.8), (53.0, -107.95, 0, 1.8), (58.2, -107.95, 0, 1.8), (44.2, -88.05, np.pi, 1.8), (50.6, -88.05, np.pi, 1.8), (53.6, -88.05, np.pi, 1.8), (40.6, -107.95, 0, 4.0), (55.4, -107.95, 0, 4.0), (47.4, -88.05, np.pi, 4.0), (56.6, -88.05, np.pi, 4.0)): janela_c(x, FB + y, z, a, w.random() < .55)
    moldura(48., -107.95, 6., FB, 2.2, p=.5, s=.4); moldura(36.05, -97.5, 3., FB, 2.2, 'z', p=.4, s=.35); moldura(61.95, -97.5, 3., FB, 2.2, 'z', p=.4, s=.35)
    PB = PB_
    sino(43.4, FB - .35, -92.4, 2.2) if False else torno([(1.15, -.1), (1.10, .10), (.88, .35), (.73, .92), (.60, 1.36), (.35, 1.63), (0, 1.72)], 14, 42.6, FB, -92.6, 'sino', uv=(8, 1.7))
    for x, z, y, i in ((38.5, -97.5, 2.6, 1.0), (44, -103.5, 3.2, 1.1), (50, -92, 3.6, 1.1), (57.5, -103, 3.0, 1.1), (58.5, -93, 3.2, 1.0), (33, -97.5, 1.8, .8), (29, -97.5, 2.4, .8), (48, -111, 2., 1.2), (66, -97.5, 3.2, .8)): luz(x, FB + y, z, MAR if w.random() < .7 else FRIO, 11, i)
    for x, z in ((37, -104.4), (39.4, -89.4), (46.2, -89.2), (60.8, -100.6), (57., -106.8), (43.8, -106.6), (52.4, -107.2), (50.6, -108.8), (31.6, -96.5), (28.4, -98.6)): fungo(x, FB, z, 5, 4.6, 1.0)
    for x, z, a in ((37.6, -100.8, .4), (40.6, -95.4, 1.2), (45.6, -91.4, 2.), (54.4, -90.6, .7), (59.4, -95.2, 1.6), (56.4, -105.2, .2), (43.6, -106.9, 1.9), (41.6, -104.4, 2.6)):
        h = w.uniform(3.4, 6.2); carta((x, FB + h, z), 1.5, h, a, 'alga', 1, h / 2.2); carta((x + .3, FB + h * .7, z + .2), 1.2, h * .7, a + 1.4, 'alga', 1, h / 3)
    for x, z, n_, a, e in ((38.8, -102.6, 'pedra3', .4, 1.0), (59.6, -90.6, 'pedra1', 2., 1.1), (44.6, -90.4, 'busto', .8, 1.5), (58.8, -106.2, 'barris', .3, .7), (37.6, -91.2, 'caixa', .5, 1.6), (46., -109.2, 'caixa', .2, 1.5), (50., -113., 'barris', 2., .62), (34.6, -98.4, 'jarro', 0, 1.)): prop(n_, x, z, a, e, y=FB + 2.4)
    # ---------------- câmara seca: altar do salto, concha
    degX(-99, -96, 62, 70, rSub, 18)
    for z in (-102.6, -92.4):
        for x in (72., 78.): coluna(x, z, CS, CS + 3.9, .42)
    for x in (72., 78.): arco((x, -102.6), (x, -92.4), CS + 2.7, 1.5, .55, .6, n=9)
    altar(72.6, -93.4, .6, 'Câmara Seca', CS + 2.4)
    torno([(1.5, 0), (1.5, .16), (1.2, .18), (1.2, .34), (.55, .36), (.42, .9), (.62, 1.05), (0, 1.05)], 12, 77.6, CS, -97.5, 'arenito_m'); luz(77.2, CS + 2.6, -97.5, FRIO, 7, 1.7); luz(74, CS + 3., -100.4, MAR, 7, .8)
    for x, z, a in ((79.95, -100.6, -np.pi / 2), (79.95, -94.4, -np.pi / 2)): tocha(x, CS + 2.1, z, a, r=8, i=1.5)
    for x, z in ((70.8, -103.2), (79.2, -91.8), (79., -103.2)): fungo(x, CS, z, 4, 4., .7)
    prop('barris', 71.2, -101.4, 1., .62, y=CS + 2.4)
    # boca do poço no canal
    for a_, b_ in (((27.7, PB - 1.62, -99.3), (30.3, PB - 1.40, -99.)), ((27.7, PB - 1.62, -96.), (30.3, PB - 1.40, -95.7)), ((27.7, PB - 1.62, -99.3), (28., PB - 1.40, -95.7)), ((30., PB - 1.62, -99.3), (30.3, PB - 1.40, -95.7))): caixa(a_, b_, 'arenito_m', 1.4, col=False)
    # ---------------- sacadas da rua e sótão
    def sacada(x0, z0, x1, z1, y, L='tabua'):
        caixa((x0, y - .20, z0), (x1, y, z1), L, 1.2)
        for z in (z0 + .18, z1 - .18): pau((x1 - .02, y - 1.05, z), (x0 + .25, y - .16, z), .06, 'tabua2', 4)
        for z in (z0 + .06, z1 - .06): pau((x0 + .06, y, z), (x0 + .06, y + .55, z), .035, 'ferrugem', 4)
    sacada(34.5, -92.8, 36.02, -90.2, PB + 2.45); sacada(34.4, -96.8, 36.02, -94.2, PB + 4.75); sacada(34.6, -93.6, 36.02, -90.8, 1.)
    b_ = 1.; u = lambda y: -y / 2
    quads([[[36, y0, -93], [36, y0, -91], [36, y1, -91], [36, y1, -93]] for y0, y1 in ((PB, b_), (3.35, 3.8))], [[[-46.5, u(y0)], [-45.5, u(y0)], [-45.5, u(y1)], [-46.5, u(y1)]] for y0, y1 in ((PB, b_), (3.35, 3.8))], 'lasca'); quads([[[36.02, 3.35, -91], [36.02, 3.35, -93], [36.02, 4.0, -93], [36.02, 4.0, -91]]], [[[0, 0], [1, 0], [1, .4], [0, .4]]], 'reboco', col=False)
    for z in (-93.12, -91.): caixa((35.9, 1., z), (36.12, 3.35, z + .12), 'tabua2', 1.4)
    caixa((35.9, 3.3, -93.12), (36.12, 3.45, -90.88), 'tabua2', 1.4, col=False)
    prop('mesa', 41.6, -95.2, .1, 1.7, y=3.); prop('banco', 41.2, -94.4, .3, 1., y=3.); objeto('castical', (41.9, ch(41.9, -95.2, 3.), -95.2), e=.55); luz(41.4, 2.8, -94.2, FOGO, 8.5, 2.1, 1); luz(37.6, 2.6, -92.4, FOGO, 5, .8); CHAMA.append(dict(t='vela', p=[41.9, ch(41.9, -95.2, 2.05) + .5, -95.2], s=.08))
    for z, e in ((-95.7, .55), (-94.7, .7)): torno([(.52 * e, 0), (.50 * e, .05 * e), (.40 * e, .16 * e), (.33 * e, .42 * e), (.27 * e, .62 * e), (.16 * e, .74 * e), (0, .78 * e)], 12, 37.4, 1.02, z + .3, 'sino', uv=(8, .8))
    prop('caixa', 43.2, -91.8, .3, 1.5, y=3.); prop('barril', 38.6, -91.5, 0, 1., y=3.); carta((43.94, 3.0, -93.4), 1.7, 1.5, -np.pi / 2, 'pano')
    # ---------------- pontos altos
    caixa((44, PB, -83), (46.4, PB + 2.45, -81.3), 'arenito', 1.4); caixa((43.9, PB + 2.45, -83), (46.5, PB + 2.6, -81.2), 'arenito_m', 1.4); caixa((47.6, PB + 4.75, -83), (62.4, PB + 5.0, -81.4), 'tabua2', 1.4)
    for x in (48., 51.6, 55.2, 58.8, 62.): pau((x, PB + 3.6, -82.95), (x, PB + 4.75, -81.5), .09, 'tabua2', 4)
    for x in np.arange(50., 62.5, 1.55): pau((x, PB + 5., -81.46), (x, PB + 5.5, -81.46), .04, 'ferrugem', 4)
    luz(60.5, PB + 6.6, -82., FOGO, 5, 1.1, 1); objeto('castical', (62.1, PB + 5., -82.6), e=.55); CHAMA.append(dict(t='vela', p=[62.1, PB + 5.5, -82.6], s=.09))
    def bloco(x, y, z, w, h, d, M, L='parede_m', **k): caixa((-w / 2, 0, -d / 2), (w / 2, h, d / 2), L, 1.2, M=M, t=(x, y, z), **k)
    def vigia(x, z, y, r=1.5, h=2.45): # pé de uma torre de vigia que o mar derrubou: parede redonda, resto da escada e do parapeito. O baú era do posto.
        torno([(r * 1.13, -.7), (r * 1.10, .22), (r * 1.0, .30), (r * .985, h - .26)], 14, x, y, z, 'parede', uv=(2, 2)); torno([(r * .985, h - .26), (r * 1.09, h - .20), (r * 1.09, h), (0, h)], 14, x, y, z, 'arenito_m', uv=(2, 2))
        for k in range(7): a = 2.0 + k * .47; M = ry(a); hh = (.62, .95, 1.05, .78, 1.0, .52, .28)[k]; bloco(x + r * .93 * np.sin(a), y + h, z + r * .93 * np.cos(a), .66, hh, .26, M, 'parede') # parapeito quebrado, do lado do mar
        for k in range(4): a = -2.5 + k * .36; bloco(x + (r + .30) * np.sin(a), y - .4, z + (r + .30) * np.cos(a), .56, .4 + (.22, .46, .70, .92)[k], .66, ry(a), 'laje') # a escada subia por fora; só sobraram os primeiros degraus
        for dx, dz, a, t, e in ((-2.5, .5, .4, .2, 1.), (-2.1, -1.3, 1.3, -.12, .8), (.4, 2.5, 2., .3, .7), (-1.5, 2.0, .9, .1, .9)): yb = ch(x + dx, z + dz, y + 1.6); bloco(x + dx, yb - .12, z + dz, .62 * e, .42 * e, .40 * e, ry(a) @ rz(t), 'parede') # e os blocos caídos em volta
    def toco(x, z, y, r=1.2, h=2.45, L='arenito'): # pé de uma coluna enorme que caiu
        torno([(r * 1.22, -.4), (r * 1.22, .22), (r * 1.10, .34), (r * 1.14, .50), (r * 1.0, .62), (r * .98, h - .02), (r * .8, h), (0, h)], 12, x, y, z, L, uv=(1.6, 1.8))
        for a, d, w, t in ((.9, 1.75, .8, .5), (2.6, 1.9, .55, .2), (4.4, 1.7, .6, .35)): xx, zz = x + (r + d - 1.) * np.sin(a), z + (r + d - 1.) * np.cos(a); yb = ch(xx, zz, y + 1.6); np.isnan(yb) or bloco(xx, yb - .1, zz, w, .4 * w + .1, w * .8, ry(a) @ rx(t), L)
    vigia(19.6, 12.6, ch(19.6, 12.6)); toco(-14.4, -92., 4., 1.35, 2.45, 'arenito_m'); caixa((-1.2, 4., -48.2), (1., 6.45, -46), 'arenito_m', 1.3); caixa((-1.35, 6.45, -48.35), (1., 6.6, -46), 'arenito', 1.3)
