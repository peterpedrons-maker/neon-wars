# O LAZARETO (hospital dos meio sal, embaixo do Largo da Maré) e a SALA DE LEITURA (atrás da Casa dos Livros). Não roda sozinho: mundo.py executa em etapas.
#   'z_celas': só os vãos nas paredes que já existiam   'z_laz': chão de baixo e Sala de Leitura (camada 'laz')   'z_alto': galeria, botica e escada de volta (camada 'laz2')   'z_coisas': teatro, camas, luz
# Caminho: largo -> escada -> SALA DA SEPARAÇÃO (concha) -> CLAUSTRO (a pilha das muletas) -> ENFERMARIA -> escada -> TRIBUNA do teatro (vê o chefe de cima) -> GALERIA -> BOTICA (chave) -> desce ao lado da concha. Com a chave: claustro -> SALMOURA -> rampa das macas -> TEATRO.
LZ, LA, LP, LR_ = -8., -3.9, -12., -6.6                                  # chão de baixo, galeria e botica, palco do teatro, tribuna
TX, TZ, TR_ = -8., -33.5, 6.6                                            # centro e raio do palco
def zEn(x, z): return PB + (LZ - PB) * lim((z + 63.4) / 5.6)             # do largo à separação
def zTr(x, z): return LZ + (LR_ - LZ) * lim((z + 47.4) / 4.4)            # da enfermaria à tribuna
def zGa(x, z): return LA + (LR_ - LA) * lim((z + 44.6) / 4.6)            # da galeria à tribuna
def zBo(x, z): return LA + (LZ - LA) * lim((z + 55.) / 5.2)              # da botica à separação
def zMa(x, z): return LZ - .4 + (LP - LZ + .4) * lim((4.6 - x) / 6.2)    # rampa das macas
def corr(x0, z0, x1, z1, f, t, cam_): # corredor que encosta na parede redonda da tribuna: só as células de fora do círculo, sem parede do lado do teatro
    fora = lambda i, j: np.hypot(i + .5 - TX, j + .5 - TZ) > 9.75
    for i in range(x0, x1):
        for j in range(z0, z1):
            if not fora(i, j): continue
            sala(i, j, i + 1, j + 1, f, t, 'laje', lambda x, y, z: 'lazverde' if y < f(x, z) + 1.2 else 'lazazul', 'teto')
            for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if not fora(i + di, j + dj): FURO.add((i, j, di, dj))
if ETAPA == 'z_celas':
    for i in (23, 24, 25): ABRE['base', i, -65, 0, 1] = (PB, PB + 3.0)
    for j in (-104, -103, -102): ABRE['base', 47, j, 1, 0] = (PB, PB + 2.7)
