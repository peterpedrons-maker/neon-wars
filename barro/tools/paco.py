# TERCEIRA PARTE: Jardim de Sal, Paço, Torre do Rei, Ossário dos Devedores e a Gruta do Boa Hora. Não roda sozinho: mundo.py executa em etapas.
#   'celas': tudo que fica no chão   'f1'..'f4','topo': andares da torre   'coisas3': móveis, luz, conchas
JB, JM, JA = -.5, 1., 4.; PC = 4.; F1, F2, F3, F4, FT = 14., 20., 26., 34., 40.; OY = -2.; GY = -10.
TX, TZ = 104., -114. # centro do alto da torre
abo = lambda f, h, c, m, e='z', q=1.: (lambda x, z: f(x, z) + h - q * (abs((x if e == 'x' else z) - c) / m) ** 2.2)
def rPro(x, z=0): return -6. + 7. * lim((x - 70) / 13.)
def rOs(x, z=0): return OY + 4.4 * lim((x + 46) / 6.) + 4. * lim((x + 38.4) / 5.4) # patamar no meio: dali sai a galeria (voltas2.py)
def rGr(x, z=0): return -3.2 - 6.8 * lim((x - 36.5) / 9.)
def rGt(x, z): return GY + .5 * np.sin(x * .7) * np.cos(z * .6) + 10.7 * lim((x - 64.5) / 5.) * lim((z - 32.) / 3.4) if z > 32 and x > 64 else GY + .5 * np.sin(x * .7) * np.cos(z * .6)
def r0(x, z): return PC + (F1 - PC) * lim((z + 124) / 14.)
def r1(x, z): return F1 + (F2 - F1) * lim((-110 - z) / 12.)
def r2(x, z): return F2 + (F3 - F2) * lim((z + 122) / 12.)
def r3(x, z): return F3 + (F4 - F3) * lim((-110 - z) / 12.)
def r4(x, z): return F4 + (FT - F4) * lim((z + 122) / 10.)
esc = lambda f: (lambda x, z: f(x, z) + 3.4)
if ETAPA == 'celas':
    sala(69, -82, 84, -79, rPro, abo(rPro, 3.5, -80.5, 1.5), 'laje', 'limo', 'teto', 'parede_m')
    # jardim em três terraços, a céu aberto
    sala(84, -84, 122, -70, JM, 7., 'cascalho', 'limo', None, None, aberto=True); sala(84, -70, 122, -57, JB, 7., 'cascalho', 'limo', None, None, aberto=True); sala(84, -97, 122, -84, JA, 10., 'leque', 'limo', None, None, aberto=True)
    for x0 in (87, 101): sala(x0, -84, x0 + (4 if x0 == 101 else 3), -79, lambda x, z: JM + 3. * lim((-79 - z) / 5.), 9., 'laje', 'arenito', None, None, aberto=True)
    for x0 in (92, 111): sala(x0, -70, x0 + 3, -67, lambda x, z: JB + 1.5 * lim((-67 - z) / 3.), 7., 'laje', 'arenito', None, None, aberto=True)
    for (i, j), v in list(CEL.items()):
        if i >= 84 and v[2] == 'cascalho':
            cam_ = (i in (102, 103) or i in (87, 88, 112, 113) and j < -70 or j in (-81, -80, -78) or j in (-63, -62) or i in (93, 94, 112, 113)); CEL[i, j] = v[:2] + ('leque' if cam_ else 'sal' if (i * 7 + j * 3) % 11 < 3 else 'cascalho',) + v[3:]
    # paço
    pal = dict(mw='damasco', mt='teto', base='lambri'); sala(101, -99, 105, -97, PC, 8.2, 'xadrez', 'arenito', 'arenito', 'arenito_m'); sala(100, -104, 106, -99, PC, 8.6, 'xadrez', **pal)
    sala(84, -108, 122, -104, PC, abo(lambda x, z: PC, 4.8, -106, 2., q=.8), 'xadrez', **pal)
    sala(91, -104, 94, -103, PC, 7., 'laje', 'lambri', 'tabua'); sala(84, -103, 98, -98, PC, 8., 'laje', 'azulejo', 'tabua'); sala(112, -104, 115, -103, PC, 7., 'tabua', 'lambri', 'tabua'); sala(108, -103, 122, -98, PC, 8., 'tabua', **pal)
    sala(89, -109, 92, -108, PC, 7.4, 'xadrez', 'lambri', 'tabua'); sala(84, -126, 97, -109, PC, abo(lambda x, z: PC, 7.2, 90.5, 6.5, 'x', 1.4), 'xadrez', **pal)
    sala(104, -109, 108, -108, PC, 8.2, 'xadrez', 'arenito', 'arenito', 'arenito_m'); sala(99, -126, 113, -109, PC, abo(lambda x, z: PC, 9., 106, 7, 'x', 1.6), 'xadrez', 'damasco', 'teto', 'arenito_m')
    sala(113, -126, 114, -124, PC, 6.8, 'laje', 'limo', 'teto'); sala(114, -126, 117, -110, r0, esc(r0), 'laje', 'parede', 'teto', 'parede_m')
    sala(119, -109, 121, -108, PC, 6.8, 'tabua', 'lambri', 'tabua'); sala(118, -117, 124, -109, PC, 8., 'tabua', **pal); sala(120, -119, 122, -117, PC, 6.6, 'laje', 'limo', 'teto'); sala(118, -126, 124, -119, PC, 7.6, 'mosaico', 'arenito', 'teto', 'arenito_m')
    for i in (114, 115, 116): FURO.add((i, -111, 0, 1))
    # ossário
    sala(-33, -55, -31, -53, 6.4, 8.2, 'laje', 'parede', 'teto'); sala(-46, -55, -33, -53, rOs, abo(rOs, 3.2, -54, 1.), 'laje', 'limo', 'teto', 'parede_m')
    sala(-64, -62, -46, -46, OY, abo(lambda x, z: OY, 10., -54, 8., q=2.2), 'laje', 'ossos', 'teto')
    for x0, z0, z1 in ((-62, -67, -62), (-54, -67, -62), (-62, -46, -41), (-54, -46, -41)): sala(x0, z0, x0 + 5, z1, OY, OY + 3.4, 'seixos', 'ossos', 'teto')
    sala(-53, -69, -50, -67, OY, OY + 2.6, 'laje', 'limo', 'teto'); sala(-55, -76, -48, -69, OY, OY + 4., 'mosaico', 'arenito', 'teto', 'arenito_m')
    sala(-67, -56, -64, -52, OY, OY + 4., 'laje', 'arenito', 'arenito', 'arenito_m'); sala(-84, -62, -67, -46, OY, abo(lambda x, z: OY, 9.5, -54, 8., q=2.), 'leque', 'ossos', 'teto', 'arenito_m')
    # gruta do Boa Hora
    for j in (30, 31, 32): FURO.add((35, j, -1, 0))
    sala(35, 30, 45, 33, rGr, lambda x, z: rGr(x) + 3.1, 'areia2', 'rocha', 'rocha'); sala(45, 16, 75, 44, rGt, lambda x, z: max(5.4 - 3.2 * (abs(x - 60) / 15) ** 2.4 - 2. * (abs(z - 30) / 14) ** 2.4 + .4 * np.sin(x * 1.3 + z), 3.7 + .3 * np.sin(x * 1.1 - z * .8) if x > 65 and z > 30 else -9.), 'areia2', 'rocha', 'rocha2')
