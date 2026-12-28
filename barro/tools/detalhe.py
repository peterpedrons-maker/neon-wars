"""DETALHE: o que todo corpo ganha de graça ao ser fechado (53ª rodada). Executado dentro de gente.py, antes da classe Corpo.
sombra nos cantos e quina clara, barra e costura na borda de cada roupa, espessura na borda do pano, rosto com mais malha e mais pixel, e PENDENTES (cabelo, barba, capa, tira) que balançam no jogo."""
from scipy.spatial import cKDTree as _KD
NPEN = 8  # ossos soltos por corpo: colunas 19..26 dos pesos; no jogo viram 35..42
def d8liso_(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def _ondas(P, f, seed):
    r = np.random.default_rng(seed); o = 0
    for k in range(7): d = r.normal(size=3); d /= np.linalg.norm(d); o = o + np.sin(P @ d * f * r.uniform(.6, 1.7) + r.uniform(0, 6.28))
    return o / 7
def ruido(P, f, seed=1):
    """mancha com beira picotada: a onda grande decide onde, as pequenas quebram o contorno (antes era um borrão liso)"""
    return _ondas(P, f, seed) * .86 + _ondas(P, f * 2.9, seed + 101) * .26 + (_ondas(P, f * 7.3, seed + 202) * .15 if f < 34 else 0)
def d8solda_(V, F): _, a, b = np.unique(np.round(V * 2e4).astype(np.int64), axis=0, return_index=True, return_inverse=True); return V[a], b.ravel()[F]
def d8borda_(V, F):
    """arestas soltas da malha (depois de soldar): pares de pontos, na direção da face"""
    v, f = d8solda_(V, F); f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; E = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); k = np.sort(E, 1); u, i, n = np.unique(k, axis=0, return_index=True, return_counts=True); return v, E[i[n == 1]]
def d8nor_(V, F): n = np.zeros_like(V); a = V[F]; fn = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); [np.add.at(n, F[:, i], fn) for i in range(3)]; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
def d8dobra_borda_(V, F, W, e=.013):
    """vira a borda do pano para dentro: deixa de ser folha de papel e fecha a fresta com o corpo"""
    v, E = d8borda_(V, F)
    if not len(E) or len(E) > 1400: return V, F, W
    N = d8nor_(*d8solda_(V, F)); u, i = np.unique(E, return_inverse=True); i = i.reshape(-1, 2); w = W[_KD(V).query(v[u])[1]]; o = len(V); m = len(u); A = v[u]; B_ = A - N[u] * e
    q = np.concatenate([np.stack([i[:, 1] + o, i[:, 0] + o, i[:, 0] + o + m], 1), np.stack([i[:, 1] + o, i[:, 0] + o + m, i[:, 1] + o + m], 1)]); return np.concatenate([V, A, B_]), np.concatenate([F, q]), np.concatenate([W, w, w])
def d8costura_(p, V, F, c, k=1.):
    """barra: fio escuro na beira, faixa um pouco mais clara e pontos de linha por dentro dela"""
    v, E = d8borda_(V, F)
    if not len(E) or len(E) > 1400: return c
    a, b = v[E[:, 0]], v[E[:, 1]]; L = np.linalg.norm(b - a, axis=1); n = np.maximum(1, (L / .006).astype(int)); S_ = np.concatenate([a[j] + (b[j] - a[j]) * np.linspace(0, 1, n[j], endpoint=False)[:, None] for j in range(len(E))]); d, j = _KD(S_).query(p, k=1); s = np.arctan2(S_[j][:, 0], S_[j][:, 2]) * .9 + S_[j][:, 1]
    f = 1 - .50 * k * d8lim_(1.5 - d / .009) + .16 * k * ((d > .012) & (d < .036)); c = c * f[:, None]; pt = (np.abs(d - .029) < .0055) & ((s * 17) % 1 < .5); m = c.mean(); return np.where(pt[:, None], c * (1 - .5 * k) + (.62 if m < .34 else .16) * .5 * k, c)
