# RETOQUE DOS LUGARES FRACOS: caverna, Salão das Lanternas, arena do Guardião, capela, sala das contas. Só coisas em cima da pedra que já existe (nenhuma parede muda).
# Regra: todo lugar grande tem uma coisa enorme que se reconhece de longe, alguma coisa pendurada, alguma coisa quebrada no chão e parede com relevo.
q = np.random.default_rng(404); LAMP = (1., .60, .26)
# topo_(x, y, z), a altura do teto, está em mundo.py
def lanterna(x, z, y, e=1.15, luz_=None): # lanterna de navio pendurada do teto
    t = topo_(x, y, z); objeto('lampiao', (x, y, z), ry(q.uniform(0, 6)), e, col=False, luz=2.4); CHAMA.append(dict(t='brasa', p=[x, y + .2 * e, z], s=.15 * e))
    if luz_: luz(x, y + .1, z, LAMP, *luz_, 1)
def pilar_(x, z, r, sd, L='rocha2'): # coluna de pedra que juntou chão e teto
    y0 = ch(x, z); y1 = topo_(x, y0 + 1., z); n, m = 9, 9; V = []
    for i in range(n):
        for j in range(m): t = j / (m - 1); a = i / n * 6.283; R1 = r * (.46 + 1.5 * (abs(t - .55) / .55) ** 2.4); V.append([x + R1 * np.sin(a), y0 - .3 + t * (y1 - y0 + .6), z + R1 * np.cos(a)])
    V = np.array(V); V = V + (ruido(V, 1.4, sd) * r * .5)[:, None] * [1, .2, 1]; F = []
    for i in range(n):
        for j in range(m - 1): a, b = i * m + j, (i + 1) % n * m + j; F += [[a, b, b + 1], [a, b + 1, a + 1]]
    F = np.array(F); an = np.arctan2(V[:, 0] - x, V[:, 2] - z); U = np.stack([an * r, -V[:, 1]], 1) / 2; k = [f for f in F if np.ptp(U[f][:, 0]) < r * 1.6]; malha(V, np.array(k), U, L)
    k = np.array([f for f in F if np.ptp(U[f][:, 0]) >= r * 1.6]); U2 = U.copy(); U2[:, 0] = np.where(U2[:, 0] < 0, U2[:, 0] + np.pi * r, U2[:, 0]); len(k) and malha(V, k, U2, L)
def velas_(x, z, y, n=7, r=.5, i=1.2, R0=5.5): # velas derretidas no chão; uma luz só para todas
    for k in range(n): a, d = q.uniform(0, 6.28), r * q.random() ** .5; h = q.uniform(.08, .34); X_, Z_ = x + d * np.sin(a), z + d * np.cos(a); y_ = ch(X_, Z_, y + .5); y = y_ if abs(y_ - y) < .45 else y; torno([(.055, 0), (.035, .03), (.032, h), (0, h)], 5, X_, y, Z_, 'linho', col=False, luz=2.2); k < 4 and CHAMA.append(dict(t='vela', p=[X_, y + h + .05, Z_], s=.06))
    luz(x, y + .7, z, FOGO, R0, i, 1)
