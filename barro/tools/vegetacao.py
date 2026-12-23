#!/usr/bin/env python3
"""Assa folhagem dos modelos CC0 do Poly Haven em cartoes (galhos/tufos) e impostores (arvore inteira vista de lado).
Renderizador por pontos em numpy: amostra milhoes de pontos nas malhas (com textura/alfa) e guarda o mais perto por pixel.
uso: vegetacao.py <pasta ph> <saida>  -> folhas.webp folhas_n.webp impostor.webp impostor_n.webp veg.json"""
import sys, json, os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
PH, OUT = sys.argv[1], sys.argv[2]
rng = np.random.default_rng(7)

class Model:
    def __init__(s, k):
        s.d = f'{PH}/{k}'; s.g = json.load(open(s.d + '/m.gltf')); s.b = {}; s.tex = {}
    def acc(s, i):
        a = s.g['accessors'][i]; v = s.g['bufferViews'][a['bufferView']]; u = s.g['buffers'][v['buffer']]['uri']
        if u not in s.b: s.b[u] = np.memmap(f'{s.d}/{u}', np.uint8, 'r')
        t = {5126: np.float32, 5125: np.uint32, 5123: np.uint16}[a['componentType']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]
        o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride')
        if st and st != n * t().nbytes:
            raw = s.b[u][o:o + st * a['count']].reshape(a['count'], st)[:, :n * t().nbytes]; r = np.ascontiguousarray(raw).view(t).reshape(-1, n)
        else: r = s.b[u][o:o + a['count'] * n * t().nbytes].view(t).reshape(-1, n)
        return r
    def img(s, ti, mode):
        f = s.g['images'][s.g['textures'][ti]['source']]['uri']
        if (f, mode) not in s.tex: s.tex[f, mode] = np.asarray(Image.open(f'{s.d}/{f}').convert(mode))
        return s.tex[f, mode]
    def alpha(s, ti):
        """o gltf 1k em jpg traz o alfa num arquivo separado quando existe; senao deriva do fundo da folha"""
        f = s.g['images'][s.g['textures'][ti]['source']]['uri'].replace('_diff_', '_alpha_')
        for e in ('.jpg', '.png'):
            p = f'{s.d}/' + os.path.splitext(f)[0] + e
            if os.path.exists(p): return np.asarray(Image.open(p).convert('L'))
        a = np.asarray(Image.open(f'{s.d}/' + s.g['images'][s.g['textures'][ti]['source']]['uri']))
        return a[..., 3] if a.ndim == 3 and a.shape[2] == 4 else None
    def points(s, node, n, clip=None):
        """n pontos por area na malha; devolve pos, cor, normal"""
        nd = next(x for x in s.g['nodes'] if x.get('name') == node); P = []; C = []; N = []
        prims = s.g['meshes'][nd['mesh']]['primitives']; data = []
        for p in prims:
            v = s.acc(p['attributes']['POSITION']); f = s.acc(p['indices']).reshape(-1, 3)
            if clip is not None:
                c = v[f[:, 0]]; f = f[clip(c)]
            if len(f) == 0: continue
            a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) * .5
            data.append((p, v, f, ar))
        tot = sum(d[3].sum() for d in data)
        for p, v, f, ar in data:
            m = max(1000, int(n * ar.sum() / tot)); cs = np.cumsum(ar); i = np.searchsorted(cs, rng.random(m) * cs[-1]).clip(0, len(f) - 1); f = f[i]
            r1 = np.sqrt(rng.random(m)); r2 = rng.random(m); w = np.stack([1 - r1, r1 * (1 - r2), r1 * r2], 1).astype(np.float32)[..., None]
            get = lambda A: (A[f] * w).sum(1)
            uk = 'TEXCOORD_0' if 'TEXCOORD_0' in p['attributes'] else next((q for q in p['attributes'] if q.startswith('TEXCOORD')), None)
            uv = get(s.acc(p['attributes'][uk])) if uk else np.zeros((m, 2), np.float32); mat = s.g['materials'][p['material']]; ti = mat['pbrMetallicRoughness']['baseColorTexture']['index']
            T = s.img(ti, 'RGB'); h, ww = T.shape[:2]; x = (uv[:, 0] % 1 * ww).astype(int) % ww; y = (uv[:, 1] % 1 * h).astype(int) % h
            col = T[y, x]; A = s.alpha(ti); k = np.ones(m, bool)
            if A is not None: k = A[(uv[:, 1] % 1 * A.shape[0]).astype(int) % A.shape[0], (uv[:, 0] % 1 * A.shape[1]).astype(int) % A.shape[1]] > 90
            P.append(get(v)[k]); C.append(col[k]); N.append(get(s.acc(p['attributes']['NORMAL']))[k])
        return np.concatenate(P), np.concatenate(C), np.concatenate(N)

