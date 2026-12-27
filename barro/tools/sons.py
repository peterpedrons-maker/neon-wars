#!/usr/bin/env python3
"""Sons de VAZANTE a partir de gravações CC0 (OpenGameArt/Kenney), só recorte, mistura, tom e eco. uso: sons.py <pasta snd> <lendas audio_src> <lendas sfx> <saida>"""
import os, sys, subprocess, numpy as np
from scipy.signal import butter, sosfiltfilt, resample, fftconvolve
I, A, LS, O = sys.argv[1:5]; SR = 32000; r = np.random.default_rng(4)
def le(f):
    f = f if f[0] == '/' else f'{I}/{f}'; a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); assert len(a) > 200, f; return a / (np.abs(a).max() + 1e-9)
filt = lambda a, t, f: sosfiltfilt(butter(3, f, t, fs=SR, output='sos'), a); tom = lambda a, k: resample(a, max(8, int(len(a) / k)))
def ap(a, l=.03): i = np.flatnonzero(np.abs(a) > l); return a[max(0, i[0] - 60):i[-1] + 400] if len(i) else a
def fade(a, i=.003, f=.08): a = a.copy(); n, m = min(len(a) // 2, int(i * SR)), min(len(a) // 2, int(f * SR)); a[:n] *= np.linspace(0, 1, n); a[-m:] *= np.linspace(1, 0, m) ** 1.5; return a
def cola(n, *L):
    s = np.zeros(int(n * SR))
    for t, a, g in L: i = int(t * SR); a = a[:max(0, len(s) - i)]; s[i:i + len(a)] += a * g
    return s
def eco(a, seg=1.4, m=.3, lp=3200): n = int(seg * SR); ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR * 6.9 / seg); ir = filt(ir, 'low', lp); ir /= np.sqrt((ir ** 2).sum()); a = np.concatenate([a, np.zeros(n)]); return a * (1 - m) + fftconvolve(a, ir)[:len(a)] * m
SO = os.environ.get('SO', '').split()  # SO='moeda sino' grava só esses
def grava(n, a, pico=.9, loop=False, k=64):
    if SO and n not in SO: return
    a = np.tanh(a / (np.abs(a).max() + 1e-9) * 1.2) / np.tanh(1.2) * pico
    if loop: e = int(.15 * SR); a = np.concatenate([a[-e:], a, a[:e]])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{k}k', f'{O}/{n}.mp3'], input=a.astype(np.float32).tobytes(), check=True); print(f'{n}:{len(a) / SR:.1f}', end=' ')
def volta(a, dur, x=1.5): # loop sem emenda
    n, m = int(dur * SR), int(x * SR); a = np.tile(a, int(np.ceil((n + m) / len(a))) + 1)[:n + m]; t = np.linspace(0, 1, m); b = a[:n].copy(); b[:m] = b[:m] * np.sqrt(t) + a[n:n + m] * np.sqrt(1 - t); return b
rp = lambda n: le(f'rpg/x/{n}.ogg'); bf = lambda n: le(f'bfh/x/bfh1_{n}.ogg'); kn = lambda n: le(f'rpk/x/OGG/{n}.ogg'); sw = lambda n: ap(le(f'swi/x/swishes/swish-{n}.wav')); tw = lambda n: ap(le(f'thw/x/Vorbis/thwack-{n:02d}.oga')); ma = lambda n: le(f'{A}/mare/{n}'); ce = lambda n: le(f'{A}/cervo/{n}'); ls = lambda n: le(f'{LS}/{n}.ogg')
norm = lambda a: a / (np.abs(a).max() + 1e-9)
# ---------------- ambiente
w = [ma(f) for f in ('wave_01_cc0-11505__transitking__wavesound.flac', 'wave_01_cc0-18363__jasinski__alkaibeach.flac', 'wave_02_cc0-11505__transitking__wavesound.flac')]; s = np.zeros(26 * SR)
for i, t in enumerate(np.arange(0, 26, 4.3)): a = norm(tom(w[i % 3], r.uniform(.8, 1.))); a = fade(a[:int(9 * SR)], .8, 1.5); k = (int(t * SR) + np.arange(len(a))) % len(s); np.add.at(s, k, a * r.uniform(.6, 1))
s = filt(s, 'low', 3200); s = np.tanh(s / (np.sqrt((s ** 2).mean()) * 3.2)); grava('mar', s, .7, True, 72); ven = le('ven/v1.ogg'); grav = volta(filt(tom(ma('deep_rumble_6s.ogg'), .7), 'low', 260), 16, 2)
def gotas(dur, n): 
    s = np.zeros(int(dur * SR)); b = [ap(ma(f'bubble_0{i}.ogg')) for i in (1, 2)]
    for _ in range(n): a = eco(fade(tom(b[r.integers(2)][:int(.12 * SR)], r.uniform(1.6, 3.2)), .001, .03), 1.6, .55, 5000); k = (int(r.uniform(0, dur) * SR) + np.arange(len(a))) % len(s); np.add.at(s, k, a * r.uniform(.15, .8))
    return s
