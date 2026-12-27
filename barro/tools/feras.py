#!/usr/bin/env python3
"""FERAS: corpos de bicho com ossos e movimentos prontos (mesh2motion, CC0: raposa, cavalo e ave), remodelados e pintados para o jogo.
uso: feras.py <pasta com os .json de abreglb.cjs: corpos/ e movimentos/> <makehuman/data> <pasta skins> <texturas> <int> [previa.jpg]
grava ../dados/feras.json, feras.bin e feras.webp (lidos por codigo/motor.js junto com o mundo: não é preciso refazer o mapa). Gente nova de gente8.py entra aqui também."""
import sys, json, os; AQ = os.path.dirname(os.path.abspath(__file__)); RAW = sys.argv[1]; PREV = sys.argv[6] if len(sys.argv) > 6 else None; sys.argv = [sys.argv[0]] + sys.argv[2:6]
_a = open(AQ + '/gente.py').read(); exec(_a[:_a.index('# ================================================================== afogado')]); TI = np.load(f'{OUT}/tex.npz'); T_ = lambda n: TI[n][..., :3].astype(np.float32) / 255
def qm(q): x, y, z, w = np.moveaxis(q, -1, 0); return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1).reshape(*q.shape[:-1], 3, 3)
def mq(M): # matriz -> quaternio
    from scipy.spatial.transform import Rotation as Ro; s = M.shape[:-2]; return Ro.from_matrix(M.reshape(-1, 3, 3)).as_quat().reshape(*s, 4)
class Rig:
    """guarda = ossos que ficam; os outros passam o peso para o ancestral que ficou. Rotação de repouso = identidade (como em gente.js)"""
    def __init__(s, f, guarda):
        j = json.load(open(f'{RAW}/corpos/{f}.json')); N = j['nodes']; s.nome = [n.get('name', '') for n in N]; pai = [-1] * len(N)
        for i, n in enumerate(N):
            for c in n.get('children', []): pai[c] = i
        k = j['skins'][0]; J = k['joints']; I = np.array(k['ibm'], float).reshape(-1, 4, 4).transpose(0, 2, 1); W = np.linalg.inv(I); s.g = guarda; ix = {s.nome[a]: b for b, a in enumerate(J)}; s.R = np.array([W[ix[g]][:3, 3] for g in guarda]); s.Rb = np.array([W[ix[g]][:3, :3] / np.linalg.norm(W[ix[g]][:3, :3], axis=0) for g in guarda]); G_ = {g: i for i, g in enumerate(guarda)}
        def sobe(n): # nó -> osso guardado
            while n >= 0 and s.nome[n] not in G_: n = pai[n]
            return G_[s.nome[n]] if n >= 0 else 0
        s.pai = [-1 if i == 0 else sobe(pai[J[ix[g]]]) for i, g in enumerate(guarda)]; de = np.array([sobe(a) for a in J]); s.todos = {s.nome[a]: W[b][:3, 3] for b, a in enumerate(J)}; VV, FF, WW = [], [], []; o = 0
        for m in j['mesh']:
            P = np.array(m['POSITION'], float).reshape(-1, 3); a = np.array(m['JOINTS_0'], int).reshape(-1, 4); w = np.array(m['WEIGHTS_0'], float).reshape(-1, 4); Q = np.zeros((len(P), len(guarda)))
            for c in range(4): np.add.at(Q, (np.arange(len(P)), de[a[:, c]]), w[:, c])
            VV.append(P); WW.append(Q / np.maximum(Q.sum(1, keepdims=True), 1e-9)); FF.append(np.array(m['idx'], int).reshape(-1, 3) + o); o += len(P)
        s.V, s.F, s.W = np.concatenate(VV), np.concatenate(FF), np.concatenate(WW); k_, a, b = np.unique(np.round(s.V * 1e4).astype(int), axis=0, return_index=True, return_inverse=True); s.V, s.W, F = s.V[a], s.W[a], b.ravel()[s.F]; s.F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    def i(s, n): return s.g.index(n)
    def w(s, *n): return s.W[:, [s.i(k) for k in n]].sum(1)
    def move(s, arq, fps=30):
        """quadros: rotação local de cada osso (quaternio) e o quadril"""
        j = json.load(open(f'{RAW}/movimentos/{arq}.json')); N = j['nodes']; nm = [n.get('name', '') for n in N]; pai = [-1] * len(N); T = 0; tr = {}
        for i, n in enumerate(N):
            for c in n.get('children', []): pai[c] = i
        for c in j['anims'][0]['ch']: t = np.array(c['t'], float); T = max(T, t[-1]); tr[c['n'], c['p']] = (t, np.array(c['v'], float).reshape(len(t), -1))
        n = max(2, int(round(T * fps)) + 1); ts = np.linspace(0, T, n)
        def am(i, k, d):
            if (i, k) not in tr: return np.broadcast_to(np.array(d, float), (n, len(d)))
            t, v = tr[i, k]; v = v.copy()
            if k == 'rotation':
                for q in range(1, len(v)): v[q] *= -1 if v[q] @ v[q - 1] < 0 else 1
            o = np.stack([np.interp(ts, t, v[:, c]) for c in range(v.shape[1])], -1); return o / np.linalg.norm(o, axis=-1, keepdims=True) if k == 'rotation' else o
        P = {}; R = {}
        def faz(i):
            if i in P: return
            t = am(i, 'translation', N[i].get('translation', [0, 0, 0])); r = qm(am(i, 'rotation', N[i].get('rotation', [0, 0, 0, 1])))
            if pai[i] < 0: P[i], R[i] = t, r
            else: faz(pai[i]); q = pai[i]; P[i] = P[q] + np.einsum('nij,nj->ni', R[q], t); R[i] = R[q] @ r
        X = np.zeros((n, len(s.g), 3)); G_ = np.zeros((n, len(s.g), 3, 3))
        for a, g in enumerate(s.g): i = nm.index(g); faz(i); X[:, a] = P[i]; G_[:, a] = R[i] @ s.Rb[a].T
        L = np.stack([G_[:, a] if s.pai[a] < 0 else G_[:, s.pai[a]].transpose(0, 2, 1) @ G_[:, a] for a in range(len(s.g))], 1); Q = mq(L)
        for a in range(Q.shape[1]):
            for q in range(1, n): Q[q, a] *= -1 if Q[q, a] @ Q[q - 1, a] < 0 else 1
        # confere: remontando só com as rotações, o osso cai no lugar certo?
        Y = np.zeros_like(X); H = np.zeros_like(G_)
        for a in range(len(s.g)):
            p = s.pai[a]; H[:, a] = L[:, a] if p < 0 else H[:, p] @ L[:, a]; Y[:, a] = X[:, a] if p < 0 else Y[:, p] + np.einsum('nij,j->ni', H[:, p], s.R[a] - s.R[p])
        ex = [a for a in range(1, len(s.g)) if np.abs(np.einsum('nji,nj->ni', G_[:, s.pai[a]], X[:, a] - X[:, s.pai[a]]) - (s.R[a] - s.R[s.pai[a]])).max() > .012]; O = {a: np.einsum('nji,nj->ni', G_[:, s.pai[a]], X[:, a] - X[:, s.pai[a]]) - (s.R[a] - s.R[s.pai[a]]) for a in ex} # ossos que também deslizam (ombro, quadril)
        return dict(Q=Q, H=X[:, 0], T=T, n=n, X=X, G=G_, ex=ex, O=np.stack([O[a] for a in ex], 1) if ex else np.zeros((n, 0, 3)), erro=np.abs(Y - X).max())
def anda(m, pes, chao, alt=.10):
    """quanto o corpo anda num ciclo para o pé apoiado não escorregar: velocidade mediana do pé no chão"""
    v = []; dt = m['T'] / (m['n'] - 1)
    for p in pes:
        y = m['X'][:, p, 1]; z = m['X'][:, p, 2]; b = y < y.min() + (np.ptp(y)) * .18; d = -np.diff(z) / dt; k = b[:-1] & b[1:] & (d > 0); v += list(d[k])
    return float(np.median(v)) * m['T'] if v else 0.
def raio(s, osso, fim, k, sel=None):
    """engrossa ou afina em volta da linha do osso até o ponto fim"""
    a = s.R[s.i(osso)]; b = np.asarray(fim, float); e = (b - a) / np.linalg.norm(b - a); w = s.w(osso) if sel is None else sel; d = s.V - a; r = d - np.outer(d @ e, e); s.V = s.V + r * ((np.asarray(k) - 1) * w)[..., None]
SAIF = {}; TEXF = {}; RIGS = {}; MOVS = {}
def fecha_(nome, s, cor, con=1.25, sat=1., tom=(1, 1, 1), pag=1, div=2, Rz=128):
    V, F = sub(s.V, s.F, div); im = np.zeros((2, 2, 3), np.float32); p, n, c = pontos([(V, np.zeros((len(V), 2)), F, im)], 150000); lz = np.clip(.84 + .26 * n[:, 1], .55, 1.12)[:, None]; C = np.clip(cor(p, n) * lz, 0, 1)
    vm, I, U, PG = desdobra(s.V, s.F, Rz, pag); PG = np.where(PG >= pag, 0, PG); T = nivel(assa(s.V[vm], I, U, PG, pag, p, C, Rz), con, sat, tom); W = s.W[vm]; i = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, i, 1); w /= w.sum(1, keepdims=True)
    SAIF.update({nome + '.v': s.V[vm], nome + '.f': I, nome + '.u': U, nome + '.p': PG, nome + '.i': i, nome + '.w': w}); TEXF.update({nome if pag == 1 else f'{nome}{k}': paleta(t, 60) for k, t in enumerate(T)}); print(nome, len(I), 'tri', len(vm), 'vert', flush=True); s.C = cor
sv = lambda a, b, x: (lambda k: k * k * (3 - 2 * k))(lim((x - a) / (b - a))); ferr, limo, coral, pano, rocha = tex('rusty_metal_04'), tex('mossy_rock'), tex('coral_fort_wall_02'), tex('medieval_wall_02'), tex('rock_boulder_dry'); sal, osso_ = T_('sal'), T_('osso')
def pelo(k, p, n, f=70., sd=3): # pelo molhado colado no corpo: riscos compridos ao longo do bicho
    a = lim(.78 + .42 * ruido(p * [1.6, .5, .28], f, sd) + .26 * ruido(p * [1.6, .5, .28], f * 2.1, sd + 1)); return np.array(k)[None] * a[:, None]
