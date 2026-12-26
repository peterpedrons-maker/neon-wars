#!/usr/bin/env python3
"""Gente da leva 1 do bestiário: a Beata (salineira que reza), Matias (o marujo que correu) e a Santa do Sal (a mulher sem rosto).
uso: gente8.py <makehuman/data> <pasta skins> <texturas> <int> [nomes...]   depois rodar feras.py, que junta estes corpos em dados/feras.*"""
import sys; src3 = open((__file__.rsplit('/', 1)[0] if '/' in __file__ else '.') + '/gente3.py').read(); __file__ = __file__.replace('gente8.py', 'gente3.py')
exec(src3[:src3.index('# ================================================================== Íris')]); salch = T_('salchao'); salp = T_('salparede')
def salpo(f, k=.55, sd=21): return lambda p, n, q: mix(f(p, n, q), tri3(salch, p, n, 2.6) * [1.10, 1.08, 1.04], lim(ruido(p, 13, sd) * 2.6 + k - .35 + .4 * lim(n[:, 1])))
def manto(L, n, a0, cor, res, osso='chest', ez=.9, dobra=9, fun=.014, at=(0, 0, 0), pesos=None): # pano em volta do corpo, aberto na frente (a0), com dobras
    V, F = sub(*torno(L, n, a0=a0, a1=2 * np.pi - a0, ez=ez), 1); a = np.arctan2(V[:, 0], V[:, 2]); h = lim((L[-1][1] - V[:, 1]) * 2.2); V = V + (np.sin(a * dobra + V[:, 1] * 2) * fun * h)[:, None] * np.stack([np.sin(a), a * 0, np.cos(a)], 1); W = np.zeros((len(V), len(B)))
    if pesos: W = pesos(V)
    else: W[:, ib(osso)] = 1
    c.L.append((V + np.array(at), F, W, cor, res, None))
# ================================================================== BEATA: velha miúda, véu comprido duro de sal, terço enrolado na mão
if QUER('beata'):
    corpo([('caucasian-female-old', 1.), ('universal-female-old-averagemuscle-minweight', 1.)], 'FECHA', 'FECHA'); N = salpo(pano_((.20, .17, .19)), .08, 4); veu = salpo(lambda p, n, q: np.array([.60, .57, .50]) * lim(.92 + ruido(p * [3.2, .5, 3.2], 15, 6) * .75)[:, None], .30, 9)
    def rb(p, n, q): a = q * [.80, .76, .74]; a = mix(a, a * .35, lim(1.5 - np.min(np.linalg.norm(p[:, None] - olho[None], axis=2), 1) / .020)); return mix(a, tri3(salch, p, n, 3.) * 1.05, lim(ruido(p, 17, 33) * 3 - .9) * .85)
    c.pele(corpo_mask & (rosto_(.05) | maos_()), pele('old_caucasian_female'), rb, 760); c.casca(corpo_mask & (cab < .2) & (y > cint - .12) & (br < .88) & (y < pesc + .02), .022 + .035 * lim(br) * (eb > .4), N, 300, 3); saia(c, cint + .03, .04, .165, .30, N, 260, dob=.03); c.casca(corpo_mask & (ep > .3) & (pn > .6), .022, couro_(.45), 160, 1)
    h = hd; tz = c.R[ib('neck')][2]
    def pv(V): W = np.zeros((len(V), len(B))); k = lim((h[1] - .04 - (V[:, 1] + h[1])) / .22); W[:, ib('head')] = 1 - k; W[:, ib('chest')] = k; return W
    manto([(.30, -.86), (.275, -.62), (.235, -.40), (.175, -.22), (.140, -.10), (.132, .02), (.118, .11), (.075, .175), (.0, .195)], 20, .62, veu, 430, ez=1.02, dobra=7, fun=.016, at=(0, h[1], h[2] - .012), pesos=pv)
    c.casca((eb > .5) & (br > .80) & (br < .97), .010, lambda p, n, q: mix(np.array([.12, .08, .06]) * np.ones_like(p), np.array([.40, .26, .14]) * np.ones_like(p), (np.sin(p[:, 0] * 260) * np.sin(p[:, 1] * 260) > 0) * 1.), 90, 1); SAI['beata.g'] = np.array(punho(c.P, 'R')); SAI['beata.h'] = np.array(punho(c.P, 'L')); c.fecha('beata', 1.25, .9, pag=2)
