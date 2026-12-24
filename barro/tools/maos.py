#!/usr/bin/env python3
"""A mão do jogador, articulada: antebraço, mão e 15 juntas dos dedos. Os ângulos que fecham os dedos em volta de cada
grossura de cabo são calculados aqui (cada osso encosta no cabo e nada entra em nada).
uso: maos.py <makehuman/data> <pasta skins> <texturas> <int> [previa.png]   (depois de gente.py; grava 'maov' em gente.npz, camadas em tex.npz e codigo/pegadas.js)"""
import sys; AQ = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'; _a = open(AQ + '/gente.py').read(); exec(_a[:_a.index('# ================================================================== afogado')])
from scipy.optimize import minimize
s = 'R'; ALVO = ('macrodetails/universal-male-young-averagemuscle-averageweight', .6), ('macrodetails/universal-male-young-maxmuscle-averageweight', .4)
P = V0 + tg('macrodetails/caucasian-male-young') + sum(tg(a, k) for a, k in ALVO); c = Corpo(P); br, pn, eb, ep = c.lado(); lad = c.P[:, 0] < 0; m = corpo_mask & lad & (eb > .5)
pu = c.R[ib('handR')]; el = c.R[ib('foreR')]; e = (pu - el) / np.linalg.norm(pu - el); Jt = lambda b, q='head': J(c.P, f'{b}.{s}', q)
ac = Jt('finger2-1') - Jt('finger5-1'); z = -e; yv = np.cross(ac, e); yv -= z * (yv @ z); yv /= -np.linalg.norm(yv); M = np.stack([np.cross(yv, z), yv, z]); H = lambda p: (np.asarray(p) - pu) @ M.T
# ------------------------------------------------------------------ ossos: 0 antebraço, 1 mão, 2.. dedos (polegar, indicador, médio, anelar, mínimo) x 3
NB = 17; bi = lambda f, k: 2 + (f - 1) * 3 + k; PAI = [-1, 0] + [1 if k == 0 else bi(f, k - 1) for f in range(1, 6) for k in range(3)]
W = np.zeros((NV, NB))
for b, L in wj.items():
    if not b.endswith('.R') or not len(L): continue
    a = np.array(L); i = a[:, 0].astype(int); n = b[:-2]; q = re.match(r'finger(\d)-(\d)', n)
    if q: W[i, bi(int(q[1]), int(q[2]) - 1)] += a[:, 1]
    elif re.match('wrist|metacarpal', n): W[i, 1] += a[:, 1]
    else: W[i, 0] += a[:, 1]
W[W.sum(1) < 1e-6, 0] = 1; W /= W.sum(1, keepdims=True); X = H(c.P); Nn = c.N @ M.T
JO = np.zeros((NB, 3)); 
for f in range(1, 6):
    for k in range(3): JO[bi(f, k)] = H(Jt(f'finger{f}-{k + 1}'))
PT = np.array([H(Jt(f'finger{f}-3', 'tail')) for f in range(1, 6)]) # pontas
# eixo de dobra de cada junta (dobrar = para a palma) e, no polegar, um segundo eixo (atravessar a palma)
EX = np.zeros((NB, 3)); DOR = np.array([0, 1., 0]); un = lambda v: v / np.linalg.norm(v)
for f in range(1, 6):
    q = [JO[bi(f, k)] for k in range(3)] + [PT[f - 1]]
    pl = np.cross(q[2] - q[0], q[3] - q[0]) # plano natural do dedo já meio dobrado
    for k in range(3):
        d = un(q[k + 1] - q[k]); EX[bi(f, k)] = un(np.cross(d, -DOR)) if f > 1 else 0
