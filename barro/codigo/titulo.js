// TELA DE INÍCIO: o mar em contraluz, a fortaleza na frente da lua, um bote sem ninguém com a lanterna acesa.
// O nome do jogo mora só aqui (e em index.html, no manifesto e na imagem estilo/kit/nome.png, feita por tools/logo.py).
import { T, D, FX, TIT, LUA, cam } from './motor.js'; import { pt } from './efeitos.js'; import { casca, ondaMar } from './bote.js'; import { JANELAS } from './abertura.js'; import * as Som from './som.js';
export const NOME = 'Drowned Crown';
const LUZ0 = LUA.value.clone(), q = new T.Vector3(), cl = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), sua = t => { t = cl(t); return t * t * (3 - 2 * t); };
let t = 0, on = 0, acorda = 0, badala = 0; export let aberto = 0; // aberto: já passou do "toque para começar"
export function entra(jaAberto) { if (!on) { t = 0; badala = 0; } on = 1; TIT.value = 1; LUA.value.set(-.030, .150, -1); D.fog.value.set(.046, .074, .104, .0098); cam.fov = 33; cam.updateProjectionMatrix(); if (jaAberto) { aberto = 1; acorda = 9; } }
export function abre() { aberto = 1; acorda = 0; Som.som('sino', .30, .62); }
export function sai() { if (!on) return; on = 0; aberto = 1; TIT.value = 0; LUA.value.copy(LUZ0); cam.fov = 66; cam.updateProjectionMatrix(); FX.preto.value = 1; }
export function passo(dt) { // câmera, bote e janelas
  if (!on) return; t += dt; if (aberto) acorda += dt; const a = D.tempo.value; FX.preto.value = sua(t / 2.6);
  cam.position.set(.6 + Math.sin(a * .045) * 1.3, 2.05 + ondaMar(0, 122) * .45, 122 - 5 * sua(t / 26)); cam.rotation.set(.0525 + Math.sin(a * .55) * .0022, .010 + Math.sin(a * .045) * .010, Math.sin(a * .42) * .0045);
  const b = casca.malha; if (b) { const x = 7.9 - 1.1 * Math.sin(a * .035), z = 103 + Math.sin(a * .05), y = ondaMar(x, z); b.visible = true; b.userData.titulo = 1; b.position.set(x, y - .17, z); b.rotation.set(Math.sin(a * .8) * .035, 1.02 + Math.sin(a * .06) * .22, Math.sin(a * .62 + 1) * .05); b.updateMatrixWorld(); for (const m of b.userData.L) m.uniforms.amb.value.set(.016, .022, .032);
    q.set(0, 1.27, -casca.L + .46).applyMatrix4(b.matrixWorld); const f = .92 + Math.sin(a * 11) * .05 + Math.sin(a * 7.3) * .04; pt(q.x, q.y, q.z, { tipo: 1, tam: .10 * f, vida: .075, cor: [1.5, .9, .4] }); pt(q.x, q.y, q.z, { tipo: 1, tam: .70 * f, vida: .075, cor: [.15, .075, .026] });
    for (let i = 0; i < 5; i++) { const k = i / 4; pt(q.x + (cam.position.x - q.x) * k * .42 + Math.sin(a * 2.1 + i * 2) * .10, .05, q.z + (cam.position.z - q.z) * k * .42, { tipo: 1, tam: .20 + .10 * Math.sin(a * 3 + i * 1.7), vida: .075, cor: [.20 * (1 - k * .8), .10 * (1 - k * .8), .032 * (1 - k)] }); } }
  JANELAS.forEach(([x, y, z], i) => { const u = acorda - .5 - i * .45; if (u < 0) return; const k = 1 + 1.7 * Math.exp(-u * 2.2), v = i === JANELAS.length - 1 ? 1.25 + .25 * Math.sin(a * 1.1) : 1; pt(x, y, z + 1.4, { vida: .075, tam: 1.15 * k * v, cor: [1.5 * k, .74 * k, .22 * k], tipo: .7 }); });
  if (aberto && acorda > 16 + badala * 24) { badala++; Som.som('sino', .10, .62); }
}