# ================================================================== MATIAS, O QUE CORREU: marujo novo e seco, olhos arregalados, camisa em tiras, corda do escaler ainda no peito
if QUER('matias'):
    corpo([('caucasian-male-young', 1.), ('universal-male-young-averagemuscle-minweight', 1.), ('head/head-fat-decr', .9)], 'FECHA', 'FECHA'); cam = lambda p, n, q: mix(np.array([.46, .44, .38]) * lim(.88 + ruido(p * [2.4, .6, 2.4], 18, 6) * .8)[:, None], np.array([.16, .22, .30]) * lim(.9 + ruido(p, 30, 2) * .5)[:, None], (np.abs((p[:, 1] * 15) % 1 - .5) < .20) * 1.); suj = lambda f, k=.4, sd=5: lambda p, n, q: mix(f(p, n, q), tri3(limo, p, n, 2.6) * [.62, .74, .60], lim(ruido(p, 9, sd) * 3 + k - .9 + .8 * lim(.75 - p[:, 1])))
    def rt(p, n, q): a = (q * .5 + q.mean(1, keepdims=True) * .5) * [1.02, 1.0, .92] * lim(1 + ruido(p, 22, 2) * .5)[:, None]; d = np.min(np.linalg.norm(p[:, None] - olho[None], axis=2), 1); a = mix(a, a * [.42, .36, .34], lim((olho[0, 1] - .062 - p[:, 1]) * 40) * lim((p[:, 2] - hd[2] - .02) * 30) * lim((p[:, 1] - hd[1] + .09) * 30) * .8 * lim(.7 + ruido(p, 60, 5))); a = mix(a, a * [.40, .32, .34], lim(1.8 - d / .024)); a = mix(a, np.array([.92, .90, .80]) * np.ones_like(a), lim(1.9 - d / .0125)); a = mix(a, np.array([.05, .05, .06]) * np.ones_like(a), lim(1.8 - d / .0045)); return mix(a, tri3(coral, p, n, 5.) * .8, lim(ruido(p, 13, 44) * 5 - 2.3) * .9)
    c.pele(corpo_mask & ((cab > .3) | rosto_() | maos_() | (eb > .3) | (pn > .45) | (y > cint)), pele('young_caucasian_male'), rt, 900)
    ras = ruido(X, 16, 12) > -.20; c.casca(corpo_mask & (cab < .2) & (y > cint - .10) & (br < .52) & (y < pesc + .01) & (ras | (y > pesc - .12)), .018 + .02 * lim(br) * (eb > .4), suj(cam), 340, 3); c.casca(((ep > .2) & (pn < .58) | ((y < cint + .02) & (eb < .1) & (ep > .02))) & ((pn < .44) | ras), .024, suj(pano_((.26, .24, .24)), .5), 240, 2); cinto(couro_(.5))
    e = np.array([.62, .78, 0]); cb = c.R[ib('chest')] + [0, .02, 0]; d_ = np.abs((X - cb) @ np.array([.78, -.62, .06])); c.casca(corpo_mask & (d_ < .030) & (eb < .25) & (y > cint - .02) & (y < pesc + .03), .036, lambda p, n, q: np.array([.50, .40, .25]) * lim(.75 + .4 * np.sin((p @ np.array([90, 90, 40.])) * 2) + .3 * ruido(p, 40, 3))[:, None], 150, 2)
    cabelo(fio((.26, .18, .11)), .020, .010, .064, 230, .10); SAI['matias.g'] = np.array(punho(c.P, 'R')); SAI['matias.h'] = np.array(punho(c.P, 'L')); c.fecha('matias', 1.25, .95, pag=3)