# ---------------------------------------------------------------- GOELA DA MARÉ
for x, z, r, sd in ((10.4, -17.8, .75, 1), (17.9, -16.2, .9, 2), (8.0, -9.2, .5, 3), (16.4, -20.6, .6, 4)): pilar_(x, z, r, sd)
for a, b, r in (((9.0, 3.4, -15.2), (18.2, 4.6, -17.6), .20), ((12.2, 4.9, -13.2), (16.3, 3.7, -20.3), .15), ((10.2, 5.0, -19.6), (17.4, 3.2, -15.0), .11)): trave(a, b, r) # atravessadas de parede a parede
carta((13.4, 4.2, -16.5), 3.0, 1.9, .25, 'rede', nx=3, ny=2, incl=.1); carta((15.8, 4.3, -17.2), 2.0, 1.6, 1.2, 'pano', nx=2, ny=2, incl=-.15); carta((11.2, 3.8, -15.9), 1.0, 1.9, .5, 'alga')
lanterna(12.4, -16.6, 2.9, 1.3, (8.5, 1.7)); lanterna(16.2, -18.6, 3.1, 1.2, (7., 1.3)); lanterna(9.3, -10.4, 2.5, 1.1, (6., 1.2))
FEIXE.append(dict(p=[14.6, ch(14.6, -18.2), -18.2], h=5.4, r0=.5, r1=1.3, c=LUA)); luz(14.6, 4.2, -18.2, LUA, 9, 1.6)
for x, z, n_, a, e in ((9.9, -13.4, 'canhao', 1.1, .9), (12.3, -20.2, 'barris', .3, .5), (17.6, -13.9, 'caixa', .6, 1.5), (7.1, -4.2, 'barril', .2, .9)): prop(n_, x, z, a, e)
# ---------------------------------------------------------------- SALÃO DAS LANTERNAS: o rei de pedra e as lanternas que dão o nome
yq = ch(20.6, -33.0); objeto('busto', (22.0, yq - 1.0, -33.0), ry(-np.pi / 2 - .12) @ rx(-.08) @ rz(.10), 11.); luz(18.6, yq + 4.4, -32.6, (.75, .85, 1.), 8, 1.7); velas_(19.4, -32.4, ch(19.4, -32.4), 9, .55, 1.6, 6.); velas_(19.6, -34.0, ch(19.6, -34.0), 7, .4, 1.1, 5.)
for a, b, y, r in (((14.8, -33.4), (18.0, -32.4), 10.5, .19), ((14.0, -35.8), (16.6, -37.0), 9.9, .16), ((17.2, -29.9), (19.2, -30.2), 10.1, .15)): trave((a[0], y, a[1]), (b[0], y + .1, b[1]), r) # mastros de navio atravessados no rasgo do teto: é neles que as lanternas estão amarradas
for k, (x, z, y) in enumerate(((15.2, -31.0, 5.2), (17.2, -29.9, 6.6), (19.2, -30.2, 5.4), (16.4, -32.9, 7.2), (18.6, -35.4, 6.1), (14.0, -35.8, 5.7), (16.6, -37.0, 6.9), (12.6, -38.6, 5.5), (20.3, -36.0, 7.6), (14.8, -33.4, 8.2), (18.0, -32.4, 8.4))): lanterna(x, z, y, 1.3, (7.5, 1.35) if k % 2 == 0 else None)
for x, z, r, sd in ((12.9, -32.4, .8, 11), (20.9, -29.2, .6, 12)): pilar_(x, z, r, sd)
# ---------------------------------------------------------------- ARENA DA COMPORTA
def engA(x, y, z, r, n, a, L='bronze', e=.4): engre(np.array([x, y, z]), r, n, ry(a), L, e)
P_ = lambda a, r=12.62: (cx + r * np.sin(a), cz + r * np.cos(a))
for a, r, y, n, L in ((np.pi - .62, 2.5, 10.4, 18, 'bronze'), (np.pi + .62, 2.5, 10.4, 18, 'bronze'), (np.pi - 1.02, 1.5, 8.2, 12, 'cobre'), (np.pi + 1.02, 1.5, 8.2, 12, 'cobre')): x, z = P_(a); engA(x, y, z, r, n, a + np.pi, L)
for s in (-1, 1): [carta((cx + s * 3.3, 13.4, cz - 11.9 + .1 * k), .42, 5.6, .1, 'corrente', 1, 5) for k in (0,)]; pau((cx + s * 3.4, 12.2, cz - 11.9), (cx + s * 7.2, 10.6, cz - 9.9), .16, 'ferrugem', 6)
for a in (1.0, 1.95, -1.0, -1.95): # leões que despejam água nos cantos
    x, z = P_(a, 12.82); objeto('leao', (x, py + 4.0, z), ry(a + np.pi), 3.0, col=False); xb, zb = P_(a, 12.0); carta((xb, py + 4.5, zb), .7, 4.5, a, 'escorre', 1, 1, luz=1.6); torno([(1.15, 0), (1.15, .42), (.92, .46), (.88, .2), (0, .16)], 10, *[P_(a, 11.9)[0], py, P_(a, 11.9)[1]], 'arenito_m'); luz(*[P_(a, 11.)[0], py + 2.2, P_(a, 11.)[1]], MAR, 5.5, .9)
