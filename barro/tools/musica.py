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
# ================================================================== TERCEIRA PARTE
# Jardim de Sal: caixinha de música quebrada, cordas paradas, flauta (mi menor)
s = Score(54, 21); s.inst(0, 10, vol=78, pan=56); s.inst(1, 48, vol=52); s.inst(2, 73, vol=60, pan=84); s.inst(3, 43, vol=70); s.inst(4, 46, vol=60, pan=40); s.inst(5, 52, vol=46)
H = [('E2', 'G3', 'B3', 'E4', 'F#4'), ('C2', 'G3', 'C4', 'E4', 'B4'), ('A1', 'E3', 'A3', 'C4', 'G4'), ('B1', 'F#3', 'A3', 'D#4', 'F#4'), ('E2', 'G3', 'B3', 'D4', 'F#4'), ('F2', 'A3', 'C4', 'E4', 'A4'), ('A1', 'E3', 'G3', 'C4', 'E4'), ('B1', 'F#3', 'A3', 'D#4', 'B4')]
for i, c in enumerate(H * 2):
    b = i * 4; s.note(3, b, 3.8, n(c[0]), 48); [s.note(0, b + t, 1.6, n(c[k]) + 12, 50 - k * 3, jit=.035, vj=8) for t, k in (((0, 2), (.5, 3), (1.25, 4), (2, 3), (3, 1)) if i % 2 else ((0, 3), (.75, 4), (1.5, 2), (2.75, 3)))]
    if i > 3: acorde(s, 1, b, 4.1, c[1:4], 40)
    if i > 9: acorde(s, 5, b, 4.1, c[2:4], 38)
    if i % 4 == 3: [s.note(4, b + 2 + k * .2, 2, n(x), 40) for k, x in enumerate(c[1:])]
s.seq(2, 16, [('B4', 2), ('E5', 1), ('D5', 1), ('B4', 3), ('G4', 1), ('A4', 2), ('C5', 1), ('B4', 1), ('F#4', 4)], 50); s.seq(2, 48, [('E5', 2), ('F#5', 1), ('G5', 1), ('E5', 3), ('C5', 1), ('B4', 2), ('A4', 1), ('G4', 1), ('F#4', 4)], 52); fim('m_jardim', s, 64, -26, 5.5, .46, 6500)
# Paço: sarabanda de cravo e viola para um salão vazio (sol menor, três tempos)
s = Score(66, 22); s.inst(0, 6, vol=74, pan=52); s.inst(1, 41, vol=70, pan=78); s.inst(2, 42, vol=74, pan=46); s.inst(3, 48, vol=46); s.inst(4, 52, vol=44)
H = [('G2', 'Bb3', 'D4', 'G4'), ('F2', 'A3', 'C4', 'F4'), ('Eb2', 'G3', 'Bb3', 'Eb4'), ('D2', 'F#3', 'A3', 'D4'), ('C2', 'G3', 'C4', 'Eb4'), ('Bb1', 'F3', 'Bb3', 'D4'), ('Eb2', 'G3', 'C4', 'Eb4'), ('D2', 'F#3', 'A3', 'C4')]
for i, c in enumerate(H * 3):
    b = i * 3; s.note(0, b, 2.6, n(c[0]), 62); s.note(0, b, 1, n(c[0]) + 12, 50); [s.note(0, b + 1 + k * .05, 1.6, n(x), 56, jit=.01) for k, x in enumerate(c[1:])]
    if i % 2: [s.note(0, b + 2 + k * .25, .5, n(c[(3, 2, 3, 1)[k]]) + 12, 46, vj=8) for k in range(4)]
    if i > 7: s.note(2, b, 2.9, n(c[0]) + 12, 52)
    if i > 15: acorde(s, 3, b, 3.1, c[1:], 38); acorde(s, 4, b, 3.1, c[2:], 34)
M = [('D5', 2), ('Eb5', 1), ('C5', 2.5), ('Bb4', .5), ('Bb4', 1.5), ('C5', .5), ('G4', 1), ('A4', 3), ('G4', 1.5), ('A4', .5), ('Bb4', 1), ('D5', 2), ('C5', 1), ('Bb4', 1), ('A4', 1), ('G4', 1), ('F#4', 3)]
s.seq(1, 24, M, 58); s.seq(1, 48, M, 62); fim('m_paco', s, 72, -25, 5., .44, 6800)
# Torre: ostinato de contrabaixo que sobe, sinos longe, coro grave (dó# menor)
s = Score(72, 23); s.inst(0, 43, vol=92); s.inst(1, 52, vol=66); s.inst(2, 14, vol=52, pan=84); s.inst(3, 48, vol=60, pan=44); s.inst(4, 47, vol=70); s.inst(5, 60, vol=54, pan=74); s.inst(6, 45, vol=60, pan=40)
H = [('C#2', 'G#3', 'C#4', 'E4'), ('D2', 'A3', 'D4', 'F#4'), ('E2', 'G#3', 'B3', 'E4'), ('F#2', 'A3', 'C#4', 'F#4'), ('A1', 'A3', 'C#4', 'E4'), ('B1', 'F#3', 'B3', 'D4'), ('G#1', 'G#3', 'B#3'.replace('B#3', 'C4'), 'D#4'), ('G#1', 'F#3', 'C4', 'D#4')]
for i, c in enumerate(H * 2):
    b = i * 4; [s.note(6, b + k * .5, .4, n(c[0]) + (0, 12, 7, 12, 0, 12, 7, 15)[k] + (12 if n(c[0]) < 34 else 0), 48 + (k == 0) * 10, vj=6) for k in range(8)]; s.note(0, b, 3.9, n(c[0]), 58); acorde(s, 1, b, 4.1, c[1:3], 40 + 10 * (i > 7))
    if i > 3: acorde(s, 3, b, 4.1, c[1:], 40)
    if i % 4 == 0: s.note(2, b, 8, n('C#5'), 44); s.note(4, b, 2, n('C#2'), 60)
s.seq(5, 32, [('G#4', 3), ('A4', 1), ('F#4', 4), ('E4', 2), ('G#4', 2), ('F#4', 4), ('E4', 3), ('C#4', 1), ('D4', 4), ('D#4', 4), (None, 4)], 58); fim('m_torre', s, 64, -25, 5.5, .46, 5600)
# Íris: a mesma cantiga em celesta sozinha, depois harpa e um violino só (ré maior triste)
s = Score(58, 24); s.inst(0, 8, vol=76, pan=58); s.inst(1, 46, vol=70, pan=48); s.inst(2, 40, vol=54, pan=82); s.inst(3, 52, vol=40); s.inst(4, 48, vol=40)
H = [('D3', 'A3', 'F#4'), ('B2', 'F#3', 'D4'), ('G2', 'D3', 'B3'), ('A2', 'E3', 'C#4'), ('D3', 'A3', 'F#4'), ('F#2', 'C#4', 'A3'), ('G2', 'D3', 'Bb3'), ('A2', 'E3', 'G3')]; M = [('F#5', 1.5), ('G5', .5), ('A5', 1), ('F#5', 1), ('D5', 3), ('E5', 1), ('B4', 1.5), ('D5', .5), ('E5', 1), ('D5', 1), ('C#5', 4), ('F#5', 1.5), ('G5', .5), ('A5', 1), ('D6', 1), ('C#6', 2), ('A5', 2), ('Bb5', 1.5), ('A5', .5), ('G5', 1), ('D5', 1), ('E5', 4)]
s.seq(0, 0, M, 52); s.seq(0, 32, M, 54); s.seq(2, 32, [(a[:-1] + str(int(a[-1]) - 1), d) for a, d in M], 44)
for i, c in enumerate(H * 2):
    b = i * 4
    if i > 3: [s.note(1, b + k * .5, 2.4, n(c[(0, 1, 2, 1, 2, 1, 2, 1)[k]]), 46 - k, jit=.02) for k in range(8)]
    if i > 7: acorde(s, 4, b, 4.1, c[1:], 34)
    if i > 11: acorde(s, 3, b, 4.1, c[1:], 36)
