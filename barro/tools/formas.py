#!/usr/bin/env python3
"""FORMAS, 2ª parte: acabamento dos bichos desenhados por código (caranguejo, grilo, moreia, mariposa...).
Recebe a forma de formas_tira.cjs, arredonda a malha, põe relevo, pelos, cracas e cerdas, e dá a cada bicho a sua própria textura. Os ossos continuam os mesmos: quem mexe o bicho não muda.
uso: formas.py <formas.json> <pasta dados> <int> [marca ou tipo...]      grava int/f/<marca>.npz; feras_grava.py junta"""
import sys, json, os, numpy as np; from PIL import Image; from scipy.spatial import cKDTree
AQ = os.path.dirname(os.path.abspath(__file__)); FO, DADOS, INT = sys.argv[1:4]; SO_ = sys.argv[4:]; sys.path.insert(0, AQ)
from malha import desdobra, assa, nivel, paleta
OUT = INT; exec(open(AQ + '/detalhe.py').read())
J = json.load(open(DADOS + '/mundo.json')); TX = np.asarray(Image.open(DADOS + '/tex.webp').convert('RGBA')).astype(np.float32) / 255; W_ = TX.shape[1] // 128; cam = {k: i for i, k in enumerate(J['cam'])}
import pickle; TF_ = pickle.load(open(INT + '/feras.pkl', 'rb'))['TEXF']
def tile(n):
    if n in TF_: t = np.asarray(TF_[n]).astype(np.float32) / 255; return t if t.shape[2] == 4 else np.dstack([t, np.ones(t.shape[:2])])
    i = cam[n]; return TX[i // W_ * 128:i // W_ * 128 + 128, i % W_ * 128:i % W_ * 128 + 128]
lim = lambda x: np.clip(x, 0, 1); un = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def arred(P, F, G, U, C, niv, cor=.78):
    """triângulos PN: a quina dura fica dura, o resto vira curva. G = grupo de cada vértice (osso, camada)"""
    for _ in range(niv):
        a = P[F]; fn = np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]); ar = np.linalg.norm(fn, axis=1); fu = un(fn); ch = np.c_[np.round(P * 2e4).astype(int), G]; _, w = np.unique(ch, axis=0, return_inverse=True); w = w.reshape(-1); viz = [[] for _ in range(w.max() + 1)]
        for t in range(len(F)):
            if ar[t] > 1e-12: [viz[w[q]].append(t) for q in F[t]]
        N = np.zeros((len(F), 3, 3))
        for t in range(len(F)):
            for k in range(3): v = np.array(viz[w[F[t, k]]] or [t]); m = fu[v] @ fu[t] > cor; N[t, k] = (fn[v[m]].sum(0) if m.any() else fn[t])
        N = un(N); e = np.zeros_like(a) # meio de cada lado, puxado para a curva
        for k in range(3): i, j = k, (k + 1) % 3; d = a[:, j] - a[:, i]; e[:, k] = (a[:, i] + a[:, j]) / 2 + ((N[:, j] * (d * N[:, j]).sum(1, keepdims=True)) - (N[:, i] * (d * N[:, i]).sum(1, keepdims=True))) / 8
        PP = np.concatenate([a, e], 1).reshape(-1, 3); u = U[F]; UU = np.concatenate([u] + [((u[:, k] + u[:, (k + 1) % 3]) / 2)[:, None] for k in range(3)], 1).reshape(-1, 2); GG = np.repeat(G[F[:, 0]], 6, 0); CC = np.repeat(C[F[:, 0]], 6); o = np.arange(len(F))[:, None] * 6; F = np.concatenate([o + q for q in ([0, 3, 5], [3, 1, 4], [5, 4, 2], [3, 4, 5])]); P, G, U, C = PP, GG, UU, CC
        a = P[F]; ok = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1) > 1e-10; F = F[ok]
    return P, F, G, U, C
def amostra(P, F, n, seed=1):
    r = np.random.default_rng(seed); a = P[F]; ar = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1); i = np.concatenate([np.arange(len(F)), r.choice(len(F), n, p=ar / ar.sum())]); s = r.random((len(i), 2)); q = s.sum(1) > 1; s[q] = 1 - s[q]; b = np.c_[1 - s.sum(1), s]; return i, b, (a[i] * b[..., None]).sum(1), un(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]))[i], ar.sum()
def le(n, uv): t = tile(n); x = np.floor((uv[:, 0] % 1) * 128).astype(int) % 128; y = np.floor((uv[:, 1] % 1) * 128).astype(int) % 128; return t[y, x]
# --------------------------------------------------------------- miudezas que nascem na pele: (camada de onde nascem, o quê, por m², tamanho, cor)
def cone(b, n, h, r, q=5, tor=0., topo=0.): # espinho, craca (topo > 0) ou cerda
    a = np.cross(n, [.31, .85, .42]); a = un(a); c = np.cross(n, a); an = np.arange(q) / q * 6.2832; L = [b - n * h * .15 + (a * np.cos(an)[:, None] + c * np.sin(an)[:, None]) * r]
    if topo: L.append(b + n * h + (a * np.cos(an)[:, None] + c * np.sin(an)[:, None]) * r * topo); L.append((b + n * h * .55)[None]); m = 2
    else: L.append((b + n * h + a * tor * h)[None]); m = 1
    V = np.concatenate(L); F = []
    for k in range(q):
        j = (k + 1) % q
        if topo: F += [[k, j, q + k], [j, q + j, q + k], [q + k, q + j, 2 * q]]
        else: F.append([k, j, q])
    return V, np.array(F)
