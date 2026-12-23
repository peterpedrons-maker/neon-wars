#!/usr/bin/env python3
"""Música de VAZANTE com instrumentos amostrados (GeneralUser GS). uso: SF2=<GeneralUser-GS.sf2> musica.py <pasta com lib2.py> <saida>"""
import os, sys, subprocess; sys.path.insert(0, sys.argv[1]); from lib2 import *
O = sys.argv[2]; SO = os.environ.get('SO', '').split()
def fim(nome, s, beats, rms, secs=5., wet=.42, lp=5200, volta=True, tail=8.):
    if SO and nome not in SO: return
    x = reverb(tone(s.render(beats, tail), lp, 40), secs, wet); L = int(beats * 60 / s.bpm * SR); x = loopify(x, L) if volta else fade(x, .01, 3.); x = normalize(x, rms); m = 6615 if volta else 0
    if m: x = np.vstack([x[-m:], x, x[:m]])
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '88k', f'{O}/{nome}.mp3'], stdin=subprocess.PIPE); p.communicate(np.clip(x, -1, 1).astype('<f4').tobytes()); print(nome, report(x))
def acorde(s, ch, b, d, ns, v): [s.note(ch, b + i * .03, d, n(k), v, jit=.02, vj=4) for i, k in enumerate(ns)]
# praia/título: harpa lenta, coro grave, oboé ao longe (ré dórico)
s = Score(52, 3); s.inst(0, 46, vol=92, pan=50); s.inst(1, 52, vol=58); s.inst(2, 68, vol=70, pan=80); s.inst(3, 48, vol=54, pan=60); s.inst(4, 42, vol=70, pan=44)
H = [['D2', 'A2', 'D3', 'F3', 'A3', 'E4'], ['C2', 'G2', 'E3', 'G3', 'B3', 'D4'], ['Bb1', 'F2', 'D3', 'F3', 'A3', 'C4'], ['A1', 'E2', 'C3', 'E3', 'G3', 'B3'], ['D2', 'A2', 'F3', 'A3', 'C4', 'E4'], ['G1', 'D2', 'B2', 'D3', 'G3', 'A3'], ['Bb1', 'F2', 'D3', 'A3', 'C4', 'D4'], ['A1', 'E2', 'A2', 'C#3', 'E3', 'A3']]
for i, c in enumerate(H * 2):
    b = i * 4; [s.note(0, b + k * .5, 3, n(x), 58 + (k == 0) * 12 - k, jit=.02, vj=6) for k, x in enumerate(c)]; s.note(4, b, 4, n(c[0]) + (12 if c[0][-1] == '1' else 0), 52); acorde(s, 1, b, 4.1, [c[2], c[3], c[4]], 40 if i > 3 else 26)
    if i >= 8: acorde(s, 3, b, 4.1, [c[1], c[3], c[4]], 42)
s.seq(2, 16, [('A4', 3), ('G4', 1), ('F4', 2), ('E4', 2), ('D4', 3), ('E4', 1), ('C4', 4), (None, 16)], 56); s.seq(2, 48, [('D5', 2), ('C5', 1), ('A4', 1), ('B4', 3), ('G4', 1), ('A4', 3), ('F4', 1), ('E4', 4)], 54); fim('m_mare', s, 64, -25)
# caverna: gotas de celesta, baixo de arco, vento de coro
s = Score(44, 5); s.inst(0, 8, vol=62, pan=84); s.inst(1, 43, vol=88); s.inst(2, 91, vol=44); s.inst(3, 77, vol=60, pan=36); s.inst(4, 14, vol=46, pan=60)
for i, c in enumerate([('D2', 'A3', 'E4', 'F4'), ('Eb2', 'Bb3', 'D4', 'G4'), ('D2', 'A3', 'C4', 'F4'), ('C2', 'G3', 'Bb3', 'Eb4'), ('B1', 'F#3', 'A3', 'D4'), ('Bb1', 'F3', 'A3', 'E4')]):
    b = i * 8; s.note(1, b, 7.6, n(c[0]), 56); acorde(s, 2, b, 8, c[1:3], 46); [s.note(0, b + t, 2, n(c[1 + k % 3]) + 12 * (1 + (k == 2)), 40 - k * 4, jit=.03) for k, t in enumerate((1.5, 2.25, 4.75, 6.5))]
    if i % 2: s.note(4, b, 6, n(c[0]) + 24, 34)