fim('m_iris', s, 64, -26, 5., .46, 7000)
# Ossário: xilofone de osso, contrabaixo, coro sussurrado, conta de moedas
s = Score(63, 25); s.inst(0, 13, vol=66, pan=80); s.inst(1, 43, vol=90); s.inst(2, 52, vol=56); s.inst(3, 9, vol=34, pan=40); s.inst(4, 70, vol=60, pan=50)
H = [('F2', 'Ab3', 'C4'), ('Gb2', 'Bb3', 'Db4'), ('F2', 'Ab3', 'Db4'), ('E2', 'G3', 'C4'), ('Db2', 'Ab3', 'F4'), ('Bb1', 'Gb3', 'Db4'), ('C2', 'G3', 'Bb3'), ('C2', 'E3', 'Bb3')]
for i, c in enumerate(H * 2):
    b = i * 4; s.note(1, b, 1.4, n(c[0]), 66); s.note(1, b + 2.5, 1.2, n(c[0]), 54); [s.note(0, b + t, .4, n(c[k]) + 12, 50, jit=.015, vj=10) for t, k in ((.5, 1), (1, 2), (1.25, 1), (2, 2), (3, 1), (3.5, 2))]
    if i % 2: acorde(s, 2, b, 4.1, c[1:], 44)
    if i % 4 == 3: [s.note(3, b + 2 + k * .16, .6, n('C6') + (k % 3), 34) for k in range(6)]
s.seq(4, 16, [('C4', 3), ('Db4', 1), ('Bb3', 2), ('Ab3', 2), ('G3', 4), ('F3', 4)], 54); s.seq(4, 48, [('F4', 2), ('Eb4', 2), ('Db4', 3), ('C4', 1), ('Bb3', 2), ('Gb3', 2), ('E3', 4)], 56); fim('m_ossario', s, 64, -26, 6., .5, 5200)
# duelo (Jardineira, Capitão, Cobrador): cordas em sete, percussão seca, trompas
s = Score(138, 26); s.inst(0, 47, vol=108); s.inst(1, 116, vol=100); s.inst(2, 48, vol=92, pan=44); s.inst(3, 60, vol=92, pan=80); s.inst(4, 43, vol=104); s.inst(5, 6, vol=62, pan=56); s.inst(6, 52, vol=78); s.inst(7, 40, vol=76, pan=84)
H = [('E2', 'G3 B3 E4'), ('E2', 'G3 C4 E4'), ('F2', 'A3 C4 F4'), ('D#2', 'F#3 B3 D#4'), ('E2', 'G3 B3 E4'), ('A1', 'A3 C4 E4'), ('C2', 'G3 C4 E4'), ('B1', 'F#3 A3 D#4')]; L7 = 3.5
for r_ in range(4):
    for i, (g, a) in enumerate(H):
        a = a.split()
        for m in (0, 1):
            b = (r_ * 16 + i * 2 + m) * L7; [s.note(4, b + t, .45, n(g) + (12 if t == 1.5 else 0), 84, vj=6) for t in (0, 1, 1.5, 2, 3)]; [s.note(2, b + k * .5, .42, n(a[(0, 1, 2, 1, 0, 2, 1)[k]]) + 12 * (k in (2, 5)), 68 + 12 * (k in (0, 4)), vj=8) for k in range(7)]
            s.note(0, b, .7, n('E2') if n(g) != 33 else n('A2'), 92); s.note(0, b + 2, .6, n('B2'), 74); s.note(1, b, .5, 48, 92)
            if r_: s.note(1, b + 2, .5, 48, 74); s.note(1, b + 3, .4, 52, 66)
            if r_ in (1, 3): [s.note(5, b + k * .5, .4, n(a[(2, 1, 0, 1, 2, 0, 1)[k]]) + 12, 54, vj=6) for k in range(7)]
        if r_ > 1: acorde(s, 6, (r_ * 16 + i * 2) * L7, 7, a, 72)
for o in (1, 3): s.seq(3 if o == 1 else 7, o * 16 * L7, [('B4', 4.5), ('C5', 2.5), ('A4', 4.5), ('G4', 2.5), ('A4', 4.5), ('C5', 2.5), ('F#4', 7), ('G4', 4.5), ('B4', 2.5), ('E5', 4.5), ('D5', 2.5), ('C5', 4.5), ('B4', 2.5), ('A4', 3.5), ('F#4', 3.5)], 82)
fim('m_duelo', s, 224, -19, 2.4, .22, 8000, tail=4.)
# A Maré (Rei de Prego e o fim): coro cheio, órgão, a cantiga de Íris em menor por cima
s = Score(96, 27); s.inst(0, 47, vol=112); s.inst(1, 52, vol=104); s.inst(2, 48, vol=92, pan=44); s.inst(3, 19, vol=80); s.inst(4, 43, vol=108); s.inst(5, 60, vol=92, pan=78); s.inst(6, 8, vol=84, pan=60); s.inst(7, 116, vol=100); s.inst(8, 14, vol=80); s.inst(9 + 1, 46, vol=70)
H = [('D2', 'D3 F3 A3'), ('Bb1', 'D3 F3 Bb3'), ('G1', 'D3 G3 Bb3'), ('A1', 'C#3 E3 A3'), ('D2', 'F3 A3 D4'), ('F2', 'F3 A3 C4'), ('Eb2', 'Eb3 G3 Bb3'), ('A1', 'E3 G3 C#4')]
MM = [('F5', 1.5), ('G5', .5), ('A5', 1), ('F5', 1), ('D5', 3), ('E5', 1), ('Bb4', 1.5), ('D5', .5), ('E5', 1), ('D5', 1), ('C#5', 4), ('F5', 1.5), ('G5', .5), ('A5', 1), ('D6', 1), ('C6', 2), ('A5', 2), ('Bb5', 1.5), ('A5', .5), ('G5', 1), ('Eb5', 1), ('E5', 4)]
for r_ in range(4):
    for i, (g, a) in enumerate(H):
        b = (r_ * 8 + i) * 4; a = a.split(); [s.note(4, b + k * .5, .42, n(g) + (12 if k % 2 else 0), 80, vj=8) for k in range(8)]; [s.note(0, b + t, .7, n(g) + (12 if n(g) < 36 else 0), 96 if t == 0 else 74, vj=6) for t in (0, 1.5, 2, 3)]; s.note(7, b, .6, 48, 96); s.note(7, b + 2, .6, 48, 78)
        if r_: acorde(s, 1, b, 4.05, a, 82 + 6 * (r_ == 3))
        if r_ > 1: acorde(s, 3, b, 4.05, a, 64)
        [s.note(2, b + k * .25, .24, n(a[(0, 1, 2, 1)[k % 4]]) + 12, 60 + 10 * (k % 4 == 0), vj=8) for k in range(16)] if r_ % 2 else [s.note(2, b + k * .5, .45, n(a[(0, 1, 2, 1)[k % 4]]) + 12, 66, vj=8) for k in range(8)]
        if i % 4 == 0: s.note(8, b, 6, n('D4'), 80)
s.seq(6, 32, MM, 74); s.seq(5, 96, [(a[:-1] + str(int(a[-1]) - 1), d) for a, d in MM], 86); s.seq(6, 96, MM, 70); s.seq(5, 64, [('D4', 4), ('F4', 4), ('G4', 4), ('E4', 4), ('A4', 4), ('C5', 4), ('Bb4', 4), ('A4', 4)], 80); fim('m_mare3', s, 128, -19, 2.8, .26, 7800, tail=4.)
# fim: a cantiga inteira, devagar, e acaba
s = Score(56, 28); s.inst(0, 46, vol=80, pan=48); s.inst(1, 40, vol=66, pan=78); s.inst(2, 48, vol=56); s.inst(3, 52, vol=54); s.inst(4, 8, vol=70); H = [('D3', 'A3', 'F#4'), ('B2', 'F#3', 'D4'), ('G2', 'D3', 'B3'), ('A2', 'E3', 'C#4'), ('D3', 'A3', 'F#4'), ('F#2', 'C#4', 'A3'), ('G2', 'D3', 'B3'), ('A2', 'E3', 'G3'), ('D2', 'A3', 'F#4')]
s.seq(1, 0, [(a[:-1] + str(int(a[-1]) - 1), d) for a, d in M] + [('D5', 6)], 56); s.seq(4, 16, M[11:], 50)
for i, c in enumerate(H): b = i * 4; [s.note(0, b + k * .5, 2.6, n(c[(0, 1, 2, 1, 2, 1, 2, 1)[k]]), 52 - k, jit=.02) for k in range(8 if i < 8 else 3)]; acorde(s, 2, b, 4.1 + 3 * (i == 8), c[1:], 42); i > 3 and acorde(s, 3, b, 4.1 + 3 * (i == 8), c[1:], 42)
fim('f_fim', s, 38, -23, 5., .46, 7000, False, 7.)
# Jardim Cego: caixinha de vibrafone, harpa molhada, coro baixinho, flauta que se perde (fá lídio)
s = Score(48, 71); s.inst(0, 11, vol=74, pan=78); s.inst(1, 46, vol=70, pan=44); s.inst(2, 91, vol=48); s.inst(3, 73, vol=52, pan=30); s.inst(4, 43, vol=64); s.inst(5, 52, vol=34)
G7 = [('F2', 'C3', 'A3', 'E4', 'B4'), ('G2', 'D3', 'B3', 'F4', 'A4'), ('A2', 'E3', 'C4', 'G4', 'B4'), ('D2', 'A2', 'F3', 'E4', 'C5'), ('F2', 'C3', 'G3', 'E4', 'A4'), ('E2', 'B2', 'G3', 'D4', 'B4'), ('Bb1', 'F2', 'D3', 'E4', 'A4'), ('C2', 'G2', 'E3', 'D4', 'G4')]
for i, c in enumerate(G7 * 2):
    b = i * 4; s.note(4, b, 3.8, n(c[0]), 46); acorde(s, 2, b, 4.1, c[1:4], 40); [s.note(0, b + t, 2.4, n(c[k]) + 12 * (o_), v, jit=.03, vj=5) for t, k, o_, v in ((.5, 4, 0, 46), (1.25, 3, 1, 38), (2.5, 2, 1, 40), (3.25, 4, 1, 30))]
    if i % 2 == 0: [s.note(1, b + k * .25, 2, n(x), 40 - k * 2, jit=.02) for k, x in enumerate(c)]
    if i > 7: acorde(s, 5, b, 4.1, [c[2], c[3]], 38)