for k in range(12): # reis afogados na parede, entre as colunas
    a = 2 * np.pi * k / 12
    if k in (0, 5, 6, 7): continue
    x, z = P_(a, 12.35); caixa((-.7, 0, -.35), (.7, .4, .5), 'arenito_m', 1.4, M=ry(a + np.pi), t=(x, py + 6.4, z), col=False); objeto('estatua', (x, py + 6.8, z), ry(a + np.pi), 1.35, col=False)
torno([(11.9, 8.35), (12.35, 8.5), (12.35, 8.95), (13., 9.05)], 30, cx, py - .0, cz, 'arenito_m', dentro=True, col=False) if False else None
navio(np.array([cx - 9.6, py + 9.4, cz + 7.0]), ry(-.95) @ rz(-.16) @ rx(.20)); luz(cx - 6.5, py + 8.5, cz + 5, LUA, 9, 1.2)
for x, y, z, e in ((cx + 5.8, py + 7.6, cz + 4.6, 1.), (cx + 7.4, py + 9.2, cz - 1.6, .8), (cx - 6.8, py + 8.6, cz - 4.2, .9)): # âncoras penduradas
    pau((x, y, z), (x, y + 2.6 * e, z), .10 * e, 'ferrugem', 6); pau((x - .75 * e, y + 2.1 * e, z), (x + .75 * e, y + 2.1 * e, z), .07 * e, 'ferrugem', 5); [pau((x + s * .95 * e * np.sin(t0), y + .95 * e * (1 - np.cos(t0)), z), (x + s * .95 * e * np.sin(t0 + .45), y + .95 * e * (1 - np.cos(t0 + .45)), z), .09 * e, 'ferrugem', 5) for s in (-1, 1) for t0 in (0, .45, .9)]; fio(x, y + 2.55 * e, z, 'corrente', w=.36)
for a, h, c, i in ((np.pi - .75, 8.6, LAMP, 2.0), (np.pi + .75, 8.6, LAMP, 2.0), (1.45, 7.2, LUA, 1.5), (-1.45, 7.2, LUA, 1.5), (.55, 6.6, LUA, 1.2), (-.55, 6.6, LUA, 1.2)): x, z = P_(a, 10.6); luz(x, py + h, z, c, 9.5, i) # a parede precisa aparecer atrás do Guardião
for a in (np.pi - .75, np.pi + .75): x, z = P_(a, 10.9); objeto('lampiao', (x, py + 7.4, z), e=1.6, col=False, luz=2.4); CHAMA.append(dict(t='brasa', p=[x, py + 7.7, z], s=.2))
for a, r in ((.75, 10.6), (-.7, 10.9), (2.35, 10.8), (-2.4, 10.7)): x, z = P_(a, r + .7); entulho(x, z, py, 9, .95, ('arenito', 'arenito_m', 'lasca'))
# ---------------------------------------------------------------- CAPELA DA REGENTE
tapete(44.2, -72.1, 63.4, -68.9, PB + .012, 'x')
for z, s in ((-82.9, 1), (-58.1, -1)): # cornija, rodapé e pilastras: a parede deixa de ser lisa
    za = lambda d: (min(z, z + s * d), max(z, z + s * d)); a, b = za(.32); caixa((43.1, 3.5, a), (68.9, 3.85, b), 'arenito_m', 1.6, col=False); caixa((43.1, 3.85, a), (68.9, 4.0, za(.42)[1] if s > 0 else b), 'arenito', 1.6, col=False); a, b = za(.16); caixa((43.1, PB, a), (68.9, PB + 1.5, b), 'lambri', 1.4, col=False); a, b = za(.22); caixa((43.1, PB + 1.5, a), (68.9, PB + 1.66, b), 'arenito_m', 1.6, col=False)
    for x in (46.5, 51.5, 56.5, 61.5, 66.): a, b = za(.38); caixa((x - .45, PB, a), (x + .45, 3.6, b), 'arenito', 1.5, col=False)
    for x in (49., 54., 59., 64.): # altares laterais: santo de pedra e velas
        if s > 0 and x > 63: continue # a grade do fundo fica aqui
        Z_ = z + s * .75; caixa((x - .7, PB, min(Z_ - .4, Z_ + .4)), (x + .7, PB + .8, max(Z_ - .4, Z_ + .4)), 'arenito_m', 1.3); objeto('estatua', (x, PB + .8, Z_), ry(0 if s > 0 else np.pi), .95, col=False); velas_(x, z + s * 1.55, PB, 6, .5, .9, 4.6)
