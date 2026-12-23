#!/usr/bin/env python3
"""Monta os atlas 4x4 de chao (512px cada): cor, normal(xy)+rugosidade, altura. uso: texturas.py <scratch> <saida>"""
import sys, numpy as np
from PIL import Image, ImageFilter
S, O = sys.argv[1], sys.argv[2]; T = 512
ph = lambda k: tuple(f'{S}/gt/{k}_{c}.jpg' for c in 'dnrh'); cg = lambda k: tuple(f'{S}/acg/{k}/{k}_1K-JPG_{c}.jpg' for c in ('Color', 'NormalGL', 'Roughness', 'Displacement'))
# (fonte, ganho de cor RGB, saturacao, brilho-alvo medio)
L = [(cg('Grass004'), (1, 1, .9), .95, 88), (ph('forest_leaves_03'), (1.02, 1, .95), .9, 62), (ph('forest_ground_04'), (1.05, 1, .92), .95, 78), (ph('rocky_trail'), (1.1, .97, .8), 1.1, 102),
     (ph('red_laterite_soil_stones'), (1.25, .92, .75), 1.15, 96), (ph('brown_mud_03'), (1.12, .98, .82), 1.15, 62), (ph('rock_face_03'), (1.03, 1, .95), .45, 100), (ph('cliff_side'), (1.05, .95, .9), .95, 128),
     (ph('aerial_grass_rock'), (1.1, .92, 1.1), .62, 92), (ph('snow_02'), (1.0, 1.02, 1.06), .6, 214), (ph('sandstone_cracks'), (1.02, .96, .9), .9, 165), (ph('asphalt_02'), (1.03, 1, .98), .6, 84),
     (ph('cobblestone_floor_08'), (1.02, 1, .97), .8, 108), (ph('rocks_ground_02'), (1, 1, 1), .75, 104), (ph('concrete_floor_02'), (1.04, 1, .95), .7, 104), (ph('mossy_rock'), (1, 1, .97), .9, 92)]
op = lambda p, m: Image.open(p).convert(m).resize((T, T), Image.LANCZOS)
C = Image.new('RGB', (4 * T, 4 * T)); N = C.copy(); H = Image.new('L', (4 * T, 4 * T)); med = []
for i, (f, g, sat, alvo) in enumerate(L):
    xy = (i % 4 * T, i // 4 * T); a = np.asarray(op(f[0], 'RGB')).astype(np.float32)
    lo = np.asarray(Image.fromarray(a.astype(np.uint8)).resize((4, 4), Image.BOX).resize((T, T), Image.BICUBIC)).astype(np.float32); a = a - (lo - a.mean((0, 1))) * .7   # tira manchas grandes (menos repeticao)
    gy = a.mean(2, keepdims=True); a = (gy + (a - gy) * sat) * np.array(g); a *= alvo / a.mean(); m_ = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(22))).astype(np.float32); f_ = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32); a = m_ + (a - m_) * 1.22 + (a - f_) * .45; a = np.clip(a, 0, 255).astype(np.uint8); C.paste(Image.fromarray(a), xy); med.append([int(v) for v in a.mean((0, 1))])
    n = np.asarray(op(f[1], 'RGB')).copy(); n[..., 2] = np.asarray(op(f[2], 'L')); N.paste(Image.fromarray(n), xy)
    h = np.asarray(op(f[3], 'L')).astype(np.float32); p, q = np.percentile(h, [1, 99]); H.paste(Image.fromarray(np.clip((h - p) / (q - p + 1) * 255, 0, 255).astype(np.uint8)), xy)
C.save(O + '/chao.webp', quality=84, method=5); N.save(O + '/chao_n.webp', quality=82, method=5); H.resize((1024, 1024), Image.LANCZOS).save(O + '/chao_h.webp', quality=78, method=5); C.resize((1024, 1024)).save(S + '/chao_prev.png'); print(med)