s.seq(3, 16, [('B4', 3), ('A4', 1), ('E5', 2), ('D5', 2), ('C5', 3), ('B4', 1), ('G4', 4)], 46); s.seq(3, 48, [('E5', 2), ('F5', 1), ('E5', 1), ('B4', 4), ('C5', 2), ('A4', 2), ('G4', 4)], 44); fim('m_cego', s, 64, -27, 6., .52, 5000)
# mina e vila de sal: madeira batendo o turno, viola de arco cansada, harmônio, coro dos que ficaram (mi menor)
s = Score(60, 77); s.inst(0, 115, vol=66, pan=40); s.inst(1, 42, vol=82, pan=56); s.inst(2, 20, vol=44); s.inst(3, 52, vol=60, pan=74); s.inst(4, 24, vol=62, pan=86); s.inst(5, 47, vol=52); s.inst(6, 14, vol=44, pan=70)
S7 = [('E2', 'B2', 'G3', 'E4'), ('E2', 'B2', 'F#3', 'D4'), ('C2', 'G2', 'E3', 'E4'), ('D2', 'A2', 'F#3', 'D4'), ('A1', 'E2', 'C3', 'C4'), ('E2', 'B2', 'G3', 'B3'), ('F#2', 'C3', 'A3', 'D#4'), ('B1', 'F#2', 'D#3', 'B3')]
for i, c in enumerate(S7 * 2):
    b = i * 4; acorde(s, 2, b, 4, c[:3], 42); [s.note(0, b + t, .4, k, v, jit=.02, vj=6) for t, k, v in ((0, 48, 52), (2, 43, 42), (2.75, 48, 26))]; s.note(5, b, 1.5, n(c[0]) + (12 if n(c[0]) < 36 else 0), 40)
    if i % 2 or i > 7: [s.note(4, b + k * .5, 1.4, n(c[(0, 2, 3, 2, 1, 2, 3, 2)[k]]) + (12 if k % 4 == 0 else 0), 44 - (k % 2) * 8, jit=.015, vj=5) for k in range(8)]
    if i > 7: acorde(s, 3, b, 4.1, [c[2], c[3]], 50)
    if i % 8 == 0: s.note(6, b, 8, n('E4'), 40)
s.seq(1, 0, [('B3', 3), ('C4', 1), ('B3', 2), ('F#3', 2), ('G3', 3), ('A3', 1), ('F#3', 4), ('E3', 3), ('F#3', 1), ('G3', 2), ('B3', 2), ('A3', 2), ('G3', 2), ('F#3', 4)], 60); s.seq(1, 32, [('E4', 3), ('D4', 1), ('B3', 2), ('D4', 2), ('C4', 3), ('B3', 1), ('A3', 4), ('C4', 2), ('B3', 2), ('G3', 4), ('A3', 2), ('F#3', 2), ('B2', 4)], 62); fim('m_sal', s, 64, -26, 5.5, .46)
# O Capataz: marcha pesada de mina. Bigorna no contratempo, tímpanos, contrabaixo em ostinato, trombones e um violino áspero que sobe a cada volta
s = Score(100, 41); s.inst(0, 47, vol=112); s.inst(1, 116, vol=96); s.inst(2, 43, vol=106); s.inst(3, 57, vol=90, pan=78); s.inst(4, 48, vol=80, pan=44); s.inst(5, 14, vol=70, pan=88); s.inst(6, 52, vol=84); s.inst(7, 40, vol=74, pan=50); s.inst(8, 112, vol=64, pan=96)
K_ = [('C2', 'Eb3 G3 C4'), ('C2', 'Eb3 Ab3 C4'), ('Db2', 'F3 Ab3 Db4'), ('C2', 'E3 G3 Bb3'), ('F1', 'Ab3 C4 F4'), ('Eb2', 'G3 Bb3 Eb4'), ('Db2', 'F3 Ab3 Db4'), ('G1', 'B3 D4 F4')]
for r_ in range(3):
    for i, (g, a) in enumerate(K_):
        b = (r_ * 8 + i) * 4; a = a.split(); G = n(g)
        for t, w in ((0, 104), (2, 92)): s.note(0, b + t, .8, G + (12 if G < 34 else 0), w, vj=5); s.note(1, b + t, .7, 45, w, vj=5)
        for t in (1, 3): s.note(8, b + t, .5, 72, 74 + 8 * (t == 3), vj=8)
        [s.note(2, b + k * .5, .4, G + (12 if k in (3, 6) else 0), 86 - 10 * (k % 2), vj=6) for k in range(8)]
        if r_ or i > 3: [s.note(4, b + t, .4, n(x) + 12, 72, vj=6) for t in (.5, 1.5, 2.5, 3, 3.5) for x in a[:2]]
        if r_: acorde(s, 6, b, 4, a, 74)
        if r_ == 2: [s.note(1, b + t, .4, 50, 78, vj=8) for t in (1.5, 3.25, 3.5)]
        if i == 0: s.note(5, b, 6, n('C4'), 84)
for o in (32, 64): s.seq(3, o, [('C4', 2), ('G3', 1), ('Ab3', 1), ('C4', 3), ('Bb3', 1), ('Ab3', 2), ('F3', 2), ('G3', 4), ('Ab3', 2), ('C4', 2), ('Eb4', 3), ('Db4', 1), ('F4', 2), ('Db4', 2), ('D4', 2), ('B3', 2)], 84)
s.seq(7, 64, [('G5', 3), ('Ab5', 1), ('G5', 2), ('Eb5', 2), ('F5', 3), ('Ab5', 1), ('G5', 4), ('C6', 3), ('Bb5', 1), ('Bb5', 2), ('G5', 2), ('Ab5', 3), ('F5', 1), ('G5', 4)], 72); fim('m_capataz', s, 96, -19, 2.8, .26, 7500, tail=4.)
# Matias: perseguição. Pizzicato e violoncelo correndo sem parar, tambor de mão, um violino que sempre recomeça a mesma frase (mi frígio, 7 tempos: a conta nunca fecha)
s = Score(138, 17); s.inst(0, 45, vol=98, pan=46); s.inst(1, 42, vol=88, pan=78); s.inst(2, 40, vol=84, pan=56); s.inst(3, 47, vol=90); s.inst(4, 44, vol=60, pan=30); s.inst(5, 32, vol=92, pan=64)
B7 = ['E2', 'E2', 'F2', 'E2', 'C2', 'D2', 'E2', 'B1']
for i, k in enumerate(B7 * 2):
    b = i * 7; q = n(k); s.note(5, b, 1.4, q, 84); s.note(5, b + 3, .9, q + 7, 66); s.note(5, b + 5, .9, q + 12, 70); s.note(3, b, 1.5, q, 78); s.note(3, b + 4, .8, q, 50); s.note(3, b + 5.5, .8, q, 60)
    [s.note(0, b + j * .5, .4, q + 12 + (0, 7, 12, 7, 13, 12, 7, 0, 7, 12, 15, 12, 7, 5)[j], 74 if j in (0, 6, 10) else 52, jit=.008, vj=6) for j in range(14)]
    if i > 3: [s.note(1, b + t, d, q + 12 + o, 70, jit=.01, vj=5) for t, d, o in ((0, .9, 0), (1, .9, 1), (2, 1.8, 0), (4, .9, 3), (5, .9, 1), (6, .9, 0))]
    if i % 4 == 3: s.note(4, b, 6.6, q + 24, 52); s.note(4, b, 6.6, q + 25, 46)