# ================================================================== A SANTA DO SAL: mulher talhada em sal, manto até o chão, e no lugar do rosto uma superfície lisa
if QUER('santa'):
    corpo([('caucasian-female-young', 1.), ('universal-female-young-averagemuscle-averageweight', 1.)], 'FECHA', 'FECHA')
    def talha(t=1.0, k=.0): # sal talhado: sulcos finos que descem com o pano, veios claros de cristal e trincas estreitas; nada de mancha larga (vira borrão de perto)
        def f(p, n, q):
            an = np.arctan2(p[:, 0], p[:, 2]); su = np.abs(np.sin(an * 13 + p[:, 1] * 1.1 + ruido(p, 5, 3) * .9)); sh = .74 + .34 * lim(su * 1.5) + ruido(p * [1, .5, 1], 46, 8) * .22; a = np.array([.70, .72, .74]) * t * sh[:, None]
            a = mix(a, tri3(salch, p, n, 4.2) * [1.02, 1.04, 1.06] * t, .30 + .25 * lim(ruido(p, 30, 21) * 3)); tr = np.abs(ruido(p * [1, .7, 1], 9, 14)); a = mix(a, a * .45, lim(1.6 - tr / .012) * .8)
            return mix(a, np.array([.92, .94, .96]) * np.ones_like(p) * t, lim(ruido(p, 70, 31) * 6 - 2.6) * .6)
        return f
    fz = X[:, 2] - hd[2]; rs_ = (cab > .5) & (fz > .02); c.pele(corpo_mask & (maos_() | (cab > .3) | (pn > .8)), pele('young_caucasian_female'), lambda p, n, q: talha(1.05)(p, n, q), 420)
    V, F = sub(*torno([(0, -.135), (.050, -.122), (.082, -.080), (.098, -.02), (.100, .05), (.088, .115), (.05, .155), (0, .165)], 16, ez=1.12), 1); c.peca(V + hd + [0, .032, .024], F, 'head', lambda p, n, q: np.array([.86, .87, .88]) * lim(.97 + ruido(p, 30, 5) * .12)[:, None], 330) # rosto liso, sem nada
    c.casca(corpo_mask & (cab < .2) & (y > cint - .12) & (br < .86) & (y < pesc + .02), .024 + .06 * lim(br - .3) * (eb > .4), talha(.92), 340, 3); saia(c, cint + .04, .02, .175, .40, talha(.94), 420, dob=.05); V, F = sub(*torno([(.142, -.028), (.150, 0), (.142, .028)], 20, ez=.86), 1); c.peca(V + [0, cint + .02, .0], F, 'hips', talha(.7), 120)
    h = hd
    def ps(V): W = np.zeros((len(V), len(B))); k = lim((-.10 - V[:, 1]) / .20); b_ = lim((-.62 - V[:, 1]) / .5) * .55; W[:, ib('head')] = 1 - k; W[:, ib('chest')] = k * (1 - b_); W[:, 0] = k * b_; return W
    manto([(.46, -1.50), (.42, -1.15), (.37, -.80), (.31, -.50), (.235, -.27), (.158, -.13), (.142, .0), (.130, .11), (.085, .185), (0, .205)], 26, .66, talha(1.0), 640, ez=.98, dobra=9, fun=.026, at=(0, h[1], h[2] - .014), pesos=ps); SAI['santa.g'] = np.array(punho(c.P, 'R')); SAI['santa.h'] = np.array(punho(c.P, 'L')); c.fecha('santa', 1.2, .8, pag=3)
g_ = dict(np.load(f'{OUT}/gente.npz')); g_.update(SAI); np.savez(f'{OUT}/gente.npz', **g_); a = dict(np.load(f'{OUT}/tex.npz')); a.update(TEX); np.savez(f'{OUT}/tex.npz', **a)
