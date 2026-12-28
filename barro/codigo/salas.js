// SALAS DE CHEFE: quem não é da luta não entra, não enxerga lá dentro e não atrapalha. Onde não há porta nem grade, um véu de maré marca a entrada e fecha durante a luta.
import { veu, sonda } from './motor.js'; import { BICHOS } from './bichos.js'; import { S } from './ficha.js'; import { piso } from './colisao.js'; import { pt, jorro } from './efeitos.js'; import { aviso } from './ui.js';
const cx = (x0, x1, z0, z1) => (x, z) => x > x0 && x < x1 && z > z0 && z < z1, ro = (a, b, q) => (x, z) => Math.hypot(x - a, z - b) < q, r = (a, b) => a + Math.random() * (b - a);
// y0, y1 = altura do chão da sala; em(x, z) = dentro; so = só vale a partir daí; antes: 1 = até a luta começar pode ter gente; veus: [x, y, z, largura, altura, lado]
export const SALAS = {
  guardiao: { y0: 2, y1: 10, em: (x, z) => z < -78.4 && Math.hypot(x + 4, z + 90) < 14 }, sineira: { y0: -8, y1: 0, em: cx(48.3, 69.1, -83.6, -56) },
  mae: { y0: -19, y1: -11, em: cx(102.6, 126.5, -23.2, -1), veus: [[102.6, -16.4, -15.6, 4.6, 3.6, 'x'], [111.2, -16.2, -23.2, 4.6, 3.8, 'z']] },
  moleiro: { y0: 3, y1: 9, em: cx(-29.1, -17, -97.6, -87.2), veus: [[-29.1, 4.4, -90.5, 3.4, 3.4, 'x']] },
  matias: { y0: -9, y1: 3, em: cx(25, 53.3, -22, 7), antes: 1, veus: [[53.3, -5.6, -1.2, 4.6, 4.2, 'x']] }, // ele corre pela volta toda: costelas, corredor de cima e bote
  santa: { y0: -16.5, y1: -12, em: cx(48.1, 60.4, -43.9, -32), veus: [[52.2, -14.6, -43.9, 8.4, 5.2, 'z'], [54.2, -14.6, -32, 6, 5.2, 'z'], [60.4, -14.6, -39.1, 4, 4.2, 'x']] },
  capataz: { y0: -20.5, y1: -14, em: cx(66.2, 81.8, -47.2, -32) }, jardineira: { y0: 3, y1: 9, em: cx(84, 122, -97.2, -84.6) },
  valenca: { y0: 3, y1: 9, em: cx(99, 113, -126, -109) }, par: { y0: 3, y1: 9, em: cx(99, 113, -126, -109) }, prego: { y0: 25, y1: 32, em: cx(99, 113, -127, -108.4) }, mare: { y0: 39, y1: 46, em: ro(104, -114, 9) },
  cobrador: { y0: -4, y1: 2, em: cx(-85, -65.8, -63, -45) }, matilha: { y0: -5, y1: -1.8, em: cx(-90, -77.6, -24, -11.4) }, montador: { y0: .6, y1: 3.4, em: cx(-70.2, -41.4, -28.2, -5.2), so: () => S.h?.trompa },
  cirurgiao: { y0: -13.5, y1: -10, em: (x, z) => x < -1.2 && Math.hypot(x + 8, z + 33.5) < 7.6 }, bibliotecario: { y0: -7, y1: -2.5, em: cx(48.1, 65, -112, -98) }, faria: { y0: -5, y1: -1, em: cx(79.4, 95.4, 31, 47.7) },
  almirante: { y0: -17, y1: -12.6, em: cx(85.2, 103.4, 84, 102) }, gaspar: { y0: -8.5, y1: -4.6, em: (x, z) => x > -18.3 && Math.hypot(x + 10, z + 13.5) < 9 }, violante: { y0: -13.2, y1: -9, em: ro(105, -113.5, 9.8) } };
