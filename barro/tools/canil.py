# CANIL E CAVALARIÇAS DO REI. Não roda sozinho: mundo.py executa em etapas.
#   'k_celas': só o vão na parede da Casa da Guarda   'k_can': tudo que fica no chão (camada 'can')   'k_alto': escada, palheiro, galeria e tribuna (camada 'can2')   'k_coisas': pedra, madeira, luz
# Caminho: porta da guarda -> escada -> SALA DOS ARREIOS (concha) -> PÁTIO (céu aberto, estátua) -> CANIL e o fosso (A Matilha, chave) -> CAVALARIÇA -> escada -> GALERIA -> TRIBUNA DO REI (alavanca: solta o Montador) -> escada de volta aos arreios (portão que só abre por dentro).
KE, KT, KP, KC, KF, KL = 5., 2.4, 1.6, -.6, -3.2, 5.2                  # entrada, arreios, pátio e cavalariça, canil, fosso, andar de cima
def kEsc(x, z): return KE - (KE - KT) * lim((z + 49.) / 7.4)          # da guarda aos arreios
def kPor(x, z): return KT - (KT - KP) * lim((z + 31.) / 2.6)          # dos arreios ao pátio
def kPas(x, z): return KP - (KP - KC) * lim((-70.6 - x) / 4.)         # do pátio ao canil
def kRam(x, z): return KC - (KC - KF) * lim((-78.6 - x) / 7.6)        # desce ao fosso
def kSob(x, z): return KP + (KL - KP) * lim((5.6 - z) / 6.4)          # da cavalariça à galeria
def kVol(x, z): return KL - (KL - KT) * lim((x + 54.6) / 7.2)         # da tribuna aos arreios
kTet = lambda x, z: 9. - 2.7 * abs(z - 2.5) / 6.5                     # telhado da cavalariça
VAO_J = [j for j in range(-27, -6) if (j + 27) % 4 != 3]               # janelas da galeria
if ETAPA == 'k_celas':
    for j in (-53, -52, -51): ABRE['base', -31, j, -1, 0] = (KE, 7.9)
elif ETAPA == 'k_can':
    sala(-37, -53, -31, -50, KE, 8.2, 'tabua', 'parede', 'tabua', 'parede_m'); sala(-37, -50, -33, -41, kEsc, lambda x, z: kEsc(x, z) + 3.5, 'laje', 'parede', 'tabua', 'parede_m')
    for j in (-53, -52, -51): ABRE['can', -32, j, 1, 0] = (KE, 7.9)
    sala(-46, -41, -33, -31, KT, 6.7, 'laje', 'parede', 'tabua', 'parede_m'); sala(-45, -31, -41, -28, kPor, 6.1, 'laje', 'arenito', 'teto', 'arenito_m')
    mP = lambda x, y, z: 'arenito' if y < 6. else 'lasca'
    sala(-70, -28, -41, -5, KP, 10., 'piso', mP, None, 'arenito_m', aberto=True); sala(-68, -26, -43, -7, KP, 10., 'areia2', mP, None, 'arenito_m', aberto=True)
    sala(-41, -19, -35, -14, KP, 5.4, 'laje', 'arenito', 'teto', 'arenito_m')                                                      # onde o Montador espera
    sala(-75, -19, -70, -15, kPas, lambda x, z: kPas(x, z) + 3.4, 'laje', 'parede', 'teto', 'parede_m')
    teC = lambda x, z: 5.2 - 1.9 * (abs(z + 17) / 9) ** 2.2
    sala(-92, -26, -75, -8, KC, teC, 'laje', 'parede', 'teto', 'parede_m'); sala(-89, -23, -78, -13, KF, teC, 'cascalho', 'limo', 'teto'); sala(-88, -13, -78, -11, kRam, teC, 'laje', 'limo', 'teto')
    for k in range(4): sala(-91 + 4 * k, -29, -88 + 4 * k, -26, KC, KC + 2.5, 'cascalho', 'limo', 'teto')                         # jaulas
    sala(-86, -8, -84, -7, KC, KC + 2.4, 'laje', 'parede', 'teto'); sala(-88, -7, -81, -3, KC, KC + 3.1, 'tabua', 'reboco', 'tabua', 'parede_m') # quarto do tratador
    sala(-58, -5, -54, -4, KP, 5., 'laje', 'arenito', 'teto', 'arenito_m')
    sala(-68, -4, -44, 0, KP, 4.95, 'tabua', 'parede', 'tabua', 'parede_m'); sala(-68, 0, -44, 9, KP, kTet, 'tabua', 'parede', 'tabua', 'parede_m'); sala(-68, 0, -44, 5, KP, kTet, 'leque', 'parede', 'tabua', 'parede_m')
    for i in range(-67, -45): ABRE['can', i, 0, 0, -1] = (KL, 7.7)
    for j in (6, 7): ABRE['can', -68, j, -1, 0] = (KP, 3.8)
    for j in VAO_J: ABRE['can', -70, j, -1, 0] = (6.05, 7.9)
    for i in range(-66, -56): ABRE['can', i, -28, 0, -1] = (KL, 8.3)
    for j in (-33, -32): ABRE['can', -46, j, -1, 0] = (KT, 5.2)
