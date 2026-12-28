# O que cada corpo ganha além da receita dele (gente*.py). Uma função por corpo, chamada no começo de c.fecha. Pendentes: até 8 por corpo (cabelo comprido usa 3, barba 1).
def _(nome):
    def d(f): EXTRA[nome] = f; return f
    return d
costas = lambda: (X[:, 2] < c.R[ib('chest')][2]); ombros = lambda: (W0[:, 5] + W0[:, 6] + W0[:, 9] + W0[:, 10] > .5) & (c.N[:, 1] > .1); tronco = lambda: (eb < .3) & (cab < .1) & (ep < .1) & (y > cint)
salC = lambda p, n, q: np.array([.90, .94, .97]) * lim(.86 + ruido(p, 60, 5) * .4)[:, None]
@_('afogado')
def f():
    cabm = fioC((.115, .145, .105)); mechas(cabm, 22, .30, .014, f=-.005, ate=.085, base=False, mole=1.3, falha=.1, fora=.008)
    brota((W0[:, 6] + W0[:, 5] > .5) | (y > pesc - .10) & (eb < .4) & (cab < .1) & costas(), 28, CRACA, osseo, (.8, 1.7), 5, 3, junto=6); brota((ep > .4) & (pn > .25) & (pn < .6), 8, CRACA, osseo, (.6, 1.2), 5, 9, junto=4)
    fivela(ferroC(1.3), None, .02, .046, .026); tiras(cint - .03, (28, 12, 205, 186), panoC((.50, .46, .40)), .30, .040, .03)
@_('guardiao')
def f():
    brota(ombros() | tronco() & (y > pesc - .22), 60, CRACA, osseo, (1.2, 3.0), 6, 3, junto=8, extra=.045); brota((ep > .5) & (pn > .55), 24, CRACA, osseo, (1., 2.2), 5, 5, junto=6, extra=.03)
    [fileira([cint + .06 + .13 * k], [-.16, -.10, .10, .16], bronze(1.5, 3), .013, 1, 'chest', .062) for k in range(3)]; tiras(cint - .05, (20, -20, 60, -60, 160, 200), couroC(.8), .30, .050, .055, mole=.8, cone=.5, ponta=.25); fivela(bronze(1.4, 3), cint - .02, 0, .085, .045)
@_('sineiro')
def f():
    barra_rasgada(.12, 3); co = cordaC; q = farrapo([.05, cint - .01, c.R[ib('hips')][2] + .165], .40, .012, co, n=6, mole=1.0, ponta=.1, e=.012); farrapo([.075, cint - .01, c.R[ib('hips')][2] + .160], .30, .012, co, n=5, col=q, ponta=.1, e=.012); q = farrapo([.10, cint + .34, .13], .22, .020, couroC(.9), 'chest', 4, .7); brota((br > .55) & (eb > .5), 14, REBITE, latao, (.7, 1.), 5, 3, extra=.03)
@_('cortesao')
def f():
    brota(ombros() | tronco() & costas(), 30, CRISTAL, salC, (.6, 1.6), 5, 3, junto=5, extra=.03); fileira([cint + .05 + .062 * k for k in range(6)], [.0], salC, .011, 1, None, .045); re = lambda p, n, q: salF(p, n) * 1.08
    q = farrapo([0, pesc - .015, _frente(pesc - .05, 0, .03)], .17, .045, re, 'chest', 5, .7, .6, ponta=-.5, N=(0, 0, 1)); farrapo([0, pesc - .02, _frente(pesc - .05, 0, .045)], .11, .034, re, 'chest', 4, col=q, ponta=-.5, N=(0, 0, 1)); tiras(cint - .06, (155, 172, 190, 207), re, .44, .055, .035, ponta=.15, mole=.9)
@_('cortesa')
def f():
    brota(ombros() | (cab > .5) & (y > olho[0, 1] + .06), 26, CRISTAL, salC, (.5, 1.4), 5, 3, junto=5, extra=.03); colar(lambda p, n, q: np.array([.80, .86, .92]) * np.ones_like(p), .012, 20, .10); re = lambda p, n, q: salF(p, n) * 1.1
    tiras(cint + .02, (168, 192), re, .62, .050, .03, ponta=-.2, mole=1., n=6); V, F = sub(*torno([(.0, -.0), (.055, .030), (.060, -.030)], 8), 1); [c.peca(V * [1.3, 1, .5] + [s * .05, cint + .03, c.R[ib('hips')][2] - .165], F, 'spine', re, 30) for s in (1, -1)]
