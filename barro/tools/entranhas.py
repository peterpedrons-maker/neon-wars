# AS ENTRANHAS: o caminho comprido entre a Goela da Maré e o Salão das Lanternas. Não roda sozinho: mundo.py executa em etapas.
#   'e_campo': cavernas (campo de distância)   'e_celas'/'e_min2': mina e vila em alvenaria   'e_coisas': tudo que está em cima   'e_agua': lagos   'e_conchas': descansos
# A pedra vai virando construção: GARGANTAS (só rocha) -> JARDIM CEGO (cogumelos gigantes) -> MINA DE SAL (escoras, trilhos) -> VILA DOS SALINEIROS (casas) -> Salão das Lanternas.
JX, JZ, JR = 80., -10., 16.                                              # centro e raio do Jardim Cego
def pisoJ(x, z): # chão do jardim: fundo com lago e um anel alto em volta, que desce pelo norte
    dx, dz = x - JX, z - JZ; r = np.hypot(dx, dz); an = np.degrees(np.arctan2(dx, -dz)) # 0 norte, 90 leste, -90 oeste
    alto = np.where((an > -90) & (an <= 30), -11.4 - 4.6 * lim((an + 90) / 112), np.where((an > 30) & (an < 118), -16., -11.4)); fundo = -16. - 1.25 * lim(1.2 - np.hypot(x - 81.5, z + 6.5) / 6.2) + .25 * suave(4, 9, np.abs(x - 81.5))
    return fundo + (alto - fundo) * suave(10.9, 12.2, r)
if ETAPA == 'e_campo':
    TR2 = [((14.5, .7, -19.5), (20.6, 1.45, -18.6), 1.7, 3.1), ((20.6, 1.45, -18.6), (26, -1.3, -17.4), 1.7, 3.2), ((26, -1.7, -17.2), (33, -3, -13), 4.4, 6.2),                      # Sala das Costelas
           ((34, -3.1, -11), (38.4, -4.7, -4.5), 1.8, 3.3), ((40, -5.4, -1.2), (48, -6, -.8), 5.4, 9.2),                                                                              # O Escaler (barco preso)
           ((33.5, -2.9, -14.5), (41, -1.3, -16.2), 1.55, 2.9), ((41, -1.3, -16.2), (48.4, -1.2, -11.6), 1.6, 2.9), ((48.4, -1.2, -11.6), (48.8, -1.7, -5.6), 1.6, 3.0),                # galeria de cima
           ((50, -6.1, .2), (56, -8, -2.6), 1.8, 3.3), ((56, -8, -2.6), (57, -10.2, -9.4), 1.8, 3.4), ((57, -10.6, -11.6), (55.6, -10.6, -16.6), 5.2, 6.6),                             # ninho da mãe
           ((56, -8, -2.6), (62, -8.6, 1.6), 1.45, 2.7), ((62, -8.6, 1.6), (69.4, -9.4, .2), 1.5, 2.9),                                                                                # janela para o jardim
           ((60, -10.8, -14.6), (66.5, -11.4, -11.4), 1.9, 3.5), ((87.6, -16, -18), (92, -16, -27.4), 2.5, 4.0), ((93, -16, -7.2), (98.6, -15.7, -5.4), 3.9, 4.8),                      # saída para a mina, acampamento
           ((18.5, 1.6, -29.4), (27.6, 1.5, -28.6), 1.55, 3.0),
           ((92.4, -16, -17.0), (98.2, -16.7, -17.5), 2.0, 3.8), ((98.2, -16.7, -17.5), (105.6, -17.3, -14.4), 2.0, 3.8), ((113, -17.4, -12.5), (115.4, -17.4, -12.5), 9.7, 10.4), ((112.2, -17.4, -20), (109.5, -16, -29.4), 2.0, 3.8)] # sempre no fim: a passagem das raízes, o NINHO DA MÃE (grande e sem nada no meio) e a saída para o alto do poço da mina                                                                                                                        # da vila para o salão
    POCAS += [(30.8, -16.8, 3.0, .75), (44.6, 1.4, 3.4, .8), (57.8, -17.4, 2.2, .5)]
    def entranhas(P):
        x, y, z = P.T; r = np.hypot(x - JX, z - JZ); R = JR + ruido(np.stack([(x - JX) / np.maximum(r, 1) * 5, y * .5, (z - JZ) / np.maximum(r, 1) * 5], 1), .7, 61) * 2.6 + ruido(P, .95, 62) * .8; topo = -1.9 - 5.4 * (r / 17.) ** 3 + ruido(P * [1, 0, 1], .5, 63) * 1.6
        j = np.minimum(np.minimum((R - r) * .9, y - pisoJ(x, z) + ruido(P * [1, 0, 1], 1.2, 64) * .13), topo - y); return np.maximum(j, capsulas(P, TR2))
    def cortaE(m): x, y, z = m.T; return (x > 89) & (x < 95.6) & (z < -26.05) & (y < -9) | (x > 105) & (x < 114) & (z < -28.05) & (y < -9) | (x > 27.02) & (z < -25) & (z > -33) & (y > -2.5) & (y < 7) # onde a caverna encontra a alvenaria
    naE = lambda o: (o[:, 0] > 27) & (o[:, 2] < 10) & (o[:, 1] < 2.6) & ((o[:, 2] > -48.2) | (o[:, 0] < 62) & (o[:, 1] < -6))
elif ETAPA == 'e_celas':
    PM, PV, PA = -16., -22., -18.                                        # galerias da mina, fundo do poço, sala do capataz
    V1, V2, V3_ = -15., -10.5, -6.                                       # os três andares da vila
    eRN = lambda x, z=0: PM - 6. * lim((x - 100.) / 14.); eRT = lambda x, z=0: PV + 4. * lim((99. - x) / 15.); eRV = lambda x, z=0: PA + 3. * lim((66. - x) / 6.)
    vR1 = lambda x, z=0: V1 + 4.5 * lim((57. - x) / 9.); vR2 = lambda x, z=0: V2 + 4.5 * lim((48. - x) / 9.); vRS = lambda x, z: V3_ + 7.5 * lim((z + 45.) / 15.)
    teH = lambda x, z: -5.6 - 3.2 * (abs(x - 107.) / 12.) ** 2.6; teA = lambda x, z: -8.4 - 2.2 * (abs(z + 39.5) / 7.6) ** 2.4; teV = lambda x, z: -3.6 + (60. - x) * .21 - 2.6 * (abs(z + 36.5) / 10.6) ** 2.6
    k_ = dict(mp='salchao', mw='salparede', mt='salparede')
    def se(*a, **o): sala(*a, **{**k_, **o})
    se(90, -38, 94, -26, PM, lambda x, z: PM + 3.7 - .9 * (abs(x - 92) / 2) ** 2.2); se(94, -37, 96, -33, PM, -12.6)
    se(96, -47, 100, -28, PM, teH); se(100, -47, 118, -31, PV, teH); se(100, -47, 114, -44, eRN, teH); se(100, -31, 118, -28, PM, teH); se(118, -31, 123, -27, PM, -12.7, mp='tabua')
    se(66, -47, 82, -32, PA, teA); se(60, -41, 66, -37, eRV, lambda x, z: eRV(x) + 3.6 - .8 * (abs(z + 39) / 2) ** 2.2)
    mv_ = lambda x, y, z: 'tijsal' if y < (V1 if x > 48 else V2 if x > 39 else V3_) + 3.1 else 'salparede'
    kv = dict(mp='laje', mw=mv_, mt='salparede')
    sala(48, -47, 60, -26, V1, teV, **kv); sala(39, -47, 48, -26, V2, teV, **kv); sala(30, -47, 39, -26, V3_, teV, **kv); sala(48, -29, 57, -26, vR1, teV, **kv); sala(39, -47, 48, -44, vR2, teV, **kv)
    ki = dict(mp='tabua', mw='reboco', mt='tabua', base='parede_m')
    sala(50, -53, 56, -47, V1, lambda x, z: V1 + 5. - 2.2 * (abs(x - 53) / 3) ** 1.6, 'xadrez', 'tijsal', 'teto'); sala(41, -26, 46, -22, V2, V2 + 3., **ki); sala(32, -26, 37, -23, V3_, V3_ + 2.9, **ki)
    sala(27, -47, 30, -27, vRS, lambda x, z: vRS(x, z) + 3.3 - .7 * (abs(x - 28.5) / 1.5) ** 2.2, 'laje', 'tijsal', 'teto')
    def tapaE(cel, di, dj): [FECHA.update({('base', i, j, di, dj), ('base', i + di, j + dj, -di, -dj)}) for i, j in cel]
    tapaE([(i, -47) for i in range(50, 56) if i not in (52, 53)], 0, -1); tapaE([(i, -27) for i in range(41, 46) if i not in (43, 44)], 0, 1); tapaE([(i, -27) for i in range(32, 37) if i not in (34, 35)], 0, 1); tapaE([(30, j) for j in range(-47, -26) if j not in (-47, -46)], -1, 0)
    for j in (-43, -42, -41): ABRE['base', 100, j, -1, 0] = (PV, PV + 3.2); ABRE['base', 81, j, 1, 0] = (PA, PA + 3.2)
    for i in (90, 91, 92, 93): ABRE['base', i, -27, 0, 1] = (PM, PM + 3.05)
    for i in (108, 109, 110): ABRE['base', i, -29, 0, 1] = (PM, PM + 3.2)
    for j in (-30, -29, -28): ABRE['base', 27, j, -1, 0] = (1.5, 4.4)
