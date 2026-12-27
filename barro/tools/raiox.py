#!/usr/bin/env python3
"""RAIO-X das animações: desenha o corpo (cápsulas) no pior instante de cada ação que avalia.cjs gravou, para conferir COM OS OLHOS se a nota combina.
uso: raiox.py <pasta> <saida.jpg> [--de 0 --ate 88] [--tipos a,b] [--filme tipo:acao:sorteio]   cada quadradinho: de lado (virado para a direita) e de frente"""
import json, sys, os, numpy as np
from PIL import Image, ImageDraw
a = sys.argv[1:]; P, OUT = a[0], a[1]; op = lambda k, d: a[a.index(k) + 1] if k in a else d
N = json.load(open(P + '/notas.json')); de, ate = float(op('--de', 0)), float(op('--ate', 88)); tp = op('--tipos', ''); fm = op('--filme', '')
S = [(0, 2, .115), (2, 3, .125), (3, 4, .06), (6, 10, .06), (0, 13, .08), (0, 16, .08), (6, 7, .05), (7, 8, .042), (10, 11, .05), (11, 12, .042), (13, 14, .085), (14, 15, .06), (16, 17, .085), (17, 18, .06)]; COR = {6: (230, 150, 70), 7: (230, 150, 70), 13: (240, 120, 60), 14: (240, 120, 60), 10: (90, 160, 235), 11: (90, 160, 235), 16: (70, 130, 230), 17: (70, 130, 230)}
def corpo(d, q, D, ox, oy, e, vis):
    J = np.array(q['j']).reshape(19, 3); an = q['a']; f = np.array([np.sin(an), 0, np.cos(an)]); l = np.array([np.cos(an), 0, -np.sin(an)]); X, Z = (J @ f, -(J @ l)) if vis == 0 else (J @ l, J @ f); alt = D['alt']; k = e / alt; pt = lambda i: (ox + X[i] * k, oy - J[i, 1] * k); L = []
    for (i, j, r) in S: L.append(((Z[i] + Z[j]) / 2, i, j, r))
    d.line([(ox - e * .45, oy), (ox + e * .45, oy)], fill=(70, 74, 82), width=1)
    for z, i, j, r in sorted(L): c = np.array(COR.get(i if (i, j) not in ((6, 10), (0, 13), (0, 16)) else 0, (205, 205, 200))); c = tuple((c * np.clip(.80 + z / alt * .9, .5, 1.1)).clip(0, 255).astype(int)); w = r * e * .62; p, s = pt(i), pt(j); d.line([p, s], fill=c, width=max(2, int(w * 2))); [d.ellipse([q_[0] - w, q_[1] - w, q_[0] + w, q_[1] + w], fill=c) for q_ in (p, s)]
    for i, r in ((4, .075),): p = pt(i); w = r * e; d.ellipse([p[0] - w, p[1] - w * 1.6, p[0] + w, p[1] + w * .7], fill=(235, 225, 190))
    if 'pt' in q: # sola do pé
        for n, t in ((15, 0), (18, 3)): T = np.array(q['pt'][t:t + 3]) - [q['x'], 0, q['z']]; x = (T @ f) if vis == 0 else (T @ l); d.line([pt(n), (ox + x * k, oy - T[1] * k)], fill=(250, 235, 120), width=4)
cache = {}
def abre(t):
    if t not in cache: cache[t] = json.load(open(f'{P}/{t}.json'))
    return cache[t]
W, H, E = 220, 196, 122; q_ = []
if fm:
    t, k, s = fm.split(':'); D = abre(t); A = next(x for x in D['acoes'] if x['k'] == k and x['q'] == int(s)); q_ = [(D, A['Q'][i], f'{i / 60:.2f}s', (200, 200, 200)) for i in range(int(op('--ini', 0)), len(A['Q']), int(op('--passo', 4)))]
else:
    L = sorted([x for x in N if de <= x['nota'] <= ate and (not tp or x['tipo'] in tp.split(','))], key=lambda x: x['nota'])
    for x in L:
        D = abre(x['tipo']); A = next(y for y in D['acoes'] if y['k'] == x['k'] and y['q'] == x['q']); ini = 18 if x['k'] in ('espera', 'anda', 'recua') else 0; m = x['mot'][0] if x['mot'] else ('-', 0, .3); i = min(len(A['Q']) - 1, ini + int(m[2] * 60)); q_.append((D, A['Q'][i], f"{x['nota']} {x['tipo'][:9]} {x['k'][:8]}{x['q']}|{m[0]} {m[1]:g} {m[2]}s", (255, 90, 80) if x['rep'] else (150, 230, 150)))
ini_, q_ = int(op('--pula', 0)), q_[int(op('--pula', 0)):][:int(op('--max', 63))]; n = int(op('--col', 9)); im = Image.new('RGB', (n * W, -(-len(q_) // n) * H), (24, 26, 31)); d = ImageDraw.Draw(im)
for i, (D, q, s, c) in enumerate(q_): x, y = i % n * W, i // n * H; d.rectangle([x, y, x + W - 2, y + H - 2], outline=(48, 52, 60)); corpo(d, q, D, x + 62, y + H - 26, E, 0); corpo(d, q, D, x + 162, y + H - 26, E, 1); [d.text((x + 3, y + H - 23 + 10 * j), t, fill=c) for j, t in enumerate(s.split('|'))]
im.save(OUT, quality=92); print(im.size, len(q_))
