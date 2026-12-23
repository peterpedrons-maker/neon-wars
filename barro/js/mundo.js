// Dados do mundo + função de altura analítica (relevo + estradas + pistas com rampas, bermas e drops)
import { base } from './modelo.js';
export const M = { ok: false };
const ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
let H, N, CEL, L, bio, dens, ao, umid;
export async function carregarMundo(prog) {
  const [J, z] = await Promise.all([fetch(base + 'mundo.json').then(r => r.json()), fetch(base + 'mundo.bin').then(r => r.arrayBuffer())]); prog?.(.4);
  const raw = new Uint8Array(await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
  N = J.n; CEL = J.cel; L = N * CEL; const q = N * N; H = new Float32Array(q); const e = (J.hi - J.lo) / 65535;
  for (let i = 0; i < N; i++) { let a = 0; for (let j = 0; j < N; j++) { const k = i * N + j; a = (a + (raw[k] | raw[k + q] << 8)) & 65535; H[k] = a * e + J.lo; } }
  bio = raw.subarray(q * 2, q * 3); dens = raw.subarray(q * 3, q * 4); ao = raw.subarray(q * 4, q * 5); umid = raw.subarray(q * 5, q * 6);
  Object.assign(M, { J, H, N, CEL, L, bio, dens, ao, umid, ok: true }); indexar(J); return M;
}
/* cada prova tem a paisagem do seu lugar: troca os biomas vizinhos (0 campo, 1 mata tropical, 2 cerrado, 3 charneca, 4 alpino, 5 neve, 6 floresta de coníferas, 7 deserto, 8 encosta, 9 vila) */
const REG = { escola: [0, 1, 0, 0, 1, 0, 1, 0, 8, 9], araxa: [2, 1, 2, 2, 1, 2, 1, 2, 2, 2], santos: [1, 1, 1, 1, 1, 1, 1, 1, 8, 9], brasil: [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], ness: [3, 4, 3, 3, 4, 3, 4, 3, 3, 3], black: [4, 4, 4, 4, 4, 4, 6, 4, 4, 4], mega: [0, 4, 4, 4, 4, 5, 6, 4, 4, 0], whis: [6, 6, 6, 6, 6, 6, 6, 6, 6, 6], utah: [7, 7, 7, 7, 7, 7, 7, 7, 7, 7] };
export function regiao(pista) {
  if (M.reg === pista) return false; M.reg = pista; const R = REG[pista] || REG.escola, n = N * N; if (M.bio === bio) { M.bio = new Uint8Array(n); M.dens = new Uint8Array(n); } const id = M.tId.image.data, s4 = M.tS.image.data, ral = pista === 'utah' ? .12 : pista === 'ness' ? .55 : 1;
  for (let i = 0; i < n; i++) { const b = bio[i], r = R[b]; M.bio[i] = id[i] = r; const d = r === b ? dens[i] : pista === 'utah' ? dens[i] * ral : b === 7 || b === 5 ? 60 + dens[i] * .5 : dens[i] * ral; M.dens[i] = s4[i * 4] = d; } M.tId.needsUpdate = M.tS.needsUpdate = true; return true;
}
// ------------------------------------------------ caminhos
export class Caminho {
  constructor(id, o, ds, pista) {
    this.id = id; this.pista = pista; const n = this.n = o.x.length, F = a => Float32Array.from(a); this.x = F(o.x); this.z = F(o.z); this.y = F(o.y); this.w = pista ? F(o.w) : new Float32Array(n).fill(o.w); this.k = pista ? F(o.k) : new Float32Array(n); this.s = pista ? Uint8Array.from(o.s) : new Uint8Array(n).fill(o.s); this.r = pista ? F(o.r) : new Float32Array(n).fill(.008); this.f = o.f || []; this.fecha = !!o.fecha; this.fim = o.fim;
    this.L = new Float32Array(n); for (let i = 1; i < n; i++) this.L[i] = this.L[i - 1] + Math.hypot(this.x[i] - this.x[i - 1], this.z[i] - this.z[i - 1]); this.comp = this.L[n - 1]; this.ds = this.comp / (n - 1); this.bl = pista ? 3.6 : 4.5; this.lama = new Uint8Array(n); this.esc = new Uint8Array(n);
    for (const [t, i, m] of this.f) { if (t === 'lama') this.lama.fill(1, i, i + m); if (t === 'escada') this.esc.fill(1, i, i + m); }
  }
  /* posição contínua p em amostras (float) */
  em(p, o = {}) { p = Math.min(this.n - 1.001, Math.max(0, p)); const i = p | 0, f = p - i, a = this.x, b = this.z; o.x = a[i] + (a[i + 1] - a[i]) * f; o.z = b[i] + (b[i + 1] - b[i]) * f; o.y = this.alt(p); const i0 = Math.max(0, i - 1), i1 = Math.min(this.n - 1, i + 2); o.tx = a[i1] - a[i0]; o.tz = b[i1] - b[i0]; const l = Math.hypot(o.tx, o.tz) || 1; o.tx /= l; o.tz /= l; o.w = this.w[i]; o.i = i; return o; }
  alt(p) { const y = this.y, n = this.n, i = Math.min(n - 2, p | 0), t = p - i, a = y[i > 0 ? i - 1 : 0], b = y[i], c = y[i + 1], d = y[i + 2 < n ? i + 2 : n - 1]; return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a))); }
}
const CI = 8; let NI, cab, pro; // índice espacial: por célula, lista ligada de segmentos
export const caminhos = []; export const pistas = {};
function indexar(J) {
  for (const e of J.estradas) caminhos.push(new Caminho(e.n, e, 4, false)); for (const k in J.pistas) { const c = new Caminho(k, J.pistas[k], 1, true); caminhos.push(c); pistas[k] = c; }
  NI = Math.ceil(L / CI); const cel = new Map();
  caminhos.forEach((c, ci) => { c.ci = ci; const R = c.bl + 1.5; for (let i = 0; i < c.n - 1; i++) { const r = Math.max(c.w[i], c.w[i + 1]) + R, x0 = Math.floor((Math.min(c.x[i], c.x[i + 1]) - r) / CI), x1 = Math.floor((Math.max(c.x[i], c.x[i + 1]) + r) / CI), z0 = Math.floor((Math.min(c.z[i], c.z[i + 1]) - r) / CI), z1 = Math.floor((Math.max(c.z[i], c.z[i + 1]) + r) / CI); for (let b = z0; b <= z1; b++) for (let a = x0; a <= x1; a++) { if (a < 0 || b < 0 || a >= NI || b >= NI) continue; const k = b * NI + a; let l = cel.get(k); if (!l) cel.set(k, l = []); l.push(ci, i); } } });
  M.cel = cel;
}
export const temCaminho = (x, z) => M.cel.has(((z / CI) | 0) * NI + ((x / CI) | 0));
export function temCaminhoPerto(x0, z0, x1, z1) { for (let b = Math.floor(z0 / CI); b <= Math.floor(z1 / CI); b++) for (let a = Math.floor(x0 / CI); a <= Math.floor(x1 / CI); a++) if (M.cel.has(b * NI + a)) return true; return false; }
// ------------------------------------------------ altura
const cr = (a, b, c, d, t) => b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)));
export function relevo(x, z) { // Catmull-Rom 2D na grade
  const u = x / CEL - .5, v = z / CEL - .5, j = Math.floor(u), i = Math.floor(v), fu = u - j, fv = v - i, g = (a, b) => H[(a < 0 ? 0 : a > N - 1 ? N - 1 : a) * N + (b < 0 ? 0 : b > N - 1 ? N - 1 : b)];
  return cr(cr(g(i - 1, j - 1), g(i - 1, j), g(i - 1, j + 1), g(i - 1, j + 2), fu), cr(g(i, j - 1), g(i, j), g(i, j + 1), g(i, j + 2), fu), cr(g(i + 1, j - 1), g(i + 1, j), g(i + 1, j + 1), g(i + 1, j + 2), fu), cr(g(i + 2, j - 1), g(i + 2, j), g(i + 2, j + 1), g(i + 2, j + 2), fu), fv);
}
export function relevoRapido(x, z) { const u = Math.min(N - 1.001, Math.max(0, x / CEL - .5)), v = Math.min(N - 1.001, Math.max(0, z / CEL - .5)), j = u | 0, i = v | 0, a = u - j, b = v - i, k = i * N + j; return (H[k] * (1 - a) + H[k + 1] * a) * (1 - b) + (H[k + N] * (1 - a) + H[k + N + 1] * a) * b; }
const P1 = new Float32Array(65536); { let s = 7; for (let i = 0; i < 65536; i++) { s = (s * 1664525 + 1013904223) >>> 0; P1[i] = s / 4294967296; } }
export function ruido(x, z) { const j = Math.floor(x), i = Math.floor(z), a = x - j, b = z - i, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b), h = (p, q) => P1[(((p & 255) << 8) | (q & 255))]; return (h(i, j) * (1 - u) + h(i, j + 1) * u) * (1 - v) + (h(i + 1, j) * (1 - u) + h(i + 1, j + 1) * u) * v; }
export const cam = (g, x, z) => { const j = Math.min(N - 1, Math.max(0, (x / CEL) | 0)), i = Math.min(N - 1, Math.max(0, (z / CEL) | 0)); return g[i * N + j]; };
const RUG = [.10, .30, .12, .42, .34, .30, .36, .30, .06, .02]; // aspereza do terreno livre por bioma (m)
/* res: {y, c (caminho), p (posição em amostras), d (lateral assinado), a (influência 0..1), n (nº de caminhos)} */
export function altura(x, z, res) {
  let y = relevo(x, z); const b = cam(bio, x, z), rg = RUG[b]; let det = (ruido(x * .21, z * .21) - .5) * rg * 1.5 + (ruido(x * .73 + 9, z * .73) - .5) * rg * .55;
  if (res) { res.c = null; res.a = 0; res.d = 99; res.p = 0; }
  const l = M.cel.get(Math.floor(z / CI) * NI + Math.floor(x / CI)); if (!l) return (y += det, res && (res.y = y), y);
  let i = 0; y += det; const m = l.length;
  while (i < m) { // agrupa por caminho (já vem ordenado: estradas antes das pistas)
    const ci = l[i], c = caminhos[ci]; let bd = 1e9, bp = 0, bs = 1;
    for (; i < m && l[i] === ci; i += 2) { const k = l[i + 1], ax = c.x[k], az = c.z[k], dx = c.x[k + 1] - ax, dz = c.z[k + 1] - az; let t = ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz); t = t < 0 ? 0 : t > 1 ? 1 : t; const ex = x - ax - dx * t, ez = z - az - dz * t, d2 = ex * ex + ez * ez; if (d2 < bd) { bd = d2; bp = k + t; bs = dx * ez - dz * ex > 0 ? 1 : -1; } }
    const d = Math.sqrt(bd), k = bp | 0, w = c.w[k] + (c.w[Math.min(c.n - 1, k + 1)] - c.w[k]) * (bp - k); if (d >= w + c.bl) continue;
    const inf = 1 - ss(w, w + c.bl, d), sd = d * bs; let h = c.alt(bp);
    if (c.pista) { const bk = c.k[k] + (c.k[Math.min(c.n - 1, k + 1)] - c.k[k]) * (bp - k), o = -sd * Math.sign(bk || 1), ab = Math.abs(bk), u = Math.max(0, o / w + .35); /* lado externo sobe em concha */ h += ab * w * (u * u * .62) - ab * .12 * w; if (o > w) h -= (o - w) * ab * .8; const rr = c.r[k]; if (rr > .03) h += ((ruido(x * 1.15, z * 1.15) - .5) * 1.5 + (ruido(x * 2.6 + 5, z * 2.6) - .5) * .7) * rr; else h += (ruido(x * .8, z * .8) - .5) * .05; if (c.lama[k]) h += -.07 + .05 * Math.cos(sd * 5.) * (Math.abs(sd) < 1.2 ? 1 : 0); }
    else h += (c.s[0] === 3 || c.s[0] === 13) ? (ruido(x * .7, z * .7) - .5) * .06 : -Math.min(d, w) * .015;
    y = y * (1 - inf) + h * inf; if (res && (inf > .02)) { if (inf >= res.a * .6 || c.pista) { res.c = c; res.a = inf; res.d = sd; res.p = bp; } }
  }
  if (res) res.y = y; return y;
}
const _r = {}; export function normal(x, z, o, e = .35) { const a = altura(x - e, z), b = altura(x + e, z), c = altura(x, z - e), d = altura(x, z + e), nx = a - b, nz = c - d, l = Math.hypot(nx, 2 * e, nz); o.set(nx / l, 2 * e / l, nz / l); return o; }
/* ponto mais próximo num caminho, a partir de um palpite (para progresso na prova) */
export function projetar(c, x, z, p0 = -1, jan = 40) { let a = 0, b = c.n - 1; if (p0 >= 0) { a = Math.max(0, (p0 | 0) - jan); b = Math.min(c.n - 1, (p0 | 0) + jan); } let bd = 1e18, bp = 0; for (let k = a; k < b; k++) { const dx = c.x[k + 1] - c.x[k], dz = c.z[k + 1] - c.z[k]; let t = ((x - c.x[k]) * dx + (z - c.z[k]) * dz) / (dx * dx + dz * dz); t = t < 0 ? 0 : t > 1 ? 1 : t; const d = (x - c.x[k] - dx * t) ** 2 + (z - c.z[k] - dz * t) ** 2; if (d < bd) { bd = d; bp = k + t; } } return { p: bp, d: Math.sqrt(bd) }; }
export const agua = (x, z) => { const l = M.J.lago; return Math.hypot(x - l[0], z - l[1]) < 560 ? l[3] : 0; };