elif ETAPA == 'e_min2':
    se(82, -43, 100, -40, eRT, lambda x, z: eRT(x) + 3.4 - .6 * (abs(z + 41.5) / 1.5) ** 2.2); se(86, -47, 91, -43, eRT, lambda x, z: eRT(x) + 3.)
    for j in (-43, -42, -41): ABRE['min2', 99, j, 1, 0] = (PV, PV + 3.2); ABRE['min2', 82, j, -1, 0] = (PA, PA + 3.2)
elif ETAPA == 'e_coisas':
    q = np.random.default_rng(606); LAMP = (1., .60, .26); VERDE = (.35, .95, .62); ROXO = (.62, .42, .95); GELO = (.62, .82, 1.); cE = lambda x, z, y=None: ch(x, z, y if y is not None else -8.8 if np.hypot(x - JX, z - JZ) > 11 else -7.6) # sem altura dada, procura o chão do jardim por baixo da abóbada
    def boca(x, z, larg, y, alt, eixo, R, H_, L, e=.5): # parede em volta de um vão, onde a caverna encosta na alvenaria
        M = np.eye(3) if eixo == 'x' else ry(np.pi / 2); w = larg / 2
        for a, b in (((-R, y - 1.5, -e), (-w, y + H_, 0)), ((w, y - 1.5, -e), (R, y + H_, 0)), ((-w, y + alt, -e), (w, y + H_, 0))): caixa(a, b, L, 1.2, M=M, t=(x, 0, z))
    def cristal(x, y, z, h, r, inc=.0, a=0., L='cristal', luz_=2.6): # prisma de seis lados com ponta
        M = ry(a) @ rx(inc); an = [np.pi * k / 3 for k in range(7)]; P_ = lambda k, r_, yy: M @ np.array([r_ * np.sin(an[k]), yy, r_ * np.cos(an[k])]) + [x, y, z]; hb = h * .8; to = M @ np.array([r * .2, h, 0]) + [x, y, z]; vv = max(1, h / 1.6); Q = [[P_(k, r * .9, -.3), P_(k + 1, r * .9, -.3), P_(k + 1, r, hb), P_(k, r, hb)] for k in range(6)]; quads(Q, [[[k * .5, vv], [k * .5 + .5, vv], [k * .5 + .5, 0], [k * .5, 0]] for k in range(6)], L, luz=luz_); poe([[P_(k, r, hb), P_(k + 1, r, hb), to] for k in range(6)], [[[k * .5, .4], [k * .5 + .5, .4], [k * .5 + .25, 0]] for k in range(6)], L, luz=luz_ * 1.25)
    def molho(x, z, y, h, n=5, r=.8, cor=GELO, R0=6., i=.9): # touceira de cristais, com uma luz fraca só dela
        for k in range(n): a = 2 * np.pi * k / n + q.uniform(-.4, .4); hh = h * (1. if k == 0 else q.uniform(.35, .75)); d = 0 if k == 0 else r * q.uniform(.4, .8); cristal(x + d * np.sin(a), y - .1, z + d * np.cos(a), hh, hh * .13 + .05, .10 if k == 0 else q.uniform(.3, .75), a)
        i and luz(x, y + h * .6, z + .3, cor, R0, i); i and CHAMA.append(dict(t='brilho', p=[x, y + h * .5, z], s=h * .7))
    def cogu(x, z, h, R, r, inc=(0, 0), y=None, cap='chapeuc', cor=VERDE, li=1.3, lr=9., topo=False): # cogumelo gigante: caule torto, saia de lamelas acesas e chapéu
        y = cE(x, z) if y is None else y; tx, tz = x + inc[0], z + inc[1]; pf = lambda t: (r * (1.5 - 1.1 * t + .55 * t ** 6 + .35 * np.exp(-t * 14)), x + inc[0] * t ** 1.6, y - .3 + (h + .3) * t, z + inc[1] * t ** 1.6); n, m = 9, 8; Q, U = [], []
        for i in range(n):
            for j in range(m):
                o = []; u = []
                for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)): t = b / m; R1, cx_, cy_, cz_ = pf(t); an = 2 * np.pi * a / n; k = 1 + .10 * np.sin(an * 3 + t * 5); o.append([cx_ + R1 * k * np.sin(an), cy_, cz_ + R1 * k * np.cos(an)]); u.append([a / n * max(1, round(r * 3)), -cy_ / 2])
                Q.append(o); U.append(u)
        quads(Q, U, 'caule', luz=1.25); yt = y + h; torno([(R * 1.0, .0), (R * .72, .14 * R), (R * .38, .19 * R), (r * .55, .20 * R)], 14, tx, yt - .16 * R, tz, 'lamela', luz=2.8, uv=(1.1, 1.6), dentro=True); torno([(r * 1.9, -.25 * R), (r * 1.25, -.08 * R), (r * .8, .02 * R)], 9, tx, yt - .06 * R, tz, 'lamela', luz=1.7, col=False, uv=(.7, 1.)); torno([(R * 1.0, -.02 * R), (R * 1.03, .05 * R), (R * .92, .17 * R), (R * .66, .30 * R), (R * .34, .37 * R), (0, .39 * R)] if not topo else [(R * 1.0, -.02 * R), (R * 1.03, .06 * R), (R * .94, .13 * R), (R * .5, .16 * R), (0, .15 * R)], 14, tx, yt - .16 * R, tz, cap, uv=(1.6, 1.7), luz=1.2)
        li and luz(tx, yt - .75 - .2 * R, tz, cor, lr, li); li and CHAMA.append(dict(t='brilho', p=[tx, yt - .3 * R, tz], s=R * .8)); return yt + .0
    def coguinhos(x, z, n, r, y=None, h=(.15, .6), cor=VERDE, R0=4.5, i=.6):
        for k in range(n): a, d = q.uniform(0, 6.28), r * q.random() ** .6; hh = q.uniform(*h); X_, Z_ = x + d * np.sin(a), z + d * np.cos(a); Y_ = cE(X_, Z_, y); torno([(hh * .16, -.05), (hh * .10, hh * .5), (hh * .13, hh)], 5, X_, Y_, Z_, 'caule', col=False, luz=1.6); torno([(hh * .55, hh * .86), (hh * .5, hh * 1.04), (hh * .28, hh * 1.2), (0, hh * 1.26)], 7, X_, Y_, Z_, 'chapeuc', col=False, luz=1.8, uv=(.8, .8)); torno([(hh * .55, hh * .87), (hh * .12, hh * .98)], 7, X_, Y_, Z_, 'lamela', col=False, luz=3.4, dentro=True)
        i and luz(x, cE(x, z, y) + .6, z, cor, R0, i); i and CHAMA.append(dict(t='brilho', p=[x, cE(x, z, y) + .4, z], s=.9))
    def prego(x, z, y, L='rocha2', h=None, r=None): # estalactite no teto e, às vezes, a irmã no chão
        t = topo_(x, y + 1., z); H_ = t - y
        if H_ < 2.4 or H_ > 20: return
        h = h or q.uniform(.18, .42) * min(H_, 7); r = r or h * .17; torno([(0, -h), (r * .35, -h * .62), (r * .7, -h * .25), (r * 1.25, .25)], 6, x, t, z, L, col=False)
        if q.random() < .55 and not na_arena(x, z, y): g = min(h * .7, H_ - h - 1.4); g > .3 and not (y < -14 and 78 < x < 87.6 and -7.4 < z < -2.6) and torno([(r * 1.5, -.1), (r * .9, g * .35), (r * .4, g * .8), (0, g)], 6, x + .1, y, z, L, col=g > .7)
    def costela(x, z, y, a, R, n, e=.12, L='osso'): # caixa torácica de um bicho enorme: arcos que saem do chão
        M = ry(a)
        for k in range(n):
            s_ = (k - (n - 1) / 2) * 1.05; f = 1 - .45 * abs(k - (n - 1) / 2) / n * 2; ps = [M @ np.array([R * f * np.cos(t) * sg, R * f * 1.15 * np.sin(t) - .25, s_ + .3 * np.sin(t)]) + [x, y, z] for sg in (1,) for t in np.linspace(-.05, np.pi + .05, 11)]
            if k % 3 == 1: ps = ps[:7]
            [pau(a_, b_, e * f * (1.15 - .5 * abs(5 - i_) / 5), L, 5) for i_, (a_, b_) in enumerate(zip(ps[:-1], ps[1:]))]
        for k in range(n * 2): # a espinha acompanha a altura de cada costela
            s_ = (k - n + .5) * .53; f = 1 - .9 * abs(s_ / 1.05) / n; yv = R * 1.15 * f - .25
            if k % 7 != 5: caixa((-.15 * f - .03, yv - .12, s_ + .1), (.15 * f + .03, yv + .13, s_ + .5), L, 9, M=M, t=(x, y, z), col=False); caixa((-.04, yv + .1, s_ + .2), (.04, yv + .34 * f, s_ + .4), L, 9, M=M, t=(x, y, z), col=False)
    # ------------------------------------------------ 1. AS GARGANTAS: pedra, água, bichos mortos
    for t in TR2[:14]: # dentes de pedra
        a_, b_ = np.array(t[0]), np.array(t[1])
        for _ in range(int(3 + t[2] * 2.6)): p_ = a_ + (b_ - a_) * q.random(); w = q.uniform(-.75, .75, 2) * t[2]; X_, Z_ = p_[0] + w[0], p_[2] + w[1]; (X_ > 21.5 and np.hypot(X_ - JX, Z_ - JZ) > 15) and prego(X_, Z_, cE(X_, Z_, p_[1] + 1.6), q.choice(['rocha2', 'rocha']))
    yk = cE(30, -14.6, 0.); costela(30.2, -14.4, yk, -.75, 2.5, 7, .15); objeto('baleia', (26.6, cE(26.4, -14.4, 0.) + .1, -14.2), ry(1.2), 1.) if 'baleia.v' in OBJ else None
    luz(30.4, 1.2, -15.6, LUA, 9, 1.25); fungo(28.2, cE(28.2, -20., 0.), -20., 6, 6, 1.1); fungo(33.8, cE(33.8, -17., -1.), -17., 5, 5.5, 1.); fungo(24.2, cE(24.2, -16.6, 1.), -16.6, 5, 5, .9); fungo(36.2, cE(36.2, -8.6, -1.5), -8.6, 5, 5, .9)
    pilar_(31.8, -11.4, .55, 71); pilar_(50.2, -3.6, .7, 73); pilar_(59.6, -11.4, .6, 74)
    # o escaler: um barco que a maré enfiou de quilha entre as paredes, suspenso sobre a sala
    navio_ = navio.__defaults__; Mb = ry(1.32) @ rz(.38) @ rx(-.12)
    def escaler(t, M, Lg=4.2, W_=1.35):
        us = np.linspace(-1, 1, 9); f = lambda u, s: np.array([W_ * (1 - abs(u) ** 2.6) * np.sin(s * np.pi / 2) ** .7, .15 * u * u + (1.25 + .3 * u * u) * (1 - np.cos(s * np.pi / 2)), u * Lg]); Q, U = [], []
        for sg in (1, -1):
            for i in range(8):
                for k in range(5):
                    if q.random() < (.10 if sg > 0 else .30): continue
                    o = [f(us[i], k / 5) * [sg, 1, 1], f(us[i + 1], k / 5) * [sg, 1, 1], f(us[i + 1], (k + .93) / 5) * [sg, 1, 1], f(us[i], (k + .93) / 5) * [sg, 1, 1]]; u = [[k * .2, us[i] * 2], [k * .2, us[i + 1] * 2], [k * .2 + .18, us[i + 1] * 2], [k * .2 + .18, us[i] * 2]]; o = [M @ v + t for v in o]; Q += [o, o[::-1]]; U += [u, u[::-1]]
        quads(Q, U, 'tabua2', col=False)
        for u in us: [pau(M @ (f(u, a_) * [sg, 1, 1]) + t, M @ (f(u, b_) * [sg, 1, 1]) + t, .05, 'tabua2', 4) for sg in (1, -1) for a_, b_ in ((0.02, .4), (.4, .75), (.75, 1.))]
        for u in (-.45, .1, .55): p_ = f(u, .8); pau(M @ p_ + t, M @ (p_ * [-1, 1, 1]) + t, .08, 'tabua', 4)
    escaler(np.array([44.2, .1, -.8]), Mb); carta((43.0, 1.0, .8), 2.2, 2.6, .5, 'rede', nx=2, ny=3); [fio(44.2 + dx * .8, -3.9 - k * .3, -.8 + dz) for k, (dx, dz) in enumerate(((-1.2, .1), (1.6, -.5), (3., .2)))]
    luz(44, 1.6, -2.4, LUA, 11, 1.5); luz(45, -4.4, .6, MAR, 7.5, .8); fungo(51.0, cE(51., 1.8, -3.), 1.8, 6, 6, 1.1); fungo(38.6, cE(38.6, -.2, -3.), -.2, 5, 5.5, 1.); fungo(41.2, cE(41.2, -16.6, 0.), -16.6, 5, 5.5, 1.); fungo(48.8, cE(48.8, -10.4, 0.), -10.4, 4, 5, .9)
    for x, z, n_, a, e, y in ((40.2, -3.4, 'barril', .4, 1., -3.), (47.6, 3.0, 'caixa', .7, 1.6, -3.), (49.0, 2.2, 'balde', .2, 1.2, -3.), (46.4, -4.8, 'pedra3', 1., 1., -3.), (36.2, -5.4, 'pedra5', .4, .7, -2.), (43.6, -15.2, 'caixa2', .3, 1., 0.), (52.4, -.6, 'pedra3', 2., .8, -4.), (62.2, -10.6, 'pedra3', .5, 1., -8.), (52.0, -13.0, 'pedra5', 2.1, 1.3, -8.)): prop(n_, x, z, a, e, -.1, y=y)
    objeto('lampiao', (47.9, cE(47.9, -7.2, 0.), -7.2), ry(.4), 1.2, col=False); luz(47.8, -.6, -7.2, FOGO, 6.5, 1.2, 1); CHAMA.append(dict(t='brasa', p=[47.9, cE(47.9, -7.2, 0.) + .22, -7.2], s=.14))
    # ninho da mãe: conchas quebradas, cascas grandes, ossos
    for k in range(26): a, d = q.uniform(0, 6.28), 4.9 * q.random() ** .5; X_, Z_ = 56.2 + d * np.sin(a), -14.2 + d * np.cos(a); objeto(str(q.choice(['concha', 'concha', 'anfora'])), (X_, cE(X_, Z_, -8.) + .03, Z_), ry(q.uniform(0, 6)) @ rz(q.uniform(-.6, .6)), q.uniform(1.1, 2.6), col=False)
    def casca_(x, z, s_, a, yq=-8., col_=False): # casca de caramujo gigante, caída de lado
        M = ry(a) @ rz(1.15); an = np.linspace(0, 2 * np.pi * 2.6, 27); C_ = [np.array([.55 * np.cos(t) * r_, h_, .55 * np.sin(t) * r_]) for t, r_, h_ in zip(an, np.linspace(1.25, .05, 27) ** 1.1, np.linspace(0, 1.9, 27))]; Rr = np.linspace(.72, .05, 27); yb = (-17.5 if col_ else cE(x, z, yq)) + .55 * s_; anel = lambda i, k: M @ ((C_[i] + Rr[i] * np.array([np.cos(an[i]) * np.cos(k), np.sin(k), np.sin(an[i]) * np.cos(k)])) * s_) + [x, yb, z]; ks = np.linspace(0, 2 * np.pi, 9); Q = [[anel(i, ks[j]), anel(i, ks[j + 1]), anel(i + 1, ks[j + 1]), anel(i + 1, ks[j])] for i in range(26) for j in range(8)]; U = [[[i * .22, j / 8], [i * .22, (j + 1) / 8], [i * .22 + .22, (j + 1) / 8], [i * .22 + .22, j / 8]] for i in range(26) for j in range(8)]; quads(Q, U, 'recife', col=col_); quads([o[::-1] for o in Q[:24]], [u[::-1] for u in U[:24]], 'osso', col=False)
    for o_ in ((52.0, -16.4, 1.25, .4), (59.8, -17.6, .95, 2.6), (54.0, -10.2, .8, 4.)): casca_(*o_) # cascas que ficaram pequenas para ela
    luz(56.4, -6.2, -14., LUA, 9, 1.25); fungo(51.8, cE(51.8, -11.4, -8.), -11.4, 6, 6, 1.2); fungo(60.4, cE(60.4, -13.4, -8.), -13.4, 5, 5.5, 1.); fungo(56.6, cE(56.6, -5.6, -7.), -5.6, 4, 5, .8); fungo(63.2, cE(63.2, 1.2, -7.), 1.2, 4, 5, .9); costela(53.4, -18.2, cE(53.6, -18., -8.), .9, 1.3, 5, .08)
    # o ninho de agora: caverna larga, chão limpo. Tudo fica encostado na parede, e o meio é só dela
    q2 = np.random.default_rng(748)
    for x, z, s_, a in ((122.4, -17.0, 2.8, 2.2), (119.0, -4.4, 2.3, 3.6), (107.4, -7.0, 1.7, .6), (106.4, -10.0, 1.0, 1.8)): casca_(x, z, s_, a, -13., True)
    for k in range(64):
        a = q2.uniform(0, 6.28); X_, Z_ = 114.2 + 9.4 * np.sin(a), -12.5 + 8.2 * np.cos(a); y_ = cE(X_, Z_, -13.)
        if (np.hypot(X_ - 105.4, Z_ + 14.5) < 3.4 or np.hypot(X_ - 112., Z_ + 21.) < 3.2) or y_ > -16.2 or y_ < -19: continue
        objeto(str(q2.choice(['concha', 'concha', 'anfora'])), (X_, y_ + .03, Z_), ry(q2.uniform(0, 6)) @ rz(q2.uniform(-.6, .6)), q2.uniform(1.2, 2.8), col=False)
    for x, z, h_ in ((109.6, -8.6, 3.0), (118.8, -16.8, 2.6), (116.8, -8.0, 3.4), (111.4, -16.6, 2.4), (114.4, -12.6, 2.2)): torno([(0, -h_), (h_ * .07, -h_ * .62), (h_ * .14, -h_ * .25), (h_ * .26, .3)], 6, x, topo_(x, -14., z), z, 'rocha2', col=False)
    luz(114.2, -9.2, -12.5, LUA, 17, 2.1); luz(107.4, -12.6, -9.0, MAR, 9, .8); luz(121.4, -12.4, -12.0, MAR, 9, .9); luz(110.0, -14.0, -25.2, GELO, 6.5, .9); luz(99.6, -14.6, -17.4, VERDE, 6, .8)
    for x, z in ((105.6, -8.4), (112.2, -3.8), (120.6, -4.4), (123.6, -11.6), (117.0, -21.0)): fungo(x, cE(x, z, -13.), z, 6, 6, 1.1)
    # ------------------------------------------------ 2. O JARDIM CEGO: cogumelos do tamanho de árvores
    cogu(80.6, -14.6, 9.2, 5.6, 1.15, (.9, -.7), li=2.2, lr=13); cogu(73.4, -5.6, 6.6, 3.7, .75, (-.7, .5), li=1.8, lr=11); cogu(88.4, -10.0, 7.6, 4.2, .85, (.6, .6), li=1.8, lr=11); cogu(76.2, 1.0, 5.0, 2.7, .55, (.2, -.6), li=1.3); cogu(86.2, .4, 5.8, 3.2, .62, (.7, .3), cor=ROXO, li=1.5, lr=10); cogu(72.6, -14.6, 4.4, 2.3, .5, (.4, .3), cor=ROXO, li=1.2)
    cogu(68.0, -16.0, 3.6, 1.9, .40, (.2, .4), li=1.1, lr=7); cogu(77.4, -24.0, 3.4, 1.8, .38, (.4, .5), li=1.1, lr=7); cogu(88.8, -21.4, 4.2, 2.1, .45, (-.3, .4), cor=ROXO, li=1.2, lr=8); cogu(70.8, 1.6, 3.4, 1.9, .40, (.5, -.3), li=1.1, lr=7); cogu(80.8, 2.0, 3.2, 1.7, .36, (.2, -.5), cor=ROXO, li=1., lr=7); cogu(91.4, -13.0, 4.6, 2.4, .5, (-.4, .1), li=1.2)
    for x, z, n in ((66.6, -7.2, 6), (69.6, -20.4, 7), (74.4, -22.4, 5), (84.6, -23.2, 6), (91.6, -17.2, 7), (78.4, -8.6, 6), (74.8, -10.2, 7), (84.2, -13.8, 5), (90.2, -5.2, 6), (77.8, -2.4, 5), (84.4, 3.8, 5), (75.2, 4.0, 6), (89.0, -14.8, 5), (92.6, -23.4, 4)): coguinhos(x, z, n, 1.1, -8.5 if np.hypot(x - JX, z - JZ) > 12 else -12., cor=ROXO if n == 5 else VERDE)
    # cogumelos que devolvem o pulo (codigo/entranhas.js: MOLA) e o chapéu alto com o prêmio
    for x, z, h, R in MOLA: y = cE(x, z, -8.6 if x > 80 else -12.); torno([(R * .42, -.1), (R * .34, h * .5), (R * .42, h - .05)], 8, x, y, z, 'caule', luz=1.4); torno([(R, h - .12), (R * 1.04, h - .02), (R * .9, h + .06), (0, h + .08)], 12, x, y, z, 'chapeuc', luz=2.6, uv=(1.1, 1.)); luz(x, y + h + .6, z, GELO, 4.5, .9); CHAMA.append(dict(t='brilho', p=[x, y + h + .2, z], s=1.2))
    cogu(*CHAPEU, topo=True, cor=GELO, li=1.4, lr=8)
    for k in range(34): a, r_ = q.uniform(0, 6.28), 15 * q.random() ** .5; X_, Z_ = JX + r_ * np.sin(a), JZ + r_ * np.cos(a); prego(X_, Z_, cE(X_, Z_, -8.5 if r_ > 12 else -12.), 'rocha2', q.uniform(1., 3.4))
    for x, z, s_ in ((83.4, -18.4, 1.2), (71.6, -9.4, 1.), (91.4, -9.2, 1.1), (76.6, -18.6, .9), (87.6, 4.0, 1.), (69.2, -3.0, .9)): prop('pedra3', x, z, s_ * 5, s_, -.12, y=-8.5 if np.hypot(x - JX, z - JZ) > 12 else -12.)
    luz(82, -7.0, -8., (.40, .62, .66), 17, 1.5); luz(70, -8.2, -13., (.36, .56, .60), 11, 1.0); luz(84, -12.8, -4., MAR, 9, 1.0)
    # acampamento da catadora
    yc = cE(97.4, -6.2, -13.); objeto('fogueira', (95.6, cE(95.6, -7.4, -13.) + .05, -7.4), e=.9); luz(95.6, yc + .9, -7.4, FOGO, 9, 2., 1); CHAMA.append(dict(t='fogueira', p=[95.6, cE(95.6, -7.4, -13.) + .32, -7.4], s=.52)); carta((99.3, yc + 2.9, -4.9), 3.6, 2.7, -1.2, 'pano', nx=3, ny=2, incl=-.6); [pau((x, yc - .1, z), (x + .1, yc + 2.8, z), .06, 'tabua2', 4) for x, z in ((98.3, -7.2), (99.0, -3.0))]
    for x, z, n_, a, e in ((99.6, -6.6, 'caixa', .4, 1.7), (99.8, -5.4, 'barril', 0, 1.), (98.2, -3.0, 'caixa2', .9, 1.2), (96.8, -9.0, 'banco', 1.9, 1.), (100.2, -4.4, 'jarro', .4, 1.2), (97.0, -3.2, 'balde', .2, 1.2)): prop(n_, x, z, a, e, y=-13.)
    for k in range(7): x = 96.4 + k * .42; carta((x, yc + 2.55 - (x - 96.1) * .016, -8.7 + (x - 96.1) * .29), .20, .34, .3, 'chapeuc', col=False)
    pau((96.1, yc + 2.55, -8.7), (99.2, yc + 2.5, -7.8), .024, 'corda', 4); [pau((x, ch(x, z, yc + 1.) - .15, z), (x, yc + 2.7, z), .05, 'tabua2', 5) for x, z in ((96.1, -8.7), (99.2, -7.8))]; objeto('lampiao', (98.9, cE(98.9, -6.2, -13.) + .0, -6.2), e=1.2, col=False); ENT.append(dict(t='catadora', p=[97.9, cE(97.9, -5.4, -13.), -5.4], a=-1.35))
    # ------------------------------------------------ 3. A MINA DE SAL: a primeira coisa feita por gente
    def escora(x, y, z, larg, alt, eixo, torto=0.): # dois paus e uma trave
        M = np.eye(3) if eixo == 'x' else ry(np.pi / 2); w = larg / 2 - .16; T_ = lambda *p: M @ np.array(p, float) + [x, y, z]; [caixa((s_ * w - .13, -.1, -.13), (s_ * w + .13, alt, .13), 'tabua2', 1.6, M=M, t=(x, y, z), uv=1.2) for s_ in (-1, 1)]; caixa((-w - .28, alt - .02, -.16), (w + .28, alt + .28, .16), 'tabua2', 1.6, M=M @ rz(torto), t=(x, y, z), uv=1.2, col=False); [pau(T_(s_ * w, alt - .8, 0), T_(s_ * (w - .75), alt, 0), .07, 'tabua2', 4) for s_ in (-1, 1)]
    def trilho(ps, larg=.8): # dormentes e dois trilhos por uma linha de pontos [x,y,z]
        ps = [np.array(p, float) for p in ps]
        for a, b in zip(ps[:-1], ps[1:]):
            d = b - a; L_ = np.linalg.norm(d); an = np.arctan2(d[0], d[2]); inc = -np.arcsin(d[1] / L_); M = ry(an) @ rx(inc); m = (a + b) / 2; [caixa((s_ * larg / 2 - .03, .05, -L_ / 2 - .02), (s_ * larg / 2 + .03, .13, L_ / 2 + .02), 'ferrugem', 2.5, M=M, t=m, faces='xXYzZ', col=False) for s_ in (-1, 1)]
            for k in range(int(L_ / .62)): p = a + d * (k + .5) / int(L_ / .62); q.random() < .9 and caixa((-larg * .82, -.05, -.10), (larg * .82, .055, .10), 'tabua2', 2, M=M @ ry(q.uniform(-.06, .06)), t=p, faces='xXYzZ', col=False)
    def vagonete(x, y, z, a, sal_=True, tomba=0., e=1.):
        M = ry(a) @ rz(tomba); w0, w1, l0, l1, h0, h1 = .38 * e, .58 * e, .55 * e, .80 * e, .34 * e, 1.06 * e; P8 = [np.array(p) for p in ((-w0, h0, -l0), (w0, h0, -l0), (w0, h0, l0), (-w0, h0, l0), (-w1, h1, -l1), (w1, h1, -l1), (w1, h1, l1), (-w1, h1, l1))]; Q = [[P8[i] for i in f] for f in ((0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0))]; Q += [[p * [.93, 1, .95] for p in f[::-1]] for f in Q]; Q += [[P8[0], P8[1], P8[2], P8[3]]]; quads([[M @ p + [x, y, z] for p in f] for f in Q], [[[0, .4], [0, 0], [.8, 0], [.8, .4]]] * len(Q), 'ferrugem')
        [caixa((-w1 - .03, h1 - .05, s_ * l1 - .03), (w1 + .03, h1 + .03, s_ * l1 + .03), 'aco', 9, M=M, t=(x, y, z), col=False) for s_ in (-1, 1)]; [caixa((s_ * w1 - .03, h1 - .05, -l1), (s_ * w1 + .03, h1 + .03, l1), 'aco', 9, M=M, t=(x, y, z), col=False) for s_ in (-1, 1)]
        for sx in (-1, 1):
            for sz in (-1, 1): torno([(0, -.04), (.19 * e, -.04), (.19 * e, .04), (0, .04)], 8, 0, 0, 0, 'ferrugem', col=False) if False else caixa((sx * .40 - .04, .12, sz * .38 - .17), (sx * .40 + .04, .46, sz * .38 + .17), 'ferrugem', 9, M=M, t=(x, y, z), col=False)
        if sal_: c = M @ np.array([0, h1 - .1, 0]) + [x, y, z]; torno([(.62 * e, 0), (.40 * e, .20), (.14 * e, .34), (0, .36)], 8, c[0], c[1], c[2], 'salchao', col=False, luz=1.3)
    def monteSal(x, z, y, r, h): torno([(r, -.1), (r * .72, h * .40), (r * .38, h * .80), (.12, h), (0, h)], 10, x, y, z, 'salchao', luz=1.2)
    boca(109.5, -28.02, 3, PM, 3.2, 'x', 4., 5.4, 'rocha2', .4)
    boca(92, -26.02, 4, PM, 3.05, 'x', 4.6, 6., 'rocha2'); escora(92, PM, -25.8, 4.3, 3.0, 'x', .03)
    for z in (-29, -32, -35.4): escora(92, PM, z, 3.8, 2.7, 'x', q.uniform(-.05, .05))
    trilho([(92, PM, -24.6), (92, PM, -33.4), (92.6, PM, -34.6), (93.8, PM, -35.), (97.6, PM, -35.), (98.4, PM, -35.8), (98.6, PM, -37), (98.6, PM, -44.4)]); vagonete(92, PM + .02, -31., 0.); vagonete(98.6, PM + .02, -40.6, 0., True)
    luz(92, PM + 2.2, -30.4, LAMP, 7.5, 1.6, 1); objeto('lampiao', (90.4, PM + 1.75, -30.4), e=1.3, col=False); CHAMA.append(dict(t='brasa', p=[90.4, PM + 1.98, -30.4], s=.16)); pau((89.9, PM + 2.42, -30.4), (90.55, PM + 2.42, -30.4), .035, 'ferrugem', 4)
    # o grande poço: cristal enorme no meio, guindaste, galerias em volta
    molho(109.4, -37.4, PV, 10.5, 7, 2.3, GELO, 17, 3.0); molho(116.2, -45.2, PV, 3.0, 5, .9, GELO, 7, 1.1); molho(103.0, -33.0, PV, 2.4, 5, .8, ROXO, 6.5, 1.0); molho(114.8, -33.0, PV, 3.6, 5, 1., GELO, 7, 1.0); molho(121.6, -30.2, PM, 1.6, 4, .5, ROXO, 5, .8); molho(97.0, -29.2, PM, 2.2, 5, .7, GELO, 6, .9)
    [cristal(x, topo_(x, -13., z) + .1 if i_ > 1.75 else y, z, h, h * .12, i_, a) for x, y, z, h, i_, a in ((117.8, -14.5, -40, 3.4, 1.3, -1.57), (117.9, -12.2, -37.4, 2.6, 1.6, -1.4), (106., -9.5, -46.9, 3., 1.5, 0.), (110.5, -8.6, -46.9, 2.2, 1.7, .2), (104., -6.6, -40, 2.4, 3.0, .4), (111.8, -6.4, -36, 3.2, 3.1, 1.), (107.4, -6.0, -33.4, 1.9, 3.2, 2.))]
    balaustre_ = lambda a, b, y: [pau((a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t), (a[0] + (b[0] - a[0]) * t, y + 1., a[1] + (b[1] - a[1]) * t), .06, 'tabua2', 4) for t in np.linspace(0, 1, max(2, int(np.hypot(b[0] - a[0], b[1] - a[1]) / 1.7)))] + [pau((a[0], y + h, a[1]), (b[0], y + h, b[1]), .05, 'tabua2', 4) for h in (.5, .95)]
    balaustre_((99.9, -43.9), (99.9, -31.1), PM); balaustre_((100.2, -30.9), (111.6, -30.9), PM); balaustre_((114.6, -30.9), (117.8, -30.9), PM)
    for x, z in ((102, -31.1), (107, -31.1), (112, -31.1), (117, -31.1)): caixa((x - .2, PV - .1, z - .2), (x + .2, PM - .3, z + .2), 'tabua2', 1.6, uv=1.2); pau((x, PM - 1.8, z), (x + 1.4, PM - .3, z), .1, 'tabua2', 4)
    pau((101.0, PM, -36.6), (101.0, -9.2, -36.6), .20, 'tabua2', 6) if False else None
    G0 = np.array([98.9, PM, -32.2]); pau(G0, G0 + [0, 5.2, 0], .2, 'tabua2', 6); pau(G0 + [-.8, 4.6, .3], G0 + [6.4, 5.4, -2.6], .16, 'tabua2', 5); pau(G0 + [0, 2.6, 0], G0 + [3.4, 5.0, -1.3], .1, 'tabua2', 4); pE = G0 + [6.2, 5.3, -2.5]; pau(pE, [pE[0], PV + 3.4, pE[2]], .03, 'corda', 3); torno([(.7, 0), (.78, .7), (.72, .72), (.62, .1), (0, .1)], 9, pE[0], PV + 2.6, pE[2], 'tabua2', col=False); [pau([pE[0], PV + 4.2, pE[2]], [pE[0] + .76 * np.sin(a), PV + 3.27, pE[2] + .76 * np.cos(a)], .02, 'corda', 3) for a in (0, 2.1, 4.2)]
    escR = [(100.4 + k * 2.7, eRN(100.4 + k * 2.7)) for k in range(6)]; [caixa((x - .1, y - .12, -46.9), (x + .1, y + .06, -44.1), 'tabua2', 2, uv=1.2, col=False) for x, y in ((100.2 + k * .9, eRN(100.2 + k * .9)) for k in range(16))]; balaustre_((100.2, -43.95), (100.2, -43.94), PM); [pau((x, y - .1, -44.0), (x, y + 1., -44.0), .06, 'tabua2', 4) for x, y in escR]; pau((escR[0][0], escR[0][1] + .95, -44.), (escR[-1][0], escR[-1][1] + .95, -44.), .05, 'tabua2', 4)
    for x, z, r_, h_ in ((105.4, -42.4, 1.7, 1.5), (113.6, -41.0, 1.3, 1.1), (104.8, -34.8, 1.1, .9), (112.0, -32.6, 1.2, 1.)): monteSal(x, z, PV, r_, h_)
    trilho([(114.8, PV, -39.4), (112.6, PV, -42.2), (108., PV, -42.9), (103.6, PV, -41.6), (100., PV, -41.5), (99., PV, -41.5), (84., PA, -41.5), (81.4, PA, -41.5), (77., PA, -41.2)]); vagonete(107.2, PV + .02, -42.95, 1.6); vagonete(94.4, eRT(94.4) + .02, -41.5, np.pi / 2, True); vagonete(102.4, PV + .3, -44.0 + 1.0, .5, False, 1.35)
    for x, y, z, a in ((96.1, PM + 2.3, -45.6, np.pi / 2), (106.0, PM + 2.2, -28.05, np.pi), (109.6, PV + 2.4, -46.9 + 3., 0) if False else (100.1, PV + 2.8, -36.4, np.pi / 2), (118.05, PM + 2.1, -28.8, np.pi / 2) if False else (122.95, PM + 2.1, -29.8, -np.pi / 2)): tocha(x, y, z, a, r=9.5, i=1.7)
    luz(107, -9.6, -39, GELO, 17, 1.5); luz(110, PV + 5, -43, GELO, 9, .8)
    for x, z, n_, a, e in ((122.2, -27.8, 'caixa', .2, 1.7), (122.3, -28.9, 'barril', 0, 1.), (119.2, -30.4, 'mesa', 0, 1.4), (118.8, -27.6, 'balde', 0, 1.2)): prop(n_, x, z, a, e, y=PM + 2)
    [pau((122.6 - k * .35, PM, -30.8), (122.5 - k * .35, PM + 1.5, -30.95), .035, 'tabua', 4) for k in range(3)]; [caixa((-.30, -.05, -.03), (.30, .05, .03), 'aco', 9, M=rz(.2 * k), t=(122.5 - k * .35, PM + 1.5, -30.9), col=False) for k in range(3)]
    # túnel e veio
    for x in (97, 93.4, 85.6): escora(x, eRT(x), -41.5, 2.9, 2.55, 'z', q.uniform(-.05, .05))
    luz(91.6, eRT(91) + 1.9, -40.6, LAMP, 7, 1.4, 1); objeto('lampiao', (91.6, eRT(91.6) + 1.7, -40.25), e=1.3, col=False); CHAMA.append(dict(t='brasa', p=[91.6, eRT(91.6) + 1.95, -40.25], s=.16)); molho(88.0, -46.3, eRT(88), 2.2, 5, .7, ROXO, 6, 1.1); molho(90.4, -45.4, eRT(90), 1.3, 4, .4, ROXO, 4, 0)
    entulho(83.4, -40.5, eRT(83.4), 7, .8, ('salparede', 'salparede', 'lasca'))
    # sala do capataz: quatro pilares de sal deixados para segurar o teto, balança, montes
    for x, z in ((70.4, -43.2), (70.4, -35.8), (77.6, -43.2), (77.6, -35.8)): torno([(1.25, -.1), (1.05, .5), (.82, 2.2), (.80, 4.6), (1.0, 6.6), (1.5, 8.2), (1.6, 9.4)], 8, x, PA, z, 'salparede')
    for x, y, z, a in ((66.1, PA + 2.6, -44.6, np.pi / 2), (66.1, PA + 2.6, -34.4, np.pi / 2), (81.9, PA + 2.6, -34.4, -np.pi / 2), (81.9, PA + 2.6, -45.2, -np.pi / 2), (74.0, PA + 2.8, -46.9, 0), (74., PA + 2.8, -32.05, np.pi)): tocha(x, y, z, a, r=11, i=1.9)
    luz(74, PA + 6.4, -39.5, (.8, .78, .8), 14, 1.5); monteSal(67.6, -45.6, PA, 1.5, 1.6); monteSal(80.6, -33.2, PA, 1.6, 1.7); monteSal(68.0, -33.2, PA, 1.2, 1.1); vagonete(80.4, PA + .02, -46.0, .3); vagonete(67.4, PA + .3, -36.0, 1.2, False, 1.4)
    pau((74, PA, -46.4), (74, PA + 3.6, -46.4), .16, 'tabua2', 6); pau((71.8, PA + 3.3, -46.4), (76.2, PA + 3.7, -46.4), .10, 'tabua2', 5); [(torno([(0, 0), (.6, .02), (.72, .16), (.66, .16), (0, .08)], 10, x, y, -46.4, 'bronze', col=False), [pau((x, y + 1.4, -46.4), (x + .6 * np.sin(a), y + .15, -46.4 + .6 * np.cos(a)), .015, 'corrente', 3) for a in (0, 2.1, 4.2)]) for x, y in ((71.9, PA + 1.9), (76.1, PA + 2.3))]
    moldura(65.9, -39, 4., PA, 2.1, 'z', L='tijsal', p=.7, s=.5)
    # ------------------------------------------------ 4. A VILA DOS SALINEIROS
    def degE(x0, x1, z0, z1, f, n, L='laje'): degXf(z0, z1, x0, x1, f, n, L)
    degE(66, 60, -41, -37, eRV, 10); degE(57, 48, -29, -26, vR1, 15); degE(48, 39, -47, -44, vR2, 15)
    for k in range(25): z_ = -45 + 15 * k / 25; y_ = vRS(28.5, z_ + .6); caixa((27, y_ - .6, z_), (30, y_ - .02, z_ + .6), 'laje', 1.5, faces='zZY', col=False)
    boca(27.02, -28.5, 3., 1.5, 2.9, 'z', 3.4, 5., 'rocha2', -.5) if False else None
    [caixa(a, b, 'rocha2', 1.2) for a, b in (((26.55, 0., -33.), (27.0, 6.5, -30.)), ((26.55, 0., -27.), (27.0, 6.5, -24.4)), ((26.55, 4.35, -30.), (27.0, 6.5, -27.)))]; moldura(26.9, -28.5, 2.4, 1.5, 1.7, 'z', L='tijsal', p=.5, s=.32)
    def casa(x0, z0, x1, z1, y, h, porta_, L='tijsal', tel='telha', jan=2): # casa maciça de tijolo de sal, porta e janelas numa das faces; telhado de uma água ou terraço
        caixa((x0, y - .1, z0), (x1, y + h, z1), L, 1.3, faces='xXzZY'); caixa((x0 - .15, y + h, z0 - .15), (x1 + .15, y + h + .16, z1 + .15), 'arenito_m', 1.6, col=False); e = porta_[1]; f = porta_[0]; cx_, cz_ = (x0 + x1) / 2, (z0 + z1) / 2; p_, a_, w_ = {'z': ((cx_, z1), 0., x1 - x0), 'Z': ((cx_, z0), np.pi, x1 - x0), 'x': ((x1, cz_), np.pi / 2, z1 - z0), 'X': ((x0, cz_), -np.pi / 2, z1 - z0)}[f]; M = ry(a_); T_ = lambda u, v, w: M @ np.array([u, v, w]) + [p_[0], y, p_[1]]
        parede_(*T_(e, 1.05, .02), a_, 1.0, 2.1, 'porta'); [caixa((e + s_ * .62 - .12, 0, -.05), (e + s_ * .62 + .12, 2.2, .14), 'arenito_m', 2, M=M, t=(p_[0], y, p_[1]), col=False) for s_ in (-1, 1)]; caixa((e - .78, 2.1, -.05), (e + .78, 2.36, .2), 'tabua2', 2, M=M, t=(p_[0], y, p_[1]), col=False)
        for k in range(jan):
            u = (-1) ** k * (w_ / 2 - .75) if k < 2 else 0; v = 1.45 if k < 2 and abs(u - e) > 1.15 else h - .75
            if v > h - .5: continue
            ac = q.random() < .45; parede_(*T_(u, v, .02), a_, .7, .8, 'janela', luz=3.2 if ac else .5); caixa((u - .45, v - .52, 0), (u + .45, v - .42, .16), 'arenito_m', 2, M=M, t=(p_[0], y, p_[1]), col=False); p = T_(u, v, .12); ac and CHAMA.append(dict(t='brilho', p=[float(w) for w in p], s=.0 + .5)) if False else None; ac and luz(*T_(u, v, .7), LAMP, 4., .8, 1)
    casa(56.4, -47, 60, -42.6, V1, 3.6, ('z', -.6)); casa(57.2, -35.6, 60, -31.2, V1, 4.4, ('X', .7)); casa(48.02, -33.6, 51.4, -30.6, V1, 3.9, ('z', .5)); casa(45, -36.0, 48, -32.6, V2, 3.3, ('X', -.4)); casa(39.2, -34.4, 41.8, -30.2, V2, 3.9, ('x', .6)); casa(44.8, -41.2, 48, -38.4, V2, 2.9, ('X', .2), jan=1); casa(35.6, -43.2, 39, -39.6, V3_, 3.4, ('X', -.5)); casa(30, -37.4, 32.8, -33.2, V3_, 4.2, ('x', .5)); casa(36, -33.0, 39, -29.6, V3_, 3.0, ('X', .3), jan=1)
    # a Santa do Sal: esculpida num bloco só, mais alta que os três andares
    def so_corpo(P, alto): # do que sobrou do corte, fica só o que está ligado à parte de cima: nada de lasca solta em volta
        from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; u_, i_ = np.unique(np.round(P.reshape(-1, 3), 3), axis=0, return_inverse=True); i_ = i_.ravel().reshape(-1, 3); c_ = connected_components(coo_matrix((np.ones(len(i_) * 2), (np.r_[i_[:, 0], i_[:, 1]], np.r_[i_[:, 1], i_[:, 2]])), (len(u_), len(u_))), directed=False)[1][i_[:, 0]]; bons = {k for k in np.unique(c_) if P[c_ == k][..., 1].max() > alto}; return P[np.isin(c_, list(bons))]
    torno([(2.3, -.1), (2.3, .5), (2.0, .6), (1.9, 1.2), (2.6, 1.48), (2.6, 1.72), (0, 1.72)], 10, 53.6, V1, -38.0, 'tijsal'); Me = ry(np.pi / 2 - .1); Ve, Fe = OBJ['estatua.v'] * 5.6, OBJ['estatua.f']; Pe = Ve[Fe]; Pe = Pe[np.hypot(Pe[..., 0], Pe[..., 2] + .4).max(1) < 2.55]; Pe = so_corpo(Pe, 5.) - [0, 0, -.4]; ne = np.abs(np.cross(Pe[:, 1] - Pe[:, 0], Pe[:, 2] - Pe[:, 0])).argmax(1); Ue = np.stack([np.where(ne[:, None] == 0, Pe[..., 2], Pe[..., 0]), np.where(ne[:, None] == 1, -Pe[..., 2], -Pe[..., 1])], -1) / 1.6; Pe = Pe @ Me.T + [53.6, V1 + .5, -38.0]; poe(Pe, Ue, 'salparede', N=nsuave(Pe.reshape(-1, 3), np.arange(len(Pe) * 3).reshape(-1, 3)).reshape(-1, 3, 3), luz=1.15); velas_(55.6, -36.4, V1, 9, .7, 1.4, 6.5); velas_(55.4, -40.2, V1, 8, .6, 1.2, 6.); luz(56.6, V1 + 6.4, -38, (.8, .84, .9), 12, 1.9); luz(50.8, V1 + 9.5, -40, (.55, .66, .8), 11, 1.0)
    # poço, varais, lanternas de rua
    torno([(1.05, 0), (1.05, .8), (.82, .85), (.82, .1), (0, .1)], 10, 43.0, V2, -38.4, 'arenito_m'); [pau((43 + s_ * 1., V2, -38.4), (43 + s_ * .9, V2 + 2.3, -38.4), .07, 'tabua2', 4) for s_ in (-1, 1)]; pau((41.9, V2 + 2.3, -38.4), (44.1, V2 + 2.3, -38.4), .08, 'tabua2', 5); pau((43, V2 + 2.3, -38.4), (43, V2 + .64, -38.4), .024, 'corda', 3); objeto('balde', (43, V2 + .6, -38.4), e=1., col=False)
    for a, b, y in (((48., -31.), (57.2, -33.4), V1 + 4.2), ((41.8, -31.4), (45.2, -34.6), V2 + 3.1), ((32.8, -34.6), (36.2, -31.4), V3_ + 2.9)): ps = corda_((a[0], y, a[1]), (b[0], y - .2, b[1]), .5, 8); [q.random() < .7 and carta(tuple(p), .7, .8, np.arctan2(b[0] - a[0], b[1] - a[1]) + 1.57, str(q.choice(['pano', 'linho', 'pano']))) for p in ps[1:-1]]
    for x, z, y in ((58.6, -37.4, V1), (50.2, -44.6, V1), (55.6, -30.6, V1), (47.2, -30.2, V2), (40.4, -41.6, V2), (31.4, -41.0, V3_), (38.2, -36.4, V3_), (33.6, -28.4, V3_)): pau((x, y - .1, z), (x, y + 2.5, z), .06, 'ferrugem', 5); pau((x, y + 2.4, z), (x + .45, y + 2.5, z), .035, 'ferrugem', 4); objeto('lampiao', (x + .42, y + 1.95, z), e=1.35, col=False, luz=2.2); CHAMA.append(dict(t='brasa', p=[x + .42, y + 2.2, z], s=.17)); luz(x + .5, y + 1.9, z + .1, LAMP, 7.5, 1.5, 1)
    tocha(48.05, V1 + 2.6, -36.6, np.pi / 2, r=8); balaustre((47.85, -32.5), (47.85, -29.2), V2, L='tijsal'); balaustre((47.85, -40.5), (47.85, -36.2), V2, L='tijsal'); balaustre((38.85, -39.4), (38.85, -33.2), V3_, L='tijsal'); balaustre((38.85, -29.4), (38.85, -26.2), V3_, L='tijsal'); balaustre((38.95, -43.9), (47.9, -43.9), V2, .5) if False else None
    for x, z, n_, a, e, y in ((55.4, -44.6, 'barris', .4, .7, V1), (48.92, -30.1, 'caixa', 0, 1.75, V1), (59.2, -29.6, 'barril', 0, 1., V1), (58.4, -28.6, 'caixa2', .5, 1.2, V1), (40.4, -43.2, 'banco', .1, 1., V2), (40.2, -37.6, 'anfora', .2, 1.8, V2), (47.0, -27.2, 'barril', 0, 1., V2), (31.2, -30.0, 'barris', 1., .7, V3_), (34.2, -44.8, 'banco', .1, 1., V3_), (37.6, -27.4, 'caixa', .4, 1.7, V3_)): prop(n_, x, z, a, e, y=y + 2)
    # capelinha: a imagem que eles rezavam não tem rosto
    moldura(53, -46.95, 2., V1, 2.0, L='tijsal', p=.5, s=.35); objeto('estatua', (53, V1 + .75, -52.2), e=1.1); caixa((51.8, V1, -52.6), (54.2, V1 + .75, -51.5), 'arenito_m', 1.3); velas_(52.2, -51.2, V1, 7, .5, 1.5, 7.); velas_(54.0, -51.2, V1, 6, .4, 1., 5.); [prop('banco', x, z, 0, 1.1, y=V1 + 2) for x in (51.4, 54.6) for z in (-48.8, -50.2)]; parede_(50.03, V1 + 1.9, -50., np.pi / 2, 2.6, 1.6, 'desenhos'); luz(53, V1 + 3.2, -49.6, FOGO, 7, .9, 1)
    # casa do cartógrafo da mina (T2) e casa da última família (T3)
    moldura(44, -26.05, 1.9, V2, 1.7, L='tijsal', p=.4, s=.28); prop('mesa', 42.2, -23.4, 0, 1.5, y=V2 + 2); prop('estante', 45.4, -24.2, -1.57, 1., y=V2 + 2) if 'estante.v' in OBJ or 'estante' in FEITO else caixa((45.4, V2, -25.2), (45.95, V2 + 2., -23.2), 'estante', 1.); parede_(43.4, V2 + 1.7, -22.03, np.pi, 1.7, 1.2, 'papeis'); objeto('lampiao', (42.5, ch(42.5, -23.4, V2 + 2), -23.4), e=.9, col=False); luz(42.8, V2 + 1.8, -23.9, LAMP, 6.5, 1.6, 1); CHAMA.append(dict(t='brasa', p=[42.5, ch(42.5, -23.4, V2 + 2) + .2, -23.4], s=.14)); caixa((41.1, V2, -25.8), (42.4, V2 + .4, -24.7), 'linho', 1.2)
    moldura(35, -26.05, 1.9, V3_, 1.7, L='tijsal', p=.4, s=.28); prop('mesa', 33.4, -24.4, .1, 1.5, y=V3_ + 2); [prop('banco', x, z, a, 1., y=V3_ + 2) for x, z, a in ((33.4, -25.4, 0), (33.6, -23.5, 0))]; objeto('castical', (33.4, ch(33.4, -24.4, V3_ + 2), -24.4), e=.5, col=False); luz(33.6, V3_ + 1.7, -24.4, FOGO, 6, 1.4, 1); CHAMA.append(dict(t='vela', p=[33.4, ch(33.4, -24.4, V3_ + 2) + .46, -24.4], s=.08)); caixa((36., V3_, -25.4), (36.95, V3_ + .45, -23.4), 'linho', 1.2)
    # escada de saída
    tocha(27.05, vRS(28, -40) + 2.1, -40., np.pi / 2, r=8, i=1.7); tocha(29.95, vRS(28, -33) + 2.0, -33., -np.pi / 2, r=8, i=1.7); luz(24.4, 3.4, -28.8, FOGO, 6, .9, 1); objeto('lampiao', (25.2, ch(25.2, -29.7, 3.4), -29.7), e=1.2, col=False); CHAMA.append(dict(t='brasa', p=[25.2, ch(25.2, -29.7, 3.4) + .25, -29.7], s=.15))
elif ETAPA == 'e_agua':
    agua('lago cego', 73, -14, 90, 1, -16.5, .8); agua('costelas', 26, -21, 35, -12, -3.05, .6); agua('escaler', 40, -3, 49.6, 5.4, -6.25, .7)
elif ETAPA == 'e_conchas':
    altar(93.4, -9.6, .6, 'O Jardim Cego', -13.); altar(84.6, -42.4, 1.0, 'Mina de Sal', -16.6) if False else altar(88.9, -44.6, .1, 'Mina de Sal', eRT(88.9) + 2.); altar(41.0, -40.0, 1.2, 'Vila dos Salineiros', V2 + 2.)
