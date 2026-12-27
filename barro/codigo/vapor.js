// VAPOR: os ralos das Termas. Chiam, sopram água fervendo por dois segundos e deixam no ar uma névoa que demora a sumir. O jato queima quem estiver em cima (você e eles); a névoa só mostra o que se esconde nela.
import { BICHOS } from './bichos.js'; import { pt } from './efeitos.js'; import { S, F } from './ficha.js';
const r = (a, b) => a + Math.random() * (b - a), cl = (v, a, b) => Math.max(a, Math.min(b, v)); export const JATOS = [], CHIA = 1.15, SOPRA = 2.1; const NEV = new Set();
export const COZ = new Set(['vulto', 'salam', 'violante']); // quem não sente
export const novoJato = (x, y, z, o = {}) => { const j = { x, y, z, r: .95, per: 7.5, t: r(0, 5), on: 1, rn: 2.3, n: 0, f: 0, tic: 0, ...o }; JATOS.push(j); NEV.add(j); return j; };
// névoa avulsa (a Dama sopra, a Salamandra molhada solta): some sozinha
export const novaNevoa = (x, y, z, rn = 2, t = 4) => { const n = { x, y, z, rn, n: 1, some: t, so: 1 }; NEV.add(n); return n; };
export const nevoaEm = (x, y, z) => { let m = 0; for (const j of NEV) if (j.n > 0 && Math.abs(j.y - y) < 2.6) { const d = Math.hypot(j.x - x, j.z - z); if (d < j.rn) m = Math.max(m, j.n * cl((j.rn - d) / .5, 0, 1)); } return m; };
export const queima = (J, d, x = 0, z = 0) => J.ferir(d * (S.frio > 0 ? .3 : 1) * (1 - (F.calor || 0)), x, z, null, 'chao'); // corpo frio segura quase todo o calor
export const limpaVapor = () => { for (const n of NEV) if (n.so) NEV.delete(n); for (const j of JATOS) { j.n = j.f = 0; j.dv = 0; } };
export const nuvem = (x, y, z, o) => pt(x, y, z, { tipo: .6, at: .8, vida: r(1.4, 2.6), tam: r(.30, .5), cresce: .35, cor: [.40, .42, .41], add: .35, vy: r(.2, .6), vx: r(-.25, .25), vz: r(-.25, .25), ...o });
export function passoVapor(dt, J) { const P = J.pl; for (const j of NEV) { const d = Math.hypot(j.x - P.x, j.z - P.z), longe = d > 24 || Math.abs(j.y - P.y) > 6;
    if (j.so) { j.some -= dt; j.n = cl(j.some, 0, 1); if (j.some <= 0) { NEV.delete(j); continue; } } else {
      if (longe) { j.n = 0; j.f = 0; j.t += dt; continue; } if (j.on) j.t += dt; else if (j.f) j.t += dt; const u = j.t % j.per, sop = u > CHIA && u < CHIA + SOPRA, f0 = j.f; j.f = !j.on && !f0 ? 0 : u < CHIA ? 1 : sop ? 2 : 0;
      if (j.f === 1 && f0 !== 1) J.som('vapor_chia', d < 14 ? .55 : .2, r(.92, 1.08), j); if (j.f === 2 && f0 !== 2) { J.som('vapor', .8, r(.92, 1.08), j); if (d < 5) J.treme(.05, .3); }
      if (j.f === 1 && Math.random() < dt * 16) { const a = r(0, 6.28); pt(j.x + Math.sin(a) * j.r * .6, j.y + .08, j.z + Math.cos(a) * j.r * .6, { tipo: .6, vy: r(.5, 1.4), vida: r(.3, .6), tam: r(.05, .10), cresce: .2, cor: [.5, .5, .48], add: .3 }); }
      if (sop && j.f) { j.n = Math.min(1, j.n + dt * 3); if (Math.random() < dt * 26) pt(j.x + r(-.3, .3), j.y + .1, j.z + r(-.3, .3), { tipo: .6, vy: r(3.2, 5.2), vx: r(-.5, .5), vz: r(-.5, .5), at: 1.4, vida: r(.7, 1.2), tam: r(.16, .28), cresce: .75, cor: [.62, .62, .58], add: .25 }); if (Math.random() < dt * 14) pt(j.x + r(-.4, .4), j.y + .1, j.z + r(-.4, .4), { vy: r(2.5, 5), vx: r(-1, 1), vz: r(-1, 1), g: 9, vida: .7, tam: .014, cor: [.7, .75, .72], add: .5, chao: j.y });
        if ((j.tic -= dt) < 0) { j.tic = .42; if (J.vivo && d < j.r + .15 && P.y - j.y < 2.6 && P.y - j.y > -.6) queima(J, 11); for (const b of BICHOS) if (b.hp > 0 && !b.chefe && !COZ.has(b.tipo) && !b.escondida && Math.abs(b.y - j.y) < 1.2 && Math.hypot(b.x - j.x, b.z - j.z) < j.r + (b.rc || .3) * .5) { b.hp = Math.max(1, b.hp - 9); b.bate = .7; b.visto = Math.max(b.visto || 0, 4); } } }
      else j.n = Math.max(0, j.n - dt * .26); }
    if (j.n > .05 && !longe && Math.random() < dt * 9 * j.n * Math.min(1, j.rn / 2.3)) { const a = r(0, 6.28), q = Math.sqrt(Math.random()) * j.rn * .8; nuvem(j.x + Math.sin(a) * q, j.y + r(.2, 1.7), j.z + Math.cos(a) * q, { tam: r(.35, .6), cor: [.30, .32, .31].map(c => c * (.5 + .5 * j.n)) }); } } }
// O BANHO DA RAINHA: quatro registros na parede. Cada um aberto põe um quarto do vapor. Quem mexe neles é o jogador (termas.js) e a Dama (bichos18.js)
export const BANHO = { x: 105, y: -11.5, z: -113.5, r: 9.0, nv: 0 }, REGS = [], abertos = () => REGS.reduce((n, q) => n + (q.on ? 1 : 0), 0);
