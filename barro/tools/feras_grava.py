#!/usr/bin/env python3
"""Junta bichos (int/feras.pkl, de feras.py) e gente (int/p/*.npz, de gente*.py) e grava dados/feras.json, feras.bin e feras.webp.
uso: feras_grava.py <int> <pasta dados>      WEBP=0 grava depressa (arquivo maior), só para conferir"""
import sys, json, os, glob, pickle, numpy as np; from PIL import Image
OUT, DEST = sys.argv[1:3]; globals().update(pickle.load(open(f'{OUT}/feras.pkl', 'rb'))); src = open(os.path.dirname(os.path.abspath(__file__)) + '/detalhe.py').read(); exec(src[src.index('def junta_'):]); GN, TG = junta_(dict(np.load(f'{OUT}/gente.npz')), dict(np.load(f'{OUT}/tex.npz')))
FORMAS = {os.path.basename(f)[:-4]: dict(np.load(f)) for f in sorted(glob.glob(f'{OUT}/f/*.npz'))} # bichos desenhados por código, de formas.py
GENTE = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/gente_feras.json')) # quem mora em dados/feras.*; o resto (personagens antigos e mãos) fica no mundo
# ================================================================== grava
def grava(dest):
    buf = bytearray(); man = {}; J = {}
    def put(k, a, t): a = np.asarray(a).reshape(-1).astype({'f4': '<f4', 'u1': 'u1', 'u2': '<u2', 'i2': '<i2'}[t]); buf.extend(b'\0' * (-len(buf) % 4)); man[k] = [len(buf), int(a.size), t]; buf.extend(a.tobytes())
    for n, d in FORMAS.items(): TEXF.update({k[4:]: v for k, v in d.items() if k.startswith('tex:')}); d[n + '.i'] = np.c_[d[n + '.b'], d[n + '.b']]; d[n + '.w'] = np.c_[np.ones(len(d[n + '.b'])), np.zeros(len(d[n + '.b']))]
    CAM = list(TEXF); PG_ = {}; gente = [n for n in GENTE if n + '.v' in GN]
    for n_ in gente: CAM += [k for k in TG if k not in CAM and (k == n_ or k[:-1] == n_ and k[-1].isdigit() or k.split('~')[0] == n_)]
    ix = {k: i for i, k in enumerate(CAM)}
    def solto(n, G, q4):
        pg = G[n + '.p']; lay = np.array([ix[f'{n}~{p}'] if f'{n}~0' in ix else ix[f'{n}{p}'] if f'{n}0' in ix else ix[n] for p in pg]); put(n + '.pos', np.round(G[n + '.v'] * 4096), 'i2'); put(n + '.uv', np.round(np.clip(G[n + '.u'], 0, 1) * 65535), 'u2'); put(n + '.lay', lay, 'u2'); put(n + '.idx', G[n + '.f'], 'u2'); i, w = G[n + '.i'], np.round(G[n + '.w'] * 255); w[:, 0] += 255 - w.sum(1); put(n + '.bi', i[:, :2], 'u1'); put(n + '.bw', w[:, :2], 'u1')
        if q4: put(n + '.bi2', i[:, 2:], 'u1'); put(n + '.bw2', w[:, 2:], 'u1')
    for n in ('cao', 'mula', 'gaivota', 'canario', 'galgo', 'corcel', 'leaof', 'salam'): solto(n, SAIF, 1)
    for n, d in FORMAS.items(): solto(n, d, 0)
    for n in gente:
        solto(n, GN, GN[n + '.i'].shape[1] > 2); n + '.s' in GN and put(n + '.s', GN[n + '.s'], 'f4'); put(n + '.osso', GN[n + '.r'], 'f4')
        for k in GN:
            if k.startswith(n + '.') and k[len(n):] in ('.g', '.h'): PG_[n if k.endswith('.g') else n + '.h'] = np.round(GN[k], 4).tolist()
    rig = {}
    for r, s in RIGS.items(): rig[r] = dict(osso=s['g'], pai=s['pai'], r=np.round(s['R'], 4).tolist(), mov={k: dict(n=m['n'], T=round(m['T'], 4), p=round(m['passo'], 3), ex=m['ex']) for k, m in MOVS[r].items()}); [(man.__setitem__(f'{r}.{k}.q', man[f'cao.{k}.q']) if r in ('galgo', 'leaof') else put(f'{r}.{k}.q', np.round(m['Q'] * 32767), 'i2'), put(f'{r}.{k}.h', m['H'], 'f4'), put(f'{r}.{k}.o', np.round(m['O'] * 8192), 'i2')) for k, m in MOVS[r].items()]
    json.dump(dict(cam=CAM, a=man, punho=PG_, rig=rig), open(dest + '/feras.json', 'w'), separators=(',', ':')); open(dest + '/feras.bin', 'wb').write(buf); W = 8; H_ = -(-len(CAM) // W); A = np.zeros((H_ * 128, W * 128, 4), np.uint8); A[..., 3] = 255
    for i, k in enumerate(CAM): t = TEXF[k] if k in TEXF else TG[k]; A[i // W * 128:i // W * 128 + 128, i % W * 128:i % W * 128 + 128, :t.shape[2]] = t
    Image.fromarray(A).save(dest + '/feras.webp', lossless=True, quality=100, method=int(os.environ.get('WEBP', 6)), exact=True); print('feras.bin', len(buf) // 1024, 'KB  feras.webp', os.path.getsize(dest + '/feras.webp') // 1024, 'KB', len(CAM), 'camadas', gente)
grava(DEST)