for a in (28, 56, 84): s.seq(2, a, [('E5', 1.5), ('F5', .5), ('E5', 1), ('C5', 1), ('D5', 1), ('B4', 2), ('E5', 1.5), ('F5', .5), ('G5', 1), ('F5', 1), ('E5', 1), ('D5', 2), ('C5', 1), ('B4', 1), ('C5', 2), ('A4', 3), ('B4', 5), (None, 2)], 74)
fim('m_matias', s, 112, -19.5, 2., .24, 7600, tail=4.)
# A Santa: capela. Coro e órgão numa ladainha lenta, sinos, e o bombo entrando por baixo como quem sobe a escada (dó menor harmônico)
s = Score(84, 23); s.inst(0, 19, vol=72); s.inst(1, 52, vol=96, pan=54); s.inst(2, 14, vol=70, pan=78); s.inst(3, 47, vol=100); s.inst(4, 48, vol=78, pan=40); s.inst(5, 43, vol=88, pan=70); s.inst(6, 53, vol=70, pan=74)
CS = [('C2', 'G3', 'C4', 'Eb4'), ('Ab1', 'Ab3', 'C4', 'Eb4'), ('F2', 'Ab3', 'C4', 'F4'), ('G1', 'G3', 'B3', 'F4'), ('C2', 'G3', 'C4', 'Eb4'), ('Db2', 'Ab3', 'Db4', 'F4'), ('G1', 'G3', 'B3', 'D4'), ('C2', 'G3', 'C4', 'G4')]
for i, c in enumerate(CS * 2):
    b = i * 6; acorde(s, 0, b, 6, c[1:], 48); acorde(s, 1, b, 5.8, c[1:], 64 + 8 * (i > 7)); s.note(5, b, 5.8, n(c[0]), 74); s.note(0, b, 6, n(c[0]), 56)
    for t, v in ((0, 92), (1.5, 48), (3, 74), (4.5, 48), (5.25, 58)): s.note(3, b + t, 1.2, n(c[0]), v if i > 1 else v - 26, vj=5)
    if i % 2 == 0: s.note(2, b, 5, n(c[1]) + 12, 60)
    if i > 7: [s.note(4, b + j * .5, .42, n(c[1 + (j % 3)]) + 12 * (j % 4 == 3), 66 if j % 3 == 0 else 50, jit=.01, vj=5) for j in range(12)]
s.seq(6, 24, [('G5', 2), ('Ab5', 1), ('G5', 3), ('F5', 2), ('Eb5', 1), ('F5', 3), ('D5', 2), ('Eb5', 1), ('D5', 3), ('C5', 6)], 66); s.seq(6, 72, [('C6', 2), ('B5', 1), ('C6', 3), ('Ab5', 2), ('G5', 1), ('F5', 3), ('G5', 2), ('F5', 1), ('D5', 3), ('C5', 6)], 72); fim('m_santa', s, 96, -19.5, 4., .34, 6800, tail=5.)
# ---------------- leva 2. Pátio da Caçada: uma trompa que chama e ninguém responde (ré menor, bem devagar)
s = Score(54, 31); s.inst(0, 60, vol=74, pan=40); s.inst(1, 46, vol=70, pan=78); s.inst(2, 42, vol=78, pan=54); s.inst(3, 48, vol=52); s.inst(4, 47, vol=56); s.inst(5, 60, vol=40, pan=100)
C9 = [('D2', 'A2', 'F3', 'D4'), ('D2', 'A2', 'E3', 'C4'), ('Bb1', 'F2', 'D3', 'Bb3'), ('A1', 'E2', 'C3', 'A3'), ('G1', 'D2', 'Bb2', 'G3'), ('D2', 'A2', 'F3', 'A3'), ('Bb1', 'F2', 'D3', 'F3'), ('A1', 'E2', 'C#3', 'G3')]
for i, c in enumerate(C9 * 2):
    b = i * 4; s.note(2, b, 3.9, n(c[0]) + 12, 54); acorde(s, 3, b, 4.1, c[1:], 34 + 8 * (i > 7)); [s.note(1, b + t, 2, n(x) + 12, 44, jit=.03, vj=6) for t, x in ((1, c[1]), (1.5, c[2]), (2, c[3]))]
    if i % 4 == 0: s.note(4, b, 3, n('D2'), 46)
CH_ = [('D4', 1), ('A4', 3), (None, 4), ('D4', .5), ('F4', .5), ('A4', 3), ('G4', 1), ('F4', 3), (None, 3), ('E4', 4)]; s.seq(0, 4, CH_, 58); s.seq(5, 10, [('D4', 1), ('A4', 3)], 34); s.seq(0, 36, CH_, 62); s.seq(5, 42, [('D4', 1), ('A4', 3)], 36); fim('m_canil', s, 64, -25, 6., .5, 4800)
# A Matilha: corrida em 6. Graves que rosnam, tambor por todo lado, violinos que se respondem de um lado e do outro (si menor)
s = Score(152, 37); s.inst(0, 43, vol=104, pan=60); s.inst(1, 42, vol=94, pan=46); s.inst(2, 40, vol=80, pan=16); s.inst(3, 40, vol=80, pan=112); s.inst(4, 116, vol=104); s.inst(5, 47, vol=96); s.inst(6, 44, vol=62); s.inst(7, 57, vol=82, pan=70)
M8 = ['B1', 'B1', 'C2', 'B1', 'G1', 'A1', 'Bb1', 'F#1']
for i, k in enumerate(M8 * 3):
    b = i * 6; q = n(k); g = i // 8
    [s.note(0, b + t, .7, q, v, vj=5) for t, v in ((0, 92), (1, 58), (1.5, 66), (3, 82), (4, 56), (5, 70))]; [s.note(1, b + j * .5, .42, q + 12 + (0, 0, 1, 0, 0, 3, 0, 0, 1, 0, 6, 1)[j], 78 if j % 6 == 0 else 54, jit=.008, vj=6) for j in range(12)]
    [s.note(4, b + t, .5, 40 + o, v, vj=6) for t, o, v in ((0, 0, 100), (1.5, 5, 60), (2, 5, 66), (3, 0, 90), (4.5, 7, 62), (5, 7, 70), (5.5, 7, 76))]
    if g: L_ = (0, 1, 0, -1, 0, 3); [s.note(2 if i % 2 else 3, b + j, .8, q + 36 + L_[j], 66, vj=5) for j in range(6)]; [s.note(3 if i % 2 else 2, b + j + .5, .4, q + 36 + L_[j], 52, vj=5) for j in range(6)]
    if g == 2: s.note(7, b, 2.6, q + 24, 82); s.note(7, b + 3, 2.6, q + 25, 78); s.note(5, b, 1, q + 12, 84); s.note(5, b + 4.5, 1, q + 12, 70)
    if i % 4 == 3: s.note(6, b, 5.7, q + 36, 58); s.note(6, b, 5.7, q + 42, 52)
