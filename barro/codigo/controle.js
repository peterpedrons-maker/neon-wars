// CONTROLE (Xbox, PlayStation, Nintendo e os genéricos que o navegador reconhece): qual está em uso, o desenho dos botões na tela, a vibração e as contas das alavancas.
// Mexeu no controle = a tela troca teclas por botões e o toque some. Mexeu no mouse, no teclado ou na tela = volta ao que era.
const H = document.documentElement, NOMES = { xb: ['A', 'B', 'X', 'Y', 'LB', 'RB', 'LT', 'RT', '⧉', '☰', 'L3', 'R3', '↑', '↓', '←', '→'], ps: ['✕', '○', '□', '△', 'L1', 'R1', 'L2', 'R2', 'Share', 'Options', 'L3', 'R3', '↑', '↓', '←', '→'], ni: ['B', 'A', 'Y', 'X', 'L', 'R', 'ZL', 'ZR', '−', '+', 'L3', 'R3', '↑', '↓', '←', '→'] };
export const PAD = { on: 0, i: -1, marca: 'xb', vib: 1, inv: 0, sens: 1, quando: null }; const usou = {};
const marca = id => /054c|sony|playstation|dualshock|dualsense|wireless controller/i.test(id) ? 'ps' : /057e|nintendo|joy-?con|switch/i.test(id) ? 'ni' : 'xb';
export const bt = i => NOMES[PAD.marca][i];
const mexeu = g => g.buttons.some(b => b.pressed || b.value > .5) || g.axes.slice(0, 4).some(a => Math.abs(a) > .5);
// devolve o controle em uso: o último em que alguém mexeu (o navegador às vezes deixa um controle fantasma na posição 0)
export function pad() { const L = navigator.getGamepads?.() || []; let q = null; for (const g of L) { if (!g || !g.connected) continue; const m = mexeu(g); if (m && !usou[g.index]) q = g; usou[g.index] = m; } if (q && (!PAD.on || q.index !== PAD.i)) liga(q); return PAD.on ? L[PAD.i] || null : null; }
function liga(g) { PAD.on = 1; PAD.i = g.index; PAD.marca = marca(g.id || ''); H.classList.add('pad'); H.dataset.pad = PAD.marca; pinta(1); PAD.quando?.(1); }
export function desliga() { if (!PAD.on) return; PAD.on = 0; H.classList.remove('pad'); pinta(1); PAD.quando?.(0); }
addEventListener('gamepaddisconnected', e => { if (e.gamepad.index !== PAD.i || !PAD.on) return; desliga(); PAD.saiu?.(); });
// alavanca: miolo morto redondo, resposta fina no começo (mira) e cheia na ponta
export function alav(g, a, b, morto = .15, ex = 1) { const x = g.axes[a] || 0, y = g.axes[b] || 0, l = Math.hypot(x, y); if (l < morto) return [0, 0, 0]; const m = Math.min(1, (l - morto) / (.96 - morto)) ** ex; return [x / l * m, y / l * m, m]; }
// ms = um número, ou a lista do navigator.vibrate. A força acompanha a duração
export function treme(p) { if (!PAD.on || !PAD.vib) return false; const g = navigator.getGamepads?.()[PAD.i], v = g?.vibrationActuator, d = Array.isArray(p) ? p.reduce((s, x) => s + x, 0) : p; if (!v?.playEffect) return false; const f = Math.min(1, .18 + d / 90); try { v.playEffect('dual-rumble', { duration: Math.max(45, d * 2.2), strongMagnitude: f * f, weakMagnitude: f }).catch(() => { }); } catch { } return true; }
// tecla escrita na tela -> botão. No jogo e nos menus a mesma tecla faz coisas diferentes
const JOGO = { E: 0, Espaço: 1, R: 2, I: 3, Q: 4, C: 6, F: 7, M: 8, Esc: 9, Shift: 10, T: 12 }, MENU = { E: 0, Enter: 0, Esc: 1, Q: 2 }, ABA = { Q: 4, E: 5, Enter: 0, Esc: 1, '↑': '✚', '↓': '', '←': '', '→': '' };
const qual = (e, k) => { const m = e.dataset.j ? JOGO : e.closest('.teclas') ? ABA : e.closest('#tela, #fala, #pular') ? MENU : JOGO, v = m[k]; return v === undefined ? /^\d$/.test(k) ? '' : k : typeof v === 'number' ? bt(v) : v; };
let nq = 0; export function pinta(ja) { if (!ja && (!PAD.on || ++nq % 6)) return; for (const e of document.querySelectorAll('[data-t]')) { const v = PAD.on ? qual(e, e.dataset.t) : ''; if (e.dataset.p !== v) e.dataset.p = v; } for (const e of document.querySelectorAll('kbd')) { const o = e.dataset.q ??= e.textContent, v = PAD.on ? qual(e, o) : o; if (e.textContent !== v) e.textContent = v; if (PAD.on) e.dataset.p = v; else delete e.dataset.p; } }
// avisos escritos para o teclado, ditos com os botões do controle
const TR = [[/WASD anda,? e? ?o mouse olha/, () => 'a alavanca esquerda anda, a direita olha'], [/E pega, abre e conversa/, () => `${bt(0)} pega, abre e conversa`], [/o clique ou F|o clique/i, () => bt(7)], [/\bclique\b/i, () => bt(7)], [/Shift/, () => bt(10)], [/Espaço/, () => bt(1)], [/\bC\b/, () => bt(6)], [/\bQ\b/, () => bt(4)], [/\bR\b/, () => bt(2)], [/\bI\b/, () => bt(3)], [/\bT\b/, () => bt(12)]];
export const diz = t => { if (!PAD.on || typeof t !== 'string' || !t) return t; for (const [r, f] of TR) t = t.replace(r, f); return t[0].toUpperCase() + t.slice(1); };
