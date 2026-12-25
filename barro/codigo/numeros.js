// Números de dano: nascem no ponto do golpe, pulam para fora e somem. Ficam presos ao lugar no mundo, não à tela
import { T, cam } from './motor.js'; import { icone } from './icones.js';
const caixa = document.querySelector('#nums'), L = [], livres = [], v = new T.Vector3(), MAX = 14; let on = 1; export const ligaNumeros = q => { on = q; if (!q) limpa(); };
export function limpa() { for (const n of L.splice(0)) { n.e.hidden = true; livres.push(n.e); } }
// tipo: '' comum, cheio, fraco (ponto fraco), surpresa, guarda (bloqueado), magia, ven
// ic: escudo rachado (fraqueza) ou inteiro (resistência) ao lado do número, no lugar de palavra
export function numero(x, y, z, d, tipo = '', rot = '', ic = '') {
  if (!on || !caixa) return; if (L.length >= MAX) { const n = L.shift(); livres.push(n.e); } const e = livres.pop() || caixa.appendChild(document.createElement('div')); e.className = tipo; e.textContent = Math.max(1, Math.round(d)); if (ic) e.append(icone(ic)); if (rot) { const s = document.createElement('small'); s.textContent = rot; e.append(s); } e.hidden = false;
  L.push({ e, x, y, z, t: 0, vida: tipo === 'ven' ? .8 : tipo === 'cheio' || rot || ic ? 1.15 : .9, dx: (Math.random() < .5 ? -1 : 1) * (.10 + Math.random() * .16), h: tipo === 'ven' ? .28 : .46, k: tipo === 'ven' || tipo === 'guarda' ? .5 : 1 });
}
export function passoNumeros(dt) {
  if (!L.length) return; const W = innerWidth, H = innerHeight; cam.updateMatrixWorld(); for (let i = L.length - 1; i >= 0; i--) {
    const n = L[i]; n.t += dt; const u = n.t / n.vida; if (u >= 1) { n.e.hidden = true; livres.push(n.e); L.splice(i, 1); continue; }
    const s = 1 - (1 - Math.min(1, u * 1.7)) ** 3; v.set(n.x, n.y + n.h * s, n.z).project(cam); if (v.z > 1) { n.e.style.opacity = 0; continue; } const e = n.t < .09 ? 1 + .75 * n.k * (1 - n.t / .09) : 1; // nasce grande e assenta
    n.e.style.transform = `translate(${((v.x * .5 + .5 + n.dx * s * .16) * W).toFixed(1)}px,${Math.max(H * .12, (-v.y * .5 + .5) * H).toFixed(1)}px) translate(-50%,-50%) scale(${e.toFixed(2)})`; n.e.style.opacity = u > .7 ? (1 - u) / .3 : 1; }
}
