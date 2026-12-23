#!/usr/bin/env python3
"""Camadas da terceira leva: sal, sebe morta, tapete, damasco, azulejo, ossário, casco, retratos e rosto da Maré. Tudo por código. uso: extra3.py <int> [folha.png]  (depois de extra.py)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from malha import paleta
OUT = sys.argv[1]; r = np.random.default_rng(57); S = 128; T = {}
def nz(n, m=None): m = m or n; a = r.random((n, m)); a = np.pad(a, ((0, 1), (0, 1)), 'wrap'); return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((S + S // m, S + S // n), Image.BICUBIC), np.float32)[:S, :S] / 255
def oit(b, k=4): return sum(nz(b * 2 ** i) / 2 ** i for i in range(k)) / sum(1 / 2 ** i for i in range(k))
cor = lambda c, l: np.array(c, float)[None, None] * l[..., None]; y, x = np.mgrid[0:S, 0:S] / S
def relevo(h, f=1.): return (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * f + (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * f * .6
def des(f, k=4, fundo=(0, 0, 0), m='RGB'): im = Image.new(m, (S * k, S * k), fundo); f(ImageDraw.Draw(im), S * k); return np.asarray(im.resize((S, S), Image.LANCZOS), np.float32) / 255
g = oit(4); f = oit(24, 2)
# cristais: células facetadas (cada uma com uma inclinação de luz)
from scipy.spatial import cKDTree
def celas(n, sd): q = np.random.default_rng(sd); pt = q.random((n, 2)); P9 = np.concatenate([pt + [i, j] for i in (-1, 0, 1) for j in (-1, 0, 1)]); d, i = cKDTree(P9).query(np.stack([x.ravel(), y.ravel()], 1), k=2); return (d[:, 1] - d[:, 0]).reshape(S, S), (i[:, 0] % n).reshape(S, S), (np.stack([x.ravel(), y.ravel()], 1) - P9[i[:, 0]]).reshape(S, S, 2), q
bd, ic, dv, q = celas(90, 3); an = q.uniform(0, 6.28, 90); T['sal'] = paleta(np.clip(cor([.78, .82, .84], .74 + 1.9 * (dv[..., 0] * np.cos(an[ic]) + dv[..., 1] * np.sin(an[ic])) + .22 * (q.random(90)[ic] - .5) + .35 * (g - .5) - .22 * (bd < .012)) - .10 * np.clip((oit(5) - .55) * 5, 0, 1)[..., None] * [0, .25, .5], 0, 1), 32)
# sebe morta: galhos trançados com folhas de sal
def seb(d, N):
    for k in range(420):
        X, Y, a = r.uniform(0, N), r.uniform(0, N), r.uniform(0, 6.28); L = N * r.uniform(.05, .17); e = r.uniform(.5, 1.2); c = tuple(int(v * e) for v in (74, 60, 46)); d.line([(X, Y), (X + np.cos(a) * L, Y + np.sin(a) * L)], fill=c, width=int(r.uniform(3, 8)))
        for t in (.4, .7, 1.): 
            if r.random() < .75: u, v, w = X + np.cos(a) * L * t, Y + np.sin(a) * L * t, r.uniform(6, 14); e = r.uniform(.6, 1.15); d.polygon([(u, v - w), (u + w * .6, v), (u, v + w), (u - w * .6, v)], fill=tuple(int(q_ * e) for q_ in ((150, 158, 150) if r.random() < .45 else (70, 92, 74))))
T['sebe'] = paleta(np.clip(des(seb, fundo=(18, 22, 20)) * (.75 + .5 * g)[..., None], 0, 1), 36)
# tapete vermelho com barra dourada (u atravessa) e gasto no meio
b = np.minimum(x, 1 - x); fr = ((b > .06) & (b < .085)) | ((b > .15) & (b < .165)); lo = np.abs(((x * 6) % 1) - .5) + np.abs(((y * 6) % 1) - .5); fl = (lo < .20) & (b > .2); te = .5 + .5 * np.sin(x * 402) * np.sin(y * 402); ga = np.clip((oit(4) - .5) * 4, 0, 1) * (b > .25)
T['tapete'] = paleta(np.clip(cor([.40, .085, .075], .86 + .3 * te - .15 + .5 * (g - .5)) * (1 - (fr | fl))[..., None] + cor([.62, .46, .20], .8 + .3 * te + .3 * (g - .5)) * (fr | fl)[..., None] - (.10 * ga)[..., None] + cor([.25, .20, .16], .25 * ga), 0, 1), 32)
# parede de damasco (azul-escuro com folhas) e lambri
u, v = (x * 4 + (np.floor(y * 4) % 2) * .5) % 1 - .5, (y * 4) % 1 - .5; fo = (np.abs(u) < .16 * np.cos(v * 2.9) + .03 * np.sin(v * 24)) & (np.abs(v) < .44); ne = np.abs(u) < .018; mo = np.clip((oit(4) - .54) * 5, 0, 1)
T['damasco'] = paleta(np.clip(cor([.17, .24, .30], .82 + .4 * (g - .5) + .10 * (nz(4, 70) - .5)) + cor([.17, .15, .08], (fo & ~ne) * (.8 + .5 * (f - .5))) - cor([.10, .12, .12], mo * .8), 0, 1), 32)
def lam(d, N):
    d.rectangle([0, 0, N, N], fill=(74, 48, 32))
    for i in range(2): a = N * i / 2; d.rectangle([a + N * .05, N * .16, a + N * .45, N * .86], fill=(46, 28, 18)); d.rectangle([a + N * .07, N * .185, a + N * .44, N * .85], fill=(88, 58, 38)); d.rectangle([a + N * .07, N * .185, a + N * .44, N * .20], fill=(128, 90, 60))
    d.rectangle([0, 0, N, N * .07], fill=(112, 76, 48)); d.rectangle([0, N * .07, N, N * .095], fill=(34, 20, 14)); d.rectangle([0, N * .92, N, N], fill=(56, 36, 24))
T['lambri'] = paleta(np.clip(des(lam) * (.75 + .5 * nz(60, 5) * .6 + .3 * g)[..., None], 0, 1), 36)
# azulejo da cozinha: quadros brancos com desenho azul, alguns quebrados
def azu(d, N):
    k = N / 4
    for i in range(4):
        for j in range(4):
            a, b_ = i * k, j * k; e = r.uniform(.8, 1.05); d.rectangle([a, b_, a + k, b_ + k], fill=(70, 68, 62)); d.rectangle([a + 6, b_ + 6, a + k - 6, b_ + k - 6], fill=tuple(int(v * e) for v in (190, 194, 188)))
            if r.random() < .10: d.rectangle([a + 6, b_ + 6, a + k - 6, b_ + k - 6], fill=(104, 92, 78)); continue
            c = tuple(int(v * e) for v in (46, 78, 122)); m = k / 2
            for s in range(4): t = s * np.pi / 2; d.ellipse([a + m + np.cos(t) * k * .23 - k * .11, b_ + m + np.sin(t) * k * .23 - k * .11, a + m + np.cos(t) * k * .23 + k * .11, b_ + m + np.sin(t) * k * .23 + k * .11], fill=c); d.pieslice([a + (s % 2) * k - k * .2, b_ + (s // 2) * k - k * .2, a + (s % 2) * k + k * .2, b_ + (s // 2) * k + k * .2], 0, 360, fill=c)
            d.ellipse([a + m - k * .07, b_ + m - k * .07, a + m + k * .07, b_ + m + k * .07], fill=(200, 160, 70))
T['azulejo'] = paleta(np.clip(des(azu) * (.72 + .5 * g)[..., None] - (.18 * np.clip((oit(5) - .56) * 5, 0, 1))[..., None] * [.6, .8, 1], 0, 1), 40)
# parede de ossos: fileira de crânios entre feixes de fêmures
def oss(d, N):
    d.rectangle([0, 0, N, N], fill=(26, 20, 16))
    for lin in range(4):
        y0 = N * lin / 4
        if lin % 2 == 0:
            for i in range(6):
                c = N * (i + .5) / 6; e = r.uniform(.75, 1.1); w = N * .074; q_ = tuple(int(v * e) for v in (188, 170, 134)); som = tuple(int(v * e) for v in (120, 104, 80)); cy = y0 + N * .10
                d.ellipse([c - w, cy - w, c + w, cy + w * .95], fill=som); d.ellipse([c - w * .92, cy - w, c + w * .86, cy + w * .75], fill=q_); d.rectangle([c - w * .55, cy + w * .5, c + w * .55, cy + w * 1.45], fill=som); d.rectangle([c - w * .5, cy + w * .5, c + w * .45, cy + w * 1.3], fill=q_)
                for s in (-1, 1): d.ellipse([c + s * w * .42 - w * .27, cy + w * .02, c + s * w * .42 + w * .27, cy + w * .56], fill=(18, 13, 11))
                d.polygon([(c, cy + w * .5), (c - w * .13, cy + w * .82), (c + w * .13, cy + w * .82)], fill=(24, 18, 14))
                for t in range(-3, 4): d.line([(c + t * w * .15, cy + w * 1.0), (c + t * w * .15, cy + w * 1.32)], fill=(50, 40, 30), width=3)
        else:
            for i in range(14):
                for j in range(2):
                    c, cy = N * (i + .5 * (j + 1)) / 14, y0 + N * (.07 + .115 * j); w = N * .036; e = r.uniform(.6, 1.1); d.ellipse([c - w, cy - w, c + w, cy + w], fill=tuple(int(v * e * .6) for v in (170, 150, 116))); d.ellipse([c - w * .85, cy - w * .9, c + w * .7, cy + w * .6], fill=tuple(int(v * e) for v in (176, 156, 120))); d.ellipse([c - w * .3, cy - w * .3, c + w * .3, cy + w * .3], fill=(60, 44, 32))
T['ossos'] = paleta(np.clip(des(oss) * (.7 + .55 * g)[..., None], 0, 1), 40)
# casco do navio por dentro: tábuas largas, pregos e craca
tb = (y * 5) % 1; pr = (np.hypot(((x * 4) % 1 - .5) / 4, (tb - .5) / 5) < .010); jn = np.abs(((x + .37 * np.floor(y * 5)) % 1) - .5) < .008; cr = np.clip((oit(9) - .60) * 8, 0, 1)
T['casco'] = paleta(np.clip(cor([.34, .24, .17], .90 + .45 * (nz(60, 4) - .5) + .4 * (g - .5) + .22 * ((np.floor(y * 5) * 7) % 3 / 2 - .5) - .8 * (tb < .07) + .25 * ((tb > .07) & (tb < .14)) - .6 * jn - .5 * pr) * (1 - cr)[..., None] + cor([.55, .54, .46], cr * (.7 + .8 * (f - .5) + relevo(oit(14, 2), 1.5))), 0, 1), 36)
# ------------------------------------------------------------------ retratos a óleo (moldura dourada)
def moldura_(d, N): d.rectangle([0, 0, N, N], fill=(120, 86, 38)); d.rectangle([N * .02, N * .02, N * .98, N * .035], fill=(190, 146, 74)); d.rectangle([N * .075, N * .06, N * .925, N * .94], fill=(58, 38, 18)); d.rectangle([N * .09, N * .072, N * .91, N * .928], fill=(34, 30, 28))
def rosto(d, N, pele=(168, 122, 92), cab=(92, 84, 76), barba=0, roupa=(70, 26, 26), coroa=0, cic=0, menina=0, velado=0, chapeu=0):
    c, k = N * .5, N * (.80 if menina else 1.); som = tuple(int(v * .62) for v in pele); luz = tuple(min(255, int(v * 1.22)) for v in pele); p = lambda a, b_: (c + a * k, N * .47 + b_ * k); el = lambda a, b_, w, h, q_: d.ellipse([*p(a - w, b_ - h), *p(a + w, b_ + h)], fill=q_)
    d.ellipse([N * .2, N * .12, N * .8, N * .8], fill=(50, 44, 38)); d.polygon([p(-.36, .455 / k * N), p(-.27, .27), p(-.10, .20), p(.10, .20), p(.27, .27), p(.36, .455 / k * N)], fill=roupa); d.polygon([p(-.36, .455 / k * N), p(-.27, .27), p(-.10, .20), p(-.02, .455 / k * N)], fill=tuple(int(v * 1.35) for v in roupa))
    if menina or velado: el(0, .02, .20, .25, cab)
    d.rectangle([*p(-.06, .08), *p(.06, .23)], fill=som); el(0, 0, .135, .175, som); el(-.018, -.004, .118, .165, pele); el(-.045, -.03, .06, .09, luz) if not barba else None
    if not menina and not velado: d.pieslice([*p(-.15, -.20), *p(.15, .06)], 180, 360, fill=cab)
    if menina: d.pieslice([*p(-.155, -.20), *p(.155, .12)], 180, 360, fill=cab); d.rectangle([*p(-.12, -.07), *p(.12, -.03)], fill=cab)
    for s in (-1, 1): el(s * .052, -.012, .027, .015 if not menina else .022, (224, 214, 196)); el(s * .052, -.012, .012, .014, (36, 30, 34) if not menina else (40, 96, 120)); d.line([p(s * .085, -.050), p(s * .022, -.044)], fill=tuple(int(v * .7) for v in cab), width=int(N * .012))
    d.polygon([p(0, -.01), p(-.018, .055), p(.022, .055)], fill=som); d.line([p(-.035, .092), p(.035, .092)], fill=(120, 58, 50), width=int(N * .012))
    if barba: d.polygon([p(-.13, .03), p(-.06, .075), p(.06, .075), p(.13, .03), p(.09, .22), p(0, .29), p(-.09, .22)], fill=cab); d.line([p(-.035, .105), p(.035, .105)], fill=(110, 56, 48), width=int(N * .014))
    if cic: d.line([p(.028, -.095), p(.078, .012)], fill=(228, 172, 150), width=int(N * .012))
    if coroa:
        d.polygon([p(-.14, -.13), p(-.15, -.25), p(-.09, -.19), p(-.05, -.28), p(0, -.20), p(.05, -.28), p(.09, -.19), p(.15, -.25), p(.14, -.13)], fill=(196, 150, 62)); d.line([p(-.14, -.14), p(.14, -.14)], fill=(240, 204, 120), width=int(N * .012))
    if chapeu: d.polygon([p(-.24, -.13), p(.24, -.13), p(.13, -.19), p(.10, -.30), p(-.10, -.30), p(-.13, -.19)], fill=(38, 46, 58))
Q_ = dict(rei=dict(barba=1, coroa=1, cic=1), iris=dict(menina=1, pele=(196, 158, 132), cab=(66, 44, 30), roupa=(52, 92, 104)), rainha=dict(velado=1, pele=(182, 140, 116), cab=(40, 30, 30), roupa=(60, 50, 84)), piloto=dict(barba=1, chapeu=1, cab=(112, 92, 70), roupa=(40, 60, 78)))
for n_, o in Q_.items():
    def dq(d, N, o=o): moldura_(d, N); rosto(d, N, **o); [d.rectangle([a, b_, c_, e_], fill=(120, 86, 38)) for a, b_, c_, e_ in ((0, N * .94, N, N), (0, 0, N * .075, N), (N * .925, 0, N, N))]; d.rectangle([0, N * .985, N, N], fill=(70, 48, 22)); d.line([(N * .02, 0), (N * .02, N)], fill=(180, 138, 70), width=8)
    a = des(dq); rac = np.abs(oit(7, 3) - .5) < .012; T['ret_' + n_] = paleta(np.clip(a * (.82 + .35 * g + .14 * (nz(30, 60) - .5))[..., None] * (1 - .28 * rac)[..., None], 0, 1), 48)
# rosto da Maré: água escura com olhos claros de menina
ond = .5 + .5 * np.sin(y * 50 + 3 * np.sin(x * 9) + 6 * nz(4)); T['mareal'] = paleta(np.clip(cor([.10, .42, .46], .55 + .8 * (ond - .5) + .8 * (g - .5)) + cor([.5, .7, .7], np.clip(ond - .86, 0, 1) * 3), 0, 1), 32)
# mostrador do relógio de marés
def rel(d, N):
    d.rectangle([0, 0, N, N], fill=(30, 34, 36)); d.ellipse([N * .02, N * .02, N * .98, N * .98], fill=(128, 96, 48)); d.ellipse([N * .05, N * .05, N * .95, N * .95], fill=(54, 40, 24)); d.ellipse([N * .07, N * .07, N * .93, N * .93], fill=(176, 166, 138)); d.ellipse([N * .28, N * .28, N * .72, N * .72], fill=(38, 74, 88)); c = N / 2
    for k in range(24): a = k / 24 * 6.2832; q_ = 1 if k % 2 else .7; d.line([(c + np.sin(a) * N * .41, c - np.cos(a) * N * .41), (c + np.sin(a) * N * (.36 + .02 * q_), c - np.cos(a) * N * (.36 + .02 * q_))], fill=(44, 30, 22), width=14 if k % 6 == 0 else 7)
    d.line([(c, c), (c + N * .10, c - N * .34)], fill=(40, 24, 20), width=22); d.line([(c, c), (c - N * .05, c - N * .24)], fill=(130, 40, 30), width=18); d.ellipse([c - 26, c - 26, c + 26, c + 26], fill=(190, 146, 74))
T['relogio'] = paleta(np.clip(des(rel) * (.8 + .4 * g)[..., None], 0, 1), 40)
a = dict(np.load(OUT + '/tex.npz')); a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(T), 'novas,', len(a), 'camadas')
if len(sys.argv) > 2: L_ = [v[..., :3] for v in T.values()]; L_ += [np.zeros((S, S, 3), np.uint8)] * (-len(L_) % 7); Image.fromarray(np.concatenate([np.concatenate(L_[i:i + 7], 1) for i in range(0, len(L_), 7)])).resize((S * 14, S * 2 * (len(L_) // 7)), 0).save(sys.argv[2])
