# Biblioteca de poses de gente de verdade para o avaliador: direção de cada parte do corpo em cada quadro das gravações (CMU e mesh2motion).
#   /usr/bin/python3 -I corpus.py <pasta .bvh> <pasta .glb abertos> <saída.npz>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, movimento as M
FORA = ('dance', 'backflip', 'burpee', 'climb', 'crawl', 'dab', 'flying', 'swim', 'rope', 'ledge', 'ladder', 'moonwalk', 'mount', 'pushup', 'sitting', 'sit-', 'sleeping', 'slide', 'freefall', 'glide', 'tumbling', 'wall-run', 'roll', 'jumping-jacks', 'laytoido', 'laytoidle', 'pistol-prone', 'levitate', 'meditate', 'driving', 'rest-pose', 'death', 'fishing', 'guitar', 'drumming', 'texting', 'talkingphone', 'kick-spin', 'golf')
# 10 direções: tronco, cabeça, braço E, antebraço E, braço D, antebraço D, coxa E, canela E, coxa D, canela D, com o quadril virado para a frente
def feito(p): # p: dicionário com n x 3 de cada junta, no mundo
    l = p['qE'] - p['qD']; g = np.arctan2(-l[:, 2], l[:, 0]); Y = M.ry(-g); d = lambda a, b: (lambda v: np.einsum('nij,nj->ni', Y, v / np.maximum(1e-6, np.linalg.norm(v, axis=-1, keepdims=True))))(p[b] - p[a]); pa = p | {'om': (p['oE'] + p['oD']) / 2, 'ql': (p['qE'] + p['qD']) / 2}; p = pa
    return np.stack([d('ql', 'om'), d('om', 'cabeca'), d('oE', 'cE'), d('cE', 'mE'), d('oD', 'cD'), d('cD', 'mD'), d('qE', 'jE'), d('jE', 'tE'), d('qD', 'jD'), d('jD', 'tD')], 1)
def espelha(F): E = F[:, [0, 1, 4, 5, 2, 3, 8, 9, 6, 7]].copy(); E[..., 0] *= -1; return E
if __name__ == '__main__':
    B, U, S = sys.argv[1:4]; X, N = [], []
    for f in sorted(os.listdir(B)):
        if not f.endswith('.bvh'): continue
        m = M.bvh(f'{B}/{f}'); c = max(1, int(m['fps'] / 12)); F = feito({k: m['P'][::c, m['nome'].index(v)] for k, v in M.CMU.items()}); X.append(F); N += [f[:-4]] * len(F)
    for f in sorted(os.listdir(U)):
        k = f[:-4]
        if not f.endswith('.glb') or any(q in k for q in FORA): continue
        try: m = M.glb(f'{U}/{f}')(M.nome1(f'{U}/{f}')); F = feito({k_: m['P'][::5, m['nome'].index(v)] for k_, v in M.UE.items()})
        except Exception as e: print('pulou', k, e); continue
        X.append(F); N += [k] * len(F)
    X = np.concatenate(X); X = np.concatenate([X, espelha(X)]); N = np.array(N + ['~' + n for n in N]); np.savez_compressed(S, X=X.astype(np.float16), N=N); print(X.shape, len(set(N)) // 2, 'gravações')