def splat(P, C, N, R, box, size, ss=2, center=None, occl=.55):
    """R linhas = eixos tela x, y(cima), z(para a camera). box=(x0,x1,y0,y1). devolve RGBA e normal (vista) size=(w,h)"""
    w, h = size[0] * ss, size[1] * ss; q = P @ R.T; n = N @ R.T
    x = ((q[:, 0] - box[0]) / (box[1] - box[0]) * w).astype(int); y = ((box[3] - q[:, 1]) / (box[3] - box[2]) * h).astype(int)
    k = (x >= 0) & (x < w) & (y >= 0) & (y < h); x, y, z, c, n = x[k], y[k], q[k, 2], C[k].astype(np.float32), n[k]
    o = np.argsort(z, kind='stable'); id = y[o] * w + x[o]; buf = np.full(w * h, -1); buf[id] = o      # ultimo = mais perto
    m = buf >= 0; rgb = np.zeros((w * h, 3), np.float32); nn = np.zeros((w * h, 3), np.float32); zz = np.full(w * h, -1e9, np.float32)
    rgb[m] = c[buf[m]]; nv = n[buf[m]]; nv = np.where(nv[:, 2:3] < 0, -nv, nv); nn[m] = nv; zz[m] = z[buf[m]]
    m = m.reshape(h, w); rgb = rgb.reshape(h, w, 3); nn = nn.reshape(h, w, 3); zz = zz.reshape(h, w)
    # oclusao barata: pixel bem atras do vizinho mais alto da regiao = escuro
    if occl and m.any():
        zmin = zz[m].min(); zf = np.where(m, zz, zmin); up = ndi.uniform_filter(ndi.maximum_filter(zf, 9 * ss), 9 * ss); d = (up - zf) / (zz[m].max() - zmin + 1e-6)
        rgb *= (1 - occl * np.clip(d * 1.6, 0, 1))[..., None]
    a = m.astype(np.float32)
    # fecha buraquinhos
    a2 = ndi.uniform_filter(a, 3); fill = (~m) & (a2 > .55)
    # dilata cor para fora (evita borda preta no mip)
    idx = ndi.distance_transform_edt(~m, return_distances=False, return_indices=True); rgb = rgb[idx[0], idx[1]]; nn = nn[idx[0], idx[1]]; a[fill] = 1
    ds = lambda A: A.reshape(size[1], ss, size[0], ss, -1).mean((1, 3))
    return np.concatenate([ds(rgb), ds(a[..., None]) * 255], 2), ds(nn)

SIDE = lambda az: np.array([[np.cos(az), 0, -np.sin(az)], [0, 1, 0], [np.sin(az), 0, np.cos(az)]], np.float32)
TOP = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], np.float32)