# polegar: dobra em volta de um eixo quase paralelo ao dedo mínimo-indicador girado; medido pela unha
uh = m & (W[:, bi(1, 2)] > .9); dp = un(PT[0] - JO[bi(1, 2)]); 
nl = Nn[uh]; r_ = nl - (nl @ dp)[:, None] * dp; cov = X[uh] - X[uh].mean(0); cov -= (cov @ dp)[:, None] * dp; ev, evec = np.linalg.eigh(cov.T @ cov); chato = evec[:, 1] # menor espessura da ponta (fora o próprio eixo)
if chato @ np.array([0, 1, 0]) + chato @ np.array([-1, 0, 0]) < 0: chato = -chato # aponta para a unha
for k in range(3): d = un(([JO[bi(1, 1)], JO[bi(1, 2)], PT[0]][k]) - JO[bi(1, k)]); EX[bi(1, k)] = un(np.cross(d, -(chato - (chato @ d) * d)))
print('polegar: eixo', np.round(EX[bi(1, 2)], 2), 'unha', np.round(chato, 2)); print('juntas', np.round(JO[2:], 3).tolist())
def matriz(pose): # pose: 5 x [dobra1, dobra2, dobra3, abre(em volta das costas da mão), gira(em volta do próprio dedo)] em graus -> 17 matrizes 3x4
    B_ = [np.eye(4) for _ in range(NB)]
    for f in range(1, 6):
        a1, a2, a3, ab, tw = np.radians(pose[f - 1])
        for k, a in enumerate((a1, a2, a3)):
            b = bi(f, k); R = rot(EX[b], a)
            if k == 0: d = un(JO[bi(f, 1)] - JO[b]); R = rot(DOR, ab) @ rot(d, tw) @ R
            T_ = np.eye(4); T_[:3, :3] = R; T_[:3, 3] = JO[b] - R @ JO[b]; B_[b] = B_[PAI[b]] @ T_
    return np.stack(B_)
def pele_(X, W, pose): B_ = matriz(pose); Y = np.einsum('bij,vj->bvi', B_[:, :3, :3], X) + B_[:, None, :3, 3]; return np.einsum('vb,bvi->vi', W, Y)
# ------------------------------------------------------------------ fechar num cabo
hm = m & (W[:, 0] < .5); Xs, Ws, Ns = X[hm], W[hm], Nn[hm]; dono = Ws.argmax(1); FACE = (lambda f: f[hm[f].all(1)])(Q3); novo = -np.ones(NV, int); novo[np.where(hm)[0]] = np.arange(hm.sum()); FQ = novo[FACE]; FT = np.concatenate([FQ[:, [0, 1, 2]], FQ[:, [0, 2, 3]]])
def normais(Y): return nrm(Y, FQ)
INC = np.radians(13); EIXO = np.array([-np.cos(INC), 0, -np.sin(INC)]) # do mínimo para o indicador: o cabo atravessa a palma um pouco inclinado
palma = (dono == 1) & (Ns[:, 1] < -.35)
def dist(Y, C, A=EIXO): d = Y - C; return np.linalg.norm(d - (d @ A)[:, None] * A, axis=1)
RET = [0, 0, 0, 0, 0]
def adu(f): # junta os dedos: vira cada um para a direção de quem fecha perpendicular ao cabo
    d = JO[bi(f, 1)] - JO[bi(f, 0)]; alvo = np.array([np.sin(INC) * .55, 0, -np.cos(INC * .55)]); g = lambda v: np.arctan2(v[0], -v[2]); return np.degrees(g(d) - g(alvo))
