# OS ESCONDERIJOS DO PEDREIRO: oito salas atrás de paredes, e a oficina onde Gaspar se emparedou. Não roda sozinho: mundo.py executa em etapas.
#   's_celas': vãos nas paredes que já existiam   's_seg': as salas (camada 'seg')   's_coisas': tampas, marcas, móveis, luz   's_agua': a água do poço do bairro
# TAMPA = o pedaço de parede que some (grupo 'tampa', um bloco por porta, com a MESMA luz da parede em volta: fechada, não se nota). O jogo abre em codigo/segredos.js.
ESCS = dict(atrio=(8, 3.9, -66, 13, 7.0, -61), cisterna=(-4, -8.1, -105, 2, -5.0, -99), sinos=(60, -3.1, -96, 66, 0., -91), mina=(118, -22.1, -42, 124, -19., -37), hospital=(-24, -8.1, -59, -18, -5., -53), bairro=(43, -15.1, -122, 52, -3.0, -114), adega=(84, .2, -104, 93, 4.0, -98), trono=(102, -1.3, -124, 110, 2.0, -117), gaspar=(-28.1, -7.4, -22.4, -1.2, 5.2, .1)) # x0 y0 z0 x1 y1 z1 (iguais em codigo/lugar7.js)
GX_, GZ_, GR, GY0 = -10., -13.5, 8.6, -7.3                                # centro, raio e chão da oficina de Gaspar
gE1 = lambda x, z: 1.9 - 5.4 * lim((-3. - z) / 9.)                       # escada para o norte
gE2 = lambda x, z: -3.5 + (GY0 + 3.5) * lim((x + 25.) / 6.)              # escada para leste
VAOS = [('atrio', 'base', 7, (-64, -63), 1, 0, 4., 2.2), ('cisterna', 'base', 2, (-102, -101), -1, 0, -8., 2.2), ('sinos', 'base', (62, 63), -91, 0, -1, -3., 2.2), ('mina', 'base', 117, (-40, -39), 1, 0, -22., 2.2), ('hospital', 'laz', -18, (-57, -56), -1, 0, -8., 2.0), ('bairro', 'base', (45, 46), -114, 0, -1, -15., 2.4), ('gaspar', 'base', -25, (-3, -2), -1, 0, 1.9, 2.3)] # nome, camada, i, j, lado, chão, altura
if ETAPA == 's_celas':
    for nm, cm, i_, j_, di, dj, y0, h in VAOS:
        for i in (i_ if isinstance(i_, tuple) else (i_,)):
            for j in (j_ if isinstance(j_, tuple) else (j_,)): ABRE[cm, i, j, di, dj] = ABRE['seg', i + di, j + dj, -di, -dj] = (y0, y0 + h)
    for i in (86, 87):
        for j in (-100, -99): SEMCHAO.add(('base', i, j))