@_('ama')
def f():
    pr = lisoC((.13, .15, .20)); barra_rasgada(.09, 6); tiras(cint + .0, (160, 178, 196), pr, .55, .040, .03, n=6); q = farrapo([.10, cint, .12], .30, .010, latao, n=6, mole=.7, ponta=.0, e=.010); caixa_([.10, cint - .31, .125], [.006, .035, .005], latao, 'hips', None, q); caixa_([.10, cint - .335, .125], [.018, .007, .005], latao, 'hips', None, q); brota(ombros(), 16, CRISTAL, salC, (.4, .9), 5, 3, junto=4, extra=.04)
@_('alabardeiro')
def f():
    pl = lambda p, n, q: tri3(placa, p, n, 2.6) * [1.5, 1.45, 1.35]; [fileira([yy], [-.13, -.07, .07, .13], latao, .010, l, 'chest', .046) for yy in (cint + .05, cint + .30) for l in (1, -1)]; fivela(latao, None, 0, .040, .032); tiras(cint - .02, (50, 80, -50, -80), couroC(.75), .26, .045, .045, mole=.7, cone=.45, ponta=.15, n=4)
    r_ = lisoC((.50, .12, .10)); tiras(cint - .01, (150, 168, 192, 210), r_, .52, .060, .040, ponta=-.1, n=6); bolsa(np.radians(118), couroC(.8)); brota((ep > .5) & (pn > .56) & (X[:, 2] > 0), 16, REBITE, latao, (.7, 1.), 5, 4, extra=.028)
@_('valenca')
def f():
    ve = lisoC((.52, .13, .11)); tiras(cint - .02, (58, 74), ve, .40, .055, .045, ponta=-.1, n=6); re = lisoC((.90, .88, .80)); q = farrapo([0, pesc + .0, _frente(pesc - .05, 0, .035)], .17, .042, re, 'chest', 5, .7, .5, ponta=-.5, N=(0, 0, 1)); farrapo([0, pesc, _frente(pesc - .05, 0, .05)], .10, .032, re, 'chest', 4, col=q, ponta=-.5, N=(0, 0, 1)); fileira([cint + .06 + .075 * k for k in range(5)], [-.075, .075], latao, .013, 1, None, .038)
    for s in 'LR': o = c.R[ib('arm' + s)]; g = 1 if s == 'L' else -1; V, F = sub(*torno([(.062, -.012), (.070, .004), (.05, .02), (0, .026)], 9), 1); c.peca(V * [1.15, 1, .95] + o + [g * .012, .058, 0], F, 'arm' + s, latao, 60); [corda_(np.array([o + [g * .012 + np.sin(a) * .074, .052, np.cos(a) * .064], o + [g * .012 + np.sin(a) * .084, .005, np.cos(a) * .074]]), .0065, latao, 'arm' + s) for a in np.linspace(0, 6.28, 13)[:-1]]
    sobranc(fioC((.18, .12, .08)), .006)
@_('duarte')
def f():
    barba_(fioC((.30, .27, .24)), 11, .13); cb = lisoC((.42, .21, .17)); cm = np.array([0, pesc - .50, c.R[ib('neck')][2]]); [farrapo([np.sin(a) * .325, pesc - .495, c.R[ib('neck')][2] + np.cos(a) * .28], .07, .014, cb, 'chest', 3, col=ib('chest'), ponta=.3) for a in np.linspace(.62, 6.283 - .62, 26)]
    anel_corpo(cint - .012, .012, cordaC, 2, .035); tiras(cint - .03, (20, 34), cordaC, .24, .011, .035, ponta=.1); brota((ep > .4) & (pn > .1) & (pn < .6), 10, CRACA, osseo, (.6, 1.3), 5, 9, junto=5, extra=.02)
@_('tome')
def f():
    barba_(fioC((.26, .18, .12)), 12, .12); bolsa(np.radians(100), couroC(.8)); fivela(latao, None, 0, .040, .030); brota((ep > .4) & (pn > .72) & (pn < .86), 14, REBITE, latao, (.7, 1.), 5, 4, extra=.028); sobranc(fioC((.2, .14, .1)), .007)
    for s in (1, -1): S_ = np.linspace(0, 1, 9)[:, None]; A = np.array([s * .10, pesc - .13, _frente(pesc - .13, s * .10, .03)]); P = A * (1 - S_) + np.array([s * .085, pesc + .015, c.R[ib('neck')][2] - .03]) * S_; P[:, 2] += np.sin(S_[:, 0] * np.pi) * .03; corda_(P, .012, couroC(.7))