elif ETAPA == 'f1':
    sala(99, -124, 113, -108, F1, F1 + 4.4, 'tabua', 'damasco', 'teto', 'lambri'); sala(113, -110, 117, -108, F1, F1 + 3.4, 'laje', 'parede', 'teto', 'parede_m'); sala(98, -110, 99, -108, F1, F1 + 2.9, 'laje', 'parede', 'teto'); sala(95, -122, 98, -108, r1, esc(r1), 'laje', 'parede', 'teto', 'parede_m')
    for i in (114, 115, 116): FURO.add((i, -110, 0, -1))
    for i in (95, 96, 97): FURO.add((i, -122, 0, -1))
elif ETAPA == 'f2':
    sala(99, -124, 113, -108, F2, F2 + 5., 'laje', 'lasca', 'tabua', 'parede_m'); sala(95, -124, 99, -122, F2, F2 + 3.4, 'laje', 'parede', 'teto', 'parede_m'); sala(113, -124, 114, -122, F2, F2 + 2.9, 'laje', 'parede', 'teto'); sala(114, -124, 117, -110, r2, esc(r2), 'laje', 'parede', 'teto', 'parede_m')
    for i in (95, 96, 97): FURO.add((i, -123, 0, 1))
    for i in (114, 115, 116): FURO.add((i, -111, 0, 1))
elif ETAPA == 'f3':
    sala(99, -124, 113, -108, F3, abo(lambda x, z: F3, 7.2, 106, 7, 'x', 1.4), 'xadrez', 'arenito', 'teto', 'arenito_m'); sala(113, -110, 117, -108, F3, F3 + 3.4, 'laje', 'parede', 'teto', 'parede_m'); sala(98, -110, 99, -108, F3, F3 + 2.9, 'laje', 'parede', 'teto'); sala(95, -122, 98, -108, r3, esc(r3), 'laje', 'parede', 'teto', 'parede_m')
    for i in (114, 115, 116): FURO.add((i, -110, 0, -1))
    for i in (95, 96, 97): FURO.add((i, -122, 0, -1))
elif ETAPA == 'f4':
    sala(95, -124, 114, -122, F4, F4 + 3.4, 'tabua', 'damasco', 'tabua', 'lambri'); sala(114, -124, 117, -112, r4, esc(r4), 'laje', 'parede', 'teto', 'parede_m'); sala(104, -122, 106, -121, F4, F4 + 2.6, 'tabua', 'lambri', 'tabua'); sala(100, -121, 111, -111, F4, F4 + 4., 'tabua', 'damasco', 'tabua', 'lambri')
    for i in (95, 96, 97): FURO.add((i, -123, 0, 1))
    for i in (114, 115, 116): FURO.add((i, -113, 0, 1))
elif ETAPA == 'topo':
    for i in range(94, 114):
        for j in range(-124, -104):
            d = np.hypot(i + .5 - TX, j + .5 - TZ)
            if d < 9.6: sala(i, j, i + 1, j + 1, FT, FT + 1.1, 'selo' if d < 0 else 'mosaico' if 5.4 < d < 6.4 else 'leque', 'arenito', None, None, aberto=True)
    sala(112, -112, 117, -109, FT, FT + 1.1, 'leque', 'arenito', None, None, aberto=True)
    for i in (114, 115, 116): FURO.add((i, -112, 0, -1))