PE = ['back_leg_upper', 'back_leg_lower', 'back_leg_ankle', 'back_leg_foot']; PF = ['front_leg_upper', 'front_leg_lower', 'front_leg_ankle']; LR = lambda L: [a + s for s in ('_l', '_r') for a in L]
def tira_(R, nome, movs, pes): # movimentos de um esqueleto: {nome no jogo: arquivo}
    M = {}
    for k, a in movs.items(): m = R.move(a); m['passo'] = anda(m, [R.i(p) for p in pes], 0) if k in ('anda', 'trota', 'corre', 'espreita') else 0; M[k] = m; print(' ', nome, k, m['n'], 'quadros  passo %.2f  erro %.3f' % (m['passo'], m['erro']), flush=True)
    RIGS[nome] = R; MOVS[nome] = M
def ve_(o, d): return lim(1.8 - d / o)
# corpo aberto: tira a pele do flanco (borda rasgada) e põe costelas de verdade em volta de um vazio escuro. Devolve quem é quem para pintar
from scipy.spatial import cKDTree
def oco(s, B, z0, z1, y0, y1, n, gr=.020, enc=.94, vao=.80, lado=(1, -1), cai=-.06, rasga=.05):
    V = s.V; vs = (B > .5) & (V[:, 2] > z0 - .12) & (V[:, 2] < z1 + .12); P = V[vs]
    def larg(z, y): k = (np.abs(P[:, 2] - z) < .085) & (np.abs(P[:, 1] - y) < .075); return np.abs(P[k, 0]).max() if k.any() else .06
    c = V[s.F].mean(1); u = (c[:, 2] - z0) / (z1 - z0); t = (c[:, 1] - y0) / (y1 - y0); ru = ruido(c, 9, 77) * rasga * 6; dentro = np.minimum(np.minimum(u, 1 - u) * (z1 - z0), np.minimum(t, 1 - t) * (y1 - y0)) + ru * rasga > 0; dentro &= (B[s.F].mean(1) > .6) & (np.abs(c[:, 0]) > .05) & np.isin(np.sign(c[:, 0]), lado)
    peles = s.F[~dentro]; viz = (u > -.25) & (u < 1.25) & (B[s.F].mean(1) > .6); fo = s.F[viz]; mi = np.array([0, (y0 + y1) / 2 + .02, (z0 + z1) / 2]); Vo = V.copy(); Vo = mi + (Vo - mi) * [vao, .90, .97]
    Vs, Fs, Ws, cl = [V, Vo], [peles, fo + len(V)], [s.W, s.W], [np.zeros(len(V)), np.ones(len(V))]; o = 2 * len(V); tr = cKDTree(V[B > .3]); WB = s.W[B > .3]
    def tubo(L, R, q=5):
        nonlocal o
        L = np.array(L, float); T_ = np.gradient(L, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); a = np.cross(T_, [0, 0, 1.]); a /= np.linalg.norm(a, axis=1, keepdims=True) + 1e-9; b = np.cross(T_, a); an = np.arange(q) / q * 6.2832; v = (L[:, None] + (a[:, None] * np.cos(an)[None, :, None] * .75 + b[:, None] * np.sin(an)[None, :, None] * 1.25) * np.array(R)[:, None, None]).reshape(-1, 3); m = len(L); F = []
        for i in range(m - 1):
            for k in range(q): p, r_ = i * q + k, i * q + (k + 1) % q; F += [[p, r_, p + q], [r_, r_ + q, p + q]]
        for e, i in ((0, 0), (1, m - 1)):
            for k in range(1, q - 1): F.append([i * q, i * q + k + (e == 0), i * q + k + (e == 1)])
        F = np.array(F); vol = np.einsum('ij,ij->i', np.cross(v[F[:, 0]], v[F[:, 1]]), v[F[:, 2]]).sum(); cen = v.mean(0); vol = np.einsum('ij,ij->i', np.cross(v[F[:, 0]] - cen, v[F[:, 1]] - cen), v[F[:, 2]] - cen).sum(); F = F[:, ::-1] if vol < 0 else F
        w = WB[tr.query(np.repeat(L, q, 0))[1]]; Vs.append(v); Fs.append(F + o); Ws.append(w); cl.append(np.full(len(v), 2.)); o += len(v)
    for z in np.linspace(z0 + .03, z1 - .03, n): # costela: sai da espinha, abre e fecha para baixo e para trás
        for l in lado:
            q = np.linspace(0, 1, 8); y = y1 + .05 - (y1 + .05 - y0 + .03) * q ** 1.15; zz = z + cai * q ** 1.5; x = np.array([larg(a, max(b, y0 + .02)) for a, b in zip(zz, y)]); x = np.convolve(np.r_[x[0], x, x[-1]], [.25, .5, .25], 'valid') * enc; x[0] = .03; x[1] = min(x[1], x[2] * .85); x[-1] *= .72; tubo(np.stack([x * l, y, zz], 1), gr * np.array([1, 1.1, 1.1, 1.05, 1, .95, .85, .5]))
    s.V, s.F, s.W = np.concatenate(Vs), np.concatenate(Fs), np.concatenate(Ws); k = np.concatenate(cl); us = np.unique(s.F); mp = -np.ones(len(s.V), int); mp[us] = np.arange(len(us)); s.V, s.W, k, s.F = s.V[us], s.W[us], k[us], mp[s.F]
    V2, F2 = sub(s.V, s.F, 2); kf = k[s.F[:, 0]]; # de quem é cada pedaço, medido em pontos densos
    a = s.V[s.F]; D_ = []; K_ = []
    for g in ((1/3, 1/3, 1/3), (.7, .15, .15), (.15, .7, .15), (.15, .15, .7), (.45, .45, .1), (.1, .45, .45), (.45, .1, .45)): D_.append(np.einsum('k,ikj->ij', np.array(g), a)); K_.append(kf)
    s.quem = (cKDTree(np.concatenate(D_)), np.concatenate(K_)); return s.quem
def quem(s, p): return s.quem[1][s.quem[0].query(p)[1]]
def esp(s, base, topo, R, W, q=5): # cristal ou lasca colada no corpo (cone)
    base, topo = np.array(base, float), np.array(topo, float); e = topo - base; e /= np.linalg.norm(e); a = np.cross(e, [.3, .1, 1.]); a /= np.linalg.norm(a); b = np.cross(e, a); an = np.arange(q) / q * 6.2832; v = np.concatenate([base + R * (a * np.cos(an)[:, None] + b * np.sin(an)[:, None]), base + (topo - base) * .72 + R * .8 * (a * np.cos(an)[:, None] + b * np.sin(an)[:, None]), topo[None]]); F = []
    for k in range(q): m = (k + 1) % q; F += [[k, m, q + k], [m, q + m, q + k], [q + k, q + m, 2 * q]]
    o = len(s.V); s.V = np.concatenate([s.V, v]); s.F = np.concatenate([s.F, np.array(F) + o]); s.W = np.concatenate([s.W, np.repeat(W[None], len(v), 0)]); return v.mean(0)
# ================================================================== CÃO DO NAUFRÁGIO: mastim de bordo afogado, só pele e osso
R = Rig('fox_model', ['hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5', 'head', 'mouth', 'ear_1_l', 'ear_1_r', 'tail_1', 'tail_2', 'tail_3', 'tail_4', 'front_leg_shoulder_l', 'front_leg_shoulder_r'] + LR(PE) + LR(PF))
tira_(R, 'cao', dict(parado='fox_idle', alerta='fox_idle-alert', anda='fox_walk', trota='fox_trot', corre='fox_run', espreita='fox_sneak', morde='fox_bite', late='fox_bark', uiva='fox_howl', pula='fox_jump', morre='fox_death', sacode='fox_shake-off', dorme='fox_sleep', senta='fox_sit'), LR(['back_leg_foot', 'front_leg_ankle']))
CRUC = (R.V.copy(), R.F.copy(), R.W.copy())
def cao():
    s = R; V = s.V; T = s.todos; nar = T['nose']; c = np.array([0, 1.27, 1.02])
    q = lim(s.w('head')); r = V - c; fo = sv(1.10, 1.40, V[:, 2]) * q; V = V + (r * [1, 0, 0]) * (fo * .75 + q * .10)[:, None]; V[:, 1] += fo * .035 * (V[:, 1] > 1.17); V[:, 1] -= fo * .03 * (V[:, 1] < 1.2); s.V = V # focinho largo e quadrado
    for d in 'lr': # orelhas: caem para o lado, uma rasgada pela metade
        w = s.w('ear_1_' + d); b = T['ear_1_' + d]; e = V - b; g = 1 if d == 'l' else -1; k = 1.25 if d == 'l' else .70; e = e * [.8, k, .8]; a = -1.25 * g; ca, sa = np.cos(a), np.sin(a); x, y = e[:, 0] * ca - e[:, 1] * sa, e[:, 0] * sa + e[:, 1] * ca; N = b + np.stack([x, y, e[:, 2] - .04 * lim(e[:, 1] * 5)], 1) - [0, .02, .03]; V = V + (N - V) * w[:, None]
    s.V = V; t = s.w('tail_1', 'tail_2', 'tail_3', 'tail_4'); z = V[:, 2]; k = .55 - .33 * sv(-1.0, -1.5, z) + .20 * (np.sin(z * 40) > .3); V = V + ((V - [0, 1.08, 0]) * [1, 1, 0]) * ((k - 1) * t)[:, None]; s.V = V # rabo de rato
    B = s.w('hips', 'spine_1', 'spine_2', 'spine_3'); pe = 1 - lim(sum(s.w(b) for b in LR(PE + PF))); co = sv(-.62, -.30, z) * sv(.30, .05, z) * B * pe; V[:, 0] *= 1 - .30 * co; V[:, 1] += co * lim((1.0 - V[:, 1]) * 4) * .11 # barriga sumida
    V[:, 1] += B * pe * sv(1.12, 1.24, V[:, 1]) * (.022 + .018 * np.sin(z * 38)); V[:, 1] -= sv(.20, .45, z) * B * pe * lim((.98 - V[:, 1]) * 5) * .07; s.V = V # espinha aparente, peito fundo
    for d in '_l', '_r':
        for o, f, k in (('front_leg_upper', 'front_leg_lower', .92), ('front_leg_lower', 'front_leg_ankle', .80), ('front_leg_ankle', 'front_leg_foot', 1.25), ('back_leg_lower', 'back_leg_ankle', .84), ('back_leg_ankle', 'back_leg_foot', .85), ('back_leg_foot', 'back_leg_toe', 1.25)): raio(s, o + d, T[f + d], k)
    oco(s, lim(s.w('hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4')), -.30, .22, .86, 1.10, 6, gr=.017, enc=.97, vao=.74, lado=(1,), rasga=.035)
    ol = np.array([[.10, 1.36, 1.17], [-.10, 1.36, 1.17]])
    def cor(p, n):
        Q = quem(s, p); a = cor0(p, n); a = mix(a, np.array([.13, .055, .05]) * lim(.7 + .9 * ruido(p, 24, 8))[:, None], (Q == 1) * 1.); return mix(a, np.array([.66, .60, .47]) * lim(.86 + .4 * ruido(p, 38, 4))[:, None], (Q == 2) * 1.)
    def cor0(p, n):
        a = pelo((.42, .38, .33), p, n); a = mix(a, a * [.50, .55, .60], lim(ruido(p, 7, 5) * 2.4)); a = mix(a, np.array([.44, .36, .31]) * lim(.9 + .5 * ruido(p, 40, 6))[:, None], lim(ruido(p, 9, 12) * 5 - 1.8)) # sarna: pele à mostra
        tr = (p[:, 2] > -.35) & (p[:, 2] < .42) & (p[:, 1] < 1.16) & (p[:, 1] > .74); co = np.abs(((p[:, 2] + .35 * (1.1 - p[:, 1])) * 7.5) % 1 - .5) * 2; a = mix(a, a * [.46, .42, .42], tr * sv(.62, .10, co) * .9); a = mix(a, a * 1.35, tr * sv(.62, .95, co) * .7) # costelas
        a = mix(a, tri3(coral, p, n, 4.) * [1., 1., .92], lim(ruido(p, 11, 31) * 6 - 2.9) * (p[:, 1] > 1.0) * (p[:, 2] < .7)); a = mix(a, tri3(limo, p, n, 3.) * [.7, .95, .75], lim(ruido(p, 8, 41) * 4 - 1.5) * (n[:, 1] > .2) * .7)
        d = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); a = mix(a, a * .15, lim(2.2 - d / .030)); fo = sv(1.22, 1.38, p[:, 2]); a = mix(a, np.array([.16, .13, .13]) * lim(1 + ruido(p, 60, 3) * .5)[:, None], fo * .8); bo = (np.abs(p[:, 1] - 1.165) < .035) & (p[:, 2] > 1.06) & (np.abs(n[:, 1]) > .55); a = mix(a, np.array([.36, .13, .12]) * np.ones_like(a), bo * 1.); be = (p[:, 1] < 1.20) & (p[:, 1] > 1.12) & (p[:, 2] > 1.08) & (np.abs(n[:, 1]) <= .55); a = mix(a, np.array([.52, .46, .36]) * lim(.7 + .6 * (np.sin(p[:, 2] * 170) > -.2))[:, None], be * .85); # boca e dentes à mostra
        pata = p[:, 1] < .07; return mix(a, np.array([.14, .12, .11]) * np.ones_like(a), pata * .8)
    fecha_('cao', s, cor, 1.35, .95, (.95, 1.0, 1.0), 2)
