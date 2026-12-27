# Movimento de gente de verdade: lê capturas (BVH da CMU) e os golpes da KayKit (GLB) e passa tudo para os 19 ossos do jogo.
#   /usr/bin/python3 -I movimento.py <pasta dos .bvh> <personagem .glb> <saída> <pasta dos .glb do mesh2motion, já abertos por descompacta.cjs>   -> dados/mov.bin (Int16) e dados/mov.json
# Cada quadro tem 52 números: os 45 da pose (gente.js) + [ponta do pé E, pé D (inclinação, graus), giro do pé E, D] + direção da arma no corpo todo (3).
# Fontes: mocap.cs.cmu.edu (uso livre) KayKit Adventurers, de Kay Lousberg (CC0), e mesh2motion, de Scott Petrovic (CC0): quase todos os golpes, quedas e andares de morto-vivo. Ver CREDITOS.
import sys, json, struct, re
import numpy as np
G = np.pi / 180
def rx(a): c, s = np.cos(a), np.sin(a); z = np.zeros_like(a); o = z + 1; return np.stack([o, z, z, z, c, -s, z, s, c], -1).reshape(*a.shape, 3, 3)
def ry(a): c, s = np.cos(a), np.sin(a); z = np.zeros_like(a); o = z + 1; return np.stack([c, z, s, z, o, z, -s, z, c], -1).reshape(*a.shape, 3, 3)
def rz(a): c, s = np.cos(a), np.sin(a); z = np.zeros_like(a); o = z + 1; return np.stack([c, -s, z, s, c, z, z, z, o], -1).reshape(*a.shape, 3, 3)
def yxz(M): # matriz -> graus na ordem YXZ (x, y, z)
    x = np.arcsin(np.clip(-M[..., 1, 2], -1, 1)); y = np.arctan2(M[..., 0, 2], M[..., 2, 2]); z = np.arctan2(M[..., 1, 0], M[..., 1, 1]); return np.stack([x, y, z], -1) / G
def bvh(f):
    L = open(f, encoding='latin1').read(); H, M = L.split('MOTION'); nome, pai, off, can, pilha = [], [], [], [], []; fim = 0
    for l in H.split('\n'):
        w = l.split()
        if not w: continue
        if w[0] in ('ROOT', 'JOINT'): nome.append(w[1]); pai.append(pilha[-1] if pilha else -1); at = len(nome) - 1
        elif w[0] == 'End': nome.append(nome[at] + '_fim'); pai.append(pilha[-1]); at = len(nome) - 1; can.append((at, []))
        elif w[0] == '{': pilha.append(at)
        elif w[0] == '}': pilha.pop()
        elif w[0] == 'OFFSET': off.append([float(x) for x in w[1:4]])
        elif w[0] == 'CHANNELS': can.append((at, w[2:]))
    m = M.split('\n'); dt = float(re.search(r'Frame Time:\s*([\d.eE+-]+)', M).group(1)); D = np.array([[float(x) for x in l.split()] for l in m if l.strip() and l.strip()[0] in '-0123456789'])
    can = dict(can); off = np.array(off); n = len(D); P = np.zeros((n, len(nome), 3)); R = np.zeros((n, len(nome), 3, 3)); k = 0
    for i, _ in enumerate(nome):
        r = np.broadcast_to(np.eye(3), (n, 3, 3)); t = np.broadcast_to(off[i], (n, 3)).copy()
        for c in can.get(i, []):
            v = D[:, k]; k += 1
            if c.endswith('position'): t[:, 'XYZ'.index(c[0])] = v
            else: r = r @ {'X': rx, 'Y': ry, 'Z': rz}[c[0]](v * G)
        if pai[i] < 0: P[:, i] = t; R[:, i] = r
        else: q = pai[i]; P[:, i] = P[:, q] + np.einsum('nij,nj->ni', R[:, q], t); R[:, i] = R[:, q] @ r
    return dict(nome=nome, P=P[1:], R=R[1:], fps=1 / dt) # o quadro 0 é a pose em T