s.seq(7, 48, [('B3', 2), ('C4', 1), ('B3', 3), ('F#3', 3), ('G3', 3), ('E4', 2), ('D4', 1), ('C4', 3), ('B3', 6)], 74); fim('m_matilha', s, 144, -19, 1.8, .22, 7600, tail=3.5)
# O Montador: a caçada de verdade. Trompas em chamada, cordas a galope, tímpano (ré menor, 6/8)
s = Score(132, 41); s.inst(0, 60, vol=104, pan=44); s.inst(1, 61, vol=84, pan=80); s.inst(2, 48, vol=90, pan=36); s.inst(3, 43, vol=98, pan=66); s.inst(4, 47, vol=104); s.inst(5, 45, vol=78, pan=90); s.inst(6, 52, vol=70); s.inst(7, 60, vol=70, pan=96)
G8 = [('D2', 'F3', 'A3', 'D4'), ('D2', 'F3', 'A3', 'D4'), ('Bb1', 'F3', 'Bb3', 'D4'), ('C2', 'E3', 'G3', 'C4'), ('D2', 'F3', 'A3', 'D4'), ('G1', 'D3', 'G3', 'Bb3'), ('Bb1', 'D3', 'F3', 'Bb3'), ('A1', 'E3', 'A3', 'C#4')]
for i, c in enumerate(G8 * 4):
    b = i * 3; q = n(c[0]); g = i // 8 # tempo = colcheia pontuada em grupos de três
    [s.note(3, b + t, .4, q + (12 if t > 2 else 0), v, vj=5) for t, v in ((0, 90), (.5, 54), (1, 66), (1.5, 80), (2, 54), (2.5, 66))]; [s.note(2, b + t, .34, n(x), v, jit=.006, vj=5) for t, v in ((0, 80), (1, 52), (1.5, 72), (2.5, 56)) for x in c[1:]]
    s.note(4, b, .9, q + 12, 88 if i % 2 == 0 else 66); s.note(4, b + 1.5, .5, q + 12, 58)
    if i % 4 == 3: [s.note(4, b + 2 + j * .25, .24, q + 12, 60 + j * 9) for j in range(4)]
    if g in (1, 3): acorde(s, 1, b, 2.7, c[1:], 66)
    if g == 2: [s.note(5, b + j * .5, .4, n(c[1 + j % 3]) + 12, 62, vj=6) for j in range(6)]; acorde(s, 6, b, 2.9, c[1:], 62)
T1 = [('D4', 1), ('D4', .5), ('A4', 1.5), ('A4', 1), ('F4', .5), ('D4', 1.5), ('D4', 1), ('F4', .5), ('Bb4', 1.5), ('G4', 1), ('E4', .5), ('C4', 1.5), ('D4', 1), ('F4', .5), ('A4', 1), ('D5', 2), ('Bb4', .5), ('G4', 1), ('F4', 1), ('D4', .5), ('F4', 1.5), ('E4', 1.5), ('A4', 1.5)]
s.seq(0, 0, T1, 84); s.seq(0, 24, T1, 90); s.seq(7, 25.5, T1[:9], 56); s.seq(0, 72, T1, 94); s.seq(7, 73.5, T1[:9], 62); s.seq(0, 48, [('A4', 3), ('F4', 3), ('G4', 3), ('E4', 3), ('F4', 3), ('D4', 3), ('F4', 3), ('E4', 3)], 74); fim('m_caca', s, 96, -18.5, 2.4, .24, 7600, tail=4.)
# a trompa de caça que o jogador toca (uma vez só, sem repetir)
s = Score(60, 43); s.inst(0, 60, vol=110, pan=60); s.inst(1, 60, vol=60, pan=100); s.seq(0, 0, [('D3', .35), ('A3', 1.9)], 104); s.seq(0, 2.35, [('A3', .3), ('D4', 2.2)], 108); s.seq(1, 2.9, [('A3', .3), ('D4', 2.)], 50); fim('trompa', s, 6, -16, 4.5, .42, 5200, volta=False, tail=3.)
# ---------------- leva 3. Lazareto: caixinha de música que alguém esqueceu de dar corda, sobre um acorde doente (fá# menor, lento)
s = Score(50, 51); s.inst(0, 10, vol=66, pan=78); s.inst(1, 48, vol=52); s.inst(2, 42, vol=76, pan=46); s.inst(3, 71, vol=58, pan=40); s.inst(4, 89, vol=36); s.inst(5, 11, vol=44, pan=94)
C1 = [('F#2', 'C#3', 'A3', 'E4'), ('D2', 'A2', 'F#3', 'C#4'), ('B1', 'F#2', 'D3', 'A3'), ('C#2', 'G#2', 'E3', 'B3'), ('F#2', 'C#3', 'A3', 'D4'), ('D2', 'A2', 'F3', 'C#4'), ('G2', 'D3', 'Bb3', 'D4'), ('C#2', 'G#2', 'F3', 'B3')]
CX = [('C#6', 1), ('A5', .5), ('F#5', .5), ('G#5', 1), ('E5', 1), (None, .5), ('F#5', .5), ('A5', 1), ('D6', 2), ('C#6', 1), ('B5', .5), ('A5', .5), ('G#5', 1), ('B5', 1), ('A5', 1.5), ('F#5', .5), (None, 2)]
for i, c in enumerate(C1 * 2): b = i * 4; s.note(2, b, 3.9, n(c[0]), 52); acorde(s, 1, b, 4.1, c[1:], 34 + 6 * (i > 7)); s.note(4, b, 4.1, n(c[2]) + 12, 28)
s.seq(0, 2, CX, 58); s.seq(0, 34, CX[:9], 60); s.seq(5, 45, CX[9:], 40); s.seq(3, 18, [('F#4', 3), ('E4', 1), ('D4', 3), ('C#4', 1), ('B3', 4), (None, 2)], 46); fim('m_lazareto', s, 64, -25.5, 5., .46, 5000)
# O Cirurgião: uma valsa de sala de aula, cada vez mais costurada (dó menor, em 3)
s = Score(158, 53); s.inst(0, 43, vol=98, pan=54); s.inst(1, 45, vol=78, pan=80); s.inst(2, 40, vol=90, pan=40); s.inst(3, 42, vol=84, pan=66); s.inst(4, 6, vol=66, pan=88); s.inst(5, 47, vol=88); s.inst(6, 44, vol=62); s.inst(7, 57, vol=78)
W9 = [('C2', 'Eb3', 'G3'), ('C2', 'Eb3', 'G3'), ('Ab1', 'Eb3', 'Ab3'), ('F2', 'C3', 'Ab3'), ('D2', 'F3', 'Ab3'), ('G1', 'F3', 'B3'), ('C2', 'Eb3', 'G3'), ('G1', 'D3', 'B3')]
for i, c in enumerate(W9 * 6):
    b = i * 3; g = i // 16; s.note(0, b, .9, n(c[0]), 88, vj=5); [s.note(1, b + t, .35, n(x) + 12, 62, vj=6) for t in (1, 2) for x in c[1:]]; [s.note(4, b + t * .5, .4, n(c[1 + t % 2]) + 12 + 12 * (t % 3 == 2), 54 + 10 * (g == 2), jit=.006, vj=6) for t in range(6)] if g else None
    if g == 1 and i % 2 == 0: s.note(6, b, 5.7, n(c[2]) + 12, 52)
    if g == 2: s.note(5, b, .8, n(c[0]), 84, vj=6); s.note(5, b + 2, .5, n(c[0]), 56, vj=6); s.note(7, b, .8, n(c[1]), 72, vj=6)
VA = [('G4', 2), ('Ab4', 1), ('G4', 2), ('Eb4', 1), ('C5', 3), ('Ab4', 2), ('F4', 1), ('D5', 2), ('C5', 1), ('B4', 2), ('Ab4', 1), ('G4', 3), ('B3', 2), ('D4', 1)]
VB = [('C5', 1), ('B4', 1), ('C5', 1), ('Eb5', 2), ('D5', 1), ('C5', 1), ('Ab4', 1), ('Eb5', 1), ('F5', 2), ('Eb5', 1), ('D5', 1), ('C5', 1), ('Ab4', 1), ('G4', 2), ('F5', 1), ('Eb5', 3), ('D5', 2), ('B4', 1)]
s.seq(2, 0, VA, 84); s.seq(3, 24, VA, 88); s.seq(2, 48, VB, 90); s.seq(3, 49, VA[:9], 60); s.seq(2, 72, VB, 92); s.seq(2, 96, VA, 98); s.seq(3, 97.5, VA[:10], 70); s.seq(2, 120, VB, 100); s.seq(3, 120, VA, 78); fim('m_cirurgiao', s, 144, -18.8, 2., .24, 7600, tail=4.)
# O Leitor: órgão baixo, pizzicato que conta as páginas, e paradas de silêncio (lá menor)
s = Score(124, 57); s.inst(0, 19, vol=62); s.inst(1, 45, vol=88, pan=44); s.inst(2, 43, vol=96, pan=60); s.inst(3, 52, vol=66); s.inst(4, 48, vol=70); s.inst(5, 47, vol=92); s.inst(6, 58, vol=78, pan=74); s.inst(7, 11, vol=60, pan=92)
L9 = [('A1', 'E3', 'A3', 'C4'), ('A1', 'F3', 'A3', 'D4'), ('Bb1', 'F3', 'Bb3', 'D4'), ('E2', 'E3', 'G#3', 'D4'), ('F2', 'F3', 'A3', 'C4'), ('D2', 'F3', 'A3', 'D4'), ('B1', 'F3', 'G#3', 'D4'), ('E2', 'E3', 'G#3', 'B3')]
for i, c in enumerate(L9 * 3):
    b = i * 4; g = i // 8; cala = i % 8 == 7 # no fim de cada volta, meio compasso de silêncio
    [s.note(1, b + j * .5, .3, n(c[1 + (0, 1, 2, 1, 0, 2, 1, 2)[j]]) + 12, 78 if j % 4 == 0 else 56, jit=.006, vj=6) for j in range(4 if cala else 8)]; [s.note(2, b + t, .8, n(c[0]), v, vj=5) for t, v in ((0, 90), (1.5, 66), (2, 74), (3, 70)) if not cala or t < 2]
    acorde(s, 0, b, 1.9 if cala else 3.9, c[1:], 48 + 6 * g); s.note(5, b, 1, n(c[0]) + 12, 70 + 8 * g)
    if g: acorde(s, 4, b, 1.8 if cala else 3.9, [c[1], c[3]], 60); s.note(3, b, 1.8 if cala else 3.9, n(c[3]) + 12, 56)
    if g == 2 and not cala: [s.note(5, b + t, .4, n(c[0]) + 12, 72, vj=6) for t in (2.5, 3, 3.5)]