cao()
# ================================================================== GALGO DO REI: branco, altíssimo, só osso e tendão; cresceu dentro de uma focinheira de ouro que ninguém tirou
class Igual: pass
def galgo():
    global GALGO; k = np.array([.86, 1.26, 1.04]); G = Rig('fox_model', R.g); G.V, G.F, G.W = CRUC; G.V = G.V * k; G.R = R.R * k; G.todos = {a: b * k for a, b in G.todos.items()}; s = G; T = s.todos; V = s.V
    q = s.w('head'); c = T['head']; e = V - c; fo = sv(1.10, 1.45, V[:, 2]) * q; V = V + e * ([-.16, -.24, .26] * q[:, None]); V[:, 0] -= V[:, 0] * fo * .16; s.V = V # cabeça estreita e comprida
    for d in 'lr': w = s.w('ear_1_' + d); b = T['ear_1_' + d]; e = V - b; g = 1 if d == 'l' else -1; e = e * [.7, .62, .7]; ca, sa = np.cos(-1.0), np.sin(-1.0); y_, z_ = e[:, 1] * ca - e[:, 2] * sa, e[:, 1] * sa + e[:, 2] * ca; V = V + (b + np.stack([e[:, 0], y_, z_], 1) - V) * w[:, None] # orelhas dobradas para trás
    t = s.w('tail_1', 'tail_2', 'tail_3', 'tail_4'); V = V + ((V - [0, 1.08 * k[1], 0]) * [1, 1, 0]) * (-.74 * t)[:, None]; z = V[:, 2]
    B = s.w('hips', 'spine_1', 'spine_2', 'spine_3'); pe = 1 - lim(sum(s.w(b) for b in LR(PE + PF))); co = sv(-.66, -.30, z) * sv(.20, -.05, z) * B * pe; V[:, 0] *= 1 - .44 * co; V[:, 1] += co * lim((1.28 - V[:, 1]) * 4) * .20; V[:, 1] += B * pe * sv(-.7, -.25, z) * sv(.35, -.1, z) * .05 # cintura de galgo, dorso arqueado
    V[:, 1] += B * pe * sv(1.42, 1.56, V[:, 1]) * (.020 + .020 * np.sin(z * 44)); V[:, 1] -= sv(.10, .38, z) * B * pe * lim((1.24 - V[:, 1]) * 5) * .10; V[:, 0] *= 1 - .13 * s.w('spine_4', 'spine_5'); s.V = V
    for d in '_l', '_r':
        for o, f, q_ in (('front_leg_upper', 'front_leg_lower', .84), ('front_leg_lower', 'front_leg_ankle', .66), ('front_leg_ankle', 'front_leg_foot', 1.05), ('back_leg_lower', 'back_leg_ankle', .70), ('back_leg_ankle', 'back_leg_foot', .68)): raio(s, o + d, T[f + d], q_)
    # focinheira: aros de ouro em volta do focinho e tiras até a nuca; coleira larga
    hd = np.zeros(len(s.g)); hd[s.i('head')] = 1; n = T['nose'] + (T['nose'] - T['head']) * [-.16, -.24, .26]; h = T['head']; ax = (n - h) / np.linalg.norm(n - h); up = np.array([0, 1., 0]); la = np.array([1., 0, 0]); u2 = np.cross(ax, la); u2 /= np.linalg.norm(u2); Vx, Fx, Wx = [], [], []; o = len(s.V); nv0 = o
    def aro(c, r1, r2, th, W, a1=la, a2=u2, q=12):
        nonlocal o
        an = np.arange(q) / q * 6.2832; v = []
        for d_ in (0, 1.5708, 3.1416, 4.7124): v.append(c + (np.outer(np.cos(an), a1) * (r1 + th * np.cos(d_)) + np.outer(np.sin(an), a2) * (r2 + th * np.cos(d_)) + np.cross(a1, a2) * th * np.sin(d_)))
        v = np.stack(v, 1).reshape(-1, 3); F = []
        for i in range(q):
            for j in range(4): a_, b_, c_, d2 = i * 4 + j, ((i + 1) % q) * 4 + j, ((i + 1) % q) * 4 + (j + 1) % 4, i * 4 + (j + 1) % 4; F += [[a_, b_, c_], [a_, c_, d2]]
        F = np.array(F); vol = np.einsum('ij,ij->i', np.cross(v[F[:, 0]] - c, v[F[:, 1]] - c), v[F[:, 2]] - c).sum(); F = F if vol > 0 else F[:, ::-1]; Vx.append(v); Fx.append(F + o); Wx.append(np.repeat(W[None], len(v), 0)); o += len(v)
    ca_ = s.w('head', 'mouth') > .5; zt = s.V[ca_, 2].max(); ez_ = np.array([0, 0, 1.]); ey_ = np.array([0, 1., 0])
    def fatia(z0): k_ = ca_ & (np.abs(s.V[:, 2] - z0) < .030); v = s.V[k_]; return np.array([0, (v[:, 1].min() + v[:, 1].max()) / 2, z0]), np.abs(v[:, 0]).max(), np.ptp(v[:, 1]) / 2
    ZF = [zt - .025, zt - .115, zt - .205]; FA = [fatia(z_) for z_ in ZF]
    for m_, a_, b_ in FA: aro(m_, a_ + .018, b_ + .016, .012, hd, la, ey_)
    for a in (.35, 1.57, 2.79, 3.7, 4.71, 5.72): # barras ao longo do focinho
        L = [m_ + la * np.cos(a) * (a_ + .018) + ey_ * np.sin(a) * (b_ + .016) for m_, a_, b_ in FA][::-1]; L.append(FA[0][0] + ez_ * .055 + la * np.cos(a) * FA[0][1] * .45 + ey_ * np.sin(a) * FA[0][2] * .45)
        for A_, B_ in zip(L[:-1], L[1:]): e = B_ - A_; l_ = np.linalg.norm(e); e /= l_; x1 = np.cross(e, [.2, .9, .1]); x1 /= np.linalg.norm(x1); x2 = np.cross(e, x1); v = np.array([P_ + .010 * (x1 * cx + x2 * cy) for P_ in (A_, B_) for cx, cy in ((1, 0), (0, 1), (-1, 0), (0, -1))]); F = np.array([f_ for i in range(4) for f_ in ([i, (i + 1) % 4, 4 + i], [(i + 1) % 4, 4 + (i + 1) % 4, 4 + i])]); vol = np.einsum('ij,ij->i', np.cross(v[F[:, 0]] - v.mean(0), v[F[:, 1]] - v.mean(0)), v[F[:, 2]] - v.mean(0)).sum(); Vx.append(v); Fx.append((F if vol > 0 else F[:, ::-1]) + o); Wx.append(np.repeat(hd[None], 8, 0)); o += 8
    for x_, y_ in ((0, .4), (-.6, -.5), (.6, -.5)): # três espigões na ponta: é com isso que ele fere
        b = FA[0][0] + ez_ * .05 + la * x_ * FA[0][1] * .5 + ey_ * y_ * FA[0][2] * .5; q_ = np.arange(5) / 5 * 6.2832; v = np.concatenate([b + .014 * (np.outer(np.cos(q_), la) + np.outer(np.sin(q_), ey_)), (b + ez_ * .10)[None]]); Vx.append(v); Fx.append(np.array([[i, (i + 1) % 5, 5] for i in range(5)]) + o); Wx.append(np.repeat(hd[None], 6, 0)); o += 6
    an_ = T['head'] - T['spine_5']; an_ /= np.linalg.norm(an_); pn = T['spine_5'] * .45 + T['head'] * .55; d_ = (s.V - pn) @ an_; v2 = np.cross(an_, la); k_ = (np.abs(d_) < .035) & (s.w('spine_4', 'spine_5', 'head') > .5); h2 = (s.V[k_] - pn) @ v2; m_ = pn * [0, 1, 1] + v2 * (h2.min() + h2.max()) / 2; r1 = np.abs(s.V[k_, 0]).max(); r2 = np.ptp(h2) / 2; wn = np.zeros(len(s.g)); wn[s.i('spine_5')] = .5; wn[s.i('head')] = .5; [aro(m_ + an_ * f_, r1 * 1.12 + .012, r2 * 1.10 + .012, .026, wn, la, v2, 14) for f_ in (-.022, .022)]
    s.V, s.F, s.W = np.concatenate([s.V] + Vx), np.concatenate([s.F] + Fx), np.concatenate([s.W] + Wx); a = s.V[s.F]; kf = (s.F[:, 0] >= nv0) * 1.; D_, K_ = [], []
    for g in ((1/3, 1/3, 1/3), (.7, .15, .15), (.15, .7, .15), (.15, .15, .7), (.45, .45, .1), (.1, .45, .45), (.45, .1, .45)): D_.append(np.einsum('k,ikj->ij', np.array(g), a)); K_.append(kf)
    s.quem = (cKDTree(np.concatenate(D_)), np.concatenate(K_)); el, er = T.get('eye_l'), None; ol = np.array([[x * .060, h[1] + (n - h)[1] * .30 + .055, h[2] + (n - h)[2] * .30] for x in (1, -1)]); au = T_('ouro')
    def cor(p, nn):
        a = np.array([.74, .71, .66])[None] * lim(.84 + .30 * ruido(p * [1.5, .5, .3], 60, 3) + .22 * ruido(p, 22, 4))[:, None]; a = mix(a, np.array([.62, .44, .42]) * lim(.8 + .5 * ruido(p, 26, 6))[:, None], lim(ruido(p, 7, 12) * 3 - .9) * .75) # pele rosada por baixo do pelo ralo
        tr = (p[:, 2] > -.30) & (p[:, 2] < .42) & (p[:, 1] < 1.50) & (p[:, 1] > .92); co_ = np.abs(((p[:, 2] + .30 * (1.4 - p[:, 1])) * 9) % 1 - .5) * 2; a = mix(a, a * [.46, .38, .38], tr * sv(.60, .08, co_) * .95); a = mix(a, a * 1.18, tr * sv(.62, .95, co_) * .7)
        a = mix(a, np.array([.30, .05, .05]) * lim(.7 + .7 * ruido(p, 30, 8))[:, None], lim(ruido(p, 9, 31) * 6 - 3.1) + sv(1.28, 1.50, p[:, 2]) * .55 * lim(.5 + ruido(p, 40, 9))); d = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); a = mix(a, np.array([.10, .05, .06]) * np.ones_like(a), lim(2.2 - d / .026)); a = mix(a, tri3(sal, p, nn, 2.) * 1.02, sv(.50, .10, p[:, 1]) * lim(.4 + ruido(p, 18, 5)))
        g_ = tri3(au, p, nn, 4.) * 1.25; return mix(a, g_, (quem(s, p) == 1) * 1.)
    fecha_('galgo', s, cor, 1.25, 1., (1.02, 1.0, .98), 2); M = {k_: {**m, 'H': m['H'] * k, 'O': m['O'] * k, 'passo': m['passo'] * 1.12} for k_, m in MOVS['cao'].items()}; RIGS['galgo'] = s; MOVS['galgo'] = M