def glb(f):
    b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20 + n]); B = b[28 + n:]
    def ac(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; k = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); return np.frombuffer(B, '<f4', a['count'] * k, o).reshape(-1, k).astype(float)
    N = j['nodes']; pai = [-1] * len(N)
    for i, x in enumerate(N):
        for c in x.get('children', []): pai[c] = i
    def qm(q): x, y, z, w = np.moveaxis(q, -1, 0); return np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)], -1).reshape(*q.shape[:-1], 3, 3)
    def toca(anim, fps=60):
        tr = {}; T = 0
        if anim:
            a = next(a for a in j['animations'] if a['name'] == anim)
            for c in a['channels']: s = a['samplers'][c['sampler']]; t = ac(s['input'])[:, 0]; T = max(T, t[-1]); tr[(c['target']['node'], c['target']['path'])] = (t, ac(s['output']))
        n = max(1, int(round(T * fps)) + 1); ts = np.arange(n) / fps; P = np.zeros((n, len(N), 3)); R = np.zeros((n, len(N), 3, 3)); ok = set()
        def amo(i, k, d):
            if (i, k) not in tr: return np.broadcast_to(np.array(d, float), (n, len(d)))
            t, v = tr[(i, k)]
            if k == 'rotation':
                v = v.copy()
                for q in range(1, len(v)):
                    if v[q] @ v[q - 1] < 0: v[q] *= -1
            o = np.stack([np.interp(ts, t, v[:, c]) for c in range(v.shape[1])], -1); return o / np.linalg.norm(o, axis=-1, keepdims=True) if k == 'rotation' else o
        def faz(i):
            if i in ok: return
            t = amo(i, 'translation', N[i].get('translation', [0, 0, 0])); r = qm(amo(i, 'rotation', N[i].get('rotation', [0, 0, 0, 1]))); q = pai[i]
            if q < 0: P[:, i] = t; R[:, i] = r
            else: faz(q); P[:, i] = P[:, q] + np.einsum('nij,nj->ni', R[:, q], t); R[:, i] = R[:, q] @ r
            ok.add(i)
        for i in range(len(N)): faz(i)
        return dict(nome=[x.get('name', '') for x in N], P=P, R=R, fps=fps)
    return toca
def quadros(P, R, ix, alto, giro, arma=None, base=None):
    """P, R no mundo -> tabela n x 52 olhando para +z. ix = nomes dos ossos; giro = rumo do corpo em cada quadro; base = rotações na pose neutra"""
    n = len(P); Y = ry(-giro); p = lambda k: np.einsum('nij,nj->ni', Y, P[:, ix[k]]); r = lambda k: Y @ R[:, ix[k]] @ (base[k].T if base else np.eye(3)); o = np.zeros((n, 52)); g0, g1, g2, g4 = r('bacia'), r('lombar'), r('peito'), r('cabeca'); T_ = lambda a, b: np.swapaxes(a, -1, -2) @ b
    h = p('bacia'); o[:, 0:3] = h / alto; o[:, 3:6] = yxz(g0); o[:, 6:9] = yxz(T_(g0, g1)); o[:, 9:12] = yxz(T_(g1, g2)); o[:, 12:15] = yxz(T_(g2, g4))
    def d(a, b, g, i, s): v = p(b) - p(a); v /= np.linalg.norm(v, axis=-1, keepdims=True); v = np.einsum('nji,nj->ni', g, v); v[:, 0] *= s; o[:, i:i + 3] = v
    d('oE', 'cE', g2, 15, 1); d('cE', 'mE', g2, 18, 1); d('oD', 'cD', g2, 21, -1); d('cD', 'mD', g2, 24, -1); d('qE', 'jE', g0, 27, 1); d('jE', 'tE', g0, 30, 1); d('qD', 'jD', g0, 33, -1); d('jD', 'tD', g0, 36, -1)
    for k, (a, b) in enumerate((('tE', 'pE'), ('tD', 'pD'))):
        v = p(b) - p(a); o[:, 45 + k] = np.arctan2(-v[:, 1], np.hypot(v[:, 0], v[:, 2])) / G; o[:, 47 + k] = np.arctan2(v[:, 0], v[:, 2]) / G
    if arma is not None: o[:, 49:52] = np.einsum('nij,nj->ni', Y, arma)
    return o
