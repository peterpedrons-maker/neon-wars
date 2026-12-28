#!/usr/bin/env python3
"""Reaproveita dados/vista.bin quando só entrou lugar novo no mapa. uso: vista_reusa.py <mundo.json antigo> <vista.bin antigo> <mundo.json novo> <prefixo das partes>
Grava <prefixo>.bons. Depois rodar vista.cjs com CAIXAS (o lugar novo e tudo que enxerga as portas novas) e juntar."""
import json, struct, sys
a, b = (json.load(open(sys.argv[i]))['bl'] for i in (1, 3)); raw = open(sys.argv[2], 'rb').read(); fa, fb = ([(g, tuple(q)) for g in o for q in o[g]] for o in (a, b))
_, n, nb = struct.unpack_from('<III', raw, 0); w = (nb + 7) // 8; assert nb == len(fa); sao = {}; mp = {}
for i, (g, q) in enumerate(fb): sao.setdefault((g, q[1:]), []).append(i)
pega = set()
for i, (g, q) in enumerate(fa):
    if (g, q[1:]) in sao: mp[i] = [sao[g, q[1:]][0]]; pega.add(mp[i][0])
for i, (g, q) in enumerate(fa): # bloco que ganhou coisa: vale o novo que ocupa o mesmo lugar, na mesma altura (senão o andar de baixo aparece por baixo do chão)
    if i in mp: continue
    e = .05; v = lambda p: max(0, min(q[5], p[5]) - max(q[2], p[2]) + 2 * e) * max(0, min(q[7], p[7]) - max(q[4], p[4]) + 2 * e); L = [(v(p), k) for k, (h, p) in enumerate(fb) if h == g and k not in pega and min(q[6], p[6]) - max(q[3], p[3]) >= .25 * min(q[6] - q[3], p[6] - p[3])]; A = (q[5] - q[2] + 2 * e) * (q[7] - q[4] + 2 * e); mp[i] = [k for s, k in L if s > .3 * min(A, (fb[k][1][5] - fb[k][1][2] + 2 * e) * (fb[k][1][7] - fb[k][1][4] + 2 * e))] # pedaço pequeno que saiu de dentro do antigo também conta; assert mp[i], ('sem par', g, q)
P = []; p = 12
for _ in range(n): k = struct.unpack_from('<hhh', raw, p); t = raw[p + 6:p + 6 + w]; p += 6 + w; P.append([','.join(map(str, k)), sorted({m for i in range(nb) if t[i >> 3] >> (i & 7) & 1 for m in mp[i]})])
import os; cx = json.loads(os.environ.get('CAIXAS', '[]')) # cantos inteiramente dentro destas caixas saem (serão medidos de novo do zero com vista.cjs e as mesmas CAIXAS)
fora = lambda k: any(all(q[2 * e] <= k[e] * 3 - 1.2 and k[e] * 3 + 4.2 <= q[2 * e + 1] for e in range(3)) for q in cx); antes = len(P); P = [q for q in P if not fora([int(v) for v in q[0].split(',')])]; print('cantos que saem', antes - len(P))
json.dump(dict(ass=0, nb=len(fb), P=P), open(sys.argv[4] + '.0bons', 'w')); print('cantos', len(P), 'blocos', nb, '->', len(fb), 'casados por lugar', {i: v for i, v in mp.items() if len(v) > 1})