@_('prego')
def f():
    barba_(fioC((.60, .56, .50)), 16, .30, .018, mole=1.0, topo=.052); mechas(fioC((.58, .54, .48)), 22, .26, .016, f=.0, ate=.06, mole=1.); barra_rasgada(.16, 5, 9); colar(latao, .022, 17, .16, rx=.13); V = lisoC((.36, .07, .07)); tiras(cint + .0, (24, -24), V, .60, .060, .06, ponta=-.1, n=6); fivela(latao, cint - .01, 0, .10, .045)
@_('cobrador')
def f():
    barra_rasgada(.16, 7, 9); pr = lisoC((.15, .15, .18)); tiras(cint + .02, (165, 195, 150, 210), pr, .70, .070, .05, n=6, ponta=.3); q = farrapo([.13, cint, .13], .16, .008, latao, n=4, mole=.7, ponta=0, e=.008)
    for k in range(4): caixa_([.13 + (k - 1.5) * .012, cint - .20 - (k % 2) * .012, .14], [.004, .040, .004], latao, 'hips', rot(np.array([0, 0, 1.]), (k - 1.5) * .22), q)
    brota(tronco() & (X[:, 2] > 0), 22, [(.018, 0), (.018, .006), (0, .008)], latao, (.8, 1.1), 7, 4, extra=.034, torto=.2)
@_('ossada')
def f():
    tr = panoC((.42, .38, .32)); q = farrapo([.08, c.R[ib('chest')][1] - .02, c.R[ib('chest')][2] + .11], .26, .030, tr, 'chest', 5, 1.2); farrapo([-.06, c.R[ib('chest')][1] - .06, c.R[ib('chest')][2] + .11], .20, .024, tr, 'chest', 5, 1.2, seed=2); al = lambda p, n, q: np.array([.20, .30, .14]) * lim(.8 + ruido(p, 50, 3) * .6)[:, None]; farrapo([.0, c.R[ib('chest')][1] + .1, c.R[ib('chest')][2] - .11], .40, .020, al, 'chest', 6, 1.2, seed=3); tiras(cint - .03, (0, 95, -95), tr, .30, .045, .03)
    barra_rasgada(.12, 5, 9, .15); anel_corpo(cint - .02, .010, cordaC, 2, .03, 'hips'); brota((cab > .5) & (y > olho[0, 1] + .02), 7, CRACA, osseo, (.5, 1.1), 5, 5, junto=4)
@_('jardineira')
def f():
    co = lambda p, n, q: tri3(coral, p, n, 4) * [1.1, .78, .70]; fl = lambda p, n, q: np.array([.80, .22, .24]) * lim(.85 + ruido(p, 60, 4) * .5)[:, None]; brota(ombros(), 18, [(.010, 0), (.007, .05), (.010, .06), (0, .11)], co, (.6, 1.5), 5, 3, junto=5, extra=.03); fo2 = lambda p, n, q: tri3(sebe, p, n, 2.2) * 1.35
    tiras(cint + .03, (30, 90, 150, 210, 270, 330), fo2, .50, .050, .05, n=6, ponta=.2); V, F, W_, *_r = next(L for L in c.L if np.ptp(L[0][:, 1]) > .5 and L[5] is None); r = np.random.default_rng(3); i = r.choice(len(V), 34, replace=False)
    for k in i: p = V[k]; n = np.array([p[0], .15, p[2]]); n /= np.linalg.norm(n); s = np.cross([0, 1., 0], n); s /= np.linalg.norm(s); M = np.stack([s, n, np.cross(s, n)], 1); A, G = torno([(.006, 0), (.030, .014), (.022, .022), (0, .012)], 6); c.L.append(((A * r.uniform(.8, 1.3)) @ M.T + p, G, np.broadcast_to(np.pad(np.asarray(W_)[k], (0, 27 - W_.shape[1])), (len(A), 27)), fl, INTEIRO, None))
@_('mare3')
def f():
    ag2 = lambda p, n, q: np.array([.34, .86, .92]) * lim(.72 + .4 * np.sin(p[:, 1] * 60 + ruido(p, 12, 3) * 4))[:, None]; tiras(cint + .10, (120, 145, 215, 240), ag2, .95, .070, .05, n=8, mole=.9, ponta=.7); brota(ombros(), 14, BOLHA, ag2, (.5, 1.2), 6, 3, junto=4, extra=.02); colar(lambda p, n, q: np.array([.85, .97, .95]) * np.ones_like(p), .012, 20, .12)
