# A CIDADE BAIXA (segunda parte do mapa). Não roda sozinho: mundo.py executa este arquivo em duas etapas, usando as funções dele.
#   ETAPA 'celas': salas de alvenaria      ETAPA 'coisas': fachadas, telhados, luzes, móveis, gente e água
PB = -6.  # nível da rua
def rEsc(x, z=0): return 4. - 5. * lim((x - 2) / 8.) - 5. * lim((x - 13) / 8.) # dois lances, com patamar no meio
def rCis(x, z=0): return -8. + 2. * lim((x - 18) / 3.4)
def rVol(x, z=0): return 4. - 10. * lim((x - 1.5) / 16.)
CASAS_O = [(-122, -115, 1.6, 'reboco', 'azul'), (-115, -106, 3.4, 'parede', None), (-106, -96, 0.9, 'lasca', None), (-96, -88, 2.8, 'reboco', None), (-88, -84, 4.2, 'parede', None)]  # z0 z1 altura parede porta
CASAS_L = [(-122, -112, 3.0, 'parede', None), (-112, -97, 1.4, 'reboco', None), (-97, -90, 3.8, 'lasca', None), (-90, -84, 2.0, 'reboco', None)]
def casa_em(x, z):
    if z > -84: return (4.6, 'arenito') if x > 38 else (3.2, 'reboco') if x < 20 else (3.6, 'parede')
    for a, b, h, m, _ in (CASAS_O if x < 29 else CASAS_L):
        if a <= z <= b: return h, m
    return 3., 'parede'
