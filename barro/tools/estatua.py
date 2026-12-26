#!/usr/bin/env python3
"""Cavalo empinado da estátua do pátio (corpo e movimento do mesh2motion, CC0). uso: os mesmos argumentos de feras.py. grava <int>/estcav.npz, lido por canil.py"""
import os; _s = open(os.path.dirname(os.path.abspath(__file__)) + '/feras.py').read(); exec(_s[:_s.index('# corpo aberto:')].replace("os.path.abspath(__file__)", "os.path.abspath(__file__)"))
s = Rig('horse_model', ['hips', 'spine_1', 'spine_2', 'spine_3', 'spine_4', 'spine_5', 'spine_6', 'head', 'mouth', 'ear_1_l', 'ear_1_r', 'tail_1', 'tail_2', 'tail_3', 'front_scapula_l', 'front_scapula_r', 'front_humerus_l', 'front_humerus_r'] + LR(PE) + LR(PF))
m = s.move('horse_rear'); a = s.g.index('head'); k = int(np.argmax(m['X'][:, a, 1])); V = np.zeros_like(s.V)
for b in range(len(s.g)): V += s.W[:, [b]] * ((s.V - s.R[b]) @ m['G'][k, b].T + m['X'][k, b])
print('quadro', k, 'de', m['n'], V.min(0), V.max(0), len(s.F)); sela = m['X'][k, s.g.index('spine_3')]; Gs = m['G'][k, s.g.index('spine_3')]; np.savez(f'{OUT}/estcav.npz', v=V, f=s.F, sela=sela, G=Gs, casco=np.array([m['X'][k, s.g.index('back_leg_foot' + d)] for d in ('_l', '_r')]))