@_('mineiro')
def f():
    barba_(fioC((.76, .74, .70)), 13, .16); brota(ombros() | (cab > .5) & (y > olho[0, 1] + .05), 30, CRISTAL, salC, (.5, 1.3), 5, 3, junto=6, extra=.012); volta_ombro(.012, cordaC, 2, 1); fivela(ferroC(1.3), None, 0, .042, .028); bolsa(np.radians(80), couroC(.9)); tiras(cint - .02, (200, 215), panoC((.54, .46, .36)), .28, .040, .035)
@_('capataz')
def f():
    brota(ombros(), 34, CRISTAL, salC, (.8, 2.0), 5, 3, junto=6, extra=.045); fivela(latao, None, 0, .055, .040); bolsa(np.radians(70), couroC(.8), k=1.3); q = farrapo([-.16, cint - .01, .12], .14, .009, ferroC(1.4), n=4, mole=.7, ponta=0, e=.009)
    for k in range(4): caixa_([-.16 + (k - 1.5) * .014, cint - .19 - (k % 2) * .014, .135], [.0045, .045, .004], ferroC(1.4), 'hips', rot(np.array([0, 0, 1.]), (k - 1.5) * .2), q)
    tiras(cint + .02, (150, 172, 194, 214), lambda p, n, q: couroC(.75)(p, n, q), .62, .075, .055, n=6, ponta=.2)
@_('beata')
def f():
    m = colar(lambda p, n, q: np.array([.30, .16, .10]) * np.ones_like(p), .010, 24, .16, pingente=latao); brota(ombros() | (cab > .5) & (y > olho[0, 1] + .08), 16, CRISTAL, salC, (.5, 1.1), 5, 3, junto=4, extra=.03); q = farrapo([.09, cint, .13], .30, .009, lambda p, n, q: np.array([.34, .18, .11]) * np.where(np.sin(p[:, 1] * 260) > -.2, 1, .4)[:, None], n=6, mole=.7, ponta=0, e=.009); barra_rasgada(.07, 6); tiras(cint + .02, (170, 188), lisoC((.60, .57, .50)), .45, .035, .03, n=5)
@_('matias')
def f():
    q = farrapo([.10, cint + .02, .13], .42, .011, cordaC, n=7, mole=1.1, ponta=.1, e=.011); caix = panoC((.50, .47, .40)); tiras(cint + .03, (150, 200), caix, .26, .038, .02, 'spine'); farrapo(c.R[ib('foreR')] + [-.01, -.02, .045], .16, .024, caix, 'foreR', 4); fivela(ferroC(1.3), None, 0, .042, .026); brota(ombros() | (pn > .2) & (pn < .5), 14, CRACA, osseo, (.6, 1.3), 5, 4, junto=5, extra=.01); sobranc(fioC((.2, .14, .09)), .0045, raiva=-.5)
@_('santa')
def f():
    brota(ombros() | (cab > .4) & (y > olho[0, 1] + .10), 20, CRISTAL, salC, (.6, 1.5), 5, 3, junto=5, extra=.03); colar(lambda p, n, q: np.array([.74, .77, .80]) * np.ones_like(p), .011, 22, .17, pingente=salC); barra_rasgada(.10, 6, 9, .5); q = farrapo([.05, cint, .16], .52, .012, lambda p, n, q: np.array([.62, .64, .66]) * lim(.8 + .4 * np.sin(p[:, 1] * 220))[:, None], n=7, mole=.8, ponta=0, e=.012); farrapo([.075, cint, .155], .40, .012, lambda p, n, q: np.array([.62, .64, .66]) * lim(.8 + .4 * np.sin(p[:, 1] * 220))[:, None], n=6, col=q, ponta=0, e=.012)
@_('carregador')
def f():
    barba_(fioC((.46, .43, .39)), 14, .17, .016); sobranc(fioC((.40, .37, .34)), .008); fivela(latao, None, -.05, .050, .034); q = tiras(cint - .03, (48, 62), lisoC((.52, .12, .10)), .34, .055, .055, n=5); bolsa(np.radians(-75), couroC(.9), k=1.2); tufos((eb < .2) & (y > pesc - .24) & (y < pesc - .06) & (np.abs(X[:, 0]) < .10) & (c.N[:, 2] > .3), 14, .022, fioC((.36, .32, .28)), .003, 4, .5); anel_corpo(0, .008, cordaC, 3, .0, None, (W0[:, ib('foreL')] > .5) & (br > .78) & (br < .84)) if False else None