class Atlas:
    def __init__(s, S): s.S = S; s.c = np.zeros((S, S, 4), np.float32); s.n = np.zeros((S, S, 3), np.float32); s.n[..., 2] = 1; s.x = s.y = s.rh = 0; s.r = {}
    def add(s, name, img, world):
        c, n = img; h, w = c.shape[:2]
        if s.x + w > s.S: s.x = 0; s.y += s.rh; s.rh = 0
        if s.y + h > s.S: raise SystemExit('atlas cheio em ' + name)
        s.c[s.y:s.y + h, s.x:s.x + w] = c; s.n[s.y:s.y + h, s.x:s.x + w] = n; s.r[name] = dict(uv=[s.x / s.S, s.y / s.S, w / s.S, h / s.S], m=[round(float(v), 3) for v in world]); s.x += w; s.rh = max(s.rh, h); print(name, c.shape, 'cobertura %.2f' % (c[..., 3].mean() / 255), flush=True)
    def save(s, f, nsize):
        im = np.clip(s.c, 0, 255).astype(np.uint8); Image.fromarray(im, 'RGBA').save(f + '.webp', quality=86, alpha_quality=90, method=5, exact=True)
        l = np.linalg.norm(s.n, axis=2, keepdims=True); n = s.n / np.maximum(l, 1e-3); Image.fromarray(np.clip(n * 127.5 + 127.5, 0, 255).astype(np.uint8), 'RGB').resize((nsize, nsize), Image.LANCZOS).save(f + '_n.webp', quality=82, method=5)

