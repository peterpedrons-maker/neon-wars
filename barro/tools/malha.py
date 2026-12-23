"""Ferramentas de malha: ler glTF, reduzir para poucos polígonos e assar a foto do modelo numa textura pequena (cara de 1995)."""
import json, os, numpy as np
from PIL import Image
from scipy.spatial import cKDTree
import fast_simplification as fs, xatlas
CT = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4, MAT4=16)
def quat(q): x, y, z, w = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])
def gltf(pasta, so=None, fora=()):
    """[(V, N, UV, F, imagem)] já no espaço do mundo; so/fora = filtros por nome de nó"""
    J = json.load(open(pasta + '/m.gltf')); B = [open(os.path.join(pasta, b['uri']), 'rb').read() for b in J['buffers']]
    def ac(i):
        a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; t = np.dtype(CT[a['componentType']]); n = NC[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); st = v.get('byteStride', 0) or t.itemsize * n
        if st == t.itemsize * n: return np.frombuffer(B[v['buffer']], t, a['count'] * n, o).reshape(-1, n)
        return np.stack([np.frombuffer(B[v['buffer']], t, n, o + k * st) for k in range(a['count'])])
    pai = {c: i for i, k in enumerate(J['nodes']) for c in k.get('children', [])}; cache = {}
    def loc(k): M = np.eye(4); R = quat(k.get('rotation', [0, 0, 0, 1])) * np.array(k.get('scale', [1, 1, 1])); M[:3, :3] = R; M[:3, 3] = k.get('translation', [0, 0, 0]); return M
    def im(mt):
        t = J['materials'][mt]['pbrMetallicRoughness'].get('baseColorTexture')
        if t is None: return np.full((4, 4, 3), .5, np.float32)
        u = J['images'][J['textures'][t['index']]['source']]['uri']
        if u not in cache: cache[u] = np.asarray(Image.open(os.path.join(pasta, u)).convert('RGB'), np.float32) / 255
        return cache[u]
    R = []
    for i, k in enumerate(J['nodes']):
        nm = k.get('name', '')
        if 'mesh' not in k or (so and not any(s in nm for s in so)) or any(s in nm for s in fora): continue
        M = loc(k); p = i
        while p in pai: p = pai[p]; M = loc(J['nodes'][p]) @ M
        for pr in J['meshes'][k['mesh']]['primitives']:
            V = ac(pr['attributes']['POSITION']).astype(float) @ M[:3, :3].T + M[:3, 3]; R.append((V, ac(pr['attributes']['TEXCOORD_0']).astype(float), ac(pr['indices']).reshape(-1, 3).astype(int), im(pr['material'])))
    return R
def pontos(P, n, seed=1):
    """amostra n pontos coloridos da superfície: pos, normal, cor"""
    r = np.random.default_rng(seed); A = []; 
    for V, U, F, I in P: a = V[F]; A.append(np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1) / 2)
    tot = sum(a.sum() for a in A); O = []
    for (V, U, F, I), a in zip(P, A):
        k = max(50, int(n * a.sum() / tot)); f = r.choice(len(F), k, p=a / a.sum()); u, v = r.random((2, k)); s = u + v > 1; u[s] = 1 - u[s]; v[s] = 1 - v[s]; w = np.stack([1 - u - v, u, v], 1)[..., None]
        p = (V[F[f]] * w).sum(1); t = (U[F[f]] * w).sum(1); h, l = I.shape[:2]; c = I[(np.floor(t[:, 1] % 1 * h).astype(int)) % h, (np.floor(t[:, 0] % 1 * l).astype(int)) % l]
        e = V[F[f]]; nn = np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]); nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12); O.append((p, nn, c))
    return [np.concatenate(x) for x in zip(*O)]
def solda(V, F, e=1e-5):
    _, a, b = np.unique(np.round(V / e).astype(np.int64), axis=0, return_index=True, return_inverse=True); F = b.ravel()[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; return V[a], F
def reduz(P, alvo, agg=7):
    V, F = [], []; o = 0
    for v, u, f, i in P: V.append(v); F.append(f + o); o += len(v)
    V, F = solda(np.concatenate(V), np.concatenate(F), np.ptp(np.concatenate(V), axis=0).max() * 2e-5)
    for _ in range(6):
        if len(F) <= alvo * 1.04: break
        V, F = fs.simplify(V.astype(np.float32), F.astype(np.int32), target_count=int(alvo), agg=agg); V, F = solda(V.astype(float), F.astype(int), np.ptp(V, axis=0).max() * 1e-4)
    return V, F
def nivel(c, con=1.15, sat=1., cor=(1, 1, 1), g=1.):
    c = np.clip(c, 0, 1) ** g; l = c.mean(-1, keepdims=True); c = l + (c - l) * sat; m = c.reshape(-1, 3).mean(0).mean(); return np.clip((m + (c - m) * con) * np.array(cor), 0, 1)
def paleta(im, n=40):
    im = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)); return np.asarray(im.quantize(n, method=Image.MEDIANCUT, dither=Image.NONE).convert('RGB'))
