#!/usr/bin/env python3
"""Texturas 128x128 e objetos de poucos polígonos a partir de fotos/escaneados CC0 do Poly Haven.
uso: arte.py <pasta texturas> <pasta modelos> <pasta modelos antigos> <saida intermediária>  -> tex.npz (camadas) e obj.npz (malhas)"""
import sys, os, numpy as np
from PIL import Image
from malha import *
TX, MD, MA, OUT = sys.argv[1:5]; so = set(sys.argv[5:]); R = 128
L = {}; O = {}
from scipy.ndimage import uniform_filter as uf, gaussian_filter as gf
def pinta(d, r): # Kuwahara: cada ponto pega a média do canto mais liso em volta. O ruído da foto vira mancha de cor com borda, como pincel
    l = d.mean(-1); s = r + 1 | 1; M, S = [], []
    for a in (-1, 1):
        for b in (-1, 1): o = (a * (s // 2), b * (s // 2)); m = uf(l, s, mode='wrap', origin=o); S.append(uf(l * l, s, mode='wrap', origin=o) - m * m); M.append(np.stack([uf(d[..., c], s, mode='wrap', origin=o) for c in range(3)], -1))
    k = np.argmin(np.stack(S), 0); return np.take_along_axis(np.stack(M), k[None, ..., None], 0)[0]
def foto(n, con=1.3, sat=.7, cor=(1, 1, 1), g=1., ao=.8, corte=1., pal=40, h=.0, tinta=0, forma=.45, junta=.0):
    d = np.asarray(Image.open(f'{TX}/{n}/d.jpg').convert('RGB'), np.float32) / 255
    if ao and os.path.exists(f'{TX}/{n}/ao.jpg'): d = d * (1 - ao + ao * (np.asarray(Image.open(f'{TX}/{n}/ao.jpg').convert('L').resize(d.shape[1::-1]), np.float32) / 255)[..., None])
    if h and os.path.exists(f'{TX}/{n}/h.jpg'): # relevo vira luz de cima, como textura pintada
        z = np.asarray(Image.open(f'{TX}/{n}/h.jpg').convert('L').resize((R * 2, R * 2), Image.BOX), np.float32) / 255; e = (np.roll(z, -2, 0) - np.roll(z, 2, 0)) + .5 * (np.roll(z, -2, 1) - np.roll(z, 2, 1)); e = np.asarray(Image.fromarray(e).resize(d.shape[1::-1], Image.BICUBIC)); d = d * np.clip(1 + h * e, .4, 1.7)[..., None]
    k = int(d.shape[0] * corte); d = np.asarray(Image.fromarray((np.clip(d[:k, :k], 0, 1) * 255).astype(np.uint8)).resize((R * 3, R * 3), Image.LANCZOS), np.float32) / 255
    if tinta: d = d * (1 - tinta) + pinta(d, 5) * tinta
    if junta: l = gf(d.mean(-1), 1.2, mode='wrap'); v = np.clip((gf(l, 9, mode='wrap') - l) * 9, 0, 1); q = np.clip((np.roll(v, 5, 0) + np.roll(v, 3, 1) * .5) - v, 0, 1); d = d * (1 - junta * v[..., None]) * (1 + junta * .45 * q[..., None]) # junta funda e quina de cima iluminada
    d = np.asarray(Image.fromarray((np.clip(d, 0, 1) * 255).astype(np.uint8)).resize((R, R), Image.LANCZOS), np.float32) / 255
    fo = d - np.stack([gf(d[..., c], 3.2, mode='wrap') for c in range(3)], -1); fi = d - np.stack([gf(d[..., c], .8, mode='wrap') for c in range(3)], -1); d = d + fo * forma + fi * .45 # reforça a forma grande e a quina, não o grão
    d = nivel(d, con, sat, cor, g); return paleta(d, pal)
# ------------------------------------------------------------------ superfícies (média ~.40, tom frio e salgado; a luz é que dá a cor)
def alvo(im, m): im = im.astype(np.float32) / 255; return paleta(np.clip(im * (m / im.mean()), 0, 1), 36)
SUP = dict(areia=('damp_beach_sand_02', dict(tinta=.4, con=1.5, sat=.55, cor=(1.02, 1, .96), h=2), .40), areia2=('coast_sand_01', dict(tinta=.55, con=1.7, sat=.6, h=3), .46), rocha=('rock_face_04', dict(tinta=.35, junta=.5, con=1.05, sat=.45, cor=(.94, 1, 1.05), h=1.5), .36), rocha2=('rock_boulder_dry', dict(tinta=.3, con=1.25, sat=.5, cor=(.95, 1, 1.03)), .40),
    rocha3=('mossy_rock', dict(tinta=.6, con=1.15, sat=.75), .34), cascalho=('rock_ground_02', dict(tinta=.7, con=1.3, sat=.6, h=2), .36), seixos=('ganges_river_pebbles', dict(junta=.4, con=1.15, sat=.45, corte=.5), .36), parede=('medieval_blocks_03', dict(junta=.36, tinta=.45, con=1.35, sat=.7, h=3), .42), limo=('mossy_stone_wall', dict(junta=.4, con=1.05, sat=.8), .36),
    lasca=('castle_wall_slates', dict(junta=.6, con=1.05, sat=.6), .40), reboco=('worn_mossy_plasterwall', dict(tinta=.35, con=1.25, sat=.9), .42), piso=('monastery_stone_floor', dict(junta=.5, con=1.4, sat=.35, cor=(.97, 1, 1.02), h=2), .38), leque=('floor_pattern_02', dict(junta=.4, con=1.4, sat=.5), .40), mosaico=('old_mosaic_floor', dict(tinta=.5, junta=.3, con=1.5, sat=.9, h=2), .38), xadrez=('marble_mosaic_tiles', dict(junta=.3, con=1.3, sat=.7), .40),
    laje=('slab_tiles', dict(forma=.8, con=1.2, sat=.4, g=.8), .33), coral=('coral_fort_wall_02', dict(tinta=.45, junta=.2, con=1.05, sat=.7), .44), teto=('rabdentse_ruins_wall', dict(tinta=.3, junta=.5, con=1.2, sat=.5, g=.85), .32), arenito=('large_sandstone_blocks_01', dict(junta=.38, tinta=.4, con=1.2, sat=.7, cor=(.95, 1, .98)), .44), tabua=('dark_wooden_planks', dict(junta=.42, con=1.5, sat=.8, h=2), .34), tabua2=('old_planks_02', dict(junta=.42, con=1.4, sat=.7), .38),
    ferrugem=('rusty_metal_04', dict(tinta=.4, con=1.2, sat=.8, corte=.5), .33), bronze=('green_metal_rust', dict(con=1.8, sat=.9), .34), cobre=('rust_coarse_01', dict(con=1.4, sat=.7), .30), mare=('low_tide_rocks', dict(tinta=.6, con=1.5, sat=.7), .34))
if not so or 'sup' in so:
    for k, (n, a, m) in SUP.items(): L[k] = alvo(foto(n, **a), m)
    # paredes com a marca da maré: pedra que escurece e ganha limo embaixo (2 m de altura por textura)
    y = np.linspace(0, 1, R)[:, None, None]; r = np.random.default_rng(3); z = np.asarray(Image.fromarray((r.random((9, 17)) * 255).astype(np.uint8)).resize((R, R), Image.BICUBIC), np.float32)[..., None] / 255
    for nm, a, b in (('parede_m', 'parede', 'limo'), ('arenito_m', 'arenito', 'limo')):
        t = np.clip((y - .42 + (z - .5) * .5) * 5, 0, 1); A = L[a].astype(np.float32); ve = A * np.array([.55, .72, .60]); L[nm] = paleta((A * (1 - t) + ve * t) / 255, 48)
# ------------------------------------------------------------------ objetos: nome: (modelo, triângulos, páginas, opções)
OBJ = dict(bau=('treasure_chest', 260, 1, dict(fora=('lid', 'lock'))), bau_t=('treasure_chest', 150, 1, dict(so=('lid', 'lock'))), lampiao=('wooden_lantern_01', 170, 1, dict(fora=('door',), sat=.8)), castical=('brass_candleholders', 200, 1, {}), escudo=('kite_shield', 170, 1, {}), sabre=('wooden_handle_saber', 260, 1, dict(con=1.3)), punhal=('ornate_medieval_dagger', 230, 1, dict(con=1.2)),
    maca=('ornate_medieval_mace', 420, 1, dict(con=1.25)), espada=('antique_estoc', 300, 1, dict(con=1.2)), concha=('lambis_shell', 260, 1, dict(con=1.2, g=1.1)), leao=('lion_head', 420, 1, dict(sat=.3, cor=(.9, 1, .95))), estatua=('gothic_statue', 620, 1, dict(sat=.4, cor=(.92, 1, .97))), busto=('marble_bust_01', 380, 1, dict(sat=.3, cor=(.9, 1, .96))), barril=('wine_barrel_01', 170, 1, dict(con=1.3)), balde=('wooden_bucket_01', 120, 1, {}),
    jarro=('jug_01', 110, 1, {}), vaso=('brass_vase_01', 130, 1, dict(sat=.8)), anfora=('ceramic_vase_01', 130, 1, {}), canhao=('cannon_01', 480, 1, {}), baleia=('bronze_whale_statue', 300, 1, {}), chifre=('bull_head', 260, 1, {}), chapeu=('fishermans_hat', 90, 1, {}), livros=('book_encyclopedia_set_01', 150, 1, {}), cavalo=('horse_head', 300, 1, {}), banco=('wooden_stool_01', 110, 1, {}), mesa=('WoodenTable_02', 60, 1, {}), taca=('brass_goblets', 160, 1, {}),
    pedra1=('coast_rocks_05', 170, 1, dict(sat=.6, con=1.3)), pedra2=('rock_face_01', 220, 1, dict(sat=.4, con=1.2, cor=(.9, 1, 1.05))), lajedo=('coast_land_rocks_02', 420, 1, dict(sat=.6, con=1.3)), costa=('coast_rocks_03', 800, 1, dict(sat=.6, con=1.3)),
    navio=('dutch_ship_medium', 2100, 3, dict(so=('hull',), con=1.3, pts=1500000)), mastro=('dutch_ship_medium', 1500, 2, dict(so=('rigging',), con=1.2)), vela=('dutch_ship_medium', 340, 1, dict(so=('sails',), sat=.6)), caixa=('@wooden_crate_01', 90, 1, {}), caixa2=('@wooden_crate_02', 60, 1, {}), barris=('@wooden_barrels_01', 260, 1, {}), fogueira=('@stone_fire_pit', 240, 1, {}), escada=('@wooden_ladder', 140, 1, {}), tronco=('@dead_tree_trunk', 220, 1, dict(sat=.5)), raiz=('@root_cluster_01', 300, 1, dict(sat=.6)), pedra3=('@boulder_01', 120, 1, dict(sat=.4, con=1.3)), pedra4=('@rock_09', 110, 1, dict(sat=.5)), pedra5=('@namaqualand_boulder_03', 130, 1, dict(sat=.3, cor=(.88, 1, 1.06))))
def objeto(n):
    m, alvo_, pag, o = OBJ[n]; d = f'{MA}/{m[1:]}' if m[0] == '@' else f'{MD}/{m}'; P = gltf(d, o.get('so'), o.get('fora', ()))
    p, nn, c = pontos(P, o.get('pts', 500000)); lz = np.clip(.86 + .22 * nn[:, 1], .6, 1.1)[:, None]; V, F = reduz(P, alvo_); vm, I, UV, PG = desdobra(V, F, R, pag); T = assa(V[vm], I, UV, PG, pag, p, c * lz)
    nm = [n] if pag == 1 else [f'{n}{i}' for i in range(pag)]; T2 = nivel(T, o.get('con', 1.2), o.get('sat', .85), o.get('cor', (1, 1, 1)), o.get('g', 1.))
    return n, V[vm], I, UV, PG, {k: paleta(t, 56) for k, t in zip(nm, T2)}
if __name__ == '__main__':
    from multiprocessing import Pool
    ns = [n for n in OBJ if not so or n in so]
    with Pool(4) as pool:
        for n, V, I, UV, PG, T in pool.imap_unordered(objeto, ns):
            O[n + '.v'], O[n + '.f'], O[n + '.u'], O[n + '.p'] = V, I, UV, PG; L.update(T); print(n, len(I), 'tri', len(V), 'vert', np.round(V.min(0), 2), np.round(V.max(0), 2), flush=True)
    for f, D in (('tex', L), ('obj', O)):
        fn = f'{OUT}/{f}.npz'; a = dict(np.load(fn)) if so and os.path.exists(fn) else {}; a.update(D); np.savez(fn, **a)