CMU = dict(bacia='Hips', lombar='Spine', peito='Spine1', cabeca='Head', oE='LeftArm', cE='LeftForeArm', mE='LeftHand', oD='RightArm', cD='RightForeArm', mD='RightHand', qE='LeftUpLeg', jE='LeftLeg', tE='LeftFoot', pE='LeftToeBase', qD='RightUpLeg', jD='RightLeg', tD='RightFoot', pD='RightToeBase')
KAY = dict(bacia='hips', lombar='spine', peito='chest', cabeca='head', oE='upperarm.l', cE='lowerarm.l', mE='wrist.l', oD='upperarm.r', cD='lowerarm.r', mD='wrist.r', qE='upperleg.l', jE='lowerleg.l', tE='foot.l', pE='toes.l', qD='upperleg.r', jD='lowerleg.r', tD='foot.r', pD='toes.r')
suaviza = lambda x, k: np.stack([np.convolve(np.pad(x[:, i], k, 'edge'), np.ones(2 * k + 1) / (2 * k + 1), 'valid') for i in range(x.shape[1])], -1)
def ciclo(f, n=32, tras=0):
    """acha a melhor passada completa do trecho e devolve n quadros que se emendam + quanto anda por ciclo (em pernas)"""
    m = bvh(f); ix = {k: m['nome'].index(v) for k, v in CMU.items()}; P, R, fps = m['P'], m['R'], m['fps']; per = np.linalg.norm(P[0, ix['qE']] - P[0, ix['jE']]) + np.linalg.norm(P[0, ix['jE']] - P[0, ix['tE']]); H = suaviza(P[:, ix['bacia']], int(fps * .5)); v = np.gradient(H, axis=0) * fps; rumo = np.unwrap(np.arctan2(v[:, 0], v[:, 2])); vel = np.hypot(v[:, 0], v[:, 2])
    fr = np.stack([np.sin(rumo), np.cos(rumo)], -1); a = ((P[:, ix['tE']] - P[:, ix['tD']])[:, [0, 2]] * fr).sum(-1); a = suaviza(a[:, None], int(fps * .05))[:, 0]; pk = [i for i in range(2, len(a) - 2) if a[i] > a[i - 1] and a[i] >= a[i + 1] and a[i] > .12 * per and vel[i] > .15 * per]; J = []
    for i in pk:
        if J and i - J[-1] < fps * .45: J[-1] = i if a[i] > a[J[-1]] else J[-1]
        else: J.append(i)
    mel = None
    for i, k in zip(J, J[1:]):
        if not fps * .5 < k - i < fps * 3 or k + 2 >= len(P): continue
        vr = rumo[i:k].max() - rumo[i:k].min(); g = np.full(len(P), 0.) + np.arctan2(H[k, 0] - H[i, 0], H[k, 2] - H[i, 2]) + np.pi * tras; q = quadros(P[[i, k]], R[[i, k]], ix, per, g[[i, k]]); e = np.abs(q[0, 3:15] - q[1, 3:15]).mean() / 8 + np.abs(q[0, 15:39] - q[1, 15:39]).mean() * 6 + vr * 1.5
        if mel is None or e < mel[0]: mel = (e, i, k, g)
    if mel is None: raise SystemExit('sem passada em ' + f)
    e, i, k, g = mel; b = int(min(fps * .15, i, len(P) - 1 - k)); q = quadros(P, R, ix, per, g)[i - b:k + b + 1]; dz = q[-1 - b, 2] - q[b, 2]; dx = q[-1 - b, 0] - q[b, 0]; L = k - i; u = np.arange(len(q)) - b; q[:, 2] -= dz * u / L; q[:, 0] -= dx * u / L; c = q[b:b + L + 1].copy() # emenda: a diferença entre fim e começo se espalha pela passada inteira
    va = np.linalg.norm(np.gradient(P, axis=0)[i:k + 1], axis=-1) * fps; vm = np.hypot(dz, dx) * per / (L / fps); ch = np.stack([suaviza((va[:, ix[t]] < .45 * vm)[:, None].astype(float), 2)[:, 0] for t in ('pE', 'pD')], -1) # ponta do pé parada no chão
    al = np.minimum(P[i:k + 1, ix['tE'], 1], P[i:k + 1, ix['tD'], 1]); pt = np.minimum(P[i:k + 1, ix['pE'], 1], P[i:k + 1, ix['pD'], 1]); voo = np.maximum(0, pt - np.percentile(pt, 20) - .02 * per) / per # quanto os dois pés saem do chão (corrida)
    d = c[-1] - c[0]; c -= d * (np.arange(L + 1) / L - .5)[:, None]; t = np.linspace(0, L, n, endpoint=False); o = np.stack([np.interp(t, np.arange(L + 1), c[:, i]) for i in range(52)], -1); o[:, 49] = np.interp(t, np.arange(L + 1), voo); o[:, 47:49] = np.stack([np.interp(t, np.arange(L + 1), ch[:, z]) for z in (0, 1)], -1) > .5; o[:, 45] -= np.median(o[o[:, 47] > 0, 45]); o[:, 46] -= np.median(o[o[:, 48] > 0, 46]); o[:, 0] -= o[:, 0].mean(); o[:, 2] -= o[:, 2].mean(); return o, float(np.hypot(dz, dx)), L / fps, e