# órgão de tubos dos dois lados do vitral
for z0, z1, sobe in ((-78.6, -74.3, 1), (-66.7, -62.4, -1)):
    n = 13; caixa((67.3, PB, z0), (68.9, PB + 1.7, z1), 'lambri', 1.4); caixa((67.2, PB + 1.7, z0 - .1), (68.9, PB + 1.9, z1 + .1), 'arenito_m', 1.6)
    for k in range(n): t = (k + .5) / n; h = 3.6 + 5.2 * (t if sobe > 0 else 1 - t) ** 1.3 + .4 * (k % 2); z = z0 + (z1 - z0) * t; torno([(.05, 0), (.15, .35), (.15, h), (.12, h + .02)], 7, 68.0 + .35 * (k % 2), PB + 1.9, z, 'cobre' if k % 2 else 'bronze', col=False)
    luz(65.6, PB + 4.5, (z0 + z1) / 2, FOGO, 7, 1., 1)
# sinos: um cacho inteiro no alto da nave, e o maior deles rachado no chão
for x in (47.5, 52.6, 57.8, 63.):
    trave((x, 5.0, -77.8), (x, 5.0, -63.2), .20, 'tabua2', 5)
    for z in (-76.2, -73.4, -67.6, -64.8): e = q.uniform(.75, 1.5); sino(x + q.uniform(-.3, .3), q.uniform(1.6, 3.4), z + q.uniform(-.4, .4), e, None) if q.random() < .8 else None
M = rx(1.15) @ rz(.3); [caixa((-.5, 0, 0), (.5, .1, .1), 'sino') for _ in ()]
n_, pf = 14, [(1.42, 0), (1.36, .14), (1.10, .45), (.92, 1.2), (.76, 1.75), (.45, 2.1), (0, 2.2)]; V_ = [M @ np.array([r * np.sin(a), y, r * np.cos(a)]) + [47.2, PB + 1.05, -64.4] for r, y in pf for a in np.linspace(0, 2 * np.pi, n_ + 1)]
for k in range(len(pf) - 1):
    A_ = [[V_[k * (n_ + 1) + i], V_[k * (n_ + 1) + i + 1], V_[(k + 1) * (n_ + 1) + i + 1], V_[(k + 1) * (n_ + 1) + i]] for i in range(n_) if not (k < 3 and i in (4, 5))]; U_ = [[[i * .4, k * .5], [(i + 1) * .4, k * .5], [(i + 1) * .4, k * .5 + .5], [i * .4, k * .5 + .5]] for i in range(n_) if not (k < 3 and i in (4, 5))]; quads(A_, U_, 'sino'); quads([p[::-1] for p in A_], [u[::-1] for u in U_], 'cobre', col=False)
