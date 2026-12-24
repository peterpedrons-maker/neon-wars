#!/usr/bin/env python3
"""Camadas da quarta leva (jardim, torre, ossário e navio reformados): vidro de estufa, roseira morta, desenhos de criança, riscos de conta, carta de navegação, estandarte, teia, papéis, gavetas de ossos. Tudo por código.
uso: extra4.py <int> [folha.png]   (depois de extra.py, extra3.py e cartas.py)"""
import sys, numpy as np
from PIL import Image, ImageDraw
from malha import paleta
OUT = sys.argv[1]; r = np.random.default_rng(91); S, K = 128, 4; N = S * K; T = {}
def nz(n, m=None): m = m or n; a = r.random((n, m)); a = np.pad(a, ((0, 1), (0, 1)), 'wrap'); return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((S + S // m, S + S // n), Image.BICUBIC), np.float32)[:S, :S] / 255
def oit(b, k=4): return sum(nz(b * 2 ** i) / 2 ** i for i in range(k)) / sum(1 / 2 ** i for i in range(k))
def des(f): im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); f(ImageDraw.Draw(im)); a = np.asarray(im.resize((S, S), Image.BOX), np.float32) / 255; return a[..., :3] / np.maximum(a[..., 3:], .01), a[..., 3]
def rgba(c, a, n=40, lim=.5): return np.dstack([paleta(np.clip(c, 0, 1), n), (a > lim).astype(np.uint8) * 255])
g = oit(4); f = oit(20, 2); mis = lambda c, e: tuple(int(max(0, min(255, v * e))) for v in c)
# vidro de estufa: 3 x 4 folhas foscas em ferro, uma quebrada (buraco) e outra trocada por tábua
def vid(d):
    w, h = N / 3, N / 4
    for i in range(3):
        for j in range(4):
            e = r.uniform(.72, 1.12); x, y = i * w, j * h
            if (i, j) == (1, 1): d.polygon([(x, y), (x + w * .5, y), (x + w * .28, y + h * .4), (x, y + h * .62)], fill=(96, 128, 128, 255)); d.polygon([(x + w, y + h), (x + w * .45, y + h), (x + w * .72, y + h * .62), (x + w, y + h * .5)], fill=(88, 116, 118, 255)); continue
            if (i, j) == (2, 3): [d.rectangle([x, y + k * h / 3 + 2, x + w, y + (k + 1) * h / 3 - 3], fill=(*mis((92, 70, 48), r.uniform(.8, 1.1)), 255)) for k in range(3)]; continue
            d.rectangle([x, y, x + w, y + h], fill=(*mis((104, 138, 136), e), 255)); d.polygon([(x + w * .1, y + h * .9), (x + w * .55, y + h * .08), (x + w * .75, y + h * .08), (x + w * .3, y + h * .9)], fill=(*mis((150, 182, 176), e), 255))
            if r.random() < .5: a = r.uniform(.2, .8); d.line([(x + w * a, y), (x + w * (a - .1), y + h * .5), (x + w * (a + .2), y + h)], fill=(60, 80, 80, 255), width=5)
    for i in range(4): x = min(max(i * w, 9), N - 9); d.rectangle([x - 9, 0, x + 9, N], fill=(52, 44, 40, 255)); d.rectangle([x - 9, 0, x - 5, N], fill=(96, 78, 66, 255))
    for j in range(5): y = min(max(j * h, 8), N - 8); d.rectangle([0, y - 8, N, y + 8], fill=(46, 40, 38, 255)); d.rectangle([0, y - 8, N, y - 4], fill=(90, 74, 62, 255))
c, a = des(vid); T['vidro'] = rgba(c * (.72 + .55 * g)[..., None] - (.16 * np.clip((oit(5) - .5) * 4, 0, 1))[..., None] * [.9, .5, .9], a)
# roseira morta: hastes de espinho e rosas cobertas de sal
def ros(d):
    P = []
    for k in range(7):
        x, a = N * (.1 + .13 * k) + r.uniform(-20, 20), r.uniform(-.3, .3); y = N; pt = [(x, y)]
        for _ in range(26): a += r.uniform(-.32, .32) - a * .06; x += np.sin(a) * N * .042; y -= np.cos(a) * N * .036; pt.append((x, y)); P.append((x, y)) if r.random() < .5 else None
        d.line(pt, fill=(58, 46, 38, 255), width=13); d.line([(u - 3, v) for u, v in pt], fill=(106, 86, 68, 255), width=4); [d.polygon([(u, v), (u + s * 22, v - 9), (u, v - 9)], fill=(84, 66, 52, 255)) for u, v in pt[2::3] for s in (r.choice([-1, 1]),)]
    for u, v in P:
        t = r.random(); w = r.uniform(12, 24)
        if t < .45: d.polygon([(u, v - w), (u + w * .8, v), (u, v + w), (u - w * .5, v)], fill=(*mis((78, 88, 68), r.uniform(.6, 1.1)), 255))
        elif t < .72: e = r.uniform(.8, 1.1); [d.ellipse([u - q, v - q, u + q, v + q], fill=(*mis(z_, e), 255)) for q, z_ in ((w * 1.15, (120, 128, 132)), (w * .8, (196, 204, 206)), (w * .45, (138, 150, 156)), (w * .2, (214, 220, 220)))]
c, a = des(ros); T['roseira'] = rgba(c * (.8 + .4 * g)[..., None], a, 40, .42)
# desenhos de criança: folhas presas na parede (um rei sem olhos, casa azul, barco, ela na janela)
def fol(d, x, y, w, h, q): d.polygon([(x + 5, y + 7), (x + w + 5, y + 4), (x + w + 3, y + h + 6), (x + 3, y + h + 9)], fill=(30, 24, 20, 255)); d.polygon([(x, y + 3), (x + w, y), (x + w - 3, y + h), (x + 4, y + h + 3)], fill=(*mis((206, 192, 156), q), 255)); d.ellipse([x + w / 2 - 6, y + 4, x + w / 2 + 6, y + 16], fill=(120, 60, 40, 255))
def cri(d):
    az, ve, pr, am = (44, 84, 140, 255), (160, 52, 40, 255), (44, 36, 34, 255), (190, 140, 40, 255); L = lambda p, c, w=9: d.line(p, fill=c, width=w, joint='curve')
    fol(d, 14, 16, 226, 226, 1.); L([(128, 110), (128, 178)], pr); L([(128, 178), (100, 222)], pr); L([(128, 178), (156, 222)], pr); L([(84, 140), (172, 134)], pr); d.ellipse([98, 62, 158, 118], outline=pr, width=8); d.polygon([(96, 64), (100, 34), (114, 54), (128, 28), (142, 54), (156, 34), (160, 64)], fill=am); L([(110, 84), (122, 96)], pr, 7); L([(122, 84), (110, 96)], pr, 7); L([(136, 84), (148, 96)], pr, 7); L([(148, 84), (136, 96)], pr, 7)
    fol(d, 262, 30, 230, 200, .94); d.rectangle([330, 120, 430, 206], outline=pr, width=8); L([(318, 124), (380, 66), (442, 124)], ve, 11); d.rectangle([364, 150, 398, 206], fill=az)
    fol(d, 26, 270, 210, 214, .9); L([(56, 420), (206, 420), (176, 456), (86, 456), (56, 420)], pr); L([(130, 420), (130, 320)], pr); d.polygon([(136, 322), (136, 404), (194, 404)], outline=az, width=8); [L([(44 + k * 44, 470), (58 + k * 44, 462), (72 + k * 44, 470), (86 + k * 44, 462)], az, 6) for k in range(4)]
    fol(d, 260, 256, 232, 236, 1.04); d.rectangle([300, 290, 452, 462], outline=pr, width=9); d.rectangle([304, 294, 448, 458], fill=(214, 176, 74, 255)); d.ellipse([352, 330, 400, 378], outline=pr, width=7); d.polygon([(376, 378), (340, 446), (412, 446)], fill=az); L([(376, 290), (376, 324)], pr, 6); L([(358, 400), (322, 372)], pr, 7)
c, a = des(cri); T['desenhos'] = rgba(c * (.82 + .32 * g)[..., None], a)
# riscos de conta na parede (cinco em cinco)
def ris(d):
    for j in range(5):
        for i in range(4):
            x, y = 30 + i * 122, 26 + j * 98
            if j == 4 and i == 3: continue
            for k in range(4): d.line([(x + k * 20 + r.uniform(-4, 4), y + r.uniform(-5, 5)), (x + k * 20 + r.uniform(-4, 4), y + 66 + r.uniform(-5, 5))], fill=(*mis((214, 206, 186), r.uniform(.7, 1.1)), 255), width=9)
            d.line([(x - 12, y + 54), (x + 76, y + 14)], fill=(196, 186, 166, 255), width=9)
c, a = des(ris); T['riscos'] = rgba(c, a, 16)
# carta de navegação: costa, rosa dos ventos, rota riscada até um ponto onde não há ilha
def nav(d):
    d.rectangle([0, 0, N, N], fill=(176, 156, 112, 255)); [d.line([(0, k * 64), (N, k * 64)], fill=(150, 130, 92, 255), width=3) for k in range(9)]; [d.line([(k * 64, 0), (k * 64, N)], fill=(150, 130, 92, 255), width=3) for k in range(9)]
    q = [(0, 0), (190, 0)]; x = 190
    for k in range(14): x += r.uniform(-34, 26); q.append((x, 18 + k * 36))
    q += [(60, N), (0, N)]; d.polygon(q, fill=(134, 112, 74, 255)); d.line(q[1:-1], fill=(70, 50, 32, 255), width=8); c = (400, 116)
    for k in range(8): a = k * np.pi / 4; R1 = 72 if k % 2 == 0 else 42; d.polygon([(c[0] + np.sin(a) * R1, c[1] - np.cos(a) * R1), (c[0] + np.sin(a + .5) * 15, c[1] - np.cos(a + .5) * 15), c], fill=(84, 40, 30, 255)); d.polygon([(c[0] + np.sin(a) * R1, c[1] - np.cos(a) * R1), (c[0] + np.sin(a - .5) * 15, c[1] - np.cos(a - .5) * 15), c], fill=(140, 96, 60, 255))
    R_ = [(196, 440), (250, 424), (300, 380), (340, 372), (376, 330)]; [d.line([tuple(np.array(a) * (1 - t) + np.array(b) * t), tuple(np.array(a) * (.86 - t) + np.array(b) * (t + .14))], fill=(150, 34, 26, 255), width=8) for a, b in zip(R_, R_[1:]) for t in (0, .25, .5, .75)]
    d.line([(356, 310), (396, 350)], fill=(150, 34, 26, 255), width=12); d.line([(396, 310), (356, 350)], fill=(150, 34, 26, 255), width=12); d.ellipse([330, 284, 422, 376], outline=(150, 34, 26, 255), width=6); [d.arc([260 + 60 * i, 440 + 24 * (i % 2), 300 + 60 * i, 466 + 24 * (i % 2)], 180, 360, fill=(74, 92, 92, 255), width=6) for i in range(4)]
c, a = des(nav); bo = np.minimum.reduce([np.mgrid[0:S, 0:S][0], np.mgrid[0:S, 0:S][1], S - 1 - np.mgrid[0:S, 0:S][0], S - 1 - np.mgrid[0:S, 0:S][1]]) / S; T['cartamar'] = rgba(c * (.72 + .5 * g)[..., None] - (.25 * np.clip(.10 - bo, 0, 1) / .10)[..., None], (bo + .05 * (f - .5) > .008).astype(float))
# estandarte: torre com uma janela acesa sobre três ondas, barra rasgada
def est(d):
    d.rectangle([20, 0, N - 20, N], fill=(38, 58, 84, 255)); d.rectangle([20, 0, 48, N], fill=(150, 116, 54, 255)); d.rectangle([N - 48, 0, N - 20, N], fill=(150, 116, 54, 255)); d.rectangle([20, 0, N - 20, 30], fill=(112, 84, 44, 255)); o = (196, 156, 78, 255)
    d.polygon([(206, 300), (214, 130), (298, 130), (306, 300)], fill=o); [d.rectangle([x, 104, x + 20, 134], fill=o) for x in (208, 246, 284)]; d.rectangle([242, 164, 270, 204], fill=(250, 214, 120, 255)); d.rectangle([242, 164, 270, 204], outline=(70, 48, 26, 255), width=5)
    for j in range(3): d.line([(84 + t * 6, 326 + j * 34 + 11 * np.sin(t * .62 + j)) for t in range(58)], fill=(168, 184, 178, 255), width=11)
c, a = des(est); yy, xx = np.mgrid[0:S, 0:S] / S; T['estandarte'] = rgba(c * (.66 + .6 * g + .16 * np.sin(xx * 25))[..., None], a * (yy < .90 + .16 * (nz(3, 22) - .5) + .05 * np.sin(xx * 31)) * (~((f > .74) & (yy > .5))))
# teia de canto
def tei(d):
    R_ = [np.array([np.cos(a), np.sin(a)]) for a in np.linspace(0, np.pi / 2, 7)]; [d.line([(0, 0), tuple(q * N * r.uniform(.8, 1.))], fill=(178, 182, 180, 255), width=5) for q in R_]
    for k in range(1, 9):
        L_ = N * .105 * k
        for a, b in zip(R_, R_[1:]):
            if r.random() < .12: continue
            m = (a + b) / 2 * L_ * .90; d.line([tuple(a * L_), tuple(m), tuple(b * L_)], fill=(150, 156, 156, 255), width=4)
c, a = des(tei); T['teia'] = rgba(c, a, 12, .3)
# papéis soltos no chão
def pap(d):
    for k in range(9):
        x, y, a, w, h = r.uniform(80, 430), r.uniform(80, 430), r.uniform(0, 6.28), r.uniform(46, 64), r.uniform(62, 86); u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); p = lambda s, t: tuple(np.array([x, y]) + u * w * s + v * h * t); e = r.uniform(.7, 1.05); d.polygon([p(-1, -1), p(1, -1), p(1, 1), p(-1, 1)], fill=(*mis((196, 180, 142), e), 255)); [d.line([p(-.75, t), p(r.uniform(.2, .8), t)], fill=(*mis((84, 66, 50), e), 255), width=6) for t in np.linspace(-.7, .75, 6)]