s.seq(3, 8, [('D5', 3), ('Eb5', 1), ('D5', 2), ('A4', 6)], 50); s.seq(3, 32, [('F#4', 2), ('A4', 2), ('B4', 1), ('A4', 5)], 48); fim('m_fundo', s, 48, -27, 6., .5, 4600)
# fortaleza: órgão distante, cello, sino
s = Score(56, 9); s.inst(0, 19, vol=46); s.inst(1, 42, vol=86, pan=52); s.inst(2, 14, vol=58, pan=76); s.inst(3, 52, vol=58); s.inst(4, 45, vol=62, pan=90); s.inst(5, 47, vol=58)
K = [('C2', 'G2', 'Eb3', 'C4'), ('Ab1', 'Eb2', 'C3', 'C4'), ('F2', 'C3', 'Ab3', 'D4'), ('G1', 'D2', 'B2', 'D4'), ('C2', 'G2', 'Eb3', 'Eb4'), ('Bb1', 'F2', 'D3', 'F4'), ('Ab1', 'Eb2', 'C3', 'Eb4'), ('G1', 'D2', 'B2', 'D4')]
for i, c in enumerate(K * 2):
    b = i * 4; acorde(s, 0, b, 4, c[:3], 44); acorde(s, 3, b, 4.1, [c[2], c[3]], 46 if i > 7 else 30); [s.note(4, b + k, .4, n(c[k % 3]) + 12, 38, vj=5) for k in range(4) if i > 3]
    if i % 4 == 0: s.note(2, b, 8, n('C4'), 52); s.note(5, b, 2, n('C2'), 46)
s.seq(1, 0, [('G3', 3), ('Ab3', 1), ('G3', 2), ('Eb3', 2), ('F3', 3), ('Eb3', 1), ('D3', 4), ('C4', 3), ('Bb3', 1), ('Ab3', 2), ('G3', 2), ('F3', 2), ('Eb3', 2), ('D3', 4)], 64); s.seq(1, 32, [('Eb4', 3), ('D4', 1), ('C4', 2), ('Ab3', 2), ('D4', 3), ('C4', 1), ('B3', 4), ('C4', 2), ('G3', 2), ('F3', 2), ('D3', 2), ('Eb3', 4), ('D3', 4)], 66); fim('m_forte', s, 64, -25, 5.5, .45)
# guardião: tímpanos e taikô, metais graves, cordas em ostinato, coro
s = Score(112, 4); s.inst(0, 47, vol=112); s.inst(1, 116, vol=110); s.inst(2, 48, vol=84, pan=44); s.inst(3, 57, vol=88, pan=80); s.inst(4, 52, vol=92); s.inst(5, 43, vol=104); s.inst(6, 58, vol=88); s.inst(7, 19, vol=60); s.inst(8, 14, vol=60)
C4 = [('D2', 'F', 'D3 F3 A3'), ('D2', 'F', 'D3 F3 Bb3'), ('Bb1', 'D', 'D3 F3 Bb3'), ('A1', 'C#', 'C#3 E3 A3'), ('D2', 'F', 'D3 F3 A3'), ('Eb2', 'G', 'Eb3 G3 Bb3'), ('G1', 'Bb', 'D3 G3 Bb3'), ('A1', 'C#', 'C#3 E3 G3')]
for r_ in range(3):
    for i, (g, _, a) in enumerate(C4):
        b = (r_ * 8 + i) * 4; a = a.split(); G = n(g)
        for t in (0, 1.5, 3) if i % 2 == 0 else (0, 1.5, 2.5, 3, 3.5): s.note(0, b + t, .6, G + (12 if G < 36 else 0), 84 + (t == 0) * 18, vj=6); s.note(1, b + t, .6, 48, 80 + (t == 0) * 22, vj=6)
        for k in range(8): s.note(5, b + k * .5, .4, G + (12 if k % 4 == 3 else 0), 82, vj=8); s.note(2, b + k * .5, .42, n(a[(0, 1, 2, 1)[k % 4]]) + 12, 66, vj=8)
        if r_: acorde(s, 4, b, 4, a, 78); s.note(6, b, 3.6, G + 12, 74)
        if r_ == 2: acorde(s, 7, b, 4, a, 70)
        if i == 0: s.note(8, b, 8, n('D4'), 80)