for x, z, a, t in ((46.2, -76.8, .5, .0), (47.6, -78.3, 1.4, .35), (50.4, -78.4, 1.1, .1), (52.6, -62.4, 1.9, .3), (55.2, -62.7, 1.6, .0), (58.2, -78.5, 1.45, .2)): M = ry(a) @ rz(t); [caixa(p0, p1, 'tabua2', 1.4, M=M, t=(x, PB + .02, z)) for p0, p1 in (((-1.1, .38, -.2), (1.1, .46, .2)), ((-1.1, .5, .18), (1.1, .98, .25)), ((-1.05, 0, -.18), (-.95, .4, .2)), ((.95, 0, -.18), (1.05, .4, .2)))]
for x in (46.5, 51.5, 56.5, 61.5):
    for z, a in ((-78.95, 0), (-62.05, np.pi)): carta((x, 1.6, z), 1.15, 3.6, a, 'estandarte')
# ---------------------------------------------------------------- SALA DAS CONTAS: cofre dos mortos
for x, z, a, w in ((-79.6, -61.8, 0, 3.6), (-71.6, -61.8, 0, 3.6), (-79.6, -46.2, np.pi, 3.6), (-71.6, -46.2, np.pi, 3.6)): # estantes de livros-caixa até o alto, com nicho de crânio
    M = ry(a); [caixa((-w / 2, 0, 0), (w / 2, 2.4, .42), 'estante', 1.4, M=M, t=(x, OY, z)), caixa((-w / 2 - .1, 2.4, -.05), (w / 2 + .1, 2.55, .5), 'tabua2', 1.4, M=M, t=(x, OY, z)), caixa((-w / 2, 4.5, 0), (w / 2, 6.4, .42), 'estante', 1.4, M=M, t=(x, OY, z), col=False), caixa((-w / 2 - .1, 4.35, -.05), (w / 2 + .1, 4.5, .55), 'tabua2', 1.4, M=M, t=(x, OY, z), col=False)]; [caveira(x + d, OY + 2.55, z + (.2 if a == 0 else -.2), a, 1.4) for d in (-1.3, -.5, .4, 1.2)]
for x, z, r in ((-83.0, -58.2, .9), (-83.1, -49.6, .8), (-68.2, -58.6, .7), (-69.0, -47.6, .8), (-78.2, -47.3, .6), (-73.6, -60.8, .6)): torno([(r, 0), (r * .8, r * .22), (r * .45, r * .44), (0, r * .52)], 9, x, OY - .02, z, 'ouro', col=False); [torno([(.09, 0), (.09, .02), (0, .02)], 6, x + q.uniform(-1.6, 1.6) * r, OY + .005, z + q.uniform(-1.6, 1.6) * r, 'ouro', col=False) for _ in range(6)]
for r0, r1, L in ((0, 1.5, 'selo'), (1.5, 1.9, 'mosaico'), (4.6, 5.0, 'mosaico')): # desenho no chão, embaixo da balança
    m = 18; a = np.linspace(0, 2 * np.pi, m + 1); f = lambda r, t: [-75.5 + r * np.sin(t), OY + .012, -54 + r * np.cos(t)]; g_ = lambda p: [(p[0] + 75.5) / 3 + .5, (p[2] + 54) / 3 + .5] if L == 'selo' else [p[0] / 2, p[2] / 2]
    for i in range(m): k_ = [f(r0, a[i]), f(r1, a[i]), f(r1, a[i + 1]), f(r0, a[i + 1])]; quads([k_], [[g_(p) for p in k_]], L, col=False)
for x, z in ((-79.4, -57.8), (-71.6, -57.8), (-79.4, -50.2), (-71.6, -50.2)): # lustres de osso
    y = OY + 4.6; fio(x, y + .02, z, 'corda', r=.04); [ossinho((x, y, z), (x + .62 * np.sin(a), y + .22, z + .62 * np.cos(a)), .035) for a in np.arange(0, 6.2, 1.05)]; [caveira(x + .62 * np.sin(a), y + .2, z + .62 * np.cos(a), a, .8) for a in np.arange(0, 6.2, 2.1)]; [CHAMA.append(dict(t='vela', p=[x + .62 * np.sin(a), y + .42, z + .62 * np.cos(a)], s=.07)) for a in np.arange(1.05, 6.2, 2.1)]; luz(x, y + .3, z, FOGO, 6.5, 1., 1)
velas_(-81.4, -54., OY, 9, .7, 1.4, 6.)