c, a = des(pap); T['papeis'] = rgba(c, a)
# gavetas de ossos: nichos com crânio ou placa riscada
def gav(d):
    d.rectangle([0, 0, N, N], fill=(92, 84, 68, 255)); w = N / 3
    for i in range(3):
        for j in range(3):
            x, y = i * w, j * w; e = r.uniform(.85, 1.1); d.rectangle([x + 6, y + 6, x + w - 6, y + w - 6], fill=(*mis((124, 114, 92), e), 255)); d.rectangle([x + 18, y + 16, x + w - 18, y + w - 50], fill=(20, 16, 14, 255)); d.rectangle([x + 18, y + 16, x + w - 18, y + 26], fill=(10, 8, 8, 255)); t = r.random(); cx, cy, k = x + w / 2, y + w * .44, w * .20
            if t < .55: q = mis((190, 172, 134), r.uniform(.7, 1.)); d.ellipse([cx - k, cy - k, cx + k, cy + k * .8], fill=(*q, 255)); d.rectangle([cx - k * .55, cy + k * .5, cx + k * .55, cy + k * 1.25], fill=(*mis(q, .9), 255)); [d.ellipse([cx + s * k * .42 - k * .28, cy - k * .08, cx + s * k * .42 + k * .28, cy + k * .5], fill=(16, 12, 10, 255)) for s in (-1, 1)]
            elif t < .78: d.rectangle([x + 18, y + 16, x + w - 18, y + w - 50], fill=(*mis((108, 98, 80), e), 255)); d.line([(x + 40, y + 40), (x + w - 40, y + w - 80)], fill=(60, 52, 42, 255), width=8); d.line([(x + w - 40, y + 40), (x + 40, y + w - 80)], fill=(60, 52, 42, 255), width=8)
            d.rectangle([x + 26, y + w - 42, x + w - 26, y + w - 16], fill=(*mis((150, 122, 66), e), 255)); [d.rectangle([x + 34 + q_ * 14, y + w - 34, x + 42 + q_ * 14, y + w - 24], fill=(70, 50, 28, 255)) for q_ in range(6)]
c, a = des(gav); T['gavetas'] = paleta(np.clip(c * (.7 + .55 * g)[..., None] - (.14 * np.clip((oit(5) - .55) * 5, 0, 1))[..., None] * [1, .4, 1], 0, 1), 40)
a = dict(np.load(OUT + '/tex.npz')); a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(T), 'novas,', len(a), 'camadas')
if len(sys.argv) > 2:
    L_ = []
    for v in T.values(): b = np.full((S, S, 3), (60, 40, 70), np.uint8); m = v[..., 3:] > 0 if v.shape[2] > 3 else np.ones((S, S, 1), bool); L_.append(np.where(m, v[..., :3], b))
    L_ += [np.zeros((S, S, 3), np.uint8)] * (-len(L_) % 5); Image.fromarray(np.concatenate([np.concatenate(L_[i:i + 5], 1) for i in range(0, len(L_), 5)])).resize((S * 15, S * 3 * (len(L_) // 5)), 0).save(sys.argv[2])