galgo()
# ================================================================== MULA DE SAL: orelhas compridas, crina curta em pé, crosta de sal
R = Rig('horse_model', ['hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5', 'spine_6', 'head', 'mouth', 'ear_1_l', 'ear_1_r', 'tail_1', 'tail_2', 'tail_3', 'front_scapula_l', 'front_scapula_r', 'front_humerus_l', 'front_humerus_r'] + LR(PE) + LR(PF) + ['front_leg_foot_l', 'front_leg_foot_r'])
tira_(R, 'mula', dict(parado='horse_idle', anda='horse_walk', trota='horse_trot', corre='horse_run', cabeca='horse_headbut', coice='horse_kick', empina='horse_rear', morre='horse_death', come='horse_eating'), LR(['back_leg_foot', 'front_leg_foot']))
CRU = (R.V.copy(), R.F.copy(), R.W.copy())
def mula():
    s = R; T = s.todos; V = s.V
    for d in 'lr': w = s.w('ear_1_' + d); b = T['ear_1_' + d]; e = (V - b) * [1.7, 3.5, 2.2]; g = 1 if d == 'l' else -1; a = -.42 * g; x, y = e[:, 0] * np.cos(a) - e[:, 1] * np.sin(a), e[:, 0] * np.sin(a) + e[:, 1] * np.cos(a); V = V + (b + np.stack([x, y, e[:, 2] - .10 * lim(e[:, 1] * 4)], 1) - V) * w[:, None]
    q = s.w('head', 'mouth'); V = V + (V - T['head']) * [.22, .10, .14] * q[:, None]; t = s.w('tail_1', 'tail_2', 'tail_3'); z = V[:, 2]; k = .42 + .9 * sv(-1.25, -1.5, z); V = V + ((V - [0, 1.385, 0]) * [1, 1, 0]) * ((k - 1) * t)[:, None]; V[:, 2] += t * lim(-.64 - z) * .30; s.V = V
    B = s.w('hips', 'spine_1', 'spine_2', 'spine_3'); V[:, 0] *= 1 + .16 * B * sv(-.5, -.1, z) * sv(.5, .1, z) * lim((1.25 - V[:, 1]) * 6); V[:, 1] -= B * sv(-.45, 0, z) * sv(.45, .1, z) * lim((V[:, 1] - 1.2) * 9) * .06; s.V = V # barriga caída, lombo selado
    for d in '_l', '_r':
        for o, f, k in (('back_leg_ankle', 'back_leg_foot', 1.15), ('front_leg_lower', 'front_leg_ankle', 1.18), ('front_leg_ankle', 'front_leg_foot', 1.2), ('back_leg_foot', 'back_leg_toe', 1.25)): raio(s, o + d, T[f + d], k)
    # morta há muito tempo: a cabeça é caveira, uma pata é só osso, o flanco é um vazio com costelas, e o sal cresce em cima
    ol = np.array([[.125, 1.74, 1.27], [-.125, 1.74, 1.27]]); V = s.V; hd = s.w('head', 'mouth')
    for c in ol: d = np.hypot(V[:, 1] - c[1], V[:, 2] - c[2]) + 9 * (V[:, 0] * c[0] < 0); V[:, 0] -= np.sign(c[0]) * .055 * lim(1.5 - d / .062) * hd # órbita funda
    bo = sv(1.30, 1.42, V[:, 2]) * sv(1.62, 1.50, V[:, 1]) * hd; V[:, 0] *= 1 - .30 * bo * sv(1.36, 1.46, V[:, 1]); fc = hd * sv(1.24, 1.34, V[:, 2]) * sv(1.50, 1.56, V[:, 1]) * sv(1.70, 1.62, V[:, 1]); V[:, 0] *= 1 - .30 * fc # face chupada entre a órbita e os dentes
    pc = lim(s.w('spine_5', 'spine_6', 'spine_4')); V[:, 0] *= 1 - .22 * pc * (.6 + .4 * np.sin(V[:, 1] * 34)); s.V = V
    for o, f, k in (('front_leg_upper_r', 'front_leg_lower_r', .74), ('front_leg_lower_r', 'front_leg_ankle_r', .58), ('front_leg_ankle_r', 'front_leg_foot_r', .72), ('back_leg_lower_l', 'back_leg_ankle_l', .66)):
        if o in s.g: raio(s, o, T[f], k)
    e = s.w('ear_1_r'); b = T['ear_1_r']; s.V = s.V + (s.V - b) * [-.3, -.62, -.3] * e[:, None] # uma orelha só
    pr = lim(s.w('front_leg_lower_r', 'front_leg_ankle_r')); oss = s.V[pr > .5]; Kp = cKDTree(oss)
    oco(s, lim(s.w('hips', 'spine_1', 'spine_2', 'spine_3')), -.42, .34, 1.02, 1.30, 8, gr=.021, enc=.97, vao=.70, rasga=.05); W3 = s.W; cri = []
    rn = np.random.RandomState(5); up = np.where((s.quem[0].query(s.V)[0] < 9) & (s.V[:, 1] > 1.33) & (np.abs(s.V[:, 0]) < .17) & (s.V[:, 2] < .75) & (s.V[:, 2] > -.55))[0]
    for i in rn.choice(up, 15, replace=False): b = s.V[i]; h = .10 + rn.rand() * .15; cri.append(np.linspace(b, b + [b[0] * 1.2 + rn.randn() * .04, h, -.05 + rn.randn() * .05], 5)); esp(s, b - [0, .03, 0], cri[-1][-1], .022 + h * .10, W3[i])
    Kc = cKDTree(np.concatenate(cri))
    def cor(p, n):
        Q = quem(s, p); os_ = np.array([.70, .65, .53]) * lim(.80 + .5 * ruido(p, 30, 4) - .35 * lim(ruido(p, 11, 9) * 3))[:, None]; os_ = mix(os_, np.array([.30, .22, .14]) * np.ones_like(os_), lim(ruido(p, 16, 33) * 5 - 2.0) * .7)
        a = pelo((.30, .275, .25), p, n, 60, 13); a = mix(a, np.array([.36, .22, .19]) * lim(.75 + .7 * ruido(p, 34, 6))[:, None], lim(ruido(p, 7, 15) * 5 - 1.3) * .9) # couro seco, falhas em carne velha
        cr = tri3(sal, p, n, 2.4) * [1.0, 1.0, .98]; a = mix(a, cr, lim(ruido(p, 6, 21) * 4 - 1.3 + .9 * lim(n[:, 1])) * .9); a = mix(a, os_, lim(ruido(p, 8, 61) * 6 - 2.6) * .95) # sal em cima, osso nos rasgos
        d = np.hypot(p[:, 1] - 1.74, p[:, 2] - 1.27) + 9 * (np.abs(n[:, 0]) < .25); ca = sv(1.16, 1.24, p[:, 2] + .3 * (p[:, 1] - 1.6) * -1) * (p[:, 1] > 1.36); a = mix(a, os_ * 1.1, ca * 1.); ra = np.abs(np.sin(p[:, 1] * 60 + ruido(p, 9, 3) * 9)) < .10; a = mix(a, a * .55, ca * ra * .6)
        de = ca * (p[:, 2] > 1.34) * (np.abs(p[:, 1] - 1.462 + .35 * (p[:, 2] - 1.5) * 0) < .055); a = mix(a, np.array([.10, .06, .05]) * np.ones_like(a), de * (np.sin(p[:, 2] * 150) < -.45)); a = mix(a, np.array([.80, .74, .58]) * np.ones_like(a), de * (np.sin(p[:, 2] * 150) >= -.45)); a = mix(a, a * .2, ca * (np.abs(p[:, 1] - 1.462) < .009))
        na = ca * (p[:, 2] > 1.52) * (p[:, 1] > 1.53); a = mix(a, a * .16, na * 1.); a = mix(a, np.array([.035, .03, .03]) * np.ones_like(a), lim(2.6 - d / .042)); a = mix(a, np.array([.80, 1.0, .98]) * np.ones_like(a), lim(1.9 - d / .016))
        a = mix(a, os_ * [.95, .93, .9], (Kp.query(p)[0] < .035) * 1.); a = mix(a, cr * [.9, .92, .95], sv(.42, .16, p[:, 1]) * lim(.55 + ruido(p, 20, 4))); a = mix(a, np.array([.13, .115, .105]) * np.ones_like(a), (p[:, 1] < .10) * 1.)
        a = mix(a, a * [.45, .42, .42], (p[:, 2] < -.72) * (p[:, 1] > .9) * .7); a = mix(a, np.array([.085, .045, .04]) * lim(.6 + 1.1 * ruido(p, 20, 8))[:, None], (Q == 1) * 1.); a = mix(a, os_ * 1.12, (Q == 2) * 1.); return mix(a, np.array([.80, .88, .92]) * lim(.80 + .35 * n[:, 1] + .3 * ruido(p, 30, 2))[:, None], (Kc.query(p)[0] < .056) * (p[:, 1] > 1.36) * (Q != 2) * 1.)
    fecha_('mula', s, cor, 1.3, 1.0, (1, 1, 1), 3)
