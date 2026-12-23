#!/usr/bin/env python3
"""Atlas 4x4 (512 px por celula) das texturas dos modelos escaneados. uso: escaneados_tex.py <pasta ph> <saida>"""
import sys, json, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
PH, O = sys.argv[1:3]; T = 512
def mat(k, nome):
    g = json.load(open(f'{PH}/{k}/m.gltf')); m = next(m for m in g['materials'] if m['name'] == nome); p = m['pbrMetallicRoughness']; im = lambda i: f"{PH}/{k}/" + g['images'][g['textures'][i]['source']]['uri']
    return im(p['baseColorTexture']['index']), im(m['normalTexture']['index']) if 'normalTexture' in m else None, im(p['metallicRoughnessTexture']['index']) if 'metallicRoughnessTexture' in p else None
SOL = ['rock_moss_set_01', 'rock_moss_set_02', 'boulder_01', 'namaqualand_boulder_04:boulder_04', 'namaqualand_boulder_02:boulder_02', 'namaqualand_boulder_03:boulder_03', 'rock_07', 'stone_01', 'tree_stump_01', 'tree_stump_02', 'dead_tree_trunk', 'dead_tree_trunk_02', 'dry_branches_medium_01', 'pine_roots:pine_roots_a', 'single_root', 'root_cluster_01']
PLA = ['grass_medium_01', 'grass_medium_02', 'grass_bermuda_01', 'dandelion_01', 'celandine_01', 'weed_plant_02', 'nettle_plant', 'fern_02', 'shrub_02', 'shrub_03', 'periwinkle_plant', 'flower_empodium', 'wild_rooibos_bush:wild_rooibos_bush', 'wild_rooibos_bush:wild_rooibos_bush_leaves', 'searsia_lucida:searsia_lucida', 'searsia_lucida:searsia_lucida_leaves']
OBJ = ['old_tyre', 'wooden_picnic_table:wooden_picnic_table_bottom', 'wooden_picnic_table:wooden_picnic_table_table', 'concrete_road_barrier', 'covered_car', 'wooden_crate_01', 'Barrel_01', 'barrel_03', 'metal_trash_can', 'plastic_monobloc_chair_01', 'portable_generator', 'plastic_crate_01', 'painted_wooden_bench', 'street_lamp_01', 'cement_bag', 'utility_box_01']
for saida, LISTA in (('solidos', SOL), ('objetos', OBJ)):
    C = Image.new('RGB', (4 * T, 4 * T)); N = C.copy()
    for i, k in enumerate(LISTA):
        k, m = (k.split(':') + [k])[:2]; d, n, r = mat(k, m); xy = (i % 4 * T, i // 4 * T); C.paste(Image.open(d).convert('RGB').resize((T, T), Image.LANCZOS), xy); q = np.asarray(Image.open(n).convert('RGB').resize((T, T), Image.LANCZOS)).copy(); ra = np.asarray(Image.open(r).convert('RGB').resize((T, T), Image.LANCZOS)) if r else None; q[..., 2] = ra[..., 1] if ra is not None else 220; N.paste(Image.fromarray(q), xy)
    C.save(f'{O}/{saida}.webp', quality=84, method=5); N.save(f'{O}/{saida}_n.webp', quality=80, method=5)
A = Image.new('RGBA', (4 * T, 4 * T))
for i, k in enumerate(PLA):
    k, m = (k.split(':') + [k])[:2]; d, _, _ = mat(k, m); c = np.asarray(Image.open(d).convert('RGB')); al = d.replace('_diff_', '_alpha_'); a = None
    for e in ('.png', '.jpg'):
        if os.path.exists(os.path.splitext(al)[0] + e): a = np.asarray(Image.open(os.path.splitext(al)[0] + e).convert('L'))
    if a is None: a = np.full(c.shape[:2], 255, np.uint8); print('sem alfa', m)
    if a.shape != c.shape[:2]: a = np.asarray(Image.fromarray(a).resize(c.shape[1::-1]))
    s = a < 110
    if s.any() and not s.all(): ix = ndi.distance_transform_edt(s, return_distances=False, return_indices=True); c = c[ix[0], ix[1]]
    f = c.shape[0] // T; rgb = c.reshape(T, f, T, f, 3).mean((1, 3)); al = a.reshape(T, f, T, f).mean((1, 3)); al = np.clip((al - 90) * 1.7 + 110, 0, 255); A.paste(Image.fromarray(np.dstack([rgb, al]).astype(np.uint8), 'RGBA'), (i % 4 * T, i // 4 * T)); print(m, rgb[al > 128].mean(0).round())
A.save(O + '/plantas.webp', quality=84, alpha_quality=85, method=5, exact=True)