elif ETAPA == 'coisas3':
    w = np.random.default_rng(21); vela = lambda x, y, z, s=.08: CHAMA.append(dict(t='vela', p=[x, y, z], s=s)); VERDE = (.35, .80, .55); JAN = (1., .66, .30)
    def degr(x0, x1, za, zb, f, n):
        for k in range(n): a, b = za + (zb - za) * k / n, za + (zb - za) * (k + 1) / n; h = max(f(0, a), f(0, b)); caixa((x0, h - .6, min(a, b)), (x1, h - .02, max(a, b)), 'laje', 1.5, faces='YzZ', col=False)
    def mesa_(x0, z0, x1, z1, y, h=.8, L='tabua', pes=True):
        caixa((x0, y + h - .09, z0), (x1, y + h, z1), L, 1.2)
        if pes: [caixa((a, y, b), (a + .12, y + h - .09, b + .12), 'tabua2', 1.2, faces='xXzZ') for a in (x0 + .08, x1 - .2) for b in (z0 + .08, z1 - .2)]
    def cadeira(x, z, a, y, L='tabua2'): M = ry(a); t = (x, y, z); [caixa(p, q, l, 1.2, M=M, t=t, col=c) for p, q, l, c in (((-.24, .40, -.22), (.24, .47, .24), L, True), ((-.24, .47, -.24), (.24, 1.15, -.18), L, True), ((-.24, 0, -.22), (-.18, .4, -.16), L, False), ((.18, 0, -.22), (.24, .4, -.16), L, False), ((-.24, 0, .18), (-.18, .4, .24), L, False), ((.18, 0, .18), (.24, .4, .24), L, False))]
    def tapete(x0, z0, x1, z1, y, eixo='z', L='tapete'): # passadeira: a barra dourada acompanha o comprimento
        c = (z1 - z0) if eixo == 'z' else (x1 - x0); n = max(1, int(round(c / 1.5))); Q, U = [], []
        for k in range(n):
            a, b = k / n, (k + 1) / n; q_ = [[x0, y, z0 + (z1 - z0) * b], [x1, y, z0 + (z1 - z0) * b], [x1, y, z0 + (z1 - z0) * a], [x0, y, z0 + (z1 - z0) * a]] if eixo == 'z' else [[x0 + (x1 - x0) * a, y, z1], [x0 + (x1 - x0) * b, y, z1], [x0 + (x1 - x0) * b, y, z0], [x0 + (x1 - x0) * a, y, z0]]
            Q.append(q_); U.append([[0, b * c / 2], [.999, b * c / 2], [.999, a * c / 2], [0, a * c / 2]] if eixo == 'z' else [[0, a * c / 2], [0, b * c / 2], [.999, b * c / 2], [.999, a * c / 2]])
        quads(Q, U, L, col=False)
    def quadro(x, y, z, a, L, e=1.5, luz_=1.): f = lambda p: ry(a) @ np.array(p) + [x, y, z]; quads([[f([-e / 2, -e * .58, .05]), f([e / 2, -e * .58, .05]), f([e / 2, e * .58, .05]), f([-e / 2, e * .58, .05])]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], L, col=False, luz=luz_); caixa((-e / 2, -e * .58, 0), (e / 2, e * .58, .05), 'ouro', 2., M=ry(a), t=(x, y, z), faces='xXyY', col=False)
    def lustre(x, y, z, y1, r=.8, n=8, i=1.6, R0=11):
        torno([(r, -.03), (r + .05, 0), (r, .05), (r - .06, .02), (r, -.03)], 14, x, y, z, 'ferrugem', col=False); torno([(.05, -.2), (.09, 0), (.04, .3), (0, .34)], 6, x, y, z, 'ferrugem', col=False); fio(x, y + .33, z, 'ferrugem', r=.038)
        for k in range(4): a = k * np.pi / 2; pau((x, y + .02, z), (x + np.sin(a) * r, y, z + np.cos(a) * r), .02, 'ferrugem', 3)
        for k in range(n): a = k * 2 * np.pi / n; torno([(.025, 0), (.022, .11), (0, .11)], 5, x + np.sin(a) * r, y + .03, z + np.cos(a) * r, 'linho', col=False, luz=2.); vela(x + np.sin(a) * r, y + .15, z + np.cos(a) * r, .075)
        luz(x, y - .2, z, FOGO, R0, i, 1)
    def cand(x, z, y, i=1.1): torno([(.16, 0), (.10, .06), (.035, .14), (.03, 1.25), (.12, 1.32), (.12, 1.36), (0, 1.36)], 7, x, y, z, 'ouro'); torno([(.04, 1.36), (.035, 1.55), (0, 1.55)], 6, x, y, z, 'linho', col=False, luz=2.); vela(x, y + 1.6, z, .10); luz(x, y + 1.75, z, FOGO, 6.5, i, 1)
    def sebe(x0, z0, x1, z1, y, h=2.3): caixa((x0, y - .1, z0), (x1, y + h, z1), 'sebe', 1.2, uv=1.6, faces='xXzZY')
    # ================ escada das promessas (capela -> jardim)
    degX(-82, -79, 70, 83, rPro, 26); moldura(69.1, -80.5, 3., -6., 2.1, 'z', p=.5, s=.35); moldura(83.9, -80.5, 3., JM, 2.1, 'z', p=.5, s=.35); tocha(74, -.9, -81.95, 0, r=7.5); tocha(80, 2.4, -79.05, np.pi, r=7.5)
    for k in range(9): x = 71.5 + k * 1.3; objeto('concha', (x, rPro(x) + 1.5 + .25 * np.sin(k * 2.2), -81.97 if k % 2 else -79.03), ry(w.uniform(0, 6)) @ rx(.8), 2.2, col=False)
    # ================ jardim de sal
    altar(86.4, -73., .9, 'Jardim de Sal', JM + 2.)
    for x0, z0, x1, z1 in ((90, -76.6, 100.4, -75.6), (90, -72.2, 100.4, -71.4), (90, -76.6, 91, -73.6), (105.4, -76.6, 110.6, -75.6), (115, -76.6, 119.6, -75.6), (105.4, -72.2, 110.6, -71.4), (115, -72.2, 119.6, -71.4), (118.8, -76.6, 119.6, -71.4)): sebe(x0, z0, x1, z1, JM, 1.35)
    for x0, x1, za, zb, y0, y1, n in ((87, 90, -79, -84, JM, JA, 9), (101, 105, -79, -84, JM, JA, 9), (92, 95, -67, -70, JB, JM, 5), (111, 114, -67, -70, JB, JM, 5)): degr(x0, x1, za, zb, lambda x, z, za=za, zb=zb, y0=y0, y1=y1: y0 + (y1 - y0) * lim((za - z) / (za - zb)), n)
    for x, z in ((96, -79.6), (112, -82.), (90.6, -68.6), (105.4, -68.4), (118.4, -88.6), (88.4, -91.), (103., -89.)): luz(x, (JM if -84 < z < -70 else JB if z > -70 else JA) + 3.4, z, LUA, 9, .85)
    # labirinto de baixo
    for x0, z0, x1, z1 in ((87, -66.4, 91, -65.6), (96, -66.4, 104, -65.6), (90.2, -65.6, 91, -61), (96, -65.6, 96.8, -60), (87, -61.8, 90.2, -61), (100, -63.4, 100.8, -57), (103.2, -65.6, 104, -61), (104, -61.8, 109.6, -61), (107.6, -69, 108.4, -65), (108.4, -65.8, 110.6, -65), (112.6, -65, 113.4, -59), (113.4, -65, 118, -64.2), (117.2, -62, 118, -57), (91, -59.2, 93.6, -58.4), (109.6, -61.8, 110.4, -59)): sebe(x0, z0, x1, z1, JB, 2.4)
    for x, z, e in ((94.4, -73.8, 1.), (112.8, -73.9, 1.)): torno([(1.5, 0), (1.5, .42), (1.34, .42), (1.3, .2), (0, .2)], 14, x, JM, z, 'arenito_m'); torno([(.3, .2), (.16, .5), (.13, 1.2), (.62, 1.5), (.66, 1.6), (0, 1.52)], 10, x, JM, z, 'arenito'); luz(x, JM + 2.1, z, LUA, 6, .9)
    # fontes de sal, bancos, ânforas, postes
    for x, z, a in ((99, -79.4, 0.), (108, -79.4, 0.), (99, -70.6, np.pi), (108.4, -70.7, np.pi), (85.2, -66, np.pi / 2), (121, -67, -np.pi / 2)): caixa((-.8, 0, -.22), (.8, .45, .22), 'arenito_m', 1.2, M=ry(a), t=(x, JM if z < -70 else JB, z))
    for x, z, y in ((100.3, -84.8, JA), (105.7, -84.8, JA), (86.2, -85.2, JA), (91, -85.2, JA), (100., -78.6, JM), (106., -78.6, JM), (110.4, -70.6, JM), (114.6, -70.6, JM), (91.4, -70.6, JM), (95.6, -70.6, JM)): torno([(.34, 0), (.34, .1), (.22, .18), (.2, .75), (.32, .85), (.32, .95), (0, .95)], 8, x, y, z, 'arenito_m'); objeto('vaso' if w.random() < .6 else 'anfora', (x, y + .95, z), e=1.05)
    P0_ = PB
    def poste3(x, z, y, i=1.1): torno([(.14, 0), (.09, .16), (.05, .28), (.04, 2.5), (.08, 2.55), (.03, 2.7)], 6, x, y, z, 'ferrugem'); torno([(.03, 2.52), (.14, 2.6), (.16, 2.9), (.03, 3.06)], 6, x, y, z, 'ouro', col=False, luz=2.2); luz(x, y + 2.8, z, (.55, .95, .85), 9.5, i, 1); CHAMA.append(dict(t='brilho', p=[x, y + 2.78, z], s=.5))
    for x, z, y in ((89.2, -78.6, JM), (106.8, -77.4, JM), (116.6, -78.2, JM), (98.6, -64.4, JB), (115.6, -62., JB), (88.4, -59.4, JB), (106., -63.6, JB)): poste3(x, z, y)
    for x, z in ((93.6, -90.5), (112.6, -90.5)): torno([(2., 0), (2., .5), (1.8, .5), (1.76, .24), (0, .24)], 16, x, JA, z, 'arenito_m'); torno([(.42, .2), (.24, .5), (.2, 1.3), (.9, 1.7), (.95, 1.82), (0, 1.7)], 12, x, JA, z, 'arenito'); torno([(.5, 1.7), (.4, 2.2), (.62, 2.6), (.24, 3.1), (0, 3.5)], 6, x, JA, z, 'sal'); luz(x, JA + 2.6, z, LUA, 10, 1.4); luz(x + (1 if x < 100 else -1) * 1.4, JA + 1.2, z, MAR, 6, .7)
    for x, z in ((99.2, -96.6), (106.8, -96.6)): tocha(x, JA + 2.2, z - .35, 0, r=9)
    moldura(103, -97.2, 4., PC, 2.7, p=.7, s=.5)
    for x in (99., 107., 95., 111., 90., 116.): torno([(.5, 0), (.5, .2), (.36, .36), (.33, 5.2), (.5, 5.6), (.5, 5.9)], 10, x, JA, -96.7, 'arenito')
    for x, z, y, e in ((119.6, -94., JA, 1.6), (86.4, -94.4, JA, 1.5), (120.6, -58.6, JB, 1.4), (84.9, -57.8, JB, 1.3)): torno([(.55 * e, -.1), (.42 * e, .5 * e), (.6 * e, .9 * e), (.2 * e, 1.7 * e), (0, 2.1 * e)], 6, x, y, z, 'sal', a0=x, a1=x + 2 * np.pi)
    for x, z, n_, a, e, y in ((98., -58.8, 'busto', 0., 1.7, JB), (90.3, -88.4, 'baleia', 2., 1.0, JA), (117.4, -86.6, 'caixa', .3, 1.6, JA), (120.4, -82.6, 'barril', 0, 1., JM)): prop(n_, x, z, a, e, y=y + 2.4)
    # ================ paço: vestíbulo, galeria
    tapete(102, -104, 104, -98.4, PC + .012); tapete(84.4, -107, 121.6, -105, PC + .012, 'x'); lustre(103, PC + 3.2, -101.5, PC + 4.6, .7, 6, 1.5, 9)
    for x in (87, 98, 109.6, 117.2): lustre(x, PC + 3.1, -106, PC + 4.8, .55, 6, 1.35, 9)
    for x, l in ((86.4, 'ret_piloto'), (96., 'ret_rainha'), (101., 'ret_rei'), (111.4, 'ret_iris')): quadro(x, PC + 2.35, -107.97 if x != 96. else -107.97, 0, l, 1.7, 1.3)
    for x in (99.4, 107.6, 110.4): quadro(x, PC + 2.3, -104.03, np.pi, 'ret_rainha' if x > 110 else 'ret_piloto' if x < 100 else 'ret_rei', 1.2) if x != 107.6 else None
    for x, z, a in ((84.6, -107.4, .8), (121.4, -107.4, -.8), (99., -99.6 + .0, .0)): prop('busto', x, z, a, 1.6, y=PC + 2.4) if x != 99. else None
    for x, z in ((100.5, -103.5), (105.5, -103.5), (100.5, -99.5), (105.5, -99.5)): cand(x, z, PC, .7)
    # cozinha
    mesa_(88., -101.4, 92.4, -100., PC); caixa((84.05, PC, -102.4), (85.6, PC + .95, -98.6), 'arenito_m', 1.2); caixa((84.05, PC + 2.1, -102.4), (85.5, PC + 4., -98.6), 'azulejo', 1.2); CHAMA.append(dict(t='fogueira', p=[84.9, PC + 1.0, -100.6], s=.42)); luz(85.9, PC + 1.7, -100.6, FOGO, 9.5, 2.1, 1); torno([(.30, 1.02), (.42, 1.15), (.44, 1.45), (.36, 1.6), (.40, 1.64)], 10, 84.9, PC, -99.4, 'ferrugem')
    for x, z, n_, a, e in ((88.6, -100.8, 'jarro', 0, .9), (90.2, -100.5, 'jarro', 1., 1.1), (91.6, -100.9, 'anfora', 0, .8), (96.8, -98.8, 'barril', 0, 1.), (96., -99.4, 'barril', 1, 1.), (97.2, -101.8, 'barris', .5, .5), (86.6, -102.4, 'caixa', .1, 1.5), (93.6, -98.6, 'balde', 0, 1.1)): prop(n_, x, z, a, e, y=PC + 2.4)
    trave((87.4, PC + 3.08, -98.3), (94.6, PC + 3.08, -98.3), .026, 'corda', 4)
    for k in range(7): x = 88 + k * 1.; carta((x, PC + 3.1, -98.3), .30, .55, 0, ('alga', 'corda', 'pano')[k % 3])
    pau((87.4, PC + 3.1, -98.3), (94.8, PC + 3.1, -98.3), .03, 'ferrugem', 4); lustre(93.6, PC + 2.9, -100.6, PC + 4, .45, 5, 1., 8)
    # arquivo
    altar(119.6, -100.6, -np.pi / 2, 'O Paço', PC + 2.4); mesa_(110., -101.6, 112.6, -100.4, PC); cadeira(111.2, -99.8, np.pi, PC)
    for x in (109.2, 111.1, 115.6, 117.5): estante(x, -98.05, np.pi, PC, 1.8) if False else (caixa((x - .9, PC, -98.5), (x + .9, PC + 2.3, -98.02), 'tabua2', 1.4), quads([[[x + .85, PC + .05, -98.51], [x - .85, PC + .05, -98.51], [x - .85, PC + 2.2, -98.51], [x + .85, PC + 2.2, -98.51]]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'estante', col=False))
    objeto('castical', (111.6, PC + .8, -101.), e=.55); vela(111.6, PC + 1.3, -101.); luz(111.4, PC + 1.9, -100.6, FOGO, 7.5, 1.6, 1); tocha(108.1, PC + 2.1, -100.4, np.pi / 2, r=7.5)
    # banquete: mesa posta há cem anos
    mesa_(89.4, -124., 91.6, -112.6, PC, .82, 'tabua'); tapete(89.9, -124.2, 91.1, -112.4, PC + .835, L='linho')
    for k in range(7):
        for s in (-1, 1): cadeira(90.5 + s * 1.75, -123. + k * 1.6, -s * np.pi / 2, PC)
        x, z = 90.5 + (.5 if k % 2 else -.5), -123.2 + k * 1.6; objeto(('jarro', 'anfora', 'concha', 'jarro')[k % 4], (x, PC + .84, z), ry(k), (.8, .7, 3.4, .7)[k % 4], col=False)
        torno([(.16, 0), (.20, .03), (.05, .035), (0, .03)], 9, 90.5 - (.55 if k % 2 else -.55), PC + .83, z + .5, 'aco', col=False)
    for z in (-120.6, -115.2): objeto('castical', (90.5, PC + .83, z), e=.6, col=False); [vela(90.5 + d, PC + 1.36, z, .07) for d in (-.2, 0, .2)]
    lustre(90.5, PC + 3.6, -121.5, PC + 7., 1.1, 10, 1.9, 12); lustre(90.5, PC + 3.6, -114.6, PC + 7., 1.1, 10, 1.9, 12)
    for z in (-123.4, -118., -112.6):
        for x, a in ((84.05, np.pi / 2), (96.95, -np.pi / 2)): cortina(x + (.05 if x < 90 else -.05), PC + (3.1 if x < 90 else 5.2), z, 1.9, 2.6 if x < 90 else 3.9, a, 'pano', nx=2, ny=3)
    caixa((86.4, PC, -125.95), (94.6, PC + .45, -124.7), 'arenito_m', 1.2); quadro(90.5, PC + 2.6, -125.96, 0, 'ret_iris', 2.4, 1.6)
    # sala do trono
    tapete(105, -124.6, 107, -109.2, PC + .012)
    for z in (-122.4, -117.8, -113.2):
        for x in (100.6, 111.4): coluna(x, z, PC, PC + 7.6, .44)
    caixa((102.4, PC, -125.95), (109.6, PC + .30, -122.6), 'arenito', 1.4); caixa((103.4, PC + .3, -125.95), (108.6, PC + .60, -123.6), 'arenito_m', 1.4)
    caixa((105.2, PC + .6, -125.4), (106.8, PC + 1.15, -124.3), 'ouro', 1.2); caixa((105.1, PC + .6, -125.7), (106.9, PC + 3.4, -125.4), 'ouro', 1.2); caixa((105.35, PC + 1.2, -125.41), (106.65, PC + 3.0, -125.38), 'tapete', 1.2, col=False); [caixa((x, PC + .6, -125.4), (x + .2, PC + 1.6, -124.35), 'ouro', 1.2) for x in (105., 106.8)]
    for s in (-1, 1): torno([(.16, 0), (.11, .3), (0, .85)], 5, 106 + s * .8, PC + 3.4, -125.55, 'ouro')
    lustre(106, PC + 4.4, -116.5, PC + 8.8, 1.3, 12, 2.1, 14); [tocha(x, PC + 2.4, z, a, r=8.5) for x, z, a in ((99.05, -120.2, np.pi / 2), (112.95, -120.2, -np.pi / 2), (99.05, -115.6, np.pi / 2), (112.95, -115.6, -np.pi / 2))]
    for x in (100.3, 111.7): cortina(x, PC + 7., -125.8, 1.5, 5., 0, 'pano', nx=1, ny=3)
    moldura(106, -108.9, 4., PC, 2.9, p=.5, s=.4)
    # quarto do rei e tesouro
    caixa((121.2, PC, -115.8), (123.8, PC + .55, -112.6), 'tabua', 1.2); caixa((121.3, PC + .55, -115.7), (123.7, PC + .74, -112.7), 'veludo', 1.2); caixa((123.7, PC, -115.9), (123.95, PC + 1.9, -112.5), 'tabua', 1.2); [pau((x, PC, z), (x, PC + 2.7, z), .06, 'tabua', 5) for x in (121.3, 123.7) for z in (-115.7, -112.7)]
    caixa((121.2, PC + 2.65, -115.8), (123.8, PC + 2.75, -112.6), 'veludo', 1.2); prop('mesa', 118.8, -112., 0, 1.7, y=PC + 2.4); luz(119.2, PC + 1.9, -112.2, FOGO, 7.5, 1.6, 1); objeto('castical', (118.8, ch(118.8, -112., PC + 2.4), -112.), e=.5); vela(118.95, ch(118.95, -112.2, PC + 2.4), -112.2); quadro(118.04, PC + 2.2, -114.6, np.pi / 2, 'ret_rainha', 1.4, 1.2); tapete(119.4, -115.4, 121., -110.2, PC + .012)
    for x, z, a, e in ((119, -125, .6, 1.), (122.6, -125.2, -.4, 1.1), (118.8, -120.4, 1.4, .9)): prop('bau', x, z, a, e, y=PC + 2.4)
    luz(121, PC + 2.4, -122.4, (1., .78, .36), 8.5, 1.6); [torno([(.7 * e, 0), (.5 * e, .14 * e), (.2 * e, .30 * e), (0, .34 * e)], 9, x, PC, z, 'ouro') for x, z, e in ((120.6, -125.1, 1.2), (123.2, -121.4, 1.), (119.2, -123., .8))]; prop('vaso', 123.4, -119.6, 0, 1.4, y=PC + 2.4); prop('busto', 118.7, -119.5, 1., 1.4, y=PC + 2.4)
    # ================ torre
    degr(114, 117, -124, -110, r0, 28); degr(95, 98, -110, -122, r1, 18); degr(114, 117, -122, -110, r2, 18); degr(95, 98, -110, -122, r3, 24); degr(114, 117, -122, -112, r4, 18)
    for x, y, z, a in ((114.05, PC + 4.2, -119., np.pi / 2), (116.95, PC + 9., -112.6, -np.pi / 2), (95.05, F1 + 4., -114., np.pi / 2), (95.05, F1 + 7.2, -121, np.pi / 2), (116.95, F2 + 4.4, -117., -np.pi / 2), (95.05, F3 + 5.6, -115.4, np.pi / 2), (95.05, F4 + 2., -123., np.pi / 2), (116.95, F4 + 4.8, -117., -np.pi / 2)): tocha(x, y, z, a, r=8)
    # quarto das amas: berços, brinquedos, cortinas
    altar(110.6, -121.6, -.8, 'Quarto das Amas', F1 + 2.4)
    def berco(x, z, a, y, e=1.):
        M = ry(a); t = (x, y, z)
        caixa((-.42 * e, .30, -.75 * e), (.42 * e, .40, .75 * e), 'tabua', 1.2, M=M, t=t); caixa((-.38 * e, .40, -.7 * e), (.38 * e, .50, .7 * e), 'linho', 1.2, M=M, t=t, col=False)
        for s in (-1, 1): caixa((s * .42 * e - .03, .30, -.75 * e), (s * .42 * e + .03, .82, .75 * e), 'lambri', 1.2, M=M, t=t); caixa((-.42 * e, 0, s * .75 * e - .03), (.42 * e, 1.0, s * .75 * e + .03), 'lambri', 1.2, M=M, t=t)
    for x, z, a in ((101.4, -121.6, .1), (103.8, -122.2, -.1), (106.2, -121.8, .05), (100.6, -117.6, 1.5), (100.8, -114.8, 1.7)): berco(x, z, a, F1)
    lustre(106, F1 + 3., -116, F1 + 4.4, .8, 8, 1.5, 11); tapete(104.6, -121, 107.4, -110, F1 + .012); cadeira(109.6, -112.4, 2.4, F1); cadeira(111.2, -116., -1.4, F1); [cand(x, z, F1, .7) for x, z in ((99.7, -109.4), (112.3, -112.6), (112.3, -123.3))]
    for x in (101.3, 103.7, 108.3, 110.7): cortina(x, F1 + 4.2, -108.15, 2.2, 3.8, np.pi, 'pano', nx=2, ny=2)
    luz(103, F1 + 2.2, -119, FOGO, 9, 1.2); luz(110, F1 + 2.4, -112.6, (1., .72, .4), 8, 1.1); luz(101, F2 + 3, -114, FOGO, 9, 1.4); luz(111, F2 + 3, -119, FOGO, 9, 1.4)
    # relógio de marés: engrenagens e mostrador
    f_ = lambda p: [p[0], p[1], p[2]]; quads([[[104, F2 + .9, -123.93], [108, F2 + .9, -123.93], [108, F2 + 4.9, -123.93], [104, F2 + 4.9, -123.93]]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'relogio', col=False, luz=2.2); luz(106, F2 + 2.9, -122., (1., .8, .5), 10, 1.7)
    def roda(x, y, z, r, ex, n=14):
        M = np.eye(3) if ex == 'z' else ry(np.pi / 2); a = np.linspace(0, 2 * np.pi, n + 1); Q, U = [], []
        for k in range(n):
            for r0_, r1_, dz in ((r * .74, r, .1),):
                p = lambda R_0, an, zz: M @ np.array([np.sin(an) * R_0, np.cos(an) * R_0, zz]) + [x, y, z]
                for zz, o in ((dz, 1), (-dz, -1)): q_ = [p(r0_, a[k], zz), p(r0_, a[k + 1], zz), p(r1_, a[k + 1], zz), p(r1_, a[k], zz)]; Q.append(q_[::-1] if o > 0 else q_); U.append([[k * .3, 0], [k * .3 + .3, 0], [k * .3 + .3, .3], [k * .3, .3]][::o])
                Q.append([p(r1_, a[k], dz), p(r1_, a[k + 1], dz), p(r1_, a[k + 1], -dz), p(r1_, a[k], -dz)][::-1]); U.append([[k * .3, 0], [k * .3 + .3, 0], [k * .3 + .3, .2], [k * .3, .2]]); Q.append([p(r0_, a[k], dz), p(r0_, a[k + 1], dz), p(r0_, a[k + 1], -dz), p(r0_, a[k], -dz)]); U.append([[k * .3, 0], [k * .3 + .3, 0], [k * .3 + .3, .2], [k * .3, .2]])
        quads([o_[::-1] for o_ in Q], [u_[::-1] for u_ in U], 'bronze', col=False)
        for k in range(n): an = (a[k] + a[k + 1]) / 2; caixa((-.09 * r, r - .02, -.09), (.09 * r, r + .14 * r, .09), 'bronze', 1.2, M=M @ rz(-an), t=(x, y, z), col=False)
        for k in range(3): caixa((-r * .8, -.06, -.05), (r * .8, .06, .05), 'ferrugem', 1.2, M=M @ rz(k * np.pi / 3), t=(x, y, z), col=False)
        escora((x, y, z), M @ np.array([0, 0, 1.]), .09)
    for x, y, z, r_, e in ((101.6, F2 + 2.2, -123.5, 1.9, 'z'), (110.6, F2 + 1.7, -123.5, 1.5, 'z'), (99.4, F2 + 2.8, -118., 2.3, 'x'), (112.6, F2 + 2.4, -114., 2.0, 'x'), (99.5, F2 + 1.4, -113.6, 1.2, 'x')): roda(x, y, z, r_, e)
    caixa((104.6, F2, -117.4), (107.4, F2 + .9, -114.6), 'ferrugem', 1.2); torno([(.55, .9), (.5, 1.1), (.32, 1.2), (.30, 3.6), (.5, 3.7), (.5, 5.)], 10, 106, F2, -116, 'bronze'); [pau((106 + a, F2 + 5, -116 + b), (106 + a, F2 + .9, -116 + b), .03, 'corda', 4) for a, b in ((.9, .9), (-.9, .9), (.9, -.9), (-.9, -.9))]
    tocha(112.95, F2 + 2.2, -110.6, -np.pi / 2, r=9); [prop(n_, x, z, a, e, y=F2 + 2.4) for x, z, n_, a, e in ((101., -109.4, 'caixa', .2, 1.6), (111.6, -109., 'barril', 0, 1.), (110.6, -120.6, 'caixa2', .4, 1.))]
    # salão do rei de prego
    for z in (-121., -116., -111.):
        for x in (100.8, 111.2): coluna(x, z, F3, F3 + 6., .46)
    caixa((104., F3, -123.9), (108., F3 + .35, -121.6), 'arenito_m', 1.4); caixa((105.1, F3 + .35, -123.6), (106.9, F3 + 1.0, -122.5), 'tabua2', 1.2); caixa((105., F3 + .35, -123.8), (107., F3 + 3.1, -123.55), 'tabua2', 1.2); tapete(105, -121.4, 107, -108.4, F3 + .012)
    for k in range(34): a = w.uniform(0, 6.28); x, z, h = w.uniform(100, 112), w.uniform(-123.4, -109), w.uniform(.25, .6); pau((x, F3 - .05, z), (x + .12 * np.cos(a), F3 + h, z + .12 * np.sin(a)), .02, 'ferrugem', 4) if abs(x - 106) > 2 else None
    for x, z in ((102.6, -122.8), (109.4, -122.8), (102.6, -109.3), (109.4, -109.3)): torno([(.42, 0), (.30, .12), (.13, .3), (.12, .85), (.42, 1.12), (.55, 1.35), (.46, 1.35), (.38, 1.22), (0, 1.2)], 8, x, F3, z, 'ferrugem'); CHAMA.append(dict(t='fogueira', p=[x, F3 + 1.25, z], s=.34)); luz(x, F3 + 2.2, z, FOGO, 10, 1.6, 1)
    luz(106, F3 + 5, -116, LUA, 11, 1.1)
    # corredor e quarto da janela acesa
    altar(95.8, -123.2, np.pi / 2, 'A Janela Acesa', F4 + 2.4); tapete(100., -123.7, 113.4, -122.3, F4 + .012, 'x'); lustre(105, F4 + 2.6, -123., F4 + 3.4, .4, 5, 1., 8)
    caixa((107.6, F4, -120.8), (109.4, F4 + .5, -117.8), 'tabua', 1.2); caixa((107.65, F4 + .5, -120.7), (109.35, F4 + .68, -117.9), 'azul', 1.2); caixa((107.6, F4, -120.95), (109.4, F4 + 1.3, -120.8), 'lambri', 1.2); caixa((107.8, F4 + .68, -120.6), (109.2, F4 + .82, -120.1), 'linho', 1.2, col=False)
    quads([[[106.8, F4 + .9, -111.04], [104.4, F4 + .9, -111.04], [104.4, F4 + 3.5, -111.04], [106.8, F4 + 3.5, -111.04]]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'vitral', col=False, luz=3.); luz(105.6, F4 + 2.2, -112.4, JAN, 9, 2.0); CHAMA.append(dict(t='fogueira', p=[105.6, F4 + .95, -111.6], s=.2)); torno([(.3, 0), (.2, .1), (.08, .2), (.08, .8), (.26, .95), (.26, 1.), (0, .98)], 8, 105.6, F4, -111.6, 'ouro')
    mesa_(100.6, -119.6, 102., -117.6, F4, .62); cadeira(102.6, -118.6, -np.pi / 2, F4); prop('jarro', 101.2, -118.2, 0, .8, y=F4 + 2.); quadro(100.04, F4 + 2., -114.6, np.pi / 2, 'ret_rei', 1.3, 1.2); berco(101.4, -112.6, .3, F4, .9); tapete(103.4, -119.8, 106.6, -112.6, F4 + .012); [objeto('concha', (103 + w.uniform(-1.5, 4), F4 + .02, -116 + w.uniform(-3, 3)), ry(w.uniform(0, 6)), w.uniform(1.6, 3.2), col=False) for _ in range(16)]
    luz(104.4, F4 + 2.4, -118, JAN, 8, .9)
    # alto da torre
    caixa((113.8, FT, -122.3), (117.3, FT + 3.9, -112.), 'arenito', 1.4, faces='xzXY', uv=2.); caixa((113.8, FT + 2.7, -112.3), (117.3, FT + 3.9, -111.95), 'arenito', 1.4, faces='Zy'); [caixa((x, FT, -112.25), (x + .25, FT + 2.8, -111.95), 'arenito_m', 1.4) for x in (113.8, 117.05)]
    for k in range(16):
        a = k / 16 * 2 * np.pi + .2; x, z = TX + 9.7 * np.sin(a), TZ + 9.7 * np.cos(a)
        if x > 111.6 and z > -113.4 and z < -107.6: continue
        torno([(.36, 0), (.36, 1.25), (.5, 1.35), (.5, 1.6), (.2, 1.7), (0, 2.1)], 6, x, FT, z, 'arenito_m')
    for a in (.8, 2.4, 3.9, 5.5): x, z = TX + 8.2 * np.sin(a), TZ + 8.2 * np.cos(a); torno([(.42, 0), (.30, .12), (.13, .3), (.12, .85), (.42, 1.12), (.55, 1.35), (.46, 1.35), (.38, 1.22), (0, 1.2)], 8, x, FT, z, 'bronze'); ENT.append(dict(t='pira2', p=[x, FT + 1.4, z])); luz(x, FT + 2.3, z, FRIO, 9, 1.1)
    for k in range(20):
        a0, a1 = k / 20 * 2 * np.pi, (k + 1) / 20 * 2 * np.pi; f = lambda a, r_: [TX + r_ * np.sin(a), FT + .015, TZ + r_ * np.cos(a)]; g_ = lambda a, r_: [.5 + .4995 * r_ / 2.6 * np.sin(a), .5 + .4995 * r_ / 2.6 * np.cos(a)]; poe([[f(0, 0), f(a0, 2.6), f(a1, 2.6)]], [[[.5, .5], g_(a0, 2.6), g_(a1, 2.6)]], 'selo', col=False)
    # casca da torre e telhados do paço, vistos de fora
    T_ = dict(col=False, g='torre', uv=3.); caixa((94.4, 10.5, -124.6), (117.6, FT - .4, -107.4), 'lasca', 3., faces='xXz', **T_); [caixa((a, b, -124.6), (c, d, -107.4), 'lasca', 3., faces='Z', **T_) for a, b, c, d in ((94.4, 10.5, 105, FT - .4), (107, 10.5, 117.6, FT - .4), (105, 10.5, 107, F1), (105, F1 + 2.7, 107, FT - .4))] # vão = porta do terraço; caixa((93.6, FT - 1.2, -125.4), (118.2, FT - .02, -106.6), 'arenito', 3., faces='xXzZ', **T_)
    for y in (F1 - .4, F2 - .4, F3 - .4, F4 - .4): [caixa((a, y, -125.), (b, y + .5, -107.), 'arenito', 3., faces='xXzZYy', **T_) for a, b in (((94., 105.), (107., 118.)) if y < F1 else ((94., 118.),))]
    caixa((82.6, 11.2, -127.), (125., 11.6, -96.6), 'telha', 3., faces='YZxX', **T_); caixa((82.6, 9.8, -97.2), (125., 11.25, -96.6), 'arenito', 3., faces='yZ', **T_)
    for x, y, z in ((99.4, F1 + 2.2, -107.3), (112.4, F1 + 2.2, -107.3), (99.4, F2 + 2.4, -107.3), (112.4, F2 + 2.4, -107.3), (99.4, F3 + 3., -107.3), (106., F3 + 3., -107.3), (112.4, F3 + 3., -107.3), (94.3, F2 + 2.4, -112.), (94.3, F3 + 3., -116.)): CHAMA.append(dict(t='janela', p=[x, y, z], s=.5))
    CHAMA.append(dict(t='janela', p=[106., F4 + 2.3, -107.2], s=1.05))
    # ================ ossário
    altar(-48., -47.6, 2.6, 'Ossário dos Devedores', OY + 2.4); degX(-55, -53, -46, -33, rOs, 26); tocha(-39.4, 4.4, -54.95, 0, r=8); tocha(-32.9, 7.6, -54.9, 0, r=5, i=.9)
    for x in (-60.6, -55, -49.4):
        for z in (-58.4, -49.6): coluna(x, z, OY, OY + 9.2, .5, 'ossos', 'arenito_m')
    for x, z, a in ((-63.95, -59.6, np.pi / 2), (-63.95, -48.4, np.pi / 2), (-46.05, -59.6, -np.pi / 2)): tocha(x, OY + 2.2, z, a, r=9)
    for x, z in ((-59.5, -64.6), (-51.5, -64.6), (-59.5, -43.6), (-51.5, -43.6)): caixa((x - 1.1, OY, z - .5), (x + 1.1, OY + .7, z + .5), 'arenito_m', 1.2); caixa((x - 1.2, OY + .7, z - .58), (x + 1.2, OY + .82, z + .58), 'arenito', 1.2); luz(x, OY + 2.2, z, VERDE, 6, 1.1); vela(x - .7, OY + .98, z, .07); torno([(.04, 0), (.035, .12), (0, .12)], 5, x - .7, OY + .82, z, 'linho', col=False, luz=2.)
    for k in range(40): x, z = w.uniform(-63, -47), w.uniform(-61, -47); L_ = w.uniform(.2, .45); a = w.uniform(0, 3.1); pau((x, OY + .04, z), (x + np.cos(a) * L_, OY + .05, z + np.sin(a) * L_), .028, 'osso', 4)
    luz(-55, OY + 3.6, -54, (.5, .85, .6), 12, 1.5); luz(-49.6, OY + 2.6, -54, (.5, .85, .6), 8, .8)
    moldura(-65.5, -54, 4., OY, 2.6, 'z', p=.6, s=.5); prop('barris', -47.2, -60.4, .4, .6, y=OY + 2.4); prop('caixa', -62.6, -60.8, .4, 1.5, y=OY + 2.4)
    luz(-51.5, OY + 2.6, -72.6, (1., .78, .36), 8.5, 1.8); caixa((-53, OY, -75.6), (-50, OY + .5, -74.2), 'arenito_m', 1.2); vela(-52.6, OY + .8, -74.8); vela(-50.4, OY + .8, -74.8); prop('busto', -54.3, -75.3, .5, 1.4, y=OY + 2.4); prop('busto', -48.7, -75.3, -.5, 1.4, y=OY + 2.4)
    # sala das contas
    for a in range(8): an = a * np.pi / 4 + .39; x, z = -75.5 + 7. * np.sin(an), -54 + 6.4 * np.cos(an); torno([(.55, 0), (.55, .3), (.4, .42), (.36, 6.9), (.55, 7.3), (.55, 8.4)], 8, x, OY, z, 'ossos')
    for x, z in ((-82.4, -60.4), (-82.4, -47.6), (-68.6, -60.4), (-68.6, -47.6)): torno([(.42, 0), (.30, .12), (.13, .3), (.12, .85), (.42, 1.12), (.55, 1.35), (.46, 1.35), (.38, 1.22), (0, 1.2)], 8, x, OY, z, 'ferrugem'); CHAMA.append(dict(t='fogueira', p=[x, OY + 1.25, z], s=.34)); luz(x, OY + 2.2, z, FOGO, 11, 1.7, 1)
    mesa_(-83.4, -56.4, -82., -51.6, OY, 1.0); [torno([(.22, 0), (.2, .06 + .05 * k), (0, .07 + .05 * k)], 8, -82.7, OY + 1., -55.6 + k * 1.1, 'ouro', col=False) for k in range(4)]; luz(-75.5, OY + 5., -54, LUA, 11, .9)
    # ================ gruta do Boa Hora
    caixa((33.2, -5., 28.4), (35.02, .6, 29.93), 'rocha', 2.); caixa((33.2, -5., 33.07), (35.02, .6, 34.6), 'rocha', 2.)
    caixa((34.3, -5., 29.7), (36.2, -3.06, 33.3), 'areia2', 2.); caixa((34.2, -.44, 29.3), (35.02, 1.6, 33.7), 'rocha', 2.)
    torno([(9.75, -4.), (9.95, -.6), (10.25, -.3), (10.25, .1), (10.0, .3), (10.0, 1.12), (9.6, 1.13)], 28, TX, FT, TZ, 'lasca', col=False)
    navio(np.array([58., GY + .5, 21.6]), ry(.06) @ rz(.12) @ rx(.05))
    B0, B1 = (51.5, -9.3, 28.5), (62.5, -5.0, 36.) # porão: caixa de tábuas com rombo a oeste e escotilha
    esp_ = .22; cx_ = lambda a, b: caixa(a, b, 'casco', 1.3, uv=2.4)
    cx_((B0[0], B0[1] - .3, B0[2]), (B1[0], B0[1] + .02, B1[2])); cx_((B0[0], B0[1], B0[2]), (B1[0], B1[1], B0[2] + esp_)); cx_((B0[0], B0[1], B1[2] - esp_), (B1[0], B1[1], B1[2])); cx_((B1[0] - esp_, B0[1], B0[2]), (B1[0], B1[1], B1[2])); cx_((B0[0], B0[1], B0[2]), (B0[0] + esp_, B1[1], 30.9)); cx_((B0[0], B0[1], 33.3), (B0[0] + esp_, B1[1], B1[2])); cx_((B0[0], -6.5, 30.9), (B0[0] + esp_, B1[1], 33.3)); cx_((50.85, -11., 30.7), (51.6, -9.62, 33.5)); cx_((50.2, -11., 30.5), (50.9, -9.98, 33.7)); [cx_((a, B1[1] - .2, b), (c, B1[1], d)) for a, b, c, d in ((B0[0], B0[2], 59.6, B1[2]), (61.6, B0[2], B1[0], B1[2]), (59.6, B0[2], 61.6, 33.), (59.6, 35., 61.6, B1[2]))] # escotilha para o rancho
    for x in (54.2, 57., 59.8): pau((x, B0[1], 28.8), (x, B1[1], 28.8), .11, 'tabua2', 5); pau((x, B0[1], 35.7), (x, B1[1], 35.7), .11, 'tabua2', 5); pau((x, B1[1] - .32, 28.7), (x, B1[1] - .32, 35.8), .1, 'tabua2', 4)
    for x, z, n_, a, e in ((60.8, 29.6, 'barris', .4, .62), (57.6, 34.2, 'caixa', .2, 1.6), (53., 29.4, 'caixa2', .6, 1.), (59.4, 35.2, 'barril', 0, 1.), (54.6, 34.8, 'canhao', 1.4, 1.)): prop(n_, x, z, a, e, y=B1[1] - .5)
    luz(57, -6.2, 32., MAR, 9, 1.4); luz(60.6, -7.4, 31.6, (1., .72, .4), 5, .9); fungo(52.6, B0[1], 35.2, 4, 4., .8); fungo(61.8, B0[1], 32., 4, 4., .8)
    for x, z, i in ((49, 22, 1.), (56, 20, 1.1), (66, 24, 1.1), (71, 30, .9), (50, 39, 1.), (62, 40, .9), (40, 31.5, .9)): luz(x, (rGr(x) if x < 45 else GY) + 3.2, z, MAR, 12, i)
    luz(60, 3., 30, LUA, 16, 1.1)
    for x, z in ((46.4, 18), (47, 42.6), (54, 17.4), (64.6, 17.2), (73.6, 19), (73.4, 28.6), (57, 42.8), (49.6, 26.4), (38.6, 30.4), (42.6, 32.6)): fungo(x, ch(x, z, -5. if x > 45 else rGr(x) + 2.), z, 5, 5., 1.)
    for x, z, a in ((47.6, 20.4, .4), (52.8, 40.6, 1.2), (66.4, 20.6, 2.), (70.6, 25.2, .7), (49.2, 36.4, 1.6), (63.8, 26.4, .2)): h = w.uniform(4., 7.); carta((x, GY + h, z), 1.6, h, a, 'alga', 1, h / 2.2); carta((x + .4, GY + h * .7, z + .2), 1.2, h * .7, a + 1.4, 'alga', 1, h / 3)
    for x, z, n_, a, e in ((47., 23.6, 'pedra1', .4, .9), (72.4, 22.4, 'pedra5', 2., 1.), (54.6, 19., 'pedra3', 1., 1.1), (68.4, 27.6, 'pedra1', 2.6, .8), (47.2, 39., 'pedra5', .8, .9)): prop(n_, x, z, a, e, -.1, y=GY + 4)
    altar(72.6, 42., -2.3, 'O Boa Hora', 1.6); yk = ch(70.4, 38.2, 1.6); objeto('fogueira', (70.4, yk + .05, 38.2), e=.8); CHAMA.append(dict(t='fogueira', p=[70.4, yk + .28, 38.2], s=.46)); luz(70.4, yk + .9, 38.2, FOGO, 11, 2.3, 1); prop('barril', 73.8, 39.6, 0, 1., y=1.6); prop('caixa', 73.6, 37.2, .5, 1.6, y=1.6); objeto('lampiao', (72.9, ch(72.9, 36.0, 1.6), 36.0), ry(.6), 1.2)
