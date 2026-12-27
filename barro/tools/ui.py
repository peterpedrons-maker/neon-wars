#!/usr/bin/env python3
"""Kit de interface do Vazante: ícones (fotos dos próprios objetos do jogo, ver icones.cjs) e molduras de corda, bronze e concha.
uso: ui.py <fotos.json> <pasta de retratos ou -> <pasta barro>   -> estilo/kit/*.png e codigo/icones.js"""
import sys, json, base64, math, os, numpy as np
from PIL import Image, ImageFilter
FOTOS, RET, OUT = sys.argv[1:4]; K = f'{OUT}/estilo/kit'; os.makedirs(K, exist_ok=True)
hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], float)
BR = [hx(c) for c in ('#120b06', '#38240f', '#6a471f', '#9b6f35', '#cda158', '#f3d894')]; CO = [hx(c) for c in ('#1b130b', '#4a3820', '#7d6540', '#b0956a', '#dcc79d')]; FE = [hx(c) for c in ('#04080a', '#0d1618', '#1c2a2c', '#34474a', '#5b7377')]
VE = [hx(c) for c in ('#1c3d38', '#3f7d6c', '#76b59d')]; CR = [hx(c) for c in ('#2a0c0c', '#6d1f1b', '#ad3f30', '#e0725a', '#ffb99a')]; rng = np.random.default_rng(7)
def nova(w, h): return np.zeros((h, w, 4), float)
def poe(im, x, y, c, a=255):
    if 0 <= x < im.shape[1] and 0 <= y < im.shape[0]: im[y, x, :3] = c; im[y, x, 3] = a
def grava(im, n, k=4): i = Image.fromarray(np.clip(im, 0, 255).astype(np.uint8), 'RGBA'); i.resize((i.width * k, i.height * k), Image.NEAREST).quantize(128, method=Image.FASTOCTREE, dither=Image.NONE).save(f'{K}/{n}.png', optimize=True); return i
# ------------------------------------------------------------------ ícones de objeto
F = {k: np.frombuffer(base64.b64decode(v), np.uint8).reshape(320, 320, 4)[::-1].astype(float) for k, v in json.load(open(FOTOS)).items()}
def contorno(a, cor=(7, 9, 10), claro=True): # 1 px escuro em volta
    m = a[..., 3] > 0; v = np.zeros_like(m); v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]; e = v & ~m; a[e, :3] = cor; a[e, 3] = 255; return a