def desdobra(V, F, R=128, pag=1, pad=1):
    """UV novo; devolve Vm (índice do vértice original), F, UV, página por vértice"""
    a = V[F]; area = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1).sum() / 2; tpu = np.sqrt(R * R * pag * .62 / area)
    for _ in range(14):
        A = xatlas.Atlas(); A.add_mesh(V.astype(np.float32), F.astype(np.uint32)); c = xatlas.ChartOptions(); c.max_cost = 4.; p = xatlas.PackOptions(); p.resolution = R; p.padding = pad; p.texels_per_unit = tpu; p.bruteForce = False; p.create_image = False; A.generate(c, p)
        if A.atlas_count <= pag: break
        tpu *= .92
    vm, idx, uv = A[0]; pg = A.get_mesh_vertex_assignment(0)[0]; return vm.astype(int), idx.astype(int), uv.astype(float), np.maximum(pg, 0).astype(int)
def assa(V, F, UV, PG, pag, P, C, R=128, NP=None, N=None, sombra=None):
    """textura: cada texel pega a cor do ponto mais perto na superfície original"""
    T = np.zeros((pag, R, R, 3), np.float32); W = np.zeros((pag, R, R), bool); t = cKDTree(P); U = UV * R
    for f in F:
        u = U[f]; x0, y0 = np.floor(u.min(0) - 1).astype(int); x1, y1 = np.ceil(u.max(0) + 1).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, R - 1), min(y1, R - 1); X, Y = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        d = (u[1, 0] - u[0, 0]) * (u[2, 1] - u[0, 1]) - (u[2, 0] - u[0, 0]) * (u[1, 1] - u[0, 1])
        if abs(d) < 1e-9: continue
        a = ((X + .5 - u[0, 0]) * (u[2, 1] - u[0, 1]) - (u[2, 0] - u[0, 0]) * (Y + .5 - u[0, 1])) / d; b = ((u[1, 0] - u[0, 0]) * (Y + .5 - u[0, 1]) - (X + .5 - u[0, 0]) * (u[1, 1] - u[0, 1])) / d; e = 1.1 / np.sqrt(abs(d)); k = (a > -e) & (b > -e) & (a + b < 1 + e)
        dentro = (a >= -1e-3) & (b >= -1e-3) & (a + b <= 1.001); pg = PG[f[0]]; q = k & (dentro | ~W[pg][Y, X])
        if not q.any(): continue
        a, b = np.clip(a[q], 0, 1)[:, None], np.clip(b[q], 0, 1)[:, None]; p = V[f[0]] * (1 - a - b) + V[f[1]] * a + V[f[2]] * b; j = t.query(p, k=3)[1]; T[pg, Y[q], X[q]] = C[j].mean(1); W[pg, Y[q], X[q]] = 1
    for g in range(pag): # preenche o vazio com o vizinho
        from scipy.ndimage import distance_transform_edt as dt
        if W[g].any(): i = dt(~W[g], return_distances=False, return_indices=True); T[g] = T[g][i[0], i[1]]
    return T
def cartao(P, W=128, H=128, eixo='z', cx=None, n=1500000, quadro=None):
    """retrato ortográfico com recorte (grades, portas, brasões): RGBA"""
    p, nn, c = pontos(P, n); a, b, d = dict(z=(p[:, 0], p[:, 1], p[:, 2]), x=(-p[:, 2], p[:, 1], p[:, 0]), t=(p[:, 0], p[:, 1], -p[:, 2]))[eixo]; q = quadro or (a.min(), a.max(), b.min(), b.max()); S = 3
    x = ((a - q[0]) / (q[1] - q[0]) * W * S).astype(int); y = ((q[3] - b) / (q[3] - q[2]) * H * S).astype(int); k = (x >= 0) & (x < W * S) & (y >= 0) & (y < H * S); x, y, d, c, nn = x[k], y[k], d[k], c[k], nn[k]; o = np.argsort(d); I = np.zeros((H * S, W * S, 4), np.float32)
    lz = np.clip(.62 + .5 * nn[:, 1] * (1 if True else 0) + .25 * np.abs(nn[:, 2]), .35, 1.25); I[y[o], x[o], :3] = c[o] * lz[o][:, None]; I[y[o], x[o], 3] = 1; I = I.reshape(H, S, W, S, 4); a = I[..., 3].mean((1, 3)); return np.dstack([I[..., :3].sum((1, 3)) / np.maximum(I[..., 3:].sum((1, 3)), 1e-6), a]), q