let J = null; const L = Object.entries(SALAS).map(([k, s]) => Object.assign(s, { k, viva: 0, luta: 0, b: null, M: [] }));
export const naSala = (s, x, y, z) => y > s.y0 && y < s.y1 && s.em(x, z), deChefe = b => !!(b.chefe || b.extra || b.k3 || b.dono?.chefe || b.tipo === 'mae' || b.tipo === 'moleiro');
const chave = b => b.k3 || (b.tipo in SALAS ? b.tipo : ''), lutando = b => b.k3 || b.chefe ? !!b.ativo : b.est !== 'espera' && b.est !== 'morre';
const some = b => { b.hp = 0; b.saiu = 1; b.raiz.visible = false; }, comum = (b, s) => b.hp > 0 && !deChefe(b) && naSala(s, b.x, b.y + .1, b.z);
export function iniciarSalas(j) { J = j; for (const s of L) for (const [x, y, z, w, h, l] of s.veus || []) { const c = piso(x, y, z, .1, .8) ?? y, m = veu(w, h + .8); m.position.set(x, c - .8, z); if (l === 'x') m.rotation.y = Math.PI / 2; sonda(x, c + 1.5, z, m.material.uniforms.amb.value); s.M.push({ m, x, y: c, z, w, h, l }); } }
// ao povoar e ao descansar: comum que mora dentro de sala de chefe não aparece enquanto o chefe estiver de pé
export function limpaSalas() { olhaChefes(); for (const s of L) { s.era = s.viva; s.lutou = 0; if (s.viva && !s.antes) for (const b of BICHOS) if (comum(b, s)) some(b); } }
function olhaChefes() { for (const s of L) { s.b = null; s.viva = s.luta = 0; } for (const b of BICHOS) { const s = SALAS[chave(b)]; if (!s || b.hp <= 0 || s.b && s.b.k3) continue; s.b = b; s.viva = !s.so || s.so() ? 1 : 0; s.luta = s.viva && lutando(b) ? 1 : 0; } }
// a luta começou (ou a sala passou a valer): quem sobrou lá dentro se desfaz
function retira(s) { for (const b of BICHOS) if (comum(b, s)) { b.hp = 0; b.saiu = 1; b.muda('morre'); jorro(b.x, b.y + .8, b.z, 14, { cor: [.4, .55, .55], forca: 2, add: .15 }); } }
export function passoSalas(dt) { olhaChefes(); const P = J.pl; for (const s of L) { if (s.viva && !s.era && !s.antes || s.luta && !s.lutou) retira(s); if (s.luta && !s.lutou && s.veus) J.som('mergulho', .7, .55); s.era = s.viva; s.lutou = s.luta;
  for (const v of s.M) { const u = v.m.material.uniforms.k, q = s.luta ? 1 : s.viva ? .34 : 0; u.value += (q - u.value) * Math.min(1, dt * (s.luta ? 3.2 : 1.6)); v.m.visible = u.value > .01; if (s.luta && Math.random() < dt * 22 && Math.hypot(P.x - v.x, P.z - v.z) < 16) { const a = r(-.5, .5) * v.w; pt(v.x + (v.l === 'x' ? 0 : a), v.y + r(.1, 2.6), v.z + (v.l === 'x' ? a : 0), { vy: r(-1.6, -.5), vida: r(.5, 1), tam: r(.01, .022), cor: [.35, .8, .8], add: .6 }); } } } }
// comum não enxerga quem está em sala de chefe, e ninguém de fora se mete numa luta
export const cega = (b, p) => { if (deChefe(b)) return false; for (const s of L) if (s.viva && (s.luta || !s.antes && naSala(s, p.x, p.y + .1, p.z))) return true; return false; };
// depois de cada passo: comum não atravessa a entrada; o chefe e os dele não saem pelo véu
export function barra(b, x, y, z) { if (b.hp <= 0) return; const c = !deChefe(b); if (c && b.visto > .5 && cega(b, J.pl)) b.visto = .5; if (b.x === x && b.z === z) return; for (const s of L) if (s.viva && (c ? !s.antes || s.luta : s.veus && s.luta)) { const q = naSala(s, b.x, b.y + .1, b.z), a = naSala(s, x, y + .1, z); if (c ? q && !a : a && !q && b.y > s.y0 && b.y < s.y1) { b.x = x; b.z = z; if (c) b.y = y; return; } } }
// o jogador entra pelo véu, mas durante a luta não sai
export function segura(P, x, z) { for (const s of L) if (s.luta && s.veus && naSala(s, x, P.y + .1, z) && !s.em(P.x, P.z)) { if (s.em(P.x, z)) P.z = z; else if (s.em(x, P.z)) P.x = x; else { P.x = x; P.z = z; } if (!s.dito) { s.dito = 1; aviso('O véu só abre quando um dos dois cair'); } } }
// de fora não se fere quem está atrás do véu
export const atras = b => { const s = SALAS[chave(b)], P = J.pl; return !!(s && s.veus && s.b === b && !naSala(s, P.x, P.y + .1, P.z)); };