elif ETAPA == 's_seg':
    pe = dict(mt='teto', base='parede_m')
    sala(8, -66, 13, -61, 4., 6.6, 'tabua', 'reboco', 'tabua', 'lambri')
    sala(-4, -105, 2, -99, -8., lambda x, z: -5.2 - .5 * (abs(z + 102) / 3) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    sala(60, -96, 66, -91, -3., -.3, 'tabua', 'lasca', 'tabua')
    sala(118, -42, 124, -37, -22., lambda x, z: -19.3 - .5 * (abs(z + 39.5) / 2.5) ** 2.2, 'salchao', 'salparede', 'salparede')
    sala(-24, -59, -18, -53, -8., -5.3, 'lazchao', 'reboco', 'tabua', 'lazverde')
    sala(45, -117, 47, -114, -15., -3.4, 'mosaico', 'coral', 'teto'); sala(43, -122, 52, -117, -6.2, -3.4, 'laje', 'parede', 'teto', 'parede_m')
    sala(84, -104, 93, -98, .3, 3.5, 'laje', 'parede', 'tabua', 'parede_m'); sala(86, -100, 88, -98, .3, 3.98, 'laje', 'parede', None, 'parede_m')
    sala(102, -124, 110, -117, -1.2, 1.9, 'tabua', 'damasco', 'tabua', 'lambri')
    ab = lambda f, h, c, m, e='z': (lambda x, z: f(x, z) + h - 1.0 * (abs((x if e == 'x' else z) - c) / m) ** 2.2)
    sala(-28, -3, -25, 0, 1.9, 4.8, 'laje', 'parede', 'teto', 'parede_m'); sala(-28, -12, -25, -3, gE1, ab(gE1, 3.2, -26.5, 1.5, 'x'), 'laje', 'parede', 'teto', 'parede_m'); sala(-28, -15, -25, -12, -3.5, -.4, 'laje', 'parede', 'teto', 'parede_m'); sala(-25, -15, -18, -12, gE2, ab(gE2, 3.2, -13.5, 1.5), 'laje', 'parede', 'teto', 'parede_m')
    for j in (-15, -14, -13): FURO.add((-19, j, 1, 0))
elif ETAPA == 's_coisas':
    q = np.random.default_rng(1807); _tri = None; PISO(0, 20); H2 = 'tabua2'; VEL = (1., .62, .28); TAMPAS = {}; at = lambda *a: np.array(a, float)
    # ---------------------------------------------------------------- tampas: os mesmos quadrados que a parede teria ali
    def tampa(nm, i_, j_, di, dj, y0, h, L):
        cel = [(i, j) for i in (i_ if isinstance(i_, tuple) else (i_,)) for j in (j_ if isinstance(j_, tuple) else (j_,))]; pts = []
        for i, j in cel:
            x0, x1, z0, z1 = i, i + 1, j, j + 1; a, b = {(0, -1): ((x0, z0), (x1, z0)), (0, 1): ((x1, z1), (x0, z1)), (-1, 0): ((x0, z1), (x0, z0)), (1, 0): ((x1, z0), (x1, z1))}[di, dj]; u0, u1 = (a[0], b[0]) if di == 0 else (a[1], b[1]); ys = [y0] + [y for y in (y0 + 1., y0 + 2.) if y < y0 + h - .05] + [y0 + h]
            for ya, yb in zip(ys[:-1], ys[1:]):
                l = L((ya + yb) / 2 - y0) if callable(L) else L; k = y0 if l.endswith('_m') else 0; quads([[[a[0], ya, a[1]], [b[0], ya, b[1]], [b[0], yb, b[1]], [a[0], yb, a[1]]]], [[[u0 / 2, -(ya - k) / 2], [u1 / 2, -(ya - k) / 2], [u1 / 2, -(yb - k) / 2], [u0 / 2, -(yb - k) / 2]]], l, g='tampa')
            pts += [a, b]
        p = np.array(pts, float); c = (p.min(0) + p.max(0)) / 2; TAMPAS[nm] = dict(p=[float(c[0]), y0, float(c[1])], n=[-di, -dj], w=float(len(cel)), h=h); return c
    def marca(c, y, n, e=.15, g='tampa', luz_=1.7, s=0.): # a marca de Gaspar, a giz: um telhado e o fio de prumo caindo do meio dele
        n = at(n[0], 0, n[1]); t = np.cross([0, 1, 0], n); o = at(c[0], y, c[1]) + n * .014 + t * s; r = np.random.default_rng(int(abs(c[0] * 7 + c[1])))
        def tr(a, b, w=.020):
            a, b = [o + t * p[0] * e / .15 + at(0, p[1] * e / .15, 0) for p in (a, b)]; d = b - a; d /= np.linalg.norm(d); l = np.cross(n, d) * w * e / .15; Q = [a - l, b - l * r.uniform(.6, 1.1), b + l * r.uniform(.6, 1.1), a + l]; nn = np.cross(Q[1] - Q[0], Q[2] - Q[0]); quads([Q if nn @ n > 0 else Q[::-1]], [[[0, 0], [.3, 0], [.3, .05], [0, .05]]], 'linho', col=False, g=g, luz=luz_)
        tr((-.15, 0), (0, .13)); tr((0, .13), (.15, -.005)); tr((0, .12), (.004, -.16), .012); tr((-.03, -.19), (.035, -.19), .034)
    for nm, cm, i_, j_, di, dj, y0, h in VAOS:
        L = PELE.get((cm, i_[0] if isinstance(i_, tuple) else i_, j_[0] if isinstance(j_, tuple) else j_, di, dj), lambda y: 'parede'); c = tampa(nm, i_, j_, di, dj, y0, h, L); nn = (-di, -dj)
        if nm != 'gaspar': marca(c, y0 + (1.35 if nm != 'mina' else 1.5), nn, .13, s=.0) if nm != 'mina' else None
    # ---------------------------------------------------------------- 1 ÁTRIO: seis camas de criança, feitas. Alguém veio buscar estes
    X0, Y0, Z0 = 8., 4., -66.
    def caminha(x, z, a, y, L='pano', e=.72): M = ry(a); [caixa(p, b, l, 1.2, M=M, t=(x, y, z), uv=1.2, col=c) for p, b, l, c in (((-.40 * e, .16, -.95 * e), (.40 * e, .26, .95 * e), 'tabua', True), ((-.38 * e, .26, -.90 * e), (.38 * e, .37, .90 * e), 'lencol', False), ((-.39 * e, .355, -.35 * e), (.39 * e, .395, .91 * e), L, False), ((-.26 * e, .37, -.86 * e), (.26 * e, .47, -.52 * e), 'linho', False), ((-.42 * e, 0, -1.0 * e), (.42 * e, .62, -.94 * e), 'tabua2', True))]
    for k in range(5): caminha(12.3, Z0 + .55 + k * .98, -np.pi / 2, 4., ('pano', 'veludo', 'azul', 'pano', 'linho')[k])
    caminha(10.6, Z0 + .5, 0. + np.pi / 2, 4., 'azul', .52); mesa_(9.2, -62.0, 10.6, -61.3, 4., .5, 'tabua'); vela2(9.5, 4.5, -61.6); luz(9.6, 5.1, -61.9, VEL, 6.5, 1.5, 1); luz(12., 5.6, -64., VEL, 5, .5); parede_(8.03, 5.5, -62.0, np.pi / 2, 1.1, .8, 'desenhos'); parede_(10.4, 5.45, -65.97, 0., 1.2, .8, 'desenhos')
    for k in range(6): objeto('jarro', (9.6 + k * .16, 4.5, -61.5 + .05 * (k % 2)), ry(k), .16, col=False)
    # ---------------------------------------------------------------- 2 CISTERNA: o poceiro e a família do bairro de cima; a água entrou por baixo
    for k, (x, z) in enumerate(((-3.4, -104.4), (-2.7, -104.5), (-3.4, -103.6))): tonel(at(x, -8, z), ry(k * 1.1), .30, .86)
    mesa_(-2.6, -100.5, -.8, -99.7, -8, .74); cadeira(-1.7, -101.1, 0., -8); cadeira(-.5, -100.1, -np.pi / 2, -8); vela2(-1.2, -7.26, -100.1); luz(-1.4, -6.6, -100.4, VEL, 6.5, 1.5, 1); esqueleto(-3.1, -101.4, -8., np.pi / 2); corda_((1.2, -5.3, -104.4), (1.2, -7.0, -104.4), .0); objeto('balde', (1.2, -7.25, -104.4), col=False); luz(.6, -6.2, -103.6, MAR, 4, .5)
    # ---------------------------------------------------------------- 3 OFICINA DOS MOLDES: a fundidora escondeu um sino para ele não ter de tocar. Fora, a família: avó, mãe e filha
    SIN = [(59.75, -1.15, -89.7, 1.0), (60.85, -.95, -89.7, .68), (61.75, -.85, -89.7, .44)]
    pau((59.0, -.38, -89.7), (62.4, -.38, -89.7), .06, 'tabua2', 5, col=False)
    for x, y, z, e in SIN: torno([(.0, .02), (.30 * e, .0), (.44 * e, -.10 * e), (.46 * e, -.36 * e), (.52 * e, -.60 * e), (.66 * e, -.80 * e), (.63 * e, -.84 * e), (.50 * e, -.70 * e)][::-1], 12, x, y, z, 'bronze', luz=1.25); pau((x, y - .02, z), (x, -.38, z), .02, 'corda', 4, col=False); torno([(.0, -.62 * e), (.07 * e, -.70 * e), (.08 * e, -.80 * e), (0, -.88 * e)][::-1], 6, x, y, z, 'ferrugem', col=False)
    torno([(.0, .9), (.36, .88), (.52, .74), (.56, .44), (.66, .18), (.82, 0)][::-1], 14, 63.6, -3., -94.4, 'ouro', luz=1.3); caixa((62.6, -3, -95.4), (64.6, -2.94, -93.4), 'pano', 1.2, col=False); luz(63.2, -1.2, -93.2, VEL, 6.5, 1.6, 1); velas_(61.4, -95.2, -3., 5, .3, .5, 3.); mesa_(64.9, -92.6, 65.8, -91.3, -3., .78); parede_(65.97, -1.4, -94.2, -np.pi / 2, 1.3, .9, 'riscos')
    # ---------------------------------------------------------------- 4 MINA: o turno que não voltou para cima. Duas lanternas do lado de fora (são do jogo: apagam)
    for k in range(4): caixa((118.6 + k * 1.25, -22, -41.8), (119.5 + k * 1.25, -21.86, -40.1), 'pano', 1.2, col=False)
    molho(123.3, -37.8, -22., 1.0, 5, .5, GELO, 6.5, 1.1); molho(118.7, -41.4, -22., .6, 4, .35, GELO, 4., .5); objeto('bau', (121., -22, -37.7), ry(np.pi), 1., col=True) if False else None
    for k, (y, z) in enumerate(((-20.7, -40.9), (-20.3, -40.2), (-20.8, -39.4), (-20.4, -38.6))): parede_(123.97, y, z, -np.pi / 2, .5, .5, 'riscos')
    # ---------------------------------------------------------------- 5 HOSPITAL: uma linha de sal do lado de fora; dentro, o quarto que a enfermeira não contou a ninguém
    caixa((-17.98, -8, -57.05), (-16.9, -7.982, -54.95), 'sal', 1.2, luz=1.35, col=False); cama(-23.0, -57.6, np.pi / 2, 0, -8.); cama(-23.0, -55.8, np.pi / 2, 0, -8.); berco(-20.4, -58.2, .2, -8.); lamp_(-20.6, -55.6, -6.2, 6.5, 1.4); parede_(-23.97, -6.4, -56.7, np.pi / 2, 1.7, 1.7, 'solpint', luz=1.35); mesa_(-19.4, -53.9, -18.3, -53.2, -8, .74); vela2(-18.7, -7.26, -53.5)
    # ---------------------------------------------------------------- 6 BAIRRO: poço alagado que sobe até uma sala seca. Do outro lado de uma segunda parede ainda há alguém
    [caixa((45.0, y - .36, -117.), (47.0, y, z), 'arenito_m', 1.2) for y, z in ((-7.20, -115.9), (-6.87, -116.27), (-6.53, -116.64))] # degraus para sair da água
    for k in range(5): pau((45.35, -14.2 + k * 1.15, -116.93), (46.65, -14.2 + k * 1.15, -116.93), .035, 'ferrugem', 4, col=False)
    fungo(45.2, -14.9, -116.6, 4, 5.); velas_(50.9, -121.3, -6.2, 6, .35, .7, 3.6); luz(48.6, -4.4, -119.4, VEL, 7.5, 1.6, 1); caixa((49.6, -6.2, -119.3), (51.7, -5.72, -118.0), 'tabua', 1.2); caixa((49.7, -5.72, -119.2), (51.6, -5.66, -118.1), 'pano', 1.2, col=False)
    caixa((47.2, -6.2, -121.98), (49.6, -3.9, -121.80), 'tijsal', 1.2); caixa((48.15, -4.98, -121.82), (48.65, -4.86, -121.785), 'veludo', 1.2, luz=.1, col=False); moldura(48.4, -121.9, 2.4, -6.2, 2.0, p=.3, s=.22) # a parede que não abre, com uma fresta
    for k in range(3): objeto('anfora', (44. + k * .5, -6.2, -121.2 + .2 * k), ry(k), .8)
    # ---------------------------------------------------------------- 7 ADEGA: embaixo do tapete da cozinha
    for k in range(4): x = 88.0 + k * 1.15; M = rx(np.pi / 2); tonel(at(x, .95, -103.2), M, .50, 1.3); caixa((x - .5, .3, -103.9), (x + .5, .48, -102.6), 'tabua2', 1.2, col=False)
    for s in (-.24, .24): pau((86.35, .3, -98.75 + s), (86.12, 3.95, -98.75 + s), .035, 'tabua', 4, col=False)
    for k in range(9): pau((86.34 - k * .025, .6 + k * .38, -99.02), (86.34 - k * .025, .6 + k * .38, -98.48), .024, 'tabua', 4, col=False)
    mesa_(88.4, -100.2, 91.2, -99.2, .3, .74); [cadeira(x, z, a, .3) for x, z, a in ((89.1, -98.8, np.pi), (90.5, -98.8, np.pi), (89.1, -100.7, 0.), (87.9, -99.7, np.pi / 2))]; vela2(89.8, 1.04, -99.7); luz(89.8, 1.9, -99.8, VEL, 7.5, 1.7, 1); luz(86.9, 1.9, -99.4, VEL, 4.5, .5); [objeto('vaso', (88.8 + k * .5, 1.04, -99.5 - .2 * (k % 2)), ry(k), .22, col=False) for k in range(5)]
    # ---------------------------------------------------------------- 8 TRONO: o esconderijo que o rei mandou fazer para dois. A caixa do trono desce até aqui
    X_, Z_ = 106., -121.6; caixa((104.7, -1.2, -123.2), (107.3, -1.17, -120.9), 'ouro', 1.2, col=False); caixa((105.2, -1.2, -122.6), (106.8, -.65, -121.5), 'ouro', 1.2); caixa((105.1, -1.2, -122.9), (106.9, 1.6, -122.6), 'ouro', 1.2); caixa((105.35, -.6, -122.61), (106.65, 1.2, -122.58), 'tapete', 1.2, col=False); [caixa((x, -1.2, -122.6), (x + .2, -.2, -121.55), 'ouro', 1.2) for x in (105., 106.8)]; caixa((104.8, 1.80, -123.2), (107.2, 1.88, -120.9), 'ouro', 1.2, col=False); [pau((x, -1.2, z), (x, 1.85, z), .03, 'corrente' if False else 'ferrugem', 5, col=False) for x in (104.8, 107.2) for z in (-123.1, -121.0)]; cama(103.2, -118.4, 0., 0, -1.2); caminha(105.0, -117.9, 0., -1.2, 'azul', .72); mesa_(108.4, -119.2, 109.7, -117.6, -1.2, .76, 'lambri'); cand(109.2, -118.4, -.44, 1.2); luz(106., .9, -119.8, VEL, 7.5, 1.5, 1); tapete(103.6, -121., 108.4, -119., -1.188, 'x'); quadro(109.95, .5, -121., -np.pi / 2, 'ret_iris', 1.2)
    marca((106. + 0, -125.96), 5.9, (0, 1), .16, g='mundo', s=1.55)
    # ---------------------------------------------------------------- 9 A PORTA DOS CINCO TIJOLOS e a oficina de Gaspar
    c = TAMPAS['gaspar']['p']; marca((c[0], c[2]), 3.55, (1, 0), .24, luz_=1.4)
    for k in range(5): a = (k - 2) * .40; z = c[2] + a; y = 2.98 - .10 * abs(k - 2); quads([[[c[0] + .010, y - .085, z + .15], [c[0] + .010, y - .085, z - .15], [c[0] + .010, y + .085, z - .15], [c[0] + .010, y + .085, z + .15]]], [[[0, .1], [.15, .1], [.15, 0], [0, 0]]], 'veludo', col=False, g='tampa', luz=.05)
    moldura(-24.98, -2., 2., 1.9, 2.05, 'z', p=.24, s=.28, L='parede', arq=False)
    degZ(-28, -25, -3., -12., gE1, 13); degXf(-15, -12, -25., -19., gE2, 9); tocha(-27.96, 3.7, -1.5, np.pi / 2, r=6.5, i=1.3); tocha(-27.96, -1.2, -13.5, np.pi / 2, r=6.5, i=1.4); tocha(-25.04, .6, -7.5, -np.pi / 2, r=6., i=1.1)
    P2 = 2 * np.pi; ab_ = np.arcsin(1.5 / GR); a0 = -np.pi / 2 + ab_; a1 = 3 * np.pi / 2 - ab_
    for i in range(-20, 0):
        for j in range(-23, -4):
            r_ = np.hypot(i + .5 - GX_, j + .5 - GZ_)
            if r_ < GR + .75 and i >= -19: quads([[[i, GY0, j + 1], [i + 1, GY0, j + 1], [i + 1, GY0, j], [i, GY0, j]]], [[[i / 2, (j + 1) / 2], [(i + 1) / 2, (j + 1) / 2], [(i + 1) / 2, j / 2], [i / 2, j / 2]]], 'selo' if r_ < 0 else 'leque' if r_ < 3.4 else 'laje')
    alt = lambda y0, y1: [(GR, y) for y in np.linspace(y0, y1, max(2, int(round((y1 - y0) / 1.05)) + 1))]
    torno(alt(GY0, GY0 + 2.), 44, GX_, 0, GZ_, 'parede_m', a0, a1, dentro=True); torno(alt(GY0 + 2., GY0 + 5.), 44, GX_, 0, GZ_, 'parede', a0, a1, dentro=True); torno(alt(GY0 + 2.9, GY0 + 5.), 4, GX_, 0, GZ_, 'parede', a1, a0 + P2, dentro=True)
    torno([(GR, GY0 + 5.), (GR - .9, GY0 + 6.2), (GR - 2.8, GY0 + 7.1), (GR - 5.4, GY0 + 7.6), (1.1, GY0 + 7.75)], 30, GX_, 0, GZ_, 'teto', dentro=True); torno([(1.1, GY0 + 7.75), (1.05, GY0 + 7.95), (0, GY0 + 7.96)], 12, GX_, 0, GZ_, 'arenito_m', dentro=True, col=False); torno([(GR - .02, GY0 + 4.86), (GR - .26, GY0 + 4.92), (GR - .26, GY0 + 5.10), (GR - .02, GY0 + 5.16)], 44, GX_, 0, GZ_, 'arenito', dentro=True, col=False)
    moldura(-18.6, -13.5, 3., GY0, 2.2, 'z', p=.7, s=.4)
    # as oito portas que ele fez de amostra, cada uma tapada, e no vão a primeira fiada torta
    PTA = [-np.pi / 2 + .72 + k * (P2 - 1.44) / 7 for k in range(8)]
    for k, a in enumerate(PTA):
        M = ry(a + np.pi); t = (GX_ + (GR - .10) * np.sin(a), GY0, GZ_ + (GR - .10) * np.cos(a)); [caixa((min(e * .62, e * .86), 0, -.12), (max(e * .62, e * .86), 2.15, .14), 'arenito_m', 1.2, M=M, t=t, col=False) for e in (-1, 1)]; caixa((-.98, 2.15, -.14), (.98, 2.45, .18), 'arenito', 1.2, M=M, t=t, col=False); caixa((-.62, 0, -.02), (.62, 2.15, .05), 'tijsal' if k % 2 else 'parede', 1.2, M=M, t=t, uv=1.1, col=False); caixa((-.30, 1.62, .05), (.30, 1.86, .075), 'placa', 1.2, M=M, t=t, uv=.6, col=False)
        if k % 2 == 0: b = a + (P2 - 1.44) / 14; tocha(GX_ + (GR - .05) * np.sin(b), GY0 + 2.35, GZ_ + (GR - .05) * np.cos(b), b + np.pi, r=8.5, i=1.6)
    # andaime dos dois lados, a pedra-chave pendurada no meio de tudo, tijolos e gamelas de massa
    def andaime(a_, da, y1, y2):
        for r_ in (GR - .35, GR - 1.45):
            for a in (a_ - da, a_, a_ + da): pau((GX_ + r_ * np.sin(a), GY0, GZ_ + r_ * np.cos(a)), (GX_ + r_ * np.sin(a), GY0 + y2 + .9, GZ_ + r_ * np.cos(a)), .055, 'tabua2', 5, col=r_ < GR - 1.)
        for y in (y1, y2):
            for k in range(4): aa, bb = a_ - da * 1.08 + k * da * .54, a_ - da * 1.08 + (k + 1) * da * .54; r0, r1 = GR - 1.55, GR - .28; Q = [(GX_ + r * np.sin(a), GY0 + y, GZ_ + r * np.cos(a)) for r, a in ((r0, aa), (r0, bb), (r1, bb), (r1, aa))]; chapa(Q, 'tabua'); chapa([(x, y_ - .07, z) for x, y_, z in Q[::-1]], 'tabua2'); chapa([Q[0], (Q[0][0], Q[0][1] - .07, Q[0][2]), (Q[1][0], Q[1][1] - .07, Q[1][2]), Q[1]], 'tabua2')
    andaime(PTA[2] + .02, .34, 2.75, 4.6); andaime(PTA[6], .34, 2.75, 4.6)
    yk = GY0 + 4.7; Q = lambda y, r0, r1: [(GX_ + r0 * sx, y, GZ_ + r1 * sz) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; A_, B_ = Q(yk, .55, .5), Q(yk + 1.5, .95, .5)
    for k in range(4): m = (k + 1) % 4; chapa([A_[m], A_[k], B_[k], B_[m]], 'arenito_m')
    chapa(B_[::-1], 'arenito'); chapa(A_, 'arenito'); marca((GX_, GZ_ + .5), yk + .78, (0, 1), .34, g='mundo', luz_=1.8); marca((GX_, GZ_ - .5), yk + .78, (0, -1), .34, g='mundo', luz_=1.8)
    for sx in (-.8, .8): carta((GX_ + sx, GY0 + 7.6, GZ_), .16, GY0 + 7.6 - yk - 1.3, .4 * sx, 'corrente', 1, 3)
    def tijolos(x, z, y, n, a, L='tijsal'): M = ry(a); [caixa((-.13 + dx, k * .135, -.29 + dz), (.13 + dx, k * .135 + .125, .29 + dz), L, 1.2, M=M, t=(x, y, z), uv=1.1, col=False) for k in range(n) for dx, dz in (((-.15, 0), (.15, 0)) if k % 2 == 0 else ((0, 0),))]; caixa((-.30, 0, -.30), (.30, n * .135, .30), L, 2, M=M, t=(x, y, z), g='invisivel')
    for k, (a, r_, n) in enumerate(((.35, 7.6, 6), (.62, 7.5, 4), (2.35, 7.7, 7), (3.6, 7.6, 5), (-.55, 7.6, 5))): tijolos(GX_ + r_ * np.sin(a), GZ_ + r_ * np.cos(a), GY0, n, a + .3)
    for a in (.95, 3.1): x, z = GX_ + 7.6 * np.sin(a), GZ_ + 7.6 * np.cos(a); caixa((-.5, 0, -.32), (.5, .30, .32), 'tabua2', 1.2, M=ry(a), t=(x, GY0, z)); caixa((-.44, .28, -.26), (.44, .315, .26), 'reboco', 1.2, M=ry(a), t=(x, GY0, z), col=False)
    luz(GX_, GY0 + 5.6, GZ_, VEL, 11, .9); luz(GX_, GY0 + 3.2, GZ_ + 1.6, FRIO, 8, .35)
    for k in range(5): a = 1.0 + k * 1.27; r_ = 5.2; pau((GX_ + r_ * np.sin(a), GY0 + 7., GZ_ + r_ * np.cos(a)), (GX_ + r_ * np.sin(a), GY0 + 3.6 + .3 * (k % 2), GZ_ + r_ * np.cos(a)), .008, 'corda', 3, col=False); torno([(0, -.20), (.05, 0), (.03, .08), (0, .10)], 6, GX_ + r_ * np.sin(a), GY0 + 3.6 + .3 * (k % 2), GZ_ + r_ * np.cos(a), 'bronze', col=False)
    _tri = None
elif ETAPA == 's_agua': agua('poço', 45, -117, 47, -114, -6.3, .5)