AD = {f: adu(f) for f in (2, 3, 4, 5)}; print('junta dedos', {k: round(v, 1) for k, v in AD.items()})
def fecha_(r, zc=None, rel=None, ini=(), viz=None):
    zc = float(sys.argv[7]) if len(sys.argv) > 7 else .028
    mz = np.mean([JO[bi(f, 0)] for f in (2, 3, 4, 5)], 0); lx = mz[0]; C = np.array([lx, 0, mz[2] + zc]); yb = -.10
    for y in np.linspace(-.10, .02, 481): # sobe o cabo até encostar na palma
        C[1] = y
        if dist(Xs[palma], C).min() < r - .0012: break
        yb = y
    C[1] = yb; pose = [list(RET) for _ in range(5)]
    Yp, Np = Xs[dono == 1], Ns[dono == 1]; tp = cKDTree(Yp)
    for f in (2, 3, 4, 5): # fecha junta por junta, como uma mão de verdade: cada osso dobra até encostar no cabo (ou na palma)
        a = [0., 0., 0.]; LM = (84, 104, 72); di = []
        for k in range(3): # só o miolo de cada osso conta: na dobra da junta a carne se aperta
            j0, j1 = JO[bi(f, k)], (JO[bi(f, k + 1)] if k < 2 else PT[f - 1]); t_ = (Xs - j0) @ (j1 - j0) / ((j1 - j0) @ (j1 - j0)); di.append(np.where((dono == bi(f, k)) & (t_ > .30) & (t_ < (.80 if k < 2 else 2)))[0])
        q = np.concatenate(di); n0, n1 = len(di[0]), len(di[0]) + len(di[1]); Xf, Wf = Xs[q], Ws[q]
        def gap(a): # folga de cada osso: até o cabo e até a palma
            Y = pele_(Xf, Wf, [RET] * (f - 1) + [[*a, AD[f], 0]] + [RET] * (5 - f)); D = dist(Y, C) - r; t, j = tp.query(Y); sd = np.where(t < .014, ((Y - Yp[j]) * Np[j]).sum(1), .01); return D[:n0].min(), min(D[n0:n1].min(), sd[n0:n1].min() + .001), min(D[n1:].min(), sd[n1:].min())
        def dobra(a, k, x0, hi): # maior dobra sem entrar (do aberto para o fechado)
            a = list(a); u = x0
            for x in np.arange(x0, hi + .1, 3.):
                a[k] = x
                if gap(a)[k] < 0: break
                u = x
            else: return hi
            for x in np.arange(u, u + 3, .5):
                a[k] = x
                if gap(a)[k] < 0: return x - .5
            return u
        melhor = (1e9, None)
        for a1 in np.arange(8, 86, 6.) if viz is None else viz[f - 1][0] + np.arange(-9, 9.1, 3.):
            if gap([a1, 20, 10])[0] < -.0015: break
            a2 = dobra([a1, 0, 0], 1, 0, LM[1])
            if a2 <= 0 and gap([a1, 0, 0])[1] < 0: continue
            a3 = dobra([a1, a2, 0], 2, 0, min(LM[2], a2 * .8 + 8)); g = gap([a1, a2, a3]); no = max(0, g[0]) * .4 + max(0, g[1]) + max(0, g[2]) + (.02 if g[2] < -.002 else 0) + 4e-5 * abs(a1 - .75 * a2) + 6e-5 * max(0, 25 - a2) + 3e-5 * max(0, 15 - a3) + (0 if viz is None else 5e-5 * (abs(a2 - viz[f - 1][1]) + abs(a3 - viz[f - 1][2])))
            if no < melhor[0]: melhor = (no, [a1, a2, a3])
        a = melhor[1]
        pose[f - 1] = [*a, AD[f], 0]
    # polegar: encosta no cabo por cima do outro lado e deita sobre o indicador e o médio, sem entrar em nenhum
    Y0 = pele_(Xs, Ws, pose); N0 = normais(Y0); outros = np.isin(dono, [bi(f, k) for f in (2, 3, 4) for k in range(3)]); Yo, No = Y0[outros], N0[outros]; to = cKDTree(Yo); pol = np.isin(dono, [bi(1, k) for k in range(3)]); Xt, Wt, dt_ = Xs[pol], Ws[pol], dono[pol]
    pon = Y0[(dono == bi(2, 2)) | (dono == bi(3, 2))].mean(0); med = Y0[dono == bi(2, 1)].mean(0); pad = (Ns[pol] @ -chato > .5) & (dt_ == bi(1, 2)); perp = un(np.cross(EIXO, un(pon - C)))
    alv = C + un(np.array([0, -1., -.15]) - (np.array([0, -1., -.15]) @ EIXO) * EIXO) * (r + .009) + EIXO * ((JO[bi(2, 0)] - C) @ EIXO - .026); jt = lambda a, k: (matriz([list(a)] + [RET] * 4)[PAI[bi(1, k)]] @ np.append(JO[bi(1, k)], 1))[:3]
    def custo(a):
        Y = pele_(Xt, Wt, [list(a)] + [RET] * 4); D = dist(Y, C) - r; q, j = to.query(Y); sd = ((Y - Yo[j]) * No[j]).sum(1); sd = np.where(q < .012, sd, q); u = np.minimum(D, sd); ne = np.minimum(u + .0006, 0); E_ = 14 * (ne ** 2).max() + 40 * (ne ** 2).mean()
        E_ += 2 * max(0, u[dt_ == bi(1, 2)].min()) ** 2; k = Y[pad].mean(0); w = k - alv; E_ += .10 * w @ w; dirp = un(k - jt(a, 2)); E_ += 1.2e-5 * max(0, dirp @ EIXO) ** 2
        E_ += 2.5e-7 * ((a[0] / 40) ** 2 + ((a[1] - 25) / 30) ** 2 + ((a[2] - 30) / 30) ** 2 + (a[3] / 30) ** 2 + (a[4] / 25) ** 2); lm = sum(max(0, l - x) ** 2 + max(0, x - h) ** 2 for x, l, h in zip(a, (-30, -5, 0, -60, -55), (70, 75, 80, 60, 55))); return E_ * 1e6 + lm * .5
    best = min((minimize(custo, x0, method='Nelder-Mead', options=dict(maxiter=900, xatol=.05, fatol=1e-5, adaptive=True)) for x0 in (*ini, (20, 25, 25, 0, 0), (50, 8, 9, 54, 36), (58, 0, 0, 46, 29), (35, 30, 40, 20, 15), (35, 30, 40, -20, -15), (10, 40, 40, 30, 0), (10, 40, 40, -30, 0), (45, 20, 20, 40, 30), (45, 20, 20, -40, -30))), key=lambda o: o.fun); pose[0] = list(best.x); print('polegar', round(best.fun, 2))
    Y = pele_(Xs, Ws, pose); D = dist(Y, C) - r; pl = Y[pol]; q, j = to.query(pl); sd = np.where(q < .012, ((pl - Yo[j]) * No[j]).sum(1), q)
    print(f'r {r:.3f} centro {np.round(C, 4)} entra no cabo {-D.min() * 1000:.1f} mm; toca:', [round(float(D[dono == b].min() * 1000), 1) for b in range(1, NB)], 'polegar x dedos', round(float(sd.min() * 1000), 1), np.round(pose, 0).tolist(), flush=True); return C, pose, Y
