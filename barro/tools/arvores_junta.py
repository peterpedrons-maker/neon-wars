#!/usr/bin/env python3
"""junta os cartões de arvores.py num atlas só + cascas. uso: arvores_junta.py <ph> <tmp> <saida>"""
import sys, os, json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
PH, TMP, O = sys.argv[1:4]; NM = ['fir', 'fir2', 'pine', 'sap', 'jac', 'leaf', 'isl']; W, H = 4096, 2048; L = []; R = {}
for n in NM:
    z = np.load(f'{TMP}/{n}.npz'); o = 0; R[n] = (z['R'], z['info'])
    for i, (w, h) in enumerate(z['tam']): L.append((n, i, z['px'][o:o + w * h].reshape(h, w, 4))); o += w * h
def poe(f):
    x = y = rh = 0; pos = []
    for n, i, a in sorted(L, key=lambda t: -min(t[2].shape[:2])):
        w, h = [max(10, round(v * f)) for v in (a.shape[1], a.shape[0])]; g = h > w
        if g: w, h = h, w
        if x + w + 2 > W: x = 0; y += rh; rh = 0
        if y + h + 2 > H: return None
        pos.append((n, i, a, x + 1, y + 1, w, h, g)); x += w + 2; rh = max(rh, h + 2)
    return pos
a, b = .3, 1.2
for _ in range(14):
    c = (a + b) / 2
    if poe(c): a = c
    else: b = c
pos = poe(a); print('escala', round(a, 3)); A = np.zeros((H, W, 4), np.uint8); B = {n: np.zeros((len(R[n][0]), 18), np.float32) for n in NM}
for n, i, im, x, y, w, h, g in pos:
    s = im.astype(np.float32); s[..., :3] *= s[..., 3:] / 255; f = lambda q: np.asarray(Image.fromarray(q).resize((h, w) if g else (w, h), Image.LANCZOS)); s = np.dstack([f(s[..., k].copy()) for k in range(4)]); al = np.clip(s[..., 3], 0, 255); rgb = s[..., :3] / np.maximum(al[..., None], 1) * 255
    m = al > 40
    if m.any(): ix = ndi.distance_transform_edt(~m, return_distances=False, return_indices=True); rgb = rgb[ix[0], ix[1]]
    q = np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8); q = q.transpose(1, 0, 2) if g else q; A[y:y + h, x:x + w] = q
    B[n][i, :14] = R[n][0][i]; B[n][i, 14:] = [x / W, y / H, w / W * (-1 if g else 1), h / H]
Image.fromarray(A, 'RGBA').save(O + '/copas.webp', quality=82, alpha_quality=80, method=5, exact=True); off = 0; J = {'a': {}, 'm': {}}
with open(O + '/copas.bin', 'wb') as f:
    for n in NM: d = B[n].tobytes(); f.write(d); J['a'][n] = [off, B[n].size, 'f4']; J['m'][n] = [round(float(v), 3) for v in R[n][1]]; off += len(d)
json.dump(J, open(O + '/copas.json', 'w'))
CA = [('fir_tree_01', 'bark'), ('fir_tree_01', 'trunk_a'), ('fir_tree_01', 'trunk_b'), ('pine_tree_01', 'bark'), ('pine_tree_01', 'trunk_a'), ('jacaranda_tree', 'branches'), ('jacaranda_tree', 'trunk'), ('tree_small_02', 'branch'), ('tree_small_02', ''), ('island_tree_01', ''), ('island_tree_01', 'branches'), ('fir_sapling_medium', 'branches')]
C = Image.new('RGB', (2048, 1536)); N = C.copy()
for i, (k, s) in enumerate(CA): b = f'{PH}/{k}/textures/{k}' + (f'_{s}' if s else ''); xy = (i % 4 * 512, i // 4 * 512); C.paste(Image.open(b + '_diff_1k.jpg').convert('RGB').resize((512, 512), Image.LANCZOS), xy); N.paste(Image.open(b + '_nor_gl_1k.jpg').convert('RGB').resize((512, 512), Image.LANCZOS), xy)
C.save(O + '/cascas.webp', quality=82, method=5); N.save(O + '/cascas_n.webp', quality=78, method=5)