elif ETAPA == 'k_alto':
    sala(-72, 6, -69, 10, KP, 4.6, 'laje', 'parede', 'teto', 'parede_m'); sala(-69, 6, -68, 8, KP, 4.2, 'laje', 'parede', 'teto', 'parede_m'); sala(-72, -1, -69, 6, kSob, lambda x, z: kSob(x, z) + 3.3, 'laje', 'parede', 'teto', 'parede_m')
    for j in (6, 7): ABRE['can2', -69, j, 1, 0] = (KP, 3.8)
    sala(-73, -4, -69, -1, KL, 8.4, 'tabua', 'parede', 'tabua', 'parede_m'); sala(-69, -4, -44, 0, KL, 8.4, 'tabua', 'tabua2', 'tabua')
    for i in range(-67, -45): ABRE['can2', i, -1, 0, 1] = (KL, 7.7)
    sala(-73, -30, -70, -4, KL, 8.4, 'tabua', 'arenito', 'tabua', 'arenito_m')
    for j in VAO_J: ABRE['can2', -71, j, 1, 0] = (6.05, 7.9)
    sala(-73, -33, -55, -30, KL, 8.7, 'xadrez', 'arenito', 'tabua', 'arenito_m'); sala(-66, -30, -56, -28, KL, 8.7, 'xadrez', 'arenito', 'tabua', 'arenito_m')
    for i in range(-66, -56): ABRE['can2', i, -29, 0, 1] = (KL, 8.3)
    sala(-55, -33, -46, -31, kVol, lambda x, z: kVol(x, z) + 3.2, 'laje', 'arenito', 'teto', 'arenito_m')
    for j in (-33, -32): ABRE['can2', -47, j, 1, 0] = (KT, 5.2)
