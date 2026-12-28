# AS TERMAS DO REI (embaixo do Paço e do jardim). Não roda sozinho: mundo.py executa em etapas.
#   't_celas': vãos nas paredes que já existiam   't_ter': salas grandes (camada 'ter')   't_ter2': o que passa por baixo delas (camada 'ter2')   't_coisas': tudo que se vê   't_agua': piscinas
# Caminho: ponta oeste da galeria do Paço -> escada -> VESTIÁRIO (concha, os sapatos) -> varanda do SALÃO DAS MÃOS (vê tudo de cima; a porta do fundo está atrás de uma cortina de água fervendo).
#   Dois registros fecham a cortina: um na FORNALHA (pelo porão quente, embaixo do vestiário) e um no fim do CALDÁRIO. O FRIGIDÁRIO liga salão e porão, e esconde um mergulho. Depois do BANHO DA RAINHA, o toucador e a escada dela, que sai ao lado da concha do Paço.
YV, YH, YP, YF, YR, YA_ = -5., -9., -9.4, -10.2, -11.5, -6.6       # vestiário e varanda, salão, porão, fornalha, banho da rainha, passarela da caldeira
HX, HZ0, HZ1 = 105., -92., -66.                                    # salão: meio e pontas
AX, AZ, AR_ = 105., -113.5, 9.5                                    # banho da rainha
def qE(x, z=0): return PC + (YV - PC) * lim((z + 104) / 15.)       # escada da entrada
def qA(x, z): return YH + (YR - YH) * lim((-93.5 - z) / 7.)        # do salão ao banho
def qT(x, z): return YR + .4 + (-6.5 - YR - .4) * lim((x - 112.5) / 9.) # do toucador à volta
def qR(x, z): return -6.5 + (PC + 6.5) * lim((z + 123) / 18.)      # escada da rainha
def qP(x, z): return YP + (YF - YP) * lim((-94.6 - z) / 2.2)       # do porão à fornalha
def abT(eixo, c0, meia, h, f, q=1.15): return lambda x, z: (f(x, z) if callable(f) else f) + h - q * (abs((x if eixo == 'x' else z) - c0) / meia) ** 2.2
dA = lambda i, j: np.hypot(i + .5 - AX, j + .5 - AZ)
if ETAPA == 't_celas':
    for i in (81, 82, 83): ABRE['base', i, -105, 0, 1] = (PC, PC + 2.6) # patamar da escada dos músicos (voltas.py)
    for j in (-103, -102): ABRE['base', 121, j, 1, 0] = (PC, PC + 2.6)
elif ETAPA == 't_ter':
    az = lambda b, alt=2.6: (lambda x, y, z: 'termazul' if y < b + alt else 'estuque'); ba = lambda f: (lambda x, y, z: 'termazul' if y < f(x, z) + 1.5 else 'estuque')
    sala(81, -104, 84, -89, qE, abT('x', 82.5, 1.5, 3.2, qE, .8), 'marmore', ba(qE), 'estuque'); sala(81, -89, 84, -86, YV, YV + 3.0, 'termchao', az(YV, 1.5), 'estuque')
    for i in (81, 82, 83): ABRE['ter', i, -104, 0, -1] = (PC, PC + 2.6)
    sala(84, -89, 85, -86, YV, YV + 2.5, 'termchao', 'termazul', 'estuque'); sala(85, -94, 95, -84, YV, abT('z', -89, 5, 4.1, YV, 1.5), 'termchao', az(YV), 'estuque'); sala(95, -90, 96, -87, YV, YV + 2.6, 'termchao', 'termazul', 'estuque')
    vS = (lambda q: lambda x, z: max(q(x, z), YV + 2.7))(abT('x', HX, 9, 8.0, YH, 3.0)) # a varanda não pode ter o teto na cabeça
    sala(96, -92, 114, -66, YH, vS, 'termchao', lambda x, y, z: 'termazul' if y < YH + 3.2 or YV < y < YV + 1.6 else 'estuque', 'estuque')
    sala(101, -86, 109, -74, YH - 1.5, vS, 'mosaico', 'termazul', 'estuque')
    for j in (-86, -85): ABRE['ter', 96, j, -1, 0] = (YH, YH + 2.4)
    # frigidário
    sala(93, -76, 96, -73, YH, YH + 2.6, 'termchao', 'termazul', 'estuque'); sala(84, -82, 93, -67, YH, lambda x, z: -4.2 - 1.5 * min(1.3, np.hypot((x - 88.5) / 4.5, (z + 74.5) / 7.5)) ** 2, 'marmore', az(YH, 2.0), 'estuque')
    for i in range(85, 92):
        for j in range(-78, -71):
            if np.hypot(i + .5 - 88.5, j + .5 + 74.5) < 3.3: sala(i, j, i + 1, j + 1, YH - 3.6, CEL[i, j][1], 'mosaico', 'termazul', 'estuque')
    for i in (87, 88): ABRE['ter', i, -82, 0, -1] = (YH, YH + 2.3)
    for i in (87, 88): ABRE['ter', i, -72, 0, 1] = (YH - 3.6, YH - 1.7)
    # caldário
    sala(114, -83, 117, -80, YH, YH + 2.6, 'termchao', 'termazul', 'estuque'); vC = abT('x', 121, 4, 5.4, YH, 1.9); sala(117, -95, 125, -64, YH, vC, 'termchao', az(YH, 2.0), 'estuque')
    for z0 in (-90, -81, -72): sala(119, z0, 123, z0 + 5, YH - 1.3, vC, 'mosaico', 'termazul', 'estuque')
    sala(114, -92, 117, -90, YH, YH + 2.4, 'termchao', 'termazul', 'estuque')
    # escadaria e banho da rainha
    sala(103, -103, 107, -92, qA, abT('x', 105, 2, 4.4, qA, 1.1), 'marmore', ba(qA), 'estuque')
    for i in range(int(AX - AR_) - 1, int(AX + AR_) + 2):
        for j in range(int(AZ - AR_) - 2, int(AZ + AR_) + 2):
            if dA(i, j) < AR_ + .8 and not (103 <= i < 107 and j >= -103):
                sala(i, j, i + 1, j + 1, YR, 0., 'termchao', 'termazul', None)
    for i in range(94, 117):
        for j in range(-125, -102):
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if (i, j) in CEL and dA(i, j) < AR_ + .8 and (i + d[0], j + d[1]) not in CEL: FURO.add((i, j, *d))
    for i in range(103, 107): FURO.add((i, -104, 0, 1)); FURO.add((i, -103, 0, -1))
