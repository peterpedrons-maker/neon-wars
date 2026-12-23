#!/usr/bin/env python3
"""Camadas com recorte e desenhos feitos por código: grade, porta, alga, corrente, rede, chama, mapa de céu. uso: cartas.py <modelos> <int>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from malha import *
MD, OUT = sys.argv[1:3]; T = {}; r = np.random.default_rng(7)
def rgba(c, a, n=40): return np.dstack([paleta(c, n), (np.clip(a, 0, 1) > .5).astype(np.uint8) * 255])
P = gltf(MD + '/large_iron_gate'); I, q = cartao(P, 128, 128); print('grade', q); I[..., :3] = nivel(I[..., :3], 1.3, .9, (.95, .9, .85)) * 1.25; T['grade'] = rgba(I[..., :3], I[..., 3] * 1.5)
P = gltf(MD + '/large_castle_door', so=('left', 'right')); I, q = cartao(P, 128, 128); print('porta', q); from scipy.ndimage import distance_transform_edt as edt
k = edt(I[..., 3] < .3, return_distances=False, return_indices=True); c = I[..., :3][k[0], k[1]]; T['porta'] = paleta(nivel(c, 1.35, .7, (.9, 1, 1)) * 1.35, 48)
S = 4; N = 128 * S
def desenho(f): im = Image.new('RGBA', (N, N), (0, 0, 0, 0)); f(ImageDraw.Draw(im)); a = np.asarray(im.resize((128, 128), Image.BOX), np.float32) / 255; return a[..., :3] / np.maximum(a[..., 3:], .01), a[..., 3]
def alga(d):
    for i in range(9):
        x = N * (.08 + .105 * i) + r.uniform(-20, 20); L = N * r.uniform(.55, 1.); f = r.uniform(0, 6); w0 = r.uniform(11, 19); c = np.array([58, 74, 40]) * r.uniform(.6, 1.25); 
        for t in np.linspace(0, 1, 90): xx = x + np.sin(t * 7 + f) * 16 * (.3 + t); w = w0 * (1 - t * .75) * (1 + .5 * np.sin(t * 60 + f)); yy = t * L; q = c * (1.15 - .5 * t); d.ellipse([xx - w, yy - 5, xx + w, yy + 9], fill=(*np.clip(q, 0, 255).astype(int), 255)); d.line([xx, yy - 6, xx, yy + 8], fill=(*np.clip(q * 1.5, 0, 255).astype(int), 255), width=3)
T['alga'] = rgba(*desenho(alga))
def corrente(d):
    for x in (.25, .75):
        for i in range(8):
            y = N * i / 8; X = N * x
            if i % 2: d.rectangle([X - 7, y - 14, X + 7, y + N / 8 + 14], fill=(112, 84, 66, 255)); d.rectangle([X - 7, y - 14, X - 2, y + N / 8 + 14], fill=(160, 128, 104, 255))
            else: d.rounded_rectangle([X - 32, y - 14, X + 32, y + N / 8 + 14], 30, outline=(96, 70, 56, 255), width=15); d.arc([X - 32, y - 14, X + 32, y + 50], 180, 300, fill=(170, 138, 112, 255), width=8)
T['corrente'] = rgba(*desenho(corrente))
def rede(d):
    for i in range(-10, 22):
        a = [(N * i / 11 + t * N * .9 + np.sin(t * 9 + i) * 9, t * N) for t in np.linspace(0, 1, 30)]; d.line(a, fill=(128, 112, 84, 255), width=8); a = [(N - x, y) for x, y in a]; d.line(a, fill=(104, 92, 70, 255), width=8)
T['rede'] = rgba(*desenho(rede))
def janela(d): d.rectangle([0, 0, N, N], fill=(26, 28, 34, 255))
# pano de vela rasgado
z = np.asarray(Image.fromarray((r.random((9, 9)) * 255).astype(np.uint8)).resize((128, 128), Image.BICUBIC), np.float32) / 255; z2 = np.asarray(Image.fromarray((r.random((40, 40)) * 255).astype(np.uint8)).resize((128, 128), Image.BICUBIC), np.float32) / 255; x, y = np.meshgrid(np.linspace(0, 1, 128), np.linspace(0, 1, 128)); c = np.array([.52, .50, .44])[None, None] * (1.05 - .35 * z - .14 * z2 - .3 * (np.abs((x * 5) % 1 - .5) < .03))[..., None]; b = np.minimum(np.minimum(x, 1 - x), 1.2 - y) + (z - .5) * .16 + (z2 - .5) * .10; T['pano'] = rgba(c, (b > .03) & ~((z2 > .80) & (z > .6)))
# selo gravado (porta do guardião, altar): concha em espiral
yy, xx = np.mgrid[0:256, 0:256] / 255. * 2 - 1; R_ = np.hypot(xx, yy); an = np.arctan2(yy, xx); esp = np.abs(((np.log(R_ + 1e-3) * 1.9 - an / (2 * np.pi)) % 1) - .5); lin = (esp < .13) & (R_ < .74) & (R_ > .07) | (np.abs(R_ - .84) < .03) | ((np.abs((an * 12 / np.pi) % 1 - .5) < .12) & (R_ > .87) & (R_ < .97)); h = np.asarray(Image.fromarray((lin * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255; g = np.roll(h, 2, 0) - np.roll(h, -2, 0) + (np.roll(h, 2, 1) - np.roll(h, -2, 1)) * .6
a = dict(np.load(OUT + '/tex.npz')); base = np.asarray(Image.fromarray(a['bronze']).resize((256, 256), Image.BICUBIC), np.float32) / 255; bz = base.mean(-1, keepdims=True) * np.array([.62, .92, .86]) * 1.05; T['selo'] = paleta(np.asarray(Image.fromarray((np.clip(bz * (1 - h[..., None] * .6) - g[..., None] * .7, 0, 1) * 255).astype(np.uint8)).resize((128, 128), Image.LANCZOS), np.float32) / 255, 48)
a['bronze'] = paleta(nivel(a['bronze'].astype(np.float32) / 255, 1.3, .35, (.88, 1, .95)), 40); a['ferrugem'] = paleta(nivel(a['ferrugem'].astype(np.float32) / 255, 1., .7, (.95, .95, 1)), 44)
a.update(T); np.savez(OUT + '/tex.npz', **a); print(len(a), 'camadas')