def pinta(L, arq, w=420): # confere por seis lados: L = [(nome, Y, C, A, r)]
    from PIL import ImageDraw
    vis = [((0, 1, 0), (0, 0, -1)), ((0, -1, 0), (0, 0, -1)), ((-1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 1, 0)), ((0, 0, -1), (0, 1, 0)), ((0, .7, .7), (0, .7, -.7))]; T_ = Image.new('RGB', (w * len(vis), w * len(L))); g = np.random.default_rng(1)
    for l, (n, Y, C, A, r) in enumerate(L):
        a = Y[FT]; ar = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1); f = g.choice(len(FT), 260000, p=ar / ar.sum()); u, v = g.random((2, len(f))); k = u + v > 1; u[k] = 1 - u[k]; v[k] = 1 - v[k]; p = a[f, 0] * (1 - u - v)[:, None] + a[f, 1] * u[:, None] + a[f, 2] * v[:, None]; nn = normais(Y)[FT[f]].mean(1); nn /= np.linalg.norm(nn, axis=1, keepdims=True); co = np.where((dono[FT[f, 0]] >= 2)[:, None], [.95, .72, .58], [.85, .62, .50]); co = np.where((dono[FT[f, 0]] < 5)[:, None] & (dono[FT[f, 0]] >= 2)[:, None], [.75, .85, .62], co)
        A = un(A); x_ = un(np.cross(A, [0, 1, 0.1])); y_ = np.cross(A, x_); th = g.random(120000) * 6.283; h = g.uniform(-.10, .10, len(th)); cn = np.cos(th)[:, None] * x_ + np.sin(th)[:, None] * y_; p = np.concatenate([p, C + cn * r + h[:, None] * A]); nn = np.concatenate([nn, cn]); co = np.concatenate([co, np.full((len(th), 3), [.35, .45, .75])])
        for i, (d, up) in enumerate(vis):
            d = un(np.array(d, float)); up = un(np.array(up, float)); rx = np.cross(up, d); up = np.cross(d, rx); o = p - np.array([0, -.02, -.08]); u, v, q = o @ rx, o @ up, o @ d; X_ = (w / 2 + u * w / .24).astype(int); Y_ = (w / 2 - v * w / .24).astype(int); ok = (X_ >= 0) & (X_ < w) & (Y_ >= 0) & (Y_ < w); od = np.argsort(q[ok]); im = np.zeros((w, w, 3)); lz = np.clip(nn @ un(d + up * .5 + rx * .3), .12, 1)[:, None]; im[Y_[ok][od], X_[ok][od]] = (co * lz)[ok][od]; T_.paste(Image.fromarray((im * 255).astype(np.uint8)), (i * w, l * w))
        ImageDraw.Draw(T_).text((6, l * w + 6), n, fill=(255, 255, 0))
    T_.save(arq)