mula()
# ================================================================== CORCEL: cavalo de guerra morto em pé dentro da armadura: testeira de ferro com chifre, peitoral, manta rasgada até os joelhos, brasa nos olhos
def corcel():
    s = R; s.V, s.F, s.W = CRU; T = s.todos; V = s.V.copy()
    q = s.w('head', 'mouth'); V = V + (V - T['head']) * [.06, .06, .10] * q[:, None]; pc = s.w('spine_4', 'spine_5', 'spine_6'); V[:, 0] *= 1 + .16 * pc; B = s.w('hips', 'spine_1', 'spine_2', 'spine_3'); V[:, 0] *= 1 + .10 * B # pescoço de garanhão
    t = s.w('tail_1', 'tail_2', 'tail_3'); z = V[:, 2]; k = .85 + .9 * sv(-1.0, -1.5, z) + .22 * (np.sin(z * 34 + V[:, 0] * 40) > .2); V = V + ((V - [0, 1.385, 0]) * [1, 0, 0]) * ((k - 1) * t)[:, None]; s.V = V
    for d in '_l', '_r':
        for o, f, k in (('back_leg_ankle', 'back_leg_foot', 1.22), ('front_leg_lower', 'front_leg_ankle', 1.10), ('front_leg_ankle', 'front_leg_foot', 1.28), ('back_leg_foot', 'back_leg_toe', 1.30)): raio(s, o + d, T[f + d], k) # machinhos peludos
    ol = np.array([[.125, 1.74, 1.27], [-.125, 1.74, 1.27]]); W0_ = s.W; V0c = s.V.copy(); K0 = cKDTree(V0c[lim(s.w('hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5')) > .7]); WT = W0_[lim(s.w('hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5')) > .7]; P0 = V0c[lim(s.w('hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5')) > .7]
    # manta de guerra: do lombo até abaixo da barriga, com a barra rasgada, dura de sal
    def larg(z, y): k = (np.abs(P0[:, 2] - z) < .09) & (np.abs(P0[:, 1] - y) < .09); return np.abs(P0[k, 0]).max() if k.any() else 0.
    def topo(z): k = np.abs(P0[:, 2] - z) < .09; return P0[k, 1].max() if k.any() else 1.4
    Vs, Fs, Ws, cl_ = [s.V], [s.F], [s.W], [np.zeros(len(s.V))]; o = len(s.V); nz_, ny_ = 26, 13; zz = np.linspace(-.86, .50, nz_); rn = np.random.RandomState(4)
    for l in (1, -1):
        G_ = np.zeros((nz_, ny_, 3)); 
        for i, z_ in enumerate(zz):
            yt = topo(z_) + .035; fim = .60 + .10 * rn.rand() + (.22 * rn.rand() if rn.rand() < .35 else 0); lm = 0.
            for j in range(ny_): u = j / (ny_ - 1); y_ = yt - (yt - fim) * max(0, u - .08) / .92; lw = larg(z_, y_); lm = max(lm, lw); x_ = (.03 if j == 0 else max(lw, lm * (1 if y_ < 1.25 else 0)) + .040 + .030 * u * np.sin(i * 1.9 + j * .2)); G_[i, j] = [l * x_, y_, z_]
        v = G_.reshape(-1, 3); F = []
        for i in range(nz_ - 1):
            for j in range(ny_ - 1): a, b, c_, d = i * ny_ + j, (i + 1) * ny_ + j, (i + 1) * ny_ + j + 1, i * ny_ + j + 1; F += [[a, b, c_], [a, c_, d]] if l > 0 else [[a, c_, b], [a, d, c_]]
        w = WT[K0.query(v * [1, 0, 1] + [0, 1, 0] * np.maximum(v[:, 1:2], 1.05))[1]]; Vs += [v, v * [.985, 1, 1]]; Fs += [np.array(F) + o, np.array(F)[:, ::-1] + o + len(v)]; Ws += [w, w]; cl_ += [np.ones(len(v)), np.full(len(v), 1.)]; o += 2 * len(v)
    s.V, s.F, s.W, k = np.concatenate(Vs), np.concatenate(Fs), np.concatenate(Ws), np.concatenate(cl_); a = s.V[s.F]; kf = k[s.F[:, 0]]; D_, K_ = [], []
    # testeira e peitoral: chapa empurrada para fora em cima do próprio corpo, com chifre e espigões
    N = np.zeros_like(s.V); nn = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); [np.add.at(N, s.F[:, c_], nn) for c_ in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; hd = s.w('head'); tes = (hd > .5) & (s.V[:, 1] > 1.60 - .55 * (s.V[:, 2] - 1.27)) & (s.V[:, 2] > 1.10) & (s.V[:, 2] < 1.62) & (k == 0); pei = (k == 0) & (s.V[:, 2] > .46) & (s.V[:, 1] > 1.02) & (s.V[:, 1] < 1.52) & (s.w('head') < .1) & (sum(s.w(b) for b in LR(['front_leg_upper', 'front_leg_lower', 'front_leg_ankle'])) < .35)
    s.V = s.V + N * (.020 * tes + .030 * pei)[:, None]; ks = K0; wh = np.zeros(len(s.g)); wh[s.i('head')] = 1.; esp(s, [0, 1.86, 1.27], [0, 2.20, 1.52], .034, wh, 6); n0 = len(s.V)
    for y_, z_ in ((1.40, .74), (1.24, .76), (1.32, .80)):
        for x_ in ((-.13, .13) if y_ != 1.32 else (0,)): i_ = np.argmin(np.linalg.norm(V0c - [x_, y_, z_], axis=1)); b = V0c[i_]; esp(s, b, b + [x_ * .5, .03, .17], .026, W0_[i_], 5)
    kv = np.concatenate([k, np.full(len(s.V) - len(k), 3.)]); a = s.V[s.F]; kf = kv[s.F[:, 0]]; tv = np.concatenate([tes, np.zeros(len(s.V) - len(k), bool)]); pv_ = np.concatenate([pei, np.zeros(len(s.V) - len(k), bool)]); kf = np.where(tv[s.F].sum(1) >= 2, 2., np.where(pv_[s.F].sum(1) >= 2, 2., kf))
    for g in ((1/3, 1/3, 1/3), (.7, .15, .15), (.15, .7, .15), (.15, .15, .7), (.45, .45, .1), (.1, .45, .45), (.45, .1, .45)): D_.append(np.einsum('k,ikj->ij', np.array(g), a)); K_.append(kf)
    s.quem = (cKDTree(np.concatenate(D_)), np.concatenate(K_)); pl_ = T_('placa'); dam = T_('damasco')
    def cor(p, n):
        Q = quem(s, p); a = pelo((.115, .105, .11), p, n, 60, 23); a = mix(a, a * 2.0, lim(ruido(p, 6, 3) * 2.2) * .6); a = mix(a, np.array([.30, .10, .085]) * lim(.7 + .8 * ruido(p, 30, 6))[:, None], lim(ruido(p, 8, 15) * 6 - 2.7)) # pelo preto, carne nos rasgos
        a = mix(a, tri3(sal, p, n, 2.4) * .95, lim(ruido(p, 7, 27) * 4 - 1.9 + .5 * lim(n[:, 1])) * .8); d = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); 
        cri = (np.abs(p[:, 0]) < .05) * (p[:, 1] > 1.50 + .55 * (p[:, 2] - .55)) * (p[:, 2] > .30) * (p[:, 2] < 1.15); a = mix(a, np.array([.42, .40, .37]) * lim(.6 + .6 * np.sin(p[:, 2] * 90 + p[:, 1] * 50))[:, None], cri * .8); a = mix(a, np.array([.42, .40, .37]) * lim(.7 + .5 * ruido(p * [5, .6, 5], 14, 6))[:, None], ((p[:, 2] < -.95) | (p[:, 1] < .24) * (p[:, 1] > .09)) * .75) # crina, cauda e machinhos cinza
        pn = tri3(dam, p, n, 1.5) * [1.15, .55, .60] + np.array([.10, .015, .02]); bar = lim(1.6 - np.abs(p[:, 1] - .86) / .022) + lim(1.6 - np.abs(p[:, 1] - .94) / .010); pn = mix(pn, np.array([.60, .45, .18]) * np.ones_like(pn), lim(bar)); pn = pn * lim(.72 + .5 * ruido(p * [2.5, .5, 2.5], 13, 7) + .22 * np.sin(p[:, 2] * 24))[:, None]; pn = mix(pn, tri3(sal, p, n, 2.) * .9, lim(ruido(p, 9, 17) * 4 - 1.5 + 2.2 * lim(.80 - p[:, 1]))); a = mix(a, pn, (Q == 1) * 1.)
        fe = tri3(pl_, p, n, 2.6) * [1.25, 1.2, 1.12] * lim(1.05 + .5 * ruido(p, 20, 4))[:, None]; fe = mix(fe, np.array([.40, .21, .11]) * lim(.7 + .6 * ruido(p, 30, 5))[:, None], lim(ruido(p, 10, 12) * 4 - 1.2) * .8); a = mix(a, fe, ((Q == 2) | (Q == 3)) * 1.)
        a = mix(a, np.array([.02, .015, .015]) * np.ones_like(a), lim(2.3 - d / .040)); a = mix(a, np.array([1., .52, .14]) * np.ones_like(a), lim(2.0 - d / .017)); return mix(a, np.array([.10, .09, .085]) * np.ones_like(a), (p[:, 1] < .09) * 1.)
    fecha_('corcel', s, cor, 1.3, 1.05, (1, 1, 1), 3)
