// Mãos do jogador: antebraço, mão e 15 juntas dos dedos. Os dedos fecham no cabo conforme a grossura dele, a mão fica
// presa ao cabo e quem dobra para o braço alcançar o ombro é o pulso. A esquerda é a direita espelhada.
import { T, D, peca } from './motor.js'; import { JUNTA, EIXO, PAI, PONTA, CABO, PEGA, GANCHO } from './pegadas.js';
const V = T.Vector3, Q = T.Quaternion, M4 = T.Matrix4, G = Math.PI / 180, cl = (x, a, b) => Math.max(a, Math.min(b, x)), v3 = a => new V(...a), J_ = JUNTA.map(v3), E_ = EIXO.map(v3), UP = new V(0, 1, 0), Z = new V(0, 0, 1);
const COMP = [1, 2, 3, 4, 5].map(f => J_[2 + (f - 1) * 3 + 1].clone().sub(J_[2 + (f - 1) * 3]).normalize()); // direção do primeiro osso de cada dedo
const POSE = a => new Float32Array(a.flat());
// por arma: [raio do cabo, altura da mão direita, altura da esquerda (duas mãos)]
export const CABOS = { punhal: [.0150, -.022], faca: [.016, -.028], amarras: [.016, -.030], maosanta: [.0200, -.026], presa: [.016, -.046], estilete: [.016, -.024], leque: [.015, -.052], pluma: [.017, -.045], cutelo: [.016, -.010], sabre: [.016, -.020], espguarda: [.016, -.024], vazante: [.016, -.024], tesoura: [.018, .035], sabrecap: [.016, -.022], espada: [.0145, -.024], florete: [.016, -.030], agulha: [.016, -.024], machadinha: [.0185, -.020], algoz: [.0195, -.020], malho: [.019, -.020], castical: [.0165, -.024], maca: [.0185, -.020], badalo: [.0185, -.020], cetro: [.018, -.030], frigideira: [.018, 0], croque: [.0207, 0], arpao: [.0217, 0], lanca: [.0217, 0], tridente: [.020, 0], lancamare: [.022, 0], picareta: [.0217, -.10],
  dobre: [.0215, 0, -.24], ancora: [.0232, .045, -.26], marreta: [.0232, 0, -.27], alabarda: [.0235, 0, -.25], remo: [.0226, .010, -.21], varejao: [.0232, .012, -.27], marrao: [.0234, 0, -.26], malhao: [.024, 0, -.27], montvelho: [.0198, -.028, -.22], picagrande: [.0262, .035, -.26], espadao: [.0198, -.012, -.21], lancaj: [.0232, 0, -.26], varaluz: [.0207, 0], bateroupa: [.0215, -.030], bisturi: [.0145, -.030], serra: [.0225, -.030], cortapapel: [.0165, -.040], espmonta: [.0165, -.022], gancho: [.0195, -.025], ferrao: [.0185, -.020], remofaria: [.0248, .010, -.26], sabrealm: [.0168, -.034], dentecoisa: [.0232, .012, -.30], espeto: [.0168, -.045], marretag: [.0245, .010, -.27], colher: [.0165, -.045], montante: [.020, -.010, -.23], arcocaca: [.0195, 0, -.014], arcobarb: [.0222, 0, -.014], arcocost: [.0222, 0, -.014], arcosebe: [.0205, 0, -.014] };
export const SOLTA = POSE([[6, 8, 10, 14, 0], [2, 8, 6, -8, 0], [2, 10, 8, -2, 0], [4, 12, 9, 5, 0], [6, 12, 9, 10, 0]]), // aberta, sem esforço
  LANCA = POSE([[-14, 0, 0, -6, 0], [-20, -8, -6, 4, 0], [-18, -8, -6, -1, 0], [-18, -8, -6, -6, 0], [-16, -6, -4, -8, 0]]), // dedos esticados e afastados
  JUNTADA = POSE([[34, 22, 18, 30, 16], [26, 44, 24, -14, 0], [32, 48, 28, -3, 0], [38, 48, 28, 6, 0], [44, 44, 26, 12, 0]]), // meio fechada, juntando força
  GANCHO_ = POSE(GANCHO[2]), PINCA = POSE([[44, 14, 14, 46, 28], [34, 46, 26, -18, 0], [38, 50, 30, -3, 0], [52, 60, 38, 7, 0], [58, 62, 40, 14, 0]]);