elif ETAPA == 'k_coisas':
    q = np.random.default_rng(1212); LAMP = (1., .60, .26); AZ = (.42, .62, .80); H2 = 'tabua2'
    degXf(-33, -31, -54.6, -47.4, kVol, 13); degXf(-19, -15, -70.6, -74.6, kPas, 9); degXf(-13, -11, -78.6, -86.2, kRam, 12); degZ(-37, -33, -49., -41.6, kEsc, 12); degZ(-45, -41, -31., -28.4, kPor, 6); degZ(-72, -69, 5.6, -.8, kSob, 18)
    # ---------------- a porta na Casa da Guarda e a entrada
    moldura(-31.05, -51.5, 3., KE, 1.7, 'z', p=.55, s=.30); moldura(-35., -50., 4., KE, 1.9, p=.4, s=.0 + .3); moldura(-35, -41.05, 4., KT, 2., p=.5, s=.35)
    tocha(-36.95, 7.1, -51.5, np.pi / 2, r=7.5); tocha(-33.05, 5.4, -45.2, -np.pi / 2, r=7); [carta((-36.93, kEsc(0, z) + 2.9, z), .9, 1.8, np.pi / 2, 'estandarte') for z in (-47.6, -43.6)]
    # ---------------- arreios: selas em cavaletes, freios pendurados, uma armadura de cavalo sem cavalo
    def cavalete(x, z, a, y=KT, sela=1):
        M = ry(a); t = np.array([x, y, z]); p = lambda u, v, w: M @ [u, v, w] + t
        for w in (-.5, .5): [pau(p(s * .32, 0, w), p(0, .92, w), .045, H2, 4) for s in (-1, 1)]; pau(p(-.2, .34, w), p(.2, .34, w), .03, H2, 4)
        pau(p(0, .94, -.75), p(0, .94, .75), .08, 'tronco', 6)
        if sela:
            Q, U = [], []; f = lambda i, j: p(np.sin((j / 8 - .5) * 3.0) * (.30 + .05 * abs(i - 2)), 1.03 + np.cos((j / 8 - .5) * 3.0) * .19 - .0 + .09 * ((i - 2) / 2) ** 2 - .12 * abs(j / 8 - .5) * 2, (i - 2) * .16)
            for i in range(4):
                for j in range(8): Q.append([f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)]); U.append([[i * .2, j * .12], [(i + 1) * .2, j * .12], [(i + 1) * .2, (j + 1) * .12], [i * .2, (j + 1) * .12]])
            quads(Q, U, 'couro', col=False, g='duplo'); [pau(p(s * .33, .95, .02), p(s * .35, .45, .06), .018, 'couro', 3) for s in (-1, 1)]; [torno([(.07, -.02), (.09, 0), (.07, .02)], 7, *p(s * .35, .40, .06), 'ferrugem', col=False) for s in (-1, 1)]
    for x, z, a in ((-38.4, -38.6, 0.), (-40.6, -38.6, .06), (-42.8, -38.6, -.04), (-38.4, -35.4, 0.), (-40.6, -35.4, .1)): cavalete(x, z, a, sela=1)
    cavalete(-42.8, -35.3, .5, sela=0); caixa((-39.6, KT, -37.1), (-37.2, KT + .02, -36.9), H2) if False else None
    def freio(x, y, z, a): # rédeas e bridão num gancho
        M = ry(a); p = lambda u, v, w: M @ [u, v, w] + np.array([x, y, z]); pau(p(0, 0, 0), p(0, .04, .16), .03, 'ferrugem', 4); L = [p(.11 * np.sin(k / 8 * 6.283), -.42 - .40 * np.cos(k / 8 * 6.283 + 0) * (1 if True else 1), .10) for k in range(9)]; [pau(L[k], L[k + 1], .014, 'couro', 3) for k in range(8)]; torno([(.05, -.015), (.065, 0), (.05, .015)], 7, *p(0, -.80, .10), 'ferrugem', col=False)
    for k in range(6): freio(-45.95, KT + 2.5, -40.2 + k * 1.05, np.pi / 2)
    for k in range(5): freio(-45. + k * 1.3, KT + 2.5, -40.95, 0)
    caixa((-45.96, KT + 2.46, -40.8), (-45.88, KT + 2.62, -34.), H2, 1.4, col=False); caixa((-45.8, KT + 2.46, -40.96), (-38.2, KT + 2.62, -40.88), H2, 1.4, col=False)
    for x in (-42.6, -38.2, -35.): pau((x, 6.35, -40.95), (x, 6.35, -31.05), .15, H2, 4)
    for z in (-38.2, -34.4): objeto('lampiao', (-40.4 if z < -36 else -36.4, 4.9, z), e=1.2, col=False, luz=2.4); pau((-40.4 if z < -36 else -36.4, 5.4, z), (-40.4 if z < -36 else -36.4, 6.5, z), .014, 'corda', 3); luz(-40.4 if z < -36 else -36.4, 4.8, z, LAMP, 11., 2.4, 1); CHAMA.append(dict(t='brasa', p=[-40.4 if z < -36 else -36.4, 5.1, z], s=.16))
    prop('mesa', -34.3, -33.2, 1.57, 1.7, y=KT + 2.); prop('banco', -35.5, -33.2, .3, 1., y=KT + 1.5); prop('barril', -33.6, -40.3, 0, 1., y=KT + 1.5) if False else None; prop('caixa2', -45.2, -31.8, .1, 1.2, y=KT + 2) if False else None; prop('caixa', -38.4, -31.7, .1, 1.7, y=KT + 2); prop('barris', -33.9, -36.2, 1.4, 1., y=KT + 2)
    moldura(-43, -31.05, 4., KT, 1.9, p=.5, s=.35); moldura(-43, -28.0, 4., KP, 2.6, p=.7, s=.45); moldura(-46.02, -32., 2., KT, 1.9, 'z', p=.4, s=.3); luz(-43, 4.2, -29.4, LUA, 7, .8)
    # ---------------- PÁTIO: céu aberto, estátua do rei sem o rei, tribuna em cima, galeria a oeste
    CX, CZ_ = -55.5, -16.5; ST = dict(np.load(INT + '/estcav.npz')); eS = 2.05; Ms = ry(-2.45); yS = KP + 1.75
    torno([(3.3, 0), (3.3, .22), (2.9, .22), (2.9, .46), (2.5, .46), (2.5, .62)], 8, CX, KP - .02, CZ_, 'arenito_m'); torno([(2.1, .60), (2.1, .82), (1.85, .92), (1.75, 1.45), (2.0, 1.60), (2.0, 1.78), (0, 1.78)], 8, CX, KP - .02, CZ_, 'arenito')
    Vs = ST['v'] * eS; Vs = Vs - [0, (ST['casco'][:, 1].min() - .02) * eS * 0 + Vs[:, 1].min(), 0]; Nz = nsuave(Vs, ST['f']); T3 = Vs[ST['f']]; Ng = np.abs(np.cross(T3[:, 1] - T3[:, 0], T3[:, 2] - T3[:, 0])).argmax(1); Uv = np.where((Ng == 0)[:, None, None], T3[:, :, [2, 1]], np.where((Ng == 1)[:, None, None], T3[:, :, [0, 2]], T3[:, :, [0, 1]])) / 1.6 * [1, -1]
    poe(T3 @ Ms.T + [CX, yS, CZ_], Uv, 'bronze', Nz[ST['f']] @ Ms.T, col=False); caixa((-1.0, 0, -1.6), (1.0, 6.2, 1.8), 'laje', 9, M=Ms, t=(CX, yS, CZ_), g='invisivel')
    sl = ST['sela'] * eS - [0, (ST['v'] * eS)[:, 1].min(), 0]; G_ = ST['G']; pS = lambda u, v, w: Ms @ (sl + G_ @ (np.array([u, v, w]) * eS)) + [CX, yS, CZ_]
    for s in (-1, 1): pau(pS(s * .06, .26, .0), pS(s * .30, .06, .12), .20, 'bronze', 7); pau(pS(s * .30, .06, .12), pS(s * .30, -.34, .02), .15, 'bronze', 7); pau(pS(s * .30, -.33, -.03), pS(s * .30, -.36, .16), .13, 'bronze', 6) # só as pernas do cavaleiro: o resto foi arrancado
    pau(pS(0, .20, -.02), pS(.03, .46, -.08), .36, 'bronze', 7); pau(pS(.03, .44, -.08), pS(.05, .53, -.10), .27, 'ferrugem', 6)
    objeto('busto', (CX + 3.9, KP - .25, CZ_ + 3.4), ry(2.2) @ rx(-.5) @ rz(1.1), 3.0); entulho(CX + 3.0, CZ_ + 4.5, KP, 5, .7) # a cabeça dele, no chão, de cara na areia
    FEIXE.append(dict(p=[CX, KP, CZ_], h=15, r0=2.6, r1=4.4, c=LUA)); luz(CX - 1, 9.2, CZ_ + 2, LUA, 17, 1.6); luz(CX, 3.2, CZ_ - 5, AZ, 10, .5)
    for x in range(-70, -41, 1): # beiral de telha em volta do pátio
        for z, a in ((-28., 1), (-5., -1)): quads([[[x, 9.4, z + a * .75], [x + 1, 9.4, z + a * .75], [x + 1, 10.7, z - a * .6], [x, 10.7, z - a * .6]][::a]], [[[x / 2, .7], [(x + 1) / 2, .7], [(x + 1) / 2, 0], [x / 2, 0]][::a]], 'telha', col=False, g='duplo')
    for z in range(-28, -5, 1):
        for x, a in ((-70., -1), (-41., 1)): quads([[[x - a * .75, 9.4, z], [x - a * .75, 9.4, z + 1], [x + a * .6, 10.7, z + 1], [x + a * .6, 10.7, z]]], [[[z / 2, .7], [(z + 1) / 2, .7], [(z + 1) / 2, 0], [z / 2, 0]]], 'telha', col=False, g='duplo')
    torre(-49., 9., -36., 3.0, 13, g='longe', jan=2, seed=61); torre(-79., 8., -34., 3.6, 17, 9, g='longe', jan=1, seed=62); torre(-38., 9., 3., 2.4, 11, g='longe', jan=1, seed=63)
    # cerca de madeira do picadeiro (quebrada em três lugares) e argolas de prender cavalo
    def cerca(a, b, y=KP): 
        a, b = np.array(a, float), np.array(b, float); c = np.linalg.norm(b - a); n = max(1, round(c / 2.2)); P_ = [a + (b - a) * k / n for k in range(n + 1)]
        for p in P_: pau((p[0], y - .1, p[1]), (p[0] + q.uniform(-.04, .04), y + 1.12, p[1] + q.uniform(-.04, .04)), .085, 'tronco', 5)
        for u, v in zip(P_[:-1], P_[1:]):
            for h in (.48, .92):
                if q.random() < .10: continue
                pau((u[0], y + h + q.uniform(-.05, .05), u[1]), (v[0], y + h + q.uniform(-.05, .05), v[1]), .055, H2, 4)
        m = (a + b) / 2; an = np.arctan2(b[0] - a[0], b[1] - a[1]); caixa((-.08, 0, -c / 2), (.08, 1.15, c / 2), 'laje', 9, M=ry(an), t=(m[0], y, m[1]), g='invisivel')
    for a, b in (((-66.8, -9.2), (-60.4, -9.2)), ((-51.6, -9.2), (-45.6, -9.2)), ((-44.4, -10.4), (-44.4, -12.6)), ((-44.4, -20.6), (-44.4, -24.0)), ((-47.6, -25.0), (-54.6, -25.0)), ((-66.8, -10.6), (-66.8, -13.4)), ((-66.8, -20.6), (-66.8, -24.2))): cerca(a, b)
    for x, z, a in ((-41.05, -24., -np.pi / 2), (-41.05, -10., -np.pi / 2), (-64., -5.05, np.pi), (-48., -5.05, np.pi), (-69.95, -10., np.pi / 2), (-69.95, -24., np.pi / 2)): tocha(x, 3.4, z, a, r=9.5, i=1.8)
    for x in (-62.4, -51.): carta((x, 5.0 if x > -55 else 5.0, -27.93), 1.5, 3.2, 0, 'estandarte', nx=2, ny=3) if x > -56 else None
    for x in (-68.2, -66.6): carta((x, 7.6, -27.92), 1.0, 2.4, 0, 'estandarte', nx=1, ny=2) if False else None
    [carta((-41.08, 8.4, z), 1.5, 3.4, -np.pi / 2, 'estandarte', nx=2, ny=3) for z in (-22.2, -11.2)]
    # cocho com água parada e feno
    for x, z, a in ((-47.6, -6.3, 0.), (-68.6, -8.6, np.pi / 2)): M = ry(a); [caixa(A_, B_, 'arenito_m', 1.4, M=M, t=(x, KP, z)) for A_, B_ in (((-1.5, 0, -.42), (1.5, .30, .42)), ((-1.5, .30, -.42), (1.5, .72, -.28)), ((-1.5, .30, .28), (1.5, .72, .42)), ((-1.5, .30, -.28), (-1.34, .72, .28)), ((1.34, .30, -.28), (1.5, .72, .28)))]
    def feno(x, z, y, r=.9, h=.7, col=True): torno([(r, -.05), (r * .92, h * .35), (r * .62, h * .78), (r * .2, h), (0, h)], 9, x, y, z, 'canil_feno', uv=(1.2, 1.2), col=col)
    def fardo(x, z, y, a, e=1.): caixa((-.55 * e, 0, -.32 * e), (.55 * e, .48 * e, .32 * e), 'canil_feno', 1.2, M=ry(a), t=(x, y, z), uv=1.2); [caixa((s * .28 * e - .015, -.005, -.325 * e), (s * .28 * e + .015, .485 * e, .325 * e), 'corda', 2, M=ry(a), t=(x, y, z), col=False) for s in (-1, 1)]
    feno(-43.0, -6.6, KP, 1.1, .8); fardo(-45.0, -6.2, KP, .2); fardo(-44.7, -6.0, KP + .48, 1.1, .9)
    # carroça tombada: deixa um canto coberto no pátio
    tM = np.array([-65.2, KP, -25.6]); Mc = ry(.5) @ rz(1.12); [caixa(A_, B_, H2, 1.2, M=Mc, t=tM + [0, .9, 0]) for A_, B_ in (((-.75, -.05, -1.3), (.75, .03, 1.3)), ((-.78, .0, -1.3), (-.70, .5, 1.3)), ((.70, .0, -1.3), (.78, .5, 1.3)))]
    for w in (-.6,): 
        for k in range(10): a0, a1 = k * .6283, (k + 1) * .6283; pau(tM + ry(.5) @ [.9 + .62 * np.sin(a0) * .35, .75 + .62 * np.cos(a0), w + .62 * np.sin(a0)], tM + ry(.5) @ [.9 + .62 * np.sin(a1) * .35, .75 + .62 * np.cos(a1), w + .62 * np.sin(a1)], .045, 'tabua', 4)
    # tribuna: balaustrada, trono de caça, dossel
    balaustre((-65.9, -28.15), (-56.1, -28.15), KL, .9); balaustre((-67.0, -.12), (-45.2, -.12), KL, .95, 'tabua2')
    for x in (-66.3, -55.7): torno([(.34, 0), (.34, .2), (.24, .34), (.22, 2.9), (.34, 3.15)], 8, x, KL, -27.7, 'arenito', col=False) if False else None
    M0 = np.eye(3); xT, zT = -61., -31.9; caixa((xT - .62, KL, zT - .45), (xT + .62, KL + .48, zT + .45), H2, 1.2); caixa((xT - .66, KL + .48, zT - .52), (xT + .66, KL + 2.1, zT - .38), 'tabua', 1.2); caixa((xT - .5, KL + .48, zT - .36), (xT + .5, KL + .60, zT + .42), 'veludo', 1.2, col=False); [caixa((xT + s * .60 - .07, KL + .48, zT - .4), (xT + s * .60 + .07, KL + .82, zT + .42), H2, 1.2, col=False) for s in (-1, 1)]; [objeto('chifre', (xT + s * .42, KL + 2.0, zT - .40), rz(-s * .6), 1.3, col=False) for s in (-1, 1)]
    caixa((-63.6, KL, -30.6), (-58.4, KL + .03, -29.9), 'tapete', 1.4) if False else None; carta((-61., 8.55, -32.9), 3.0, 2.6, 0, 'estandarte', nx=2, ny=2); [tocha(x, 7.4, -32.95, 0, r=8.5) for x in (-65., -57.2)]; tocha(-72.95, 7.2, -31.4, np.pi / 2, r=7.5); tocha(-46.6, 5.0, -32.95, 0, r=5.5, i=1.1); prop('mesa', -58.3, -31.8, .1, 1.4, y=KL + 2); objeto('taca', (-58.3, ch(-58.3, -31.8, KL + 2), -31.7), e=1.) if False else None
    # galeria de servir: cabeças de caça na parede
    for z in (-26.2, -21.2, -16.2, -11.2): objeto('chifre', (-72.9, 7.4, z), ry(np.pi / 2), 2.0, col=False); caixa((-73, 6.9, z - .28), (-72.93, 7.5, z + .28), 'tabua', 1.2, col=False)
    tocha(-72.95, 7.2, -23.7, np.pi / 2, r=7.5); tocha(-72.95, 7.2, -8.7, np.pi / 2, r=7.5); prop('barris', -72.3, -28.2, .4, .9, y=KL + 2); prop('caixa', -72.4, -13.6, .2, 1.6, y=KL + 2)
    # portão do Montador e o escuro atrás dele
    moldura(-41.05, -16.5, 5., KP, 2.4, 'z', p=.6, s=.5); luz(-37.4, 3.4, -16.5, (.30, .52, .60), 7.5, .9); fardo(-35.7, -14.7, KP, 1.5); prop('caixa2', -35.8, -18.4, .3, 1.2, y=KP + 2)
    # portais
    moldura(-70.05, -17., 4., KP, 1.8, 'z', p=.6, s=.4); moldura(-75.0, -17., 4., KC, 1.9, 'z', p=.5, s=.4); moldura(-56., -5.0, 4., KP, 2.3, p=.7, s=.45); moldura(-56., -4.0, 4., KP, 2.3, p=.4, s=.4) if False else None
    objeto('leao', (-56., 5.6, -5.05), ry(np.pi), 3.4, col=False); objeto('leao', (-69.95, 5.2, -17.), ry(np.pi / 2), 3.0, col=False) if False else None
    # ---------------- CANIL: jaulas, correntes, fosso com ossos e o prato de pedra do rei
    for k in range(4): x = -89.5 + 4 * k; carta((x, KC + 2.5, -26.02), 3.0, 2.5, 0, 'grade', col=(k != 2), nx=2, ny=2); luz(x, KC + 1.2, -27.6, MAR if k % 2 else (.55, .30, .16), 3.4, .45); feno(x + .5, -28., KC, .8, .3, False); caixa((x - 1.6, KC + 2.42, -26.14), (x + 1.6, KC + 2.66, -25.94), 'ferrugem', 1.6, col=False)
    balaustre((-78., -18.8), (-78., -22.9), KC, .85) if False else None
    for a, b in (((-77.9, -22.9), (-77.9, -13.2)), ((-88.9, -23.1), (-78.1, -23.1)), ((-89.1, -13.2), (-89.1, -22.9)), ((-87.9, -10.9), (-78.2, -10.9))): # grade baixa de ferro em volta do fosso: dá para ver tudo, não dá para cair sem querer
        a, b = np.array(a), np.array(b); c = np.linalg.norm(b - a); n = int(c / .8); [pau((*(a + (b - a) * k / n)[:1], KC - .05, (a + (b - a) * k / n)[1]), (*(a + (b - a) * k / n)[:1], KC + .95, (a + (b - a) * k / n)[1]), .028, 'ferrugem', 4) for k in range(n + 1)]; [pau((a[0], KC + h, a[1]), (b[0], KC + h, b[1]), .032, 'ferrugem', 4) for h in (.5, .95)]; barreira(a, b, KC, 1.0)
    for x, z in ((-89.0, -23.0), (-78.0, -23.0), (-89.0, -10.6), (-78.0, -10.0)): coluna(x + (-.25 if x < -80 else .25), z + (-.25 if z < -20 else .5), KC, 3.4 if z < -20 else 3.3, .42)
    arco((-83.5, -25.9), (-83.5, -8.1), 3.0, 1.6, .5, .55, n=12)
    for x, y0 in ((-86.2, .4), (-81.2, 1.2), (-83.8, -.4)): carta((x, 4.9, -18. + (x + 84) * .5), .30, 4.9 - y0, .5, 'corrente', 1, max(1, (4.9 - y0) / 1.05)); torno([(.02, -.16), (.13, -.10), (.10, .03), (.02, .06)], 6, x, y0, -18. + (x + 84) * .5, 'ferrugem', col=False)
    torno([(1.25, 0), (1.25, .30), (1.02, .34), (.92, .16), (0, .12)], 12, -84.6, KF, -18.6, 'arenito_m'); torno([(.90, .14), (0, .20)], 12, -84.6, KF, -18.6, 'sangue_', col=False) if False else None
    for k in range(34): x, z = q.uniform(-88.4, -78.6), q.uniform(-22.4, -13.6); a = q.uniform(0, 6.28); L_ = q.uniform(.18, .55); ossinho((x, KF + .04, z), (x + L_ * np.sin(a), KF + .05 + q.uniform(0, .05), z + L_ * np.cos(a)), q.uniform(.016, .034))
    for x, z, a, e in ((-84.9, -18.3, .4, 1.2), (-84.3, -18.9, 2., 1.1), (-86.8, -21.3, 1.1, 1.), (-80.1, -14.6, 4., 1.1), (-79.4, -20.8, 5., 1.), (-84.2, -18.2, 3.6, 1.)): caveira(x, KF + (.18 if abs(x + 84.6) < 1 else .02), z, a, e, .3)
    for x, z, a in ((-88.95, -18., np.pi / 2), (-83.5, -22.95, 0.), (-78.05, -18.5, -np.pi / 2)): # bocas fechadas por onde soltavam os cães
        M = ry(a); caixa((-1.05, 0, -.02), (1.05, 1.75, .02), 'laje', 2, M=M, t=(x, KF, z), luz=.05, col=False); carta(np.array([x, KF + 1.75, z]) + M @ [0, 0, .06], 2.1, 1.75, a, 'grade'); caixa((-1.25, 1.72, -.1), (1.25, 2.0, .16), 'arenito_m', 1.4, M=M, t=(x, KF, z), col=False)
    tocha(-91.95, 1.6, -17, np.pi / 2, r=10, i=1.8); tocha(-75.05, 1.7, -22.6, -np.pi / 2, r=9); tocha(-75.05, 1.7, -11.4, -np.pi / 2, r=9); tocha(-88.6, -1.6, -13.05 + .0, np.pi, r=7.5, i=1.5) if False else None; luz(-83.5, 1.6, -18, (.9, .55, .30), 13, 2.2); luz(-83.5, -1.8, -18, (.6, .36, .24), 8, .9)
    for x, z, n_, a, e in ((-76., -25., 'barril', 0, 1.), (-90.9, -9.2, 'caixa', .3, 1.7), (-89.6, -8.9, 'balde', 0, 1.2), (-76., -9., 'caixa2', .2, 1.3)): prop(n_, x, z, a, e, y=KC + 2)
    # quarto do tratador: cama curta, apitos na parede, coleiras com nome
    moldura(-85, -7.05, 2., KC, 1.6, p=.4, s=.3); caixa((-87.8, KC, -4.6), (-86.0, KC + .40, -3.2), H2, 1.2); caixa((-87.7, KC + .40, -4.5), (-86.1, KC + .54, -3.3), 'linho', 1.2); prop('mesa', -82., -3.9, 0., 1.5, y=KC + 2); objeto('lampiao', (-82.2, ch(-82.2, -3.9, KC + 2), -3.9), e=.9, col=False); luz(-82.4, KC + 1.7, -4.6, LAMP, 6.5, 1.5, 1); CHAMA.append(dict(t='brasa', p=[-82.2, ch(-82.2, -3.9, KC + 2) + .2, -3.9], s=.14)); prop('banco', -82.6, -5.0, .3, 1., y=KC + 1.5)
    for k in range(9): x = -87.4 + k * .52; torno([(.10, -.02), (.12, 0), (.10, .02)], 8, x, KC + 1.62 - .12 * (k % 2), -6.90, 'couro', col=False) if x < -86.2 or x > -83.8 else None
    # ---------------- CAVALARIÇA: baias dos dois lados, corredor de pedra, palheiro em cima
    def baia(x, z0, z1, y=KP, h=1.5): caixa((x - .07, y, min(z0, z1)), (x + .07, y + h, max(z0, z1)), H2, 1.3); zf = z1; torno([(.13, 0), (.13, h + .25), (.19, h + .35), (.12, h + .55), (0, h + .6)], 6, x, y, zf, 'tronco')
    for x in (-64., -60., -52., -48.): baia(x, -4., -.3)
    for x in (-60., -56., -52., -48.): baia(x, 9., 5.3)
    for x, z, s in ((-66., -.3, 1), (-50., -.3, 1), (-58., 5.3, -1), (-50., 5.3, -1)): [caixa((x - 1.85, KP + h, z - .05), (x - .1, KP + h + .12, z + .05), H2, 1.4) for h in (.5, 1.1)] # meia porteira
    for x, z in ((-66.2, -2.4), (-62.4, -1.9), (-50.4, -2.4), (-46.2, -2.6), (-62.6, 7.4), (-58.2, 7.2), (-54.2, 7.6), (-46.4, 7.2)): feno(x, z, KP, q.uniform(.8, 1.2), q.uniform(.25, .5), False)
    for x, z in ((-67.6, -3.7), (-63.7, -3.7), (-51.7, -3.7), (-47.7, -3.7), (-59.7, 8.7), (-55.7, 8.7), (-47.7, 8.7)): caixa((x, KP + .55, z - .22), (x + 1.3, KP + .95, z + .22), 'arenito_m', 1.4)
    for x in (-66.6, -60., -53.4, -46.8):
        pau((x, kTet(x, 0) - .35, .1), (x, 8.55, 2.5), .15, H2, 4); pau((x, 8.55, 2.5), (x, kTet(x, 8.9) - .2, 8.9), .15, H2, 4); pau((x, 6.6, .05), (x, 6.6, 8.9), .15, H2, 4); pau((x, 6.6, 2.5), (x, 8.5, 2.5), .12, H2, 4)
        objeto('lampiao', (x, 5.0, 2.5), e=1.2, col=False, luz=2.4); pau((x, 5.5, 2.5), (x, 6.6, 2.5), .014, 'corda', 3); luz(x, 4.9, 2.5, LAMP, 11.5, 2.3, 1); CHAMA.append(dict(t='brasa', p=[x, 5.2, 2.5], s=.16))
    for x in (-68., -60., -52., -44.): pau((x + .1 if x < -60 else x - .1, KP, .05), (x + .1 if x < -60 else x - .1, 5.1, .05), .16, 'tronco', 6) if x not in (-60., -52.) else None
    luz(-44.6, 4.6, 6.4, LUA, 8, 1.1); caixa((-44.06, 4.2, 5.8), (-44.02, 5.4, 7.2), 'laje', 2, luz=3.4, col=False); [pau((-44.1, 4.2, z), (-44.1, 5.4, z), .025, 'ferrugem', 4) for z in (6.1, 6.5, 6.9)] # janela alta com luar
    objeto('cavalo_', (0, 0, 0)) if False else None
    for x, z, n_, a, e in ((-45., 4., 'barris', 1.2, 1.), (-67.2, 1.4, 'barril', 0, 1.), (-66.9, 4.8, 'balde', 0, 1.2), (-46.6, .9, 'caixa2', .2, 1.3)): prop(n_, x, z, a, e, y=KP + 2)
    tocha(-71.95, 3.3, 8., np.pi / 2, r=6.5); tocha(-69.05, 6.3, 2.2, -np.pi / 2, r=6.5); moldura(-68.05, 7., 2., KP, 1.8, 'z', p=.4, s=.3)
    # arreios de guerra pendurados nas baias, um cavalo que ninguém tirou dali (só ossos) e uma ferradura gigante sobre a porta
    for x, z, a in ((-64., -3.9, 0.), (-56., -3.95, 0.), (-52., 8.95, np.pi), (-44.05, 2.6, -np.pi / 2)): freio(x + 1.2 * np.cos(a), KP + 2.4, z + (0 if abs(a) != np.pi / 2 else .8), a); freio(x + 1.8 * np.cos(a), KP + 2.3, z, a) if abs(a) != np.pi / 2 else None
    bz = np.array([-54.2, KP + .10, 7.2]); esp_ = [bz + [-1.5 + .28 * k, .10 + .05 * np.sin(k), .10 * np.sin(k * .7)] for k in range(12)]; [ossinho(esp_[k], esp_[k + 1], .055) for k in range(11)]
    for k in range(2, 9):
        for s in (-1, 1): c0 = esp_[k]; ossinho(c0, c0 + [.04, .34, s * .26], .028); ossinho(c0 + [.04, .34, s * .26], c0 + [.10, .62 if s < 0 else .30, s * .36], .024)
    for x, z, a in ((-55.5, 6.5, .5), (-55.3, 7.8, 2.6), (-52.6, 6.4, .8), (-52.4, 8.0, 2.2)): ossinho((x, KP + .08, z), (x + .55 * np.sin(a), KP + .08, z + .55 * np.cos(a)), .04); ossinho((x + .55 * np.sin(a), KP + .08, z + .55 * np.cos(a)), (x + .9 * np.sin(a + .7), KP + .06, z + .9 * np.cos(a + .7)), .032)
    HZ = json.load(open(AQUI + '/../dados/feras.json')) if False else None; torno([(.0, 0), (.13, .02), (.17, .30), (.11, .62), (.07, .66), (0, .67)], 7, 0, 0, 0, 'osso', col=False) if False else None; pau(bz + [1.65, .18, .05], bz + [2.15, .10, .30], .13, 'osso', 6); pau(bz + [2.10, .10, .28], bz + [2.42, .06, .46], .085, 'osso', 6)
    # palheiro: fardos, uma escada quebrada, o vão que só se passa com o salto
    for x, z, a in ((-66.6, -3.2, .1), (-65.4, -3.4, -.1), (-66.1, -3.3, 1.5), (-58.4, -3.3, .3), (-57.1, -3.4, 0), (-49.6, -3.3, .2), (-46.0, -3.4, 1.6), (-46.1, -2.4, 1.4)): fardo(x, z, KL + (.48 if a == 1.5 else 0), a)
    feno(-62.2, -2.6, KL, 1.2, .8); feno(-52.6, -2.7, KL, 1.4, .9); luz(-56., 7., -2., LAMP, 7, .7); luz(-47., 6.6, -2., LUA, 6, .8)