@_('escudeiro')
def f():
    fivela(latao, None, 0, .045, .030); bolsa(np.radians(110), couroC(.8)); ve = lisoC((.44, .12, .10)); tiras(cint - .02, (20, -20, 160, 200), ve, .44, .055, .045, n=6, ponta=.1); brota(tronco(), 40, REBITE, latao, (.6, .8), 5, 3, extra=.034, torto=.1)
@_('tratador')
def f():
    pe = lambda p, n, q: np.array([.30, .24, .16]) * lim(.7 + .7 * ruido(p, 40, 4) + .3)[:, None]; tufos(ombros() | (y > pesc - .08) & (eb < .4) & (cab < .2), 60, .085, pe, .016, 6, .6); tufos((br > .60) & (br < .80) & (eb > .4), 26, .06, pe, .013, 7, .4); fivela(ferroC(1.3), None, 0, .050, .030); tiras(cint - .02, (40, 52, -48), couroC(.7), .42, .012, .05, n=6, ponta=0)
@_('montador')
def f():
    fivela(latao, None, 0, .045, .032); ve = lisoC((.40, .08, .10)); tiras(cint + .0, (150, 170, 190, 210), ve, .55, .065, .045, n=6, ponta=.2); bolsa(np.radians(85), couroC(.8)); brota(ombros(), 14, REBITE, latao, (.8, 1.1), 5, 3, extra=.045, torto=.1)
@_('acendedor')
def f():
    fr = lambda p, n, q: np.array([.58, .44, .16]) * lim(.8 + ruido(p, 40, 4) * .5)[:, None]; bolsa(np.radians(60), fr, k=.9, aba=couroC(.6)); bolsa(np.radians(95), couroC(.8)); fivela(latao, None, 0, .045, .028); ca = lisoC((.50, .22, .12)); q = farrapo([.05, pesc + .0, _frente(pesc - .06, .05, .04)], .32, .045, ca, 'chest', 6, 1.0, .7, ponta=-.1); farrapo([.02, pesc + .0, _frente(pesc - .06, .02, .055)], .24, .038, ca, 'chest', 5, col=q, ponta=-.1, seed=3); tiras(cint - .02, (195, 210), couroC(.6), .30, .040, .04)
@_('lavadeira')
def f():
    pa = lisoC((.72, .76, .78)); tiras(cint + .02, (168, 184), pa, .48, .040, .035, n=6, ponta=-.1); tiras(cint - .01, (62, 74), pa, .40, .050, .04, n=6, ponta=0.)
@_('marionete')
def f():
    po = lambda p, n, q: np.array([.90, .86, .74]) * lim(.8 + ruido(p, 90, 4) * .7)[:, None]; fileira([cint + .10, cint + .21, cint + .32], [0.], lambda p, n, q: np.array([.72, .12, .12]) * lim(.8 + ruido(p, 90, 4) * .7)[:, None], .026, 1, None, .020); fi = cordaC
    for b_, o in (('handR', [0, .02, 0]), ('handL', [0, .02, 0]), ('foreL', [0, .03, -.02]), ('head', [0, .20, -.02])): farrapo(c.R[ib(b_)] + o, .34, .0055, fi, b_, 7, 1.2, 1.4, ponta=0, e=.0055, N=(0, 0, 1))
    tiras(cint - .02, (90, 180, 270), lisoC((.60, .12, .12)), .20, .050, .03, n=4, ponta=.8)
@_('afogadac')
def f():
    ve = panoC((.46, .66, .58)); barra_rasgada(.18, 5, 9); tiras(cint + .02, (35, 95, 150, 215, 270, 325), ve, .60, .060, .035, n=7, ponta=.4); brota(ombros() | tronco() & costas(), 26, CRACA, osseo, (.6, 1.5), 5, 3, junto=6, extra=.012); al = lambda p, n, q: np.array([.20, .34, .15]) * lim(.8 + ruido(p, 50, 3) * .6)[:, None]; farrapo([.10, pesc - .04, _frente(pesc - .06, .1, .02)], .34, .020, al, 'chest', 6, 1.2); farrapo([-.12, pesc - .03, c.R[ib('chest')][2] - .08], .40, .022, al, 'chest', 6, 1.2, seed=4)
