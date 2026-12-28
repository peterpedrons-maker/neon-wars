// LEVA 1 do bestiário novo: quem mora da praia à vila, e o que esses bichos deixam no mundo (rastro da lesma, sanguessuga na vista). Textos em dados8.js, corpos em bichos5.js e bichos6.js.
import { Beata, passoLacos, limpaLacos } from './bichos6.js'; import { Cao, Gaivota, Centopeia, Sanguessuga, Rede, Mariposa, Lesma, Mula, Canario, passoPocas, limpaPocas } from './bichos5.js';
let J; export const iniciar8 = c => { J = c.J; };
export const passo8 = dt => { passoPocas(dt, J); passoLacos(dt, J); }; export const recolhe8 = () => { limpaPocas(); limpaLacos(); J.desgruda(); J.desenreda(); };
// sempre no fim da lista geral: a posição é o que o jogo salvo lembra
export const LISTA8 = [
  // praia (só depois da primeira ida à gruta). As redes saíram do começo: agora moram no Salão das Lanternas e no Átrio
  [Gaivota, { praia: 2, x: 11.9, z: 12.7, a: -2, y: 1.8 }], [Gaivota, { praia: 2, x: -13.6, z: 13.4, a: 1.6, y: 2 }], [Rede, { fora: 1, x: 7.4, z: 14.9, a: 3, y: 2 }], [Rede, { x: 14.4, z: -31.6, a: .4, y: 3 }], [Rede, { x: 2.4, z: -60.8, a: -1, y: 4.6 }],
  // Gargantas: quem cai na Sala das Costelas encontra um grilo só, longe do lugar da queda (fora: 1 = não nasce mais, mas guarda o lugar na lista)
  [Cao, { fora: 1, x: 32.6, z: -11.6, a: -1.4, y: -1.6, dorme: 1 }], [Cao, { fora: 1, x: 34.4, z: -13.6, a: -2.2, y: -1.6, dorme: 1, cor: [.86, .92, 1.04] }], [Centopeia, { fora: 1, x: 27.0, z: -15.4, a: 1.2, y: -1 }], [Sanguessuga, { fora: 1, x: 30.4, z: -17.6, a: -1, y: -1.6 }], [Sanguessuga, { fora: 1, x: 80.4, z: -4.6, a: -2, y: -15 }], [Sanguessuga, { x: 82.2, z: -4.8, a: -1.6, y: -16.6 }], [Cao, { x: 60.4, z: .6, a: -1.4, y: -7.4 }], [Cao, { fora: 1, x: 63.8, z: 1.6, a: -1.4, y: -7.4, cor: [.86, .92, 1.04] }],
  // Jardim Cego
  [Mariposa, { x: 77.6, z: -8.8, y: -14.6, a: 0 }], [Mariposa, { fora: 1, x: 84.6, z: -13.6, y: -14.6, a: 1 }], [Mariposa, { x: 83.6, z: -2.6, y: -15.9, a: 2 }], [Mariposa, { fora: 1, x: 73.2, z: -13.0, y: -10, a: 2 }], [Mariposa, { x: 80.0, z: -23.6, y: -12, a: 0 }], [Lesma, { fora: 1, x: 74.8, z: -4.6, y: -14.4, a: 3.2 }], [Lesma, { x: 89.0, z: -18.2, y: -15.4, a: -1.6 }],
  // mina
  [Mula, { x: 98.0, z: -34.0, a: Math.PI, y: -15 }], [Mula, { fora: 1, x: 104.4, z: -29.4, a: 1.57, y: -15 }], [Canario, { x: 91.4, z: -31.4, a: .6, y: -15 }], [Canario, { x: 103.0, z: -44.0, a: 0, y: -21 }], [Centopeia, { x: 110.6, z: -41.6, a: 0, y: -21, max: 70, dano: 20, xp: 38, luas: 12 }],
  // vila
  [Mula, { x: 56.4, z: -31.2, a: -1.2, y: -14, carro: 0 }], [Canario, { x: 49.4, z: -45.8, a: .6, y: -14 }], [Canario, { x: 44.8, z: -31.0, a: 1.2, y: -9.6 }], [Cao, { x: 33.2, z: -41.0, a: .5, y: -5, dorme: 1 }], [Cao, { x: 34.8, z: -42.6, a: .9, y: -5, dorme: 1 }],
  [Beata, { x: 53.0, z: -50.0, a: 3.0, y: -14 }], [Beata, { x: 47.0, z: -32.9, a: 1.2, y: -9.9 }], [Beata, { x: 34.8, z: -34.0, a: 1.2, y: -5 }], [Beata, { x: 109.0, z: -40.0, a: 0, y: -21 }] ];
