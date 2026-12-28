# CEMITÉRIO DE NAVIOS: a Cova dos Remos (Irmãos Faria), o túnel e a caverna para onde o mar leva os navios. Não roda sozinho: mundo.py executa em etapas.
#   'n_celas': porta na praia seca do Boa Hora   'n_coisas': tudo o mais   'n_agua': águas
# Desenho: entra-se por cima (mirante a oeste) e se vê tudo de uma vez: dois navios de lado, um convés no meio e a popa acesa da Soberana no fundo. A grade do convés está presa por duas correntes, uma em cada navio.
WC, CX_, CZ_, RC = -17., 94., 92., 31.                                    # água; centro e raio da caverna grande
KV = -2.6                                                                 # chão da Cova dos Remos
AX0, AX1, AZ0, AZ1, AY = 85., 103., 84., 102., WC + 1.35                  # convés do Almirante
if ETAPA == 'n_celas':
    sala(75, 36, 79, 39, lambda x, z: rGt(74.9, z), lambda x, z: 3.7 - .5 * (abs(z - 37.5) / 1.5) ** 2, 'areia2', 'rocha', 'rocha2'); [FURO.add((78, j, 1, 0)) for j in (36, 37, 38)]
elif ETAPA == 'n_coisas':
    q = np.random.default_rng(1410); at = lambda *a: np.array(a, float); LAMP = (1., .60, .26); GELO_ = (.45, .70, .95)
    TRC = [((77., .7, 37.5), (82.5, KV + .2, 39.), 1.9, 3.5), ((88., KV, 45.), (85., -4.8, 53.), 1.9, 3.5), ((85., -4.8, 53.), (76., -7.6, 61.), 1.9, 3.6), ((76., -7.6, 61.), (68.5, -10.2, 70.), 2.0, 3.7), ((68.5, -10.2, 70.), (67.2, -12., 81.), 2.2, 4.)]
    def pC(x, z): # chão da caverna grande: laguna, praia a oeste, banco de areia até o rombo da Paciência, mirante e a rampa que desce dele
        r = np.hypot(x - CX_, z - CZ_); h = WC - 4.4 + 5.3 * suave(82.5, 74.5, x) + 1.2 * suave(26, 32, r); b = suave(87.5, 84.5, x) * suave(66.5, 69, z) * suave(80, 77.5, z); h = np.maximum(h, WC - 4.4 + 5.0 * b)
        m = suave(72.4, 71.2, x + .5 * np.sin(z * .9)) * suave(79, 80.4, z); y_ = -12. - 4.2 * lim((z - 95.) / 13.); return np.where(m > 0, h + np.maximum(0, y_ - h) * m, h)
    def campo_(P):
        x, y, z = P.T; r = np.hypot(x - CX_, z - CZ_); an = np.stack([(x - CX_) / np.maximum(r, 1) * 5, y * .35, (z - CZ_) / np.maximum(r, 1) * 5], 1); R = RC + ruido(an, .8, 71) * 3.4 + ruido(P, .5, 72) * 1.5; topo = 3.4 - 13.5 * lim(r / 32.) ** 3.4 + ruido(P * [1, 0, 1], .30, 73) * 3.
        g = np.minimum(np.minimum((R - r) * .9, y - pC(x, z) + ruido(P * [1, 0, 1], 1.1, 74) * .16), topo - y)
        g = np.minimum(g, np.minimum(np.minimum(7.2 + ruido(P * [1, 0, 1], .5, 79) * 1.2 - y, 124.6 - x), np.minimum(124.6 - z, x - 62.4)))
        r2 = np.hypot(x - 88., z - 39.); R2 = 8.9 + ruido(np.stack([(x - 88) / np.maximum(r2, 1) * 4, y * .4, (z - 39) / np.maximum(r2, 1) * 4], 1), .9, 75) * 1.3 + ruido(P, .9, 76) * .5; v = np.minimum(np.minimum((R2 - r2) * .9, y - KV + ruido(P * [1, 0, 1], 1.2, 77) * .10), 5.2 - 3.0 * lim(r2 / 9.6) ** 3 + 2.2 * lim((82.5 - x) / 3.) * lim(1 - np.abs(z - 37.5) / 4.) + ruido(P * [1, 0, 1], .5, 78) * .6 - y)
        return np.maximum(np.maximum(g, v), capsulas(P, TRC))
    h_ = 1.02; g3_ = [np.arange(79., 126.6, h_), np.arange(WC - 6.6, 9., h_), np.arange(27., 126.6, h_)]; g3_[0] = np.concatenate([np.arange(79. - h_ * 18, 78.9, h_), g3_[0]]) # a leste de 79 a cova; a oeste só o túnel e a caverna
    X_ = np.stack(np.meshgrid(*g3_, indexing='ij'), -1); S_ = campo_(X_.reshape(-1, 3)).reshape(X_.shape[:3]); S_ = np.where((X_[..., 0] < 78.9) & (X_[..., 2] < 50), -1., S_)
    V, F, N, _ = marching_cubes(S_, 0.); V = V * h_ + [g3_[0][0], g3_[1][0], g3_[2][0]]; g_ = [RGI(g3_, k, bounds_error=False, fill_value=0) for k in np.gradient(S_, h_)]; N = np.stack([k(V) for k in g_], 1); N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); c = V[F]; k = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); s = (k * N[F].mean(1)).sum(1) < 0; F[s] = F[s][:, ::-1]
    m = V[F].mean(1); tampa = (np.abs(m[:, 0] - 78.6) < .55) & (np.abs(m[:, 2] - 37.5) < 2.4) & (m[:, 1] < 4.6) & (m[:, 1] > -1.2) & (np.abs(np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0])[:, 0]) > .55 * np.linalg.norm(np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]), axis=1)); F = F[~tampa]
    pedra(V, N, F, col=True); print('cemiterio', len(F), 'tri; tampa', tampa.sum()); _tri = None; PISO(0, 20); yC = lambda x, z, y=None: ch(x, z, y if y is not None else -6.)
    for a, b in (((78.7, -2., 31.), (79.3, 6.5, 36.)), ((78.7, -2., 39.), (79.3, 6.5, 44.)), ((78.7, 3.2, 36.), (79.3, 6.5, 39.))): caixa(a, b, 'rocha2', 1.3)
    for z in (36.12, 38.88): pau((79.2, -.6, z), (79.2, 3.6, z), .17, 'tabua2', 6)
    pau((79.2, 3.45, 35.6), (79.2, 3.5, 39.4), .19, 'tabua2', 6)
    # ---------------------------------------------------------------- NAVIO: casco inteiro de tábuas, por dentro e por fora; proa em u = -1, popa reta em u = 1
    def nau(t, M, Lg, W_, H, fundo, seco=None, vao=(), alc=(), conves=1, porta=(), L='casco', nu=18, sd=1, falha=.0, mastro=()): # fundo: quanto afunda; seco: altura do piso de dentro; vao: (u0,u1,s0,s1,lado) rombos; alc: (u0,u1,v0,v1) alçapões; porta: (u, lado) canhões
        r_ = np.random.default_rng(sd); t = np.array(t, float); meia = lambda u: W_ / 2 * (1 - max(0, -u) ** 2.6) ** .72 * (1 - .16 * max(0, u) ** 2) + .02; alt = lambda u: H + H * (.16 * max(0, -u) ** 2.4 + .12 * max(0, u) ** 2.4); qui = lambda u: -fundo + (H + fundo) * .62 * max(0, -u) ** 7
        def P(u, s, e, o=0.): y = qui(u) + (alt(u) - qui(u)) * s; w = meia(u) * (np.sin(min(1, s * 1.55) * np.pi / 2) ** .60) * (1 - .10 * max(0, s - .62) ** 2 * 6.) + o; return np.array([e * w, y, u * Lg / 2])
        us = np.linspace(-1, 1, nu + 1); ns = 9; Q, U, Qi, Ui = [], [], [], []
        for e in (-1, 1):
            for i in range(nu):
                for k in range(ns):
                    s0, s1 = k / ns, (k + 1) / ns; um, sm = (us[i] + us[i + 1]) / 2, (s0 + s1) / 2
                    if any(v[0] < um < v[1] and v[2] < sm < v[3] and v[4] in (0, e) for v in vao) or r_.random() < falha: continue
                    p = [P(us[i], s0, e), P(us[i + 1], s0, e), P(us[i + 1], s1, e), P(us[i], s1, e)]; l0 = lambda u: u * Lg / 2 / 2.4; uv = [[l0(us[i]), -p[0][1] / 2.4], [l0(us[i + 1]), -p[1][1] / 2.4], [l0(us[i + 1]), -p[2][1] / 2.4], [l0(us[i]), -p[3][1] / 2.4]]; g = [P(u, s, e, -.20) for u, s in ((us[i], s0), (us[i + 1], s0), (us[i + 1], s1), (us[i], s1))]
                    if e < 0: p, uv, g = p[::-1], uv[::-1], g[::-1]
                    Q.append([M @ x + t for x in p[::-1]]); U.append(uv[::-1]); Qi.append([M @ x + t for x in g]); Ui.append(uv)
        quads(Q, U, L); quads(Qi, Ui, 'tabua2')
        for e in (-1, 1): # verdugos e borda
            for s, w, l in ((.60, .10, 'tabua2'), (.80, .08, 'tabua2'), (1.0, .11, 'tabua')):
                for i in range(nu):
                    um = (us[i] + us[i + 1]) / 2
                    if any(v[0] < um < v[1] and v[2] < s + .001 and s - .001 < v[3] + .02 and v[4] in (0, e) for v in vao): continue
                    pau(M @ P(us[i], s, e, .05) + t, M @ P(us[i + 1], s, e, .05) + t, w, l, 4, col=False)
        pau(M @ at(0, qui(-1), -Lg / 2) + t, M @ at(0, alt(-1) + .8, -Lg / 2 - .9) + t, .22, 'tabua2', 5) # roda de proa
        ks = np.linspace(0, 1, 8); Qp = []; Up = [] # popa reta
        for a, b in zip(ks[:-1], ks[1:]):
            for x0, x1 in ((-1, 0), (0, 1)): p = [P(1, a, 1) * [x0, 1, 1], P(1, a, 1) * [x1, 1, 1], P(1, b, 1) * [x1, 1, 1], P(1, b, 1) * [x0, 1, 1]]; Qp.append([M @ x + t for x in p]); Up.append([[x[0] / 2.4, -x[1] / 2.4] for x in p]); Qp.append([M @ (x - [0, 0, .2]) + t for x in p[::-1]]); Up.append([[x[0] / 2.4, -x[1] / 2.4] for x in p[::-1]])
        quads(Qp, Up, L)
        def piso_(y, L_, fur=(), u0=-1., u1=1.): # tabuado de um lado a outro do casco, com furos
            Q, U = [], []; us_ = np.linspace(u0, u1, max(2, int(round((u1 - u0) * Lg / 2 / 1.1))) + 1); fs = lambda u: (y - qui(u)) / (alt(u) - qui(u))
            for a, b in zip(us_[:-1], us_[1:]):
                if y < qui(a) or y < qui(b): continue
                wa, wb = P(a, lim(fs(a)), 1, -.12)[0], P(b, lim(fs(b)), 1, -.12)[0]; nv = max(2, int(max(wa, wb) * 2 / 1.2)); vs = np.linspace(-1, 1, nv + 1)
                for v0, v1 in zip(vs[:-1], vs[1:]):
                    um, xm = (a + b) / 2 * Lg / 2, (v0 + v1) / 2 * (wa + wb) / 2
                    if any(f[0] < um < f[1] and f[2] < xm < f[3] for f in fur): continue
                    p = [[v0 * wa, y, a * Lg / 2], [v0 * wb, y, b * Lg / 2], [v1 * wb, y, b * Lg / 2], [v1 * wa, y, a * Lg / 2]]; uv = [[x[0] / 1.5, x[2] / 1.5] for x in p]; Q.append([M @ np.array(x) + t for x in p]); U.append(uv); Q.append([M @ (np.array(x) - [0, .16, 0]) + t for x in p[::-1]]); U.append(uv[::-1])
            quads(Q, U, L_)
        if conves: piso_(H - 1.05, 'tabua', alc)
        if seco is not None: piso_(seco, 'tabua2', (), -.93, .97)
        for u, e, *cano in porta: # portinhola: moldura, buraco escuro, tampa levantada e a boca do canhão
            s = .70 if not cano else cano[0]; p0 = P(u, s, e, .02); d = P(u, s + .06, e, .02) - P(u, s - .06, e, .02); d /= np.linalg.norm(d); f = at(0, 0, 1); n = np.cross(d, f) * e; n = n / np.linalg.norm(n); n = n if n[0] * e > 0 else -n
            quads([[M @ (p0 + f * a * .42 + d * b * .36 + n * .012) + t for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))][::(1 if e > 0 else -1)]], [[[0, 0], [.01, 0], [.01, .01], [0, .01]]], 'ferrugem', col=False, luz=.12)
            for a, b, c_, d_ in ((-1, -1, 1, -1), (-1, 1, 1, 1), (-1, -1, -1, 1), (1, -1, 1, 1)): pau(M @ (p0 + f * a * .45 + d * b * .39) + t, M @ (p0 + f * c_ * .45 + d * d_ * .39) + t, .06, 'tabua', 4, col=False)
            pau(M @ (p0 + d * .42 - f * .44) + t, M @ (p0 + d * .42 + f * .44) + t, .05, 'ferrugem', 4, col=False); quads([[M @ x + t for x in o] for o in ([p0 + d * .42 - f * .42, p0 + d * .42 + f * .42, p0 + d * .66 + n * .62 + f * .42, p0 + d * .66 + n * .62 - f * .42],) for o in (o, o[::-1])], [[[0, 0], [.4, 0], [.4, .4], [0, .4]]] * 2, 'tabua2', col=False); pau(M @ (p0 - n * .1) + t, M @ (p0 + n * .55) + t, .14, 'ferrugem', 8, col=False)
        for u, h, inc, r1 in mastro: p0 = at(0, -fundo * .3 + .2 if seco is None else seco, u * Lg / 2); p1 = p0 + at(inc, h, 0); pau(M @ p0 + t, M @ p1 + t, r1 * .82, 'tabua', 9); [pau(M @ (p0 + (p1 - p0) * f_) + t, M @ (p0 + (p1 - p0) * (f_ + .012)) + t, r1 * .82 + .05, 'ferrugem', 9, col=False) for f_ in np.arange(.12, .95, .16)]
        return P, (lambda x, y, z: M @ at(x, y, z) + t)
    # ================ A COVA DOS REMOS: redondo raso onde os dois irmãos dormem e brigam
    torno([(.95, 0), (.70, .12), (.46, .30), (.40, .95), (.62, 1.05), (.66, 1.28), (.50, 1.36), (0, 1.38)], 10, 88., KV - .1, 39., 'tabua2'); [pau((88 + .5 * np.sin(a), KV + 1.05, 39 + .5 * np.cos(a)), (88 + 1.7 * np.sin(a), KV + 1.10, 39 + 1.7 * np.cos(a)), .055, 'tabua', 5) for a in (.4, 2.5, 4.6)]; torno([(.43, .36), (.52, .42), (.52, .74), (.43, .80)], 12, 88., KV - .1, 39., 'corda', col=False)
    for k, (x, z) in enumerate(((95.0, 42.6), (95.3, 40.0))): pau((x + .9, KV + 1.5, z - 1.0), (x - .5, KV + 1.4, z + 1.1), .012, 'corda', 3, col=False); [pau((x + dx, ch(x + dx, z + dz, KV + 1.4) - .1, z + dz), (x + dx, KV + 1.62, z + dz), .035, 'tabua2', 4) for dx, dz in ((.9, -1.), (-.5, 1.1))]; carta((x + .2, KV + 1.46, z + .05), 2.0, .62, -.9, 'pano', nx=4, ny=2, incl=-.9)
    for a, y, r0 in ((.9, 0, .4), (1.2, 0, .3), (4.4, 0, .5)): x, z = 88 + 7.6 * np.sin(a), 39 + 7.6 * np.cos(a); prop('barris' if r0 > .35 else 'caixa', x, z, a, .8 if r0 > .35 else 1.4, y=KV + 1.6)
    for k in range(7): a = 2.05 + k * .17; x, z = 88 + 7.7 * np.sin(a), 39 + 7.7 * np.cos(a); pau((x, KV - .1, z), (x + .5 * np.sin(a), KV + 3.0, z + .5 * np.cos(a)), .034, 'tabua', 5, col=False); M_ = ry(a); caixa((-.10, 2.4, -.02), (.10, 3.3, .02), 'tabua', 1.6, M=M_, t=(x + .42 * np.sin(a), KV, z + .42 * np.cos(a)), col=False)
    for a, h in ((.2, 2.6), (3.6, 2.2), (5.3, 2.8), (1.7, 2.0)): x, z = 88 + 7.2 * np.sin(a), 39 + 7.2 * np.cos(a); carta((x, topo_(x, KV + 1., z) + .1, z), 2.0, h + .4, a, 'rede', nx=2, ny=2)
    lanterna(88., 39., KV + 3.3, 1.7, (13, 2.6)); [luz(88 + 6 * np.sin(a), KV + 1.6, 39 + 6 * np.cos(a), MAR, 7, 1.1) for a in (.2, 2.4, 4.6)]; [fungo(88 + 8 * np.sin(a), ch(88 + 8 * np.sin(a), 39 + 8 * np.cos(a), KV + 1.5), 39 + 8 * np.cos(a), 5, 4., .6) for a in (.2, 2.6, 4.7, 5.8)]
    for a in (1.45, 3.35, 5.05): # lampiões em estaca, à altura da mão
        x, z = 88 + 6.7 * np.sin(a), 39 + 6.7 * np.cos(a); pau((x, KV - .1, z), (x, KV + 1.9, z), .06, 'tabua2', 5); objeto('lampiao', (x, KV + 1.9, z), ry(a), 1.2, col=False, luz=2.4); CHAMA.append(dict(t='brasa', p=[x, KV + 2.13, z], s=.17)); luz(x * .92 + 88 * .08, KV + 2.2, z * .92 + 39 * .08, LAMP, 9.5, 2.3, 1)
    escaler(at(83.0, KV + .30, 33.6), ry(.9) @ rz(.10), 3.4, 1.05); prop('caixa', 84.9, 32.2, .5, 1.5, y=KV + 1.6); prop('barril', 81.6, 35.4, .2, 1., y=KV + 1.6)
    luz(78, 2.6, 37.5, LAMP, 5, 1., 1); objeto('lampiao', (77.6, ch(77.6, 38.5, 2.), 38.5), ry(.3), 1.2)
    # ================ túnel
    for x, y, z, a, k in ((86.4, -3.6, 49.6, .4, 0), (80.6, -5.8, 57., .9, 1), (72.4, -8.6, 65.4, .9, 0), (68.2, -10.6, 74.6, .1, 1)):
        for e in (-1, 1): x_, z_ = x + e * 1.75 * np.cos(a), z - e * 1.75 * np.sin(a); pau((x_, y - .7, z_), (x_ - e * .35 * np.cos(a), y + 2.9, z_ + e * .35 * np.sin(a)), .15, 'tabua2', 5)
        pau((x - 1.9 * np.cos(a), y + 2.75, z + 1.9 * np.sin(a)), (x + 1.9 * np.cos(a), y + 2.85, z - 1.9 * np.sin(a)), .16, 'tabua2', 5); k and lanterna(x, z, y + 1.9, 1.1, (7.5, 1.5)); fungo(x + 1.3 * np.cos(a), ch(x + 1.3 * np.cos(a), z - 1.3 * np.sin(a), y + 1.2), z - 1.3 * np.sin(a), 5, 4., .8)
    for s, (x, y, z, a) in enumerate(((83.6, -4.8, 53.4, 1.1), (77.0, -7., 60., 1.1), (70., -9.4, 68., .4))): escaler(at(x + .9, y - .1, z + 1.0), ry(a) @ rz(.8), 1.5, .6) if s == 1 else prop(('barril', '', 'caixa')[s], x + .8, z + .9, a, 1., y=y + 1.4)
    # ================ A PACIÊNCIA (norte): navio de guerra encalhado; entra-se pelo rombo da proa, sobe-se por dentro
    Mx = ry(np.pi / 2) # comprimento no sentido do x: proa a oeste (u = -1 fica em x menor)
    NP_, NL, NW, NH = at(95.5, WC, 72.6), 29., 8.2, 5.7
    PA_, pn = nau(NP_, Mx, NL, NW, NH, 1.6, .62, vao=((-.93, -.66, .26, .62, 0), (-.74, -.62, .86, 1.1, -1), (-.20, .02, .30, .56, 1)), alc=((9.0, 12.4, -3.4, -1.4),), porta=[(u, e) for u in (-.42, -.16, .10, .36, .62) for e in (-1, 1)], sd=3, mastro=((-.30, 13., .9, .30), (.42, 8.4, -.5, .28)))
    YD = WC + NH - 1.05 # convés
    M_i = lambda x, z: (x, WC + .62, z)
    for k in range(15): caixa((104.0 + k * .27 - .02, WC + .62, 74.0), (104.0 + k * .27 + .29, WC + .62 + (YD - WC - .62) * (k + 1) / 15., 76.0), 'tabua', 1.3, faces='xYzZ') # escada para o alçapão (degrau de até 30 cm: mais que isso o jogador não sobe)
    caixa((108.0, WC + .62, 74.0), (108.5, YD, 76.0), 'tabua', 1.3)
    for x in (86.6, 90.6, 94.6, 98.6, 102.6): # vaus, pés de carneiro, lampiões
        pau((x, YD - .28, 69.0), (x, YD - .28, 76.2), .12, 'tabua2', 4); [pau((x, WC + .6, z), (x, YD - .2, z), .10, 'tabua2', 6) for z in ((70.6, 74.6) if x < 103 else (70.6,))]
    for x, z, on in ((88.6, 72.6, 1), (96.6, 72.6, 1), (104., 71.6, 1)): lanterna(x, z, YD - 1.05, 1.2, (8.5, 1.8))
    for x, z, a, n_, e in ((92.4, 69.8, 0, 'caixa', 1.6), (92.9, 75.2, .2, 'barris', .8), (97.6, 75.4, .3, 'caixa2', 1.3), (101.2, 70.1, .6, 'barris', .75), (103.4, 69.6, .1, 'caixa', 1.6), (88.2, 75.1, .4, 'barril', 1.)): prop(n_, x, z, a, e, y=WC + 2.)
    for x, z, a in ((89.6, 69.9, np.pi), (100.8, 75.6, 0.)): objeto('canhao', (x, WC + .62, z), ry(a), .95)
    # tábuas podres: atrás delas, a despensa do contramestre (só a bala do caranguejo abre; a parede de tábuas é do jogo)
    caixa((106.9, WC + .6, 69.4), (107.1, YD - .1, 70.6), 'casco', 1.3); caixa((106.9, WC + .6, 72.4), (107.1, YD - .1, 74.0), 'casco', 1.3); caixa((106.9, WC + 2.8, 70.6), (107.1, YD - .1, 72.4), 'casco', 1.3)
    luz(109., WC + 2.2, 71.6, LAMP, 4.5, 1.2, 1); objeto('lampiao', (109.3, WC + .62, 70.6), ry(.4), 1.1); prop('barris', 109.0, 72.9, .5, .7, y=WC + 2.)
    # convés da Paciência: o cabrestante, caixotes, a proa quebrada por onde se pula de volta à areia
    def cabrest(x, y, z): torno([(.62, 0), (.55, .12), (.32, .28), (.28, .72), (.50, .82), (.52, 1.06), (.40, 1.14), (0, 1.16)], 10, x, y, z, 'tabua2'); torno([(.30, .30), (.38, .36), (.38, .62), (.30, .68)], 12, x, y, z, 'corrente', col=False)
    cabrest(94.6, YD, 75.0); lanterna_ = lambda x, y, z: (lambda y: (pau((x, y, z), (x, y + 2.1, z), .055, 'tabua2', 5), objeto('lampiao', (x, y + 2.1, z), ry(.5), 1.2, pe=1, col=False, luz=2.2), CHAMA.append(dict(t='brasa', p=[x, y + 2.33, z], s=.17)), luz(x, y + 2.3, z, LAMP, 9, 1.9, 1)))(ch(x, z, y + .9) if abs(ch(x, z, y + .9) - y) < .9 else y)
    lanterna_(92.8, YD, 76.2); lanterna_(103.6, YD, 69.2); [prop(n_, x, z, a, e, y=YD + .6) for x, z, n_, a, e in ((98.6, 70.2, 'caixa', .4, 1.7), (99.6, 71.4, 'caixa', 1., 1.6), (88.8, 74.6, 'barril', .4, 1.), (102.2, 75.4, 'barris', .2, .7), (86.6, 71.0, 'caixa2', .5, 1.2))]
    carta((91.7, YD + 9.4, 72.6), 6.4, 5.0, np.pi / 2 + .1, 'pano', nx=5, ny=4, incl=.12); pau((91.9, YD + 9.4, 69.2), (91.5, YD + 9.6, 76.0), .13, 'tabua2', 6, col=False); [pau((91.8, YD + 8.6, 72.6), (x, YD + 1., z), .018, 'corda', 3, col=False) for x, z in ((87., 69.4), (87., 75.8), (97., 69.0), (97., 76.2))]
    # ================ AS TRÊS IRMÃS (sul): navio de carga, deitado de leve para o convés do meio; mastros e cordas inteiros
    Mt = ry(np.pi / 2) @ rz(-.055)
    TP_, TL_, TW, TH = at(96., WC, 111.4), 27., 8.4, 5.2
    PT_, pt_ = nau(TP_, Mt, TL_, TW, TH, 1.5, None, vao=((-.90, -.70, .80, 1.1, 1),), porta=[(u, e) for u in (-.36, -.08, .20, .48, .76) for e in (-1, 1)], L='casco', sd=5, mastro=((-.52, 14.5, .5, .30), (.04, 15.5, .2, .33), (.60, 13., .3, .28)))
    YT = lambda z: WC + TH - 1.05 + (z - 111.4) * (-.055) * -1. # convés inclinado
    a_, b_ = at(75.4, yC(75.4, 109.6) - .1, 109.6), at(85.6, YT(109.8) + .02, 109.8) # prancha
    M_ = np.stack([np.array([(b_ - a_)[0], (b_ - a_)[1], (b_ - a_)[2]]) / np.linalg.norm(b_ - a_)], 1)
    dv = (b_ - a_) / np.linalg.norm(b_ - a_); ld = np.cross([0, 1, 0], dv); ld /= np.linalg.norm(ld); Mp = np.stack([ld, np.cross(dv, ld), dv], 1); Lp = np.linalg.norm(b_ - a_); caixa((-.95, -.12, 0), (.95, 0, Lp + .3), 'tabua', 1.3, M=Mp, t=a_); [caixa((-.95, 0, k * .62 + .3), (.95, .05, k * .62 + .38), 'tabua2', 1.3, M=Mp, t=a_, col=False) for k in range(int(Lp / .62))]; [pau(a_ + ld * e * .8 + dv * u - [0, 3.4, 0], a_ + ld * e * .8 + dv * u, .11, 'tabua2', 5) for e in (-1, 1) for u in (3.5, 7.4)]
    ve_ = [(88.98, 'a'), (96.54, 'b'), (104.1, 'c')]
    for k, (x, _) in enumerate(ve_): # vergas com vela rasgada e enxárcias
        h = (8.2, 9.6, 7.8)[k]; y0 = YT(111.4); pau((x + .2, y0 + h, 106.2), (x + .2, y0 + h + .5, 116.4), .14, 'tabua2', 6, col=False); carta((x + .2, y0 + h + .1, 111.2), 7.6, (3.4, 4.6, 3.0)[k], np.pi / 2, 'pano', nx=5, ny=3, incl=(.10, -.08, .12)[k]); [pau((x + .2, y0 + h + 1.4, 111.4), (x + dx, y0 + .9, z), .02, 'corda', 3, col=False) for dx in (-1.4, 1.4) for z in (107.6, 115.2)]
        [pau((x + .2, y0 + h, z), (x + .2 + dx, y0 + h - 2.6 - k * .3, z), .016, 'corda', 3, col=False) for z, dx in ((108., .3), (114.6, -.2))]
    caixa((101.6, YT(107.6) - .2, 107.4), (101.8, YT(107.6) + 1.95, 115.4), 'casco', 1.3); caixa((101.6, YT(111) + 1.75, 107.5), (109.2, YT(111) + 1.95, 115.3), 'tabua', 1.3) # castelo de popa: plataforma alta
    [caixa((101.6, YT(111) - .5, z0), (109.2 + e_, YT(111) + 1.95, z1), 'casco', 1.3) for z0, z1, e_ in ((107.2, 107.5, 0), (115.3, 115.6, 0))]; caixa((109.2, YT(111) - .5, 107.2), (109.5, YT(111) + 1.95, 115.6), 'casco', 1.3) # lados do castelo fechados: antes dava para cair lá embaixo e não sair
    for k in range(6): caixa((99.2 + k * .42, YT(113.5) - .3, 112.6), (99.2 + (k + 1) * .42 + (.05 if k < 5 else .25), YT(113.5) + 1.95 * (k + 1) / 6., 114.6), 'tabua', 1.3, faces='xYzZ')
    for z0, z1 in ((107.5, 112.5), (114.7, 115.3)): pau((101.8, YT(111) + 2.85, z0), (101.8, YT(111) + 2.85, z1), .06, 'tabua', 5); [pau((101.8, YT(111) + 1.95, z), (101.8, YT(111) + 2.85, z), .045, 'tabua2', 4) for z in np.arange(z0, z1 + .1, .9)]
    cabrest(105.0, YT(111) + 1.95, 109.4); lanterna_(107.6, YT(111) + 1.95, 114.4); lanterna_(94.0, YT(115.) - .05, 114.8); lanterna_(87.4, YT(108.) - .05, 107.9)
    for x, z, n_, a, e in ((91.4, 114.2, 'caixa', .5, 1.7), (92.6, 115.0, 'barris', .3, .75), (98.6, 108.4, 'caixa', .2, 1.6), (99.4, 109.4, 'barril', .4, 1.), (86.6, 113.6, 'caixa2', .3, 1.3), (106.6, 113.0, 'barril', .4, .9)): prop(n_, x, z, a, e, y=YT(111) + (.8 if x < 101 else 3.))
    # ================ O CONVÉS DO MEIO: pedaço inteiro de um convés, apoiado em pilares; tocos de mastro para se proteger
    caixa((AX0, AY - .34, AZ0), (AX1, AY, AZ1), 'tabua', 1.5, uv=1.6)
    for x in np.arange(AX0 + .6, AX1, 4.2):
        for z in (AZ0 + .5, AZ1 - .5, CZ_ + 1): pau((x, WC - 5.2, z), (x, AY - .2, z), .26, 'tabua2', 6, col=False)
    TOCO = ((89.6, 88.6), (98.4, 88.6), (89.6, 97.4), (98.4, 97.4))
    for k, (x, z) in enumerate(TOCO): h = (2.7, 3.4, 3.2, 2.6)[k]; torno([(.70, -.2), (.64, .1), (.58, .5), (.55, h), (.40, h + .22), (.22, h + .05), (0, h + .30)], 10, x, AY, z, 'tabua2'); torno([(.585, .8), (.65, .86), (.65, 1.12), (.58, 1.18)], 12, x, AY, z, 'corda', col=False)
    for a, b in (((AX0, AY, AZ0 - .16), (AX1, AY + 1.0, AZ0)), ((AX0, AY, AZ1), (AX1, AY + 1.0, AZ1 + .16)), ((AX1, AY, AZ0 - .16), (AX1 + .16, AY + 1.0, 91.2)), ((AX1, AY, 94.8), (AX1 + .16, AY + 1.0, AZ1 + .16)), ((AX0 - .16, AY, AZ0 - .16), (AX0, AY + 1.0, 91.3)), ((AX0 - .16, AY, 94.7), (AX0, AY + 1.0, AZ1 + .16))): caixa(a, b, 'casco', 1.5); caixa((a[0] - .08, b[1], a[2] - .08), (b[0] + .08, b[1] + .10, b[2] + .08), 'tabua2', 1.6, col=False); caixa((a[0], AY, a[2]), (b[0], AY + 5.5, b[2]), 'tabua', 3., g='invisivel')
    for z in (91.15, 94.85): pau((AX0, AY - .3, z), (AX0, AY + 3.9, z), .20, 'tabua2', 7)
    pau((AX0, AY + 3.7, 90.5), (AX0, AY + 3.75, 95.5), .20, 'tabua2', 6)
    pau((AX0, AY + 3.7, 91.2), (92.8, YD + .5, 76.2), .05, 'corrente', 4, col=False); pau((AX0, AY + 3.7, 94.8), (104.6, YT(109) + 2.3, 109.), .05, 'corrente', 4, col=False) # as duas correntes da grade: dizem para onde ir
    yb_ = yC(77.4, 93.) ; dv = at(AX0 + .1, AY - .02, 93.) - at(76.4, yC(76.4, 93.) - .02, 93.); Lp = np.linalg.norm(dv); dv /= Lp; ld = np.cross([0, 1, 0], dv); ld /= np.linalg.norm(ld); caixa((-1.45, -.16, 0), (1.45, 0, Lp), 'tabua', 1.3, M=np.stack([ld, np.cross(dv, ld), dv], 1), t=(76.4, yC(76.4, 93.) - .02, 93.)); [pau((x, WC - 4.8, z), (x, AY + .75, z), .13, 'tabua2', 6) for x in (79.6, 82.6) for z in (91.6, 94.4)]; [pau((77., AY + .5, z), (AX0, AY + .8, z), .03, 'corda', 4, col=False) for z in (91.6, 94.4)]
    lanterna_(84.74, AY - .4, 90.6); lanterna_(84.74, AY - .4, 95.4)
    for x, z, n_, a, e in ((86.6, 100.4, 'caixa', .4, 1.6), (101.6, 85.4, 'barris', .4, .75), (101.4, 100.8, 'caixa2', .2, 1.3)): prop(n_, x, z, a, e, y=AY + .8)
    # ================ A SOBERANA: só a popa, enorme, com as janelas acesas; o resto está dentro da pedra
    SX, SZ, SW = 107.2, 93., 15.; OU = 'ouro'
    larg_ = lambda y: SW / 2 * (.74 + .26 * np.sin(lim((y - WC + 2) / 8.) * np.pi / 2)) - .10 * max(0, y - WC - 9)
    ys = [WC - 3., WC + .2, WC + 2.6, WC + 5.4, WC + 6.0, WC + 8.8, WC + 9.4, WC + 12.0, WC + 13.4]; Q, U = [], []; rec = lambda y: SX + .16 * max(0, y - WC) * 1.0
    for y0, y1 in zip(ys[:-1], ys[1:]):
        zs = np.linspace(-1, 1, 11)
        for a, b in zip(zs[:-1], zs[1:]):
            zm = SZ + (a + b) / 2 * larg_(y0)
            if y0 == WC + 2.6 and abs(zm - SZ) < 1.3: continue # porta da câmara
            p = [[rec(y0), y0, SZ + a * larg_(y0)], [rec(y0), y0, SZ + b * larg_(y0)], [rec(y1), y1, SZ + b * larg_(y1)], [rec(y1), y1, SZ + a * larg_(y1)]]; Q.append(p); U.append([[x[2] / 2.4, -x[1] / 2.4] for x in p])
    quads(Q, U, 'casco')
    for y0, y1, n_ in ((WC + 6.2, WC + 8.6, 7), (WC + 9.6, WC + 11.8, 6)): # fileiras de janelas acesas
        for k in range(n_): z = SZ + (k - (n_ - 1) / 2) * (larg_(y0) * 2 - 1.2) / n_; w = .62; quads([[[rec(y0) - .05, y0, z - w], [rec(y0) - .05, y0, z + w], [rec(y1) - .05, y1, z + w], [rec(y1) - .05, y1, z - w]]], [[[0, 1], [1, 1], [1, 0], [0, 0]]], 'janela', col=False, luz=7.); [pau((rec(y0) - .10, y0 - .1, z + s * (w + .14)), (rec(y1) - .10, y1 + .1, z + s * (w + .14)), .10, OU, 5, col=False) for s in (-1, 1)]
        CHAMA.append(dict(t='brilho', p=[rec(y0) - .6, (y0 + y1) / 2, SZ], s=1.2)); [luz(rec(y0) - 1.8, (y0 + y1) / 2, SZ + z, (1., .66, .30), 15, 2.0, 0) for z in (-4.4, 0, 4.4)]
    for y, r_ in ((WC + 5.7, .26), (WC + 9.1, .24), (WC + 12.3, .24), (WC + 2.4, .2)): pau((rec(y) - .12, y, SZ - larg_(y) - .3), (rec(y) - .12, y, SZ + larg_(y) + .3), r_, 'ouro' if r_ > .21 else 'tabua2', 6)
    for y, d_ in ((WC + 5.9, 1.5), (WC + 9.2, 1.2)): caixa((rec(y) - d_, y - .12, SZ - larg_(y) + .4), (rec(y) + .1, y, SZ + larg_(y) - .4), 'tabua2', 1.5); [torno([(.05, 0), (.09, .16), (.04, .34), (.07, .62), (.05, .72)], 6, rec(y) - d_ + .1, y, z, 'ouro', col=False) for z in np.arange(SZ - larg_(y) + .5, SZ + larg_(y) - .4, .55)]; pau((rec(y) - d_ + .1, y + .76, SZ - larg_(y) + .4), (rec(y) - d_ + .1, y + .76, SZ + larg_(y) - .4), .07, 'tabua', 5, col=False) # galerias
    objeto('leao', (rec(WC + 13) - .3, WC + 12.9, SZ), ry(-np.pi / 2), 5.2, col=False, luz=1.6)
    for z in (-5., 0., 5.): # três fanais em cima da popa
        x_, y_ = rec(WC + 13.4) + .2, WC + 13.4 + (.9 if z == 0 else .2); torno([(.14, -1.1), (.10, .8), (.34, 1.0), (.42, 1.9), (.30, 2.2), (.10, 2.5), (0, 2.8)], 8, x_, y_, SZ + z, 'ouro', col=False, luz=2.); CHAMA.append(dict(t='brasa', p=[x_ - .3, y_ + 1.5, SZ + z], s=.62)); luz(x_ - 1.2, y_ + 1.6, SZ + z, (1., .62, .26), 13, 2.2, 1)
    for s in (-1, 1): # costados entrando na pedra
        Q, U = [], []
        for y0, y1 in zip(ys[:-1], ys[1:]):
            for x0 in np.arange(0, 17, 2.2): p = [[rec(y0) + x0, y0, SZ + s * larg_(y0)], [rec(y0) + x0 + 2.2, y0, SZ + s * larg_(y0)], [rec(y1) + x0 + 2.2, y1, SZ + s * larg_(y1)], [rec(y1) + x0, y1, SZ + s * larg_(y1)]]; u = [[x[0] / 2.4, -x[1] / 2.4] for x in p]; Q.append(p if s > 0 else p[::-1]); U.append(u if s > 0 else u[::-1])
        quads(Q, U, 'casco')
    caixa((SX + 2.1, WC + 13.2, SZ - 6.), (SX + 17, WC + 13.4, SZ + 6.), 'tabua', 2.2, faces='Y')
    # escada do convés para a câmara
    for k in range(5): caixa((AX1 - .1 + k * .92, AY - .3, 91.5), (AX1 - .1 + (k + 1) * .92 + .1, AY + (WC + 2.6 - AY) * (k + 1) / 5., 94.5), 'tabua', 1.4, faces='xYzZ')
    # câmara do almirante
    C0, C1, CY = (107.5, 88.2), (114.6, 97.8), WC + 2.6; caixa((107.2, CY - .2, C0[1]), (C1[0], CY, C1[1]), 'tabua', 1.3, faces='Y', uv=1.6); caixa((107.2, CY + 3.0, C0[1]), (C1[0], CY + 3.2, C1[1]), 'tabua2', 1.4, faces='y'); caixa((C1[0], CY, C0[1]), (C1[0] + .2, CY + 3., C1[1]), 'lambri', 1.3, faces='x'); caixa((107.2, CY, C0[1] - .2), (C1[0], CY + 3., C0[1]), 'lambri', 1.3, faces='Z'); caixa((107.2, CY, C1[1]), (C1[0], CY + 3., C1[1] + .2), 'lambri', 1.3, faces='z')
    for z0, z1 in ((C0[1], 91.7), (94.3, C1[1])): caixa((107.62, CY, z0), (107.74, CY + 3., z1), 'lambri', 1.3, faces='Xx')
    caixa((107.4, CY + 2.5, 91.6), (107.74, CY + 3., 94.4), 'lambri', 1.3)
    prop('mesa', 111.6, 93., np.pi / 2, 2.2, y=CY + 1.5); prop('banco', 113.2, 93., np.pi / 2, 1., y=CY + 1.5); objeto('castical', (111.5, ch(111.5, 93., CY + 1.6), 92.6), ry(.3), .55); CHAMA.append(dict(t='vela', p=[111.5, ch(111.5, 93., CY + 1.6) + .5, 92.6], s=.08)); luz(111., CY + 1.9, 93., (1., .66, .34), 10, 2.3, 1); objeto('leao', (114.4, CY + 2.0, 93.), ry(-np.pi / 2), 2.0, col=False); prop('caixa', 109., 97., .2, 1.6, y=CY + 1.); prop('busto', 113.9, 89., -.8, 1.5, y=CY + 1.); caixa((108.4, CY, 88.3), (111., CY + .5, 89.6), 'tabua2', 1.3); caixa((108.45, CY + .5, 88.35), (110.95, CY + .62, 89.55), 'damasco', 1.3, col=False)
    carta((114.5, CY + 2.9, 90.6), 1.9, 2.3, -np.pi / 2, 'estandarte'); carta((114.5, CY + 2.9, 95.4), 1.9, 2.3, -np.pi / 2, 'cartamar'); quads([[[108.2, CY + .012, 90.8], [108.2, CY + .012, 95.2], [113.6, CY + .012, 95.2], [113.6, CY + .012, 90.8]]], [[[0, 0], [0, 1.6], [2, 1.6], [2, 0]]], 'tapete', col=False)
    # ================ praia de quilhas (oeste): concha, a calafate e o trapiche do bote
    yp_ = lambda x, z: yC(x, z, -12.5)
    altar(71.4, 101.4, 1.3, 'Cemitério de Navios', -12.6)
    escaler(at(74.6, yp_(74.6, 86.4) + .55, 86.4), ry(.35), 2.6, .95); [pau((74.6 + a, yp_(74.6, 86.4) - .1, 86.4 + b), (74.6 + a * .4, yp_(74.6, 86.4) + .75, 86.4 + b), .07, 'tabua2', 5) for a in (-.8, .8) for b in (-1.2, 1.2)] # o barco que ela conserta há cem anos
    yf_ = yp_(76.4, 89.4); objeto('fogueira', (76.4, yf_ + .05, 89.4), e=.85); CHAMA.append(dict(t='fogueira', p=[76.4, yf_ + .3, 89.4], s=.48)); luz(76.4, yf_ + .95, 89.4, FOGO, 11, 2.3, 1); [prop(n_, x, z, a, e, y=-13.4) for x, z, n_, a, e in ((73.4, 90.0, 'caixa', .3, 1.5), (72.9, 88.6, 'barril', .2, 1.), (75.6, 83.4, 'balde', 0, 1.2), (77.2, 91.2, 'banco', .5, .9))]
    for k in range(10): x = 76.2 + k * .46; caixa((x, WC + .50, 101.4 + q.uniform(-.05, .05)), (x + .40, WC + .60, 103.4 + q.uniform(-.05, .05)), 'tabua' if k % 3 else 'tabua2', 1.4)
    for x in (77.6, 80.4): [pau((x, WC - 4., z), (x, WC + (1.3 if x > 80 else .55), z), .11, 'tabua2', 6) for z in (101.5, 103.3)]
    ENT.append(dict(t='cais', k='cem', n='Cemitério de Navios', p=[83.4, WC, 102.6], a=round(-np.pi / 2, 3), l=[80.9, WC + .6, 101.7], d=[79.4, 102.4]))
    # ================ o resto do cemitério: cascos quebrados, um navio enfiado no teto, mastros, correntes, costelas
    nau(at(79.5, 3.4, 113.), ry(.7) @ rx(1.12), 19., 5.4, 3.6, 1.6, sd=8, falha=.05, conves=0, nu=12)                              # ainda está caindo
    nau(at(116.5, WC + .8, 76.), ry(.55) @ rz(.95), 15., 4.8, 3.2, 1.3, sd=9, falha=.12, conves=0, nu=10); nau(at(114.5, WC - .4, 112.), ry(-.7) @ rz(-.7) @ rx(-.16), 15., 5., 3.4, 1.4, sd=10, falha=.10, conves=0, nu=10)
    navio(at(73.6, WC + .1, 68.8), ry(2.2) @ rz(.18))
    for x, z, a, i, Lg in ((80.2, 81.4, .7, .5, 1.9), (82.6, 105.6, 2.1, -.7, 1.8), (110.6, 84.6, 1.2, .4, 2.0), (70.4, 80.6, .2, 1.2, 1.7)): escaler(at(x, (WC if x > 78 else yp_(x, z)) - .25, z), ry(a) @ rz(i), Lg, .75)
    for a, b, r_ in (((83.8, WC - 3., 80.8), (87.6, WC + 8.5, 82.), .20), ((105.4, WC - 3., 82.4), (103.4, WC + 11., 80.), .24), ((81.6, WC - 3., 97.8), (79.8, WC + 6.4, 99.6), .17), ((111., WC - 3., 104.), (106., WC + 9., 104.6), .22), ((72.4, -13., 112.), (80.6, -8.6, 115.), .20)): pau(a, b, r_, 'tabua2', 7, col=False); m_ = (at(*a) * .25 + at(*b) * .75); pau(m_ + [-1.6, .3, .7], m_ + [1.6, -.2, -.7], .09, 'tabua2', 5, col=False)
    for x, z, w_, h in ((87.3, 81.9, 2.2, 3.2), (103.5, 80.2, 2.4, 3.6), (106.4, 104.5, 2.2, 3.)): carta((x, WC + 7.4, z), w_, h, q.uniform(0, 3), 'pano', nx=3, ny=3, incl=.1)
    for x, z, h in ((86., 78.6, 12), (99., 105.2, 13), (91., 104., 9), (110., 98., 12), (78., 84., 8), (100., 80.6, 10)): t_ = topo_(x, WC + 2, z); carta((x, t_ + .2, z), .5, min(h, t_ - WC - 1.5), q.uniform(0, 3), 'corrente' if x > 90 else 'alga', 1, 6)
    for k in range(34): a, d = q.uniform(0, 6.28), 27 * q.random() ** .5; x, z = CX_ + d * np.sin(a), CZ_ + d * np.cos(a); t_ = topo_(x, WC + 2.5, z); h = q.uniform(1., 3.4); t_ > WC + 12 and torno([(0, -h), (h * .07, -h * .55), (h * .16, -h * .2), (h * .30, .3)], 6, x, t_, z, 'rocha2', col=False)
    for x, z in ((82.8, 88.6), (104.6, 98.8)): t_ = topo_(x, WC + 2, z); carta((x, t_ + .2, z), 1.5, t_ - WC + .3, .4 + x, 'escorre', 1, 3, luz=2.0); carta((x + .3, t_ + .2, z + .2), 1.1, t_ - WC + .3, 1.9 + x, 'escorre', 1, 3, luz=1.8); luz(x, WC + 1.4, z, GELO_, 7, 1.2); ENT.append(dict(t='queda', p=[x, WC, z], h=round(t_ - WC, 1))) # o mar escorre pelo teto
    FEIXE.append(dict(p=[94, AY, 93], h=17.5, r0=2.2, r1=4.2, c=LUA)); luz(94, WC + 16., 93, LUA, 30, 4.4); luz(94, WC + 6.5, 93, LUA, 15, 1.6); FEIXE.append(dict(p=[79.5, WC, 108.], h=16, r0=.8, r1=2.2, c=LUA)); luz(79.6, WC + 9, 107., LUA, 16, 2.4)
    for x, z, c_, i in ((82, 82, MAR, 1.5), (95, 80.6, MAR, 1.4), (108, 84.6, MAR, 1.5), (83, 99, FRIO, 1.3), (95, 105, MAR, 1.5), (108, 106, FRIO, 1.4), (116, 92, MAR, 1.), (100, 118, MAR, 1.2), (80, 116, MAR, 1.3), (72, 76, FRIO, 1.4), (90, 65.4, MAR, 1.2), (106, 66, MAR, 1.2)): luz(x, WC + 1.5, z, c_, 11, i); fungo(x, yC(x, z, WC - .5), z, 7, 3.5, .5); CHAMA.append(dict(t='brilho', p=[x, WC - .4, z], s=1.8))
    for x, z in ((90., 74.), (100., 74.), (90., 110.), (101., 110.)): luz(x, WC + 11.5, z, LUA, 12, 1.7) # luar nos dois conveses
    luz(77., -2.5, 108., LUA, 12, 1.5); luz(83., 1.0, 114., FRIO, 9, 1.2) # e no navio do teto
    luz(69., -9.6, 88., FRIO, 9, 1.3); fungo(66.8, yC(66.8, 86.), 86., 6, 4., .8); fungo(67.4, yC(67.4, 93.), 93., 6, 4., .8); lanterna(68.6, 84.6, -9.8, 1.4, (10, 2.0))
    for x, z, n_, a, e in ((68., 91.6, 'pedra3', .4, .7), (76.8, 79.4, 'pedra1', 1.2, .9), (75.4, 104.8, 'pedra5', 2., 1.), (73., 74.6, 'pedra3', .3, 1.1)): prop(n_, x, z, a, e, -.14, y=-9. if x < 71 and z > 80 else -13.)
    costela(82.6, 86.0, WC - 1.2, .8, 2.6, 6, .16)
elif ETAPA == 'n_agua':
    agua('cova', 78.6, 29., 98., 50., KV + .16, 1.2, 'raso', dentro=lambda x, z: np.hypot(x - 88., z - 39.) < 10.)
    agua('cemiterio', 60, 59, 126, 126, WC, 1.1, dentro=lambda x, z: np.hypot(x - CX_, z - CZ_) < 34.5)