@_('enfaixado')
def f():
    fx = lambda p, n, q: np.array([.78, .72, .60]) * lim(.82 + .3 * np.sin(p[:, 1] * 160) * .4 + ruido(p, 40, 4) * .5)[:, None]; [farrapo(c.R[ib(b_)] + np.array(o), l, .022, fx, b_, 6, 1.2, 1.0, ponta=0.1, seed=k, N=(0, 0, 1)) for k, (b_, o, l) in enumerate((('foreR', [-.0, -.02, .04], .30), ('foreL', [0, -.02, .04], .22), ('head', [.06, .05, -.08], .34), ('calfR', [0, -.05, .06], .20), ('armL', [.03, -.04, .04], .26)))]; tiras(cint + .10, (30, 200), fx, .36, .024, .03, 'spine', n=6, ponta=.1)
@_('costurado')
def f():
    gr = lambda p, n, q: np.array([.12, .08, .07]) * np.ones_like(p); brota((np.abs(X[:, 0]) < .012) & (eb < .1) & (cab < .1) & (y > cint), 16, [(.0035, -.004), (.0035, .010), (0, .012)], gr, (1., 1.4), 4, 3, torto=.1); anel_corpo(cint - .012, .011, cordaC, 2, .030); tiras(cint - .03, (25, -40), cordaC, .22, .010, .035, ponta=.1); brota((br > .34) & (br < .42) & (eb > .5), 18, [(.0035, -.004), (.0035, .012), (0, .014)], gr, (1., 1.3), 4, 5, torto=.1)
EXTRA['costurado2'] = lambda: (brota((np.abs(X[:, 0]) < .012) & (eb < .1) & (cab < .1) & (y > cint), 14, [(.0035, -.004), (.0035, .010), (0, .012)], lambda p, n, q: np.array([.12, .08, .07]) * np.ones_like(p), (1., 1.4), 4, 3, torto=.1))
@_('enfermeira')
def f():
    br_ = lisoC((.86, .85, .80)); tiras(cint + .02, (166, 180, 194), br_, .52, .042, .035, n=6, ponta=-.1); q = farrapo([.11, cint, .13], .20, .006, ferroC(1.6), n=4, mole=.6, ponta=0, e=.006); [caixa_([.11 + s * .010, cint - .23, .135], [.004, .040, .003], ferroC(1.8), 'hips', rot(np.array([0, 0, 1.]), s * .18), q) for s in (1, -1)]; [caixa_([.11 + s * .012, cint - .185, .135], [.009, .009, .003], ferroC(1.8), 'hips', None, q) for s in (1, -1)]; [farrapo([s * .05, hd[1] + .07, hd[2] - .09], .30, .024, br_, 'head', 5, 1.1, ponta=-.1, seed=s + 3) for s in (1, -1)]; frente_mais((.30, .07, .06), lambda p, n: (ruido(p, 24, 71) * 5 - 2.2) * (p[:, 2] > .02) * (p[:, 1] > .35) * (p[:, 1] < pesc - .1))
@_('cirurgiao')
def f():
    fivela(ferroC(1.4), None, 0, .055, .032); fe = ferroC(1.9)
    for k, a in enumerate((-70, -55, 55, 70)): cm, e = meio(cint); a = np.radians(a); p = np.array([cm[0] + np.sin(a) * (e[0] + .05), cint - .03, cm[2] + np.cos(a) * (e[2] + .05)]); caixa_(p + [0, -.03, 0], [.018, .035, .008], couroC(.7), 'hips', rot(np.array([0, 1., 0]), a)); caixa_(p + [0, .035, 0], [.005, .040 + .008 * (k % 2), .004], fe, 'hips', rot(np.array([0, 1., 0]), a))
    tiras(cint + .02, (165, 180, 195), couroC(.8), .46, .040, .045, n=6, ponta=.1); frente_mais((.32, .05, .05), lambda p, n: (ruido(p, 20, 71) * 5 - 1.9) * (p[:, 2] > .02) * (p[:, 1] > .3) * (p[:, 1] < pesc - .08))
@_('bibliotecario')
def f():
    fi = lisoC((.60, .12, .14)); tiras(cint + .01, (24, 38, -30), fi, .56, .022, .05, n=7, ponta=-.05); pg_ = lambda p, n, q: np.where((np.abs((p[:, 1] * 45) % 1 - .5) < .16)[:, None], [.36, .28, .20], [.86, .80, .64]) * np.ones_like(p); tiras(cint + .0, (95, 265, 180), pg_, .30, .055, .05, n=4, ponta=-.05); barra_rasgada(.08, 6); fivela(latao, None, 0, .055, .034)