MIU = { # onde nasce: [tipo, quantos por m², altura, raio, cor, mole]
 'recife': [('craca', 26, .045, .040, (.50, .47, .39)), ('espinho', 16, .085, .018, (.62, .50, .40))], 'quitina': [('cerda', 90, .055, .006, (.20, .13, .09))], 'felpa': [('cerda', 420, .050, .009, (.62, .56, .46))], 'chapeuc': [('craca', 40, .022, .040, (.60, .54, .42))], 'ventosa': [('craca', 60, .012, .022, (.72, .50, .46))], 'moreia': [], 'ratop': [('cerda', 1500, .030, .004, (.30, .25, .20))], 'lesma': [('craca', 14, .022, .035, (.60, .58, .46))], 'tabua': [], 'tronco': [('craca', 24, .02, .018, (.72, .69, .60))], 'caule': [('craca', 26, .012, .022, (.50, .46, .34))]}
def nasce(P, F, G, C, nomes, k_, esc):
    r = np.random.default_rng(9); i, b, p, n, ar = amostra(P, F, 60000, 4); V, FF, GG, co, o = [], [], [], [], len(P); po = []
    for cn, L in MIU.items():
        m = np.where((np.array([nomes[c] == cn for c in C[F[i, 0]]])))[0]
        if not len(m): continue
        am = ar * len(m) / len(i)
        for tp, d, h, ra, cor in L:
            q = int(min(d * am * k_, 34 if tp == 'craca' else 60 if tp == 'espinho' else 260)); s = r.choice(m, q) if q else []
            if tp == 'craca' and q: s = np.concatenate([s, m[cKDTree(p[m]).query(p[s] + r.normal(size=(q, 3)) * ra * 1.6)[1]]]) # cracas moram juntas
            for j in s:
                e = r.uniform(.6, 1.5) * esc; nn = un(n[j] + r.normal(size=3) * (.12 if tp != 'cerda' else .45)); v, f = cone(p[j], nn, h * e, ra * e, 5 if tp != 'cerda' else 3, r.uniform(-.4, .4), .55 if tp == 'craca' else 0.); V.append(v); FF.append(f + o); o += len(v); GG.append(np.repeat(G[F[i[j], 0]][None], len(v), 0)); co.append(np.repeat(np.array(cor)[None] * r.uniform(.75, 1.2), len(f), 0))
    return V, FF, GG, co