elif ETAPA == 't_ter2':

    sala(95, -86, 96, -84, YH, YH + 2.4, 'laje', 'parede', 'teto'); sala(94, -86, 95, -84, lambda x, z: YP + (YH - YP) * (x - 94), -6.6, 'laje', 'parede', 'teto'); sala(85, -95, 94, -83, YP, YP + 2.75, 'laje', 'parede', 'teto', 'parede_m')
    for j in (-86, -85): ABRE['ter2', 95, j, 1, 0] = (YH, YH + 2.4)
    sala(87, -83, 89, -82, lambda x, z: YP + (YH - YP) * (z + 83), YH + 2.3, 'laje', 'parede', 'teto')
    for i in (87, 88): ABRE['ter2', i, -83, 0, 1] = (YH, YH + 2.3)
    sala(88, -97, 91, -95, qP, lambda x, z: qP(x, z) + 2.75, 'laje', 'parede', 'teto', 'parede_m'); sala(84, -121, 94, -97, YF, abT('x', 89, 5, 7.4, YF, 2.4), 'laje', 'parede', 'teto', 'parede_m')
    # mergulho escondido do frigidário
    f_ = YH - 3.6; ABRE['ter2', 87, -71, 0, -1] = ABRE['ter2', 88, -71, 0, -1] = (f_, f_ + 1.9); tu = lambda x, z: f_ + 2.5 * lim((z + 66.) / 3.); sala(87, -71, 89, -66, f_, f_ + 1.9, 'mosaico', 'limo', 'teto'); sala(86, -66, 92, -59, tu, f_ + 5.2, 'mosaico', 'termazul', 'teto')
    # toucador e escada da rainha
    sala(103, -124, 107, -123, lambda x, z: YR + .4 * lim(-123 - z), YR + 2.9, 'marmore', 'termazul', 'estuque'); sala(99, -127, 112, -124, lambda x, z: YR + .4 * lim((-123.5 - z) / .5), YR + 3.5, 'marmore', lambda x, y, z: 'termazul' if y < YR + 1.6 else 'damasco', 'estuque')
    for i in range(103, 107): ABRE['ter2', i, -124, 0, 1] = (YR, YR + 2.9); FURO.add((i, -123, 0, -1)); FURO.add((i, -124, 0, 1))
    sala(112, -127, 122, -124, qT, lambda x, z: qT(x, z) + 3.0, 'marmore', lambda x, y, z: 'termazul' if y < qT(x, z) + 1.5 else 'estuque', 'estuque'); sala(122, -127, 125, -123, -6.5, -3.4, 'termchao', lambda x, y, z: 'termazul' if y < -5. else 'estuque', 'estuque')
    sala(122, -123, 125, -105, qR, lambda x, z: qR(x, z) + 2.95, 'marmore', lambda x, y, z: 'termazul' if y < qR(x, z) + 1.4 else 'estuque', 'estuque'); sala(122, -105, 125, -101, PC, PC + 2.9, 'termchao', lambda x, y, z: 'termazul' if y < PC + 1.4 else 'estuque', 'estuque')
    for j in (-103, -102): ABRE['ter2', 122, j, -1, 0] = (PC, PC + 2.6)