def parado(f, t0, seg, fps=10):
    """gente esperando: pedaço longo que se emenda, só o que muda em relação à média"""
    m = bvh(f); ix = {k: m['nome'].index(v) for k, v in CMU.items()}; P, R, F = m['P'], m['R'], m['fps']; per = np.linalg.norm(P[0, ix['qE']] - P[0, ix['jE']]) + np.linalg.norm(P[0, ix['jE']] - P[0, ix['tE']]); a, L = int(t0 * F), int(seg * F); a = min(a, max(0, len(P) - L - 1)); L = min(L, len(P) - 1 - a); f = P[a:a + L, ix['pE']] - P[a:a + L, ix['tE']] + P[a:a + L, ix['pD']] - P[a:a + L, ix['tD']]; g = np.full(len(P), np.arctan2(f[:, 0].mean(), f[:, 2].mean())); q = quadros(P, R, ix, per, g)[a:a + L + 1]; w = int(F * .8); x = np.linspace(0, 1, w)[:, None]; x = x * x * (3 - 2 * x); c = q[:-w].copy(); c[:w] = q[-w:] * (1 - x) + c[:w] * x; n = int(len(c) / F * fps); t = np.linspace(0, len(c), n, endpoint=False); o = np.stack([np.interp(t, np.arange(len(c)), c[:, i]) for i in range(52)], -1); return o