def icone(a, n, con=1.35, lum=1.18, sat=1.25, cor=None, corta=None, gira=0, espelha=0, folga=1, grosso=0):
    a = a.copy()
    if corta: x0, y0, x1, y1 = [int(v * 320) for v in corta]; b = np.zeros_like(a); b[y0:y1, x0:x1] = a[y0:y1, x0:x1]; a = b
    im = Image.fromarray(a.astype(np.uint8), 'RGBA')
    if gira: im = im.rotate(gira, Image.BICUBIC)
    if espelha: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()); t = n - 2 - 2 * (folga - 1); e = t / max(im.size); w, h = [max(3, round(s * e)) for s in im.size]
    p = np.asarray(im, float); al = p[..., 3:] / 255; q = Image.fromarray(np.dstack([p[..., :3] * al, p[..., 3]]).clip(0, 255).astype(np.uint8), 'RGBA').resize((w, h), Image.BOX); q = np.asarray(q, float); A = q[..., 3] / 255; c = q[..., :3] / np.maximum(A, .02)[..., None]; m = A > (.24 if grosso else .40)
    c = c / 255; g = c.mean(-1, keepdims=True); c = g + (c - g) * sat; bl = np.asarray(Image.fromarray((c.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(1)), float) / 255; c = c + (c - bl) * .6
    if cor is not None: c = (c.mean(-1, keepdims=True) * np.array(cor)) * .85 + c * .15
    mm = c[m].mean() if m.any() else .4; c = ((c - mm) * con + max(.40, min(.62, mm * lum))).clip(.03, 1); R = nova(n, n); x, y = (n - w) // 2, (n - h) // 2; pal = Image.fromarray((c * 255).astype(np.uint8)).quantize(14, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB'); R[y:y + h, x:x + w, :3] = np.asarray(pal, float); R[y:y + h, x:x + w, 3] = m * 255; return contorno(R)
# ------------------------------------------------------------------ desenho por contas: f(x,y) em [-1,1] devolve (tom 0..1, máscara), 4x4 amostras
def pinta(n, f, R_, cor=(7, 9, 10)):
    s = (np.arange(n * 4) + .5) / (n * 2) - 1; X, Y = np.meshgrid(s, s); t, m = f(X, Y); t = np.where(m, t, 0).reshape(n, 4, n, 4).sum((1, 3)); q = m.reshape(n, 4, n, 4).sum((1, 3)); v = t / np.maximum(q, 1); out = nova(n, n); i = np.clip((v * len(R_)).astype(int), 0, len(R_) - 1); out[..., :3] = np.array(R_)[i]; out[..., 3] = (q >= 8) * 255; return contorno(out, cor)
def poli(X, Y, P):
    d = np.zeros_like(X, bool); j = len(P) - 1
    for i in range(len(P)):
        (xi, yi), (xj, yj) = P[i], P[j]; d ^= ((yi > Y) != (yj > Y)) & (X < (xj - xi) * (Y - yi) / ((yj - yi) or 1e-9) + xi); j = i
    return d
AZ = [hx(c) for c in ('#0c2b36', '#17566a', '#2b93a4', '#62d3cf', '#c9fff2')]; VD = [hx(c) for c in ('#12301a', '#2a6632', '#5aa648', '#a5da73', '#edffc4')]; FO = [hx(c) for c in ('#3b1208', '#8c2f0f', '#d9691c', '#fbb445', '#fff2b8')]; GE = [hx(c) for c in ('#23384f', '#4c7396', '#8bb4cf', '#cfe6f0', '#ffffff')]; OS = [hx(c) for c in ('#3a3324', '#776a4c', '#b3a47c', '#e3d9b5', '#fffbe6')]
def centelha(X, Y): d = np.hypot(X, Y); a = np.arctan2(Y, X); r = .40 + .52 * np.abs(np.cos(a * 2)) ** 7 + .22 * np.abs(np.sin(a * 2)) ** 9; return np.clip(1.12 - d * 1.15, 0, .99), d < r
def balsamo(X, Y): # mão de folha: gota com cruz clara
    m = np.hypot(X, Y - .28) < .58; m |= poli(X, Y, [(0, -.96), (.52, .02), (-.52, .02)]); t = .62 - .34 * (X * .8 + Y * .5); c = (np.abs(X) < .12) & (np.abs(Y - .26) < .36) | (np.abs(Y - .26) < .12) & (np.abs(X) < .36); return np.where(c, .98, np.clip(t, .05, .78)), m
def ressaca(X, Y): # onda que enrola
    a = np.arctan2(Y + .12, X - .10); d = np.hypot(X - .10, Y + .12); b = (d < .80) & (d > .30 + .16 * (a + 3.14) / 6.28) & ~((X > .12) & (Y > .02)); m = b | (Y > .42 + .10 * np.sin(X * 7)) & (Y < .92) & (np.abs(X) < .95) | poli(X, Y, [(-.95, .55), (-.62, .0), (-.35, .6)]); t = .74 - .5 * (d - .3) + .25 * np.sin(d * 21) * .5; e = (d > .66) & b; return np.where(e & (Y < .2), .97, np.clip(t - .18 * (Y > .5), .08, .9)), m
def lume(X, Y): w = .52 * np.sqrt(np.clip((Y + .98) / 1.35, 0, 1)) * (1.12 - .1 * np.sin(Y * 7)); s = .16 * np.sin(Y * 3.4 + .6) * (Y < .3); m = (np.abs(X - s) < w) & (Y < .38) | (np.hypot(X, Y - .30) < .60); d = np.hypot((X - s * .5) * 1.1, (Y - .42) * .82); return np.clip(1.06 - d * 1.02, 0, .99), m & (Y < .92)
def geada(X, Y): # cristais de sal
    L = [((-.10, .92), (-.34, .30), (-.06, -.96), (.24, .26)), ((-.26, .92), (-.78, .40), (-.80, -.30), (-.30, .40)), ((.12, .92), (.24, .30), (.74, -.52), (.72, .34))]; t = np.zeros_like(X); m = np.zeros_like(X, bool)
    for a, b, c, d in L[1:] + L[:1]:
        for P, v in (((a, b, c), .92), ((a, c, d), .52)): q = poli(X, Y, P); t = np.where(q, v - .22 * (Y + 1) / 2, t); m |= q
    return t, m
def coracao(X, Y): Y = Y * 1.06 + .06; m = (np.hypot(X - .42, Y + .34) < .50) | (np.hypot(X + .42, Y + .34) < .50) | poli(X, Y, [(-.90, -.16), (.90, -.16), (0, .98)]); g = np.abs(np.sin(X * 9 + Y * 3)) < .16; return np.clip(.74 - .42 * (X * .5 + Y * .7) + .3 * (np.hypot(X + .42, Y + .44) < .17) - .2 * (g & (Y > -.1)), .05, .98), m
def gota(X, Y): m = np.hypot(X, Y - .30) < .60; m |= poli(X, Y, [(0, -.98), (.55, .08), (-.55, .08)]); return np.clip(.70 - .45 * (X * .6 + Y * .5) + .35 * (np.hypot(X + .22, Y - .18) < .16), .05, .98), m
def troca(X, Y): d = np.hypot(X, Y); a = np.arctan2(Y, X); m = (np.abs(d - .62) < .17) & (np.abs(np.sin(a)) > .30); m |= poli(X, Y, [(.98, -.34), (.28, -.30), (.68, .22)]) | poli(X, Y, [(-.98, .34), (-.28, .30), (-.68, -.22)]); return np.clip(.75 - .35 * (X + Y) * .6, .1, .98), m
def xis(X, Y): m = (np.abs(X - Y) < .34) | (np.abs(X + Y) < .34); m &= (np.abs(X) < .84) & (np.abs(Y) < .84); return np.clip(.70 - .3 * (X + Y) * .5, .1, .98), m
def concha(X, Y): # leque de vieira
    Y0 = Y - .78; d = np.hypot(X, Y0 * .92); a = np.arctan2(X, -Y0); m = (d < 1.56 + .07 * np.cos(a * 11)) & (np.abs(a) < .98) | (np.abs(X) < .40) & (np.abs(Y - .80) < .16); r = np.cos(a * 11); return np.clip(.60 + .30 * r - .25 * X * .6 + .12 * np.sin(d * 14) - .1 * (d < .3), .05, .98), m
def seta(X, Y): m = poli(X, Y, [(-.9, -.45), (.9, -.45), (0, .75)]); return np.clip(.8 - .4 * Y, .1, .98), m
def luas(X, Y): # moeda: lua crescente em relevo sobre disco de prata
    d = np.hypot(X, Y); m = d < .92; b = d > .74; l = (np.hypot(X, Y) < .58) & (np.hypot(X - .26, Y + .10) > .50); t = np.where(b, .62 - .38 * (X + Y) * .75, np.where(l, .97, .34 - .10 * (X + Y))); return np.clip(t, .02, .99), m
FO2 = [hx(c) for c in ('#2c1608', '#6d3f16', '#b0722a', '#e6ab52', '#ffe2a0')]; RX = [hx(c) for c in ('#1d1530', '#4a3a80', '#7f74c8', '#b9b6f0', '#f4f0ff')]
QUE = [hx(c) for c in ('#5a1408', '#a82c10', '#e2531a', '#ff9a3c', '#ffe09a')]; INT_ = [hx(c) for c in ('#1a2a3a', '#4a6d8c', '#7ba3c0', '#b4d3e4', '#f0fafe')]
def lamento(X, Y): # duas notas ligadas, com a barra caída
    b = (np.abs(X) < .62) & (np.abs(Y + .70 - X * .20) < .17); m = b | (np.abs(X + .54) < .10) & (Y > -.85) & (Y < .60) | (np.abs(X - .54) < .10) & (Y > -.62) & (Y < .74)
    for cx, cy in ((-.68, .58), (.40, .74)): m |= np.hypot((X - cx) * .92 + (Y - cy) * .3, (Y - cy) * 1.35) < .28
    return np.clip(.70 - .28 * (X + Y) * .6 + .2 * b, .1, .98), m
def caes(X, Y): # cabeça de cão de perfil, orelha para trás
    X, Y = X * 1.22, Y * 1.22
    m = poli(X, Y, [(-1.12, -.02), (-.98, -.22), (-.42, -.36), (-.10, -.66), (.30, -.74), (.98, -1.02), (.72, -.42), (.92, .02), (1.02, .98), (.10, .98), (-.02, .52), (-.40, .44), (-.52, .30), (-1.02, .24)]); o = np.hypot(X + .06, Y + .30) < .12; b = (np.abs(Y - .13 + X * .06) < .05) & (X < -.30)
    return np.where(o | b, .03, np.clip(.86 - .34 * (Y + .3) - .16 * X, .12, .98)), m
def silencio(X, Y): # livro aberto com a boca riscada
    c = np.abs(X); m = (c < .92) & (Y > -.62 + .22 * c) & (Y < .66 + .14 * (1 - c)); L = (np.abs(((Y - .10 * c) * 3.4) % 1 - .5) < .16) & (c > .16) & (c < .76) & (np.abs(Y - .04) < .46); r = np.abs(X * .80 + Y) < .13; k = np.abs(X * .80 + Y) < .25
    return np.where(r, .98, np.where(k, .02, np.where(L, .22, .74 - .55 * (c < .09) - .12 * X))), m | r & (c < .98)
def linha(X, Y): # agulha com linha
    u, v = (X - Y) * .7071, (X + Y) * .7071; ag = (np.abs(v) < .10 * np.clip((1.24 - u) * .9, .1, 1)) & (u > -1.0) & (u < 1.24); ol = (np.abs(u + .82) < .11) & (np.abs(v) < .045); w = u + .82; f = (np.abs(v - .42 * np.sin(w * 3.6) - .02) < .075) & (w > -.02) & (w < 1.8)
    return np.where(ag & ~ol, .96 - .4 * (v > 0), .30), (ag & ~ol) | f
def punhado(X, Y): # grãos de sal abrindo em leque
    m = np.zeros(X.shape, bool); t = np.zeros(X.shape)
    for a in (-.62, -.31, 0., .31, .62):
        for k, q in enumerate((.20, .46, .72)): r = .10 + .045 * k; cx, cy = -.72 + q * 1.95 * np.cos(a), q * 1.95 * np.sin(a) * .86; d = np.abs(X - cx) + np.abs(Y - cy); g = d < r * 1.35; t = np.where(g, np.where(X + Y < cx + cy, .98, .48), t); m |= g
    return t, m
def bordada(X, Y): # três balas de canhão lado a lado, cada uma com a cauda de fogo
    m = np.zeros(X.shape, bool); t = np.zeros(X.shape)
    for x0, y0, r_, l in ((.30, -.62, .27, 1.05), (.62, .02, .30, 1.45), (.30, .66, .27, 1.05)):
        u = (x0 + .1 - X) / l; w = r_ * 1.12 * np.sqrt(np.clip(1 - u, 0, 1)); c = (u > 0) & (u < 1) & (np.abs(Y - y0 - .05 * np.sin(u * 7)) < w); t = np.where(c, np.clip(1.05 - u * .8 - np.abs(Y - y0) / (r_ * 1.1) * .35, .2, .98), t); m |= c
        D_ = np.hypot(X - x0, Y - y0); b = D_ < r_; t = np.where(b, np.where(np.hypot(X - x0 - r_ * .3, Y - y0 + r_ * .3) < r_ * .28, .5, .02), t); m |= b
    return t, m
def fiadas(X, Y): # três fiadas de tijolo subindo, a de cima ainda chegando
    m = np.zeros(X.shape, bool); t = np.zeros(X.shape)
    for y0, xs, dx in ((.66, (-.62, 0, .62), 0), (.14, (-.31, .31), 0), (-.52, (0,), .10)):
        for x0 in xs: q = (np.abs(X - x0 - dx) < .275) & (np.abs(Y - y0) < .215); t = np.where(q, np.clip(.62 - .6 * (Y - y0) - .35 * (X - x0), .1, .98), t); m |= q
    for x0 in (-.52, .72): q = (np.abs(X - x0) < .05) & (Y > -.80) & (Y < -.30); t = np.where(q, .98, t); m |= q
    return t, m
def pavio(X, Y): # rastro de chama que corre pelo chão
    m = np.zeros_like(X, bool); t = np.zeros_like(X)
    for cx, b, h in ((-.66, .62, .52), (-.12, .66, .92), (.52, .70, 1.42)): w = .40 * h ** .5; y = (b - Y) / h; q = (y > 0) & (y < 1) & (np.abs(X - cx - .10 * np.sin(y * 5)) < w * np.sqrt(np.clip(1 - y, 0, 1)) * (.55 + 1.1 * y * (1 - y))); t = np.where(q, np.clip(1.0 - np.hypot((X - cx) / w, (y - .22) * 1.2) * .95, .12, .98), t); m |= q
    g = (np.abs(Y - .76) < .10) & (np.abs(X) < .94); return np.where(g & ~m, .10, t), m | g
# tipos de dano: meia-lua do corte, ponta de lança, cabeça de martelo
def t_corte(X, Y): X, Y = X + .14, Y + .14; a = np.hypot(X, Y); b = np.hypot(X + .38, Y + .38); m = (a < 1.02) & (b > 1.04); return np.clip(.10 + 1.05 * (b - 1.04) * 1.6 + .20 * (X - Y), .08, .98), m
def t_ponta(X, Y): u, v = (X - Y) * .7071, (X + Y) * .7071; m = poli(u, v, [(1.18, 0), (.28, .46), (.02, 0), (.28, -.46)]) | (np.abs(v) < .13) & (u > -1.12) & (u < .2); return np.clip(np.where(v < 0, .86, .48) - .25 * (u < .02), .08, .98), m
def t_peso(X, Y): X, Y = X / .86 + .04, Y / .86 - .04; u, v = (X - Y) * .7071, (X + Y) * .7071; h = (np.abs(u - .46) < .37) & (np.abs(v) < .76); m = h | (np.abs(v) < .14) & (u > -1.16) & (u < .5); return np.clip(np.where(h, .72 - .42 * v - .25 * (np.abs(np.abs(v) - .50) < .07), .42 - .5 * v), .08, .98), m
# fraqueza (escudo rachado ao meio) e resistência (escudo inteiro): entram no lugar das palavras
def _broquel(X, Y): q = np.abs(X) < .80 - .10 * (Y < -.62); return q & (Y > -.84) & ((Y < .05) | ((X / .80) ** 2 + ((Y - .05) / .86) ** 2 < 1))
def resiste(X, Y): m = _broquel(X, Y); d = _broquel(X * 1.32, Y * 1.30 + .02); cr = d & ((np.abs(X) < .11) | (np.abs(Y + .12) < .11)); return np.clip(np.where(d, .60 - .24 * X - .12 * Y + .30 * cr, .90 - .16 * X - .2 * Y), .06, .99), m
def fraco(X, Y): z = .20 * (np.abs(((Y + 1.0) * 1.9) % 2 - 1) * 2 - 1); e = X < z; A, B = X + .17, Y - .05; C, D = X - .17, Y + .07; a = _broquel(A, B) & (A < z - .02); b = _broquel(C, D) & (C > z + .02); m = a | b; U, V = np.where(a, A, C), np.where(a, B, D); d = _broquel(U * 1.32, V * 1.30 + .02); return np.clip(np.where(d, .50 - .30 * U - .16 * V, .84 - .16 * U - .2 * V), .08, .99), m
# males: gota de sangue com corte, olho fechado, junta coberta de cristal, gota de veneno com caveirinha
def m_san(X, Y): t, m = gota(X, Y); c = np.abs(X + Y * .62 - .10) < .085; return np.where(c & (np.abs(X) < .5), .97, t * .9), m
def m_ceg(X, Y): z = .46 * np.sqrt(np.clip(1 - (X / .95) ** 2, 0, 1)); m = np.abs(Y) < z; i = np.hypot(X, Y * 1.05) < .33; r = (np.abs(X - Y * .95) < .13) & (np.hypot(X, Y) < 1.08); k = (np.abs(X - Y * .95) < .24) & (np.hypot(X, Y) < 1.0) & ~r; return np.where(r, .97, np.where(i, .22, .70 - .25 * Y)), (m & ~k) | r
def m_sal(X, Y): t, m = geada(X, Y * 1.25 + .25); b = (np.abs(Y - .70) < .15) & (np.abs(X) < .92); return np.where(b, .30 + .2 * (np.sin(X * 14) > 0), t), m | b
def m_ven(X, Y): t, m = gota(X, Y); o = (np.hypot(np.abs(X) - .20, Y - .20) < .13) | (np.abs(X) < .22) & (np.abs(Y - .56) < .05); return np.where(o, .04, t), m
def jorro(X, Y): # três colunas de água fervendo, cada uma mais alta
    m = np.zeros(X.shape, bool); t = np.zeros(X.shape)
    for cx, h in ((-.62, .55), (0., 1.05), (.62, 1.55)):
        top = .86 - h; w = .15 + .06 * (np.sin(Y * 9 + cx * 4) > 0); g = (np.abs(X - cx) < w) & (Y < .86) & (Y > top); c = (X - cx) ** 2 + (Y - top) ** 2 < .24 ** 2; k = g | c; t = np.where(k, np.where((X < cx - .02) | c & (Y < top), .98, .52), t); m |= k
    return t, m
DES = dict(m_san=(m_san, CR), m_ceg=(m_ceg, RX), m_sal=(m_sal, GE), m_ven=(m_ven, VD), luas=(luas, GE), centelha=(centelha, AZ), balsamo=(balsamo, VD), ressaca=(ressaca, AZ), lume=(lume, FO), geada=(geada, GE), lamento=(lamento, RX), caes=(caes, FO2), silencio=(silencio, AZ), linha=(linha, QUE), pavio=(pavio, FO), bordada=(bordada, FO), punhado=(punhado, GE), jorro=(jorro, AZ), tresfiadas=(fiadas, QUE), vida=(coracao, CR), magia=(gota, AZ), trocar=(troca, OS), fechar=(xis, OS), concha=(concha, OS), seta=(seta, OS), t_corte=(t_corte, GE), t_ponta=(t_ponta, OS), t_peso=(t_peso, FO2), fraco=(fraco, QUE), resiste=(resiste, INT_))
# ------------------------------------------------------------------ folha de ícones
OP = dict(alga=dict(cor=(1.75, .62, .55), lum=1.4), algarainha=dict(lum=1.3), camisa=dict(con=1.5), chapeu=dict(lum=1.6, cor=(1.25, 1.02, .75)), luvas=dict(corta=(0, .28, .62, 1), lum=1.4), manoplas=dict(corta=(0, 0, .74, 1), lum=1.35), mao=dict(corta=(.30, .36, .70, 1), gira=180, lum=1.45, con=1.5), couro=dict(lum=1.3), botas=dict(lum=1.35), bolsa=dict(lum=1.3), contas=dict(lum=1.35), punhal=dict(grosso=1, lum=1.7, con=1.05), croque=dict(grosso=1, lum=1.6, con=1.1), arpao=dict(grosso=1, lum=1.6, con=1.1), tridente=dict(grosso=1, lum=1.6, con=1.1), espada=dict(grosso=1, lum=1.8, con=1.05), sal=dict(cor=(.92, 1.30, 1.42), lum=1.6, con=1.1), sabre=dict(grosso=1, lum=1.7, con=1.05), machadinha=dict(lum=1.4), vazante=dict(lum=1.4), casca=dict(lum=1.4), figa=dict(lum=2.0), escama=dict(lum=1.3), pena=dict(gira=-35, grosso=1, cor=(1.15, 1.12, 1.05)))
for k in ('florete', 'agulha', 'lanca', 'espguarda', 'espadao', 'montante', 'estilete', 'ancora', 'faca', 'amarras', 'presa', 'montvelho', 'remo', 'arcocaca', 'arcobarb', 'arcocost', 'arcosebe', 'flecha', 'lancaj', 'espmonta'): OP[k] = dict(grosso=1, lum=1.6, con=1.1)
for k in ('algoz', 'dobre', 'badalo', 'cutelo'): OP[k] = dict(lum=1.4)
for k in ('elmocoral', 'peitocoral', 'maocoral', 'pecoral'): OP[k] = dict(cor=(1.55, .80, .68), lum=1.3)
OP['braceiras'] = OP['luvas'] | dict(corta=(0, 0, .74, 1)); OP['maocoral']['corta'] = (0, 0, .74, 1); OP['capuz'] = dict(lum=1.2)
for k in ('buzio', 'dente', 'lagrima', 'medalha', 'figa', 'nogemeo', 'olhofig'): OP.setdefault(k, {}).update(corta=(.2, .44, .8, 1), grosso=1)
for k in ('lagrima', 'medalha', 'buzio', 'dente'): OP[k].update(lum=1.7, con=1.1)
for k in ('nogemeo', 'olhofig', 'sabrealm', 'dentecoisa', 'prumo', 'espeto', 'colher', 'oratorio'): OP.setdefault(k, {})['lum'] = 1.5
for k in ('picareta', 'picagrande', 'chavesal', 'gotaluz', 'gaiola', 'capvela', 'veusal', 'cordao', 'maosanta', 'aneltendao', 'estiva'): OP[k] = dict(lum=1.4)
for k in ('pena',): OP[k]['lum'] = 1.9
F.pop('luas', None); ARMAS = 'punhal machadinha croque malho castical sabre maca espada arpao vazante tridente faca presa estilete cutelo espguarda florete agulha algoz dobre badalo ancora lanca espadao montante remo marrao malhao montvelho arcocaca arcobarb arcocost arcosebe leque alabarda tesoura sabrecap marreta cetro pluma frigideira lancamare picareta picagrande amarras maosanta'.split(); ids = list(F) + list(DES); C = 10; n = 32; q = 34; L = nova(C * q, math.ceil(len(ids) / C) * q)
for i, k in enumerate(ids): L[i // C * q + 1:i // C * q + 1 + n, i % C * q + 1:i % C * q + 1 + n] = icone(F[k], n, **OP.get(k, {})) if k in F else pinta(n, *DES[k])
grava(L, 'icones', 1); arm = [k for k in F if k in ARMAS]; M = nova(len(arm) * 50, 50)
for i, k in enumerate(arm): M[1:49, i * 50 + 1:i * 50 + 49] = icone(F[k], 48, **OP.get(k, {}))
grava(M, 'armas', 1); open(f'{OUT}/codigo/icones.js', 'w').write(f"""// Gerado por tools/ui.py: lugar de cada ícone na folha estilo/kit/icones.png
const L = {json.dumps(ids)}, A = {json.dumps(arm)};
export const acha = id => {{ const i = L.indexOf(id); return i < 0 ? id?.startsWith('c_') ? L.indexOf('c_guarda') : id === 'nada' ? L.indexOf('mao') : L.indexOf('bolsa') : i; }};
export const poe = (e, id) => {{ const i = acha(id); e.classList.add('ic'); e.style.setProperty('--x', i % {C}); e.style.setProperty('--y', i / {C} | 0); return e; }};
export const icone = (id, c = '') => poe(Object.assign(document.createElement('i'), {{ className: c }}), id); export const html = (id, c = '') => {{ const i = acha(id); return `<i class="ic ${{c}}" style="--x:${{i % {C}}};--y:${{i / {C} | 0}}"></i>`; }};
export const LINHAS = {math.ceil(len(ids) / C)}, ARMAS = {len(arm)};
export const poeArma = (e, id) => e.style.setProperty('--x', Math.max(0, A.indexOf(id)));
""")
# ------------------------------------------------------------------ molduras
def corda(im, x0, y0, w, h, deitada): # corda torcida de 5 px
    for y in range(h):
        for x in range(w):
            u, v = (x, y) if deitada else (y, x); f = (u + v * 1) % 8; bord = v in (0, (h if deitada else w) - 1); t = [1, 3, 4, 4, 3, 3, 2, 1][f]; t = max(0, t - (1 if v >= 3 else 0)); poe(im, x0 + x, y0 + y, CO[0] if f == 0 else CO[max(1, t - 1)] if bord else CO[t])
def vieira(im, cx, cy, r, gira, R_=BR): # concha de bronze no canto
    n = 2 * r + 1; s = np.arange(n) - r
    for j in range(n):
        for i in range(n):
            x, y = s[i], s[j]; d = math.hypot(x, y)
            if d > r + .35: continue
            if d > r - .7: poe(im, cx + x, cy + y, BR[0]); continue
            a = math.atan2(y, x) - gira; px, py = x - math.cos(gira) * -r * .75, y - math.sin(gira) * -r * .75; b = math.atan2(py, px) - gira; b = (b + math.pi) % (2 * math.pi) - math.pi; t = .55 + .34 * math.cos(b * 9) - .035 * (x + y); c = R_[min(5, max(1, int(t * 6)))]
            if rng.random() < .10: c = VE[1]
            poe(im, cx + x, cy + y, c)
def janela(n=64, cor=(4, 8, 10), al=247, conchas=True): # corda em volta, bronze fino por dentro, conchas nos cantos
    im = nova(n, n); im[3:n - 3, 3:n - 3, :3] = cor; im[3:n - 3, 3:n - 3, 3] = al
    for k in range(3, n - 3):
        for q in (2, n - 3): poe(im, k, q, FE[0]); poe(im, q, k, FE[0])
    corda(im, 2, 2, n - 4, 5, True); corda(im, 2, n - 7, n - 4, 5, True); corda(im, 2, 6, 5, n - 12, False); corda(im, n - 7, 6, 5, n - 12, False)
    for k in range(1, n - 1):
        for q in (1, n - 2): poe(im, k, q, FE[0]); poe(im, q, k, FE[0])
    for k in range(7, n - 7):
        for q, c in ((7, BR[0]), (8, BR[3]), (9, BR[1])): poe(im, k, q, c); poe(im, q, k, c); poe(im, k, n - 1 - q, BR[4] if q == 8 else c); poe(im, n - 1 - q, k, BR[2] if q == 8 else c)
    if conchas:
        for x, y, g in ((8, 8, math.pi * .25), (n - 9, 8, math.pi * .75), (8, n - 9, -math.pi * .25), (n - 9, n - 9, -math.pi * .75)): vieira(im, x, y, 7, g + math.pi)
    return im
grava(janela(), 'janela')
def chapa(n, h, tons, rebite=None, fundo=None, al=255): # placa: contorno, luz em cima, sombra embaixo
    im = nova(n, h); a, b, c, d = tons
    for y in range(h):
        for x in range(n):
            e = min(x, y, n - 1 - x, h - 1 - y); q = (x in (0, n - 1)) and (y in (0, h - 1))
            if q: continue
            t = a if e == 0 else (d if y == 1 or x == 1 and y < h - 2 else b if y == h - 2 or x == n - 2 else c) if e == 1 else (fundo if fundo is not None else c); poe(im, x, y, t, 255 if e < 2 else al)
    if rebite is not None:
        for x in (3, n - 4):
            for y in (3, h - 4): poe(im, x, y, rebite); poe(im, x, y + 1, a)
    return im
b = chapa(24, 24, (BR[0], BR[2], BR[4], BR[5]), None, BR[4] * .97)
for x in range(2, 22):
    poe(b, x, 21, BR[3]); poe(b, x, 20, BR[3] * .55 + BR[4] * .45)
for x, y in ((3, 3), (20, 3), (3, 19), (20, 19)): poe(b, x, y, BR[1]); poe(b, x, y + 1, BR[5])
grava(b, 'placa'); grava(chapa(24, 24, (BR[0], BR[3], BR[3], BR[1]), None, BR[3]), 'placa_a')
e = chapa(24, 24, (FE[0], BR[1], BR[2], BR[3]), None, hx('#0c1517'), 250); grava(e, 'ferro'); grava(chapa(24, 24, (BR[0], BR[3], BR[4], BR[5]), None, hx('#3a2a12'), 252), 'ferro_s')
c = chapa(24, 24, (FE[0], FE[3], FE[1], FE[0]), None, hx('#081012'), 252); grava(c, 'casa'); c = chapa(24, 24, (BR[0], BR[4], BR[5], BR[5]), None, hx('#33250f'), 255); grava(c, 'casa_s')
ba = nova(24, 11); # barra: tubo de vidro com ponteiras de bronze
for y in range(11):
    for x in range(24):
        p = x < 4 or x > 19
        if p: t = BR[0] if x in (0, 23) or y in (0, 10) else [BR[5], BR[4], BR[4], BR[3], BR[3], BR[2], BR[2], BR[1], BR[1]][y - 1] if x in (1, 2, 21, 22) else BR[0]; (y in (0, 10) and x in (0, 23)) or poe(ba, x, y, t)
        elif y in (1, 9): poe(ba, x, y, BR[0])
        elif y in (2, 8): poe(ba, x, y, FE[3] if y == 2 else FE[2])
        else: poe(ba, x, y, FE[0], 215)
grava(ba, 'barra')
def aro(n, g, R_, dentro=(5, 11, 13), al=168, reb=8, vao=0): # botão redondo: anel de metal com rebites
    im = nova(n, n); c = (n - 1) / 2; r = n / 2
    for y in range(n):
        for x in range(n):
            d = math.hypot(x - c, y - c); a = math.atan2(y - c, x - c)
            if d > r - .1: continue
            if d > r - 1.1 or r - g - 1.1 < d <= r - g - .1: poe(im, x, y, BR[0]); continue
            if d > r - g: k = (r - 1 - d) / max(1, g - 1); l = math.cos(a + 2.2); t = .52 + .40 * l * (1 if k < .55 else -1); t += .10 * rng.normal(0, .5); poe(im, x, y, R_[min(len(R_) - 1, max(1, int(t * len(R_))))]); continue
            if vao and d > r - g - 1 - vao: poe(im, x, y, FE[0], 225); continue
            poe(im, x, y, np.array(dentro) + 13 * max(0, 1 - math.hypot(x - c + n * .16, y - c + n * .2) / (n * .42)), al)
    for i in range(reb): a = (i + .5) * 2 * math.pi / reb; q = r - .6 - g / 2; x, y = round(c + math.cos(a) * q), round(c + math.sin(a) * q); poe(im, x, y, R_[-1]); poe(im, x + 1, y + 1, BR[0])
    return im
grava(aro(44, 5, BR), 'aro'); grava(aro(68, 6, BR, reb=12, vao=4), 'aro_g'); grava(aro(32, 4, BR, reb=0), 'aro_p'); CV = [hx(c) for c in ('#0c201d', '#1d4a44', '#2f7568', '#57ab96', '#9fe6cd', '#e2fff2')]; grava(aro(44, 5, CV, dentro=(12, 44, 41), al=205), 'aro_v')
# rosa dos ventos: prato e agulha
im = aro(32, 4, BR, dentro=(10, 16, 18), al=225, reb=0)
for a, c in ((0, OS[3]), (1, OS[1]), (2, OS[1]), (3, OS[1])): w = a * math.pi / 2 - math.pi / 2; poe(im, round(15.5 + math.cos(w) * 10), round(15.5 + math.sin(w) * 10), c); poe(im, round(15.5 + math.cos(w) * 9), round(15.5 + math.sin(w) * 9), c)
grava(im, 'bussola'); ag = lambda X, Y: (np.where(Y < 0, np.where(X < 0, .95, .62), np.where(X < 0, .3, .12)), np.abs(X) < .22 * (1 - np.abs(Y) / .66)); A = pinta(32, ag, [OS[1], OS[2], CR[2], CR[3]]); grava(A, 'agulha')
f = nova(48, 5) # filete com concha para separar
for x in range(48): poe(f, x, 2, BR[3] if x % 8 else BR[5]); poe(f, x, 3, BR[0])
grava(f, 'filete')
if RET != '-':
    N = sorted(p for p in os.listdir(RET) if p.endswith('.png')); 
    for p in N: i = Image.open(f'{RET}/{p}').convert('RGB'); v = np.asarray(i, float) / 255; v = v * [.80, 1.0, 1.22]; g = v.mean(-1, keepdims=True); v = g + (v - g) * .62; v = np.clip((v - .30) * 1.12 + .36, 0, 1) * [1.04, 1, .93]; i = Image.fromarray((v * 255).clip(0, 255).astype(np.uint8)); q = min(i.size); i = i.crop(((i.width - q) // 2, (i.height - q) // 2, (i.width + q) // 2, (i.height + q) // 2)).resize((56, 56), Image.LANCZOS).quantize(28, dither=Image.NONE).convert('RGB').resize((224, 224), Image.NEAREST); i.quantize(32).save(f'{K}/cara_{p[:-4]}.png', optimize=True)