elif ETAPA == 'z_laz':
    az = lambda b, alt=2.0: (lambda x, y, z: 'lazverde' if y < b + alt else 'lazazul'); k_ = dict(mt='teto', base=None)
    sala(23, -64, 26, -57, zEn, lambda x, z: zEn(x, z) + 3.2 - .9 * (abs(x - 24.5) / 1.5) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    for i in (23, 24, 25): ABRE['laz', i, -64, 0, -1] = (PB, PB + 3.0)
    sala(17, -57, 26, -49, LZ, -4.5, 'lazchao', az(LZ), 'tabua')
    for j in (-51, -50): ABRE['laz', 25, j, 1, 0] = (LZ, LZ + 2.5)
    sala(16, -54, 17, -51, LZ, LZ + 3.0, 'lazchao', az(LZ), 'teto')
    sala(0, -61, 16, -45, LZ, -4.5, 'lazchao', az(LZ), 'tabua'); sala(3, -58, 13, -48, LZ, -.3, 'leque', 'lazazul', 'teto')
    for i in range(3, 13):
        for j, dj in ((-58, -1), (-49, 1)): ABRE['laz', i, j, 0, dj] = (LA, -.7)
    for j in range(-58, -48):
        for i, di in ((3, -1), (12, 1)): ABRE['laz', i, j, di, 0] = (LA, -.7)
    sala(-1, -55, 0, -51, LZ, LZ + 3.2, 'lazchao', az(LZ), 'teto')
    vE = lambda x, z: LZ + 5.4 - 2.1 * (abs(z + 53) / 5) ** 2.4
    sala(-18, -58, -1, -48, LZ, vE, 'lazchao', az(LZ), 'teto'); sala(-12, -59, -10, -58, LZ, LZ + 2.4, 'lazchao', az(LZ), 'teto'); sala(-14, -63, -8, -59, LZ, LZ + 3.0, 'tabua', az(LZ, 1.2), 'tabua')
    corr(-17, -48, -14, -38, zTr, lambda x, z: zTr(x, z) + 3.0, 'laz')
    sala(7, -45, 10, -44, LZ, LZ + 2.9, 'lazchao', az(LZ), 'teto')
    zB = lambda x, z: LZ - .4 * lim((z + 44) / 1.); vB = lambda x, z: LZ + 4.9 - 1.5 * (abs(x - 11) / 6) ** 2.4
    sala(5, -44, 17, -32, zB, vB, 'lazchao', az(LZ - .4), 'teto')
    for x0 in (6, 13):
        for z0 in (-42, -37): sala(x0, z0, x0 + 3, z0 + 3, LZ - 1.5, vB, 'mosaico', 'lazverde', 'teto')
    sala(-1, -35, 5, -32, zMa, lambda x, z: zMa(x, z) + 2.5, 'laje', 'limo', 'teto'); [FURO.add((-1, j, -1, 0)) for j in (-35, -34, -33)]
    # ---- Sala de Leitura
    es = lambda x, y, z: 'lambri' if y < PB + 1.6 else 'reboco'
    sala(48, -104, 49, -101, PB, PB + 2.7, 'tabua', 'lambri', 'tabua')
    for j in (-104, -103, -102): ABRE['laz', 48, j, -1, 0] = (PB, PB + 2.7)
    vL = lambda x, z: 3.5 - 2.4 * (abs(z + 105) / 7) ** 2.4
    sala(49, -112, 65, -98, PB, vL, 'tabua', es, 'tabua')
elif ETAPA == 'z_alto':
    az2 = lambda x, y, z: 'lazverde' if y < LA + 1.2 else 'lazazul'
    for x0, z0, x1, z1 in ((0, -61, 16, -58), (0, -48, 16, -45), (0, -58, 3, -48), (13, -58, 16, -48)): sala(x0, z0, x1, z1, LA, -.7, 'tabua', az2, 'tabua')
    for i in range(3, 13): ABRE['laz2', i, -59, 0, 1] = ABRE['laz2', i, -48, 0, -1] = (LA, -.7)
    for j in range(-58, -48): ABRE['laz2', 2, j, 1, 0] = ABRE['laz2', 13, j, -1, 0] = (LA, -.7)
    corr(0, -45, 3, -36, zGa, lambda x, z: zGa(x, z) + 2.9, 'laz2')
    sala(16, -56, 17, -54, LA, LA + 2.4, 'tabua', az2, 'tabua'); sala(17, -57, 26, -49, LA, -.7, 'lazchao', az2, 'tabua')
    sala(26, -57, 29, -55, LA, -.9, 'laje', az2, 'teto'); sala(26, -55, 29, -49, zBo, lambda x, z: zBo(x, z) + 3.0, 'laje', lambda x, y, z: 'lazverde' if y < zBo(x, z) + 1.2 else 'lazazul', 'teto')
    for j in range(-55, -49): FECHA.update({('laz2', 25, j, 1, 0), ('laz2', 26, j, -1, 0)})
    for j in (-51, -50): ABRE['laz2', 26, j, -1, 0] = (LZ, LZ + 2.5)
elif ETAPA == 'z_coisas':
    q = np.random.default_rng(1919); LAMP = (1., .66, .32); PAL = (.70, .92, .78); SOL_ = (1., .78, .42); H2 = 'tabua2'
    def vela2(x, y, z, h=.16): torno([(.035, 0), (.028, h), (0, h)], 5, x, y, z, 'linho', col=False, luz=2.2); CHAMA.append(dict(t='vela', p=[x, y + h + .05, z], s=.06))
    def lamp_(x, z, y, r=8.5, i=1.4, c=LAMP): t = topo_(x, y, z); pau((x, y + .40, z), (x, t + .1, z), .014, 'corrente', 3); objeto('lampiao', (x, y, z), ry(q.uniform(0, 6)), 1.05, col=False, luz=2.4); CHAMA.append(dict(t='brasa', p=[x, y + .2, z], s=.15)); luz(x, y - .1, z, c, r, i, 1)
    def pend(x, z, y1, w, h, a, L='lencol', nx=3, **k): carta((x, y1, z), w, h, a, L, max(1, w / 1.6), max(1, h / 1.8), nx=nx, ny=2, **k)
    # ================ a porta no largo: portal de pedra, sino de aviso e a faixa verde
    moldura(24.5, -64.02, 3., PB, 2.15, p=.7, s=.45); caixa((22.4, PB + 3.35, -64.30), (26.6, PB + 3.95, -64.02), 'arenito_m', 1.4, col=False); caixa((22.7, PB + 3.44, -64.34), (26.3, PB + 3.86, -64.28), 'lazverde', 1.4, col=False)
    for x in (22.5, 26.5): tocha(x, PB + 2.2, -64.02, np.pi, r=6.5, i=1.3)
    degZ(23, 26, -63.4, -57.8, zEn, 9); tocha(23.05, zEn(0, -60.4) + 2.0, -60.4, np.pi / 2, r=6.5); moldura(24.5, -57.02, 3., LZ, 2.2, p=.4, s=.3)
    # ================ SEPARAÇÃO: uma linha no chão divide a sala; o balcão do escrivão, bancos virados para a parede, duas portas
    caixa((17.05, LZ, -53.06), (25.95, LZ + .018, -52.94), 'sal', 1.4, luz=1.3, col=False)
    caixa((18.2, LZ, -56.2), (21.2, LZ + 1.05, -55.4), 'lambri', 1.2, uv=1.05); caixa((18.1, LZ + 1.05, -56.3), (21.3, LZ + 1.13, -55.3), H2, 1.2); luz(19.6, LZ + 1.9, -55.0, LAMP, 5, 1.1, 1); objeto('lampiao', (18.5, LZ + 1.13, -55.8), e=.9, col=False); CHAMA.append(dict(t='brasa', p=[18.5, LZ + 1.33, -55.8], s=.14)); pilha(20.7, -55.8, LZ + 1.13, 5)
    for k in range(5): parede_(17.8 + k * .85, LZ + 2.6, -56.98, 0, .62, .84, 'papel')
    for z in (-51.9, -50.4): caixa((18.0, LZ + .42, z - .2), (22.2, LZ + .50, z + .2), H2, 1.2); [caixa((x - .05, LZ, z - .16), (x + .05, LZ + .42, z + .16), H2, 1.2) for x in (18.4, 21.8)]
    parede_(17.02, LZ + 2.7, -55.6, np.pi / 2, 1.5, 1.5, 'solpint', luz=1.25)
    moldura(17.0, -52.5, 3., LZ, 2.2, 'z', p=.6, s=.35, L='arenito'); moldura(25.98, -50., 2., LZ, 1.9, 'z', p=.4, s=.28)
    quads([[[20.6, LZ, -49.05], [19.2, LZ, -49.05], [19.2, LZ + 2.3, -49.05], [20.6, LZ + 2.3, -49.05]]], [[[0, 1], [.75, 1], [.75, 0], [0, 0]]], 'porta'); moldura(19.9, -49.06, 1.4, LZ, 2.2, p=.3, s=.25); caixa((19.0, LZ + .9, -49.22), (20.8, LZ + 1.1, -49.10), H2, 1.2, M=None, col=False); caixa((19.0, LZ + 1.6, -49.22), (20.8, LZ + 1.8, -49.10), H2, 1.2, col=False) # a porta dos sãos: pregada
    luz(23.6, LZ + 1.75, -55.0, FRIO, 5., 1.0); lamp_(20.4, -52.6, LZ + 2.35, 8.5, 1.5)
    # ================ CLAUSTRO: pátio fundo com a galeria em volta e, no meio, a pilha das muletas
    for x in (3., 6.33, 9.67, 13.):
        for z in (-58., -54.67, -51.33, -48.):
            if x in (3., 13.) or z in (-58., -48.): torno([(.30, 0), (.30, .16), (.21, .30), (.19, 2.9), (.30, 3.15), (.34, 3.5)], 8, x, LZ, z, 'arenito'); torno([(.20, 0), (.15, .12), (.13, 2.3), (.22, 2.6), (.26, 3.2)], 7, x, LA, z, 'arenito', col=False)
    for a, b in (((3.05, -58.05), (12.95, -58.05)), ((3.05, -47.95), (12.95, -47.95)), ((2.95, -57.95), (2.95, -48.05)), ((13.05, -57.95), (13.05, -48.05))): balaustre(a, b, LA, .95, 'arenito'); barreira(a, b, LA, 1.05); a, b = np.array(a), np.array(b); caixa((min(a[0], b[0]) - .08, LA - .55, min(a[1], b[1]) - .08), (max(a[0], b[0]) + .08, LA + .02, max(a[1], b[1]) + .08), 'arenito', 1.4, col=False)
    CX_, CZ2 = 8., -53.; n = 300; torno([(2.55, 0), (2.55, .20), (2.35, .24), (2.35, .20), (0, .20)], 14, CX_, LZ, CZ2, 'arenito_m')
    for k in range(n): # cada um que entrou deixou a sua: sobe em cone, quase até a galeria de cima
        t = (k + .5) / n; a = k * 2.39996; R = 2.15 * (1 - t) ** .75 + .12; y = LZ + .22 + 5.1 * t ** 1.25; L_ = q.uniform(1.15, 1.45); inc = .30 + .28 * (1 - t) + q.uniform(-.12, .12); vs = q.uniform(-.35, .35); lz_ = q.uniform(1.3, 2.3); d = np.array([-np.sin(a) * np.sin(inc) + np.cos(a) * vs * .5, np.cos(inc), -np.cos(a) * np.sin(inc) - np.sin(a) * vs * .5]); d /= np.linalg.norm(d); p0 = np.array([CX_ + R * np.sin(a), y, CZ2 + R * np.cos(a)]); lado = np.cross(d, [np.sin(a), .2, np.cos(a)]); lado /= np.linalg.norm(lado); p1 = p0 + d * L_; m = p0 + d * L_ * .34; Lk = H2 if k % 5 else 'tabua'
        for s in (-1, 1): pau(m, p1 + lado * s * .11, .022, Lk, 3, luz=lz_); 
        pau(p0, m, .026, Lk, 3, luz=lz_); pau(p1 - lado * .16, p1 + lado * .16, .036, 'lencol' if k % 3 == 0 else Lk, 4, luz=lz_)
        if k % 2 == 0: pau(p0 + d * L_ * .62 - lado * .06, p0 + d * L_ * .62 + lado * .06, .019, Lk, 3, luz=lz_)
    torno([(2.0, .2), (1.5, 1.9), (.75, 3.9), (.25, 5.3), (0, 5.6)], 9, CX_, LZ, CZ2, 'tabua2', luz=.16); FEIXE.append(dict(p=[CX_, LZ + .2, CZ2], h=7.4, r0=.9, r1=2.9, c=PAL)); luz(CX_ + .6, -1.2, CZ2 + .4, PAL, 13, 2.4); luz(CX_ - 3.2, LZ + 2.6, CZ2 + 3.4, PAL, 6, .5)
    torno([(1.5, 0), (1.35, .16), (1.32, .30)], 14, CX_, -.62, CZ2, 'arenito_m', dentro=True, col=False); torno([(1.32, .0), (0, .0)], 14, CX_, -.32, CZ2, 'vidro', dentro=True, col=False, luz=3.4) # a claraboia
    for k in range(11): a = k * .571; velas_(CX_ + 2.9 * np.sin(a), CZ2 + 2.9 * np.cos(a), LZ, 3, .22, .55, 3.2) if k % 3 == 0 else vela2(CX_ + 2.45 * np.sin(a), LZ + .24, CZ2 + 2.45 * np.cos(a))
    for x, z, a in ((1.5, -60.98, 0), (8., -60.98, 0), (14.5, -60.98, 0), (.02, -47.0, np.pi / 2), (15.98, -47.4, -np.pi / 2)): tocha(x, LZ + 2.1, z, a, r=6.8, i=1.35)
    for x, z in ((1.5, -53.), (14.5, -57.), (8., -46.5), (8., -59.5)): lamp_(x, z, LA + 1.95, 6.5, 1.1)
    for x, z, a in ((4.6, -60.96, 0.), (11.4, -60.96, 0.), (15.96, -56.6, -np.pi / 2), (15.96, -49.2, -np.pi / 2)): parede_(x, LZ + 1.75, z, a, 1.5, 1.5, 'solpint', luz=1.2)
    for x, z, a in ((4.8, -60.3, 0.), (11.2, -60.3, 0.), (.6, -57.8, np.pi / 2), (.6, -48.6, np.pi / 2)): prop('banco', x, z, a, 1., y=LZ + 1.5)
    moldura(-.5, -53., 4., LZ, 2.2, 'z', p=1.2, s=.4); moldura(8.5, -44.5, 3., LZ, 2.1, p=1.2, s=.35); moldura(1.5, -45.0, 3., LA, 1.9, p=.4, s=.3); moldura(16.5, -55., 2., LA, 1.8, 'z', p=1.1, s=.28)
    # ================ ENFERMARIA: duas fileiras de camas de ferro, cortinas, e janelas de sol pintadas na parede
    def cama(x, z, a, cheia=0, y=LZ): # pé virado para o corredor
        M = ry(a); p = lambda u, v, w: M @ np.array([u, v, w], float) + [x, y, z]
        for w, h in ((-.98, 1.10), (.98, .80)):
            for u in (-.46, .46): pau(p(u, 0, w), p(u, h, w), .022, 'ferrugem', 4)
            pau(p(-.46, h, w), p(.46, h, w), .022, 'ferrugem', 4); [pau(p(u, .40, w), p(u, h, w), .010, 'ferrugem', 3) for u in (-.23, 0, .23)]
        caixa((-.47, .32, -.97), (.47, .40, .97), 'ferrugem', 1.2, M=M, t=(x, y, z)); caixa((-.45, .40, -.94), (.45, .54, .94), 'lencol', 1.2, M=M, t=(x, y, z), uv=1.4)
        if cheia != 2: caixa((-.32, .54, -.90), (.32, .64, -.55), 'lencol', 1.2, M=M, t=(x, y, z), uv=1., col=False)
        if cheia == 1: # alguém coberto até a cabeça, que não levanta
            V, F, U = [], [], []; nu, nv = 9, 16
            for i in range(nv + 1):
                w = -.86 + i / nv * 1.72; r_ = .15 * np.exp(-((w + .70) / .13) ** 2) + .19 * np.exp(-((w + .30) / .24) ** 2) + .16 * np.exp(-((w - .10) / .34) ** 2) + .11 * np.exp(-((w - .74) / .10) ** 2) + .05
                for j in range(nu + 1): u = (j / nu - .5) * 2; V.append(p(u * .44, .55 + r_ * max(0, 1 - (u * 1.25) ** 2) ** .7 - .04 * abs(u) ** 3, w)); U.append([j / nu * .7, i / nv * 1.3])
            for i in range(nv):
                for j in range(nu): a_ = i * (nu + 1) + j; F += [[a_, a_ + nu + 1, a_ + nu + 2], [a_, a_ + nu + 2, a_ + 1]]
            malha(np.array(V), np.array(F), np.array(U), 'lencol', col=False, g='duplo')
    CAMAS = [(-3.2 - k * 2.45, s) for k in range(6) for s in (-1, 1)]
    for k, (x, s) in enumerate(CAMAS):
        if s > 0 and x < -13: continue # a escada da tribuna sai por aqui
        if s < 0 and abs(x + 11) < 1.4: continue # porta do quarto dos que melhoraram
        z = -53 + s * 3.75; a = 0 if s < 0 else np.pi; cama(x, z, a, {0: 2, 1: 1, 3: 2, 4: 1, 5: 2, 8: 2, 10: 1}.get(k, 2))
        if k % 2 == 0 or k in (3, 7): xx = x - 1.22; pau((xx, LZ + 2.55, -53 + s * 4.9), (xx, LZ + 2.55, -53 + s * 2.4), .016, 'ferrugem', 4); pau((xx, LZ + 2.55, -53 + s * 2.4), (xx, topo_(xx, LZ + 2.6, -53 + s * 2.4), -53 + s * 2.4), .012, 'ferrugem', 3); pend(xx, -53 + s * (3.95 if k % 3 else 3.4), LZ + 2.53, 1.7 if k % 3 else 2.3, 2.15, np.pi / 2, incl=q.uniform(-.05, .05))
        parede_(x, LZ + 2.55, -53 + s * 4.985, a, 1.25, 1.35, 'solpint', luz=1.35); luz(x, LZ + 2.3, -53 + s * 4.0, SOL_, 4.2, .62)
    for x in (-5.4, -10.2, -15.): lamp_(x, -53., LZ + 2.9, 8.5, 1.35)
    parede_(-17.98, LZ + 2.6, -53., np.pi / 2, 3.0, 2.8, 'solpint', luz=1.5); luz(-16.6, LZ + 2.5, -53., SOL_, 7.5, 1.3) # no fundo, a maior: o sol grande
    for x, z, n_, a, e in ((-2.0, -57.2, 'balde', 0, 1.2), (-9.0, -48.8, 'caixa2', .2, 1.1), (-17.2, -57.2, 'barril', 0, .9)): prop(n_, x, z, a, e, y=LZ + 1.5)
    caixa((-16.9, LZ, -55.6), (-16.1, LZ + .82, -54.4), 'lambri', 1.2, uv=.9); pilha(-16.5, -55.3, LZ + .82, 3, .9); vela2(-16.4, LZ + .82, -54.7)
    # quarto dos que melhoraram: pronto, limpo, nunca usado
    moldura(-11., -58.5, 2., LZ, 1.8, p=1.1, s=.25); cama(-12.4, -61.6, 0., 0); caixa((-9.6, LZ, -62.7), (-8.4, LZ + .75, -62.1), H2, 1.2); objeto('vaso', (-9.3, LZ + .75, -62.4), e=.6, col=False); objeto('jarro', (-8.7, LZ + .75, -62.4), e=.5, col=False); parede_(-11., LZ + 1.75, -62.98, 0, 1.7, 1.7, 'solpint', luz=1.7); luz(-11., LZ + 1.9, -61.8, SOL_, 5.5, 1.5); vela2(-9.0, LZ + .75, -62.3); [caixa((x, LZ, z), (x + .28, LZ + .06, z + .12), 'couro', 1.2, col=False) for x, z in ((-12.7, -60.3), (-12.35, -60.32))]
    # ================ escada da tribuna, TEATRO: palco redondo, três degraus de assentos, corredor de pé, e quem assiste são lençóis
    degZ(-17, -14, -47.4, -43., zTr, 7); tocha(-16.95, zTr(0, -45) + 1.9, -45., np.pi / 2, r=6, i=1.1); moldura(-15.5, -48.02, 3., LZ, 2., p=.5, s=.35); degZ(0, 3, -44.6, -40., zGa, 13); tocha(2.95, zGa(0, -42.4) + 1.9, -42.4, -np.pi / 2, r=6, i=1.1)
    aP, aT, aG = np.pi / 2, np.arctan2(-15.5 - TX, -40. - TZ), np.arctan2(1.0 - TX, -38.6 - TZ); RT = 10.; dP, dT, dG = 1.45 / TR_, 1.42 / RT, 1.40 / RT # porta das macas, porta da enfermaria, porta da galeria
    def anel(r0, y0, r1, y1, L, a0, a1, y=0, dens=5., **k): m = max(2, int(abs(a1 - a0) * dens)); torno([(r0, y0), (r1, y1)], m, TX, y, TZ, L, a0=a0, a1=a1, **k)
    def cil(r, y0, y1, L, a0, a1, passo=1.35, L2=None, **k): n_ = max(1, round((y1 - y0) / passo)); [anel(r, y0 + (y1 - y0) * i / n_, r, y0 + (y1 - y0) * (i + 1) / n_, L2 if L2 and i >= n_ // 2 else L, a0, a1, dentro=True, **k) for i in range(n_)]
    P2 = 2 * np.pi; YA = LP + 2.7 # alto do muro do palco
    for i in range(-15, 0):
        for j in range(-41, -26):
            x0, z0 = i, j; r_ = np.hypot(i + .5 - TX, j + .5 - TZ)
            if r_ < TR_ + .9: quads([[[x0, LP, z0 + 1], [x0 + 1, LP, z0 + 1], [x0 + 1, LP, z0], [x0, LP, z0]]], [[[x0 / 2, (z0 + 1) / 2], [(x0 + 1) / 2, (z0 + 1) / 2], [(x0 + 1) / 2, z0 / 2], [x0 / 2, z0 / 2]]], 'lazchao')
    cil(TR_, LP, YA, 'lazverde', aP + dP, aP - dP + P2); cil(TR_, LP + 2.35, YA, 'lazverde', aP - dP, aP + dP); anel(TR_, YA, TR_ + .22, YA, 'arenito', 0, P2, dentro=False); torno([(TR_ - .06, YA - .10), (TR_ - .06, YA + .03), (TR_ + .24, YA + .03)], 34, TX, 0, TZ, 'arenito', dentro=True, col=False)
    # degraus de assento
    r_, y_ = TR_ + .2, YA
    for k in range(3): r1 = r_ + .62; torno([(r_, y_), (r_, y_ + .02)], 34, TX, 0, TZ, 'tabua', dentro=True, col=False); torno([(r1, y_ + .90), (r1, y_), (r_, y_)][::-1], 34, TX, 0, TZ, 'lambri' if k else 'tabua', dentro=True, uv=(2, 1.)); r_, y_ = r1, y_ + .90
    y_ = LR_; anel(r_, y_, RT + .3, y_, 'tabua', 0, P2, dentro=True); anel(r_, YA + 2.6, r_, y_, 'lambri', 0, P2, dentro=True)
    m = 18
    for k in range(m): a0, a1 = P2 * k / m, P2 * (k + 1) / m; A_, B_ = (TX + (r_ + .10) * np.sin(a0), TZ + (r_ + .10) * np.cos(a0)), (TX + (r_ + .10) * np.sin(a1), TZ + (r_ + .10) * np.cos(a1)); balaustre(A_, B_, LR_, .92, H2); barreira(A_, B_, LR_, 1.25)
    TO = LR_ + 3.0; w = sorted(((aT - dT) % P2, (aG - dG) % P2)); 
    portas_ = sorted(((aT % P2, dT), (aG % P2, dG))); ini = portas_[0][0] + portas_[0][1]; cil(RT, LR_, TO, 'lazverde', ini, portas_[1][0] - portas_[1][1], 1.1, 'lazazul'); cil(RT, LR_, TO, 'lazverde', portas_[1][0] + portas_[1][1], portas_[0][0] - portas_[0][1] + P2, 1.1, 'lazazul')
    for a_, d_ in portas_: cil(RT, LR_ + 2.25, TO, 'lazazul', a_ - d_, a_ + d_)
    torno([(RT, TO), (8.6, TO + 1.25), (6.4, TO + 2.15), (3.6, TO + 2.7), (1.5, TO + 2.85)], 34, TX, 0, TZ, 'teto', dentro=True); torno([(1.5, TO + 2.85), (1.42, TO + 3.0), (0, TO + 3.02)], 16, TX, 0, TZ, 'vidro', dentro=True, col=False, luz=2.6)
    for k in range(12): a = k * P2 / 12 + .13; L_ = [(9.95, TO - .1), (8.55, TO + 1.17), (6.35, TO + 2.06), (3.6, TO + 2.6), (1.5, TO + 2.76)]; [pau((TX + p[0] * np.sin(a), p[1], TZ + p[0] * np.cos(a)), (TX + s[0] * np.sin(a), s[1], TZ + s[0] * np.cos(a)), .09, 'ferrugem', 4) for p, s in zip(L_[:-1], L_[1:])]
    for a_, R_v, y0_, w_, h_ in ((aP, TR_, LP, 2.9, 1.75),): moldura(TX + R_v * np.sin(a_), TZ + R_v * np.cos(a_), w_, y0_, h_, 'z', p=.5, s=.35)
    def giro_(a, r, y0, larg, alt, s=.3): # batente de madeira nas portas da tribuna
        M = ry(a); t = (TX + r * np.sin(a), y0, TZ + r * np.cos(a)); [caixa((min(e * larg / 2, e * (larg / 2 + s)), 0, -.25), (max(e * larg / 2, e * (larg / 2 + s)), alt, .25), 'arenito_m', 1.2, M=M, t=t) for e in (-1, 1)]; caixa((-larg / 2 - s, alt, -.27), (larg / 2 + s, alt + .34, .27), 'arenito', 1.2, M=M, t=t, col=False)
    caixa((-1.75, LP - .3, -35.), (-.9, LP + .012, -32.), 'laje', 1.4, faces='Y', col=False); caixa((-17., LR_ - .3, -41.4), (-14., LR_ + .012, -39.2), 'laje', 1.4, faces='Y', col=False); caixa((.0, LR_ - .3, -40.4), (2.6, LR_ + .012, -37.0), 'laje', 1.4, faces='Y', col=False); caixa((-1.75, LP + 2.34, -35.), (-.9, LP + 2.5, -32.), 'arenito_m', 1.4, faces='y', col=False)
    giro_(aT, RT + .05, LR_, 2.6, 2.2); giro_(aG, RT + .05, LR_, 2.6, 2.2)
    # o grande lampião de operar: aro de latão com sete chamas, pendurado bem em cima do palco
    yl = LP + 5.6; torno([(1.15, -.05), (1.25, 0), (1.15, .06), (1.05, 0), (1.15, -.05)], 18, TX, yl, TZ, 'ouro', col=False); [pau((TX + 1.15 * np.sin(k * 2.0944), yl, TZ + 1.15 * np.cos(k * 2.0944)), (TX, yl + 1.6, TZ), .018, 'ferrugem', 3) for k in range(3)]; carta((TX, TO + 2.8, TZ), .22, TO + 2.8 - yl - 1.6, .4, 'corrente', 1, 3)
    for k in range(7): a = k * P2 / 7; X_, Z_ = TX + 1.15 * np.sin(a), TZ + 1.15 * np.cos(a); torno([(.02, -.06), (.14, .02), (.16, .24), (.04, .34)], 6, X_, yl, Z_, 'ouro', col=False, luz=2.6); CHAMA.append(dict(t='brasa', p=[X_, yl + .16, Z_], s=.17))
    luz(TX, yl - .5, TZ, (1., .86, .62), 12.5, 4.2, 1); FEIXE.append(dict(p=[TX, LP, TZ], h=5.6, r0=2.9, r1=1.1, c=(1., .86, .62)))
    for a in (.4, 2.5, 3.9, 5.4): tocha(TX + (RT - .02) * np.sin(a), LR_ + 2.05, TZ + (RT - .02) * np.cos(a), a + np.pi, r=6.0, i=1.1)
    # a mesa, encostada no fundo do palco, com o armário de ferros
    for a, d0, f in ((3.3, 5.0, 0),): M = ry(a + np.pi / 2); t = (TX + d0 * np.sin(a), LP, TZ + d0 * np.cos(a)); caixa((-1.1, .78, -.45), (1.1, .90, .45), 'tabua', 1.2, M=M, t=t); caixa((-1.12, .90, -.30), (1.12, .93, .30), 'lencol', 1.2, M=M, t=t, col=False); [caixa((sx * .95 - .06, 0, sz * .32 - .06), (sx * .95 + .06, .78, sz * .32 + .06), H2, 1.2, M=M, t=t) for sx in (-1, 1) for sz in (-1, 1)]
    for a in (2.62, 3.98): M = ry(a + np.pi); t = (TX + (TR_ - .30) * np.sin(a), LP, TZ + (TR_ - .30) * np.cos(a)); caixa((-.7, 0, -.24), (.7, 1.9, .24), 'lambri', 1.2, M=M, t=t); [pau(M @ np.array([-.5 + k * .2, 1.75, .27]) + t, M @ np.array([-.5 + k * .2, 1.75 - q.uniform(.4, .8), .27]) + t, .018, 'aco', 4) for k in range(6)]
    torno([(.42, .012), (0, .012)], 12, TX, LP, TZ, 'ferrugem', col=False) # o ralo
    # os lençóis que assistem
    def coberto(x, z, y, a, h=1.05): M = ry(a); e = q.uniform(.92, 1.08); torno([(.34, 0), (.30, .28), (.27, .50), (.24, .64), (.15, .74), (.125, .84), (.125, .94), (.08, 1.04), (0, 1.07)], 9, x, y, z, 'lencol', uv=(1.4, 1.4), col=False); caixa((-.26, -.02, .05), (.26, .16, .48), 'lencol', 1.2, M=M, t=(x, y, z), col=False)
    for k, (fi, a) in enumerate(((0, .2), (0, .62), (0, 2.1), (0, 2.45), (0, 3.6), (0, 4.6), (0, 5.1), (0, 5.7), (1, .4), (1, .95), (1, 2.25), (1, 2.9), (1, 3.4), (1, 4.2), (1, 4.85), (1, 5.4), (1, 5.95), (2, .1), (2, 2.7), (2, 3.15), (2, 4.4), (2, 5.2), (2, 6.0))): rr = TR_ + .52 + fi * .62; coberto(TX + rr * np.sin(a), TZ + rr * np.cos(a), YA + .9 * fi + .02, a + np.pi)
    # ================ BOTICA (em cima da separação): prateleiras de vidro, mesa de misturar, e a escada que volta
    def prate(x0, x1, z, a, y, n=4): # estante aberta com potes
        M = ry(a); L_ = x1 - x0; t = ((x0 + x1) / 2 if a in (0, np.pi) else z, y, z if a in (0, np.pi) else (x0 + x1) / 2); caixa((-L_ / 2, 0, -.02), (L_ / 2, 2.3, .02), H2, 1.2, M=M, t=t, col=False); [caixa((s * L_ / 2 - .04, 0, 0), (s * L_ / 2 + .04, 2.3, .36), H2, 1.2, M=M, t=t) for s in (-1, 1)]; caixa((-L_ / 2, 0, 0), (L_ / 2, 2.3, .36), 'laje', 3, M=M, t=t, g='invisivel')
        for k in range(n):
            h = .12 + k * .58; caixa((-L_ / 2, h - .04, .0), (L_ / 2, h, .36), H2, 1.2, M=M, t=t, col=False); u = -L_ / 2 + .16
            while u < L_ / 2 - .12:
                if q.random() < .82: p = M @ np.array([u, h, .19]) + t; e = q.uniform(.7, 1.15); torno([(.075 * e, 0), (.085 * e, .04), (.080 * e, .19 * e), (.040 * e, .24 * e), (.045 * e, .29 * e), (0, .29 * e)], 6, *p, str(q.choice(['cobre', 'cristal', 'azul', 'arenito_m', 'cristal'])), col=False, luz=q.choice([1.2, 1.2, 1.9]))
                u += q.uniform(.20, .30)
    prate(17.4, 22.0, -56.97, 0, LA); prate(22.6, 25.6, -49.03, np.pi, LA); prate(-52.6, -49.4, 17.03, np.pi / 2, LA)
    caixa((20.2, LA, -53.6), (23.0, LA + .86, -52.4), 'lambri', 1.2, uv=.9); caixa((20.1, LA + .86, -53.7), (23.1, LA + .94, -52.3), 'lazchao', 1.2); objeto('jarro', (20.6, LA + .94, -52.9), e=.7, col=False); objeto('vaso', (22.6, LA + .94, -53.2), e=.7, col=False); torno([(.05, 0), (.16, .06), (.19, .20), (.17, .20), (.02, .05)], 9, 21.4, LA + .94, -53.0, 'arenito_m', col=False); pau((21.4, LA + 1.0, -53.0), (21.62, LA + 1.32, -52.9), .025, 'arenito_m', 5); vela2(21.9, LA + .94, -52.7); vela2(20.9, LA + .94, -53.4)
    lamp_(21.6, -53., LA + 2.05, 8.5, 1.7); luz(18.6, LA + 1.5, -55.6, (.45, .95, .80), 5, .9); luz(24.6, LA + 1.5, -50.2, (.95, .55, .75), 4.5, .8); [pau((x, -.8, z), (x, -.8 - .5, z), .06, 'sebe', 4) for x, z in ((18.8, -51.), (19.4, -51.2), (20.0, -50.9), (24.4, -55.8), (25.0, -55.6))]
    degZ(26, 29, -55., -49.8, zBo, 15); tocha(28.95, -4.4, -53., -np.pi / 2, r=7); moldura(26.0, -56., 2., LA, 1.8, 'z', p=.4, s=.25)
    # ================ SALMOURA: quatro tanques, roldanas e lençóis molhados secando
    for x0 in (6, 13):
        for z0 in (-42, -37):
            for a_, b_ in (((x0 - .22, z0 - .22), (x0 + 3.22, z0)), ((x0 - .22, z0 + 3), (x0 + 3.22, z0 + 3.22)), ((x0 - .22, z0), (x0, z0 + 3)), ((x0 + 3, z0), (x0 + 3.22, z0 + 3))): caixa((a_[0], LZ - .45, a_[1]), (b_[0], LZ - .22, b_[1]), 'arenito_m', 1.3)
            escadinha(x0 + .1 if x0 < 10 else x0 + 2.9, x0 + 1.3 if x0 < 10 else x0 + 1.7, z0 + .6, z0 + 2.4, LZ - 1.5, LZ - .4, 'x', 4) if False else None
            sA_ = x0 + 3 if x0 < 10 else x0; di = -1 if x0 < 10 else 1; escadinha(sA_ + di * 1.5, sA_, z0, z0 + 3, LZ - 1.5, LZ - .4, 'x', 4)
    for x, z in ((7.5, -40.5), (14.5, -40.5), (7.5, -35.5), (14.5, -35.5)): t = topo_(x, LZ + 1, z); carta((x, t, z), .28, t - LZ - 2.3, .5, 'corrente', 1, 2); caixa((x - .9, LZ + 1.85, z - .28), (x + .9, LZ + 1.93, z + .28), 'tabua', 1.2, col=False); [pau((x + s * .85, LZ + 1.93, z), (x, LZ + 2.35, z), .012, 'corda', 3) for s in (-1, 1)]
    for z in (-39.4, -37.6): corda_((5.05, LZ + 2.7, z), (16.95, LZ + 2.7, z), .10, 6)
    for x, z, w_ in ((10.0, -39.4, 1.5), (12.2, -39.4, 1.1), (9.4, -37.6, 1.2), (11.4, -37.6, 1.6)): pend(x, z, LZ + 2.55, w_, 1.7, 0)
    lamp_(11., -42.4, LZ + 2.7, 8., 1.4); lamp_(11., -34., LZ + 2.7, 8., 1.3); luz(7.6, LZ + .3, -38., (.40, .80, .85), 6.5, .8); luz(14.6, LZ + .3, -38., (.40, .80, .85), 6.5, .8)
    for x, z, r_, h in ((5.8, -43.2, .9, .8), (16.3, -43.2, .8, .7), (16.2, -32.8, .9, .9)): torno([(r_, -.1), (r_ * .72, h * .40), (r_ * .38, h * .80), (.12, h), (0, h)], 9, x, LZ - .4, z, 'salchao', luz=1.2)
    moldura(4.98, -33.5, 3., LZ - .4, 2.1, 'z', p=.4, s=.35); degXf(-35, -32, 4.6, -1.6, zMa, 11); tocha(2.6, zMa(2.6, 0) + 1.8, -34.95, 0, r=6, i=1.2); tocha(-.6, zMa(-.6, 0) + 1.75, -32.05, np.pi, r=5.5, i=1.2)
    # ================ SALA DE LEITURA: estantes até o teto, o livro grande aberto na parede do fundo, e o meio limpo
    moldura(48.5, -102.5, 3., PB, 2.0, 'z', p=1.1, s=.3, L='tabua2')
    for z, s in ((-111.98, 1), (-98.02, -1)):
        for h in (0, 2.9): estante_(49.3, z, 64.7, s, PB + h) if False else None
    def est2(x0, z0, x1, z1, y, h=2.9): # estante encostada, frente com livros dos quatro lados visíveis
        caixa((x0, y, z0), (x1, y + h, z1), 'tabua2', 1.4, faces='xXYzZ'); ex = (x1 - x0) > (z1 - z0); L_ = (x1 - x0) if ex else (z1 - z0); n_ = max(1, round(L_ / 2.2))
        for k in range(n_):
            a, b = k / n_ * L_, (k + 1) / n_ * L_
            for e in (0, 1):
                if ex: Z_ = z0 - .012 if e == 0 else z1 + .012; o = [[x0 + a, y, Z_], [x0 + b, y, Z_], [x0 + b, y + h, Z_], [x0 + a, y + h, Z_]]; quer, ei = (-1 if e == 0 else 1), 2
                else: X_ = x0 - .012 if e == 0 else x1 + .012; o = [[X_, y, z0 + a], [X_, y, z0 + b], [X_, y + h, z0 + b], [X_, y + h, z0 + a]]; quer, ei = (-1 if e == 0 else 1), 0
                u = [[0, .999], [.999, .999], [.999, 0], [0, 0]]; nn = np.cross(np.subtract(o[1], o[0]), np.subtract(o[2], o[0])); o, u = (o[::-1], u[::-1]) if nn[ei] * quer < 0 else (o, u); quads([o], [u], 'estante', col=False)
    for a, b in ((49.4, 53.8), (54.2, 58.6), (59.0, 64.6)):
        for z0, z1 in ((-112., -111.5), (-98.5, -98.)): est2(a, z0, b, z1, PB); est2(a + .1, z0 + (0 if z0 < -100 else .06), b - .1, z1 - (.06 if z0 < -100 else 0), PB + 2.98)
    est2(49., -111.4, 49.45, -104.6, PB); est2(49., -100.4, 49.45, -98.6, PB); est2(64.5, -111.4, 65., -108.6, PB); est2(64.5, -101.4, 65., -98.6, PB)
    # o livro grande: duas folhas de três metros num atril de pedra
    xb = 64.35; torno([(.9, 0), (.9, .3), (.6, .4), (.45, .95), (.8, 1.15), (.8, 1.25), (0, 1.25)], 8, xb, PB, -105., 'arenito')
    for s in (-1, 1):
        for k in range(6): u0, u1 = k / 6, (k + 1) / 6; f = lambda u, v: [xb + .1 - .42 * np.sin(u * 2.6) * .9 + .35 * u, PB + 1.25 + v * 3.1 + .10 * np.sin(u * 3), -105. + s * u * 2.25]; o = [f(u0, 0), f(u1, 0), f(u1, 1), f(u0, 1)]; uv = [[u0 if s > 0 else 1 - u0, .999], [u1 if s > 0 else 1 - u1, .999], [u1 if s > 0 else 1 - u1, 0], [u0 if s > 0 else 1 - u0, 0]]; quads([o, o[::-1]], [uv, uv[::-1]], 'papel', col=False, luz=1.35)
        caixa((xb + .35, PB + 1.15, -105. + min(s * .02, s * 2.35)), (xb + .45, PB + 4.45, -105. + max(s * .02, s * 2.35)), 'couro', 1.2, col=False)
    caixa((xb - .2, PB, -107.4), (65., PB + 4.4, -102.6), 'laje', 3, g='invisivel'); luz(62.4, PB + 2.6, -105., (1., .86, .6), 7.5, 1.7, 1); velas_(62.9, -107.9, PB, 7, .45, 1.2, 5.); velas_(62.9, -102.1, PB, 7, .45, 1.2, 5.)
    lustre(57., PB + 5.3, -105., 3.4, 1.1, 10, 2.6, 13)
    for x, z, a in ((51.4, -110.2, .3), (51.6, -99.8, 2.6)): prop('mesa', x, z, a, 1.7, y=PB + 2); pilha(x, z, ch(x, z, PB + 1.6), 5); vela2(x + .3, ch(x + .3, z, PB + 1.6), z + .1); luz(x, PB + 1.6, z, FOGO, 5, 1., 1)
    for k in range(26): x, z = q.uniform(50.2, 63.4), q.uniform(-110.9, -99.1); plano(x, z, PB + .012 + k * .0004, .30, .40, q.uniform(0, 6), 'papel') if abs(x - 57) + abs(z + 105) > 3 else None
    for x, z, n_ in ((50.0, -109.2, 9), (52.9, -111.0, 7), (60.4, -110.9, 11), (63.8, -100.6, 9), (56.6, -99.0, 8), (50.2, -101.2, 6)): pilha(x, z, PB, n_, 1.1)
    for x, z, w_, a in ((56.4, -111.46, 3.9, 0), (56.4, -98.54, 3.9, np.pi)): parede_(x, PB + 7.4, z + (0.02 if a == 0 else -.02), a, 14.6, 1.5, 'folhas') if False else None
    for y_ in (PB + 6.6,): [parede_(x, y_, -111.96 if a == 0 else -98.04, a, 2.4, 1.3, 'folhas') for x in np.arange(50.6, 64.5, 2.45) for a in (0, np.pi)]
    [parede_(64.98, PB + 3.9 + e * .0, z, -np.pi / 2, 1.5, 3.4, 'folhas') for z in (-108.9 + .6, -101.7) for e in (0,)]; [parede_(64.97, PB + 6.0, z, -np.pi / 2, 2.6, 1.6, 'folhas') for z in (-106.6, -103.4)]; luz(57., PB + 3.0, -108.6, LAMP, 8, .8); luz(57., PB + 3.0, -101.4, LAMP, 8, .8)
    # telhado por fora, para quem olha da rua ou do pátio
    caixa((48.6, 1.2, -112.4), (65.4, 3.9, -97.6), 'telha', 2.2, faces='xXzZY', col=False)
elif ETAPA == 'z_agua':
    for k, (x0, z0) in enumerate(((6, -42), (13, -42), (6, -37), (13, -37))): agua('salmoura%d' % k, x0, z0, x0 + 3, z0 + 3, LZ - .62, .6)