ANDA = dict(normal='16_31', forte='137_42', macho='91_33', curvado='142_05', manco='142_12', bebado='137_16', pesado='17_05', dama='137_24', corre='35_17', investe='127_03', atras='136_25')
ESPERA = dict(e_forte='137_41', e_velho='137_32', e_bebado='137_15', e_dama='137_23', e_normal='137_28')
GOLPE = dict(fura1='1H_Melee_Attack_Stab')
OUTRO = dict(dorB='Hit_B', caiB='Death_B')
UE = dict(bacia='pelvis', lombar='spine_01', peito='spine_03', cabeca='head', oE='upperarm_l', cE='lowerarm_l', mE='hand_l', oD='upperarm_r', cD='lowerarm_r', mD='hand_r', qE='thigh_l', jE='calf_l', tE='foot_l', pE='ball_l', qD='thigh_r', jD='calf_r', tD='foot_r', pD='ball_r')
# golpes de corpo inteiro: arquivos emendados + quadros (a 60 por segundo) em que termina de carregar, em que a arma chega na frente e em que ela para; o 4º número corta o fim
M2G = dict(espA=(['sword-regular-a', 'sword-regular-a-rec'], 11, 16, 20, 0), espB=(['sword-regular-b', 'sword-regular-b-rec'], 11, 16, 20, 0), espC=(['sword-regular-c'], 35, 39, 45, 0), esp=(['sword-attack'], 26, 32, 38, 60), varre2=(['two-handed-horizontal-swing'], 22, 35, 42, 0), lenha2=(['chop-wood'], 1, 17, 23, 0), marra2=(['two-handed-overhead-slam'], 29, 41, 48, 0), pica2=(['mining'], 47, 66, 70, 0), lanca2=(['spear-thrust'], 14, 27, 32, 60))
M2C = dict(caiA='death-a', caiC='death-c', caiD='death-d', u_ergue='laytoidle')
M2A = dict(zumbi='zombie-walk', zumbi2='zombie-walk-2', zumbi3='zombie-walk-3', grande='walk-large', c_haste='polearm-run', c_ombro='run-anime')
# laços do corpo inteiro, no lugar: sem fôlego, ferido, tonto, invocando
M2L = dict(l_ferido='idle-hurt', l_tonto='dizzy', l_magia='spell-simple-idle', l_curva='zombie-idle')
def nome1(f): b = open(f, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n])['animations'][0]['name']
class Mesh2:
    def __init__(s, pasta): s.A = pasta; s.r = s.le('rest-pose'); r = s.r; s.ix = {k: r['nome'].index(v) for k, v in UE.items()}; s.base = {k: r['R'][0, i] for k, i in s.ix.items()}; P = r['P'][0]; s.per = np.linalg.norm(P[s.ix['qE']] - P[s.ix['jE']]) + np.linalg.norm(P[s.ix['jE']] - P[s.ix['tE']]); s.alt = P[s.ix['bacia']] / s.per; s.pe0 = s.q(r)[0, 45]
    def le(s, k): f = f'{s.A}/{k}.glb'; return glb(f)(nome1(f))
    def q(s, m): # a arma sai do punho fechado: do mindinho para o indicador, um pouco para a frente
        P, n = m['P'], m['nome']; un = lambda v: v / np.linalg.norm(v, axis=-1, keepdims=True); g = un(P[:, n.index('index_01_r')] - P[:, n.index('pinky_01_r')]); f = un(P[:, n.index('middle_01_r')] - P[:, n.index('hand_r')]); ix = {k: n.index(v) for k, v in UE.items()}; return quadros(P, m['R'], ix, s.per, np.zeros(len(P)), un(g + .25 * f), s.base)
    def golpe(s, k): q = np.concatenate([s.q(s.le(a))[i > 0:] for i, a in enumerate(k)]); q[:, 0:3] -= s.alt; q[:, 45:47] -= s.pe0; return q
    def anda(s, k, n=32): # anda sem sair do lugar: o pé apoiado corre para trás; a velocidade dele diz o tamanho da passada
        m = s.le(k); q = s.q(m); P = m['P'][:-1]; q = q[:-1]; N_ = len(q); ch = []; vs = []
        for e, t in (('tE', 'pE'), ('tD', 'pD')): z = P[:, s.ix[t], 2]; y = P[:, s.ix[t], 1]; v = (np.roll(z, -1) - np.roll(z, 1)) * 30; c = (y < y.min() + .05 * s.per) & (v < 0); ch.append(c); vs.append(v[c])
        v = -np.median(np.concatenate(vs)); L = v * N_ / 60 / s.per; pt = np.minimum(P[:, s.ix['pE'], 1], P[:, s.ix['pD'], 1]); q[:, 49] = np.maximum(0, pt - np.percentile(pt, 20) - .02) / s.per; q[:, 47] = ch[0]; q[:, 48] = ch[1]; t = np.linspace(0, N_, n, endpoint=False); C = np.concatenate([q, q[:1]]); o = np.stack([np.interp(t, np.arange(N_ + 1), C[:, i]) for i in range(52)], -1); o[:, 47:49] = o[:, 47:49] > .5
        for i in (45, 46): o[:, i] -= np.median(o[o[:, i + 2] > 0, i])
        o[:, 0] -= o[:, 0].mean(); o[:, 2] -= o[:, 2].mean(); return o, float(L), N_ / 60
