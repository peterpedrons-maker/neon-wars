#!/usr/bin/env python3
"""12 materiais fotografados (casas + palha, lona, tábua e compensado; Poly Haven, CC0) num atlas 4x3 de 512; alfa = onde a cor da casa pinta. uso: casas_tex.py <pasta jpg> <saida>"""
import sys, numpy as np
from PIL import Image
D, O = sys.argv[1:3]; K = [('peeling_painted_wall', .62), ('white_rough_plaster', .62), ('concrete_wall_008', .50), ('medieval_red_brick', .17), ('clay_roof_tiles_02', .17), ('worn_corrugated_iron', .30), ('weathered_planks', .16), ('worn_mossy_plasterwall', .40),
    ('thatch_roof_angled', .34), ('rough_linen', .62), ('wood_planks_grey', .30), ('plywood', .42)]
A = np.zeros((1536, 2048, 4), np.uint8); N = np.zeros((1536, 2048, 3), np.uint8)
for i, (k, l) in enumerate(K):
    f = lambda s: np.asarray(Image.open(f'{D}/{k}_{s}.jpg').convert('RGB').resize((512, 512), Image.LANCZOS)).astype(np.float32) / 255
    c = f('d') ** 2.2; m = np.ones((512, 512))
    if i == 0: t = c[..., 0] / (c[..., 1] + 1e-3); m = np.clip((t - 1.35) / .45, 0, 1); p = c.mean(2, keepdims=True); c = np.where(m[..., None] > .5, p / p[m > .8].mean() * .62, c * 1.5); c = c * m[..., None] + c * (1 - m[..., None])
    elif i == 1: g = c.mean(2); m = np.clip((g - .22) / .22, 0, 1); c = c / g[m > .9].mean() * .66
    else: c = c * l / c.mean()
    y, x = i // 4 * 512, i % 4 * 512; A[y:y + 512, x:x + 512, :3] = np.clip(c, 0, 1) ** (1 / 2.2) * 255; A[y:y + 512, x:x + 512, 3] = m * 255; N[y:y + 512, x:x + 512] = f('n') * 255
Image.fromarray(A, 'RGBA').save(O + '/casas.webp', quality=84, alpha_quality=70, method=5, exact=True); Image.fromarray(N).save(O + '/casas_n.webp', quality=80, method=5)
