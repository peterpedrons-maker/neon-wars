#!/usr/bin/env python3
"""Assa os ceus HDRI (Poly Haven, CC0) em webp de 8 bits com faixa alta: guarda c/(1+c) em sRGB, sem o disco do sol (o jogo desenha o dele).
uso: ceus.py <pasta de trabalho> <saida>   -> ceu_<nome>.webp + ceus.json (posicao e cor do sol, cor do horizonte por azimute)"""
import sys, os, json, subprocess, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from concurrent.futures import ProcessPoolExecutor
D, O = sys.argv[1], sys.argv[2]
L = dict(claro='kloofendal_48d_partly_cloudy_puresky', tarde='table_mountain_1_puresky', por='kloppenheim_06_puresky', nublado='kloppenheim_07_puresky', chuva='overcast_soil_puresky', neblina='kloofendal_28d_misty_puresky', deserto='evening_road_01_puresky')
def cu(u): return subprocess.run(['curl', '-s', '-m', '100', u], capture_output=True).stdout
def baixa(k, res='4k'):
    p = f'{D}/{k}_{res}.hdr'
    if not os.path.exists(p) or os.path.getsize(p) < 1000:
        j = json.loads(cu('https://api.polyhaven.com/files/' + k)); open(p, 'wb').write(cu(j['hdri'][res]['hdr']['url']))
    return p
def le(p):
    b = open(p, 'rb').read(); i = b.index(b'\n\n') + 2; e = b.index(b'\n', i); s = b[i:e].split(); h, w = int(s[1]), int(s[3]); a = np.frombuffer(b, np.uint8, offset=e + 1); o = 0; out = np.empty((h, 4, w), np.uint8)
    for y in range(h):
        o += 4
        for c in range(4):
            x = 0; r = out[y, c]
            while x < w:
                n = int(a[o]); o += 1
                if n > 128: r[x:x + n - 128] = a[o]; o += 1; x += n - 128
                else: r[x:x + n] = a[o:o + n]; o += n; x += n
    m = out.astype(np.float32); return np.where(m[:, 3:4] > 0, m[:, :3] * np.exp2(m[:, 3:4] - 136), 0).transpose(0, 2, 1)
def um(a):
    n, k = a; im = le(baixa(k)); h, w = im.shape[:2]; lum = im @ np.array([.2126, .7152, .0722], np.float32); el = np.pi * (.5 - (np.arange(h) + .5) / h); peso = np.cos(el)[:, None]; cima = (el > 0)[:, None]
    q = np.unravel_index(ndi.gaussian_filter(np.minimum(lum, 400), 2, mode=('nearest', 'wrap')).argmax(), lum.shape); az = (np.arange(w) + .5) / w * 2 * np.pi; ds = np.sin(el)[:, None] * np.sin(el[q[0]]) + np.cos(el)[:, None] * np.cos(el[q[0]]) * np.cos(az[None] - az[q[1]]); sol = ds > np.cos(np.radians(1.6))
    med = (np.minimum(lum, 20) * peso * cima * ~sol).sum() / (np.broadcast_to(peso * cima, lum.shape) * ~sol).sum(); im = im / med; lum = lum / med          # media do ceu = 1
    ex = im * sol[..., None]; irr = (ex * peso[..., None]).sum((0, 1)) * (np.pi / h) * (2 * np.pi / w)     # irradiancia do sol relativa ao ceu
    anel = im[(ds > np.cos(np.radians(4))) & ~sol].mean(0); im[sol] = np.minimum(im[sol], anel * 1.6); im = np.minimum(im, 24)
    up = im[:int(round(h * .515))]; e = np.clip(up / (1 + up), 0, 1); e = np.where(e < .0031308, e * 12.92, 1.055 * e ** (1 / 2.4) - .055); rng = np.random.default_rng(1); e8 = np.clip(e * 255 + rng.random(e.shape) - .5, 0, 255).round().astype(np.uint8)
    Image.fromarray(e8).save(f'{O}/ceu_{n}.webp', quality=88, method=5)
    f = (el > np.radians(.5)) & (el < np.radians(7)); hor = im[f].mean(0); hor = ndi.gaussian_filter1d(hor, w / 40, axis=0, mode='wrap'); hz = [[round(float(v), 4) for v in hor[int((i + .5) / 16 * w)]] for i in range(16)]
    return n, dict(u=round(float((q[1] + .5) / w), 4), el=round(float(np.degrees(el[q[0]])), 1), irr=[round(float(v), 3) for v in irr], hor=hz, zen=[round(float(v), 3) for v in im[:h // 6].mean((0, 1))])
if __name__ == '__main__':
    with ProcessPoolExecutor(3) as ex: R = dict(ex.map(um, L.items()))
    json.dump(R, open(O + '/ceus.json', 'w'), separators=(',', ':'))
    for k, v in R.items(): print(k, v['u'], v['el'], v['irr'], 'zen', v['zen'], 'hor', v['hor'][0], v['hor'][8], os.path.getsize(f'{O}/ceu_{k}.webp') // 1024, 'KB')