d8lim_ = lambda x: np.clip(x, 0, 1)
def d8relevo_(P, N, C, forca=1.):
    """luz do próprio corpo: canto fundo escurece, quina saltada clareia. É o que dá volume a dobra, nariz, cinto e placa"""
    r = np.random.default_rng(5); o = 0; q = 0
    for n, k, w in ((60000, 40, .62), (9000, 44, .85)):
        i = r.choice(len(P), min(n, len(P)), replace=False); t = _KD(P[i]); d, j = t.query(P, k=k); e = P[i][j] - P[:, None]; l = np.maximum(d, 1e-5); h = (e * N[:, None]).sum(2) / l; lado = (N[i][j] * N[:, None]).sum(2); m = d > 1e-5
        o = o + w * (np.clip(h - .10, 0, 1) * m).mean(1); q = q + w * (np.clip(-h - .05, 0, 1) * m * (lado < .9)).mean(1)
    f = np.clip(1 - 2.0 * forca * o, .42, 1) + np.clip(q * 1.5 * forca, 0, .30); return C * f[:, None]
class Lupa:
    """estica a cabeça (acima do pescoço) só para reduzir a malha e abrir a textura: rosto com mais triângulos e mais pixel"""
    def __init__(s, y0, y1, k, c): s.k = k; s.c = np.array([c[0], 0, c[2]]); y = np.linspace(-1, 3.4, 2200); e = 1 + (k - 1) * d8liso_((y - y0) / (y1 - y0)); s.y = y; s.e = e; s.g = np.concatenate([[0], np.cumsum((e[1:] + e[:-1]) / 2 * np.diff(y))]) + y[0]
    def vai(s, V): e = np.interp(V[:, 1], s.y, s.e); o = (V - s.c) * e[:, None] + s.c; o[:, 1] = np.interp(V[:, 1], s.y, s.g); return o
    def volta(s, V): y = np.interp(V[:, 1], s.g, s.y); e = np.interp(y, s.y, s.e); o = (V - s.c) / e[:, None] + s.c; o[:, 1] = y; return o
def d8dobras_(p, a=14, sd=8):
    """caimento de pano: vincos finos e escuros entre dobras largas e claras, de cima para baixo"""
    z = _ondas(p, a * .55, sd) * 2.4 + _ondas(p, a * 1.5, sd + 3) * .9; v = np.abs(((z * 1.15) % 1) - .5) * 2; return .30 * v ** .7 - .34 * d8lim_(1 - v * 5.5) + .10 * _ondas(p, a * 6, sd + 9)
def guarda_():
    """cada corpo num arquivo próprio (int/p/nome.npz): dá para gerar vários ao mesmo tempo. feras.py e mundo.py juntam"""
    import os; os.makedirs(f'{OUT}/p', exist_ok=True)
    for n in {k.rsplit('.', 1)[0] for k in SAI if k.endswith('.v')}: np.savez(f'{OUT}/p/{n}.npz', **{k: v for k, v in SAI.items() if k.rsplit('.', 1)[0] == n}, **{'tex:' + k: v for k, v in TEX.items() if k == n or k.split('~')[0] == n})
def junta_(G, T):
    """põe os corpos novos por cima dos antigos"""
    import glob
    for f in sorted(glob.glob(f'{OUT}/p/*.npz')):
        a = np.load(f); n = f.rsplit('/', 1)[1][:-4]; [G.pop(k) for k in list(G) if k.rsplit('.', 1)[0] == n]; [T.pop(k) for k in list(T) if (k == n or k[:-1] == n and k[-1].isdigit()) and '~' not in k]; G.update({k: a[k] for k in a.files if k[:4] != 'tex:'}); T.update({k[4:]: a[k] for k in a.files if k[:4] == 'tex:'})
    return G, T