LV = [('A4', 1.5), ('B4', .5), ('C5', 2), ('D5', 1.5), ('C5', .5), ('A4', 2), ('Bb4', 1.5), ('A4', .5), ('F4', 2), ('G#4', 3), (None, 1), ('A4', 1.5), ('C5', .5), ('F5', 2), ('E5', 1.5), ('D5', .5), ('A4', 2), ('G#4', 1.5), ('B4', .5), ('D5', 2), ('E5', 2)]
s.seq(6, 32, LV, 74); s.seq(7, 32, LV, 44); s.seq(6, 64, LV, 86); s.seq(4, 64, LV, 72); fim('m_leitor', s, 96, -19, 3., .32, 7000, tail=5.)
# ---------------- leva 4. Cemitério de Navios: 6/8 devagar, sanfona longe, sino de bordo, cello (mi menor, balança como casco parado)
s = Score(46, 61); s.inst(0, 21, vol=50, pan=84); s.inst(1, 43, vol=84, pan=58); s.inst(2, 14, vol=48, pan=100); s.inst(3, 42, vol=74, pan=44); s.inst(4, 52, vol=46); s.inst(5, 46, vol=56, pan=30)
Q1 = [('E2', 'B2', 'G3', 'B3'), ('C2', 'G2', 'E3', 'B3'), ('A1', 'E2', 'C3', 'G3'), ('B1', 'F#2', 'D#3', 'A3'), ('E2', 'B2', 'G3', 'D4'), ('G1', 'D2', 'B2', 'G3'), ('F2', 'C3', 'A3', 'E4'), ('B1', 'F#2', 'A3', 'D#4')]
for i, c in enumerate(Q1 * 2):
    b = i * 3; s.note(1, b, 2.9, n(c[0]), 58); acorde(s, 4, b, 3.1, c[1:3], 34 + 6 * (i > 7)); [s.note(5, b + k * .5, 2, n(c[(0, 1, 2, 3, 2, 1)[k]]) + 12, 44 - k * 2, jit=.02, vj=6) for k in range(6)]
    if i % 4 == 0: s.note(2, b, 6, n('E4'), 50); s.note(2, b + .33, 6, n('E4'), 40)
s.seq(0, 0, [('B4', 1.5), ('A4', .5), ('G4', 1), ('E4', 3), ('C5', 1.5), ('B4', .5), ('A4', 1), ('F#4', 3), ('G4', 1.5), ('A4', .5), ('B4', 1), ('D5', 2), ('B4', 1), ('C5', 1.5), ('A4', 1.5), ('F#4', 3)], 52); s.seq(3, 24, [('E4', 2), ('G4', 1), ('B4', 3), ('A4', 2), ('G4', 1), ('F#4', 3), ('E4', 2), ('D4', 1), ('G4', 3), ('F4', 1.5), ('E4', 1.5), ('D#4', 3)], 60); fim('m_cemiterio', s, 48, -25.5, 5., .44, 4800)
# Os Irmãos Faria: a mesma cantiga de remo, cortada ao meio. Sanfona num lado, rabeca no outro, nunca juntas, até o fim da volta (lá menor, 6/8)
s = Score(126, 63); s.inst(0, 21, vol=88, pan=22); s.inst(1, 110, vol=88, pan=106); s.inst(2, 43, vol=100, pan=60); s.inst(3, 45, vol=74, pan=74); s.inst(4, 116, vol=92); s.inst(5, 48, vol=72); s.inst(6, 58, vol=74, pan=44)
RF = [('A1', 'E3', 'A3', 'C4'), ('A1', 'E3', 'A3', 'C4'), ('F1', 'F3', 'A3', 'C4'), ('G1', 'D3', 'G3', 'B3'), ('A1', 'E3', 'A3', 'C4'), ('D2', 'F3', 'A3', 'D4'), ('E2', 'E3', 'G#3', 'B3'), ('E2', 'E3', 'G#3', 'D4')]
for i, c in enumerate(RF * 6):
    b = i * 3; g = i // 16; [s.note(2, b + t, .7, n(c[0]) + 12 * (t == 1.5), v, vj=5) for t, v in ((0, 96), (1.5, 78))]; [s.note(3, b + t, .3, n(x) + 12, 62, jit=.006, vj=6) for t in (1, 1.25, 2.5) for x in c[2:]]; s.note(4, b, 1, n('A1'), 92 if i % 2 == 0 else 74, vj=5); s.note(4, b + 1.5, .7, n('E2'), 66, vj=6)
    if g: acorde(s, 5, b, 2.9, c[1:], 56 + 8 * g)
    if g == 2: [s.note(4, b + t, .3, n('A1'), 62, vj=6) for t in (2, 2.25, 2.5, 2.75)]; s.note(6, b, 2.6, n(c[0]) + 12, 74)
F1, F2 = [('A4', 1), ('B4', .5), ('C5', 1), ('A4', .5), ('E5', 1.5), ('C5', 1.5)], [('D5', 1), ('C5', .5), ('B4', 1), ('G4', .5), ('A4', 3)]
F3, F4 = [('C5', 1), ('D5', .5), ('E5', 1), ('C5', .5), ('F5', 1.5), ('D5', 1.5)], [('E5', 1), ('D5', .5), ('B4', 1), ('G#4', .5), ('A4', 1.5), ('E4', 1.5)]
for v in range(2):
    o = v * 48
    for j, (x, y) in enumerate(((F1, F2), (F3, F4), (F1, F2), (F3, F4))): s.seq(0, o + j * 12, x, 92); s.seq(1, o + j * 12 + 6, y, 92)
for j, (x, y) in enumerate(((F1, F2), (F3, F4), (F1, F2), (F3, F4))): [s.seq(q, 96 + j * 12, x + y, 94) for q in (0, 1)]
fim('m_faria', s, 144, -18.6, 1.9, .20, 7600, tail=4.)
# Almirante Ferrugem: marcha de quatro batidas que não anda; a quarta é sempre a mais pesada (ré menor, com o sino da hora)
s = Score(112, 67); s.inst(0, 58, vol=92, pan=48); s.inst(1, 60, vol=82, pan=84); s.inst(2, 43, vol=100, pan=62); s.inst(3, 47, vol=104); s.inst(4, 116, vol=88); s.inst(5, 48, vol=82, pan=40); s.inst(6, 14, vol=66, pan=96); s.inst(7, 52, vol=70)
MA = [('D2', 'D3', 'F3', 'A3'), ('D2', 'D3', 'F3', 'Bb3'), ('C2', 'C3', 'E3', 'G3'), ('A1', 'C#3', 'E3', 'A3'), ('Bb1', 'D3', 'F3', 'Bb3'), ('G1', 'D3', 'G3', 'Bb3'), ('Eb2', 'Eb3', 'G3', 'Bb3'), ('A1', 'C#3', 'G3', 'A3')]
for i, c in enumerate(MA * 4):
    b = i * 4; g = i // 8; [s.note(3, b + t, .6, n(c[0]) + 12, v, vj=4) for t, v in ((0, 74), (1, 74), (2, 74), (3, 106))]; [s.note(4, b + t, .3, n('D2'), v, vj=5) for t, v in ((3, 100), (3.5, 64), (3.75, 70))]; [s.note(2, b + t, .45, n(c[0]) + (12 if t % 1 else 0), 82 if t % 1 == 0 else 58, vj=5) for t in (0, .5, 1, 1.5, 2, 2.5, 3)]
    [s.note(5, b + t * .25, .2, n(c[1 + (t % 3)]) + 12, 70 if t % 4 == 0 else 48, jit=.005, vj=6) for t in range(16)] if g else acorde(s, 5, b, 3.6, c[1:], 54)
    if i % 8 == 0: [s.note(6, b + t, 5, n('D5'), 62) for t in (0, .5, 1.5, 2)]
    if g > 1: acorde(s, 7, b, 3.9, c[1:], 60)