grava('caverna', norm(gotas(20, 17)) * .8 + np.resize(norm(grav), 20 * SR) * 0 + volta(norm(grav), 20, 2)[:20 * SR] * .35 + volta(filt(tom(ven, .6), 'low', 500), 20, 2) * .10, .7, True); grava('forte', volta(filt(tom(ven, .5), 'band', (90, 620)), 24, 3) * .8 + volta(norm(grav), 24, 2) * .40 + norm(gotas(24, 8)) * .35, .7, True)
est = [ap(kn('chop')), ap(rp('wood_01')), ap(rp('stones_01'))]; s = volta(filt(tom(le('lop/x/rain.ogg'), .45), 'band', (120, 900)), 6, 1) * .25
for _ in range(80): a = fade(tom(est[r.integers(3)][:int(.03 * SR)], r.uniform(1.4, 3.4)), .0005, .01); k = (int(r.uniform(0, 6) * SR) + np.arange(len(a))) % len(s); np.add.at(s, k, a * r.uniform(.04, .5) ** 1.5)
grava('fogo', s, .7, True, 56)
# ---------------- passos
ar_ = le('are/s.mp3'); pe = le('grv/g.mp3')
def pedacos(a, n, d): e = np.convolve(np.abs(a), np.ones(800) / 800, 'same'); o = []; e = e.copy(); [o.append(int(e.argmax())) or e.__setitem__(slice(max(0, o[-1] - int(d * SR)), o[-1] + int(d * SR)), 0) for _ in range(n)]; return [fade(a[max(0, i - int(.05 * SR)):i + int((d - .05) * SR)], .01, .08) for i in o]
for i, a in enumerate(pedacos(ar_, 4, .32)): grava(f'areia_{i}', filt(a, 'low', 5000), .6)
for i in range(4): grava(f'pedra_{i}', eco(filt(ap(kn(f'footstep0{i + 2}')), 'low', 5200), .5, .16), .6)
for i, n in enumerate(('04', '07', '09', '11')): grava(f'agua_{i}', fade(tom(ma(f'splash_{n}.ogg'), 1.1)[:int(.7 * SR)], .004, .3), .55)
b_ = ap(ma('bubble_01.ogg')); grava('gota', eco(fade(tom(b_[:int(.10 * SR)], 2.4), .001, .03), 1.1, .5, 5000), .5); m_ = [norm(tom(ma(f'splash_{n}.ogg'), k)) for n, k in (('01', .72), ('10', .85))]; q_ = min(map(len, m_)); grava('mergulho', fade((m_[0][:q_] + m_[1][:q_] * .7)[:int(1.6 * SR)], .004, .7), .8)
for i, a in enumerate(pedacos(pe, 3, .28)): grava(f'cascalho_{i}', a, .6)
# ---------------- jogador
for i, (n, k) in enumerate(((1, .95), (4, .9), (8, .85))): grava(f'lamina_{i}', fade(tom(sw(n), k)), .8)
grava('pega', cola(.9, (0, kn('handleSmallLeather'), .7), (.06, rp('item_gem_02'), .5)), .7); grava('nota', kn('bookFlip2'), .7); grava('abre', kn('cloth2'), .5); grava('clique', kn('metalClick'), .5); grava('bebe', cola(1.1, (0, kn('handleSmallLeather2'), .5), (.15, tom(ma('bubble_01.ogg'), 1.1)[:SR // 2], .8), (.45, tom(ma('bubble_02.ogg'), 1.2)[:SR // 2], .8)), .7)
grava('tranca', eco(cola(1.4, (0, rp('lock_01'), .9), (.45, rp('lock_03'), 1), (.7, kn('metalLatch'), .9)), 1., .25), .8); grava('fechada', cola(.6, (0, rp('lock_02'), .8), (.1, kn('doorClose_4'), .5)), .7)
grava('porta', eco(cola(3.4, (0, tom(kn('creak1'), .5), .7), (.7, tom(kn('creak3'), .45), .8), (.1, fade(tom(bf('rock_falling_04'), .45)[:int(2.6 * SR)], .2, .8), .9), (2.4, tom(kn('doorClose_2'), .5), 1.)), 1.8, .3), .9)
ch = cola(3., *[(t, tom(rp(f'chain_0{1 + i % 3}'), r.uniform(.7, .95)), .8) for i, t in enumerate(np.arange(0, 2.4, .42))]); grava('grade', eco(ch + cola(3., (0, tom(kn('creak2'), .5), .5), (2.4, tom(bf('metal_hit_02'), .6), 1.)), 1.5, .28), .9); grava('corrente', fade(tom(rp('chain_02'), .8)), .8)
grava('comporta', eco(cola(7., *[(t, tom(rp(f'chain_0{1 + i % 3}'), r.uniform(.45, .6)), .5) for i, t in enumerate(np.arange(.3, 5.6, .55))], (0, fade(tom(ma('deep_rumble_6s.ogg'), .95), .5, 1.5), 1.), (.5, fade(np.tile(tom(ma('loop_water_02.ogg'), .7), 3)[:int(6 * SR)], 1.5, 2), .55), (5.8, tom(bf('metal_hit_04'), .45), .9)), 2.4, .35), .95)
grava('bau', cola(1.6, (0, rp('lock_03'), .7), (.25, tom(kn('creak2'), .8), .9), (1.0, kn('doorOpen_1'), .5)), .8); grava('segredo', eco(cola(3., (0, fade(tom(bf('rock_falling_02'), .55)[:int(2.4 * SR)], .1, .8), 1), (.3, tom(rp('stones_03'), .6), .8)), 1.6, .3), .9); grava('oco', eco(tom(tw(6), .6), .7, .4), .9)
for i in range(2): grava(f'dor_{i}', fade(tom(ls('mob_humano_hurt'), (.92, 1.02)[i])), .7)
grava('morte', eco(cola(2., (0, tom(ls('mob_humano_die'), .85), .9), (.5, tom(bf('falling_03'), .7), .6)), 1.4, .3), .8); grava('coracao', cola(.5, (0, filt(tom(tw(2), .32), 'low', 130), 1), (.22, filt(tom(tw(2), .36), 'low', 130), .7)), .9)
grava('carga', fade(tom(rp('spell_01'), 1.1), .05, .2), .7); grava('raio', eco(cola(1.2, (0, rp('spell_02'), .8), (0, tom(rp('spell_fire_03'), 1.5), .5)), .8, .25), .8); grava('raio_bate', eco(cola(1., (0, tom(rp('spell_fire_05'), 1.3), .9), (0, bf('glass_breaking_03')[:SR // 2], .3)), .9, .3), .8)
# ---------------- bichos
grava('pedra_mexe', tom(rp('item_stone_02'), .7), .8); grava('garra', cola(.5, (0, tom(sw(6), 1.2), .5), (.06, tom(bf('wood_breaking_02'), 1.5)[:SR // 3], .9)), .8); grava('casca', cola(.5, (0, tom(tw(3), 1.1), .8), (0, tom(bf('rock_hit_01'), 1.2)[:SR // 3], .7)), .85); grava('casca_quebra', cola(1.4, (0, tom(bf('rock_breaking_02'), 1.), .9), (0, tom(bf('wood_breaking_03'), 1.2), .6)), .9)
grava('medusa', cola(.9, (0, tom(rp('creature_slime_02'), 1.3), .9), (.05, tom(ma('bubble_02.ogg'), 1.4)[:SR // 2], .5)), .8); grava('afogado_v', eco(cola(1.8, (0, fade(tom(ls('mob_morto_atk'), .82)), .9), (.1, tom(ma('bubble_01.ogg'), .7)[:SR], .45)), .9, .22), .85); grava('afogado_m', eco(cola(2.4, (0, tom(ls('mob_morto_die'), .78), 1), (.5, np.tile(tom(ma('loop_bubbles_1.ogg'), .8), 2)[:SR], .3)), 1.2, .25), .9); grava('passo_agua', fade(tom(ma('splash_09.ogg'), .9)[:int(.5 * SR)], .004, .3), .6)
grava('carne', cola(.5, (0, tom(tw(7), .9), .9), (0, tom(rp('creature_slime_03'), 1.1)[:SR // 3], .5)), .9); grava('corpo', cola(1.1, (0, tom(bf('falling_05'), .8), .9), (.05, tom(ma('splash_02.ogg'), .9)[:SR // 2], .4)), .85); grava('golpe', fade(tom(sw(10), .8)), .85); grava('metal_chao', cola(.8, (0, tom(rp('metal_02'), .9), .8), (0, tom(rp('item_stone_03'), .9), .5)), .8)
grava('metal_bate', eco(cola(.8, (0, tom(bf('metal_hit_03'), .8), .9), (0, tw(5), .5)), .7, .22), .9); grava('metal_range', eco(tom(kn('creak3'), .38), 1.8, .35), .9); grava('golpe_g', cola(1.1, (0, fade(tom(sw(11), .48)), 1), (.05, fade(tom(rp('chain_01'), .8)), .35)), .95)
im = cola(2.2, (0, tom(bf('hit_07'), .5), 1), (0, tom(bf('rock_falling_03'), .6), .5), (.02, tom(ma('splash_10.ogg'), .7), .7), (0, filt(tom(ma('deep_rumble_6s.ogg'), 1.2)[:int(1.6 * SR)], 'low', 160), .8)); grava('impacto', eco(im, 1.6, .28), .95); grava('chefe_passo', cola(.9, (0, tom(bf('hit_02'), .5), .8), (.02, tom(ma('splash_04.ogg'), .75)[:int(.7 * SR)], .6), (0, tom(rp('metal_03'), .7), .3)), .9)
grava('chefe_urro', eco(cola(3.4, (0, tom(ce('troll-roars_0.ogg')[:int(3 * SR)], .62), .9), (.1, tom(ce('silent_beast_growl_2.mp3'), .6)[:int(3 * SR)], .7), (.2, np.tile(tom(ma('bubbles-loop1.ogg'), .6), 3)[:int(2.4 * SR)], .25)), 2.2, .38), .95); grava('chefe_v', eco(fade(tom(ce('silent_beast_growl_1.mp3'), .62)[:int(1.6 * SR)], .02, .3), 1.2, .3), .85); grava('chefe_m', eco(cola(5., (0, tom(ce('troll-roars_0.ogg')[:int(3 * SR)], .5), .9), (1.4, tom(ce('gorilla_roar.ogg'), .42)[:int(3 * SR)], .6), (3., np.tile(tom(ma('bubbles-loop1.ogg'), .5), 3)[:int(2 * SR)], .5)), 2.6, .4), .95)
# ---------------- cidade, escudo e poderes
grava('moeda', fade(cola(.55, (0, kn('handleCoins'), .8), (.03, tom(rp('item_coins_02'), 1.1), .5)), .001, .2), .6); grava('escudo', eco(cola(.6, (0, tom(rp('item_wood_02'), .7), .9), (0, tom(tw(5), .8), .8), (.01, tom(bf('metal_hit_02'), .9)[:SR // 4], .35)), .5, .15), .9)
grava('apara', eco(cola(1.0, (0, tom(bf('metal_hit_04'), 1.25), 1), (0, tom(rp('blade_02'), 1.1), .6), (.02, tom(kn('metalPot1'), 1.6), .4)), 1.1, .3, 8000), .9); grava('forja', eco(cola(.9, (0, tom(bf('metal_hit_05'), 1.05), 1), (.005, tom(kn('metalPot3'), 1.2), .6)), .8, .22, 7000), .85)
grava('salto', cola(.9, (0, fade(tom(sw(11), .75)), .9), (.0, tom(ma('splash_04.ogg'), 1.2)[:int(.6 * SR)], .5)), .8); grava('gole', fade(tom(ma('bubble_02.ogg'), .8)[:int(.8 * SR)], .01, .3), .6); ag = le('lop/x/rain.ogg')
# ---------------- golpe que pega: estalo + corpo + grave
grava('corte', fade(cola(.5, (0, tom(rp('blade_01'), .95), .45), (0, tom(tw(7), 1.1), .95), (.012, tom(rp('creature_slime_03'), 1.4)[:SR // 5], .55), (0, filt(tom(bf('hit_02'), .55), 'low', 260), .6))), .92)
grava('pancada', fade(cola(.7, (0, filt(tom(bf('hit_07'), .62), 'low', 1400), .9), (0, tom(tw(2), .62), .9), (0, filt(tom(bf('hit_02'), .42), 'low', 200), 1.))), .95)
grava('fim', eco(cola(.9, (0, tom(bf('hit_04'), .6), .9), (0, filt(tom(tw(6), .4), 'low', 170), 1.), (.02, tom(bf('breaking_01'), .8)[:SR // 2], .45)), .8, .22), .95)
# ---------------- arco: a corda range, estala na soltura (gravação CC0 do Hearthblade) e a ponta entra na pedra ou na madeira
grava('arco_puxa', fade(cola(.85, (0, filt(tom(ap(kn('creak1')), 1.5)[:int(.55 * SR)], 'band', (300, 5200)), .8), (.10, filt(tom(ap(kn('handleSmallLeather')), 1.1)[:int(.5 * SR)], 'high', 250), .5)), .02, .2), .7)
grava('arco_solta', fade(cola(.6, (0, ap(le(f'{LS}/bow.ogg')), .95), (0, filt(tom(tw(3), 1.3), 'band', (180, 2600))[:int(.10 * SR)], .35)), .001, .15), .9)
grava('flecha_crava', fade(cola(.45, (0, tom(tw(8), 1.25), .8), (0, tom(ap(kn('chop')), 1.6)[:int(.2 * SR)], .7), (.02, filt(tom(ap(kn('creak2')), 2.4)[:int(.16 * SR)], 'high', 700), .16)), .001, .12), .85)
grava('submerso', volta(filt(tom(np.tile(ma('loop_water_02.ogg'), 3), .45), 'low', 420), 16, 2) * .9 + volta(norm(grav), 16, 2) * .35, .75, True)
# ---------------- caminho de baixo: vozes, passos e ambientes próprios. Só gravações; muda velocidade, corte e mistura
sf = lambda n: ap(le(f'{LS}/{n}.ogg')); pas = lambda n: ap(le(f'pas/x/{n}.ogg')); lop = lambda n: le(f'lop/x/{n}.ogg'); sc = lambda n: le(f'scr/s{n}.ogg')
for i, (n, k) in enumerate((('wood01', .9), ('wood02', .85), ('wood03', .9), ('wood01', .8))): grava(f'madeira_{i}', fade(eco(cola(.4, (0, tom(pas(n), k), .9), (.03, filt(tom(ap(kn('creak1')), 1.2 + i * .1)[:int(.18 * SR)], 'high', 500), .10 * (i % 2))), .4, .10), .001, .15), .6)
for i, a in enumerate(pedacos(pe, 4, .22)): grava(f'sal_{i}', fade(cola(.3, (0, filt(tom(a, 1.35), 'high', 900), .9), (0, filt(ap(kn(f'footstep0{i + 2}')), 'low', 1500), .35)), .001, .1), .5)
for i, (n, k) in enumerate((('leaves01', .8), ('mud02', .85), ('leaves02', .75))): grava(f'musgo_{i}', fade(filt(tom(pas(n), k), 'low', 2600), .002, .12), .5)
def trilo(a, n, t, k): return cola(n * t + .3, *[(i * t, a, k[i % len(k)]) for i in range(n)])
gr = fade(filt(tom(ap(sf('mob_barata_atk')), 2.6)[:int(.045 * SR)], 'high', 2200), .001, .015); grava('grilo_v', eco(trilo(gr, 11, .052, (.9, .6, .8)), .9, .22, 6000), .7)
grava('grilo_d', fade(cola(.6, (0, tom(sf('mob_barata_die'), 1.2), .9), (.02, tom(sf('mob_barata_hurt'), 1.5), .6)), .001, .1), .8)
grava('esporo_v', fade(cola(1.0, (0, tom(sf('mob_cogu_atk'), .7), .9), (.08, filt(tom(kn('creak2'), .7)[:int(.5 * SR)], 'low', 1500), .3)), .004, .2), .8)
grava('esporo_s', eco(cola(1.6, (0, fade(filt(tom(ven, 1.2)[:int(1.4 * SR)], 'band', (350, 2600)), .03, 1.1), 1.), (0, tom(sf('mob_cogu_die'), .8), .7)), .8, .2), .85)
grava('esporo_d', fade(tom(sf('mob_cogu_hurt'), .85), .001, .1), .8)
grava('picareta', eco(cola(.9, (0, tom(bf('metal_hit_04'), 1.1), .8), (0, tom(bf('rock_hit_01'), .9), .9), (.03, tom(bf('rock_falling_06'), 1.3)[:int(.5 * SR)], .35)), 1.1, .26, 6000), .9)
grava('mineiro_v', eco(cola(1.2, (0, tom(sf('mob_morto_atk'), .72), .9), (.05, filt(tom(rp('stones_02'), .8)[:int(.6 * SR)], 'high', 500), .22)), 1., .22), .85)
grava('mineiro_m', eco(cola(2., (0, tom(sf('mob_morto_die'), .68), .9), (.55, tom(bf('rock_falling_05'), .9)[:int(1.1 * SR)], .5), (.6, tom(kn('metalPot2'), .8), .35)), 1.3, .28), .85)
grava('mae_v', eco(cola(2.6, (0, tom(sf('mob_ogro_atk'), .72), .8), (.05, tom(rp('creature_roar_03'), .5), .8), (.1, filt(tom(sc(3), .5)[:int(2. * SR)], 'low', 1800), .45)), 1.8, .32), .95)
grava('mae_d', eco(cola(1.1, (0, tom(rp('creature_monster_03'), .62), .9), (0, tom(tw(3), .7), .5)), 1.2, .25), .85)
grava('mae_m', eco(cola(3.8, (0, tom(sf('mob_ogro_die'), .66), .9), (.9, tom(bf('breaking_01'), .5), .7), (1.7, tom(bf('rock_falling_03'), .55)[:int(1.8 * SR)], .7)), 2.2, .34), .95)
grava('mae_passo', fade(cola(.6, (0, tom(bf('rock_hit_01'), .75), .8), (.07, tom(tw(5), .7), .5), (0, filt(tom(bf('hit_02'), .5), 'low', 220), .6)), .001, .15), .75)
grava('capataz_v', eco(cola(2.6, (0, tom(ce('troll-roars_0.ogg')[:int(2.2 * SR)], .8), .8), (.1, tom(rp('chain_02'), .7), .4), (.9, tom(rp('chain_03'), .65), .3)), 2., .34), .92)
grava('capataz_m', eco(cola(5., (0, tom(ce('troll-roars_0.ogg')[:int(3 * SR)], .58), .8), (1.9, tom(bf('metal_falling_02'), .6), .8), (2.2, tom(bf('hit_07'), .45), .9), (3.1, tom(bf('metal_falling_04'), .8), .4)), 2.4, .36), .95)
grava('sineta', eco(cola(1.6, (0, tom(bf('metal_hit_04'), 1.9), .7), (.24, tom(bf('metal_hit_04'), 1.9), .6), (.48, tom(bf('metal_hit_04'), 1.9), .7)), 2., .4, 7000), .8)
grava('mola', eco(cola(.8, (0, fade(tom(rp('creature_slime_04'), .6), .001, .2), .9), (0, filt(tom(bf('hit_02'), .5), 'low', 300), .6), (.05, fade(tom(sw(11), .8), .02, .2), .5)), .6, .15), .85)
q = np.random.default_rng(9)
def espalha(dur, L, n, g=(.1, .6)): # sorteia sons curtos ao longe, sempre com eco
    s = np.zeros(int(dur * SR))
    for _ in range(n): a = L[q.integers(len(L))]; k = (int(q.uniform(0, dur) * SR) + np.arange(len(a))) % len(s); np.add.at(s, k, a * q.uniform(*g))
    return s
gl = [filt(eco(trilo(tom(gr, k), c, .055 / k, (.9, .6, .8)), 1.8, .6, 5000), 'low', 5200) for k, c in ((.8, 7), (.9, 5), (1.05, 9))]
grava('jardimc', norm(gotas(22, 22)) * .45 + norm(espalha(22, gl, 7, (.15, .5))) * .38 + volta(norm(grav), 22, 2)[:22 * SR] * .22 + volta(norm(filt(tom(ven, .7), 'low', 700)), 22, 2) * .14, .6, True)
mi = [eco(tom(kn(n), k), 2.2, .6, 2600) for n, k in (('creak1', .45), ('creak2', .4), ('creak3', .42))] + [eco(tom(bf(n), k), 2.6, .7, 2200) for n, k in (('rock_falling_06', .8), ('rock_hit_01', .6), ('metal_hit_04', .7))]
grava('mina', volta(norm(filt(tom(ven, .55), 'low', 480)), 26, 3) * .30 + volta(norm(grav), 26, 2)[:26 * SR] * .25 + norm(espalha(26, mi, 9, (.12, .5))) * .55, .6, True)
vi = [eco(tom(kn(n), k), 1.6, .5, 3000) for n, k in (('creak1', .6), ('creak3', .55), ('doorClose_1', .7))] + [eco(tom(rp(n), .7), 1.8, .55, 3000) for n in ('chain_01', 'chain_03')]
grava('vila', volta(norm(filt(tom(ven, .7), 'band', (120, 1100))), 26, 3) * .42 + volta(norm(grav), 26, 2)[:26 * SR] * .12 + norm(espalha(26, vi, 8, (.1, .45))) * .40, .6, True)
# ---------------- poderes das armas (poderes.js): só gravações, cada um com a sua matéria (aço, sal, água, linha, sino, prego, tinta, espinho)
inv = lambda a: a[::-1]; sin = lambda: le(f'{O}/sino.mp3'); SG = lambda t: int(t * SR)
grava('pod_cheio', eco(cola(1.2, (0, tom(rp('item_gem_02'), .75), .8), (.10, tom(rp('item_gem_04'), .9), .5)), 1.3, .35, 6000), .7)
grava('pod_carga', fade(cola(1.3, (0, filt(tom(rp('spell_01'), .62), 'low', 3200), .8), (0, fade(inv(tom(sw(11), .35))[:SG(1.2)], .4, .1), .5)), .15, .35), .7)
grava('pod_pronto', eco(cola(.7, (0, tom(ap(kn('drawKnife2')), 1.15)[:SG(.4)], .7), (.02, tom(rp('item_gem_03'), 1.2), .5)), .7, .25, 7000), .75)
grava('pod_sentenca', eco(cola(1.6, (0, tom(sw(11), .45), .7), (.10, tom(rp('blade_02'), .6), .8), (.12, tom(bf('hit_07'), .45), 1.), (.14, tom(bf('metal_hit_02'), .5), .5)), 1.2, .28), .95)
grava('pod_sal', eco(cola(1.9, (0, tom(bf('hit_04'), .55), 1.), (.08, tom(bf('rock_breaking_02'), .9), .7), (.12, tom(bf('glass_breaking_05'), .75), .5), (.30, tom(bf('glass_breaking_02'), .9), .4), (.45, tom(bf('rock_falling_03'), .9), .4)), .9, .22), .95)
grava('pod_giro', eco(cola(1.8, (0, tom(sw(4), .42), .8), (.22, tom(sw(9), .38), .8), (.05, tom(ma('splash_10.ogg'), .75), .8), (.35, tom(ma('splash_07.ogg'), .8), .6)), 1., .22), .95)
grava('pod_fio', cola(.9, (0, tom(ap(kn('drawKnife1')), 1.35)[:SG(.45)], .8), (.10, tom(ap(kn('knifeSlice')), 1.3), .5)), .8)
grava('pod_no', eco(cola(.8, (0, tom(ap(kn('beltHandle2')), 1.2)[:SG(.35)], .8), (.02, tom(tw(3), .9), .8), (.05, tom(rp('blade_03'), 1.2), .5)), .6, .2), .85)
grava('pod_sino', eco(cola(3.6, (0, tom(bf('hit_07'), .5), .8), (.02, tom(sin(), .52)[:SG(3.4)], 1.), (.02, tom(bf('metal_hit_04'), .5), .5)), 1.8, .3, 5000), .95)
grava('pod_corre', cola(1.1, (0, tom(sw(11), .8), .9), (.10, tom(sw(4), .6), .8), (.14, tom(ap(kn('knifeSlice2')), .8), .7), (0, tom(ap(kn('cloth2')), .8), .5)), .9)
grava('pod_prego', eco(cola(1.9, (0, tom(sw(9), .40), .5), (.50, tom(bf('hit_07'), .42), 1.), (.52, tom(bf('metal_hit_01'), .5), .8), (.55, tom(bf('rock_breaking_01'), .7), .6)), 1.1, .25), .95)
grava('pod_tinta', cola(.8, (0, tom(ap(kn('knifeSlice')), 1.1), .8), (.12, filt(tom(rp('book_03'), 1.3), 'high', 600), .6), (.28, tom(ap(kn('knifeSlice2')), 1.3), .7)), .8)
grava('pod_marca', eco(cola(1., (0, tom(ap(kn('bookPlace1')), .8), .9), (.03, tom(rp('spell_01'), 1.5)[:SG(.6)], .4)), .8, .3), .75)
grava('pod_cobra', eco(cola(1.6, (0, tom(rp('book_01'), .7), .5), (.03, tom(bf('hit_04'), .5), 1.), (.05, tom(rp('spell_fire_05'), .7), .6), (.02, tom(rp('creature_slime_03'), .7), .4)), 1., .28), .95)
grava('pod_cerca', eco(cola(1.6, (0, tom(ap(kn('creak1')), .8)[:SG(.8)], .8), (.06, tom(ap(kn('creak3')), 1.1)[:SG(.7)], .6), (0, tom(rp('wood_03'), .8), .8), (.15, tom(rp('wood_05'), 1.1), .6), (.05, tom(bf('breaking_02'), 1.1)[:SG(.7)], .4)), .7, .2), .9)
# ---------------- leva 1 do bestiário: bichos, a Beata, Matias e a Santa
lob, hrp, hum = (lambda k: sf('mob_lobo_' + k)), (lambda k: sf('mob_harpia_' + k)), (lambda k: sf('mob_humano_' + k)); asa = lambda t=1.: fade(filt(tom(ap(kn('cloth1')), .8 * t)[:SG(.16)], 'band', (180, 4200)), .004, .05)
grava('cao_l', eco(cola(.75, (0, tom(ap(lob('atk')), 1.30)[:SG(.24)], 1.), (.30, tom(ap(lob('atk')), 1.22)[:SG(.26)], .85)), .8, .16), .9); grava('cao_r', fade(cola(1.3, (0, filt(tom(lob('atk'), .62), 'low', 2400), .9)), .08, .3), .7); grava('cao_d', cola(.5, (0, tom(ap(lob('hurt')), 1.35), 1.)), .85); grava('cao_m', eco(cola(1.5, (0, tom(ap(lob('hurt')), 1.2), .8), (.28, tom(ap(lob('die')), 1.05), .9)), .8, .18), .9)
grava('gaivota', eco(cola(1.3, (0, tom(ap(hrp('atk')), 1.25)[:SG(.34)], 1.), (.36, tom(ap(hrp('atk')), 1.15)[:SG(.32)], .85), (.70, tom(ap(hrp('hurt')), 1.1)[:SG(.40)], .7)), 1.1, .25), .85); grava('asas', cola(.62, (0, asa(), 1.), (.19, asa(1.08), .85), (.38, asa(.95), .7)), .6)
est = fade(filt(tom(ap(sf('mob_barata_atk')), 1.9)[:SG(.05)], 'high', 1500), .001, .02); pas = np.zeros(SG(.8)); [pas.__setitem__(slice(i, i + len(est)), pas[i:i + len(est)] + est * r.uniform(.4, 1)) for i in (np.arange(15) * .047 * SR).astype(int) if i + len(est) < len(pas)]
grava('cento_p', pas, .55); grava('cento', eco(cola(1., (0, tom(sf('mob_barata_atk'), .55), 1.), (.05, tom(rp('stones_02'), 1.1)[:SG(.5)], .5), (.1, tom(sf('mob_cobra_atk'), .8), .5)), .9, .22), .9); grava('cento_d', cola(.6, (0, tom(sf('mob_barata_hurt'), .6), 1.), (.02, tom(bf('rock_breaking_01'), 1.4)[:SG(.35)], .6)), .85)
grava('lesma', eco(cola(1.4, (0, tom(rp('creature_slime_03'), .62), 1.), (.10, filt(tom(sf('mob_sapo_atk'), .55), 'low', 1400), .6)), .9, .2), .85); grava('rede', cola(.9, (0, tom(ap(kn('cloth2')), .62), 1.), (.10, tom(ap(kn('cloth1')), .8), .7), (.04, tom(ap(kn('creak1')), .7)[:SG(.5)], .5)), .85)
grava('mula', eco(cola(1.9, (0, tom(sf('mount_snort'), .62), 1.), (.06, tom(ce('gorilla_snarl_02.ogg'), .72)[:SG(1.2)], .6), (.1, filt(tom(kn('creak3'), .5)[:SG(.9)], 'high', 300), .35)), 1.2, .24), .92)
trl = [tom(ap(hrp('hurt')), k)[:SG(.07)] for k in (3.1, 3.5, 3.3, 3.8, 3.4)]; grava('canario', cola(.7, *[(i * .085, fade(a, .002, .02), .9) for i, a in enumerate(trl)]), .55); grava('canario_g', eco(cola(1.7, *[(i * .075, fade(tom(ap(hrp('atk')), 2.3 + .25 * (i % 3))[:SG(.10)], .002, .03), 1.) for i in range(20)]), 1.3, .30), .95)
rez = lambda k: filt(tom(ap(sf('mob_morto_atk')), k), 'band', (260, 3000)); grava('beata_r', eco(cola(3., *[(t, fade(rez(k)[:SG(d)], .05, .12), g) for t, k, d, g in ((0, 1.55, .45, .8), (.42, 1.7, .35, .7), (.80, 1.5, .5, .9), (1.35, 1.62, .4, .7), (1.75, 1.45, .7, .8))]), 1.6, .42, 4200), .6)
grava('beata_v', eco(tom(ap(sf('mob_morto_hurt')), 1.5), .9, .25), .8); grava('beata_m', eco(cola(1.8, (0, tom(ap(sf('mob_morto_die')), 1.42), .9), (.5, tom(rp('spell_01'), .8)[:SG(.9)], .25)), 1.3, .3), .85)
sopra = lambda k, d: fade(filt(tom(ven, k)[:SG(d)], 'band', (500, 4200)), d * .4, d * .5); grava('matias_o', eco(cola(1.8, *[(i * .44, sopra(1.5 + .1 * (i % 2), .36), 1. - .1 * i) for i in range(4)]), .7, .2), .5); grava('matias_v', eco(cola(.9, (0, tom(ap(hum('atk')), 1.12), 1.)), .9, .22), .9); grava('matias_m', eco(cola(2.8, (0, tom(ap(hum('die')), 1.02), 1.), (.85, sopra(1.4, .9), .35), (1.2, tom(bf('hit_02'), .7), .4)), 1.6, .3), .92)
vid = lambda k: tom(ap(bf('metal_hit_04')), k); grava('santa_v', eco(cola(2.8, (0, tom(rp('creature_roar_03'), .80)[:SG(1.8)] * .5, .5), (.02, vid(.40), .7), (.05, filt(tom(rp('stones_02'), .6), 'high', 400), .6), (.1, sopra(.7, 2.2), .6)), 2.4, .42, 5200), .9)
grava('santa_s', eco(cola(1.3, (0, filt(tom(rp('stones_01') if os.path.exists(f'{I}/rpg/x/stones_01.ogg') else rp('stones_02'), 1.5)[:SG(.8)], 'high', 1200), .8), (0, sopra(1.2, 1.1), .7)), 1.6, .4, 6000), .6); grava('santa_m', eco(cola(5., (0, tom(rp('creature_roar_03'), .62), .5), (.2, tom(bf('rock_falling_05'), .7), .9), (1.6, tom(bf('rock_falling_05'), .9), .8), (2.6, tom(bf('breaking_02'), .8), .8), (.05, vid(.33), .7)), 2.6, .38), .95)
# ---------------- leva 2: canil e cavalariças do rei
jav, ogr = (lambda k: sf('mob_javali_' + k)), (lambda k: sf('mob_ogro_' + k)); bufo = lambda k: tom(sf('mount_snort'), k)
grava('galgo_r', fade(cola(1.2, (0, filt(tom(lob('atk'), .80), 'band', (160, 3200)), .9), (.05, filt(tom(sf('mob_cobra_atk'), .7)[:SG(.8)], 'high', 900), .22)), .06, .3), .7); grava('galgo_l', eco(cola(.6, (0, tom(ap(lob('atk')), 1.55)[:SG(.20)], 1.), (.22, tom(ap(lob('atk')), 1.62)[:SG(.18)], .8)), .9, .2), .85)
grava('galgo_c', eco(cola(.7, (0, tom(sw(9), .85), .8), (.02, tom(ap(lob('atk')), 1.4)[:SG(.3)], .7), (.0, tom(rp('stones_02'), 1.3)[:SG(.3)], .3)), .6, .15), .85); grava('galgo_d', cola(.5, (0, tom(ap(lob('hurt')), 1.55), 1.)), .85)
uiv = lambda k, d: fade(filt(tom(ap(lob('die')), k)[:SG(d)], 'band', (180, 2600)), .15, .5); grava('galgo_u', eco(cola(3.4, (0, uiv(.52, 2.6), 1.), (.35, uiv(.60, 2.4), .6), (.9, uiv(.47, 2.4), .45)), 2.6, .45, 3600), .95)
grava('corcel_v', eco(cola(1.9, (0, bufo(.74), 1.), (.04, tom(ce('gorilla_snarl_02.ogg'), .85)[:SG(1.1)], .5), (.05, tom(rp('chain_02'), 1.1)[:SG(.8)], .3)), 1.3, .26), .92); grava('corcel_d', eco(cola(1.3, (0, tom(jav('hurt'), .62), .9), (.02, bufo(.95), .6), (0, tom(bf('metal_hit_04'), .9), .3)), 1., .22), .9)
for k, t in enumerate((.95, .86, 1.05)): grava(f'casco_{k}', fade(cola(.34, (0, tom(bf('rock_hit_01'), 1.15 * t), .9), (.012, tom(tw(4 + k), .9 * t), .6), (.004, tom(bf('metal_hit_04'), 1.7 * t)[:SG(.1)], .12)), .001, .08), .75)
grava('arca_v', eco(cola(1.5, (0, tom(ap(kn('creak1')), .7)[:SG(.8)], .8), (.05, tom(sf('mob_barata_atk'), .42), .9), (.15, tom(rp('creature_monster_03'), .8)[:SG(1.)], .5)), 1., .24), .92); grava('arca_m', eco(cola(.8, (0, tom(bf('hit_04'), .8), .8), (0, tom(rp('wood_03'), .9), .9), (.03, tom(bf('breaking_02'), 1.4)[:SG(.3)], .4)), .6, .18), .95)
grava('porta_b', eco(cola(.9, (0, tom(rp('wood_05'), .72), 1.), (0, tom(bf('hit_02'), .7), .6), (.02, tom(bf('metal_hit_04'), 1.1)[:SG(.3)], .25)), .7, .18), .95)
grava('carreg_v', eco(cola(1.8, (0, tom(ogr('atk'), .74), 1.), (.05, tom(rp('chain_03'), .7)[:SG(.8)], .25)), 1.2, .25), .92); grava('carreg_m', eco(cola(3.4, (0, tom(ogr('die'), .72), 1.), (1.5, tom(bf('hit_07'), .45), .9), (1.55, tom(rp('stones_02'), .6), .6)), 1.8, .32), .95)
api = tom(ap(hrp('atk')), 2.05); grava('apito', eco(cola(1.3, (0, fade(filt(api[:SG(.16)], 'high', 900), .01, .04), .8), (.20, fade(filt(tom(api, 1.1)[:SG(.5)], 'high', 900), .02, .2), 1.)), 1.8, .38, 7000), .8)
grava('montador_v', eco(cola(1.6, (0, filt(tom(ap(hum('atk')), .66), 'low', 2200), 1.), (.02, tom(bf('metal_hit_04'), .55), .25), (0, tom(rp('chain_02'), .9)[:SG(.6)], .25)), 1.6, .34, 3000), .92); grava('montador_m', eco(cola(4.4, (0, filt(tom(ap(hum('die')), .60), 'low', 2200), 1.), (1.4, tom(bf('metal_falling_02'), .7), .8), (2.0, tom(bf('metal_falling_04'), .9), .5), (2.05, tom(bf('hit_07'), .5), .7)), 2.4, .36), .95)
print()
grava('pano', cola(.62, (0, tom(ap(kn('cloth3')), .95), 1.), (.20, tom(ap(kn('cloth1')), 1.15), .8)), .55)
grava('caixa_quebra', eco(cola(1.1, (0, tom(bf('wood_breaking_02'), .8), 1.), (0, tom(rp('wood_05'), .8), .9), (.09, tom(rp('wood_02'), .7), .7), (.24, tom(rp('item_wood_01'), .8), .6), (.40, tom(rp('wood_03'), .95), .4)), .7, .16), .95)
grava('corda_v', cola(.7, (0, asa(1.25), 1.), (.13, asa(1.4), .8), (.26, tom(ap(kn('clothBelt')), .9), .9)), .7)
grava('esmaga', eco(cola(1.1, (0, tom(rp('creature_slime_03'), .5), 1.), (0, tom(bf('hit_02'), .5), .9), (.10, tom(ap(kn('cloth2')), .5), .5)), .9, .2), .9)
# ---------------- leva 3: Cidade Baixa, Bairro Afundado, Lazareto e Sala de Leitura
mor, rat = (lambda k: sf('mob_morto_' + k)), (lambda k: sf('mob_rato_' + k)); agt = lambda k: tom(rp('creature_slime_02') if os.path.exists(f'{I}/rpg/x/creature_slime_02.ogg') else rp('creature_slime_03'), k)
grava('acend_v', eco(cola(1.1, (0, filt(tom(ap(hum('atk')), .86), 'band', (180, 3400)), 1.), (.1, filt(tom(rp('spell_fire_05'), 1.3)[:SG(.6)], 'high', 700), .3)), 1., .24), .88); grava('acend_m', eco(cola(2.4, (0, filt(tom(ap(hum('die')), .88), 'low', 3200), 1.), (.7, tom(rp('spell_fire_05'), .9)[:SG(1.2)], .35), (1.1, tom(bf('hit_02'), .7), .5)), 1.4, .28), .92)
grava('oleo', cola(.9, (0, filt(tom(rp('creature_slime_03'), 1.15), 'low', 2600), .9), (.12, filt(agt(1.5)[:SG(.4)], 'low', 3000), .6), (.02, tom(ap(kn('cloth2')), 1.2), .3)), .8)
grava('lava_v', eco(cola(1.2, (0, tom(ap(mor('atk')), 1.38), .9), (.04, filt(agt(.9)[:SG(.5)], 'low', 1800), .4)), 1.1, .28), .85); grava('lava_m', eco(cola(2.2, (0, tom(ap(mor('die')), 1.30), .9), (.8, tom(ap(kn('cloth3')), .7), .6), (.9, filt(agt(.7), 'low', 1500), .5)), 1.4, .3), .9)
mad = lambda k: tom(ap(kn('creak1')), k); toc = lambda k: tom(ap(rp('wood_03')), k)[:SG(.18)]
grava('mario_v', eco(cola(1.1, (0, mad(1.2)[:SG(.5)], .7), (.10, toc(1.5), .9), (.24, toc(1.7), .8), (.40, toc(1.4), .9), (.52, mad(1.5)[:SG(.4)], .5)), .9, .24), .88); grava('mario_m', eco(cola(1.9, (0, tom(ap(kn('clothBelt')), 1.2), .6), *[(.12 + i * .11 + .02 * (i % 3), toc(1.25 + .12 * (i % 4)), .95 - i * .06) for i in range(9)], (1.1, tom(rp('wood_05'), .9), .5)), .9, .22), .95)
aba = lambda k: filt(tom(ap(mor('hurt')), k), 'low', 900); grava('enfa_v', eco(cola(1.3, (0, aba(.92), 1.), (.05, tom(ap(kn('cloth1')), .7), .35)), 1.1, .28, 2400), .88); grava('enfa_m', eco(cola(2.2, (0, filt(tom(ap(mor('die')), .92), 'low', 1000), 1.), (.9, tom(ap(kn('cloth3')), .7), .7), (.95, tom(bf('hit_02'), .6), .5)), 1.3, .28, 2600), .9)
grava('cama', eco(cola(1.3, (0, tom(ap(kn('creak3')), 1.3)[:SG(.7)], .9), (.15, tom(rp('chain_02'), 1.3)[:SG(.4)], .3), (.35, tom(ap(kn('cloth2')), .8), .8), (.6, mad(1.6)[:SG(.4)], .5)), .9, .22), .85)
grava('chicote', eco(cola(.6, (0, tom(sw(9), 1.5), .7), (.09, filt(tom(tw(6), 1.6), 'high', 700), 1.), (.02, tom(ap(kn('cloth1')), 1.2), .6)), .6, .16, 6000), .9)
grava('costu_v', eco(cola(1.5, (0, tom(ap(mor('atk')), .82), .9), (.09, tom(ap(hum('atk')), .94), .7)), 1.2, .28), .9); grava('costu_m', eco(cola(2.9, (0, tom(ap(mor('die')), .82), .9), (.35, tom(ap(hum('die')), .95), .7), (1.3, tom(bf('hit_07'), .55), .7), (1.6, tom(bf('hit_02'), .6), .5)), 1.5, .3), .92)
grava('enfer_v', eco(cola(.9, (0, tom(ap(hrp('hurt')), .72)[:SG(.5)], .5), (0, tom(ap(mor('hurt')), 1.62), .8)), 1., .26), .82); grava('enfer_m', eco(cola(2.2, (0, tom(ap(mor('die')), 1.6), .9), (.05, tom(ap(hrp('die')), .7)[:SG(1.)], .35), (1.1, tom(bf('metal_falling_04'), 1.5), .3)), 1.4, .3), .88)
grava('injeta', cola(.7, (0, filt(tom(rp('creature_slime_03'), 1.7)[:SG(.35)], 'high', 300), .8), (0, tom(ap(kn('knifeSlice2')), 1.5), .6), (.12, sopra(1.9, .4), .6)), .75)
grava('afogc_v', eco(cola(1.8, (0, filt(tom(ap(mor('atk')), 1.05), 'low', 1100), 1.), (.1, filt(agt(.6), 'low', 900), .5)), 2., .42, 1800), .9); grava('afogc_m', eco(cola(3., (0, filt(tom(ap(mor('die')), 1.02), 'low', 1100), 1.), (.6, filt(agt(.5), 'low', 900), .6)), 2.2, .44, 1800), .9)
gui = lambda k: tom(ap(rat('hurt')), k)[:SG(.16)]; grava('rato_v', cola(.8, *[(t, fade(gui(k), .003, .04), g) for t, k, g in ((0, 1.5, .9), (.10, 1.75, .6), (.19, 1.4, .8), (.33, 1.9, .5), (.42, 1.6, .7), (.55, 1.8, .4))]), .7); grava('rato_a', eco(cola(.8, (0, tom(ap(rat('atk')), 1.2), 1.), (.06, tom(ap(rat('atk')), 1.45), .7), (.14, gui(1.7), .6)), .6, .16), .88); grava('rato_m', eco(cola(1.3, (0, tom(ap(rat('die')), 1.3), 1.), (.08, gui(1.8), .7), (.20, gui(1.5), .6), (.36, gui(2.), .4)), .8, .2), .88)
grava('polvo_v', eco(cola(1.6, (0, filt(tom(rp('creature_monster_03'), .75), 'low', 1300), .9), (.05, filt(agt(.55), 'low', 1200), .8)), 1.8, .38, 2000), .9); grava('polvo_t', eco(cola(1.3, (0, filt(tom(rp('creature_slime_03'), .55), 'low', 1600), 1.), (.05, filt(sopra(.7, 1.), 'low', 1500), .7)), 1.5, .34, 2000), .85)
grava('cirur_v', eco(cola(1.3, (0, filt(tom(ap(hum('atk')), .74), 'low', 2600), 1.), (.08, sopra(1.1, .7), .25)), 1.7, .34, 3600), .9); grava('cirur_m', eco(cola(4.2, (0, filt(tom(ap(hum('die')), .70), 'low', 2600), 1.), (1.4, tom(bf('metal_falling_04'), 1.1), .7), (1.9, tom(bf('hit_07'), .5), .8), (2.3, tom(ap(kn('cloth3')), .6), .5)), 2.2, .36), .95)
rasp = np.concatenate([fade(filt(tom(ap(kn('knifeSlice')), k), 'band', (700, 6200))[:SG(.22)], .02, .05) * g for k, g in ((.7, 1.), (.62, .8), (.74, .9))]); grava('serra_v', eco(cola(1.1, (0, rasp, 1.), (.02, tom(bf('metal_hit_04'), .8)[:SG(.5)], .25)), 1.2, .28, 5600), .75)
grava('leitor_v', eco(cola(2., (0, fade(rez(1.02)[:SG(.8)], .05, .2), .9), (.10, fade(rez(.72)[:SG(.9)], .08, .2), .8), (.2, sopra(.8, 1.2), .3)), 2., .40, 3600), .88); grava('leitor_m', eco(cola(4.6, (0, filt(tom(ap(mor('die')), .66), 'low', 2200), 1.), (1.2, tom(rp('book_01'), .7), .8), *[(1.5 + i * .16, tom(rp('book_03'), .9 + .07 * (i % 5)), .6) for i in range(10)], (3.0, tom(bf('hit_07'), .45), .8)), 2.4, .38), .95)
pag = lambda k: filt(tom(rp('book_03'), k), 'high', 260); grava('papel_r', cola(.9, (0, pag(1.1), .9), (.10, pag(1.35), .7), (.22, pag(1.2), .6)), .75); grava('livros', eco(cola(1.5, *[(i * .09 + .02 * (i % 2), tom(ap(kn('bookPlace1')), .62 + .08 * (i % 4)), 1. - i * .07) for i in range(8)], (.05, tom(bf('hit_02'), .6), .5)), .9, .22), .92)
grava('estante_r', eco(cola(3., (0, filt(volta(tom(ap(kn('creak3')), .5), 2.4, .3), 'low', 1800), .6), (0, tom(bf('rock_falling_05'), .5)[:SG(2.4)], .5), (2.3, tom(rp('wood_05'), .6), 1.)), 1.4, .28), .85)
# ---------------- leva 4: Cova dos Remos, Cemitério de Navios e a Coisa do Rio
grava('gan_v', eco(cola(1.2, (0, tom(ap(hum('atk')), .84), 1.), (.02, tom(ap(ogr('atk')), 1.25)[:SG(.5)], .35), (.05, asa(.9), .5)), 1.3, .3), .9); grava('gan_m', eco(cola(2.4, (0, tom(ap(hum('die')), .86), 1.), (.9, tom(bf('falling_05'), .7), .8), (1.0, tom(rp('wood_05'), .7), .5)), 1.5, .3), .92)
grava('faria_v', eco(cola(1.4, (0, filt(tom(ap(hum('atk')), .70), 'low', 3000), 1.), (.03, tom(ap(ogr('atk')), .98)[:SG(.8)], .55)), 1.4, .28), .93); grava('faria_m', eco(cola(3.2, (0, filt(tom(ap(hum('die')), .72), 'low', 2800), 1.), (.1, tom(ap(ogr('die')), .92), .4), (1.3, tom(bf('hit_07'), .5), .9), (1.35, tom(rp('wood_05'), .6), .6)), 1.7, .32), .95)
# Gaspar: velho rouco de peito largo, com pedra arrastando por baixo
grava('pedr_v', eco(cola(1.6, (0, filt(tom(ap(hum('atk')), .62), 'low', 2600), 1.), (.04, tom(ap(ogr('atk')), .82)[:SG(1.)], .40), (.10, tom(bf('falling_05'), .55)[:SG(.9)], .22)), 1.6, .30), .93); grava('pedr_m', eco(cola(3.6, (0, filt(tom(ap(hum('die')), .60), 'low', 2400), 1.), (1.4, tom(bf('falling_05'), .60), .7), (2.0, tom(rp('wood_05'), .55), .5)), 2.0, .32), .92)
grava('almir_v', eco(cola(1.7, (0, filt(tom(ap(hum('atk')), .60), 'low', 2400), 1.), (.02, filt(tom(ap(kn('creak3')), .62)[:SG(.9)], 'band', (240, 3600)), .35), (.04, tom(rp('chain_02'), 1.1)[:SG(.4)], .2)), 1.7, .34, 3200), .93); grava('almir_m', eco(cola(4.6, (0, filt(tom(ap(hum('die')), .56), 'low', 2200), 1.), (.7, filt(tom(ap(kn('creak1')), .5), 'low', 2600), .5), (1.7, tom(bf('metal_falling_02'), .62), .8), (2.2, tom(bf('hit_07'), .42), .9), (2.4, tom(bf('metal_falling_04'), .8), .5)), 2.4, .36), .95)
grava('canhao', eco(cola(3., (0, tom(bf('hit_07'), .34), 1.), (0, tom(tw(2), .30), .9), (0, filt(tom(rp('spell_fire_05'), .55), 'low', 1500), .9), (.03, filt(tom(bf('rock_breaking_02') if os.path.exists(f'{I}/bfh/x/bfh1_rock_breaking_02.ogg') else bf('rock_hit_01'), .5), 'low', 2200), .6), (.10, fade(filt(tom(ma('deep_rumble_6s.ogg'), .9), 'low', 300)[:SG(2.4)], .05, 1.6), .7)), 2.4, .40, 2600), .98, k=72)
grava('pavio', cola(1.3, (0, fade(filt(np.resize(tom(ap(rp('spell_fire_05')), 1.9), SG(1.25)), 'high', 1500), .06, .3), .8), (0, tom(ap(rp('stones_01')), 1.9)[:SG(.08)], .5)), .55)
mon = lambda k, d: fade(tom(rp('creature_monster_03'), k)[:SG(d)], .02, .5); bol = lambda k: tom(ma('bubble_01.ogg'), k)
grava('coisa_v', eco(cola(3., (0, mon(.40, 2.4), 1.), (.05, fade(tom(ap(ogr('atk')), .46), .05, .5), .7), (0, filt(bol(.42), 'low', 900), .6), (.1, filt(sopra(.55, 2.), 'low', 1400), .4)), 2.6, .42, 2200), .97, k=72); grava('coisa_d', eco(cola(1.6, (0, mon(.62, 1.1), 1.), (0, tom(ap(ogr('hurt')), .60), .6), (.02, tom(tw(7), .6), .7)), 1.8, .34, 2600), .92)
grava('coisa_m', eco(cola(6., (0, mon(.34, 3.4), 1.), (.1, fade(tom(ap(ogr('die')), .42), .05, 1.), .9), (1.6, mon(.28, 3.), .7), (2.7, tom(ma('splash_01.ogg'), .5), .8), (3.0, filt(bol(.35), 'low', 700), .8)), 3., .44, 2000), .97, k=72); print()
# ---------------- leva 5: Jardim de Sal e Paço
fol = lambda k: filt(tom(ap(kn('cloth3')), k), 'high', 900); fo2 = lambda k: filt(tom(ap(rp('stones_01')), k), 'high', 2600)
grava('folhas', cola(1.1, *[(i * .075 + .03 * (i % 3), (fol(1.5 + .22 * (i % 4)) if i % 2 else fo2(1.6 + .2 * (i % 3)))[:SG(.22)], .9 - .07 * i) for i in range(10)]), .62)
rug = tom(ap(ogr('atk')), .70); grava('leao_r', eco(cola(1.6, (0, filt(tom(ap(lob('atk')), .46), 'low', 1900), 1.), (.03, filt(rug[:SG(1.2)], 'low', 1700), .7), (.10, fol(1.4), .35)), 1.4, .28, 3000), .92); grava('leao_b', eco(cola(.7, (0, tom(ap(lob('atk')), .72)[:SG(.45)], 1.), (.10, fol(1.7), .5)), .6, .18), .88)
cob = lambda k: filt(tom(sf('mob_cobra_atk'), k), 'high', 500); grava('cisne', eco(cola(1.5, (0, fade(cob(.62)[:SG(1.1)], .04, .3), .9), (.05, tom(ap(hrp('atk')), .70)[:SG(.5)], .45), (.02, asa(.7), .5)), 1.2, .28), .85)
grava('coz_v', eco(cola(1.3, (0, filt(tom(ap(hum('atk')), .66), 'low', 3000), 1.), (.03, tom(ap(ogr('hurt')), 1.05)[:SG(.6)], .45)), 1., .24), .92); grava('coz_m', eco(cola(3., (0, filt(tom(ap(hum('die')), .66), 'low', 2800), 1.), (1.1, tom(bf('falling_05'), .7), .9), (1.4, tom(rp('chain_01'), 1.2)[:SG(.6)], .5)), 1.6, .28), .92)
ras = lambda k: filt(tom(ap(kn('cloth1')), k), 'high', 700); grava('tela', eco(cola(.9, (0, ras(1.9), 1.), (.07, ras(2.3), .9), (.13, ras(1.7), .9), (.20, tom(ap(kn('knifeSlice')), .8)[:SG(.3)], .5), (.30, tom(ap(kn('creak3')), 1.4)[:SG(.4)], .3)), .9, .22), .85)
grava('metal_pe', eco(cola(.5, (0, tom(tw(3), .7)[:SG(.12)], .8), (.02, tom(rp('chain_02'), 1.5)[:SG(.22)], .6), (.05, tom(ap(kn('creak3')), 1.9)[:SG(.12)], .2)), .5, .16), .60)
