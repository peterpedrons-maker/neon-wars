# AVALIADOR DE ANIMAÇÕES, 2ª parte: lê o que avalia.cjs gravou e dá nota de 0 a 100 a cada ação, com o motivo e o instante do pior quadro.
#   python3 avalia.py <pasta> [tipo,tipo] [--tudo]     usa tools/corpus.npz (feito por corpus.py). Elenco inteiro: compara com avalia_ref.json (a última versão aprovada) e só diz APROVADO se não piorou.
#   --guarda grava a avaliação atual como a nova referência. A nota de uma mesma ação varia uns 10 pontos de uma vez para outra (o inimigo parte de outro passo).
# Critérios (limites medidos nas próprias gravações de gente de verdade):
#   perna    uma perna (com o tronco) longe de qualquer pose gravada     atras    os dois pés atrás do corpo, arrastados     cruza    pernas trançadas     cai   corpo sem apoio ao sentir dor
#   pose     pernas+tronco ou braços+tronco longe de qualquer pose gravada      joelho   dobra além do possível        malha   pele esticada ou amassada
#   agacha   quadril baixo demais para quem está de pé                          apoio    corpo fora dos pés            pé      pé apoiado que escorrega
#   arma     arma dentro do próprio corpo                                       mão      cabo de duas mãos com a mão esquerda solta perto dele
#   chao     arma enterrada no chão (o cabo e os galhos dela, medidos pela própria forma)
#   tronco   corpo dobrado demais num golpe (a coluna passa de deitada para quem está de pé)      costas   bate de costas para o alvo       nada     a ação pedida não aconteceu
#   pendura  parado, tonto ou cansado com uma perna no ar (nem o pé nem o joelho dela tocam o chão)
#   braço    braço dentro do tronco ou da cabeça                                tranco   junta que pula de um quadro ao outro      foto    corpo parado no meio da ação
import sys, json, os, glob, numpy as np
from scipy.spatial import cKDTree
A = [a for a in sys.argv[1:] if not a.startswith('--')]; P = A[0] if A and __name__ == '__main__' else os.environ.get('CORPUS', '.'); quais = A[1].split(',') if len(A) > 1 else None; TUDO = '--tudo' in sys.argv
C = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corpus.npz')); X = C['X'].astype(float); NC = C['N']; import re; bom_ = np.array([not re.search('jump|air|dash|rise|knockback|land-three|kick|dodge|help|power', n) for n in NC]); X = X[bom_] # corpo no ar, caindo, arremessado ou chutando não serve de modelo para quem está de pé (era por aqui que pose torta passava)
GP, GB = [0, 6, 7, 8, 9], [0, 2, 3, 4, 5]
TE, TD = cKDTree(X[:, [0, 6, 7]].reshape(len(X), -1)), cKDTree(X[:, [0, 8, 9]].reshape(len(X), -1)) # cada perna sozinha com o tronco: na média do corpo inteiro uma perna torta se perdia
TP, TB = cKDTree(X[:, GP].reshape(len(X), -1)), cKDTree(X[:, GB].reshape(len(X), -1)); gr = lambda d, n: np.degrees(2 * np.arcsin(np.clip(d / np.sqrt(n) / 2, 0, 1))) # distância -> graus por parte do corpo
LIM = dict(perna=(17, 27), atras=(.20, .34), cruza=(.12, .30), cai=(.30, .60), pose=(18, 29), joelho=(126, 145), malha=(.035, .09), agacha=(.62, .43), apoio=(.20, .45), pe=(.45, 1.4), arma=(.045, .14), chao=(.06, .18), mao=(.17, .30), braco=(.05, .13), tranco=(.14, .30), foto=(.28, .7), tronco=(56, 82), costas=(112, 150), pendura=(.10, .20))
PESO = dict(perna=30, atras=32, cruza=28, cai=30, pose=30, joelho=25, malha=22, agacha=20, apoio=16, pe=16, arma=30, chao=24, mao=18, braco=16, tranco=22, foto=20, tronco=30, costas=16, pendura=32); DEITA = ('morre', 'tonto', 'tonta', 'ergue'); CAIDO = DEITA + ('folga', 'atordoa', 'dor')
def seg(p, a, b): e = b - a; u = np.clip(((p - a) * e).sum(-1) / np.maximum(1e-9, (e * e).sum(-1)), 0, 1); return np.linalg.norm(p - a - e * u[..., None], axis=-1), u
def mede(D):
    R = np.array(D['R']) * D['alt']; L = np.linalg.norm(R[13] - R[14]) + np.linalg.norm(R[14] - R[15]); co = np.array(D['corpo']); S = [(13, 14), (14, 15), (16, 17), (17, 18), (0, 2), (2, 4), (6, 7), (4, 4)]; raio = []
    for a, b in S: # grossura de cada parte, medida na própria pele
        q = co[co[:, 0] == a, 1:] * D['alt']; d = seg(q, R[a], R[b] if b != a else R[a] + [0, .12 * D['alt'], 0])[0] if len(q) else np.array([.06 * L]); raio.append(min(float(np.percentile(d, 30)), (.20 if a in (0, 2, 4) else .13) * L))
    sai = []
    base = np.median([max(q['ma'][0], q['ma'][1] * .8) for a in D['acoes'] if a['k'] == 'espera' for q in a['Q'] if 'ma' in q] or [0]) # o que a malha já estica só de baixar os braços da pose de modelagem
    for ac in D['acoes']:
        k, Q = ac['k'], ac['Q']; k = 'ergue' if D['tipo'] == 'banhista' and k == 'desliza' else k; Q = Q[18:] if k in ('espera', 'anda', 'recua') else Q; n = len(Q); J = np.array([q['j'] for q in Q]).reshape(n, 19, 3); O = np.array([[q['x'], q['y'], q['z']] for q in Q]); W = J + O[:, None]; t = np.arange(n) / 60; M = {}
        plano = np.array([1 if 'pl' in q else 0 for q in Q]) # Retrato de perfil: é uma linha, não há corpo para medir
        def poe(nome, v, i=None, dur=.10):
            if nome == 'pe' and any('gli' in q for q in Q): v = np.where(np.convolve([1 if 'gli' in q else 0 for q in Q], np.ones(9), 'same')[:len(v)] > 0, 0, v) # a dama atravessa o salão rodando na ponta dos pés, de saia até o chão: é para deslizar
            if plano.any() and np.ndim(v) == 1 and len(v) == len(plano): v = np.where(np.convolve(plano, np.ones(9), 'same') > 0, np.median(np.asarray(v, float)[plano == 0]) if (plano == 0).any() else 0, v) # valor que se sustenta por 'dur' segundos (um quadro isolado não reprova)
            v = np.asarray(v, float); w = max(1, int(dur * 60)); s = np.array([np.min(v[max(0, j - w + 1):j + 1]) if j >= w - 1 else -1e9 for j in range(len(v))]); q = int(s.argmax()); M[nome] = (float(s[q]), q)
        F = feito(J); fora = np.array([q['est'] in ('some',) for q in Q])
        if k not in ('morre', 'ergue'):
            dp, ip = TP.query(F[:, GP].reshape(n, -1)); db, ib = TB.query(F[:, GB].reshape(n, -1)); sp = .55 if D['saia'] == 2 else 1; g = np.maximum(gr(dp, 5) * sp, gr(db, 5) * .50); poe('pose', g); poe('perna', np.maximum(gr(TE.query(F[:, [0, 6, 7]].reshape(n, -1))[0], 3), gr(TD.query(F[:, [0, 8, 9]].reshape(n, -1))[0], 3)) * sp)
        fx = lambda a, b, c: np.degrees(np.arccos(np.clip((un(J[:, b] - J[:, a]) * un(J[:, c] - J[:, b])).sum(-1), -1, 1))); jo = np.maximum(fx(13, 14, 15), fx(16, 17, 18))
        if not (D['saia'] == 2) and k not in DEITA: poe('joelho', jo)
        mi = [i for i in range(n) if 'ma' in Q[i]]; mv = np.array([max(Q[i]['ma'][0] * (0 if D['saia'] == 2 else 1), Q[i]['ma'][1] * .8) for i in mi]); q = int(mv.argmax()); M['malha'] = (float(max(0, mv[q] - base + .01)), mi[q])
        an = np.array([[np.sin(q['a']), 0, np.cos(q['a'])] for q in Q]); la = np.array([[np.cos(q['a']), 0, -np.sin(q['a'])] for q in Q]); tr = un(J[:, 3] - J[:, 0]); omb = J[:, 6] - J[:, 10]; pf = un(np.stack([-omb[:, 2], 0 * omb[:, 0], omb[:, 0]], -1))
        if k not in CAIDO: # dobrar para a frente é natural até certo ponto; de lado ou para trás, bem menos
            inc = np.degrees(np.arccos(np.clip(tr[:, 1], -1, 1))); lt = np.degrees(np.arctan2(np.abs((tr * la).sum(1)), np.maximum(.05, tr[:, 1]))); poe('tronco', np.maximum(inc, lt * 1.45), dur=.12)
            hs = [i for i, q in enumerate(Q) if q['h']]
            if hs and k not in ('espera', 'anda', 'recua'): gi = np.degrees(np.arccos(np.clip((pf * an).sum(1), -1, 1))); i = max(hs, key=lambda i: gi[i]); M['costas'] = (float(gi[i]), i)
        if k in ('espera', 'folga', 'atordoa', 'tonta') and not D['flutua']: poe('pendura', np.maximum(np.minimum(W[:, 15, 1] - R[15, 1], W[:, 14, 1] - .11 * L), np.minimum(W[:, 18, 1] - R[15, 1], W[:, 17, 1] - .11 * L)) / L - O[:, 1] / L, dur=.45)
        if k in ('folga', 'atordoa', 'tonta'): poe('tronco', np.degrees(np.arccos(np.clip(tr[:, 1], -1, 1))) - 14, dur=.4)
        pes = np.minimum(W[:, 15, 1], W[:, 18, 1]) - O[:, 1]; quad = J[:, 0, 1] - np.maximum(0, pes - R[15, 1]); al = quad / R[0, 1]; ar = pes > R[15, 1] + .12 * L
        jo_ = np.minimum(W[:, 14, 1], W[:, 17, 1]) - O[:, 1] < .19 * L; jo_ = np.array([jo_[max(0, i - 12):i + 13].any() for i in range(n)]) # joelho no chão (ou a caminho dele): ajoelhado de propósito, o joelho também é apoio
        if k not in CAIDO and not D['flutua']: ab = np.linalg.norm((J[:, 15] - J[:, 18])[:, [0, 2]], axis=-1) / 2 / R[0, 1]; poe('agacha', np.where(jo_, -1, -np.hypot(al, ab)), dur=.16); M['agacha'] = (-M['agacha'][0], M['agacha'][1])
        cm = (J[:, 0] * .36 + J[:, 2] * .30 + J[:, 4] * .10 + (J[:, 7] + J[:, 11]) * .05 + (J[:, 14] + J[:, 17]) * .07)[:, [0, 2]]; e, f = J[:, 15][:, [0, 2]], J[:, 18][:, [0, 2]]; vr = np.linalg.norm(np.gradient(O, axis=0) * 60, axis=-1); vr = np.array([vr[max(0, i - 9):i + 10].max() for i in range(n)])
        ca = np.minimum(((cm - e) * an[:, [0, 2]]).sum(1), ((cm - f) * an[:, [0, 2]]).sum(1)) / L; noar = pes > R[15, 1] + .16 * L # os dois pés atrás do corpo: gente de verdade não passa de .20 da perna, nem correndo
        if k not in DEITA and not D['flutua']: poe('atras', np.where(noar | jo_, 0, ca), dur=.12)
        if k not in ('morre', 'ergue') and not D['flutua']: # pernas trançadas: o pé (ou o joelho) esquerdo do lado direito do direito, medido na linha do quadril
            lq = J[:, 13] - J[:, 16]; lq[:, 1] = 0; lq = un(lq); cp = -((J[:, 15] - J[:, 18]) * lq).sum(1) / L; cj = -((J[:, 14] - J[:, 17]) * lq).sum(1) / L; poe('cruza', np.maximum(cp, cj * 1.8 + .03) * (.5 if D['saia'] == 2 else 1), dur=.12)
        if k in ('dor', 'folga', 'atordoa') and not D['flutua']: poe('cai', np.where(jo_, 0, seg(cm, e, f)[0] / L), dur=.12) # sentir dor desequilibra, mas ninguém fica deitado no ar
        c = (J[:, 14] + J[:, 17]) # quem se ajoelha apoia também no joelho
        if k not in DEITA and not D['flutua']: d = seg(cm, e, f)[0] / L - .12; poe('apoio', np.where(ar | jo_ | (vr > .9 * L), 0, d), dur=.18)
        if k not in ('morre', 'ergue') and not D['flutua']: # o pé mais baixo, apoiado, não anda
            v = np.stack([np.linalg.norm(np.gradient(W[:, i][:, [0, 2]], axis=0) * 60, axis=-1) / L for i in (15, 18)], 1); h = np.stack([W[:, i, 1] - O[:, 1] - R[15, 1] for i in (15, 18)], 1) / L; ap = h < .035
            if 'pt' in Q[0]: pp = np.array([q['pt'] for q in Q]).reshape(n, 2, 3); vp = np.linalg.norm(np.gradient(pp[:, :, [0, 2]], axis=0) * 60, axis=-1) / L; v = np.minimum(v, np.where(pp[:, :, 1] < .07 * L, vp, 9)) # num giro a ponta fica no lugar e o tornozelo roda em volta dela
            ap |= (np.array([q['pt'] for q in Q])[:, [1, 4]] / L < .062) if 'pt' in Q[0] else False; poe('pe', np.where(ap.any(1), np.where(ap, v, 9).min(1), 0) * (.5 if D['saia'] == 2 else 1), dur=.15)
        nu = [(x['b'], np.array(x['L'])) for x in D['nuvem']]
        if nu:
            fundo = np.zeros(n); terra = np.zeros(n); qual = [0] * n; mao = np.full(n, 9.)
            palma = J[:, 8] + un(J[:, 8] - J[:, 7]) * .10 * L
            for i in range(n):
                if 'na' in Q[i]: continue # arma arremessada
                for b, l in nu:
                    m = np.array(Q[i]['mm'][0 if b == 12 else 1]).reshape(4, 4).T; w = l @ m[:3, :3].T + m[:3, 3]; terra[i] = max(terra[i], -np.percentile(w[:, 1], 3) / L)
                    for s, ((a, z), r) in enumerate(zip(S, raio)):
                        if b == 8 and a == 6: continue
                        A0 = J[i, a]; B0 = J[i, z] if z != a else J[i, a] + (J[i, 4] - J[i, 3]) * .8; d, u = seg(w, A0, B0); x = (r - d.min()) / L * (.35 if D['saia'] and a in (13, 14, 16, 17) else 1)
                        if x > fundo[i]: fundo[i] = x; qual[i] = a
                    if b == 12 and D['pun']: g = m[:3, :3] @ np.array(D['pun'][0]) + m[:3, 3]; e = m[:3, :3] @ np.array(D['pun'][1]); pr = (w - g) @ e / (e @ e); de = np.linalg.norm(w - g - pr[:, None] * e, axis=-1); fi = pr[de < .09 * L]; fi = fi if len(fi) else pr; mao[i] = min(mao[i], min(seg(palma[i], g + e * fi.min(), g + e * fi.max())[0], seg(J[i, 8], g + e * fi.min(), g + e * fi.max())[0]) / L)
            poe('chao', terra, dur=.12)
            if k != 'morre': poe('arma', fundo, dur=.07); M['arma'] += (['bacia', '', 'peito', '', 'cabeça', '', 'braço E', '', '', '', '', '', '', 'coxa E', 'canela E', '', 'coxa D', 'canela D'][qual[M['arma'][1]]],)
            if D['duas'] and k not in CAIDO + ('espera', 'recua', 'anda'): poe('mao', np.where(mao < .5, mao, 0), dur=.12)
        fb = np.zeros(n)
        for i_, (a, z, r) in enumerate(((0, 2, raio[4]), (2, 4, raio[5]))):
            for h in (7, 8, 11, 12): fb = np.maximum(fb, (r * .85 - seg(J[:, h], J[:, a], J[:, z])[0]) / L)
        if k != 'morre': poe('braco', fb)
        rel = J - J[:, :1]; dv = np.linalg.norm(rel[2:] - 2 * rel[1:-1] + rel[:-2], axis=-1); dv[:, [7, 8, 11, 12]] *= .32; iv = np.array([1 if 'inv' in q else 0 for q in Q]); X_ = np.array([[q['x'], q['z']] for q in Q]); iv[1:] |= (np.linalg.norm(np.diff(X_, axis=0), axis=1) > 1.6).astype(int); dv[(iv[2:] + iv[1:-1] + iv[:-2]) > 0] = 0; dj = dv.argmax(1); dv = dv.max(1) / L; q = int(dv.argmax()) if len(dv) else 0; M['tranco'] = (float(dv[q]) if len(dv) else 0, q + 1, OSSO[dj[q]] if len(dv) else '')
        if k not in ('espera', 'anda', 'recua', 'dor', 'morre'): # foto: maior tempo seguido quase sem se mexer
            v = np.linalg.norm(np.gradient(rel, axis=0) * 60, axis=-1).mean(1) / L; run = m0 = im = 0
            for i, z in enumerate(v): run = run + 1 if z < .055 else 0; m0, im = (run, i) if run > m0 else (m0, im)
            M['foto'] = (m0 / 60, im)
        nota, mot = 100., []
        for c, v in M.items():
            a, z = LIM[c] if c != 'tranco' or k in ('espera', 'anda', 'recua', 'folga') else (.18, .38) # golpes de animador profissional, na velocidade do jogo, chegam a .25
            s = ((v[0] - a) / (z - a)); s = float(np.clip(s, 0, 1.3)); nota -= PESO[c] * s; mot += [(s, c, v)] if s > 0 else []
        if ac.get('nao'): nota = 0; mot.append((9, 'nada', (1, 0)))
        mot.sort(key=lambda x: -x[0]); rep = nota < 80 or any(s >= .55 for s, *_ in mot); sai.append(dict(tipo=D['tipo'], k=ac['k'], q=ac['q'], nota=max(0, round(nota)), rep=rep, mot=[(c, round(v[0], 3), round(v[1] / 60, 2), *(v[2:])) for s, c, v in mot]))
    return sai