MT = [('D4', 1), ('A3', .5), ('D4', .5), ('F4', 1), ('A4', 1), ('Bb4', 1.5), ('A4', .5), ('F4', 1), ('D4', 1), ('E4', 1), ('C4', .5), ('E4', .5), ('G4', 1), ('C5', 1), ('A4', 2), ('C#4', 2), ('D4', 1), ('F4', .5), ('Bb4', .5), ('D5', 2), ('C5', 1), ('Bb4', 1), ('G4', 2), ('G4', 1), ('Bb4', .5), ('Eb5', .5), ('D5', 1), ('Bb4', 1), ('A4', 3), (None, 1)]
s.seq(0, 0, MT, 84); s.seq(1, 32, MT, 88); s.seq(0, 64, MT, 92); s.seq(1, 65, MT[:16], 62); s.seq(0, 96, MT, 98); s.seq(1, 96, [(k and k[:-1] + str(int(k[-1]) - 1), d) for k, d in MT], 90); fim('m_almirante', s, 128, -18.6, 2.6, .26, 7200, tail=4.)
# Gaspar: três batidas e silêncio, o compasso inteiro (mi menor, três por quatro). Trompa e violoncelo em cima, marreta no tambor
s = Score(126, 73); s.inst(0, 60, vol=88, pan=50); s.inst(1, 42, vol=92, pan=84); s.inst(2, 43, vol=104, pan=62); s.inst(3, 47, vol=106); s.inst(4, 116, vol=96); s.inst(5, 48, vol=82, pan=38); s.inst(6, 52, vol=74); s.inst(7, 58, vol=86, pan=72)
GP_ = [('E2', 'E3', 'G3', 'B3'), ('E2', 'E3', 'A3', 'C4'), ('D2', 'D3', 'F#3', 'A3'), ('B1', 'D#3', 'F#3', 'B3'), ('C2', 'E3', 'G3', 'C4'), ('A1', 'E3', 'A3', 'C4'), ('F2', 'F3', 'A3', 'C4'), ('B1', 'D#3', 'A3', 'B3')]
for i, c in enumerate(GP_ * 5):
    b = i * 3; g = i // 8; [s.note(3, b + t, .4, n(c[0]) + 12, v, vj=3) for t, v in ((0, 104), (.5, 86), (1, 92))]; [s.note(4, b + t, .3, n('E2'), v, vj=4) for t, v in ((0, 98), (.5, 78), (1, 84))]
    s.note(2, b, 1.4, n(c[0]), 84); s.note(2, b + 2, .9, n(c[0]) + 7, 66)
    if g: [s.note(5, b + 1.5 + t * .25, .2, n(c[1 + (t % 3)]) + 12, 66 if t % 2 == 0 else 48, jit=.005, vj=6) for t in range(6)]
    else: acorde(s, 5, b, 2.7, c[1:], 52)
    if g > 1: acorde(s, 6, b, 2.9, c[1:], 58)
GM = [('E4', 1.5), ('G4', .5), ('B4', 1), ('C5', 1.5), ('B4', .5), ('A4', 1), ('F#4', 1.5), ('A4', .5), ('D5', 1), ('D#5', 2), ('B4', 1), ('G4', 1.5), ('E4', .5), ('C5', 1), ('C5', 1), ('B4', 1), ('A4', 1), ('F4', 1.5), ('A4', .5), ('C5', 1), ('B4', 3)]
s.seq(1, 0, GM, 84); s.seq(0, 24, GM, 88); [s.seq(q, 48, GM, 92) for q in (0, 1)]; s.seq(7, 72, GM, 94); s.seq(1, 73.5, GM[:14], 64); [s.seq(q, 96, GM, 98) for q in (0, 7)]; fim('m_pedreiro', s, 120, -18.6, 2.2, .24, 7200, tail=4.)
# A Coisa do Rio: sete tempos, contrabaixos que sobem e afundam, coro sem palavras, tambor de casco (dó# menor)
s = Score(138, 71); s.inst(0, 43, vol=108, pan=58); s.inst(1, 44, vol=84, pan=40); s.inst(2, 52, vol=88); s.inst(3, 116, vol=108); s.inst(4, 58, vol=88, pan=80); s.inst(5, 60, vol=84, pan=94); s.inst(6, 47, vol=100); s.inst(7, 48, vol=80, pan=34)
RC = [('C#2', 'G#2', 'E3', 'G#3'), ('C#2', 'A2', 'E3', 'A3'), ('D2', 'A2', 'F3', 'A3'), ('B1', 'F#2', 'D3', 'F#3'), ('C#2', 'G#2', 'E3', 'C#4'), ('F#2', 'C#3', 'A3', 'C#4'), ('G2', 'D3', 'Bb3', 'D4'), ('G#1', 'D#3', 'F#3', 'C4')]
for i, c in enumerate(RC * 3):
    b = i * 7; g = i // 8; q = n(c[0]); [s.note(0, b + k * .5, .4, q + d, 92 if k in (0, 4, 8, 11) else 62, jit=.005, vj=5) for k, d in enumerate((0, 0, 7, 0, 8, 0, 7, 0, 12, 7, 0, 13, 12, 7))]; [s.note(3, b + t, .8, n('C2'), v, vj=5) for t, v in ((0, 104), (2, 72), (4, 96), (5.5, 82))]; s.note(6, b, 1, q + 12, 86)
    acorde(s, 1, b, 6.8, [c[2], c[3]], 54 + 8 * g)
    if g: acorde(s, 2, b, 6.9, c[1:], 58 + 8 * g)
    if g == 2: [s.note(3, b + t, .4, n('G2'), 66, vj=6) for t in (1, 3, 5, 6, 6.5)]; s.note(4, b, 3.8, q + 12, 86); s.note(4, b + 4, 2.8, q + 19, 78)