# por bicho: (vezes que arredonda, páginas de textura, miudezas, escala delas, contraste, corte da quina)
CFG = dict(eremita=(1, 9, .16, .6), moreia=(0, 7, 0, 1), grilo=(1, 8, 0, 1), esporo=(0, 8, .3, .7), rede=(1, 1, 0, 1), mariposa=(1, 3, 1., .9), mula=(0, 2, .5, 1), canario=(0, 2, 0, 1), centopeia=(0, 5, 1., .7), arca=(1, 4, .5, .8), rato=(0, 1, .4, .5), polvo=(1, 5, .6, 1.), arraia=(1, 5, 1.2, 1.), coisa=(0, 6, .8, 1.6), medusa=(1, 1, 0, 1), cisne=(1, 3, .5, 1), lesma=(1, 6, .35, 1), sanguessuga=(1, 2, 0, 1))
def faz(k, f):
    tp = f['q'][0]; niv, pag, miu, esc = CFG.get(tp, (1, 2, .5, 1)); P = np.array(f['P'], float).reshape(-1, 3); U = np.array(f['U'], float).reshape(-1, 2); F = np.array(f['I']).reshape(-1, 3); nomes = sorted(set(f['L'])); C = np.array([nomes.index(x) for x in f['L']]); B = np.array(f['B'], int)
    rc_ = [q for q, n in enumerate(nomes) if (tile(n)[..., 3] < .5).any()]; vz = np.isin(C[F[:, 0]], rc_); FV, F, P0, U0, B0, C0 = F[vz], F[~vz], P, U, B, C # folha, asa: tem recorte, fica com o desenho antigo
    if rc_ and (U0[FV.reshape(-1)].min() < -.001 or U0[FV.reshape(-1)].max() > 1.001): print(k, tp, 'recorte que repete: fica como está'); return
    if tp == 'rato': # doze ratos iguais: faz um bem feito e repete
        if B.max() < 35: return
        F = F[(B[F] < 3).all(1)]
    a = P[F]; F = F[np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1) > 1e-10]; G = np.c_[B, C]; P, F, G, U, C = arred(P, F, G, U, C, niv); nt = len(F); extra = nasce(P, F, G, C, nomes, miu, esc) if miu else ([], [], [], [])
    i, b, p, n, ar = amostra(P, F, 420000); uv = (U[F[i]] * b[..., None]).sum(1); c = np.zeros((len(i), 3)); ct = C[F[i, 0]]
    for q, nm in enumerate(nomes): m = ct == q; c[m] = le(nm, uv[m])[:, :3]
    bo = G[F[i, 0], 0]
    if extra[0]:
        PV, PF = np.concatenate([P] + extra[0]), np.concatenate([F] + extra[1]); pc = np.concatenate(extra[3]); fe = np.concatenate(extra[1]); a = PV[fe]; rr = np.random.default_rng(3); s = rr.random((len(fe), 14, 2)); q = s.sum(2) > 1; s[q] = 1 - s[q]; w = np.concatenate([1 - s.sum(2, keepdims=True), s], 2); pe = np.einsum('fsk,fkc->fsc', w, a).reshape(-1, 3); ne = np.repeat(un(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0])), 14, 0); p, n, c = np.concatenate([p, pe]), np.concatenate([n, ne]), np.concatenate([c, np.repeat(pc, 14, 0) * rr.uniform(.8, 1.15, (len(pe), 1))]); G = np.concatenate([G] + extra[2]); bo = np.concatenate([bo, np.repeat(G[fe[:, 0], 0], 14)]); P, F = PV, PF
    # relevo osso por osso: cada um pode estar desenhado no seu próprio lugar
    for q in np.unique(bo): m = np.where(bo == q)[0]; (len(m) > 80) and c.__setitem__(m, d8relevo_(p[m], n[m], c[m], .9))
    c = c * (.94 + .10 * lim(n[:, 1]))[:, None]; desl = G[:, 0][:, None] * np.array([[0, 0, 0.]]); sep = np.zeros_like(P); sep[:, 0] = G[:, 0] * 50.; pp = p.copy(); pp[:, 0] += bo * 50. # um osso não rouba a cor do outro
    F = F[[len(set(x)) == 3 for x in F.tolist()]]; _, w = np.unique(np.c_[np.round(P * 2e4).astype(int), G], axis=0, return_index=True, return_inverse=True)[1:]; ini = _; P, G, sep = P[ini], G[ini], sep[ini]; F = w.reshape(-1)[F]; F = F[[len(set(x)) == 3 for x in F.tolist()]]
    vm, I, UV, PG = desdobra(P, F, 128, pag); PG = np.where(PG >= pag, 0, PG); T = nivel(assa(P[vm] + sep[vm], I, UV, PG, pag, pp, np.clip(c, 0, 1), 128), 1.12, 1.05)
    V_, U_, G_, tx = P[vm], UV, G[vm, 0], {f'tex:{k}~{q}': paleta(t, 72) for q, t in enumerate(T)}
    if tp == 'rato': nr = (B0.max() + 1) // 3; I = np.concatenate([I + len(vm) * j for j in range(nr)]); V_, U_, PG, G_ = np.tile(V_, (nr, 1)), np.tile(U_, (nr, 1)), np.tile(PG, nr), np.concatenate([G_ + 3 * j for j in range(nr)])
    for j, q in enumerate(rc_): m = FV[C0[FV[:, 0]] == q]; us, w = np.unique(m, return_inverse=True); I = np.concatenate([I, w.reshape(-1, 3) + len(V_)]); V_, U_, G_, PG = np.concatenate([V_, P0[us]]), np.concatenate([U_, U0[us]]), np.concatenate([G_, B0[us]]), np.concatenate([PG, np.full(len(us), pag + j)]); tx[f'tex:{k}~{pag + j}'] = np.round(tile(nomes[q]) * 255).astype(np.uint8)
    d = {k + '.v': V_, k + '.f': I, k + '.u': U_, k + '.p': PG, k + '.b': G_}; os.makedirs(INT + '/f', exist_ok=True); np.savez(f'{INT}/f/{k}.npz', **d, **tx, tipo=np.array(tp)); print(k, tp, len(f['I']) // 3, '->', len(I), 'tri', len(vm), 'vert', pag, 'pag', nomes, flush=True)
if __name__ == '__main__':
    FR = json.load(open(FO)); L = [k for k, f in FR.items() if f['os'] and f['q'][0] != 'sanguessuga' or f['q'][0] in ('medusa', 'lesma') or not f['os'] and f['q'][0] == 'sanguessuga']
    L = [k for k in L if FR[k]['q'][0] not in ('mae', 'rato')] # a Mãe, o caranguejo-canhão e os ratos já nascem com malha fina e textura nítida
    L = [k for k in L if not SO_ or k in SO_ or FR[k]['q'][0] in SO_]; [faz(k, FR[k]) for k in L]