OSSO = 'bacia lombar peito pescoço cabeça ombroE braçoE cotoveloE mãoE ombroD braçoD cotoveloD mãoD quadrilE joelhoE péE quadrilD joelhoD péD'.split()
un = lambda v: v / np.maximum(1e-6, np.linalg.norm(v, axis=-1, keepdims=True))
def feito(J):
    l = J[:, 13] - J[:, 16]; g = np.arctan2(-l[:, 2], l[:, 0]); c, s = np.cos(-g), np.sin(-g); d = lambda a, b: (lambda v: np.stack([c * v[:, 0] + s * v[:, 2], v[:, 1], -s * v[:, 0] + c * v[:, 2]], -1))(un(b - a)); om, ql = (J[:, 6] + J[:, 10]) / 2, (J[:, 13] + J[:, 16]) / 2
    return np.stack([d(ql, om), d(om, J[:, 4]), d(J[:, 6], J[:, 7]), d(J[:, 7], J[:, 8]), d(J[:, 10], J[:, 11]), d(J[:, 11], J[:, 12]), d(J[:, 13], J[:, 14]), d(J[:, 14], J[:, 15]), d(J[:, 16], J[:, 17]), d(J[:, 17], J[:, 18])], 1)
def umarq(f): return mede(json.load(open(f)))
if __name__ == '__main__':
    T = []; import concurrent.futures as cf
    fs = [f for f in sorted(glob.glob(P + '/*.json')) if os.path.basename(f) != 'notas.json' and (not quais or os.path.basename(f)[:-5] in quais)]
    with cf.ProcessPoolExecutor(4) as ex:
        for r in ex.map(umarq, fs): T += r
    json.dump(T, open(P + '/notas.json', 'w'), ensure_ascii=False); rp = [x for x in T if x['rep']]
    for f in fs:
        L = [x for x in T if x['tipo'] == os.path.basename(f)[:-5]]; print(f"\n{L[0]['tipo'].upper()}: média {np.mean([x['nota'] for x in L]):.0f}, reprovadas {sum(x['rep'] for x in L)} de {len(L)}")
        for x in sorted(L, key=lambda x: x['nota']):
            if x['rep'] or TUDO: print(f"  {'REPROVADA' if x['rep'] else 'ok       '} {x['nota']:3d} {x['k']}#{x['q']}: " + ', '.join(f"{m[0]} {m[1]:g}{' ' + m[3] if len(m) > 3 else ''} aos {m[2]}s" for m in x['mot'][:5]))
    print(f"\nTOTAL: {len(T)} ações, {len(rp)} reprovadas, média {np.mean([x['nota'] for x in T]):.1f}"); 
    R = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'avalia_ref.json'); at = dict(acoes=len(T), rep=len(rp), media=round(float(np.mean([x['nota'] for x in T])), 1), pior=min(x['nota'] for x in T))
    if '--guarda' in sys.argv: json.dump(at, open(R, 'w')); print('referência gravada', at)
    elif not quais and os.path.exists(R):
        r = json.load(open(R)); erro = [t for t, e in ((f"faltam ações: {at['acoes']} de {r['acoes']}", at['acoes'] < r['acoes']), (f"reprovadas {at['rep']}, eram {r['rep']} de {r['acoes']}", at['rep'] > r['rep'] * at['acoes'] / r['acoes'] + 2), (f"média {at['media']}, era {r['media']}", at['media'] < r['media'] - 1.2), (f"ação com nota {at['pior']} (mínimo 50)", at['pior'] < 50), (f"{at['rep']} reprovadas em {at['acoes']} (no máximo 8%, mesmo que antes fosse pior)", at['rep'] > .08 * at['acoes'])) if e]
        print('NÃO PUBLICAR: ' + '; '.join(erro) if erro else 'APROVADO'); sys.exit(1 if erro else 0)
