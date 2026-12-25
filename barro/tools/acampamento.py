# O acampamento do capitão na praia (24ª rodada): é aqui que o jogador diz quem é e escolhe a primeira arma. Executado por mundo.py no fim de tudo, para não mexer no sorteio do resto.
# O que é vivo (capitão, armas em cima da lona, potes de treino) fica em codigo/praia.js, que lê a entrada 'acampa' daqui.
if ETAPA == 'a_coisas':
    yb = lambda x, z: float(ch(x, z, 4.4)); FX_, FZ_ = -5.7, 9.5; y0 = yb(FX_, FZ_)
    objeto('fogueira', (FX_, y0 + .05, FZ_), e=.95); luz(FX_ + .1, y0 + .95, FZ_ + .1, FOGO, 9.5, 2.1, 1); CHAMA.append(dict(t='fogueira', p=[FX_, y0 + .32, FZ_], s=.56)); CHAMA.append(dict(t='brasa', p=[FX_, y0 + .2, FZ_], s=.34))
    # abrigo: vela do navio esticada entre dois mastaréus e o chão, com cabos
    A_, B_ = (-5.3, 6.5), (-2.1, 5.3); ya, yb_ = yb(*A_), yb(*B_)
    pau((A_[0], ya - .4, A_[1]), (A_[0] + .10, ya + 2.55, A_[1] + .05), .07); pau((B_[0], yb_ - .4, B_[1]), (B_[0] - .06, yb_ + 2.75, B_[1] + .08), .07); pau((A_[0] - .45, ya + 2.40, A_[1] + .38), (B_[0] + .45, yb_ + 2.62, B_[1] - .34), .055)
    nx_, ny_ = 6, 5; dn = np.array([-(B_[1] - A_[1]), 0, B_[0] - A_[0]]); dn = -dn / np.linalg.norm(dn); P_ = np.zeros((nx_ + 1, ny_ + 1, 3)); r_ = np.random.default_rng(5)
    for i in range(nx_ + 1):
        u = i / nx_; X = A_[0] + (B_[0] - A_[0]) * u; Z = A_[1] + (B_[1] - A_[1]) * u; top = ya + 2.42 + (yb_ - ya + .22) * u
        for j in range(ny_ + 1):
            v = j / ny_; px, pz = X + dn[0] * v * 2.5, Z + dn[2] * v * 2.5; g_ = yb(px, pz) + .04; h = top * (1 - v) + (g_) * v - .42 * np.sin(v * np.pi) * (.6 + .4 * np.sin(u * np.pi)) + r_.uniform(-.04, .04); P_[i, j] = [px, max(h, g_), pz]
    Q_, U_ = [], []
    for i in range(nx_):
        for j in range(ny_):
            if (i, j) in ((4, 3),): continue # rasgo
            q = [P_[i, j], P_[i + 1, j], P_[i + 1, j + 1], P_[i, j + 1]]; w = [[(i + a) * .30, (j + b) * .30] for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; Q_.append(q); U_.append(w)
    quads(Q_, U_, 'pano', col=False, g='duplo')
    for (x, y, z), (a, b) in (((A_[0], ya + 2.4, A_[1]), (-6.7, 7.7)), ((B_[0], yb_ + 2.6, B_[1]), (-.7, 4.7))): pau((x, y, z), (a, yb(a, b), b), .014, 'corda', 3)
    # lona no chão: em cima dela ficam as armas que o mar devolveu
    LX, LZ_, LA = -1.75, 7.15, .10; n1, n2 = 9, 4; M_ = ry(LA); W1, W2 = 4.3, 1.7; G_ = [[(M_ @ np.array([(i / n1 - .5) * W1, 0, (j / n2 - .5) * W2]) + [LX, 0, LZ_]) for j in range(n2 + 1)] for i in range(n1 + 1)]
    for l_ in G_:
        for q in l_: q[1] = max(yb(q[0] + a, q[2] + b) for a, b in ((0, 0), (.12, 0), (-.12, 0), (0, .12), (0, -.12))) + .035 + .02 * np.sin(q[0] * 5 + q[2] * 3)
    quads([[G_[i][j + 1], G_[i + 1][j + 1], G_[i + 1][j], G_[i][j]] for i in range(n1) for j in range(n2)], [[[(i + a) * .27, (j + b) * .27] for a, b in ((0, 1), (1, 1), (1, 0), (0, 0))] for i in range(n1) for j in range(n2)], 'linho', col=False)
    for a, b, k in ((-2.05, .72, .20), (2.02, .70, .17), (2.0, -.74, .22), (-2.02, -.74, .18)): p_ = M_ @ np.array([a, 0, b]) + [LX, 0, LZ_]; objeto('pedra5', (p_[0], yb(p_[0], p_[2]) + .04, p_[2]), ry(a * 3), k)
    # o que ele juntou
    prop('caixa', -7.5, 10.9, .5, 1.6, y=5.); prop('caixa2', -6.8, 11.5, 1.3, 1.2, y=5.); prop('barril', -8.4, 10.3, .2, 1., y=5.); prop('balde', -7.0, 9.5, 0, 1.1, y=5.); prop('banco', -5.1, 11.2, .08, 1., y=5.); prop('caixa', -4.5, 5.0, .3, 1.5, y=5.)
    objeto('lampiao', (-7.45, yb(-7.5, 10.9) + .52, 10.85), ry(.4), 1.1); luz(-7.3, yb(-7.5, 10.9) + 1.0, 10.9, FOGO, 4.5, .7, 1)
    # mastro com um trapo: vê-se de quem acorda na beira d'água
    pau((-8.9, yb(-8.9, 7.0) - .5, 7.0), (-8.6, yb(-8.9, 7.0) + 5.2, 7.1), .085); carta((-8.05, yb(-8.9, 7.0) + 5.1, 7.12), 1.5, 1.0, .12, 'pano', nx=3, ny=2)
    ENT.append(dict(t='acampa', p=[FX_, y0, FZ_], cap=[-4.35, yb(-4.35, 8.55), 8.55, .30], lona=[LX, LZ_, LA, W1, W2], pote=[[-8.9, 12.7], [-9.7, 12.1], [-8.2, 13.3]]))