if len(sys.argv) > 6: # teste rápido: maos.py ... previa.png r1,r2 [recuo do cabo]
    L = []
    for r in map(float, sys.argv[6].split(',')): C, pose, Y = fecha_(r); L.append((f'{r}', Y, C, EIXO, r))
    pinta(L, sys.argv[5]); sys.exit()
# ------------------------------------------------------------------ tabela de pegadas e gancho da corda do arco
RS = [.0185, .0160, .0135, .0115, .0210, .0240, .0300]
def tabela(inc): # inc: quanto o cabo atravessa a palma inclinado (reto para bater; deitado na palma para espetar)
    global INC, EIXO, AD; INC = np.radians(inc); EIXO = np.array([-np.cos(INC), 0, -np.sin(INC)]); AD = {f: adu(f) for f in (2, 3, 4, 5)}; TB = {}; L = []
    for r in RS: vz_ = TB[min(TB, key=lambda q: abs(q - r))][1] if TB else None; C, pose, Y = fecha_(r, ini=[vz_[0]] if TB else (), viz=vz_); TB[r] = (C, pose); L.append((f'{inc} / {r}', Y, C, EIXO, r))
    return TB, L, EIXO
if len(sys.argv) > 5 and sys.argv[5] in ('13', '34'): import pickle; pickle.dump(tabela(int(sys.argv[5])), open(f'{OUT}/pega{sys.argv[5]}.pkl', 'wb')); sys.exit() # em partes, para rodar junto: maos.py ... 13 & maos.py ... 34, depois maos.py ... previa.png
import pickle, os; (TB, L, EI1), (TB2, L2, EI2) = [pickle.load(open(f'{OUT}/pega{k}.pkl', 'rb')) if os.path.exists(f'{OUT}/pega{k}.pkl') else tabela(k) for k in (13, 34)]; INC = np.radians(13); AD = {f: adu(f) for f in (2, 3, 4, 5)}; L = L + L2
GAN = [[28, 20, 30, 34, 10], [4, 52, 34, AD[2] * .45, 0], [8, 56, 36, AD[3], 0], [16, 54, 36, AD[4], 0], [38, 58, 38, AD[5], 0]]
def pos_(pose, f, k): B_ = matriz(pose); return (B_[bi(f, k)] @ np.append(JO[bi(f, k)], 1))[:3]
def ponta(pose, f): B_ = matriz(pose); return (B_[bi(f, 2)] @ np.append(PT[f - 1], 1))[:3]
CG, DG = np.mean([(lambda a, b, d: np.stack([b, un((a + d) / 2 - b)]))(pos_(GAN, f, 1), pos_(GAN, f, 2), ponta(GAN, f)) for f in (2, 3, 4)], 0); AG = un(pos_(GAN, 2, 2) - pos_(GAN, 4, 2)); YG = pele_(Xs, Ws, GAN); mg = np.isin(dono, [bi(f, k) for f in (2, 3, 4) for k in (1, 2)])
while dist(YG[mg], CG, AG).min() < .0012: CG = CG + DG * .0005
print('gancho', np.round(CG, 4), np.round(AG, 3)); L.append(('corda', YG, CG, AG, .002))
if len(sys.argv) > 5: pinta(L, sys.argv[5], 300)
lst = lambda a, n=4: np.round(np.asarray(a, float), n).tolist()
open(AQ + '/../codigo/pegadas.js', 'w').write('// Feito por tools/maos.py: como os dedos fecham em cada grossura de cabo. Ossos: 0 antebraço, 1 mão, 2.. = 5 dedos (polegar primeiro) x 3\n' + 'export const JUNTA = ' + json.dumps(lst(JO)) + ', EIXO = ' + json.dumps(lst(EX)) + ', PAI = ' + json.dumps(PAI) + ', PONTA = ' + json.dumps(lst(PT)) + ', CABO = ' + json.dumps([lst(EI1), lst(EI2)]) + ';\n// [raio do cabo, centro do cabo na mão, dobras de cada dedo: 3 juntas, abre, gira, e os mesmos dois para o cabo deitado na palma]\nexport const PEGA = [\n' + ',\n'.join('  ' + json.dumps([r, lst(TB[r][0]), lst(TB[r][1], 1), lst(TB2[r][0]), lst(TB2[r][1], 1)]) for r in sorted(RS)) + '];\nexport const GANCHO = ' + json.dumps([lst(CG), lst(AG), lst(GAN, 1)]) + ';\n')
# ------------------------------------------------------------------ malha: pele, braçadeira de couro e manga, com a cor assada
W0 = W; c.L = []; c.pele(m & (br > .80), pele_m, lambda p, n, q: q * [.96, .92, .9] * lim(1 + ruido(p, 60, 4) * .22)[:, None], 1250)
c.casca(m & (br > .56) & (br < .955), .010, lambda p, n, q: (lambda t: np.where(((t > .955) | (np.abs(t - .80) < .02))[:, None], np.array([.30, .21, .13]) * .8, tri3(plan, p, n, 5) * [1.05, .82, .62] * lim(1.05 - .6 * (np.abs((t * 14) % 1 - .5) < .06))[:, None]))((np.linalg.norm(p - el, axis=1) / np.linalg.norm(pu - el)) * .5 + .5), 150, 2)
c.casca(m & (br > .30) & (br < .72), .021, lambda p, n, q: tri3(pano, p, n, 4) * [.70, .62, .55] * lim(1 + ruido(p, 50, 8) * .4)[:, None], 90, 3, lambda Z: Z + c.N * (ruido(c.P, 45, 6) * .006)[:, None])
c.fecha('maov', 1.2, .95, pag=2); SAI['maov.v'] = (SAI['maov.v'] - pu) @ M.T; SAI['maov.r'] = JO; v_ = SAI['maov.v']; k_ = v_[:, 2] > .20; print('braço até', v_[:, 2].max()); v_[k_, 2] = .20 + (v_[k_, 2] - .20) * (.58 / (v_[:, 2].max() - .20)) # a manga continua até o ombro: com o braço esticado a ponta aparecia
g_ = dict(np.load(f'{OUT}/gente.npz')); g_.update(SAI); np.savez(f'{OUT}/gente.npz', **g_); a = dict(np.load(f'{OUT}/tex.npz')); a.update(TEX); np.savez(f'{OUT}/tex.npz', **a)