@_('figura')
def f():
    mechas(fioC((.42, .14, .07)), 18, .34, .018, f=-.01, ate=.06, base=False, mole=.35, cone=.35, fora=.02); brota((y < cint + .10) & (eb < .3), 30, CRACA, osseo, (.8, 1.8), 5, 3, junto=7, extra=.03); colar(latao, .013, 18, .10); brota((y > pesc - .14) & (y < pesc - .10) & (eb < .1), 12, BOLHA, latao, (.7, .9), 6, 4, extra=.02)
@_('gancheiro')
def f():
    volta_ombro(.012, cordaC, 3, -1); tiras(cint - .02, (34, 50, 190), cordaC, .26, .011, .035, ponta=.1); fivela(latao, None, -.03, .045, .026); [corda_(np.stack([hd[0] + s * .078 + np.sin(a) * 0, hd[1] + .022 + np.cos(a) * .014, hd[2] + .005 + np.sin(a) * .014], 1), .003, latao, 'head') for s in (1,) for a in [np.linspace(0, 6.28, 9)] if False]; sobranc(fioC((.10, .07, .05)), .006); bolsa(np.radians(-100), couroC(.8))
@_('faria1')
def f(): sobranc(fioC((.30, .18, .10)), .008); fivela(latao, None, 0, .050, .034); tiras(cint - .03, (30, 46, 200), panoC((.42, .40, .36)), .30, .045, .05); brota(ombros() | (ep > .4) & (pn > .2) & (pn < .6), 34, CRACA, osseo, (.7, 1.7), 5, 3, junto=6, extra=.02); volta_ombro(.013, cordaC, 2, 1)
@_('faria2')
def f(): sobranc(fioC((.30, .18, .10)), .006); fivela(latao, None, 0, .046, .028); tiras(cint - .03, (-30, -46, 160), panoC((.42, .40, .36)), .34, .040, .045); brota(ombros() | (ep > .4) & (pn > .2) & (pn < .6), 30, CRACA, osseo, (.6, 1.5), 5, 4, junto=6, extra=.02)
@_('almirante')
def f():
    ve = lisoC((.56, .12, .10)); tiras(cint - .02, (60, 76), ve, .44, .060, .055, n=6, ponta=-.1); re = lisoC((.88, .85, .76)); q = farrapo([0, pesc - .0, _frente(pesc - .05, 0, .045)], .18, .046, re, 'chest', 5, .7, .5, ponta=-.5, N=(0, 0, 1)); farrapo([0, pesc, _frente(pesc - .05, 0, .06)], .11, .036, re, 'chest', 4, col=q, ponta=-.5, N=(0, 0, 1)); fileira([cint + .05 + .075 * k for k in range(5)], [-.085, .085], latao, .014, 1, None, .045); brota(ombros() | tronco() & costas(), 26, CRACA, osseo, (.8, 1.8), 5, 3, junto=6, extra=.035)
    for k in range(3): caixa_([-.115 + k * .030, pesc - .15, _frente(pesc - .15, -.09, .052)], [.010, .018, .003], (lisoC((.60, .14, .12)), lisoC((.14, .22, .44)), lisoC((.66, .56, .2)))[k], 'chest'); V, F = torno([(.012, -.003), (.010, .004), (0, .006)], 7); c.L.append((V @ rot(np.array([1., 0, 0]), np.pi / 2).T + [-.115 + k * .030, pesc - .182, _frente(pesc - .15, -.09, .054)], F, _w(ib('chest'), len(V)), latao, INTEIRO, None))
    sobranc(fioC((.52, .48, .40)), .007)
@_('pedreiro')
def f():
    sobranc(fioC((.50, .47, .42)), .008); fivela(latao, None, 0, .055, .034); bolsa(np.radians(75), couroC(.9), k=1.2); fe = ferroC(1.6)
    for k, a in enumerate((-60, -78)): cm, e = meio(cint); a = np.radians(a); p = np.array([cm[0] + np.sin(a) * (e[0] + .055), cint - .03, cm[2] + np.cos(a) * (e[2] + .055)]); caixa_(p + [0, -.07, 0], [.007, .070, .007], lambda p, n, q: np.array([.46, .32, .18]) * np.ones_like(p), 'hips'); caixa_(p + [0, .015, 0], [.028 - k * .016, .014, .012], fe, 'hips', rot(np.array([0, 1., 0]), a))
    q = farrapo([.02, cint, .20], .30, .005, cordaC, n=5, mole=.8, ponta=0, e=.005, N=(0, 0, 1)); V, F = torno([(0, -.055), (.016, -.02), (.018, .0), (0, .012)], 6); c.L.append((V + [.02, cint - .31, .20], F, _w(q, len(V)), latao, INTEIRO, None))
