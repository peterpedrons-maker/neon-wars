// LEVA 5: quem faltava no Jardim de Sal e no Paço, os quadros do mestre da música e O PAR DO BAILE (corpos em bichos15.js e bichos16.js; textos em dados13.js).
import { T, cena, Forma, matMovel, sonda } from './motor.js'; import { S, salva } from './ficha.js'; import * as U from './ui.js'; import { BICHOS } from './bichos.js'; import { lutando3, De, CH3 } from './parte3.js'; import { Leao, Cisne, Cozinheiro, Armadura, Retrato, penduraQuadro } from './bichos15.js'; import { Par } from './bichos16.js'; import { pt, luzViva } from './efeitos.js';
const V3 = T.Vector3, H = () => (S.h ||= {}); let C, J, P, folha = null, valT = 0;
const Y = 4; // chão do paço
export const QUAD = [[93.9, Y + .42, -107.95, 0], [98.5, Y + .42, -107.95, 0], [109.25, Y + .42, -107.95, 0], [115.2, Y + .42, -107.95, 0]]; // os quatro do mestre
export const LISTA13 = [ // sempre no fim da lista geral
  [Leao, { x: 96.3, y: 1.6, z: -78.0, a: .7 }], [Leao, { x: 111.8, y: 1.5, z: -77.6, a: -.7 }], [Leao, { x: 96.9, y: 0.1, z: -67.2, a: .8 }], [Leao, { x: 119.2, y: 1.5, z: -78.6, a: -.7, isca: 1 }],
  [Cisne, { x: 103, y: 1.5, z: -73.9, a: 0, ro: [103, -73.9, 1.15], depois: 'jardineira' }], [Cisne, { x: 93.6, y: 4.5, z: -87.4, a: 1.57, ro: [93.6, -90.5, 3.05], depois: 'jardineira' }], [Cisne, { x: 112.6, y: 4.5, z: -87.4, a: 1.57, ro: [112.6, -90.5, 3.05], sen: -1, depois: 'jardineira' }],
  [Cozinheiro, { x: 85.4, y: 4.5, z: -110.6, a: .6, leva: ['c_ceia', 'c_ceia'] }], [Cozinheiro, { x: 94.8, y: 4.5, z: -122.6, a: -.8 }],
  [Armadura, { x: 88.4, y: 4.5, z: -104.95, a: Math.PI }], [Armadura, { x: 122.8, y: 4.6, z: -111.4, a: -Math.PI / 2 }], [Armadura, { x: 119.0, y: 4.5, z: -121.6, a: 1.2 }],
  [Retrato, { x: 98.5, y: Y + .42, z: -107.9, a: 0, qi: 1, meus: [0, 1, 2, 3], unico: 'compasso', nome: 'O Mestre da Música', max: 180, dano: 21, xp: 150, luas: 60, leva: ['compasso', 'compasso'] }] ];
CH3.par = { C: Par, solto: 22, p: { x: 106, y: Y, z: -118.4, a: 0 }, mus: 'm_valsa', ep: { x: 110.4, y: Y, z: -114.2 }, eco: [280, 'do Par do Baile'], entra: () => H().valsa && De().valenca && P.y > 3 && P.y < 6 && P.x > 99.4 && P.x < 112.8 && P.z > -124 && P.z < -110.8, fim: 'A valsa acabou', n: 'O Par do Baile' };
export function iniciar13(c) { C = c; J = c.J; P = J.pl; const { INT, item } = C, olha = (x, y, z, txt, L, d = 2.3, mais) => INT.push({ p: new V3(x, y, z), r: d, txt, ...mais, on: () => C.diz('', typeof L === 'function' ? L() : L) });
  for (const q of QUAD) penduraQuadro(...q);
  // coreto: a página que falta
  INT.push({ p: new V3(114.4, 2.4, -81.4), r: 2.6, quando: () => S.itens.compasso && !H().valsa, txt: 'Pôr a página na estante', on() { H().valsa = 1; S.itens.compasso = 0; delete S.itens.compasso; salva(); valT = 14; J.som('papel_r', .8); C.diz('', ['Você põe a página no lugar. Por um instante nada acontece.', 'Então o violoncelo termina a frase que começou há cem anos.', 'Lá em cima, atrás das janelas do paço, alguém volta a dançar.']); } });
  olha(110.8, 5.6, -124.6, 'Olhar o chão riscado', () => De().par ? ['Um círculo gasto no mármore. No meio, um punhado de sal e um brinco.'] : ['Um círculo gasto no mármore, do tamanho de um casal.'], 1.9, { quando: () => !lutando3() });
  item('c_pintor', 120.6, 4.8, -106.9, 'c_pintor'); item('c_danca', 99.8, 4.1, -124.6, 'c_danca'); }
export const limpa13 = () => { valT = 0; };
export function passo13(dt) { if (valT > 0) valT -= dt; }
export const musica13 = () => valT > 0 && !lutando3() ? 'm_valsa' : ''; // a valsa que os músicos terminam no coreto
// feitiço Punhado de sal
export function feitico13(k, { pw, x, y, z, dx, dy, dz, ry }) { if (k !== 'punhado') return 0; J.som('areia_1', 1, 1.25); for (let i = 0; i < 60; i++) { const a = ry + (Math.random() - .5) * 1.0, v = 4 + Math.random() * 7, sx = -Math.sin(a), sz = -Math.cos(a); pt(x + dx * .4, y - .1, z + dz * .4, { vx: sx * v, vz: sz * v, vy: dy * 6 + (Math.random() - .3) * 2, g: 5, at: 1.6, vida: .4 + Math.random() * .5, tam: .02 + Math.random() * .035, cor: [.9, .97, 1], add: .35 }); } luzViva(x + dx, y, z + dz, [.8, 1.1, 1.3], 5, .2);
  for (const b of BICHOS) { if (b.hp <= 0 || b.escondida || !b.raiz.visible) continue; const ex = b.x - x, ez = b.z - z, d = Math.hypot(ex, ez); if (d > 4.4 + b.rc || Math.abs(b.y - P.y) > 2.4) continue; if (d > .9 && (ex * dx + ez * dz) / d < .82) continue; C.fere?.(b, 11 * pw, ex / (d || 1), ez / (d || 1), 'magia', true); if (b.hp > 0) b.lento = Math.max(b.lento || 0, b.chefe ? 1.5 : 4); } return 1; }