corcel()
# ================================================================== AVES: gaivota cega (enorme, asas rasgadas, olhos costurados) e canário de sal
ASA = ['wing_1', 'wing_2', 'wing_3', 'wing_4', 'wing_5']; LRm = lambda L: [a + s for s in ('_L', '_R') for a in L]
R = Rig('bird_variations_seagull', ['hips', 'spine_1', 'spine_2', 'spine_3', 'head', 'mouth_lower', 'tail_1'] + LRm(ASA + ['wing_feather_1_1', 'wing_feather_2_1', 'wing_feather_3_1', 'wing_feather_4_1', 'UpperLeg', 'LowerLeg', 'AnkleLeg', 'Foot']))
tira_(R, 'ave', dict(parado='bird_idle', anda='bird_walk', pula='bird_hop', voa='bird_flap', plana='bird_glide', sobe='bird_take-off', pousa='bird_land', morre='bird_death'), LRm(['Foot']))
def gaivota():
    s = R; V0_ = s.V.copy(); V = s.V; f = s.w(*LRm(['wing_feather_1_1', 'wing_feather_2_1', 'wing_feather_3_1', 'wing_feather_4_1'])); x = np.abs(V[:, 0]); k = np.sin(x * 23) * .5 + np.sin(x * 57 + 1) * .5; V[:, 2] += f * lim(k) * .20 - f * .06; V[:, 1] -= f * .02 * np.sin(x * 31)
    b = V[:, 2] > .84; e = (V - [0, .54, .84]); V = V + e * [-.30, -.18, .55] * b[:, None]; g = lim((V[:, 2] - 1.02) * 5) * (V[:, 1] > .48); V[:, 1] -= g * .075; hd_ = s.w('head', 'spine_3'); V[:, 0] *= 1 - .22 * hd_; V[:, 1] = V[:, 1] - hd_ * (V[:, 1] - .56) * .16; co = s.w('hips', 'spine_1', 'spine_2'); V[:, 0] *= 1 - .16 * co * (np.abs(V[:, 0]) < .3); s.V = V
    ol = np.array([[.085, .60, .77], [-.085, .60, .77]])
    def cor(p, n):
        pn_ = .5 + .5 * np.sin(np.abs(p[:, 0]) * 62 + p[:, 2] * 9); as_ = np.abs(p[:, 0]) > .26; a = np.array([.50, .50, .47])[None] * lim(.80 + .35 * ruido(p, 34, 3) + .18 * ruido(p, 80, 4))[:, None]; a = mix(a, np.array([.33, .35, .38]) * lim(.8 + .5 * pn_)[:, None], as_ * (n[:, 1] > 0) * .9); a = mix(a, a * lim(.72 + .28 * pn_)[:, None], as_ * 1.); a = mix(a, np.array([.10, .10, .11]) * np.ones_like(a), sv(1.12, 1.3, np.abs(p[:, 0])) * .92)
        a = mix(a, np.array([.40, .34, .25]) * np.ones_like(a), lim(ruido(p, 8, 9) * 3 - .8) * .7); a = mix(a, np.array([.36, .07, .06]) * np.ones_like(a), lim(ruido(p, 12, 19) * 5 - 2.4) * .7 * (p[:, 2] > .3)); ca = sv(.50, .62, p[:, 2]) * (np.abs(p[:, 0]) < .2); a = mix(a, np.array([.44, .30, .27]) * lim(.8 + .7 * ruido(p, 46, 6))[:, None], ca * .9); bi = p[:, 2] > .86; a = mix(a, np.array([.60, .52, .36]) * lim(.9 + .5 * ruido(p, 40, 2))[:, None], bi * 1.); a = mix(a, np.array([.34, .08, .07]) * np.ones_like(a), bi * (p[:, 1] < .52) * (p[:, 2] > .98) * .9)
        d = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); a = mix(a, np.array([.34, .12, .12]) * np.ones_like(a), lim(2.1 - d / .026)); a = mix(a, np.array([.05, .04, .04]) * np.ones_like(a), (d < .042) * ((np.abs(p[:, 1] - .60) < .006) | (np.abs((p[:, 2] * 70) % 1 - .5) < .16)) * 1.); return mix(a, np.array([.30, .27, .25]) * lim(.8 + .4 * ruido(p, 50, 8))[:, None], (p[:, 1] < .36) * 1.) # olhos costurados
    fecha_('gaivota', s, cor, 1.25, 1.); s.V = V0_; V = s.V; q = s.w('head', 'mouth_lower'); V = V + (V - s.todos['head']) * .35 * q[:, None]; b = V[:, 2] > .86; V[:, 2] -= b * (V[:, 2] - .86) * .55; co = s.w('hips', 'spine_1', 'spine_2', 'spine_3'); V = V + ((V - [0, .5, 0]) * [1, 1, 0]) * (.30 * co * (np.abs(V[:, 0]) < .3))[:, None]; f = s.w(*LRm(ASA + ['wing_feather_1_1', 'wing_feather_2_1', 'wing_feather_3_1', 'wing_feather_4_1'])); s.V = V
    def cor2(p, n): a = np.array([.86, .66, .16])[None] * lim(.84 + .4 * ruido(p, 26, 3))[:, None]; as_ = np.abs(p[:, 0]) > .28; a = mix(a, a * [.70, .62, .55], as_ * .8 * lim(.6 + np.sin(np.abs(p[:, 0]) * 40) * .6)); a = mix(a, tri3(sal, p, n, 1.6) * 1.1, lim(ruido(p, 6, 7) * 3 - .5) * .9); d = np.min(np.linalg.norm(p[:, None] - np.array([[.10, .61, .77], [-.10, .61, .77]])[None], axis=2), 1); a = mix(a, np.array([.03, .03, .03]) * np.ones_like(a), lim(2.4 - d / .020)); return mix(a, np.array([.55, .38, .26]) * np.ones_like(a), ((p[:, 2] > .90) | (p[:, 1] < .34)) * 1.)
    fecha_('canario', s, cor2, 1.2, 1.05, Rz=128)