RT = [('G#4', 4), ('A4', 1.5), ('G#4', 1.5), ('E4', 4), ('C#4', 3), ('F4', 4), ('A4', 3), ('F#4', 4), ('D4', 3), ('E4', 2), ('G#4', 2), ('C#5', 3), ('C#5', 4), ('A4', 3), ('Bb4', 4), ('D5', 3), ('C5', 4), ('G#4', 3)]
s.seq(5, 56, RT, 84); s.seq(5, 112, RT, 94); s.seq(7, 112, [(k[:-1] + str(int(k[-1]) + 1), d) for k, d in RT], 76); fim('m_coisa', s, 168, -18.4, 3., .30, 6800, tail=5.)
# O Par do Baile: valsa em lá menor. Caixa de música e harpa seguram o três por quatro; violino canta, oboé responde; na segunda metade a orquestra entra (96,8 por minuto: o tempo do golpe no jogo)
s = Score(60 / .62, 81); s.inst(0, 10, vol=78, pan=86); s.inst(1, 46, vol=76, pan=44); s.inst(2, 45, vol=78, pan=58); s.inst(3, 43, vol=98); s.inst(4, 40, vol=88, pan=54); s.inst(5, 68, vol=80, pan=80); s.inst(6, 48, vol=70); s.inst(7, 47, vol=88); s.inst(8, 42, vol=82, pan=88)
VH = [('A2', 'C4', 'E4', 'A4'), ('E2', 'C4', 'E4', 'A4'), ('D2', 'D4', 'F4', 'A4'), ('A2', 'D4', 'F4', 'A4'), ('E2', 'D4', 'G#4', 'B4'), ('B2', 'D4', 'G#4', 'B4'), ('A2', 'C4', 'E4', 'A4'), ('E2', 'C4', 'E4', 'A4'), ('F2', 'C4', 'F4', 'A4'), ('C3', 'C4', 'F4', 'A4'), ('G2', 'B3', 'F4', 'G4'), ('C3', 'C4', 'E4', 'G4'), ('Bb2', 'D4', 'F4', 'Bb4'), ('E2', 'D4', 'G#4', 'B4'), ('A2', 'C4', 'E4', 'A4'), ('E2', 'B3', 'D4', 'G#4')]
for i, c in enumerate(VH * 2):
    b = i * 3; g = i // 8; s.note(3, b, 1.1, n(c[0]) - (12 if c[0][-1] == '3' else 0), 84); [acorde(s, 2, b + t, .4, c[1:], 58 + 6 * (g > 1)) for t in (1, 2)]
    if g in (0, 1): [s.note(0, b + t, 1.2, n(c[1 + k % 3]) + 12, 52 - 6 * (k > 0), jit=.004, vj=3) for k, t in enumerate((0, .5, 1, 1.5, 2, 2.5))]
    else: [s.note(1, b + t * .5, 1.2, n(c[1 + t % 3]) + 12 * (t // 3), 60, jit=.004) for t in range(6)]; acorde(s, 6, b, 2.9, c[1:], 58); s.note(7, b, .8, n('A2') if i % 2 == 0 else n('E2'), 72)
VM = [('E5', 2), ('A5', 1), ('G#5', 1.5), ('A5', .5), ('B5', 1), ('A5', 2), ('F5', 1), ('D5', 3), ('B4', 2), ('E5', 1), ('D5', 1.5), ('C5', .5), ('B4', 1), ('C5', 2), ('B4', 1), ('A4', 3), ('C5', 2), ('F5', 1), ('E5', 1.5), ('F5', .5), ('A5', 1), ('G5', 2), ('D5', 1), ('E5', 3), ('F5', 1), ('D5', 1), ('Bb4', 1), ('G#4', 1), ('B4', 1), ('E5', 1), ('A4', 3), (None, 1), ('B4', 1), ('D5', 1)]
s.seq(4, 0, VM, 76); s.seq(4, 48, VM, 90); s.seq(6, 48, VM, 70); s.seq(5, 24, [(k and k[:-1] + str(int(k[-1]) - 1), d) for k, d in VM[15:]], 54); s.seq(8, 48, [('A3', 3), ('C4', 2), ('B3', 1), ('A3', 3), ('F3', 3), ('E3', 3), ('G#3', 3), ('A3', 2), ('B3', 1), ('C4', 3), ('F3', 3), ('A3', 3), ('B3', 3), ('C4', 3), ('D4', 3), ('B3', 3), ('C4', 3), ('G#3', 3)], 72); fim('m_valsa', s, 96, -19.6, 2.6, .28, 7600, tail=5.)
# As Termas do Rei: ré dórico, devagar. Celesta e vibrafone pingam como goteira, cordas graves seguram o vapor, clarineta canta uma cantiga de ninar que não termina
s = Score(58, 91); s.inst(0, 8, vol=74, pan=88); s.inst(1, 11, vol=72, pan=40); s.inst(2, 48, vol=62); s.inst(3, 43, vol=80); s.inst(4, 71, vol=80, pan=56); s.inst(5, 46, vol=66, pan=78); s.inst(6, 52, vol=46); s.inst(7, 73, vol=62, pan=74)
TM = [('D2', 'A3', 'D4', 'F4'), ('B1', 'A3', 'D4', 'F4'), ('G2', 'B3', 'D4', 'G4'), ('A2', 'C4', 'E4', 'G4'), ('Bb1', 'Bb3', 'D4', 'F4'), ('F2', 'A3', 'C4', 'F4'), ('G2', 'Bb3', 'D4', 'E4'), ('A2', 'A3', 'C#4', 'E4')]
for i, c in enumerate(TM * 2):
    b = i * 4; g = i // 8; s.note(3, b, 3.9, n(c[0]), 58 + 8 * g); acorde(s, 2, b, 4.1, c[1:], 46 + 8 * g)
    for k, t in enumerate((0, .75, 1.5, 2.75, 3.25) if i % 2 == 0 else (.5, 1.25, 2.5, 3.5)): s.note(0, b + t, 1.4, n(c[1 + (k * 2 + i) % 3]) + 24, 50 - 4 * k, jit=.02, vj=8)
    s.note(1, b + (1 if i % 2 else 2), 2.4, n(c[3]) + 12, 52, jit=.02); s.note(1, b + 3, 2.4, n(c[2]) + 12, 44, jit=.02)
    if g: acorde(s, 6, b, 4.1, c[2:], 44); [s.note(5, b + k * .5, 1.6, n(c[1 + k % 3]) + (12 if k > 2 else 0), 46, jit=.01) for k in range(6)]
TC = [('A4', 1.5), ('G4', .5), ('F4', 1), ('D4', 1), ('F4', 3), (None, 1), ('G4', 1.5), ('B4', .5), ('A4', 1), ('G4', 1), ('E4', 3), (None, 1), ('F4', 1.5), ('G4', .5), ('F4', 1), ('D4', 1), ('C4', 2), ('A4', 2), ('Bb4', 1), ('A4', 1), ('G4', 1), ('D4', 1), ('E4', 3), (None, 1)]
s.seq(4, 0, TC, 62); s.seq(7, 32, [(k and k[:-1] + str(int(k[-1]) + 1), d) for k, d in TC], 56); s.seq(4, 32, [('D4', 4), ('F4', 4), ('D4', 4), ('C4', 4), ('D4', 4), ('F4', 4), ('Bb3', 4), ('C#4', 4)], 52); fim('m_termas', s, 64, -23.2, 3.2, .42, 5600, tail=6.)
# A Dama do Vapor: a mesma cantiga, agora com pressa. Soprano sem palavras e harpa por cima de cordas que martelam em cinco; no fim o coro inteiro
s = Score(132, 92); s.inst(0, 46, vol=80, pan=80); s.inst(1, 48, vol=92, pan=46); s.inst(2, 43, vol=104); s.inst(3, 42, vol=92, pan=84); s.inst(4, 53, vol=92); s.inst(5, 52, vol=82); s.inst(6, 47, vol=104); s.inst(7, 60, vol=84, pan=46); s.inst(8, 11, vol=70, pan=90); s.inst(9, 45, vol=80, pan=56)
DM_ = [('D2', 'D4', 'F4', 'A4'), ('D2', 'D4', 'F4', 'Bb4'), ('C2', 'C4', 'Eb4', 'G4'), ('A1', 'C#4', 'E4', 'A4'), ('Bb1', 'D4', 'F4', 'Bb4'), ('G1', 'D4', 'G4', 'Bb4'), ('Eb2', 'Eb4', 'G4', 'Bb4'), ('A1', 'C#4', 'G4', 'A4')]
for i, c in enumerate(DM_ * 4):
    b = i * 5; g = i // 8; [s.note(2, b + t, .8, n(c[0]) + (12 if t in (2, 4) else 0), 88 + 5 * (g > 1)) for t in (0, 1.5, 2, 3, 4)]; [s.note(3, b + t * .5, .42, n(c[1 + t % 3]) - 12, 72 + 6 * g, vj=6) for t in range(10)]
    [s.note(0, b + t * .5, 1.1, n(c[1 + t % 3]) + 12 * (1 + (t // 3) % 2), 58, jit=.004) for t in range(10)] if g in (0, 2) else [s.note(9, b + t, .4, n(c[1 + (t * 2) % 3]) + 12, 74) for t in range(5)]
    s.note(6, b, 1, n('D2'), 92 if i % 2 == 0 else 74); s.note(6, b + 3, 1, n('A1'), 76)
    if g > 0: acorde(s, 1, b, 4.8, c[1:], 66 + 7 * g)
    if g == 3: acorde(s, 7, b, 2.8, [c[1], c[3]], 82); acorde(s, 5, b, 4.9, c[1:], 74)
    if g > 1 and i % 2: s.note(8, b + 4, 1.4, n(c[3]) + 12, 66)
DC = [('A4', 3), ('G4', 2), ('F4', 3), ('D4', 2), ('Eb4', 3), ('G4', 2), ('E4', 5), ('F4', 3), ('Bb4', 2), ('A4', 2.5), ('G4', 2.5), ('G4', 3), ('Eb4', 2), ('C#4', 5)]
s.seq(4, 40, [(k[:-1] + str(int(k[-1]) + 1), d) for k, d in DC], 78); s.seq(4, 80, [(k[:-1] + str(int(k[-1]) + 1), d) for k, d in DC], 86); s.seq(4, 120, [(k[:-1] + str(int(k[-1]) + 1), d) for k, d in DC], 94); s.seq(5, 80, DC, 72); fim('m_dama', s, 160, -18.8, 3., .30, 7000, tail=5.)