for o in (32, 64): s.seq(3, o, [('D4', 3), ('E4', 1), ('F4', 2), ('E4', 1), ('D4', 1), ('F4', 3), ('G4', 1), ('A4', 4), ('A4', 3), ('G4', 1), ('Bb4', 2), ('G4', 2), ('D4', 2), ('G4', 2), ('E4', 2), ('C#4', 2)], 80)
fim('m_chefe', s, 96, -19, 2.6, .24, 7500, tail=4.)
# frases curtas
s = Score(70, 2); s.inst(0, 46, vol=100); s.inst(1, 52, vol=80); s.inst(2, 14, vol=80); s.inst(3, 48, vol=80); [s.note(0, i * .25, 3, n(x), 70) for i, x in enumerate(('D3', 'A3', 'D4', 'F#4', 'A4', 'D5', 'F#5'))]; acorde(s, 1, 1.5, 4, ('D4', 'F#4', 'A4'), 66); acorde(s, 3, 1.5, 4, ('D3', 'A3', 'F#4'), 60); s.note(2, 1.75, 4, n('D5'), 60); fim('f_vitoria', s, 7, -20, 4., .4, 7000, False, 5.)
s = Score(60, 2); s.inst(0, 46, vol=90); s.inst(1, 8, vol=70); [s.note(0, i * .16, 2, n(x), 60) for i, x in enumerate(('D4', 'E4', 'A4', 'B4', 'E5'))]; s.note(1, .8, 2, n('A5'), 46); fim('f_concha', s, 2, -23, 3.5, .45, 7000, False, 3.5)
s = Score(60, 2); s.inst(0, 14, vol=90); s.inst(1, 52, vol=90); s.inst(2, 43, vol=100); s.note(0, 0, 6, n('D3'), 80); acorde(s, 1, 0, 4, ('D3', 'Eb3', 'A3'), 70); s.note(2, 0, 4, n('D2'), 70); fim('f_morte', s, 5, -21, 4., .45, 3500, False, 4.)
# sino de verdade (sinos tubulares amostrados) para os Sineiros e a Regente
s = Score(60, 2); s.inst(0, 14, vol=110); s.inst(1, 14, vol=70); s.note(0, 0, 5, n('A2'), 104); s.note(1, .01, 4, n('E4'), 60); s.note(1, .02, 3, n('C5'), 40); fim('sino', s, 3, -17, 3., .30, 7000, False, 3.)
# Cidade Baixa: alaúde sozinho, sinos espalhados, violoncelo e cordas que respiram (lá menor)
s = Score(60, 7); s.inst(0, 24, vol=92, pan=52); s.inst(1, 42, vol=82, pan=72); s.inst(2, 48, vol=50); s.inst(3, 14, vol=44, pan=90); s.inst(4, 73, vol=58, pan=40)
H = [['A2', 'E3', 'A3', 'C4', 'B3'], ['F2', 'C3', 'A3', 'C4', 'E4'], ['D2', 'A2', 'F3', 'A3', 'D4'], ['E2', 'B2', 'G3', 'B3', 'D4'], ['A2', 'E3', 'C4', 'E4', 'B3'], ['G2', 'D3', 'B3', 'D4', 'G4'], ['F2', 'C3', 'A3', 'E4', 'C4'], ['E2', 'B2', 'G#3', 'B3', 'E4']]
for i, c in enumerate(H * 2):
    b = i * 4; [s.note(0, b + t, 2.4, n(c[k]), 62 - k * 3 + (t == 0) * 8, jit=.02, vj=6) for t, k in ((0, 0), (.5, 1), (1, 2), (1.5, 3), (2.25, 4), (3, 2), (3.5, 1))]
    if i > 3: acorde(s, 2, b, 4.1, [c[1], c[2], c[3]], 38 + 6 * (i > 7))
    if i % 4 == 2: s.note(3, b + 2, 6, n('A4') if i % 8 == 2 else n('E4'), 34)
s.seq(1, 16, [('E4', 3), ('D4', 1), ('B3', 3), ('G3', 1), ('A3', 3), ('C4', 1), ('B3', 4)], 58); s.seq(4, 32, [('A4', 2), ('C5', 1), ('B4', 1), ('A4', 3), ('E4', 1), ('F4', 2), ('A4', 1), ('G4', 1), ('E4', 4)], 50); s.seq(1, 48, [('C4', 2), ('E4', 2), ('D4', 3), ('B3', 1), ('A3', 2), ('F3', 2), ('G#3', 4)], 62); fim('m_cidade', s, 64, -25, 4.5, .4, 6000)
# Regente: valsa torta em compasso de três, órgão, sinos, coro e cordas
s = Score(150, 8); s.inst(0, 19, vol=80); s.inst(1, 14, vol=96); s.inst(2, 52, vol=92); s.inst(3, 48, vol=90, pan=42); s.inst(4, 43, vol=104); s.inst(5, 47, vol=104); s.inst(6, 40, vol=78, pan=84); s.inst(7, 116, vol=88)
Q = [('A1', 'A3 C4 E4'), ('A1', 'A3 C4 F4'), ('Bb1', 'Bb3 D4 F4'), ('E2', 'G#3 B3 E4'), ('F2', 'A3 C4 F4'), ('D2', 'A3 D4 F4'), ('Bb1', 'Bb3 D4 G4'), ('E2', 'G#3 D4 E4')]
for r_ in range(4):
    for i, (g, a) in enumerate(Q):
        for m in (0, 1):
            b = (r_ * 16 + i * 2 + m) * 3; a_ = a.split(); s.note(4, b, 1.2, n(g) + 12, 84, vj=6); s.note(5, b, 1, n(g) + (12 if n(g) < 36 else 0), 80 + 14 * (m == 0), vj=6)
            for k in (1, 2): [s.note(3, b + k, .5, n(x), 60, vj=6) for x in a_]
            if r_ in (1, 3): [s.note(6, b + k * .5, .45, n(a_[(0, 1, 2, 1, 2, 1)[k]]) + 12, 66, vj=8) for k in range(6)]
            if r_ == 3: s.note(7, b, .8, 48, 84); s.note(7, b + 2, .6, 48, 64)
        b = (r_ * 16 + i * 2) * 3; acorde(s, 0, b, 6, a.split(), 60 + 8 * (r_ > 1)); s.note(1, b, 5, n(a.split()[2]) + (12 if i % 2 else 0), 72)
        if r_ > 1: acorde(s, 2, b, 6, a.split(), 74)
fim('m_regente', s, 192, -19, 2.8, .26, 7500, tail=4.)