def marca(m, h, q, nome): # quando o corpo termina de carregar, quando a arma chega na frente e quando ela para
    pt = m['P'][:, h] + m['R'][:, h] @ np.array([0, .9, 0]); v = np.linalg.norm(np.gradient(pt, axis=0), axis=-1); a = q[:, 49:52]; n = len(v); i0 = int(n * .22); pk = i0 + int(v[i0:].argmax()); w = pk
    while w > 0 and v[w] > .16 * v[pk]: w -= 1
    f = pk
    while f < n - 1 and v[f] > .20 * v[pk]: f += 1
    if nome.startswith(('corta', 'diag', 'gira')): y = np.arctan2(a[:, 0], a[:, 2]); c = next((i for i in range(w + 1, f + 1) if abs(y[i]) < .9 and a[i, 2] > .4), pk)
    else: c = f
    return [round(x / 60, 3) for x in (w, max(c, w + 3), max(f, c + 1))]
# ---- só acrescenta movimentos do mesh2motion aos que já existem:  python3 -I movimento.py --junta <pasta dos .glb abertos> <dados>
M2X = dict(dorC=['hit-chest'], dorE=['hit-head'], esq=['dodge-back'], dorF=['idle-shield-break'], desliza=['slide-start', 'slide', 'slide-exit'], flutua=['levitate-idle'], jorra=['two-hand-blast'], explode=['power-burst'], magia1=['spell-simple-shoot'])
def junta(U, S):
    m2 = Mesh2(U); J = json.load(open(S + '/mov.json')); b = np.fromfile(S + '/mov.bin', '<i2').reshape(-1, 52); J = {k: v for k, v in J.items() if k not in M2X}; n0 = max(v['i'] + v['n'] for v in J.values()); D = [b[:n0]]
    for k, f in M2X.items():
        q = m2.golpe(f)[::2]; 
        if k == 'desliza': q = np.concatenate([q[:20], q[25:]]); q[:, 1] = np.maximum(q[:, 1], -.86) # o primeiro trecho termina se levantando: corta; e o corpo do Banhista é largo, não pode afundar no piso
        q[:, 3:15] = np.unwrap(q[:, 3:15] * G, axis=0) / G; q[:, 45:47] = np.clip(q[:, 45:47], -89, 89); E = np.full(52, 9000.); E[3:15] = 50; E[39:47] = 50; E[47:49] = 1; J[k] = dict(i=n0, n=len(q), f=30); n0 += len(q); D.append(np.round(q * E).clip(-32767, 32767).astype('<i2')); print(k, len(q) / 30, 'raiz', q[:, 0:3].min(0).round(2), q[:, 0:3].max(0).round(2))
    np.concatenate(D).tofile(S + '/mov.bin'); json.dump(J, open(S + '/mov.json', 'w'), separators=(',', ':'))