elif ETAPA == 't_coisas':
    _tri = None; PISO(0, 20); q = np.random.default_rng(4343); OLEO = (1., .64, .30); QUEN = (1., .50, .20); TURQ = (.36, .86, .84); FRIA = (.34, .62, .92); at = lambda *a: np.array(a, float)
    def lamp4(x, z, y, r=8., i=1.4, c=OLEO): # lampião de latão furado, pendurado: estrelas de luz
        t = topo_(x, y, z); pau((x, y + .36, z), (x, t + .05, z), .014, 'corrente', 3); torno([(0, -.30), (.05, -.24), (.13, -.15)], 8, x, y, z, 'ouro', col=False); torno([(.13, -.15), (.20, .0), (.17, .14)], 8, x, y, z, 'linho', col=False, luz=2.7); torno([(.18, .13), (.12, .22), (.05, .28), (.05, .36), (0, .38)], 8, x, y, z, 'ouro', col=False); torno([(.205, -.03), (.225, .0), (.205, .03)], 8, x, y, z, 'ouro', col=False); CHAMA.append(dict(t='brasa', p=[x, y + .04, z], s=.17)); luz(x, y - .1, z, c, r, i, 1)
    def colT(x, z, y0, y1, r=.36, L='marmore'): # coluna de mármore com capitel dourado, anel azul na base
        torno([(r * 1.5, 0), (r * 1.5, .20), (r * 1.2, .34), (r, .46)], 10, x, y0, z, 'marmore'); h = y1 - y0; n = max(1, round((h - 1.2) / 1.3)); torno([(r, .46), (r, 1.4)], 10, x, y0, z, 'termazul', uv=(1.13, 1.)); torno([(r * 1.1, 1.4), (r * 1.1, 1.5)], 10, x, y0, z, 'ouro', col=False)
        torno([(r, 1.5 + (h - 2.1) * k / n) for k in range(n + 1)], 10, x, y0, z, L); torno([(r * 1.08, h - .6), (r * 1.2, h - .52), (r * 1.08, h - .46), (r * 1.75, h - .10), (r * 1.75, h)], 8, x, y0, z, 'ouro', col=False)
    def arcoF(a, b, y, L='termazul', esp=.5, sobe=.5, alt=.62): # arco de ferradura de coluna a coluna
        a, b = np.array(a, float), np.array(b, float); d = b - a; c = np.linalg.norm(d); d /= c; s = np.array([-d[1], d[0]]); R0 = c / 2 - .12; n = 11; Q, U, Q2, U2 = [], [], [], []; an = np.linspace(-.42, np.pi + .42, n + 1); m = (a + b) / 2; kx_ = R0 / (R0 * 1.)
        p = lambda t, r, e: [m[0] + d[0] * -np.cos(t) * r + s[0] * e, y + sobe + np.sin(t) * r, m[1] + d[1] * -np.cos(t) * r + s[1] * e]
        for k in range(n):
            t, w = an[k], an[k + 1]; r0, r1 = R0 * .93, R0 * .93 + alt; e = esp / 2; L2 = Q if k % 2 == 0 else Q2; V2 = U if k % 2 == 0 else U2
            for o, u in (([p(t, r0, e), p(w, r0, e), p(w, r1, e), p(t, r1, e)], 0), ([p(w, r0, -e), p(t, r0, -e), p(t, r1, -e), p(w, r1, -e)], 0), ([p(t, r0, -e), p(w, r0, -e), p(w, r0, e), p(t, r0, e)], 1), ([p(t, r1, e), p(w, r1, e), p(w, r1, -e), p(t, r1, -e)], 1)): L2.append(o); V2.append([[0, .3], [.3, .3], [.3, 0], [0, 0]])
        for A_, B_, tx in ((Q, U, L), (Q2, U2, 'marmore')):
            A_ = np.array(A_); poe(np.concatenate([A_[:, [0, 1, 2]], A_[:, [0, 2, 3]]]), np.concatenate([np.array(B_, float)[:, [0, 1, 2]], np.array(B_, float)[:, [0, 2, 3]]]), tx, col=False, g='duplo')
    def bancoT(x0, z0, x1, z1, y, h=.46): caixa((x0, y, z0), (x1, y + h, z1), 'marmore', 1.4, uv=1.4); caixa((x0 - .03, y + h, z0 - .03), (x1 + .03, y + h + .07, z1 + .03), 'marmore', 1.4, uv=1.4)
    def pano(x, z, y1, w, h, a, L='toalha', **k): carta((x, y1, z), w, h, a, L, max(1, w / 1.2), max(1, h / 1.2), nx=3, ny=3, **k)
    def cano(P_, r=.16, L='cobre', n=7): # cano com flanges nas emendas
        for a, b in zip(P_[:-1], P_[1:]): pau(a, b, r, L, n); [pau(at(*p) - (at(*b) - at(*a)) / np.linalg.norm(at(*b) - at(*a)) * .06, at(*p) + (at(*b) - at(*a)) / np.linalg.norm(at(*b) - at(*a)) * .06, r * 1.45, 'ferrugem', n, col=False) for p in (a, b)]
    def grade_(x, z, y, w=1.1): # ralo no chão de onde sai o vapor (o jogo cuida do vapor)
        caixa((x - w / 2, y, z - w / 2), (x + w / 2, y + .025, z + w / 2), 'ferrugem', 1.2, uv=.7, faces='YxXzZ', col=False); [caixa((x - w / 2 + .10 + k * (w - .2) / 5, y + .025, z - w / 2 + .08), (x - w / 2 + .15 + k * (w - .2) / 5, y + .05, z + w / 2 - .08), 'aco', 1.2, faces='YxX', col=False) for k in range(6)]
    def estrela_(x, z, y, r=.55, i=1.5, c=TURQ, h=6., feixe=1): # claraboia em estrela de oito pontas no teto, com a coluna de luz
        t = topo_(x, y, z) - .05; an = np.arange(17) * np.pi / 8; R_s = np.where(np.arange(17) % 2 == 0, r, r * .62); Q = [[[x, t, z], [x + R_s[k] * np.cos(an[k]), t, z + R_s[k] * np.sin(an[k])], [x + R_s[k + 1] * np.cos(an[k + 1]), t, z + R_s[k + 1] * np.sin(an[k + 1])]] for k in range(16)]; poe(np.array(Q), np.full((16, 3, 2), .5) + np.array(Q)[..., [0, 2]] * .1, 'vidro', col=False, luz=3., g='duplo')
        if feixe: FEIXE.append(dict(p=[x, y, z], h=t - y, r0=r * 1.5, r1=r * .75, c=c)); luz(x, t - .8, z, c, h, i)
    # ================ ENTRADA: a boca de bronze na ponta da galeria, os degraus, e a primeira nuvem
    moldura(82.5, -103.98, 2.5, PC, 1.75, p=.5, s=.25, L='marmore'); caixa((80.95, PC + 2.60, -104.20), (84.05, PC + 3.22, -103.9), 'marmore', 1.2, uv=1.2, col=False); [caixa((82.5 + g_ * d - .026, PC + 1.70 + max(0., 1.38 ** 2 - d * d) ** .5, -104.10), (82.5 + g_ * d + .026, PC + 2.75, -103.90), 'arenito', 1., uv=1., col=False) for g_ in (-1, 1) for d in np.arange(.95, 1.5, .05)]; degZ(81, 84, -104, -89, qE, 24, 'marmore'); lamp4(82.5, -102.2, qE(0, -102.2) + 2.3, 6.5, 1.2); lamp4(82.5, -96., qE(0, -96.) + 2.35, 7.5, 1.2); lamp4(82.5, -87.5, YV + 2.2, 6.5, 1.2)
    pau((81.12, PC + .92, -104), (81.12, YV + .92, -89), .035, 'ouro', 6); [pau((81.0, qE(0, z) + .92, z), (81.12, qE(0, z) + .92, z), .03, 'ouro', 4, col=False) for z in np.arange(-103.5, -89, 2.4)]
    # ================ VESTIÁRIO: nichos com a roupa dobrada de quem entrou, e sessenta e três pares de sapato em fila, esperando
    moldura(85.0, -87.5, 3., YV, 1.75, 'z', p=.5, s=.34, L='marmore'); moldura(95.0, -88.5, 3., YV, 1.8, 'z', p=.5, s=.34, L='marmore')
    for z, s in ((-93.98, 1), (-84.02, -1)):
        for k in range(8):
            x = 86.1 + k * 1.12
            for y in (YV + 1.0, YV + 1.85):
                caixa((x - .42, y, min(z, z + s * .34)), (x + .42, y + .05, max(z, z + s * .34)), 'marmore', 1.2, col=False); [caixa((x + e * .42 - .04, y, min(z, z + s * .34)), (x + e * .42 + .04, y + .80, max(z, z + s * .34)), 'marmore', 1.2, col=False) for e in (-1, 1)]
                if q.random() < .84: h_ = 0; [caixa((x - .27 + q.normal() * .02, y + .05 + m * .09, min(z + s * .05, z + s * .30)), (x + .27 + q.normal() * .02, y + .13 + m * .09, max(z + s * .05, z + s * .30)), str(q.choice(['toalha', 'pano', 'linho', 'toalha'])), 1.2, uv=.8, col=False) for m in range(int(q.integers(2, 6)))]
            caixa((x - .46, YV + 2.65, min(z, z + s * .38)), (x + .46, YV + 2.74, max(z, z + s * .38)), 'marmore', 1.2, col=False) if k < 9 else None
        caixa((85.6, YV, min(z, z + s * .62)), (94.4, YV + .46, max(z, z + s * .62)), 'marmore', 1.4, uv=1.4); caixa((85.5, YV, min(z, z + s * .40)), (94.5, YV + 2.9, max(z, z + s * .40)), 'laje', 3, g='invisivel')
    def par_(x, z, a, y, L): # dois sapatos lado a lado
        M = ry(a); [(caixa((e * .085 - .045, 0, -.13), (e * .085 + .045, .05, .13), L, 1.2, uv=.5, M=M, t=(x, y, z), faces='xXYzZ', col=False), caixa((e * .085 - .04, .05, -.13), (e * .085 + .04, .12, -.01), L, 1.2, uv=.5, M=M, t=(x, y, z), faces='xXYzZ', col=False)) for e in (-1, 1)]
    n_ = 0
    for z in (-92.6, -91.95, -91.3):
        for k in range(21): par_(86.3 + k * .32, z, np.pi + q.normal() * .08, YV, str(q.choice(['couro', 'tabua2', 'couro', 'carvao']))); n_ += 1
    print('pares de sapato', n_); bancoT(88.2, -86.6, 92.6, -85.9, YV); torno([(.5, 0), (.5, .5), (.62, .62), (.62, .70), (0, .70)], 10, 90.2, YV, -88.9, 'marmore'); objeto('vaso', (90.2, YV + .7, -88.9), e=1.1, col=False)
    lamp4(87.6, -89., YV + 2.6, 8., 1.4); lamp4(92.6, -89., YV + 2.6, 8., 1.4)
    # ================ SALÃO DAS MÃOS: varanda, colunas, a piscina comprida e, no fundo, as mãos de pedra
    BX = 99.; caixa((96, YV - .42, HZ0), (BX, YV, HZ1), 'marmore', 1.5, uv=2., faces='yXZz'); caixa((96, YV - .02, HZ0), (BX, YV + .0, HZ1), 'termchao', 1.5, faces='Y'); caixa((BX, YV - .42, -69), (110.4, YV, HZ1), 'marmore', 1.5, uv=2., faces='yzX'); caixa((BX, YV - .02, -69), (110.4, YV, HZ1), 'termchao', 1.5, faces='Y')
    CO = (-90.6, -86.9, -83.1, -79.3, -75.5, -71.7, -68.6)
    for x in (BX - .15, 111.15):
        for z in CO:
            if x > 110 and z > -70: continue
            colT(x, z, YH, YV - .42 if x < 100 else YV + .2); x < 100 and torno([(.15, 0), (.10, .10), (.10, 1.9), (.18, 2.1), (.18, 2.2)], 8, x, YV, z, 'marmore', col=False)
        for a, b in zip(CO[:-1], CO[1:]):
            if x > 110 and b > -70: continue
            arcoF((x, a), (x, b), YV - 2.75 if x < 100 else YV + .15, esp=.4, sobe=.35) if x > 100 else None
    for a, b in zip((HZ0 + .1,) + CO, CO + (HZ1,)): # parapeito vazado de latão
        if b - a > .6 and not (b > -69.5): balaustre((BX - .15, a + .12), (BX - .15, b - .12), YV, .92, 'marmore'); barreira((BX - .15, a), (BX - .15, b), YV, 1.2)
    balaustre((BX, -68.9), (110.3, -68.9), YV, .92, 'marmore'); barreira((BX - .1, -68.9), (110.4, -68.9), YV, 1.2); [colT(x, -68.85, YH, YV - .42, .3) for x in (102.6, 106.4, 110.2)]
    # escada da varanda até o chão, encostada na parede leste
    caixa((111.1, YH, -69.3), (113.99, YV - .40, -69.02), 'termazul', 1.4, faces='zZxX')
    n = 14; [caixa((111.1, YV - 4. * (k + 1) / n - .30, -69 - 7.4 * (k + 1) / n), (113.98, YV - 4. * (k + 1) / n + .0, -69 - 7.4 * k / n), 'marmore', 1.5, faces='YzxX', col=False) for k in range(n)]; caixa((110.4, YV - .42, -69), (114, YV, HZ1), 'marmore', 1.5, faces='yzx'); caixa((110.4, YV - .02, -69), (114, YV, HZ1), 'termchao', 1.5, faces='Y')
    quads([[[111.1, YV, -69], [114, YV, -69], [114, YH, -76.4], [111.1, YH, -76.4]]], [[[0, 0]] * 4], 'laje', g='invisivel'); [caixa((111.1, YH, -69 - 7.4 * (k + 1) / n), (111.35, YV - 4. * (k + 1) / n, -69 - 7.4 * k / n), 'termazul', 1.5, faces='xXzZ') for k in range(n - 1)]; pau((111.2, YV + .92, -69), (111.2, YH + .92, -76.4), .05, 'ouro', 6); barreira((111.2, -76.4), (111.2, -69), YH, 5.1)
    for z in np.arange(-75.6, -69, 1.6): y_ = YV - 4. * (-69 - z) / 7.4; pau((111.2, y_, z), (111.2, y_ + .92, z), .03, 'ouro', 4, col=False)
    # piscina: borda, degraus nas duas pontas, os peixes de latão que cospem água
    for a, b in (((100.6, -86.4), (109.4, -86)), ((100.6, -74), (109.4, -73.6)), ((100.6, -86), (101, -74)), ((109, -86), (109.4, -74))): caixa((a[0], YH, a[1]), (b[0], YH + .10, b[1]), 'marmore', 1.4)
    escadinha(103, 107, -84.2, -86, YH - 1.5, YH + .05, 'z', 5); escadinha(103, 107, -75.8, -74, YH - 1.5, YH + .05, 'z', 5)
    # as mãos: a mão do próprio jogo, em concha, vinte vezes maior, saindo da parede
    import json as js_; PJ = open(AQUI + '/../codigo/pegadas.js').read(); pg = lambda n: js_.loads(re_.search(n + r' = (\[.*?\])[,;]\s*(?:[A-Z]|\n)', PJ, re_.S)[1]) if n != 'PAI' else js_.loads(re_.search(r'PAI = (\[.*?\])', PJ)[1])
    import re as re_; JO_ = np.array(js_.loads(PJ[PJ.index('JUNTA = ') + 8:PJ.index(', EIXO = ')])); EI_ = np.array(js_.loads(PJ[PJ.index('EIXO = ') + 7:PJ.index(', PAI = ')])); PA_ = js_.loads(PJ[PJ.index('PAI = ') + 6:PJ.index(', PONTA = ')])
    V_, F_, I_, W_ = (GEN['maov.' + k].copy() for k in 'vfiw'); V_ = V_.astype(float)
    def rot_(e, a): e = e / np.linalg.norm(e); K_ = np.array([[0, -e[2], e[1]], [e[2], 0, -e[0]], [-e[1], e[0], 0]]); return np.eye(3) + np.sin(a) * K_ + (1 - np.cos(a)) * K_ @ K_
    DB = {0: (10, 14, 10), 1: (26, 24, 18), 2: (30, 24, 18), 3: (32, 26, 18), 4: (34, 26, 20)}; MT = [np.eye(4) for _ in range(17)]
    for b in range(2, 17): f_, k_ = divmod(b - 2, 3); R_h = np.eye(4); A_ = rot_(EI_[b], np.radians(DB[f_][k_])); R_h[:3, :3] = A_; R_h[:3, 3] = JO_[b] - A_ @ JO_[b]; MT[b] = MT[PA_[b]] @ R_h
    MT = np.array(MT); VP = sum(np.einsum('nij,nj->ni', MT[I_[:, k], :3, :3], V_) + MT[I_[:, k], :3, 3] for k in range(1)) if I_.shape[1] == 1 else sum(W_[:, [k]] * (np.einsum('nij,nj->ni', MT[I_[:, k], :3, :3], V_) + MT[I_[:, k], :3, 3]) for k in range(I_.shape[1]))
    MZ = -92.; E_ = 21.; 
    for e in (-1, 1): # palma para cima (y vira), dedos para o salão (−z vira +z), as duas encostadas pelo mindinho
        P_ = VP * [1, -1, -1]; P_ = P_ * [e, 1, 1]; f2 = F_ if e > 0 else F_[:, ::-1]; M = ry(e * .20) @ rz(e * .30) @ rx(.16); P_ = P_ @ M.T; P_ = P_[:, :] * E_; u_ = np.stack([P_[:, 0] + P_[:, 1] * .3, P_[:, 2]], 1) / 2.4
        sg_ = 1 if (np.cross(P_[f2[:, 1]] - P_[f2[:, 0]], P_[f2[:, 2]] - P_[f2[:, 0]]) * (P_[f2].mean(1) - P_.mean(0))).sum() > 0 else -1; f2 = f2 if sg_ > 0 else f2[:, ::-1]; hm = V_[:, 2] < -.03; xm = P_[hm, 0].max() if e < 0 else P_[hm, 0].min(); malha(P_, f2, u_, 'marmore', t=(HX - xm + e * .22, -4.0, MZ + 2.2), col=False, luz=1.15)
    caixa((HX - 3.4, -5.6, MZ), (HX + 3.4, -5.25, MZ + .9), 'marmore', 1.4, col=False)
    moldura(HX, MZ + .02, 4., YH, 1.7, p=.7, s=.42, L='marmore'); caixa((102.3, YH, -91.2), (107.7, YH + .02, -89.9), 'aco', 1.2, uv=.8, faces='Y', col=False); [caixa((102.35 + k * .36, YH + .02, -91.2), (102.42 + k * .36, YH + .05, -89.9), 'ferrugem', 1.2, faces='YxX', col=False) for k in range(15)]
    for x, z in ((HX, -84.), (HX, -76.), (102.2, -80.), (107.8, -80.)): estrela_(x, z, YH, .62, 1.5, TURQ, 9., 1)
    for x, z in ((102.6, -89.), (107.4, -89.), (102.6, -71.), (107.4, -71.)): estrela_(x, z, YH, .34, 0, TURQ, 5., 0)
    for x, z in ((97.4, -81.), (97.4, -73.), (112.6, -86.), (112.6, -78.4)): lamp4(x, z, YH + 2.15, 7., 1.25)
    for x, z in ((97.5, -88.6), (97.5, -78.), (104.5, -67.4)): lamp4(x, z, YV + 2.0, 6.5, 1.1)
    luz(HX, -3.6, -88.2, (1., .74, .48), 7.5, 1.9); luz(HX, YH + .8, -80., TURQ, 7., 1.3); luz(HX, YH + 1.2, -90.2, (1., .62, .34), 5., 1.1)
    for z in (-88.6, -71.): bancoT(112.6, z - .9, 113.5, z + .9, YH) if z < -80 else None
    for x, z, a in ((98.5, -90.2, 0), (113.88, -86.4, -np.pi / 2), (113.88, -73., -np.pi / 2)): pano(x, z, YH + 2.4 if x > 100 else YV + 2.2, 1.0, 1.7, a) if x > 100 else None
    # canos que correm na parede, do fogo para as piscinas
    cano(((96.25, -5.9, -91.8), (96.25, -5.9, -66.4)), .13); cano(((113.72, -3.4, -91.8), (113.72, -3.4, -69.4)), .15); cano(((113.72, -3.4, -90.6), (113.72, -5.6, -90.6)), .11)
    moldura(96., -85., 2., YH, 1.65, 'z', p=.5, s=.3, L='marmore'); moldura(96., -74.5, 3., YH, 1.75, 'z', p=.5, s=.32, L='marmore'); moldura(114., -81.5, 3., YH, 1.75, 'z', p=.5, s=.32, L='marmore'); moldura(114., -91., 2., YH, 1.65, 'z', p=.4, s=.3, L='marmore')
    # ================ FRIGIDÁRIO: azul, quieto, água parada e funda
    pf = {(i, j) for i in range(85, 92) for j in range(-78, -71) if np.hypot(i + .5 - 88.5, j + .5 + 74.5) < 3.3}
    for a in np.arange(6) * np.pi / 3 + .52: x, z = 88.5 + 4.05 * np.sin(a) * 1.0, -74.5 + 5.2 * np.cos(a); colT(x, z, YH, topo_(x, YH + 2, z) + .05, .26)
    estrela_(88.5, -74.5, YH, .8, 2.0, FRIA, 9.5, 1); [luz(x, YH + 1.5, z, FRIA, 6., .9) for x, z in ((86., -80.4), (91., -68.6))]; luz(88.5, YH - 2.6, -74.5, FRIA, 5., 1.2)
    for x0, z0, x1, z1 in ((84.02, -81., 84.6, -78.4), (84.02, -70.6, 84.6, -68.2), (92.4, -71.4, 92.98, -68.4)): bancoT(x0, z0, x1, z1, YH)
    pano(84.06, -79.7, YH + 2.3, 1.6, 1.5, np.pi / 2); pano(92.94, -69.9, YH + 2.3, 1.4, 1.5, -np.pi / 2); moldura(88., -82., 2., YH, 1.6, p=.4, s=.28)
    n = 7; [caixa((87.6, YH - 3.6, -78. + .34 * k), (89.4, YH - .5 * k - .2, -78. + .34 * (k + 1)), 'marmore', 1.4, faces='xXYZ', col=False) for k in range(n)]; quads([[[87.6, YH, -78.], [87.6, YH - 3.6, -75.4], [89.4, YH - 3.6, -75.4], [89.4, YH, -78.]]], [[[0, 0]] * 4], 'laje', g='invisivel')
    f_ = YH - 3.6; luz(88.5, f_ + 1., -68.5, FRIA, 4., .7); luz(89., f_ + 4., -61.5, (1., .78, .42), 6.5, 1.3, 1); torno([(.06, 0), (.16, .05), (.14, .12), (0, .10)], 8, 90.9, f_ + 2.5, -59.6, 'ouro', col=False); CHAMA.append(dict(t='vela', p=[90.9, f_ + 2.68, -59.6], s=.08)); bancoT(86.05, -61.4, 86.7, -59.4, f_ + 2.5); [par_(87.2 + k * .34, -59.5, .1 * k, f_ + 2.5, 'couro') for k in range(1)]
    # ================ PORÃO QUENTE: uma floresta de pilares de tijolo que segura o chão do vestiário; o calor passa por aqui
    for x in np.arange(86.2, 94, 1.95):
        for z in np.arange(-94., -83.5, 1.9):
            if (abs(x - 89.5) < 1.7 and z < -93) or (abs(x - 88.) < 1.25 and z > -85) or (x > 93.3 and z > -87) or (abs(z + 85) < .9 and x > 92): continue
            w = .27; caixa((x - w - .10, YP, z - w - .10), (x + w + .10, YP + .18, z + w + .10), 'parede_m', 1.2, faces='xXzZY'); caixa((x - w, YP + .18, z - w), (x + w, YP + 2.5, z + w), 'parede', 1.2, uv=1.3, faces='xXzZ'); caixa((x - w - .12, YP + 2.42, z - w - .12), (x + w + .12, YP + 2.76, z + w + .12), 'parede_m', 1.2, faces='xXzZy')
    for x, z, i in ((89.5, -93.4, 1.6), (86.8, -90.2, .9), (92.4, -89.4, .9), (90.4, -86.2, .7)): luz(x, YP + .5, z, QUEN, 5.2, i, 1)
    for x, z in ((87.2, -92.2), (91.1, -91.1), (88.2, -88.3), (92.1, -87.2)): torno([(.42, .01), (.30, .05), (0, .07)], 8, x, YP, z, 'carvao', col=False); CHAMA.append(dict(t='brasa', p=[x, YP + .10, z], s=.28))
    cano(((85.3, YP + 2.1, -94.8), (85.3, YP + 2.1, -83.3)), .14); cano(((93.6, YP + 2.2, -95.05), (93.6, YP + 2.2, -87.2)), .12)
    # ================ FORNALHA: a caldeira de bronze com cara de leão, a passarela e o registro lá em cima
    moldura(89.5, -97.02, 3., YF, 1.9, p=.5, s=.36, L='parede_m', arq=True); CX_, CZ_, CR = 89., -111.6, 2.75
    torno([(CR + .35, 0), (CR + .35, .5), (CR, .62), (CR, 1.7), (CR + .07, 1.75), (CR + .07, 1.9), (CR, 1.95), (CR, 3.2), (CR + .07, 3.25), (CR + .07, 3.4), (CR, 3.45), (CR * .93, 4.4), (CR * .68, 5.1), (CR * .30, 5.5), (.42, 5.62), (.42, 6.4), (.60, 6.5), (.60, 6.75), (.42, 6.8), (.42, 7.6)], 20, CX_, YF, CZ_, 'caldeira', uv=(2., 2.))
    # boca do fogo: arco aberto na barriga, com grelha
    bz = CZ_ + CR; caixa((CX_ - 1.25, YF, bz - .5), (CX_ + 1.25, YF + .55, bz + .55), 'parede_m', 1.2); [caixa((CX_ + s * 1.1 - .22, YF + .55, bz - .7), (CX_ + s * 1.1 + .22, YF + 1.9, bz + .30), 'caldeira', 1.2) for s in (-1, 1)]; caixa((CX_ - 1.32, YF + 1.9, bz - .8), (CX_ + 1.32, YF + 2.3, bz + .34), 'caldeira', 1.2); caixa((CX_ - .9, YF + .55, bz - .28), (CX_ + .9, YF + 1.9, bz - .20), 'carvao', 1.2, luz=2.6, faces='Z', col=False); [pau((CX_ - .75 + k * .25, YF + .55, bz + .12), (CX_ - .75 + k * .25, YF + 1.9, bz + .12), .035, 'ferrugem', 4, col=False) for k in range(7)]
    for x in (-.5, 0., .5): CHAMA.append(dict(t='fogueira', p=[CX_ + x, YF + .85, bz + .02], s=.62))
    luz(CX_, YF + 1.2, bz + 1.0, QUEN, 9.5, 3.2, 1); luz(CX_, YF + 1.6, bz + 4.4, QUEN, 8., 1.3, 1); objeto('leao', (CX_, YF + 2.95, bz - .02), e=1.5, col=False)
    # carvoeira
    for k in range(34): a, d = q.uniform(0, 6.28), abs(q.normal()) * .9; x, z = 92.6 + d * np.cos(a) * .8, -101.4 + d * np.sin(a) * 1.4; e = q.uniform(.14, .30); torno([(e * .7, 0), (e, e * .5), (e * .4, e * 1.1), (0, e * 1.1)], 5, min(x, 93.7), YF + max(0, .62 - d * .5), z, 'carvao', col=False)
    torno([(1.35, 0), (.9, .45), (.3, .85), (0, .88)], 9, 92.7, YF, -101.4, 'carvao'); pau((91.2, YF + .1, -100.2), (92.1, YF + 1.35, -100.9), .03, 'tabua2', 5, col=False); caixa((-.16, 0, -.02), (.16, .3, .02), 'ferrugem', M=rx(-.5), t=(91.05, YF, -100.05), col=False)
    # passarela em volta da caldeira: sobe pela parede oeste
    n = 13; WZ = lambda k: -99. - 6.6 * k / n; PH = YA_ - YF
    [caixa((84, YF + PH * (k + 1) / n - .12, WZ(k + 1)), (85.7, YF + PH * (k + 1) / n, WZ(k)), 'ferrugem', 1.4, uv=1., faces='YyzZX', col=False) for k in range(n)]; quads([[[84, YF, WZ(0)], [85.7, YF, WZ(0)], [85.7, YA_, WZ(n)], [84, YA_, WZ(n)]]], [[[0, 0]] * 4], 'laje', g='invisivel')
    for a, b in (((84, -119.2), (85.7, WZ(n))), ((84, -121), (94, -119.2)), ((92.3, -119.2), (94, -107.6))): caixa((a[0], YA_ - .12, a[1]), (b[0], YA_, b[1]), 'ferrugem', 1.4, uv=1.)
    for a, b in (((85.62, -119.2), (85.62, WZ(n))), ((85.62, -119.28), (92.38, -119.28)), ((92.38, -119.2), (92.38, -107.6)), ((92.38, -107.68), (93.98, -107.68))):
        a, b = np.array(a), np.array(b); pau((a[0], YA_ + .95, a[1]), (b[0], YA_ + .95, b[1]), .035, 'ferrugem', 5, col=False); pau((a[0], YA_ + .5, a[1]), (b[0], YA_ + .5, b[1]), .025, 'ferrugem', 4, col=False); barreira(tuple(a), tuple(b), YA_, 1.25); L_ = np.linalg.norm(b - a); [pau((*(a + (b - a) * t)[:1], YA_, (a + (b - a) * t)[1]), (*(a + (b - a) * t)[:1], YA_ + .95, (a + (b - a) * t)[1]), .03, 'ferrugem', 4, col=False) for t in np.linspace(0, 1, max(2, int(L_ / 1.5) + 1))]
    pau((85.62, YF + .95, WZ(0)), (85.62, YA_ + .95, WZ(n)), .035, 'ferrugem', 5, col=False); [pau((x, YF - .06, WZ(0)), (x, YA_ - .1, WZ(n)), .07, 'ferrugem', 5, col=False) for x in (84.1, 85.6)]; barreira((85.66, WZ(n)), (85.66, WZ(0) - 1.2), YF, PH + 1.); [pau((x, YF, z), (x, YA_, z), .06, 'ferrugem', 5) for x, z in ((85.6, -106.2), (85.6, -112.6), (85.6, -119.2), (92.4, -119.2), (92.4, -113.4), (92.4, -107.7))]
    cano(((CX_, YF + 6.9, CZ_), (CX_, YF + 6.9, -97.1)), .26, 'cobre', 8); cano(((CX_ + 2.6, YF + 3.22, CZ_ - .6), (93.7, YF + 3.22, CZ_ - .6)), .17) ; cano(((93.5, YA_ + 1.1, -109.), (93.5, YF + 6.4, -109.)), .15)
    lamp4(89., -101.6, YF + 3.4, 7.5, 1.1); lamp4(84.9, -115.4, YA_ + 2.05, 6., 1.1); lamp4(93.1, -114.6, YA_ + 2.05, 6., 1.1); lamp4(89, -120.1, YA_ + 2., 5.5, 1.1); lamp4(92.6, -120.4, YF + 2.6, 5.5, 1.1)
    # ================ CALDÁRIO: três tanques fumegando, colunas baixas, quase não se vê a outra ponta
    for z0 in (-90, -81, -72):
        for a, b in (((118.7, z0 - .3), (123.3, z0)), ((118.7, z0 + 5), (123.3, z0 + 5.3)), ((118.7, z0), (119, z0 + 5)), ((123, z0), (123.3, z0 + 5))): caixa((a[0], YH, a[1]), (b[0], YH + .10, b[1]), 'marmore', 1.4)
        escadinha(119.6, 122.4, z0 + 1.5, z0, YH - 1.3, YH + .05, 'z', 4); luz(121, YH - .5, z0 + 2.5, QUEN, 5.5, 1.3); estrela_(121, z0 + 2.5, YH, .55, 1.3, TURQ, 6.5, 1)
    for z in (-92.6, -83.4, -82.6 + 5.0 + 3.2, -65.4):
        for x in (118.2, 123.8): colT(x, z, YH, topo_(x, YH + 2, z) + .05, .28)
    for z in (-86.9, -78., -69.): lamp4(117.8, z, YH + 2.1, 6., 1.1); lamp4(124.2, z, YH + 2.1, 6., 1.1)
    for z0 in (-88.8, -79.8, -70.8): bancoT(124.3, z0, 124.98, z0 + 2.4, YH)
    for z in (-85.8, -68.6): pano(124.94, z, YH + 2.3, 1.4, 1.6, -np.pi / 2)
    GR_T = [(118., -88.), (124., -84.2), (118., -79.), (121., -74.6), (124., -70.4), (118., -69.6), (121., -84.2), (112.4, -80.), (HX, -70.8), (110.2, -88.4), (100.4, -88.9), (88., -103.8), (91.4, -106.2)]
    for x, z in GR_T: grade_(x, z, YF if z < -96 else YH)
    cano(((124.7, YH + 3.0, -94.7), (124.7, YH + 3.0, -64.3)), .15); cano(((121., YH + 1.15, -94.75), (121., YH + 3.4, -94.75)), .18)
    # ================ ESCADARIA E BANHO DA RAINHA: água rasa que reflete tudo, a cúpula de estrelas, a banheira no meio
    degZ(103, 107, -93.5, -100.5, qA, 10, 'marmore'); lamp4(105, -97.6, qA(0, -97.6) + 2.9, 7.5, 1.3); moldura(105, -103.62, 4., YR, 2.4, p=1.34, s=.46, L='marmore'); [caixa((105 + g_ * d - .06, YR + 2.36 + .55 * max(0., 2.46 ** 2 - d * d) ** .5, -103.25), (105 + g_ * d + .06, YR + 5.6, -102.9), 'estuque', 1.2, uv=1.2, faces='zZ', col=False) for g_ in (-1, 1) for d in np.arange(.05, 2.5, .10)]; moldura(105, -122.95, 4., YR, 2.05, p=.7, s=.46, L='marmore')
    P2 = 2 * np.pi; aS, aN = 0., np.pi; dS, dN = 2.05 / AR_, 2.05 / AR_
    def anT(r0, y0, r1, y1, L, a0, a1, dens=4., **k): m = max(2, int(abs(a1 - a0) * dens)); torno([(r0, y0), (r1, y1)], m, AX, 0, AZ, L, a0=a0, a1=a1, **k)
    for a0, a1 in ((aS + dS, aN - dN), (aN + dN, P2 + aS - dS)): [anT(AR_, YR + k * 1.3, AR_, YR + (k + 1) * 1.3, 'termazul' if k < 2 else 'estuque', a0, a1, dentro=True) for k in range(4)]
    for a, h in ((aS, 3.5), (aN, 2.9)): anT(AR_, YR + h, AR_, YR + 5.2, 'estuque', a - dS, a + dS, dentro=True)
    for a0, z0, z1 in ((aS, -103.95, -103.), (aN, -123.02, -123.)): pass
    CT = YR + 5.2; torno([(AR_, CT), (AR_ * .96, CT + 1.2), (AR_ * .82, CT + 2.4), (AR_ * .58, CT + 3.4), (AR_ * .28, CT + 3.95), (1.1, CT + 4.05)], 30, AX, 0, AZ, 'termazul', dentro=True, uv=(2., 2.)); torno([(1.1, CT + 4.05), (1.0, CT + 4.2), (0, CT + 4.22)], 16, AX, 0, AZ, 'vidro', dentro=True, col=False, luz=3.); torno([(AR_ + .02, CT - .22), (AR_ - .22, CT - .12), (AR_ - .22, CT + .10), (AR_ + .02, CT + .2)], 40, AX, 0, AZ, 'ouro', dentro=True, col=False)
    for k in range(18): # estrelas pequenas furadas na cúpula
        a = k * P2 / 18; r_, y_ = (AR_ * .90, CT + 1.8) if k % 2 else (AR_ * .70, CT + 2.95); c_ = at(AX + r_ * .985 * np.sin(a), y_ - .06, AZ + r_ * .985 * np.cos(a)); n_ = at(AX, YR + 1, AZ) - c_; n_ /= np.linalg.norm(n_); s_ = np.cross(n_, [0, 1, 0]); s_ /= np.linalg.norm(s_); w_ = np.cross(s_, n_); an = np.arange(17) * np.pi / 8; R_s = np.where(np.arange(17) % 2 == 0, .26, .15); pt_ = lambda i: c_ + n_ * .10 + (s_ * np.cos(an[i]) + w_ * np.sin(an[i])) * R_s[i]; poe(np.array([[c_ + n_ * .10, pt_(i), pt_(i + 1)] for i in range(16)]), np.full((16, 3, 2), .4), 'vidro', col=False, luz=3., g='duplo')
    for k in range(10):
        a = (k + .5) * P2 / 10; 
        if min(abs(a - aN), a, P2 - a) < .30: continue
        x, z = AX + (AR_ - .55) * np.sin(a), AZ + (AR_ - .55) * np.cos(a); colT(x, z, YR, CT - .15, .34); k % 2 and lamp4(AX + (AR_ - 1.5) * np.sin(a), AZ + (AR_ - 1.5) * np.cos(a), YR + 3.0, 7., 1.15)
    FEIXE.append(dict(p=[AX, YR, AZ], h=CT + 4 - YR, r0=2.6, r1=1.1, c=TURQ)); luz(AX, CT + 2.4, AZ, TURQ, 13., 2.6); luz(AX, YR + 1.4, AZ, (1., .74, .62), 9., 1.2)
    REG_ = [(AX + (AR_ - .12) * np.sin(a), YR + 1.35, AZ + (AR_ - .12) * np.cos(a), a) for a in (np.pi / 2, 3 * np.pi / 2, np.pi / 4 * 3 + .1, np.pi / 4 * 5 - .1)] # quatro registros na parede (o jogo põe os volantes)
    for x, y, z, a in REG_: M = ry(a); caixa((-.42, -.42, -.10), (.42, .42, .06), 'caldeira', 1.2, M=M, t=(x, y, z), uv=.84); pau((x - .10 * np.sin(a), y + .4, z - .10 * np.cos(a)), (x - .10 * np.sin(a), CT - .2, z - .10 * np.cos(a)), .10, 'cobre', 6, col=False)
    for k in range(8): a = k * P2 / 8 + .39; grade_(AX + 5.6 * np.sin(a), AZ + 5.6 * np.cos(a), YR, 1.2)
    # a banheira de bronze, que ficou no fundo, encostada: deixa o meio livre para a luta
    # ================ TOUCADOR DA RAINHA: espelho, escovas, o vestido que ninguém guardou; e a escada que volta
    yT = YR + .4; caixa((99.05, yT, -126.9), (99.7, yT + .74, -124.6), 'lambri', 1.2, uv=1.); caixa((99.0, yT + .74, -126.95), (99.78, yT + .80, -124.55), 'marmore', 1.2); caixa((99.02, yT + 1.0, -126.35), (99.08, yT + 2.5, -125.15), 'ouro', 1.2, col=False); caixa((99.06, yT + 1.08, -126.27), (99.10, yT + 2.42, -125.23), 'vidro', 1.2, col=False, luz=1.6)
    for x, z in ((99.4, -126.5), (99.4, -124.95)): torno([(.05, 0), (.03, .03), (.03, .22), (0, .22)], 6, x, yT + .8, z, 'linho', col=False, luz=2.2); CHAMA.append(dict(t='vela', p=[x, yT + 1.07, z], s=.07))
    luz(100.3, yT + 1.5, -125.7, OLEO, 5.5, 1.4, 1); torno([(.28, 0), (.30, .46), (0, .50)], 10, 100.5, yT, -125.75, 'damasco'); torno([(1.15, 0), (1.2, .1), (1.08, .5), (1.3, .72), (1.22, .74), (1.0, .5), (.9, .16), (0, .12)], 16, 109.8, yT, -125.6, 'cobre', uv=(1.4, 1.4)); luz(109.6, yT + 1.6, -125., TURQ, 4.5, .9); lamp4(105., -125.6, yT + 2.2, 7., 1.3)
    pano(102.6, -126.94, yT + 2.5, 1.3, 2.1, 0, 'damasco'); caixa((101.6, yT + 2.5, -126.98), (103.6, yT + 2.58, -126.86), 'ouro', 1.2, col=False)
    degXf(-127, -124, 112.5, 121.5, qT, 12, 'marmore'); degZ(122, 125, -123, -105, qR, 28, 'marmore'); lamp4(117., -125.5, qT(117, 0) + 2.2, 6.5, 1.1); lamp4(123.5, -124.6, -6.5 + 2.2, 6., 1.1); lamp4(123.5, -115.4, qR(0, -115.4) + 2.15, 6.5, 1.); lamp4(123.5, -103., PC + 2.1, 5.5, 1.1)
    pau((124.88, -6.5 + .92, -123), (124.88, PC + .92, -105), .035, 'ouro', 6, col=False); moldura(121.98, -102., 2., PC, 1.9, 'z', p=.4, s=.3, L='marmore')
elif ETAPA == 't_agua':
    PF_ = {(i, j) for i in range(85, 92) for j in range(-78, -71) if np.hypot(i + .5 - 88.5, j + .5 + 74.5) < 3.3}
    agua('mãos', 101, -86, 109, -74, YH - .22, .8); agua('fria', 85, -78, 92, -71, YH - .12, .6, dentro=lambda x, z: np.array([any((int(np.floor(x_ + e)), int(np.floor(z_ + f))) in PF_ for e in (-.01, .01) for f in (-.01, .01)) for x_, z_ in zip(x, z)])); agua('mergulho', 86, -71, 92, -59, YH - 1.5, .5); [agua('quente%d' % k, 119, z0, 123, z0 + 5, YH - .20, .6) for k, z0 in enumerate((-90, -81, -72))]
    agua('rainha', AX - 10, AZ - 10, AX + 10, AZ + 10, YR + .13, 1., 'raso', dentro=lambda x, z: np.hypot(x - AX, z - AZ) < 9.4)