gaivota()
# ================================================================== LEÃO DE FOLHAS: arbusto podado em forma de leão. O corpo é uma almofada de folha; por baixo, onde a tesoura foi fundo demais, aparece galho; duas bagas vermelhas no lugar dos olhos
def leaof():
    k = np.array([1.24, .96, .98]); G = Rig('fox_model', RIGS['cao'].g); G.V, G.F, G.W = CRUC; G.V = G.V * k; G.R = RIGS['cao'].R * k; G.todos = {a: b * k for a, b in G.todos.items()}; s = G; T = s.todos; V = s.V
    q = s.w('head', 'mouth'); c = T['head']; e = V - c; fo = sv(1.02, 1.30, V[:, 2]) * q; V = V + e * ([.18, .16, -.20] * q[:, None]); V[:, 0] += V[:, 0] * fo * .28; V[:, 1] += (V[:, 1] - c[1]) * fo * .12; s.V = V # focinho curto e largo
    for d in 'lr': w = s.w('ear_1_' + d); b = T['ear_1_' + d]; V = V + ((V - b) * [-.1, -.52, .2]) * w[:, None] # orelha redonda
    B = s.w('hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5'); m = T['spine_5'] * .62 + c * .38; d = V - m; l = np.linalg.norm(d * [1, 1, 1.35], axis=1) + 1e-6; jb = lim(1.35 - l / .42) * lim(s.w('spine_5', 'spine_4') * 1.4 + q * sv(1.06, .94, V[:, 2])); alvo = m + d / l[:, None] * [.325, .345, .205]; V = V + (alvo - V) * lim(jb * 1.6)[:, None]; s.V = V # juba: bola podada em volta do pescoço
    t = s.w('tail_1', 'tail_2', 'tail_3', 'tail_4'); z = V[:, 2]; kt = -.62 + 1.15 * sv(-1.24, -1.40, z); V = V + ((V - [0, 1.08 * k[1], 0]) * [1, 1, 0]) * (kt * t)[:, None]; s.V = V # rabo fino com um pompom
    for d in '_l', '_r':
        for o, f, q_ in (('front_leg_upper', 'front_leg_lower', 1.42), ('front_leg_lower', 'front_leg_ankle', 1.75), ('front_leg_ankle', 'front_leg_foot', 1.85), ('back_leg_upper', 'back_leg_lower', 1.12), ('back_leg_lower', 'back_leg_ankle', 1.42), ('back_leg_ankle', 'back_leg_foot', 1.75), ('back_leg_foot', 'back_leg_toe', 1.55)):
            if o + d in s.g: raio(s, o + d, T[f + d], q_)
    ff = c + [0, -.015, .20]; hw = np.zeros(len(s.g)); hw[s.i('head')] = 1. # cara talhada: focinho em dois gomos, queixo, sobrancelhas
    for o_, r_ in (((0, .02, .02), (.200, .185, .16)), ((.060, -.060, .135), (.082, .066, .080)), ((-.060, -.060, .135), (.082, .066, .080)), ((0, -.125, .110), (.070, .042, .065)), ((.082, .095, .125), (.075, .030, .050)), ((-.082, .095, .125), (.075, .030, .050)), ((0, .015, .135), (.044, .105, .070))):
        P_, F_ = torno([(0, -1), (.6, -.8), (.95, -.3), (.95, .3), (.6, .8), (0, 1)], 9); P_, F_ = sub(P_, F_, 1); s.F = np.concatenate([s.F, F_ + len(s.V)]); s.V = np.concatenate([s.V, P_ * r_ + ff + o_]); s.W = np.concatenate([s.W, np.repeat(hw[None], len(P_), 0)])
    mw = hw * .55; mw[s.i('spine_5')] = .45 # juba: coroa de gomos maiores que a cara, atrás dela
    for q_ in range(13): an_ = q_ / 13 * 6.2832; g_ = 1.12 if q_ % 2 else .96; o_ = np.array([np.sin(an_) * .325, np.cos(an_) * .325 - .02, -.115 + .03 * np.cos(an_)]); P_, F_ = torno([(0, -1), (.6, -.8), (.95, -.3), (.95, .3), (.6, .8), (0, 1)], 8); P_ = P_ * [.112 * g_, .175 * g_, .105]; P_ = P_ @ rot(np.array([0, 0, 1.]), -an_).T; s.F = np.concatenate([s.F, F_ + len(s.V)]); s.V = np.concatenate([s.V, P_ + ff + o_]); s.W = np.concatenate([s.W, np.repeat(mw[None], len(P_), 0)])
    B = np.concatenate([B, np.zeros(len(s.V) - len(B))]); V, F = s.V, s.F; a = V[F]; nn = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); N = np.zeros_like(V); [np.add.at(N, F[:, i], nn) for i in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; V = V + N * (.016 + .055 * ruido(V, 9, 5) * lim(B * .8 + .35))[:, None]; s.V = V # calombos de folha
    rn = np.random.RandomState(9); ar = np.linalg.norm(nn, axis=1); ii = rn.choice(len(F), 620, p=ar / ar.sum()); nv0 = len(V); Vx, Fx, Wx = [], [], []; o = nv0
    for i in ii: # folhas soltas espetadas para fora
        u = rn.dirichlet([1, 1, 1]); b = u @ V[F[i]]; n = nn[i] / (ar[i] + 1e-9); d = n * .75 + rn.randn(3) * .55; d /= np.linalg.norm(d); x_ = np.cross(d, rn.randn(3)); x_ /= np.linalg.norm(x_); h = .050 + .035 * rn.rand(); Vx += [b - d * .012, b + d * h * .5 + x_ * h * .30, b + d * h, b + d * h * .5 - x_ * h * .30]; Fx += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; Wx += [u @ s.W[F[i]]] * 4; o += 4
    s.V, s.F, s.W = np.concatenate([V, np.array(Vx)]), np.concatenate([F, np.array(Fx)]), np.concatenate([s.W, np.array(Wx)])
    ol = [ff + [x * .088, .052, .165] for x in (1, -1)]
    ol = np.array(ol); kn = cKDTree(np.array(Vx).reshape(-1, 4, 3).mean(1)); seb = T_('sebe')
    def cor(p, n):
        a = tri3(seb, p, n, 3.4) * [1.45, 1.75, 1.05] * lim(.62 + .55 * n[:, 1] + .9 * ruido(p, 16, 3))[:, None]; a = mix(a, np.array([.20, .13, .075]) * lim(.7 + 1.2 * ruido(p, 34, 8))[:, None], lim(ruido(p, 8, 21) * 6 - 2.9)); fo_ = lim(1.4 - kn.query(p)[0] / .020); a = mix(a, np.array([.34, .50, .19]) * lim(.75 + 1.1 * ruido(p, 26, 12))[:, None], fo_ * .85)
        ju = ((p[:, 2] < ff[2] + .03) & (p[:, 2] > m[2] - .20 - .25 * (p[:, 1] - m[1])) & (np.hypot(p[:, 0], (p[:, 1] - ff[1])) > .185) | (p[:, 2] < ff[2] - .05) & (p[:, 2] > m[2] - .20 - .25 * (p[:, 1] - m[1]))) * (p[:, 1] > .70); a = mix(a, a.mean(1, keepdims=True) * [1.75, .86, .36], lim(ju) * .92) # a juba é de outra planta: folha de cobre
        a = mix(a, np.array([.74, .78, .72]) * np.ones_like(a), lim(ruido(p, 12, 41) * 4 - 1.9 + .9 * lim(n[:, 1])) * .6); d = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); a = mix(a, a * .12, lim(2.2 - d / .036)); a = mix(a, np.array([1., .20, .10]) * np.ones_like(a), lim(2.0 - d / .019)); u = p - ff; bo = (np.abs(u[:, 1] + .098 + .02 * np.cos(u[:, 0] * 45)) < .016) & (u[:, 2] > .08) & (np.abs(u[:, 0]) < .12) | (np.linalg.norm((u - [0, -.022, .205]) * [1, 1.5, .6], axis=1) < .036); return mix(a, a * .06, bo * 1.)
    fecha_('leaof', s, cor, 1.25, 1.1, (1, 1, 1), 3); M = {k_: {**m, 'H': m['H'] * k, 'O': m['O'] * k, 'passo': m['passo'] * .98} for k_, m in MOVS['cao'].items()}; RIGS['leaof'] = s; MOVS['leaof'] = M
leaof()
# ================================================================== SALAMANDRA: corpo de dragão (mesh2motion, CC0) sem asas nem chifres, achatado e largo; pele preta molhada com manchas de brasa, cabeça de sapo
DP = [a + d for d in ('_l', '_r') for a in ('back_leg', 'back_ankle', 'back_foot', 'back_toes', 'front_leg', 'front_ankle', 'front_foot', 'front_toes')]
def salam():
    s = Rig('dragon_model', ['hips', 'spine_0', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'head', 'mouth_lower'] + ['tail_%d' % k for k in range(1, 7)] + DP)
    tira_(s, 'salam', dict(parado='dragon_idle', anda='dragon_walk', morde='dragon_attack', sopra='dragon_fire-breath', dor='dragon_hurt', ruge='dragon_roar', morre='dragon_death'), ['back_toes_l', 'back_toes_r', 'front_toes_l', 'front_toes_r'])
    j = json.load(open(f'{RAW}/corpos/dragon_model.json')); N = [n.get('name', '') for n in j['nodes']]; J_ = j['skins'][0]['joints']; T = s.todos; V = s.V; m0 = j['mesh'][0]; P0 = np.array(m0['POSITION'], float).reshape(-1, 3); a_ = np.array(m0['JOINTS_0'], int).reshape(-1, 4); w_ = np.array(m0['WEIGHTS_0'], float).reshape(-1, 4)
    qa = np.array([N[k].startswith('wing') for k in J_]); qh = np.array([N[k].lower().startswith('horn') for k in J_]); qs = np.array([N[k].startswith('shoulder') for k in J_]); tr = cKDTree(P0); ia = tr.query(V)[1]; wa = (qa[a_] * w_).sum(1)[ia]; wh = (qh[a_] * w_).sum(1)[ia]; ws = (qs[a_] * w_).sum(1)[ia]
    lado = np.sign(V[:, 0]); raiz = np.stack([lado * .10, np.full(len(V), .66), np.full(len(V), .55)], 1); k = lim((wa + ws * (np.abs(V[:, 0]) > .17)) * 2.2); V = V + (raiz - V) * k[:, None]; V = V + (np.array([0, .84, 1.50]) - V) * lim(wh * 2)[:, None] # asa e chifre encolhem para dentro do corpo
    fz = lambda z: np.where(z > .62, .62 + (z - .62) * .60, np.where(z < -.53, -.53 + (z + .53) * .62, z)); V[:, 2] = fz(V[:, 2]); s.R[:, 2] = fz(s.R[:, 2]); T = {a: np.array([b[0], b[1], float(fz(b[2]))]) for a, b in T.items()}
    hd = lim(s.w('head', 'mouth_lower')); h = T['head']; e = V - h; V = V + e * ([.52, -.12, .16] * hd[:, None]); pe = lim(sum(s.w(d) for d in DP)); B = 1 - lim(pe + hd); tl = lim(sum(s.w('tail_%d' % q) for q in range(2, 7)))
    V[:, 0] *= 1 + .24 * B * (1 - tl); V[:, 1] -= .05 * B * (1 - tl) * lim((V[:, 1] - .72) * 5); s.V = V # corpo largo e baixo
    s.V = V + ((V - np.stack([np.zeros(len(V)), np.interp(V[:, 2], sorted(T['tail_%d' % q][2] for q in range(1, 7)), [T['tail_%d' % q][1] for q in range(6, 0, -1)]), V[:, 2]], 1)) * [-.25, .42, 0]) * tl[:, None]; V = s.V # rabo de remo
    for d in '_l', '_r':
        for o, f, k in (('back_leg', 'back_ankle', 1.22), ('back_ankle', 'back_foot', 1.25), ('back_foot', 'back_toes', 1.25), ('front_leg', 'front_ankle', 1.22), ('front_ankle', 'front_foot', 1.3), ('front_foot', 'front_toes', 1.3), ('back_toes', 'back_toes_tip', 1.2), ('front_toes', 'front_toes_tip', 1.2)): raio(s, o + d, T[f + d], k)
    k = np.array([1.12, .92, 1.0]); s.V = s.V * k; s.R = s.R * k; V = s.V; hv = V[hd > .6]; s.cab = (hv.min(0), hv.max(0)); print('cabeça', np.round(s.cab, 2).tolist(), 'corpo', V.min(0).round(2), V.max(0).round(2))
    zt = hv[:, 2].max(); yo = hv[:, 1].max(); ol = np.array([[.17, yo - .06, zt - .30], [-.17, yo - .06, zt - .30]]); ol = np.array([V[(hd > .5)][np.argmin(np.linalg.norm(V[hd > .5] - q, axis=1))] for q in ol]); s.olho = ol; print('olhos', ol.round(3).tolist())
    r = np.random.default_rng(12); top = V[(V[:, 1] > np.interp(V[:, 2], [-2.6, -1, .6, 1.3], [.62, .70, .66, .62])) & (pe < .4)]; M_ = top[r.choice(len(top), 46, replace=False)]; Rm = r.uniform(.045, .115, 46); KM = cKDTree(M_)
    def cor(p, n):
        a = np.array([.085, .075, .085])[None] * lim(.7 + .7 * ruido(p, 20, 3) + .3 * ruido(p, 70, 4))[:, None]; a = a + np.array([.10, .12, .14]) * (lim(n[:, 1]) ** 3 * lim(.6 + ruido(p, 34, 7)))[:, None] # preto molhado
        d, i = KM.query(p); e = d / Rm[i] + .22 * ruido(p, 26, 9); a = mix(a, a * .35, lim(2.3 - e * 1.5) * .8); a = mix(a, np.array([.92, .30, .04]) * lim(.8 + .5 * ruido(p, 40, 5))[:, None], lim((1.02 - e) * 7)); a = mix(a, np.array([1., .74, .20]) * np.ones_like(a), lim((.62 - e) * 5)) # manchas de brasa
        ba = lim(-n[:, 1] * 2 - .3) * (p[:, 1] < .75); a = mix(a, np.array([.62, .20, .07]) * lim(.7 + .5 * ruido(p * [1, 1, 3.], 16, 6))[:, None], ba * .85); de = (p[:, 1] < .10) * 1.; a = mix(a, np.array([.70, .28, .08]) * lim(.7 + .7 * ruido(p, 40, 8))[:, None], de * lim(.4 + ruido(p, 22, 2) * 2))
        q = np.min(np.linalg.norm(p[:, None] - ol[None], axis=2), 1); a = mix(a, a * .2, lim(2.2 - q / .045)); return a
    fecha_('salam', s, cor, 1.25, 1.08, (1, 1, 1), 2); RIGS['salam'] = s; MOVS['salam'] = {a: {**m, 'H': m['H'] * k, 'O': m['O'] * k, 'passo': m['passo'] * .97} for a, m in MOVS['salam'].items()}