// dedos, centro e eixo do cabo na mão para o raio r; d = quanto o cabo está deitado na palma (0 reto, 1 de estocada)
export function pegada(r, o, d = 0) { let i = 0; while (i < PEGA.length - 2 && r > PEGA[i + 1][0]) i++; const a = PEGA[i], b = PEGA[i + 1], k = cl((r - a[0]) / (b[0] - a[0]), 0, 1), mx = (x, y, z, w) => { const u = x + (y - x) * k; return u + (z + (w - z) * k - u) * d; }; o.c.set(mx(a[1][0], b[1][0], a[3][0], b[3][0]), mx(a[1][1], b[1][1], a[3][1], b[3][1]), mx(a[1][2], b[1][2], a[3][2], b[3][2])); let n = 0; for (let f = 0; f < 5; f++) for (let j = 0; j < 5; j++, n++) o.p[n] = mx(a[2][f][j], b[2][f][j], a[4][f][j], b[4][f][j]); o.e.lerpVectors(CB, CB2, d).normalize(); return o; }
const t1 = new V(), t2 = new V(), t3 = new V(), t4 = new V(), a1 = new V(), a2 = new V(), a3 = new V(), qa = new Q(), qb = new Q(), ma = new M4(), mb = new M4(), mc = new M4(), tmp = { c: new V(), e: new V(), p: new Float32Array(25) }, um = new V(1, 1, 1);
const gira = (o, c, q) => { ma.makeRotationFromQuaternion(q); t1.copy(c).applyQuaternion(q); return o.copy(ma).setPosition(c.x - t1.x, c.y - t1.y, c.z - t1.z); };
export class Mao {
  constructor(esq, omb) { this.s = esq ? -1 : 1; this.omb = v3(omb); this.m = peca('maov', { ossos: 17, duplo: 1 }); this.m.frustumCulled = false; this.m.matrixAutoUpdate = false; this.B = this.m.material.uniforms.B.value; this.p = new Float32Array(SOLTA); this.pos = new V(); this.q = new Q(); this.pu = new Q(); this.c = new V(); this.lim = 1.2; this.deita = 0; this.novo = 1; }
  // dedos: vai para a pose pedida (passo 0..1)
  dedos(a, k = 1) { for (let i = 0; i < 25; i++) this.p[i] += (a[i] - this.p[i]) * k; }
  // base da mão: leva o eixo do cabo (eh) e o lado do pulso (wh), medidos na mão, para up e costas na cena
  base(eh, wh, up, cos) { const s = this.s; a1.copy(eh); a1.x *= s; a2.copy(wh); a2.x *= s; a2.addScaledVector(a1, -a2.dot(a1)).normalize(); a3.crossVectors(a1, a2); mb.makeBasis(a1, a2, a3).transpose(); a2.copy(cos).addScaledVector(up, -cos.dot(up)); if (a2.lengthSq() < 1e-6) a2.set(0, -1, 0).addScaledVector(up, up.y); a2.normalize(); a3.crossVectors(up, a2); mc.makeBasis(up, a2, a3).multiply(mb); return this.q.setFromRotationMatrix(mc); }
  // fecha num cabo: p = ponto do cabo, up = para onde ele aponta, cos = lado oposto ao fio (é por onde o braço chega), r = raio
  cabo(p, up, cos, r, sol = .75, dt = 1) {
    up.normalize(); t2.copy(this.omb).sub(p).normalize(); const ao = t2.dot(up), al = cl((-ao - .35) / .5, 0, 1); this.deita += (al - this.deita) * dt; pegada(r, tmp, this.deita); this.dedos(tmp.p);
    t2.addScaledVector(up, -ao); const lat = t2.length(); t2.normalize(); t3.copy(cos).addScaledVector(up, -cos.dot(up)).normalize(); let an = Math.atan2(a1.crossVectors(t3, t2).dot(up), t3.dot(t2)); an = sol * Math.tanh(an / sol) * cl(lat / .6, 0, 1); t3.applyAxisAngle(up, an); this.base(tmp.e, Z, up, t3); this.prende(p, tmp.c); }
  // dedos na corda: up = para onde a corda sobe, cos = para trás, na linha da flecha
  corda(p, up, cos, k) { this.dedos(GANCHO_, k); this.base(GA, Z, up, cos); this.prende(p, GC); }
  prende(p, c) { this.c.copy(c); this.pos.copy(p).sub(t1.copy(c).setX(c.x * this.s).applyQuaternion(this.q)); }
  livre(p, q) { this.pos.copy(p); this.q.copy(q); }
  // o antebraço procura o ombro dobrando só no pulso; k = quanto acompanha neste quadro
  monta(k = 1, olho = 0) { t2.copy(this.omb).sub(this.pos).normalize().applyQuaternion(qa.copy(this.q).invert()); t2.x *= this.s; const an = Math.acos(cl(t2.z, -1, 1)); if (an > this.lim) { t3.crossVectors(Z, t2); if (t3.lengthSq() > 1e-8) t2.copy(Z).applyAxisAngle(t3.normalize(), this.lim); }
    if (olho) { // o antebraço nunca passa na frente do rosto: se subiria colado na câmera, ele baixa, mesmo que o pulso dobre um pouco mais
      t4.copy(t2); t4.x *= this.s; t4.applyQuaternion(this.q); const u = (-.12 - this.pos.z) / Math.max(.05, t4.z), y = this.pos.y + t4.y * u; if (t4.z > .05 && u > 0 && y > -.18) { t4.y = (-.18 - this.pos.y) / u; t4.normalize().applyQuaternion(qa); t4.x *= this.s; const a2 = Math.acos(cl(t4.z, -1, 1)); if (a2 > 1.75) { t3.crossVectors(Z, t4).normalize(); t4.copy(Z).applyAxisAngle(t3, 1.75); } t2.copy(t4); } }
    qb.setFromUnitVectors(Z, t2); if (this.novo) { this.pu.copy(qb); this.novo = 0; } else this.pu.slerp(qb, k);
    const B = this.B, p = this.p; gira(B[0], J_[0], this.pu); B[0].scale(t1.set(1, 1, cl(this.omb.distanceTo(this.pos) / .56, .55, 1.6))); B[1].identity(); for (let f = 0; f < 5; f++) for (let j = 0; j < 3; j++) { const b = 2 + f * 3 + j; qa.setFromAxisAngle(E_[b], p[f * 5 + j] * G); if (!j) { qa.premultiply(qb.setFromAxisAngle(COMP[f], p[f * 5 + 4] * G)).premultiply(qb.setFromAxisAngle(UP, p[f * 5 + 3] * G)); } gira(B[b], J_[b], qa); B[b].premultiply(B[PAI[b]]); }
    ma.compose(this.pos, this.q, um); if (this.s < 0) ma.multiply(ESP); this.m.matrix.copy(ma); this.m.matrixWorldNeedsUpdate = true; for (const l of this.m.children) { l.matrixAutoUpdate = false; l.matrix.makeRotationFromQuaternion(this.pu); l.matrixWorldNeedsUpdate = true; } }
  // ponto da mão (medido na mão direita) na cena
  ponto(v, o) { return o.copy(v).setX(v.x * this.s).applyQuaternion(this.q).add(this.pos); }
}
const ESP = new M4().makeScale(-1, 1, 1), CB = v3(CABO[0]), CB2 = v3(CABO[1]), GC = v3(GANCHO[0]), GA = v3(GANCHO[1]);
