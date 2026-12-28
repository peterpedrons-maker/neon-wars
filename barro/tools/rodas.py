# CASA DAS RODAS: a máquina que ergue a grade do Guardião. Não roda sozinho: mundo.py executa em etapas.
#   'r_celas': salão, cava e escada (camada base)   'r_sup': corredor das correntes e sala da manivela (camada própria)   'r_coisas': máquina, pedra, luz   'r_agua': tanque
# Caminho: antecâmara -> escada -> terraço leste (vê-se tudo) -> fundo -> CAVA (válvula) -> terraço oeste -> CORRENTES -> MANIVELA -> salto de volta ao terraço leste.
RH, RT, RM = -6., -1., 4.                                          # fundo, terraços, sala da manivela
def rRod(x, z=0): return 4. - 5. * lim((-9.2 - x) / 8.6)           # escada que desce da antecâmara
def rRN(x, z=0): return RH + 5. * lim((x + 29.6) / 7.4)            # rampa norte (fundo -> terraço leste)
def rRS(x, z=0): return RH + 5. * lim((-30.4 - x) / 7.4)           # rampa sul (fundo -> terraço oeste)
def rRC(x, z=0): return RT + 5. * lim((x + 37.6) / 8.4)            # corredor das correntes
def rCan(x, z): return RH - 1.5 * lim((-70 - z) / 3.)              # canal da roda
if ETAPA == 'r_celas':
    teR = lambda x, z: 11. - 2.6 * (abs(z + 77.5) / 10.5) ** 2.2
    mR = lambda x, y, z: 'limo' if y < -3.4 else 'lasca' if y < 4.6 else 'arenito'
    sala(-18, -71, -8, -69, rRod, lambda x, z: rRod(x) + 3.3 - 1. * abs(z + 70) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')
    sala(-42, -88, -18, -67, RH, teR, 'laje', mR, 'teto', 'parede_m')
    sala(-34, -85, -30, -70, rCan, teR, 'seixos', 'limo', 'teto'); sala(-30, -70, -22, -67, rRN, teR, 'laje', mR, 'teto'); sala(-38, -88, -30, -85, rRS, teR, 'laje', mR, 'teto')
    sala(-22, -88, -18, -67, RT, teR, 'piso', mR, 'teto', 'arenito_m'); sala(-42, -88, -38, -67, RT, teR, 'piso', mR, 'teto', 'arenito_m')
    sala(-46, -80, -42, -75, RT, 1.7, 'tabua', 'reboco', 'tabua', 'parede_m')                                                  # quarto do moleiro
    sala(-28, -92, -24, -88, RH, lambda x, z: RH + 3.3 - .9 * (abs(x + 26) / 2) ** 2.2, 'laje', 'limo', 'teto', 'parede_m')   # boca da cava
    cav = lambda x, z: -1.6 - 1.1 * (abs(z + 98) / 6) ** 2.2
    sala(-36, -104, -20, -92, RH, cav, 'laje', 'limo', 'teto', 'parede_m'); sala(-34, -102, -22, -94, RH - .3, cav, 'seixos', 'limo', 'teto'); sala(-33, -101, -23, -95, RH - .6, cav, 'seixos', 'limo', 'teto')
    sala(-40, -100, -36, -96, RH, -2.6, 'xadrez', 'coral', 'teto', 'arenito_m')                                               # nicho da válvula
    for i in (-41, -40): ABRE['base', i, -88, 0, -1] = (RT, 1.8)
    for i in (-28, -27, -26, -25): ABRE['base', i, -88, 0, -1] = (4.9, 7.4)
    for i in (-21, -20): ABRE['base', i, -88, 0, -1] = (RM, 6.6)
    FECHA.update({('base', i, -88, 0, -1) for i in range(-42, -18) if i not in (-28, -27, -26, -25)})
elif ETAPA == 'r_sup':
    sala(-42, -92, -38, -88, RT, 2.3, 'laje', 'limo', 'teto', 'parede_m'); sala(-38, -92, -29, -89, rRC, lambda x, z: rRC(x) + 3.3 - .7 * abs((z + 90.5) / 1.5) ** 2.2, 'laje', 'parede', 'teto', 'parede_m')
    sala(-29, -97, -18, -88, RM, lambda x, z: 9.6 - 1.8 * (abs(z + 92.5) / 4.5) ** 2.2, 'tabua', 'arenito', 'teto', 'arenito_m')
    for i in (-41, -40): ABRE['rod', i, -89, 0, 1] = (RT, 1.8)
    for i in (-28, -27, -26, -25): ABRE['rod', i, -89, 0, 1] = (4.9, 7.4)
    for i in (-21, -20): ABRE['rod', i, -89, 0, 1] = (RM, 6.6)
elif ETAPA == 'r_coisas':
    q = np.random.default_rng(77); AZ = (.42, .62, .80); LAMP = (1., .60, .26)
    def engre(c, r, n, M=np.eye(3), L='bronze', e=.22, col=False): # engrenagem de pé: gira em volta do eixo z local
        for k in range(n): a = 2 * np.pi * k / n; caixa((r - .06, -r * 1.9 / n, -e / 2), (r + .26, r * 1.9 / n, e / 2), L, 9, M=M @ rz(a), t=c, col=col)
        m = max(10, n // 2 * 2); w = r * np.tan(np.pi / m) + .01
        for k in range(m): a = 2 * np.pi * (k + .5) / m; caixa((r - .30, -w, -e * .42), (r, w, e * .42), L, 9, M=M @ rz(a), t=c, col=col)
        for k in range(6): a = np.pi * k / 3; caixa((.14, -.09, -e * .3), (r - .26, .09, e * .3), 'ferrugem', 9, M=M @ rz(a), t=c, col=col)
        V = [(.0, .30), (.16, .28), (.30, .16), (.34, 0.), (.34, -.2)]; caixa((-.26, -.26, -e * .8), (.26, .26, e * .8), 'ouro', 9, M=M @ rz(.4), t=c, col=col)
    degXf(-71, -69, -9.2, -17.8, rRod, 14); degXf(-70, -67, -22.2, -29.6, rRN, 14); degXf(-88, -85, -30.4, -37.8, rRS, 14); degXf(-92, -89, -37.6, -29.2, rRC, 14)
    moldura(-8.1, -70, 2., 4., 2., 'z', p=.5, s=.35); moldura(-18.1, -70, 2., RT, 2.1, 'z', p=.5, s=.35); moldura(-26, -88.1, 4., RH, 2.1, p=.6, s=.0 + .4); moldura(-40, -88.1, 2., RT, 2.0, p=.5, s=.35); moldura(-36.1, -98, 4., RH, 2.3, 'z', p=.5, s=.4); moldura(-20, -88.05, 2., RM, 1.9, p=.5, s=.35)
    tocha(-12.6, 4.4, -69.05, np.pi, r=7.5)
    # parapeitos: terraço leste (com a vista), terraço oeste, janela da manivela
    balaustre((-21.9, -71.4), (-21.9, -87.8), RT); balaustre((-22.1, -70.15), (-29.4, -70.15), RT, .5) if False else None; balaustre((-38.1, -84.9), (-38.1, -67.2), RT); balaustre((-22, -70.1), (-24.4, -70.1), RT - .8, .8) if False else None
    # ---------------- a máquina parada (o que gira está em codigo/rodas.js)
    X0 = -32.
    for s in (-1, 1): # mancais: duas torres de madeira que seguram o eixo
        x = X0 + s * 1.75
        for z in (-79.4, -76.6): pau((x + s * .5, RH - .1, z + (.5 if z > -78 else -.5)), (x, -1.6, -78 + (z + 78) * .16), .17, 'tabua2', 5)
        pau((x + s * .3, -4.2, -79.5), (x + s * .3, -4.2, -76.5), .12, 'tabua2', 4); caixa((x - .3, -2.45, -78.42), (x + .3, -1.55, -77.58), 'ferrugem', 9)
    # calha no alto: traz a água do reservatório até o topo da roda
    for a, b in (((X0 - .75, 3.75, -76.2), (X0 + .75, 3.87, -67)), ((X0 - .85, 3.75, -76.2), (X0 - .72, 4.45, -67)), ((X0 + .72, 3.75, -76.2), (X0 + .85, 4.45, -67))): caixa(a, b, 'tabua2', 1.6, col=False)
    for z in (-68.6, -72.2, -75.6):
        for s in (-1, 1): pau((X0 + s * 1.5, RH - (1.4 if z < -72.5 else .4), z), (X0 + s * .7, 3.8, z), .13, 'tabua2', 5)
        pau((X0 - 1.2, .2, z), (X0 + 1.2, .2, z), .09, 'tabua2', 4); pau((X0 - 1.3, -3., z), (X0 + 1.0, .1, z), .07, 'tabua2', 4)
    caixa((X0 - 1.3, 3.2, -67.35), (X0 + 1.3, 5.6, -66.9), 'arenito_m', 1.4); objeto('leao', (X0, 4.7, -67.3), ry(np.pi), 2.8, col=False)
    # rodas de bronze presas nas paredes: marco que se vê de qualquer canto
    [escora(p_, (1., 0, 0), .16, mx=2.) for p_ in ((-41.6, 4.4, -72.4), (-41.5, 6.6, -78.0), (-41.6, 3.2, -84.2), (-18.4, 5.4, -83.), (-18.3, 3.0, -78.6))]; engre(np.array([-41.6, 4.4, -72.4]), 3.1, 22, ry(np.pi / 2), e=.4); engre(np.array([-41.5, 6.6, -78.0]), 1.9, 14, ry(np.pi / 2), 'cobre', .34); engre(np.array([-41.6, 3.2, -84.2]), 2.5, 18, ry(np.pi / 2), e=.36)
    engre(np.array([-29.6, 5.6, -87.7]), 1.5, 12, np.eye(3), 'cobre', .3) if False else None; engre(np.array([-18.4, 5.4, -83.]), 2.3, 16, ry(np.pi / 2), 'cobre', .34); engre(np.array([-18.3, 3.0, -78.6]), 1.6, 12, ry(np.pi / 2), 'bronze', .3)
    for z in (-72.4, -84.2): pau((-42., 4.4 if z > -80 else 3.2, z), (-40.9, 4.4 if z > -80 else 3.2, z), .16, 'ferrugem', 6)
    # vigas do teto, correntes e contrapesos
    for z in (-84.5, -78., -71.5):
        trave((-41.5, 7.7, z), (-18.5, 7.7, z), .24, 'tabua2', 5); [pau((x, 7.7, z), (x + (2.2 if x < -30 else -2.2), 9.6, z), .13, 'tabua2', 4) for x in (-37, -23)]
    for x, z, y0 in ((-36.4, -78, 1.2), (-27.2, -78, -1.6), (-25.4, -84.5, 2.4), (-37., -71.5, 2.8), (-27.6, -71.5, 4.2)): carta((x, 7.6, z), .34, 7.6 - y0, .4, 'corrente', 1, max(1, (7.6 - y0) / 1.05)); torno([(0, -1.5), (.30, -1.45), (.42, -1.1), (.42, -.25), (.16, -.05), (.10, .1), (0, .1)], 8, x, y0, z, 'ferrugem', col=False)
    # mós, sacos de sal, barris: quem trabalhava aqui moía sal
    for x, z, y, t in ((-25.2, -82.6, RH, 0.), (-24.2, -84.6, RH, .32), (-40.4, -83.2, RT, 0.)): M = rx(t); torno([(1.15, 0), (1.15, .34), (.25, .40), (.22, .1)], 14, x, y + (.0 if t == 0 else .16), z, 'arenito_m'); torno([(1.02, .40), (1.02, .74), (.24, .80), (.2, .5)], 14, x + .1, y, z + .05, 'lasca') if t == 0 else None
    for x, z, y in ((-23., -86.8, RH), (-23.9, -86.6, RH), (-23.4, -85.9, RH), (-41.2, -80.6, RT), (-40.9, -81.4, RT), (-28.9, -96.6, RM), (-28.3, -96.2, RM)): torno([(0, 0), (.34, .02), (.40, .22), (.28, .46), (.09, .54), (.15, .64), (0, .62)], 8, x, y - .02, z, str(q.choice(['pano', 'linho'])))
    for x, z, n_, a, e, y in ((-23., -74.6, 'barril', 0, 1., RH + 2), (-23.6, -73.5, 'barril', 1., 1., RH + 2), (-37.4, -83.4, 'barril', .6, 1., RH + 2), (-36.9, -73.2, 'caixa', .3, 1.7, RH + 2), (-37.1, -71.7, 'caixa2', 1.1, 1.2, RH + 2), (-18.7, -86.9, 'caixa', .2, 1.6, RT + 2), (-19.0, -75.4, 'banco', 1.4, 1., RT + 2), (-41.3, -68.0, 'anfora', .3, 2., RT + 2)): prop(n_, x, z, a, e, y=y)
    entulho(-36.4, -77.2, RH, 9, 1.1); entulho(-24.6, -78.6, RH, 8, 1.0)
    for x, z in ((-26.6, -81.6), (-26.6, -74.4), (-36.4, -81.2)): coluna(x, z, RH, 8.6, .55, 'lasca', 'arenito_m')
    # pontes sobre o canal
    for z0, z1 in ((-82.6, -81.0), (-74.4, -73.0)): caixa((-34.5, RH - .22, z0), (-29.5, RH + .02, z1), 'tabua', 1.3); [pau((-34.4, RH - .3, z), (-29.6, RH - .3, z), .12, 'tabua2', 4) for z in (z0 + .2, z1 - .2)]
    for z0, s in ((-79.1, -1), (-84.9, 1)): [caixa((-30.95, RH - 1.6, min(z0 + s * .46 * k, z0 + s * .46 * (k + 1))), (-29.95, RH - 1.22 + .31 * k, max(z0 + s * .46 * k, z0 + s * .46 * (k + 1))), 'arenito_m', 1.4) for k in range(4)] # degraus para sair do canal
    # luz: lua por uma fresta na abóbada, tochas embaixo, azul da água
    FEIXE.append(dict(p=[-30.6, RH, -80.2], h=16, r0=1.2, r1=2.6, c=LUA)); luz(-31, 8.2, -79, LUA, 19, 2.6); luz(-32, -4.6, -76, MAR, 8, 1.0); luz(-32, 1.5, -74, AZ, 9, .8)
    for x, y, z, a in ((-18.1, 1.3, -73.6, -np.pi / 2), (-18.1, 1.3, -85.4, -np.pi / 2), (-41.9, 1.2, -80.8 + 6.4, np.pi / 2), (-41.9, 1.2, -86.6, np.pi / 2), (-23.2, -3.6, -87.9, 0), (-28.6, -3.4, -87.9, 0), (-37.9, -3.6, -75.2, np.pi / 2), (-22.1, -3.6, -76.6, -np.pi / 2)): tocha(x, y, z, a, r=9.5, i=1.7)
    # quarto do moleiro
    caixa((-45.8, RT, -79.8), (-44.0, RT + .42, -78.6), 'tabua2', 1.2); caixa((-45.7, RT + .42, -79.7), (-44.1, RT + .58, -78.7), 'linho', 1.2); prop('mesa', -44.6, -75.8, 1.57, 1.5, y=RT + 2); objeto('lampiao', (-44.6, ch(-44.6, -75.8, RT + 2), -75.8), e=.9, col=False); luz(-44.2, RT + 1.6, -76.2, LAMP, 6.5, 1.5, 1); CHAMA.append(dict(t='brasa', p=[-44.6, ch(-44.6, -75.8, RT + 2) + .2, -75.8], s=.14)); [torno([(0, 0), (.30, .02), (.36, .2), (.24, .42), (.08, .5), (.13, .6), (0, .58)], 8, x, RT, z, 'linho') for x, z in ((-42.6, -79.5), (-43.2, -79.6))]; parede_(-45.96, RT + 1.6, -77.2, np.pi / 2, 1.5, 1.5, 'riscos')
    # ---------------- a cava: tanque afogado com a válvula no fundo
    for x in (-32.6, -28., -23.4):
        for z in (-101.6, -94.4): coluna(x, z, RH - .4, -1.9, .44, 'limo', 'arenito_m')
        arco((x, -101.6), (x, -94.4), -3.2, 1.3, .5, .6)
    for x, z, h in ((-30.4, -98.4, 0), (-25.4, -96.8, 0)): objeto('estatua', (x, RH - .75, z), ry(1.2 + x) @ rx(.14), 1.0)
    for x, z in ((-35., -103.2), (-20.8, -92.8), (-21., -103.2), (-34.8, -92.9)): fungo(x, RH, z, 5, 5.5, 1.1)
    luz(-28, -3., -98, MAR, 9, 1.0); tocha(-39.95, -3.7, -98, np.pi / 2, r=8, i=1.6); tocha(-24.05, -3.7, -90, -np.pi / 2, r=7); [carta((x, topo_(x, -3., z) + .08, z), 1.8, 2.4, a, 'alga') for x, z, a in ((-31, -103.8, 0), (-25, -92.3, np.pi), (-20.2, -98, -np.pi / 2))]; prop('barris', -21.4, -99.8, .4, .55, y=RH + 2)
    # a coluna da válvula (o volante gira: codigo/rodas.js) e o cano que sobe
    torno([(.62, 0), (.62, .2), (.42, .3), (.34, .8), (.40, .9), (.40, 1.02), (0, 1.02)], 9, -38.6, RH, -98, 'bronze'); pau((-39.7, RH + .6, -98), (-38.6, RH + .6, -98), .2, 'cobre', 7); pau((-39.7, RH - .1, -98), (-39.7, -2.6, -98), .22, 'cobre', 7)
    # ---------------- corredor das correntes e sala da manivela
    tocha(-41.95, .9, -90.4, np.pi / 2, r=7); tocha(-33.4, 3.4, -91.95, 0, r=7); [fio(x, rRC(x) + 1.5 - .3 * (k % 3), -90.9 + (k % 2) * .9, 'corrente', w=.24) for k, x in enumerate((-36.4, -35.2, -33.8, -32.6, -31.4, -30.4))]
    for x in (-28.4, -18.6):
        for z in (-96.4, -88.6): coluna(x, z, RM, 8., .40)
    arco((-28.4, -92.5), (-18.6, -92.5), 7., 1.9, .5, .7, n=10); tocha(-23.5, RM + 2.4, -96.95, 0, r=10, i=1.9); tocha(-18.05, RM + 2.3, -91., -np.pi / 2, r=8.5); luz(-26, 6.2, -87.4, LUA, 7, .8)
    engre(np.array([-26.2, 6.4, -96.75]), 1.7, 14, np.eye(3), 'bronze', .3); engre(np.array([-20.8, 6.0, -96.75]), 1.35, 12, np.eye(3), 'cobre', .3); [caixa((-28., RM, -88.35), (-24., RM + .9, -88.02), 'arenito', 1.4)]
    torno([(.5, 0), (.5, .16), (.3, .24), (.26, .95), (.34, 1.05), (0, 1.05)], 9, -20.4, RM, -95.2, 'ferrugem'); carta((-20.4, 9., -95.6), .3, 4., 0, 'corrente', 1, 4)
    for x, z, n_, a, e in ((-28.2, -92.6, 'barril', 0, 1.), (-18.9, -96.2, 'caixa', .4, 1.6), (-27.4, -95.9, 'canhao', 2.2, .8)): prop(n_, x, z, a, e, y=RM + 2) if n_ != 'canhao' else None
elif ETAPA == 'r_agua':
    agua('canal da roda', -34, -85, -30, -71, RH - .55, .5); agua('cava', -34, -102, -22, -94, RH + .06, .8)