salam()
# ================================================================== o que é desenhado por código no jogo usa estas camadas (128 x 128, repetem)
def camada_(nome, f, con=1.2, n=48): # f(u, v) -> cor, u e v de 0 a 1, repetindo
    y_, x_ = np.meshgrid((np.arange(256) + .5) / 256, (np.arange(256) + .5) / 256, indexing='ij'); c = f(x_, y_); a = c[..., 3:] if c.shape[-1] > 3 else None; c = nivel(np.clip(c[..., :3], 0, 1).reshape(128, 2, 128, 2, 3).mean((1, 3)), con); c = paleta(c, n); TEXF[nome] = c if a is None else np.dstack([c, ((a.reshape(128, 2, 128, 2).mean((1, 3)) > .5) * 255).astype(np.uint8)])
def onda_(x, y, f, sd=1): # ruído que repete
    r = np.random.default_rng(sd); o = 0
    for k in range(9): a, b = r.integers(-f, f + 1, 2); o = o + np.sin((x * a + y * b) * 2 * np.pi + r.uniform(0, 6.28))
    return o / 4.5
cr3 = lambda k, v: np.array(k) * v[..., None]
camada_('quitina', lambda x, y: cr3((.33, .27, .22), lim(.62 + .22 * onda_(x, y, 9, 2) + .45 * lim(1 - np.abs((y * 2) % 1 - .18) * 7) - .55 * lim(1 - np.abs((y * 2) % 1 - .02) * 16))) + cr3((.10, .16, .15), lim(onda_(x, y, 4, 5) * 1.2)))
camada_('ventre', lambda x, y: cr3((.66, .50, .40), lim(.82 + .16 * onda_(x, y, 7, 3) - .45 * lim(1 - np.abs((y * 4) % 1 - .5) * 6))) - cr3((0, .10, .08), lim(onda_(x, y, 3, 8))))
camada_('lesma', lambda x, y: (lambda v, m: cr3((.27, .23, .27), lim(.70 + .30 * v)) * (1 - m[..., None]) + cr3((.50, .46, .36), lim(.8 + .3 * v)) * m[..., None])(onda_(x, y, 12, 4), lim(onda_(x, y, 5, 6) * 2 - .9)))
camada_('baba', lambda x, y: cr3((.14, .30, .10), lim(.75 + .35 * onda_(x, y, 6, 14))) + cr3((.42, .62, .16), lim(1 - np.abs(onda_(x, y, 4, 9)) * 5) ** 2) + cr3((.75, .95, .60), lim(onda_(x, y, 11, 21) * 4 - 3.0)))
camada_('sangue', lambda x, y: cr3((.34, .07, .09), lim(.78 + .3 * onda_(x, y, 8, 7) - .5 * lim(1 - np.abs((y * 8) % 1 - .5) * 5))) + cr3((.10, .07, .06), lim(onda_(x * 1., y, 4, 3) * 2 - .8)))
def asa_(x, y): # asa de mariposa: u = da raiz à ponta, v = de trás para a frente; recorte em alfa
    b = 1 - ((x - .12) / .92) ** 2 * .55; v = np.abs(y - .5) * 2; borda = .95 - .12 * np.abs(np.sin(x * 22)) * (x > .4) - lim(x - .80) * 3.2; a = (v < borda * lim(.35 + x * 2.4)); r = np.hypot((x - .60) * 1.1, (y - .52)); c = cr3((.52, .44, .34), lim(.72 + .25 * onda_(x, y, 11, 3) + .16 * np.sin(np.arctan2(y - .5, x + .05) * 34))); c = c * (1 - .55 * lim(1 - np.abs(r - .17) * 26))[..., None]; o = lim(1.5 - r / .10); c = c * (1 - o)[..., None] + cr3((.95, .50, .14), .8 + .2 * np.cos(r * 90)) * o[..., None]; p = lim(1.6 - r / .035); c = c * (1 - p)[..., None]; e = lim((v - borda * lim(.35 + x * 2.4) + .13) * 9) * a; c = c * (1 - .65 * e)[..., None]; return np.dstack([c, a * 1.])
camada_('asamar', asa_, 1.2)
camada_('felpa', lambda x, y: cr3((.56, .47, .36), lim(.66 + .30 * np.sin(x * 2 * np.pi * 24 + 2 * onda_(x, y, 4, 2)) * .6 + .30 * onda_(x, y, 10, 5) - .4 * lim(1 - np.abs((y * 3) % 1 - .5) * 5))))
# leva 3: rato sem pelo com sal nas costas, e a parte de baixo do polvo (ventosas); as costas do polvo usam a pedra da própria parede
camada_('ratop', lambda x, y: cr3((.46, .33, .30), lim(.66 + .26 * onda_(x, y, 8, 12) - .30 * lim(1 - np.abs((y * 9) % 1 - .5) * 5) * lim(onda_(x, y, 3, 2) + .4))) + cr3((.44, .47, .46), lim(onda_(x, y, 6, 23) * 4 - 2.6) * .18) - cr3((.02, .10, .10), lim(onda_(x, y, 5, 31) * 3 - 1.0)))
def vent_(x, y): r = np.hypot((x * 4) % 1 - .5, (y * 4) % 1 - .5); return cr3((.60, .46, .46), lim(.74 + .22 * onda_(x, y, 7, 4))) * (1 - .62 * lim(1 - np.abs(r - .30) * 14))[..., None] + cr3((.24, .20, .20), lim(1.2 - r * 7))
camada_('ventosa', vent_)
# ================================================================== grava
def grava(dest):
    buf = bytearray(); man = {}; J = {}
    def put(k, a, t): a = np.asarray(a).reshape(-1).astype({'f4': '<f4', 'u1': 'u1', 'u2': '<u2', 'i2': '<i2'}[t]); buf.extend(b'\0' * (-len(buf) % 4)); man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
    CAM = list(TEXF); GN = dict(np.load(f'{OUT}/gente.npz')); PG_ = {}; TG = np.load(f'{OUT}/tex.npz'); gente = [k[:-2] for k in GN if k.endswith('.v') and k[:-2] in ('beata', 'matias', 'santa', 'carregador', 'escudeiro', 'tratador', 'montador', 'acendedor', 'lavadeira', 'marionete', 'afogadac', 'enfaixado', 'costurado', 'costurado2', 'enfermeira', 'cirurgiao', 'bibliotecario', 'figura', 'gancheiro', 'faria1', 'faria2', 'almirante', 'rosario', 'pedreiro', 'cozinheiro', 'retrato', 'par1', 'par2', 'banhista', 'vulto', 'violante', 'roupeiro')]
    for n_ in gente: CAM += [k for k in TG.files if k not in CAM and (k == n_ or k[:-1] == n_ and k[-1].isdigit())]
    ix = {k: i for i, k in enumerate(CAM)}
    def solto(n, G, q4):
        pg = G[n + '.p']; lay = np.array([ix[f'{n}{p}'] if f'{n}0' in ix else ix[n] for p in pg]); put(n + '.pos', G[n + '.v'], 'f4'); put(n + '.uv', G[n + '.u'], 'f4'); put(n + '.lay', lay, 'u1'); put(n + '.idx', G[n + '.f'], 'u2'); i, w = G[n + '.i'], np.round(G[n + '.w'] * 255); w[:, 0] += 255 - w.sum(1); put(n + '.bi', i[:, :2], 'u1'); put(n + '.bw', w[:, :2], 'u1')
        if q4: put(n + '.bi2', i[:, 2:], 'u1'); put(n + '.bw2', w[:, 2:], 'u1')
    for n in ('cao', 'mula', 'gaivota', 'canario', 'galgo', 'corcel', 'leaof', 'salam'): solto(n, SAIF, 1)
    for n in gente:
        solto(n, GN, 0); put(n + '.osso', GN[n + '.r'], 'f4')
        for k in GN:
            if k.startswith(n + '.') and k[len(n):] in ('.g', '.h'): PG_[n if k.endswith('.g') else n + '.h'] = np.round(GN[k], 4).tolist()
    rig = {}
    for r, s in RIGS.items(): rig[r] = dict(osso=s.g, pai=s.pai, r=np.round(s.R, 4).tolist(), mov={k: dict(n=m['n'], T=round(m['T'], 4), p=round(m['passo'], 3), ex=m['ex']) for k, m in MOVS[r].items()}); [(man.__setitem__(f'{r}.{k}.q', man[f'cao.{k}.q']) if r in ('galgo', 'leaof') else put(f'{r}.{k}.q', np.round(m['Q'] * 32767), 'i2'), put(f'{r}.{k}.h', m['H'], 'f4'), put(f'{r}.{k}.o', np.round(m['O'] * 8192), 'i2')) for k, m in MOVS[r].items()]
    json.dump(dict(cam=CAM, a=man, punho=PG_, rig=rig), open(dest + '/feras.json', 'w'), separators=(',', ':')); open(dest + '/feras.bin', 'wb').write(buf); W = 8; H_ = -(-len(CAM) // W); A = np.zeros((H_ * 128, W * 128, 4), np.uint8); A[..., 3] = 255
    for i, k in enumerate(CAM): t = TEXF[k] if k in TEXF else TG[k]; A[i // W * 128:i // W * 128 + 128, i % W * 128:i % W * 128 + 128, :t.shape[2]] = t
    Image.fromarray(A).save(dest + '/feras.webp', lossless=True, quality=100, method=6, exact=True); print('feras.bin', len(buf) // 1024, 'KB  feras.webp', os.path.getsize(dest + '/feras.webp') // 1024, 'KB', len(CAM), 'camadas', gente)
grava(AQ + '/../dados')