def fit(P, R, pad=.02, floor=True):
    q = P @ R.T; x0, x1 = np.percentile(q[:, 0], [.05, 99.95]); y0, y1 = np.percentile(q[:, 1], [.05, 99.95]); return x0, x1, (0 if floor else y0), y1

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); only = os.environ.get('SO', 'imp,fol')
    if 'imp' in only:
        A = Atlas(2048)
        T = [('fir', 'fir_tree_01', 'fir_tree_01_a_LOD0', 3, (232, 512)), ('fir2', 'fir_tree_01', 'fir_tree_01_c_LOD0', 2, (232, 512)), ('pine', 'pine_tree_01', 'pine_tree_01_a_LOD0', 3, (232, 512)),
             ('sap', 'fir_sapling_medium', 'fir_sapling_medium_a_LOD0', 2, (232, 440)), ('jac', 'jacaranda_tree', 'jacaranda_tree_LOD0', 2, (560, 440)), ('leaf', 'tree_small_02', 'tree_small_02_LOD0', 2, (440, 512)), ('isl', 'island_tree_01', 'island_tree_01_LOD0', 2, (380, 380))]
        for nm, k, node, nv, sz in T:
            m = Model(k); P, C, N = m.points(node, 9_000_000)
            for i in range(nv):
                R = SIDE(i * np.pi / nv + .3); x0, x1, y0, y1 = fit(P, R); hw = max(-x0, x1); A.add(f'{nm}{i}', splat(P, C, N, R, (-hw, hw, 0, y1), sz), (2 * hw, y1))
        A.save(OUT + '/impostor', 1024); json.dump(A.r, open(OUT + '/imp.json', 'w'))
    if 'fol' in only:
        A = Atlas(2048)
        def bough(nm, k, node, ylo, yhi, az, half, tilt, sz, n=5_000_000):
            # leque de galhos: fatia angular da copa vista de cima/inclinada, tronco na borda esquerda
            m = Model(k)
            def cl(c):
                a = np.arctan2(c[:, 2], c[:, 0]); d = np.abs((a - az + np.pi) % (2 * np.pi) - np.pi); r = np.hypot(c[:, 0], c[:, 2]); return (c[:, 1] > ylo) & (c[:, 1] < yhi) & (d < half) & (r > .1)
            P, C, N = m.points(node, n, cl); e = np.array([np.cos(az), 0, np.sin(az)]); s_ = np.array([-np.sin(az), 0, np.cos(az)]); up = np.array([0, 1., 0])
            z = np.cos(tilt) * up + np.sin(tilt) * s_; y = np.cross(z, e); R = np.stack([e, y, z]).astype(np.float32); q = P @ R.T; x1 = np.percentile(q[:, 0], 99.9); ym = np.median(q[:, 1]); hw = np.percentile(np.abs(q[:, 1] - ym), 99.8)
            P = P - (R[1] * ym)[None]; A.add(nm, splat(P, C, N, R, (0, x1, -hw, hw), sz, occl=.75), (x1, 2 * hw))
        bough('firA', 'fir_tree_01', 'fir_tree_01_a_LOD0', 8.6, 10.6, .4, .62, .5, (512, 384)); bough('firB', 'fir_tree_01', 'fir_tree_01_a_LOD0', 11., 13., 2.6, .7, .6, (512, 384))
        bough('pinA', 'pine_tree_01', 'pine_tree_01_a_LOD0', 10., 12.4, 1., .6, .5, (512, 384)); bough('pinB', 'pine_tree_01', 'pine_tree_01_a_LOD0', 13., 15.4, 3.6, .7, .6, (512, 384))
        def cluster(nm, k, node, c0, r, az, sz):
            m = Model(k); c0 = np.array(c0, np.float32); cl = lambda c: ((c - c0) ** 2).sum(1) < r * r * (.75 + .5 * np.sin(c[:, 0] * 9 / r) * np.sin(c[:, 1] * 8 / r))
            P, C, N = m.points(node, 4_000_000, cl); A.add(nm, splat(P - c0, C, N, SIDE(az), (-r, r, -r, r), sz, occl=.75), (2 * r, 2 * r))
        cluster('jacA', 'jacaranda_tree', 'jacaranda_tree_LOD0', (6., 14.5, 3.), 5., .5, (512, 512)); cluster('leafA', 'tree_small_02', 'tree_small_02_LOD0', (.15, 3.1, .7), 1.45, .2, (512, 512)); cluster('islA', 'island_tree_01', 'island_tree_01_LOD0', (.2, 2.9, 0), .7, .2, (384, 384))
        def plant(nm, k, nodes, sz, top=False, az=.3, n=1_500_000):
            m = Model(k); Q = []; off = 0
            for nd, dx, dz in nodes:
                P, C, N = m.points(nd, n // len(nodes)); P = P + np.array([dx, 0, dz], np.float32); Q.append((P, C, N))
            P, C, N = [np.concatenate(z) for z in zip(*Q)]; P[:, 0] -= np.median(P[:, 0]); P[:, 2] -= np.median(P[:, 2]); R = TOP if top else SIDE(az); x0, x1, y0, y1 = fit(P, R, floor=not top); hw = max(-x0, x1)
            A.add(nm, splat(P, C, N, R, (-hw, hw, y0, y1), sz, occl=.6), (2 * hw, y1 - y0))
        g = 'grass_medium_01_'; L = '_LOD0'
        R2 = np.random.default_rng(3); al = ['tall_a', 'tall_b', 'tall_c', 'mid_a', 'mid_b', 'mid_c', 'tall_a', 'tall_b', 'mid_a']
        plant('grA', 'grass_medium_01', [(g + al[i % 9] + L, R2.uniform(-.3, .3), R2.uniform(-.1, .1)) for i in range(30)], (512, 256), n=5_000_000)
        plant('grB', 'grass_medium_02', [('grass_medium_02_' + 'adecb'[i % 5], R2.uniform(-.4, .4), R2.uniform(-.12, .12)) for i in range(16)], (512, 256), n=5_000_000)
        plant('ferA', 'fern_02', [('fern_02_b', 0, 0)], (512, 256)); plant('ferT', 'fern_02', [('fern_02_b', 0, 0)], (384, 384), top=True)
        plant('shA', 'shrub_02', [('shrub_02_a', 0, 0)], (384, 384)); plant('shB', 'shrub_04', [('shrub_04', 0, 0)], (512, 256)); plant('hea', 'wild_rooibos_bush', [('wild_rooibos_bush_a', 0, 0), ('wild_rooibos_bush_b', .25, 0), ('wild_rooibos_bush_c', -.3, 0)], (512, 256))
        A.save(OUT + '/folhas', 1024); json.dump(A.r, open(OUT + '/fol.json', 'w'))