if ETAPA == 'celas':
    for z in (-93, -92): FURO.add((35, z, 1, 0)); FURO.add((36, z, -1, 0)) # porta alta do sótão
    alt = lambda x, z: casa_em(x, z)[0]; par = lambda x, y, z: ('limo' if y < PB + .7 else casa_em(x, z)[1])
    sala(1, -111, 22, -108, rEsc, lambda x, z: rEsc(x) + 3.5 - 1.0 * (abs(z + 109.5) / 1.5) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    sala(22, -122, 36, -84, PB, alt, 'leque', par, None, None, aberto=True); sala(27, -120, 31, -87, PB - 1.6, alt, 'seixos', 'limo', None, None, aberto=True)
    sala(18, -84, 40, -64, PB, alt, 'leque', par, None, None, aberto=True)
    # cisterna: passeio em volta do tanque, ponte em cruz
    sala(18, -100, 22, -97, rCis, lambda x, z: rCis(x) + 3.2, 'laje', 'limo', 'teto', 'parede_m'); sala(2, -106, 18, -84, -8., lambda x, z: -1.3 - .5 * (abs(x - 10) / 8) ** 2, 'piso', 'arenito', 'teto', 'arenito_m'); sala(4, -104, 9, -96, -9.5, -1.5, 'mosaico', 'limo', 'teto'); sala(11, -104, 16, -96, -9.5, -1.5, 'mosaico', 'limo', 'teto'); sala(4, -94, 9, -86, -9.5, -1.5, 'mosaico', 'limo', 'teto'); sala(11, -94, 16, -86, -9.5, -1.5, 'mosaico', 'limo', 'teto')
    sala(-5, -92, 2, -88, -8., lambda x, z: -4.4 - 1. * (abs(z + 90) / 2) ** 2, 'xadrez', 'coral', 'teto', 'arenito_m')
    # casa dos livros, casa azul, forja
    sala(36, -104, 37, -102, PB, PB + 2.7, 'tabua', 'reboco', 'tabua'); sala(37, -108, 48, -98, PB, -1.8, 'tabua', 'reboco', 'tabua', 'tabua2')
    sala(21, -119, 22, -117, PB, PB + 2.6, 'tabua', 'reboco', 'tabua'); sala(15, -121, 21, -115, PB, PB + 3.4, 'tabua', 'reboco', 'tabua')
    sala(40, -82, 45, -77, PB, PB + 3.6, 'laje', 'lasca', 'tabua')
    # volta para a antecâmara e capela
    sala(0, -71, 18, -69, rVol, lambda x, z: rVol(x) + 3.4 - 1. * abs(z + 70) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    sala(40, -73, 43, -68, PB, PB + 4.6, 'xadrez', 'arenito', 'arenito', 'arenito_m'); CX, CZ_ = 56, -70.5
    sala(43, -83, 69, -58, PB, lambda x, z: 8.5 - 3.2 * (abs(z - CZ_) / 12.5) ** 2.2, 'piso', 'arenito', 'teto', 'arenito_m')
    for i in range(43, 69):
        for j in range(-83, -58): d = max(abs(i + .5 - CX), abs(j + .5 - CZ_)); CEL[i, j] = CEL[i, j][:2] + (('leque' if d < 8 else 'mosaico' if d < 9 else 'piso'),) + CEL[i, j][3:]
    for z in (-111, -110, -109): FURO.add((1, z, -1, 0))
    for z in (-71, -70): FURO.add((0, z, -1, 0)); FURO.add((-1, z, 1, 0))
else:
    q = np.random.default_rng(77); LAMP = (1., .60, .26); FORJA = (1., .42, .12)
    def degX(za, zb, xa, xb, f, n):
        for k in range(n): a, b = xa + (xb - xa) * k / n, xa + (xb - xa) * (k + 1) / n; caixa((a, max(f(a), f(b)) - .6, za), (b, max(f(a), f(b)) - .02, zb), 'laje', 1.5, faces='XxY', col=False)
    degX(-111, -108, 2, 10, rEsc, 20); degX(-111, -108, 13, 21, rEsc, 20); degX(-71, -69, 1.5, 17.5, rVol, 40); degX(-100, -97, 18, 21.4, rCis, 8)
    # torre da escada, vista da varanda
    caixa((1, 3.5, -113.2), (1.6, 9.4, -111), 'arenito', 1.2); caixa((1, 3.5, -108), (1.6, 9.4, -105.8), 'arenito', 1.2); caixa((1.05, 6.05, -111), (1.5, 9.4, -108), 'arenito', 1.2); caixa((.7, 9.4, -113.4), (2.2, 9.9, -105.8), 'arenito', 1.4); moldura(1.2, -109.5, 2.5, 4., 1.9, 'z', p=.7, s=.35); tocha(1.55 - .6, 6.2, -107.4, -np.pi / 2, r=7)
    for x in (6., 14.6, 18.6): tocha(x, rEsc(x) + 2.0, -110.95, 0, r=7)
    def porta_c(x, z, a, larg=1.5, alt=2.35, L='porta', luz_=False): # porta de casa com batente e degrau; a = para onde olha
        M = ry(a); w = larg / 2
        for e in (-1, 1): caixa((min(e * w, e * (w + .16)), 0, -.05), (max(e * w, e * (w + .16)), alt + .12, .16), 'arenito', 1.4, M=M, t=(x, PB, z))
        caixa((-w - .16, alt, -.05), (w + .16, alt + .22, .20), 'arenito', 1.4, M=M, t=(x, PB, z)); f = lambda p: M @ np.array(p) + [x, PB, z]; Q = [f([-w, 0, .04]), f([w, 0, .04]), f([w, alt, .04]), f([-w, alt, .04])]; quads([Q], [[[0, 1], [1, 1], [1, 0], [0, 0]]] if L == 'porta' else [[[0, 1], [.75, 1], [.75, 0], [0, 0]]], L); caixa((-w - .1, 0, 0), (w + .1, .10, .5), 'laje', 1.4, M=M, t=(x, PB, z), col=False)
    def janela_c(x, y, z, a, acesa, w=.95, h=1.25):
        M = ry(a); f = lambda p: M @ np.array(p) + [x, y, z]; quads([[f([-w / 2, -h / 2, .05]), f([w / 2, -h / 2, .05]), f([w / 2, h / 2, .05]), f([-w / 2, h / 2, .05])]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'janela', col=False, luz=1.6 if acesa else 1.); caixa((-w / 2 - .06, -h / 2 - .12, 0), (w / 2 + .06, -h / 2, .20), 'arenito', 1.4, M=M, t=(x, y, z), col=False)
        if acesa: p = f([0, .06, .06]); CHAMA.append(dict(t='janela', p=p, s=.62)); p = f([0, -.2, .9]); luz(*p, LAMP, 4.6, .55)
    def lado_rua(L, x, s): # s = +1 fachada olha para leste
        a = s * np.pi / 2
        for i, (z0, z1, h, m, pt) in enumerate(L):
            zm = (z0 + z1) / 2; n = max(1, int((z1 - z0) / 3.0)); b = x + s * .75; e = x - s * 4.
            # telhado: água para a rua com beiral, empena e cumeeira
            for xa, ya, xb, yb in ((b, h - .15, x - s * 2.2, h + 2.3), (x - s * 2.2, h + 2.3, e - s * .5, h - .1)):
                nz_ = max(1, int((z1 - z0) / 1.6)); zs = np.linspace(z0 - .12, z1 + .12, nz_ + 1); Q = []; U = []
                for k in range(nz_):
                    o = [[xa, ya, zs[k]], [xa, ya, zs[k + 1]], [xb, yb, zs[k + 1]], [xb, yb, zs[k]]]; uv = [[zs[k] / 2, 1.6], [zs[k + 1] / 2, 1.6], [zs[k + 1] / 2, 0], [zs[k] / 2, 0]]; nn = np.cross(np.subtract(o[1], o[0]), np.subtract(o[2], o[0])); o, uv = (o, uv) if nn[1] > 0 else (o[::-1], uv[::-1]); Q += [o, o[::-1]]; U += [uv, uv[::-1]]
                quads(Q, U, 'telha', col=False)
            for z in (z0, z1): quads([[[x, h - .3, z], [e, h - .3, z], [x - s * 2.2, h + 2.3, z], [x - s * 2.2, h + 2.3, z]]] + [[[x - s * 2.2, h + 2.3, z], [x - s * 2.2, h + 2.3, z], [e, h - .3, z], [x, h - .3, z]]], [[[0, 1.4], [2, 1.4], [1.1, 0], [1.1, 0]], [[1.1, 0], [1.1, 0], [2, 1.4], [0, 1.4]]], m, col=False)
            for k in range(int((z1 - z0) / 1.2)): zz = z0 + .6 + k * 1.2; caixa((min(x, b), h - .42, zz - .07), (max(x, b), h - .28, zz + .07), 'tabua2', 1.5, col=False)
            caixa((min(x - s * 2.6, x - s * 3.3), h + 1., zm - .4), (max(x - s * 2.6, x - s * 3.3), h + 3.4, zm + .4), 'lasca', 1.5, col=False)
            # travejamento de madeira nas casas rebocadas
            if m == 'reboco':
                for yy in (PB + 2.95, h - .7): caixa((min(x, x + s * .09), yy, z0 + .05), (max(x, x + s * .09), yy + .2, z1 - .05), 'tabua2', 1.5, col=False)
                for zz in np.arange(z0 + .1, z1, 1.9): caixa((min(x, x + s * .08), PB + 2.95, zz - .08), (max(x, x + s * .08), h - .5, zz + .08), 'tabua2', 1.5, col=False)
            else: caixa((min(x, x + s * .12), PB + 3.0, z0 + .05), (max(x, x + s * .12), PB + 3.22, z1 - .05), 'arenito', 1.6, col=False)
            abre = [(-111, -108), (-100, -97)] if s > 0 else [(-104, -102), (-89, -87)]
            for k in range(n):
                zz = z0 + (k + .5) * (z1 - z0) / n
                for y in np.arange(PB + 4.1, h - .9, 2.4): g_j = q.random() < .42; (s < 0 and -93.5 < zz < -90.5 and y > 0) or janela_c(x, y, zz, a, g_j)
                if any(u - 1.4 < zz < v + 1.4 for u, v in abre) or (s > 0 and z0 == -122): continue
                if k % 2 == 0: porta_c(x, zz, a)
                else: janela_c(x, PB + 1.7, zz, a, q.random() < .5)
    lado_rua(CASAS_O, 22, 1); lado_rua(CASAS_L, 36, -1)
    # costas das casas do lado da varanda: quem olha lá de cima não pode ver a rua por dentro delas
    caixa((14.7, -26, -121.4), (21.9, PB + 3.45, -114.6), 'lasca', 2.5, faces='xzZY', col=False); caixa((18., PB + 3.4, -122.), (21.9, 1.5, -115.), 'lasca', 2.5, faces='xz', col=False); caixa((18., -1., -115.), (21.9, 3.3, -106.), 'lasca', 2.5, faces='xZz', col=False)
    # fundo da rua: muro com arco cego e lua
    moldura(29, -121.8, 5., PB, 4.2, p=.5, s=.6); quads([[[26.5, PB, -121.9], [31.5, PB, -121.9], [31.5, PB + 5.5, -121.9], [26.5, PB + 5.5, -121.9]]], [[[0, 1], [1, 1], [1, 0], [0, 0]]], 'porta'); caixa((21.6, 2.6, -122.4), (36.4, 3.3, -121.6), 'arenito', 1.6, col=False)
    # portas que abrem para dentro: molduras
    moldura(22.05, -109.5, 3., PB, 2.3, 'z', p=.4, s=.3); moldura(22.05, -98.5, 3., PB, 2.2, 'z', p=.4, s=.3); moldura(35.95, -103, 2., PB, 2.1, 'z', p=.4, s=.28); moldura(22.05, -118, 2., PB, 2.0, 'z', p=.4, s=.28, L='tabua2')
    # canal: meio-fio, pontes, escada para sair da água
    for x in (26.75, 31.): caixa((x, PB - .2, -120.2), (x + .25, PB + .14, -87), 'arenito', 1.6, col=False)
    for zc in (-113.5, -103., -93.):
        w = 1.25; m = 8; f = lambda t: PB + .86 * (1 - (2 * t - 1) ** 2); xs = np.linspace(26.2, 31.8, m + 1)
        for k in range(m):
            a, b = xs[k], xs[k + 1]; ya, yb = f(k / m), f((k + 1) / m); quads([[[a, ya, zc + w], [b, yb, zc + w], [b, yb, zc - w], [a, ya, zc - w]], [[a, ya - .28, zc - w], [b, yb - .28, zc - w], [b, yb - .28, zc + w], [a, ya - .28, zc + w]]], [[[a / 2, .6], [b / 2, .6], [b / 2, 0], [a / 2, 0]]] * 2, 'laje')
            for e in (-1, 1): z_ = zc + e * w; o = [[a, ya - .28, z_], [b, yb - .28, z_], [b, yb + .55, z_], [a, ya + .55, z_]]; u = [[a / 2, .5], [b / 2, .5], [b / 2, 0], [a / 2, 0]]; quads([o, o[::-1]], [u, u[::-1]], 'arenito'); quads([[[a, ya + .55, z_ - .1], [a, ya + .55, z_ + .1], [b, yb + .55, z_ + .1], [b, yb + .55, z_ - .1]]], [[[0, 0], [.1, 0], [.1, .5], [0, .5]]], 'arenito', col=False)
    escadinha(27, 31, -90.6, -87, PB - 1.6, PB, 'z', 7); escadinha(27, 31, -116.4, -120, PB - 1.6, PB, 'z', 7)
    # lampiões de rua
    def poste(x, z, a=0, i=1.25): torno([(.16, 0), (.10, .18), (.055, .3), (.045, 2.7), (.09, 2.75), (.03, 2.9)], 6, x, PB, z, 'ferrugem'); torno([(.03, 2.72), (.15, 2.8), (.17, 3.12), (.03, 3.3)], 6, x, PB, z, 'ouro', col=False, luz=2.2); luz(x, PB + 3.0, z, LAMP, 8.5, i, 1); CHAMA.append(dict(t='brasa', p=[x, PB + 2.98, z], s=.34))
    for x, z in ((25.6, -104.2), (32.6, -98.6), (25.6, -91.2), (32.6, -110.5), (25.4, -116.6), (22.6, -68.2), (38.6, -70.), (33.6, -83.0)): poste(x, z)
    # sinos pendurados entre as casas
    def sino(x, y, z, e=1., corr=1.6): torno([(.52, 0), (.50, .05), (.40, .16), (.33, .42), (.27, .62), (.16, .74), (0, .78)], 12, x, y, z, 'sino', uv=(40, .78), col=False) if e == 1. else torno([(.52 * e, 0), (.50 * e, .05 * e), (.40 * e, .16 * e), (.33 * e, .42 * e), (.27 * e, .62 * e), (.16 * e, .74 * e), (0, .78 * e)], 14, x, y, z, 'sino', uv=(40, .78 * e), col=False); torno([(.0, -.10 * e), (.07 * e, -.04 * e), (.05 * e, .06 * e), (.015 * e, .1 * e), (.015 * e, .74 * e)], 6, x, y, z, 'ferrugem', col=False); torno([(.44 * e, .05 * e), (.30 * e, .4 * e), (0, .7 * e)], 10, x, y, z, 'cobre', dentro=True, col=False); carta((x, y + .78 * e + corr, z), .16 * e + .1, corr, .4, 'corrente', .5, corr / 1.1) if corr else fio(x, y + .775 * e, z, 'corrente', w=.16 * e + .1)
    for z, y in ((-117.5, -.6), (-102., .1), (-95.2, -.4), (-87.4, .3)): caixa((22, y + 2.2, z - .09), (36, y + 2.4, z + .09), 'tabua2', 2., col=False); trave((22.2, y + 2.3, z), (35.8, y + 2.3, z), .08); sino(29 + q.uniform(-2.5, 2.5), y - .1, z, 1., 1.5); sino(25.2, y + .7, z, .6, 1.); carta((33, y + 2.2, z), 1.2, 1.7, 0, 'pano')
    # ------------------------------------------------ largo
    x0, z0 = 29, -74; torno([(2.7, 0), (2.7, .5), (2.45, .56), (2.45, .2), (.0, .2)], 14, x0, PB, z0, 'arenito'); torno([(.75, 0), (.6, .9), (.8, 1.0), (.8, 1.15), (0, 1.15)], 8, x0, PB, z0, 'arenito_m'); objeto('estatua', (x0, PB + 1.12, z0), ry(-.4), 1.25); luz(x0, PB + 2.2, z0 + 1.6, MAR, 6, .7)
    altar(23.0, -79.6, 2.2, 'Largo da Maré', PB + 2.4)
    for z, x in ((-66.2, 24.), (-66.2, 31.)): sala_ = None
    for x, z, a in ((29., -64, np.pi), (33.5, -64, np.pi)): porta_c(x, z, a) if x != 29. else janela_c(x, PB + 1.7, z, a, True)
    for x in (21., 25.5, 30., 34.5, 38.): janela_c(x, PB + 4.6, -64, np.pi, q.random() < .5); janela_c(x, PB + 7.2, -64, np.pi, q.random() < .4)
    for z in (-82, -78.5, -75, -66.5): janela_c(18, PB + 4.4, z, np.pi / 2, q.random() < .5)
    porta_c(18, -76.5, np.pi / 2); moldura(18.05, -70, 2., PB, 2.2, 'z', p=.4, s=.3); tocha(18.05, PB + 2.3, -72.2, np.pi / 2, r=7); tocha(18.05, PB + 2.3, -67.8, np.pi / 2, r=7)
    for x_, za, zb, h in ((18, -84, -64, 3.2), ): caixa((x_ - .3, h - .2, za), (x_ + .35, h + .15, zb), 'arenito', 2., col=False)
    caixa((18, 3.4, -64.35), (40, 3.75, -63.7), 'arenito', 2., col=False); caixa((18, 2.9, -84.3), (22, 3.4, -83.7), 'arenito', 2., col=False); caixa((36, 3.0, -84.3), (40, 3.5, -83.7), 'arenito', 2., col=False)
    # barraca de Mirra
    for x, z in ((33.4, -78.6), (36.8, -78.6), (33.4, -81.6), (36.8, -81.6)): pau((x, PB, z), (x, PB + 2.55 - (.4 if z > -80 else 0), z), .05, 'tabua2', 5)
    m = 5; xs = np.linspace(33.0, 37.2, m + 1); f = lambda x, t: [x, PB + 2.6 - .62 * t - .10 * np.sin((x - 33) * 3.7) ** 2, -81.9 + 3.7 * t]; Q = [[f(xs[k], b), f(xs[k + 1], b), f(xs[k + 1], a), f(xs[k], a)] for k in range(m) for a, b in ((0, .5), (.5, 1.))]; U = [[[k % 2 * .5, b], [k % 2 * .5 + .49, b], [k % 2 * .5 + .49, a], [k % 2 * .5, a]] for k in range(m) for a, b in ((0, .5), (.5, .85))]; quads(Q + [o[::-1] for o in Q], U + [u[::-1] for u in U], 'pano', col=False)
    caixa((33.5, PB, -79.3), (36.7, PB + .85, -78.7), 'tabua', 1.2); caixa((33.3, PB + .85, -79.45), (36.9, PB + .93, -78.55), 'tabua2', 1.2)
    for n_, x, a, e in (('jarro', 33.8, 0, .9), ('vaso', 34.4, 1, .8), ('castical', 36.4, .4, .5)): objeto(n_, (x, PB + .93, -79.0), ry(a), e)
    prop('barril', 37.4, -82.6, 0, 1., y=PB + 3); prop('caixa', 32.6, -82.8, .3, 1.7, y=PB + 3); prop('caixa2', 32.4, -81.4, .1, 1.2, y=PB + 3); luz(35.1, PB + 2.0, -80.2, LAMP, 5.5, 1.1, 1); objeto('lampiao', (35.1, PB + 1.5, -80.0), e=.9); CHAMA.append(dict(t='brasa', p=[35.1, PB + 1.72, -80.0], s=.16)); ENT.append(dict(t='mirra', p=[35.0, PB, -80.6], a=0.))
    # forja de Tomé
    moldura(40.05, -79.5, 3.6, PB, 1.5, 'z', p=.4, s=.4); caixa((43.2, PB, -81.8), (45, PB + .95, -78.6), 'lasca', 1.2); caixa((43.4, PB + 2.1, -81.8), (45, PB + 3.6, -78.6), 'lasca', 1.2, col=False); luz(43.6, PB + 1.35, -80.2, FORJA, 8.5, 2.1, 1); CHAMA.append(dict(t='fogueira', p=[44.1, PB + .92, -80.2], s=.42)); CHAMA.append(dict(t='brasa', p=[44.0, PB + 1.05, -80.9], s=.5))
    torno([(.30, 0), (.26, .5), (.30, .52)], 7, 41.9, PB, -79.0, 'tabua2'); caixa((41.55, PB + .52, -79.16), (42.25, PB + .64, -78.84), 'aco', 1.2); caixa((41.7, PB + .64, -79.1), (42.1, PB + .76, -78.9), 'aco', 1.2, col=False); caixa((41.35, PB + .76, -79.2), (42.35, PB + .94, -78.8), 'aco', 1.2, col=False); torno([(.0, 0), (.09, .02), (.0, .34)], 6, 0, 0, 0, 'aco', col=False) if False else None
    prop('balde', 40.5, -77.6, 0, 1.2, y=PB + 3); prop('barril', 44.4, -77.6, 0, 1., y=PB + 3); objeto('escudo', (42.7, PB + 2., -81.93), ry(0), .9); ENT.append(dict(t='tome', p=[41.7, PB, -80.3], a=-.9))
    # fachada da capela
    moldura(40.1, -70.5, 5., PB, 3.0, 'z', p=.8, s=.7); caixa((40.0, PB + 5.4, -74.6), (40.35, 9.2, -66.4), 'arenito', 1.6, col=False)
    for z in (-75.2, -65.8): torno([(1.1, 0), (1.1, .6), (.9, .8), (.88, 14.5), (1.12, 14.9), (1.12, 15.4)], 8, 40.6, PB, z, 'arenito', uv=(2, 2)); torno([(1.15, 15.4), (0, 19.5)], 8, 40.6, PB, z, 'telha', col=False)
    quads([[[39.93, 1.2, -73.2], [39.93, 1.2, -67.8], [39.93, 7.8, -67.8], [39.93, 7.8, -73.2]]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'vitral', col=False, luz=5.); luz(38.0, 3.4, -70.5, (.5, .75, .9), 12, 1.5); quads([[[39.9, 9.0, -76], [39.9, 9.0, -65], [39.9, 12.8, -70.5], [39.9, 12.8, -70.5]]], [[[0, 1.4], [3, 1.4], [1.5, 0], [1.5, 0]]], 'arenito', col=False)
    for x, z, a in ((24.4, -121.0, .6), (33.8, -119.8, 2.), (23., -85.4, 1.), (34.8, -90., .3), (24, -103.6, 1.2)): prop('barril' if x < 24.2 else 'caixa', x, z, a, 1. if x < 24.2 else 1.6, y=PB + 3)
    for x, z in ((34.9, -115.0), (23.2, -113.2), (18.9, -64.9), (37.8, -76.)): prop('barris', x, z, q.uniform(0, 6), .62, y=PB + 3)
    # ------------------------------------------------ cisterna
    for x in (6.5, 13.5):
        for z in (-101.4, -98.2, -91.8, -88.6): coluna(x, z, -9.5, -1.55, .5)
    for z in (-103.8, -86.2):
        for x in (4., 10., 16.): coluna(x, z, -8., -1.55, .42) if x != 10. or z < -100 else None
    for z in (-101.4, -98.2, -91.8, -88.6): arco((2.1, z), (6.5, z), -3.1, .9, .5, .6); arco((6.5, z), (13.5, z), -3.0, 1.2, .5, .6, n=10); arco((13.5, z), (17.9, z), -3.1, .9, .5, .6)
    for a, b in (((4, 9), (-104, -96)), ((11, 16), (-104, -96)), ((4, 9), (-94, -86)), ((11, 16), (-94, -86))): pass
    escadinha(4, 6.2, -96.6, -94.0, 0, 0, 'x', 1) if False else None
    escadinha(14.0, 16, -97.4, -96, -9.5, -8, 'z', 5); escadinha(4, 6, -92.6, -94, -9.5, -8, 'z', 5); escadinha(4, 6, -97.4, -96, -9.5, -8, 'z', 5); escadinha(14, 16, -92.6, -94, -9.5, -8, 'z', 5)
    for x, z in ((3., -103.), (17., -87.), (10., -95.)): luz(x, -6.2, z, MAR, 9, 1.0)
    for x, z, a in ((2.05, -99, np.pi / 2), (17.95, -92, -np.pi / 2), (10, -84.05, np.pi), (17.95, -103, -np.pi / 2)): tocha(x, -5.9, z, a, r=8)
    for x, z in ((3.0, -104.8), (17.2, -85.0), (2.8, -86.6), (8.6, -104.9)): fungo(x, -8., z, 5, 4.5, .8)
    for x, y, z, w, h, a in ((8, -1.7, -96, 2.4, 2.2, 0), (12.4, -1.7, -90, 2., 2.6, 1.2), (5., -1.8, -103, 2.2, 2.4, .5), (15.4, -1.8, -99, 2., 2., 1.5)): carta((x, topo_(x, -7.6, z) + .1, z), w, h * 1.3, a, 'alga')
    for x, z in ((8.6, -99.6), (11.6, -87.4)): carta((x, -1.5, z), .5, 4.6, .3, 'corrente', 1, 4)
    prop('barris', 16.9, -105.0, 1., .62, y=-6.); prop('caixa', 2.9, -85., .3, 1.6, y=-6.); torno([(.55, 0), (.55, .5), (.42, .6), (.42, .9), (.5, .95), (0, .95)], 8, -3.2, -8., -90., 'coral'); luz(-3.0, -6., -90., (.45, .9, 1.), 6., 1.6); ENT.append(dict(t='item', id='vazante', p=[-3.2, -7.0, -90.])); fungo(.6, -8., -91.4, 4, 4, .7); fungo(-4.4, -8., -88.7, 4, 4, .7)
    # ------------------------------------------------ casa dos livros
    def estante(x0, z0, x1, z1, y1=2.9):
        eixoz = (z1 - z0) > (x1 - x0); caixa((x0, PB, z0), (x1, PB + y1, z1), 'tabua2', 1.4, faces='xXzZY')
        L_ = (z1 - z0) if eixoz else (x1 - x0); n = max(1, int(round(L_ / 2.2)))
        for k in range(n):
            a, b = k / n * L_, (k + 1) / n * L_
            for e in (0, 1):
                if eixoz: X_ = (x0 - .012) if e == 0 else (x1 + .012); o = [[X_, PB, z0 + a], [X_, PB, z0 + b], [X_, PB + y1, z0 + b], [X_, PB + y1, z0 + a]]
                else: Z_ = (z0 - .012) if e == 0 else (z1 + .012); o = [[x0 + a, PB, Z_], [x0 + b, PB, Z_], [x0 + b, PB + y1, Z_], [x0 + a, PB + y1, Z_]]
                u = [[0, .999], [.999, .999], [.999, 0], [0, 0]]; nn = np.cross(np.subtract(o[1], o[0]), np.subtract(o[2], o[0])); quer = (-1 if e == 0 else 1); eix = 0 if eixoz else 2
                if nn[eix] * quer < 0: o, u = o[::-1], u[::-1]
                quads([o], [u], 'estante', col=False)
    estante(45.4, -107.9, 45.9, -99.8); estante(40.2, -107.9, 44.0, -107.5); estante(39.6, -105.6, 43.6, -105.1); estante(39.6, -101.2, 43.6, -100.7); estante(38.4, -98.5, 44.6, -98.1)
    prop('mesa', 41.6, -103.2, 0, 1.9, y=PB + 2.5); prop('banco', 41.2, -102.2, 0, 1., y=PB + 2.5); objeto('castical', (41.9, ch(41.9, -103.2, PB + 2.5), -103.2), ry(.2), .55); luz(41.8, PB + 1.7, -103.0, FOGO, 6.5, 1.25, 1); CHAMA.append(dict(t='vela', p=[41.9, ch(41.9, -103.2, PB + 1.05) + .5, -103.2], s=.08)); tocha(47.95, PB + 2.2, -99.2, -np.pi / 2, r=6, i=1.3); tocha(47.95, PB + 2.2, -105.8, -np.pi / 2, r=6, i=1.); tocha(44.6, PB + 2.6, -98.05, np.pi, r=7, i=1.2); luz(38.6, PB + 2.2, -99.6, FOGO, 6, .8, 1); tocha(37.05, PB + 2.3, -106.5, np.pi / 2, r=6.5)
    # ------------------------------------------------ casa azul (do velho)
    prop('mesa', 17., -119.8, .1, 1.5, y=PB + 2.5); prop('banco', 18.3, -119.4, .5, 1., y=PB + 2.5); caixa((15.2, PB, -117.4), (17.2, PB + .45, -115.2), 'tabua2', 1.2); caixa((15.3, PB + .45, -117.3), (17.1, PB + .62, -115.3), 'linho', 1.2); objeto('lampiao', (17.2, ch(17.2, -119.8, PB + 2), -119.8), e=.9); luz(17.4, PB + 1.7, -119.3, LAMP, 6, 1.2, 1); CHAMA.append(dict(t='brasa', p=[17.2, ch(17.2, -119.8, PB + 1.1) + .2, -119.8], s=.16)); carta((20.9, PB + 2.6, -115.9), 1.6, 1.4, -np.pi / 2, 'rede')
    # ------------------------------------------------ capela
    for z in (-79.6, -61.4):
        for x in (46.5, 51.5, 56.5, 61.5, 66.): coluna(x, z, PB, 6.0, .62)
        for a, b in zip((46.5, 51.5, 56.5, 61.5), (51.5, 56.5, 61.5, 66.)): arco((a, z), (b, z), 3.6, 1.6, .8, .9)
    for x in (46.5, 56.5, 66.): arco((x, -79.6), (x, -61.4), 4.8, 3.0, .7, .9, n=12)
    for x in (49, 54, 59, 64):
        for z, a in ((-82.95, 0), (-58.05, np.pi)):
            f = lambda p, a=a, x=x, z=z: ry(a) @ np.array(p) + [x, 0, z]; quads([[f([-1.1, -2.6, .02]), f([1.1, -2.6, .02]), f([1.1, 3.2, .02]), f([-1.1, 3.2, .02])]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'vitral', col=False, luz=4.); 
        luz(x, .6, -80.6, (.42, .66, .86), 8, .9); luz(x, .6, -60.4, (.42, .66, .86), 8, .9)
    f = lambda y, z: [68.95, y, z]; quads([[f(-3.2, -73.6), f(-3.2, -67.4), f(5.2, -67.4), f(5.2, -73.6)]], [[[0, .999], [.999, .999], [.999, 0], [0, 0]]], 'vitral', col=False, luz=5.); luz(65, 1.5, -70.5, (.5, .75, .95), 14, 2.0); luz(56, 3, -70.5, LUA, 16, 1.2)
    caixa((63.5, PB, -73.5), (68.8, PB + .3, -67.5), 'arenito', 1.4); caixa((65.6, PB + .3, -72), (66.8, PB + 1.35, -69), 'arenito_m', 1.2)
    for z in (-72.6, -68.4): torno([(.30, 0), (.10, .12), (.07, 1.3), (.24, 1.42), (.24, 1.5), (0, 1.5)], 7, 64.6, PB + .3, z, 'ouro'); CHAMA.append(dict(t='fogueira', p=[64.6, PB + 1.75, z], s=.26)); luz(64.4, PB + 2.3, z, FOGO, 9, 1.4, 1)
    for x, z in ((48.4, -77.6), (48.4, -63.4), (60, -78.2), (60, -62.8)): torno([(.42, 0), (.30, .12), (.13, .3), (.12, .85), (.42, 1.12), (.55, 1.35), (.46, 1.35), (.38, 1.22), (0, 1.2)], 8, x, PB, z, 'bronze'); CHAMA.append(dict(t='fogueira', p=[x, PB + 1.25, z], s=.34)); luz(x, PB + 2.2, z, FOGO, 9.5, 1.5, 1)
    for x, z, e, y in ((56, -70.5, 3.2, 3.4), (50, -74, 1.3, 2.6), (51.5, -66.5, 1.6, 3.4), (61.5, -75, 1.5, 3.), (62, -66, 1.2, 2.4)): sino(x, y, z, e, None)
    for x in (47.5, 52.5):
        for z in (-76.2, -73.6, -67.2, -64.6): caixa((x, PB, z - .9), (x + .45, PB + .45, z + .9), 'tabua2', 1.2) if (x, z) not in ((52.5, -73.6), (52.5, -67.2)) else None
