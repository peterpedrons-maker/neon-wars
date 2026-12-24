# REFORMA DOS CAMINHOS: andares de cima, voltas e mirantes. Não roda sozinho: mundo.py executa em etapas.
#   'v_celas': salas no chão   'sup': andar de cima do átrio (camada própria)   'v_coisas': pedra, luz e móveis
# Regra de desenho: todo lugar grande tem (1) um ponto alto de onde se vê o que vem, (2) mais de um caminho, (3) um marco que se enxerga de longe.
YG = 8.                                                     # piso da galeria do átrio
def rGal(x, z): return 4. + 4. * lim((-48 - z) / 7.)          # escada da galeria (sobe para o norte)
def rBan(x, z): return PC + 3.6 * lim((-106 - z) / 7.)        # escada da galeria dos músicos
def rPat(x, z): return PB + 3. * lim((x - 46.) / 6.)          # escada do pátio
def rPre(x, z): return 1.6 + 2.4 * lim((x + 29.) / 4.)        # escada do poço dos presos
if ETAPA == 'v_celas':
    # ---------------- casa da guarda: estrado do oficial, a oeste
    for x0, y in ((-26, 4.3), (-27, 4.6)): sala(x0, -60, x0 + 1, -50, y, 8.2, 'laje', 'parede', 'tabua', 'parede_m')
    sala(-31, -60, -27, -50, 4.9, 8.2, 'tabua', 'parede', 'tabua', 'parede_m')
    # ---------------- passagem dos presos: deixa de ser um corredor reto de 50 m
    sala(-25, -50, -22, -45, 4., lambda x, z: 7.5 - 1.05 * (abs(x + 23.5) / 1.5) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    top = lambda x, z: 9.2 - .5 * (abs(z + 38.5) / 6.5) ** 2
    sala(-31, -45, -20, -32, 1.6, top, 'laje', 'limo', 'teto', 'parede_m'); sala(-29, -40, -23, -35, 1.3, top, 'laje', 'limo', 'teto'); sala(-28, -39, -24, -36, 1., top, 'seixos', 'limo', 'teto') # dois degraus: passo de mais de ~.35 prende quem cai
    sala(-25, -45, -20, -41, 4., top, 'laje', 'limo', 'teto', 'parede_m'); sala(-29, -45, -25, -43, rPre, top, 'laje', 'limo', 'teto', 'parede_m')
    sala(-27, -32, -25, -29, 1.6, 4.2, 'laje', 'reboco', 'teto')                                                             # nicho do escrivão
    sala(-31, -32, -28, -26, lambda x, z: 1.6 + .3 * lim((z + 32) / 6), 4.6, 'laje', 'limo', 'teto', 'parede_m')
    top2 = lambda x, z: 7.4 - 1.6 * (abs(x + 26) / 5) ** 2.2
    sala(-31, -26, -21, -14, 1.9, top2, 'laje', 'parede', 'teto', 'parede_m')                                               # sala desabada
    for k, y in enumerate((2.2, 2.5, 2.8, 3.1)): sala(-31, -16 - k, -28, -15 - k, y, top2, 'laje', 'parede', 'teto', 'parede_m')
    sala(-31, -23, -28, -19, 3.4, top2, 'laje', 'parede', 'teto', 'parede_m')
    sala(-25, -14, -22, 2, 1.9, lambda x, z: 5.4 - 1.05 * (abs(x + 23.5) / 1.5) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    # ---------------- átrio: escada da galeria
    sala(-19, -48, -16, -46, 4., 7., 'laje', 'arenito', 'teto', 'arenito_m'); sala(-19, -55, -17, -48, rGal, lambda x, z: rGal(x, z) + 3., 'laje', 'limo', 'teto', 'arenito_m')
    for i in (-19, -18): FURO.add((i, -55, 0, -1))
    for j in range(-55, -49): FECHA.update({('base', -20, j, 1, 0), ('base', -19, j, -1, 0)})  # a escada não aparece mais recortada na parede da casa da guarda
    for j in range(-66, -46):                                                                                               # nave aberta para a galeria
        for k in ((-9, j, -1, 0), (0, j, 1, 0)): ABRE[('base',) + k] = (YG if j in (-65, -64) else YG + .75, 11.)
    # ---------------- escada da torre: patamar com janela para a cidade
    sala(10, -114, 13, -111, -1., 2.6, 'laje', 'limo', 'teto', 'parede_m')
    for i in (10, 11, 12): ABRE['base', i, -114, 0, -1] = (.05, 2.0)
    # ---------------- beco, pátio dos varais e oficina dos moldes
    tb = dict(mt='tabua', base='parede_m'); sala(36, -89, 41, -87, PB, PB + 2.75, 'laje', 'parede', **tb); sala(41, -89, 45, -87, PB, PB + 2.75, 'laje', 'limo', **tb); sala(40, -87, 42, -82, PB, PB + 2.75, 'laje', 'lasca', **tb)
    for j in (-84, -83): FECHA.update({('base', 39, j, 1, 0), ('base', 40, j, -1, 0)}) # o beco passa rente ao largo
    mur = lambda x, y, z: 'limo' if y < PB + .6 else 'reboco' if z > -90 else 'lasca'
    sala(45, -96, 55, -84, PB, 1., 'leque', mur, None, None, aberto=True); sala(46, -96, 52, -94, rPat, 1., 'laje', 'parede', None, None, aberto=True); sala(52, -96, 55, -84, PB + 3., 1., 'laje', 'parede', None, None, aberto=True)
    sala(55, -88, 57, -86, PB + 3., PB + 5.5, 'tabua', 'reboco', 'tabua'); sala(57, -91, 69, -85, PB + 3., lambda x, z: PB + 6.5 - .9 * abs(z + 88) / 3, 'tabua', 'reboco', 'tabua', 'tabua2')
    sala(66, -85, 68, -83, PB + 3.9, PB + 5.6, 'arenito', 'arenito', 'arenito')                                             # janela sobre a capela
    # ---------------- paço: escada e galeria dos músicos
    sala(81, -106, 84, -104, PC, PC + 3.2, 'xadrez', 'damasco', 'teto', 'lambri'); sala(81, -113, 83, -106, rBan, lambda x, z: rBan(x, z) + 3.1, 'laje', 'parede', 'teto', 'parede_m'); sala(81, -115, 84, -113, PC + 3.6, PC + 6.7, 'laje', 'parede', 'teto', 'parede_m')
elif ETAPA == 'sup':
    gal = lambda x0, x1: sala(x0, -66, x1, -46, YG, 11., 'piso', 'arenito', 'teto', 'arenito_m'); gal(-16, -9); gal(1, 8)
    sala(-19, -57, -16, -55, YG, 11., 'piso', 'limo', 'teto', 'arenito_m'); [FURO.add((i, -56, 0, 1)) for i in (-19, -18)]
    for j in range(-66, -46): ABRE['sup', -10, j, 1, 0] = ABRE['sup', 1, j, -1, 0] = (YG if j in (-65, -64) else YG + .75, 11.)
    sala(8, -50, 14, -48, YG, 10.8, 'laje', 'limo', 'teto', 'arenito_m'); sala(12, -48, 14, -42, YG, 10.6, 'laje', 'limo', 'teto', 'arenito_m'); [FURO.add((i, -43, 0, 1)) for i in (12, 13)] # mirante do salão das lanternas
elif ETAPA == 'v_coisas':
    q = np.random.default_rng(31); LAMP = (1., .60, .26)
    def degZ(x0, x1, za, zb, f, n, L='laje'):
        for k in range(n): a, b = za + (zb - za) * k / n, za + (zb - za) * (k + 1) / n; h = max(f((x0 + x1) / 2, a), f((x0 + x1) / 2, b)); caixa((x0, h - .6, min(a, b)), (x1, h - .02, max(a, b)), L, 1.5, faces='YzZ', col=False)
    def degXf(z0, z1, xa, xb, f, n, L='laje'):
        for k in range(n): a, b = xa + (xb - xa) * k / n, xa + (xb - xa) * (k + 1) / n; h = max(f(a, (z0 + z1) / 2), f(b, (z0 + z1) / 2)); caixa((min(a, b), h - .6, z0), (max(a, b), h - .02, z1), L, 1.5, faces='XxY', col=False)
    def balaustre(a, b, y, h=.78, L='arenito'): # parapeito de colunetas entre dois pontos
        a, b = np.array(a, float), np.array(b, float); d = b - a; c = np.linalg.norm(d); an = np.arctan2(d[0], d[1]); M = ry(an); m = (a + b) / 2; caixa((-.13, h - .13, -c / 2), (.13, h, c / 2), L, 1.6, M=M, t=(m[0], y, m[1]), col=False); caixa((-.12, 0, -c / 2), (.12, .12, c / 2), L, 1.6, M=M, t=(m[0], y, m[1]), col=False); n = max(1, int(c / .55))
        for k in range(n): p = a + d * (k + .5) / n; torno([(.07, .1), (.10, .22), (.045, .42), (.07, h - .12)], 5, p[0], y, p[1], L, col=False)
        nx = np.array([d[1], -d[0]]) / c * .1; Q = [[[*(a + s * nx)[:1], y, (a + s * nx)[1]], [(b + s * nx)[0], y, (b + s * nx)[1]], [(b + s * nx)[0], y + h, (b + s * nx)[1]], [(a + s * nx)[0], y + h, (a + s * nx)[1]]] for s in (-1, 1)]; quads(Q, [[[0, 0]] * 4] * 2, 'laje', g='invisivel')
    def entulho(x, z, y, n, r, L=('lasca', 'arenito_m', 'parede')): # monte de blocos caídos
        for k in range(n): a, d = q.uniform(0, 6.28), r * q.random() ** .6; s = q.uniform(.22, .62) * (1.15 - d / r * .5); yy = y + max(0, (r - d) * .55 * q.uniform(.4, 1.)); caixa((-s / 2, -s * .3, -s * .4), (s / 2, s * .3, s * .4), str(q.choice(L)), 2., M=ry(q.uniform(0, 6)) @ rx(q.uniform(-.5, .5)) @ rz(q.uniform(-.5, .5)), t=(x + d * np.sin(a), yy, z + d * np.cos(a)), col=False)
        torno([(r * .95, -.1), (r * .7, r * .28), (r * .35, r * .52), (0, r * .58)], 9, x, y, z, 'cascalho')
    def gaiola(x, y, z, y1): # gaiola de ferro pendurada
        for a in np.arange(0, 6.28, .785): pau((x + .42 * np.sin(a), y, z + .42 * np.cos(a)), (x + .42 * np.sin(a), y + 1.5, z + .42 * np.cos(a)), .022, 'ferrugem', 3)
        for h in (0, .75, 1.5): torno([(.46, h - .03), (.46, h + .03), (.38, h + .03), (.38, h - .03), (.46, h - .03)], 8, x, y, z, 'ferrugem', col=False)
        torno([(.42, 1.5), (.05, 1.85), (0, 1.9)], 8, x, y, z, 'ferrugem', col=False); torno([(0, .02), (.42, .03)][::-1], 8, x, y, z, 'ferrugem', col=False); carta((x, y1, z), .3, y1 - y - 1.8, .4, 'corrente', 1, 4)
    # ================ praia: colosso caído e estrada antiga até a gruta
    objeto('busto', (17.6, -.9, 17.0), ry(-1.9) @ rx(-.30) @ rz(.34), 8.5); luz(14.4, 3.4, 15.6, LUA, 8, .8) # cabeça de rei, meio enterrada
    for x, z, h, t in ((3.0, 6.4, 1.5, .1), (9.9, 2.6 + 3.2, .8, -.12), (-.6, 3.2 + .4, 2.9, 0), (7.4, 17.2, 1.1, .3), (12.6, 19.0, .7, -.2)):
        y = ch(x, z, 4.4); M = rz(t) @ rx(t * .6); n = 9; pf = [(.62, -.4), (.62, .16), (.46, .30), (.42, h), (0, h - .06)]; V_ = [M @ np.array([r * np.sin(a), yy, r * np.cos(a)]) + [x, y, z] for r, yy in pf for a in np.linspace(0, 2 * np.pi, n + 1)]
        for k in range(len(pf) - 1): i0, i1 = k * (n + 1), (k + 1) * (n + 1); quads([[V_[i0 + i], V_[i0 + i + 1], V_[i1 + i + 1], V_[i1 + i]] for i in range(n)], [[[i * .3, 1 - pf[k][1] / 2], [(i + 1) * .3, 1 - pf[k][1] / 2], [(i + 1) * .3, 1 - pf[k + 1][1] / 2], [i * .3, 1 - pf[k + 1][1] / 2]] for i in range(n)], 'arenito_m')
    y = ch(-13.6, 4.6, 9.); prop('banco', -13.0, 4.0, .5, 1., y=9.); objeto('lampiao', (-14.6, ch(-14.6, 5.4, 9.), 5.4), ry(.3), 1.3); luz(-14.4, y + 1.0, 5.6, FOGO, 7.5, 1.1, 1); CHAMA.append(dict(t='brasa', p=[-14.6, ch(-14.6, 5.4, 9.) + .28, 5.4], s=.12)); pau((-15.6, y - .2, 6.6), (-15.4, y + 3.4, 6.8), .07); carta((-15.0, y + 3.3, 6.75), 1.1, 1.3, -.2, 'pano')
    # ================ poço dos presos
    moldura(-23.5, -45.1, 3., 4., 2.1, p=.5, s=.4); moldura(-29.5, -32.05, 3., 1.6, 1.9, p=.5, s=.4); degXf(-45, -43, -29, -25, rPre, 9)
    balaustre((-25, -41.1), (-20, -41.1), 4.); balaustre((-25.1, -43), (-25.1, -41), 4.); caixa((-29, 1.6, -43.12), (-25, 1.62, -42.98), 'arenito', 1.5, col=False)
    for x in (-30.2, -21.2):
        for z in (-39.8, -34.4): coluna(x, z, 1.6, 8.5, .46, 'limo', 'arenito_m')
    for x in (-30.2, -21.2): arco((x, -39.8), (x, -34.4), 6.2, 1.5, .5, .7)
    for z in (-39.8, -34.4): arco((-30.2, z), (-21.2, z), 6.2, 1.9, .5, .7, n=10)
    gaiola(-27.4, 3.3, -38.6, 8.8); gaiola(-24.6, 4.4, -36.2, 8.9); gaiola(-29.0, 5.0, -36.4, 8.8)
    FEIXE.append(dict(p=[-26, 1.3, -37.5], h=7.5, r0=.8, r1=1.7, c=LUA)); luz(-26, 7.6, -37.5, LUA, 12, 1.7); luz(-26, 2.2, -37.5, MAR, 6.5, .7); quads([[[-27.3, 8.98, -38.8], [-24.7, 8.98, -38.8], [-24.7, 8.98, -36.2], [-27.3, 8.98, -36.2]]], [[[0, 1], [1, 1], [1, 0], [0, 0]]], 'grade', col=False, g='duplo')
    tocha(-20.05, 6., -43.6, -np.pi / 2, r=8); tocha(-30.95, 3.6, -37.2, np.pi / 2, r=8.5); tocha(-28.05, 3.5, -29, -np.pi / 2, r=6.5)
    objeto('mesa', (-26.4, 1.6, -30.5), ry(1.57), 1.7); luz(-26, 2.8, -30.4, FOGO, 3.8, .9, 1); CHAMA.append(dict(t='vela', p=[-26.5, 2.44, -30.2], s=.07)); torno([(.03, 0), (.03, .08), (0, .08)], 6, -26.5, 2.32, -30.2, 'pano', col=False, luz=2.)
    for x, z, n_, a, e in ((-20.8, -33., 'barril', 0, 1.), (-21.8, -32.8, 'balde', 1, 1.1), (-30.4, -41.6, 'caixa', .4, 1.6)): prop(n_, x, z, a, e, y=3.6)
    for x, z in ((-29.4, -35.4), (-22.6, -40.4)): fungo(x, 1.6, z, 4, 4., .7)
    # ================ sala desabada
    entulho(-22.9, -24.4, 1.9, 13, 1.6); entulho(-26.4, -15.2, 1.9, 8, .95); entulho(-23.6, -19.4, 1.9, 5, .7)
    moldura(-23.5, -14.05, 3., 1.9, 2.0, p=.5, s=.4); balaustre((-28.05, -23), (-28.05, -19), 3.4); balaustre((-30.95, -23.05), (-28.05, -23.05), 3.4)
    for z in (-22.6, -17.6): coluna(-25.6, z, 1.9, 6.9 if z < -20 else 4.1, .42, 'arenito', 'arenito_m')
    FEIXE.append(dict(p=[-22.9, 2.4, -24.0], h=5, r0=.6, r1=1.3, c=LUA)); luz(-23.2, 5.4, -23.6, LUA, 9, 1.5); tocha(-30.95, 5.3, -21.6, np.pi / 2, r=8.5); tocha(-21.05, 3.8, -17.2, -np.pi / 2, r=7.5); carta((-24.6, 6.8, -24.6), 2.2, 2.6, .3, 'raiz_d'); prop('barril', -30.4, -22.4, 0, 1., y=5.6); prop('caixa2', -29.4, -22.5, .3, 1.1, y=5.6)
    tocha(-24.95, 3.9, -6, np.pi / 2, r=7.5)
    # ================ casa da guarda
    for z in (-58.4, -52.2): coluna(-25.2, z, 4., 7.6, .30, 'tabua2', 'tabua2')
    caixa((-25.4, 7.5, -61.9), (-25., 7.8, -50.1), 'tabua2', 1.5, col=False)
    # ================ átrio: galeria, ponte sobre a porta, mirante
    degZ(-19, -17, -48, -55, rGal, 16); moldura(-16.05, -47, 2., 4., 1.9, 'z', p=.4, s=.35); moldura(-16.05, -56, 2., YG, 1.8, 'z', p=.4, s=.35); tocha(-18.95, 6.0, -47., np.pi / 2, r=7); tocha(-18.95, 9.9, -56, np.pi / 2, r=7)
    for x0, x1 in ((-9.24, -8.96), (.96, 1.24)):
        for za, zb in ((-66, -65), (-63, -46)): caixa((x0, 8.62, za), (x1, 8.84, zb), 'arenito_m', 1.5)
    caixa((-9.1, 7.55, -65.05), (1.1, YG, -62.95), 'arenito', 1.4); caixa((-9.05, YG - .02, -65.), (1.05, YG + .015, -63.), 'laje', 1.3, faces='Y', col=False)
    # capela por fora: parede de cima, pilastras, janelas e telhado (vistos do pátio e do terraço)
    caixa((43., .4, -83.62), (69.4, 5.9, -83.2), 'arenito', 1.8, faces='zxX', col=False); caixa((42.9, 5.6, -83.95), (69.5, 5.95, -83.2), 'arenito', 2.4, faces='zyYxX', col=False)
    for x in (45.64, 49.16, 52.68): caixa((x - .3, .4, -83.95), (x + .3, 5.6, -83.6), 'arenito', 1.4, faces='zxX', col=False)
    for x in (47.4, 50.92): janela_c(x, 3.6, -83.62, np.pi, x < 50)
    for M_, z in ((rx(-.345), -83.95), (ry(np.pi) @ rx(-.345), -57.05)): caixa((-13.3, -.1, 0), (13.3, .06, 14.4), 'telha', 2., M=M_, t=(56.2, 5.9, z), col=False)
    for x in (-8.6, .6): [torno([(.95, 0), (0, .02)], 10, x, 8.58, z, 'arenito_m') for z in CZ] # tampa das colunas
    for z in (-65., -63.02): balaustre((-8.9, z), (.9, z), YG)
    for x in (-6.6, -1.4): caixa((x - .22, 6.9, -64.9), (x + .22, 7.56, -63.1), 'arenito_m', 1.4, col=False)
    for x, z, a in ((-15.9, -50.6, np.pi / 2), (-15.9, -62.6, np.pi / 2), (7.9, -53.2, -np.pi / 2), (7.9, -63.4, -np.pi / 2)): tocha(x, 9.9, z, a, r=9.5, i=1.9)
    for x, z, n_, a, e in ((-15., -65., 'barris', 1., .7), (-10.2, -47.1, 'caixa', .3, 1.6), (-14.8, -47., 'anfora', 0, 1.6), (6.9, -46.9, 'barril', .4, 1.), (6., -47., 'caixa2', .2, 1.1), (6.8, -65.2, 'busto', -.8, 1.6), (2.2, -46.9, 'estatua', 3.1, .8)): prop(n_, x, z, a, e, y=YG + 2.4)
    for x, z, w, h, a in ((-12.6, -60.4, 2., 1.7, .1), (4.4, -58.6, 2.2, 1.5, 0), (-12, -52., 1.6, 1.2, 1.5)): carta((x, 10.96, z), w, h, a, 'alga')
    moldura(8.05, -49, 2., YG, 1.8, 'z', p=.4, s=.35); tocha(13.95, 9.8, -46.4, -np.pi / 2, r=6.5)
    caixa((11.4, 7.4, -42.6), (14.6, YG, -39.6), 'arenito_m', 1.2); [caixa(a, b, 'arenito', 1.2) for a, b in (((10.9, 7.4, -43.6), (12., 10.7, -40.6)), ((14., 7.4, -43.6), (15.1, 10.7, -40.6)), ((10.6, 10.45, -43.6), (15.4, 13., -40.2)))]; caixa((12., YG - .02, -42.), (14., YG + .012, -39.6), 'laje', 1.2, faces='Y', col=False); balaustre((11.5, -39.75), (13.3, -39.75), YG); torno([(1.25, 2.2), (1.1, 4.2), (.95, 5.2), (.7, 5.5), (0, 5.55)], 9, 14.75, 0, -38.75, 'rocha', uv=(4, 1.6)); torno([(1.15, 2.), (.95, 3.5), (.75, 4.1), (0, 4.2)], 8, 16.7, 0, -38.3, 'rocha', uv=(4, 1.6)); torno([(.12, 0), (.12, .9), (0, .95)], 6, 11.5, YG, -39.85, 'arenito', col=False); luz(13., 9.8, -41.2, FOGO, 6, 1., 1); objeto('lampiao', (12.3, YG, -41.2), ry(.3), 1.2); CHAMA.append(dict(t='brasa', p=[12.3, YG + .26, -41.2], s=.12))
    # ================ escada da torre: patamar
    caixa((9.9, -.12, -114.2), (13.1, .08, -113.8), 'arenito', 1.4); [torno([(.14, 0), (.10, .2), (.10, 1.75), (.15, 1.95)], 7, x, .06, -114., 'arenito', col=False) for x in (11., 12.)]; prop('banco', 11.5, -113.2, 0, 1.1, y=1.5); luz(11.5, 1., -113.4, LUA, 6.5, 1.3); prop('jarro', 12.5, -113.3, 1., 1., y=1.5) if False else None
    moldura(11.5, -111.02, 3., -1., 1.9, p=.4, s=.35, L='arenito')
    # ================ rua: passadiço que corta a vista, beco e pátio
    for a, b, L, fc in (((21.6, -1.9, -108.4), (36.4, 2.3, -105.6), 'reboco', 'zZ'), ((21.6, -2.15, -108.5), (36.4, -1.88, -105.5), 'tabua2', 'zZyY')): caixa(a, b, L, 1.6, faces=fc)
    for zc, a in ((-105.58, 0.), (-108.42, np.pi)):
        for k, x in enumerate((24.2, 27.4, 30.6, 33.8)): janela_c(x, .5, zc, a, (k + (a > 0)) % 3 != 1)
        for x in np.arange(21.9, 36.5, 1.6): caixa((x - .08, -1.9, zc - .06), (x + .08, 2.3, zc + .06), 'tabua2', 1.5, col=False)
        caixa((21.6, 1.9, zc - .07), (36.4, 2.15, zc + .07), 'tabua2', 1.5, col=False); arco((22.05, zc), (35.95, zc), -4.6, 2.35, .5, .5, L='arenito', n=12)
    for s, (z0, z1) in ((1, (-107., -105.1)), (-1, (-108.9, -107.))): zb, yb, yt = (z1, 2.1, 4.0) if s > 0 else (z0, 2.1, 4.0); o = [[21.4, yb, zb], [36.6, yb, zb], [36.6, yt, -107.], [21.4, yt, -107.]]; u = [[0, 1.6], [7.6, 1.6], [7.6, 0], [0, 0]]; o, u = (o, u) if s > 0 else (o[::-1], u[::-1]); quads([o, o[::-1]], [u, u[::-1]], 'telha', col=False)
    for x in np.arange(23.2, 36., 2.1): caixa((x - .09, -2.4, -108.4), (x + .09, -2.12, -105.6), 'tabua2', 1.5, col=False)
    luz(29., -3.2, -107., LAMP, 7.5, 1.0, 1); objeto('lampiao', (29., -3.2, -107.), e=1.); CHAMA.append(dict(t='brasa', p=[29., -2.98, -107.], s=.18)); pau((29., -2.2, -107.), (29., -2.8, -107.), .02, 'ferrugem', 3)
    moldura(35.95, -88., 2., PB, 2.05, 'z', p=.4, s=.3); moldura(45.05, -88., 2., PB, 2.05, 'z', p=.4, s=.3); moldura(41., -82.05, 2., PB, 2.05, p=.4, s=.28); tocha(39.6, PB + 1.95, -87.05, np.pi, r=6.5); tocha(43.4, PB + 1.95, -88.95, 0, r=6.5); prop('caixa', 44.3, -87.6, .2, 1.4, y=PB + 2.4); prop('barril', 37.2, -88.5, 0, .9, y=PB + 2.4)
    degXf(-96, -94, 46, 52, rPat, 11); balaustre((52.1, -94), (52.1, -84), PB + 3.); balaustre((46.4, -93.95), (46.5, -93.95), PB) if False else None
    for x0, z0, x1, z1, y in ((45., -92.6, 52.2, -90.4, -2.2), (45., -87.2, 52.2, -86.0, -1.9), (46., -96., 50.4, -84., -1.6)): # varais com pano
        c_ = np.hypot(x1 - x0, z1 - z0); caixa((-.015, -.015, -c_ / 2), (.015, .015, c_ / 2), 'corda', 9, M=ry(np.arctan2(x1 - x0, z1 - z0)), t=((x0 + x1) / 2, y - .06, (z0 + z1) / 2), col=False)
        for t in (.22, .48, .74): p = np.array([x0, y, z0]) * (1 - t) + np.array([x1, y - .12, z1]) * t; carta(p, q.uniform(1., 1.5), q.uniform(1.1, 1.7), np.arctan2(-(z1 - z0), x1 - x0), str(q.choice(['pano', 'linho'])), nx=2, ny=2)
    torno([(.95, 0), (.95, .75), (.75, .8), (.75, .2), (0, .2)], 11, 48.6, PB, -88.4, 'arenito_m'); [pau((48.6 + s * .9, PB + .7, -88.4), (48.6 + s * .8, PB + 2.3, -88.4), .06) for s in (-1, 1)]; pau((47.7, PB + 2.3, -88.4), (49.5, PB + 2.3, -88.4), .07); luz(48.6, PB + 1.6, -87.4, MAR, 5, .8)
    for x, z, a, y in ((48., -95.95, 0, PB + 5.2), (54.95, -92., -np.pi / 2, PB + 5.3), (45.05, -93.6, np.pi / 2, PB + 3.9), (50., -84.05, np.pi, PB + 4.2)): janela_c(x, y, z, a, True)
    porta_c(49., -84.05, np.pi); poste(46.4, -85.2); prop('barris', 50.9, -85., .6, .62, y=PB + 2.4); prop('caixa2', 45.8, -91., .2, 1.2, y=PB + 2.4); prop('jarro', 54.4, -95.2, 0, 1., y=-1.) if False else None
    moldura(55.05, -87., 2., PB + 3., 1.9, 'z', p=.4, s=.28, L='tabua2'); tocha(54.95, PB + 5., -89.4, -np.pi / 2, r=7); caixa((54.5, PB + 5.55, -88.7), (55.5, PB + 7.05, -85.3), 'tabua2', 1.3); caixa((54.4, PB + 7., -88.8), (55.5, PB + 7.15, -85.2), 'tabua', 1.3) # caixa do sino: fecha o vão em cima da porta
    yo = PB + 3.; caixa((58.2, yo, -90.6), (62.2, yo + .85, -89.6), 'tabua', 1.3); objeto('castical', (60.8, yo + .85, -90.1), e=.55); CHAMA.append(dict(t='vela', p=[60.8, yo + 1.35, -90.1], s=.08)); luz(60.6, yo + 1.9, -89., FOGO, 8, 1.7, 1); tocha(68.95, yo + 1.9, -89.6, -np.pi / 2, r=7.5); luz(67., yo + 1.7, -85.2, (.5, .75, .95), 4.5, .45)
    for x, z, e in ((58.6, -86.2, .9), (61.6, -86.4, 1.35), (64.4, -89.8, 1.7), (66.9, -90.1, .7), (59.4, -90.2, .001)): e > .01 and sino(x, yo, z, e, .3)
    for x, z in ((63., -86.),): entulho(x, z, yo, 5, .5, ('seixos', 'cascalho'))
    carta((67., PB + 5.6, -83.5), 2., 1.72, 0, 'grade', col=True); moldura(67., -82.95, 2., PB + 3.9, 1.1, p=.3, s=.28)
    # ================ largo: arcada ao sul
    for x in (20.6, 25., 29.4, 33.8, 38.2): coluna(x, -66.8, PB, PB + 3.7, .34)
    for a, b in zip((18.1, 20.6, 25., 29.4, 33.8, 38.2), (20.6, 25., 29.4, 33.8, 38.2, 39.9)): arco((a, -66.8), (b, -66.8), PB + 2.75, .85, .55, .6)
    caixa((18, PB + 3.9, -67.1), (40, PB + 4.2, -64), 'arenito', 1.6, faces='yzY', col=False); o = [[17.9, PB + 4.2, -67.3], [40.1, PB + 4.2, -67.3], [40.1, PB + 5.3, -64.], [17.9, PB + 5.3, -64.]]; quads([o[::-1]], [[[0, 1.6], [11, 1.6], [11, 0], [0, 0]][::-1]], 'telha', col=False); luz(27., PB + 2.9, -65.4, LAMP, 7, .9, 1); luz(35.6, PB + 2.9, -65.4, LAMP, 7, .9, 1); [(objeto('lampiao', (x, PB + 2.7, -65.4), e=.9), CHAMA.append(dict(t='brasa', p=[x, PB + 2.92, -65.4], s=.15))) for x in (27., 35.6)]
    # ================ paço: galeria dos músicos sobre a mesa
    moldura(83.95, -105., 2., PC, 2., 'z', p=.4, s=.3); degZ(81, 83, -106, -113, rBan, 15); tocha(81.05, PC + 2.1, -105.2, np.pi / 2, r=6.5); tocha(81.05, PC + 5.7, -114., np.pi / 2, r=6.5); moldura(84.05, -114., 2., PC + 3.6, 1.7, 'z', p=.4, s=.28)
    caixa((84, PC + 3.3, -126), (87, PC + 3.6, -109), 'tabua2', 1.4); caixa((84, PC + 3.58, -126), (87, PC + 3.612, -109), 'tabua', 1.4, faces='Y', col=False); balaustre((86.9, -126), (86.9, -110.2), PC + 3.6, .8, 'tabua2')
    for z in (-125.4, -121.2, -116.2, -111.2): torno([(.26, 0), (.26, .3), (.15, .45), (.13, 2.9), (.24, 3.3)], 8, 86.7, PC, z, 'tabua2')
    _tri = None
    for z in (-124.6, -119.6, -117.4, -111.4): prop('banco', 85.2, z, q.uniform(0, 3), 1., y=PC + 5.9)
    cand(84.6, -121.6, PC + 3.6, 1.0); cand(84.6, -111., PC + 3.6, 1.0)