if __name__ == '__main__' and '--junta' in sys.argv: junta(sys.argv[2], sys.argv[3])
elif __name__ == '__main__':
    B, K, S, U = sys.argv[1:5]; D, J, n0 = [], {}, 0
    def poe(nome, q, **o):
        global n0
        q = q.copy(); q[:, 3:15] = np.unwrap(q[:, 3:15] * G, axis=0) / G
        for i in range(1, len(q) - 1): # quadro estragado na fonte: destoa dos dois vizinhos, que combinam entre si
            viz = np.abs(q[i + 1, 3:15] - q[i - 1, 3:15]).max(); fora = np.abs(q[i, 3:15] - (q[i + 1, 3:15] + q[i - 1, 3:15]) / 2).max()
            if fora > 15 and fora > 2.5 * viz: print('quadro refeito', nome, i, round(float(fora)), round(float(viz))); q[i] = (q[i + 1] + q[i - 1]) / 2
        q[:, 45:47] = np.clip(q[:, 45:47], -89, 89); E = np.full(52, 9000.); E[3:15] = 50; E[39:47] = 50; E[47:49] = 1; J[nome] = dict(i=n0, n=len(q), **o); n0 += len(q); D.append(np.round(q * E).clip(-32767, 32767).astype('<i2'))
    for k, f in ANDA.items(): q, L, t, e = ciclo(f'{B}/{f}.bvh', tras=k == 'atras'); poe(k, q, L=round(L, 3), t=round(t, 3)); print(k, round(L, 2), round(t, 2), 'chão', q[:, 47].mean().round(2), q[:, 48].mean().round(2))
    for k, f in ESPERA.items():
        q = parado(f'{B}/{f}.bvh', 1.5, 9); q[:, 0:3] -= q[:, 0:3].mean(0); poe(k, q, f=10); print(k, len(q), 'balanço', np.ptp(q[:, 0]).round(2), q[:, 3:15].std(0).round(1))
    kk = glb(K); t = kk('T-Pose'); ix = {k: t['nome'].index(v) for k, v in KAY.items()}; h = t['nome'].index('handslot.r'); base = {k: t['R'][0, ix[k]] for k in ix}; per = np.linalg.norm(t['P'][0, ix['qE']] - t['P'][0, ix['tE']]); alt = t['P'][0, ix['bacia']] / per; pe0 = quadros(t['P'], t['R'], ix, per, np.zeros(1))[0, 45]
    for k, a in {**GOLPE, **OUTRO}.items():
        m = kk(a); q = quadros(m['P'], m['R'], ix, per, np.zeros(len(m['P'])), m['R'][:, h] @ np.array([0, 1, 0]), base); q[:, 0:3] -= alt; q[:, 45:47] -= pe0; o = dict(m=marca(m, h, q, k)) if k in GOLPE else {}; print(k, len(q) / 60, o, 'raiz', q[:, 0:3].min(0).round(2), q[:, 0:3].max(0).round(2), 'arma no alvo', q[int(o['m'][1] * 60), 49:52].round(2) if o else ''); poe(k, q[::2], f=30, **o)
    m2 = Mesh2(U)
    for k, f in M2A.items(): q, L, t = m2.anda(f); poe(k, q, L=round(L, 3), t=round(t, 3)); print(k, round(L, 2), round(t, 2), 'chão', q[:, 47].mean().round(2), q[:, 48].mean().round(2))
    for k, (f, a, b, c, fim) in M2G.items(): q = m2.golpe(f); q = q[:fim or None]; q = np.concatenate([q[56:], q[:56]]) if k == 'pica2' else q; print(k, len(q) / 60, 'arma no alvo', q[b, 49:52].round(2), 'raiz', q[:, 0:3].min(0).round(2), q[:, 0:3].max(0).round(2)); poe(k, q[::2], f=30, m=[round(x / 60, 3) for x in (a, b, c)])
    for k, f in M2L.items(): q = m2.golpe([f]); print(k, len(q) / 60); poe(k, q[:-1:4], f=15)
    for k, f in M2C.items(): q = m2.golpe([f]); print(k, len(q) / 60); poe(k, q[::3], f=20)
    np.concatenate(D).tofile(S + '.bin'); json.dump(J, open(S + '.json', 'w'), separators=(',', ':')); print(n0, 'quadros')