@_('cozinheiro')
def f():
    fileira([cint + .06 + .065 * k for k in range(5)], [-.055, .055], lambda p, n, q: np.array([.24, .24, .28]) * np.ones_like(p), .011, 1, None, .040); br_ = lisoC((.86, .84, .78)); tiras(cint + .0, (166, 180, 194), br_, .40, .036, .045, n=5, ponta=-.1); tiras(cint - .02, (-62, -74), lambda p, n, q: np.where((np.abs((p[:, 1] * 16) % 1 - .5) < .14)[:, None], [.70, .16, .14], [.84, .82, .74]) * np.ones_like(p), .34, .055, .05, n=5, ponta=0.); sobranc(fioC((.22, .13, .08)), .007)
@_('retrato')
def f(): colar(lambda p, n, q: np.array([.86, .82, .70]) * np.ones_like(p), .011, 20, .11, pingente=latao); fileira([cint + .06 + .07 * k for k in range(5)], [0.], latao, .011, 1, None, .040); tiras(cint + .0, (160, 180, 200), lisoC((.30, .10, .12)), .56, .060, .045, n=6, ponta=.1)
@_('par1')
def f(): fileira([cint + .06 + .07 * k for k in range(5)], [-.05, .05], latao, .011, 1, None, .038); tiras(cint - .02, (56, 70), lisoC((.62, .52, .24)), .38, .045, .04, n=6, ponta=-.1); tiras(cint - .04, (160, 176, 192), lisoC((.14, .15, .20)), .46, .055, .035, n=6, ponta=.3)
@_('par2')
def f(): colar(lambda p, n, q: np.array([.90, .88, .82]) * np.ones_like(p), .011, 22, .10); fi = lisoC((.70, .20, .26)); tiras(cint + .03, (166, 182, 196), fi, .70, .045, .04, n=7, ponta=-.1)
@_('banhista')
def f():
    pe = fioC((.24, .15, .09)); tufos((eb < .2) & (y > pesc - .26) & (y < pesc - .05) & (np.abs(X[:, 0]) < .12) & (c.N[:, 2] > .3), 30, .032, pe, .005, 4, .5); tufos((eb > .5) & (br > .5) & (br < .85), 22, .024, pe, .0035, 6, .4); sobranc(pe, .009)
    for s in (1, -1): P = np.array([[s * q * .052, olho[0, 1] - .052 - .02 * q ** 2 + .016 * max(0, q - .7) * 3, 0] for q in np.linspace(.04, 1, 5)]); t = _KD(X[corpo_mask][:, :2]); P[:, 2] = X[corpo_mask][t.query(P[:, :2], k=8)[1]][..., 2].max(1) + .004; V, F, _z = fita_(P, .011, .010, np.array([0, 0, 1.]), .9); c.L.append((V, F, _w(ib('head'), len(V)), pe, INTEIRO, None))
    tiras(cint - .01, (40, 52), lisoC((.84, .80, .70)), .30, .050, .06, n=5, ponta=0.)
@_('vulto')
def f():
    so = lambda p, n, q: np.array([.050, .058, .072]) * lim(.8 + ruido(p, 40, 4) * .9)[:, None]; mechas(so, 24, .42, .018, f=.0, ate=.055, base=False, mole=1.5, cone=1.2, fora=.010, falha=.08); barra_rasgada(.34, 5, 11); [farrapo(c.R[ib(b_)] + np.array(o), l, .030, so, b_, 6, 1.4, 1.2, ponta=.9, seed=k, N=(0, 0, 1)) for k, (b_, o, l) in enumerate((('foreR', [0, -.02, -.02], .46), ('foreL', [0, -.02, -.02], .40), ('armR', [0, -.02, -.05], .38), ('armL', [0, -.02, -.05], .44)))]
@_('violante')
def f(): colar(lambda p, n, q: np.array([.90, .88, .82]) * np.ones_like(p), .012, 22, .10); tiras(cint + .02, (24, 40), lisoC((.80, .66, .34)), .52, .038, .045, n=6, ponta=-.1); tiras(cint + .02, (165, 195), lisoC((.80, .82, .80)), .66, .060, .04, n=6, ponta=.1)
