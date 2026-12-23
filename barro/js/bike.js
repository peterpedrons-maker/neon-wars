// Bicicleta: monta as peças, suspensão, direção, rodas, pedivela
import * as T from './lib/three.js';
import { pacote, geo, pintar, matPecas, novaSujeira } from './modelo.js';
export const CORES = { laranja: '#f0480f', branco: '#e9ebe6', preto: '#15181a', verde: '#1f8a4c', azul: '#1763c6', amarelo: '#f2b705', vermelho: '#c21a1f', roxo: '#6a35b8', turquesa: '#12a59b', rosa: '#e0508c', grafite: '#4a5054', areia: '#b9a27a' };
const V = T.Vector3;
let decal;
function texDecal() {
  if (decal) return decal; const c = document.createElement('canvas'); c.width = 512; c.height = 96; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.font = 'italic 900 92px "Big Shoulders Display", Impact, sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('BARRO', 256, 52, 480);
  decal = new T.CanvasTexture(c); decal.anisotropy = 8; return decal;
}
export class Bike extends T.Group {
  constructor(p, cfg = {}, suj = novaSujeira(), simples = false) {
    super(); const j = p.j, q = j.q, v = a => new V(...a); this.suj = suj; this.info = j; this.partes = [];
    const alto = matPecas(suj), roda = matPecas(suj, '1.12', .9);
    const M = (n, mat, pai, pos) => { const g = geo(p, n, q); const m = new T.Mesh(g, mat); m.castShadow = true; m.receiveShadow = !simples; if (pos) m.position.copy(pos); pai.add(m); this.partes.push([n, m]); return m; };
    M('quadro', alto, this); M('selim', alto, this); this.mola = M('mola', alto, this);
    this.pivo = v([0, .42, -.055]); this.tras = new T.Group(); this.tras.position.copy(this.pivo); this.add(this.tras); const bal = M('balanca', alto, this.tras); bal.position.copy(this.pivo).negate();
    this.rodaT = M('roda', roda, this.tras, v(j.RA).sub(this.pivo));
    this.eixo = v(j.eixo); this.A0 = v(j.A0); this.dir = new T.Group(); this.dir.position.copy(this.A0); this.add(this.dir); const sub = new T.Group(); this.dir.add(sub); const gf = M('garfo', alto, sub); gf.position.copy(this.A0).negate();
    this.baixo = new T.Group(); this.dir.add(this.baixo); const be = M('bengala', alto, this.baixo); be.position.copy(this.A0).negate(); this.rodaF = M('roda', roda, this.baixo, v(j.FA).sub(this.A0));
    this.ped = new T.Group(); this.ped.position.copy(v(j.BB)); this.add(this.ped); M('pedivela', alto, this.ped); this.pe = [1, -1].map(s => { const m = M('pedal', alto, this.ped, new V(s * .128, -s * .165, 0)); return m; });
    this.angP = 0; this.compF = this.compT = 0; this.ester = 0;
    const dm = new T.MeshStandardMaterial({ map: texDecal(), transparent: true, polygonOffset: true, polygonOffsetFactor: -2, roughness: .35, alphaTest: .3 }); this.dm = dm;
    for (const s of [1, -1]) { const d = new T.Mesh(new T.PlaneGeometry(.30, .05), dm); d.position.set(s * .0355, .665, .368); const x = new V(0, .60, .72).normalize(); const z = new V(s, .02, 0), y = new V().crossVectors(z, x); if (s > 0) { x.negate(); y.crossVectors(z, x); } d.setRotationFromMatrix(new T.Matrix4().makeBasis(x, y, z)); this.add(d); }
    this.corrente(p); this.pintar(cfg);
  }
  corrente() { // corrente + cassete + cabos em tubos pretos
    const m = new T.MeshStandardMaterial({ color: '#23262a', metalness: .8, roughness: .4 }), c = new T.MeshStandardMaterial({ color: '#0c0d0e', roughness: .6 }); const tb = (pts, r, mt, pai = this, n = 14) => { const g = new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(a => new V(...a))), n, r, 5); const q = new T.Mesh(g, mt); q.castShadow = true; pai.add(q); };
    tb([[-.047, .409, 0], [-.05, .412, -.445]], .0035, m, this, 1); tb([[-.047, .281, 0], [-.05, .27, -.40], [-.05, .30, -.455]], .0035, m, this, 6);
    for (let i = 0; i < 6; i++) { const r = .044 - i * .0055, g = new T.CylinderGeometry(r, r, .003, 20); const q = new T.Mesh(g, m); q.rotation.z = Math.PI / 2; q.position.set(-.034 - i * .0042, .372, -.445); this.add(q); }
    const f = [this.A0.x, this.A0.y, this.A0.z], L = pts => pts.map(([a, b, d]) => [a - f[0], b - f[1], d - f[2]]);
    tb(L([[.20, 1.09, .47], [.12, 1.04, .60], [.075, .86, .60], [.078, .62, .68], [.07, .47, .745]]), .0028, c, this.dir, 20); tb([[-.18, 1.08, .47], [-.06, 1.02, .60], [-.035, .86, .53], [-.03, .62, .30], [-.03, .44, .06]], .0028, c, this, 20);
  }
  pintar(c = {}) {
    c = { quadro: '#f0480f', detalhe: '#15181a', aro: '#e9ebe6', ouro: '#c99a3a', ...c }; this.cfg = c;
    const tin = h => { const k = new T.Color(h), l = k.r * .3 + k.g * .59 + k.b * .11; return '#' + k.lerp(new T.Color(l, l, l), .10).multiplyScalar(.68).getHexString(); }; const pal = [['#101214', 0, .55], [tin(c.quadro), .25, .27], [c.detalhe, .1, .34], ['#b9bec4', 1, .3], ['#0b0b0c', 0, .88], [c.ouro, 1, .16], ['#f1f2ee', 0, .4], ['#a7adb3', 1, .34]], pr = pal.map(a => a.slice()); pr[1] = [c.aro, 0, .45];
    for (const [n, m] of this.partes) pintar(m.geometry, n === 'roda' ? pr : pal);
    const k = new T.Color(c.quadro), h = {}; k.getHSL(h); this.dm.color.set(h.l > .62 ? '#15181a' : '#f4f4ef');
  }
  /* placa de número no guidão */
  placa(num, nome, cor = '#ff5a1f') { const c = document.createElement('canvas'); c.width = 320; c.height = 192; const x = c.getContext('2d'); x.fillStyle = '#f4f5f0'; x.fillRect(0, 0, 320, 192); x.fillStyle = cor; x.fillRect(0, 152, 320, 40); x.textAlign = 'center'; x.fillStyle = '#12201b'; x.font = '900 158px "Big Shoulders Display", Impact, sans-serif'; x.fillText(num, 160, 138); x.fillStyle = '#fff'; x.font = '900 34px "Big Shoulders Display", Impact, sans-serif'; x.fillText(String(nome || '').toUpperCase(), 160, 185); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; if (!this.pl) { this.pl = new T.Mesh(new T.PlaneGeometry(.162, .096), new T.MeshStandardMaterial({ roughness: .5, polygonOffset: true, polygonOffsetFactor: -2 })); this.pl.rotation.x = .374; this.pl.position.set(0, 1.1015, .5285).sub(this.A0); this.dir.add(this.pl); } this.pl.material.map?.dispose(); this.pl.material.map = t; this.pl.material.needsUpdate = true; }
  /* cursos em metros (0..0.2), direção em rad, giro das rodas em rad */
  mover({ compF = 0, compT = 0, ester = 0, giroF = 0, giroT = 0, pedal = 0 }) {
    this.compF = compF; this.compT = compT; this.ester = ester; this.baixo.position.copy(this.eixo).multiplyScalar(compF);
    const a = compT / .405; this.tras.rotation.x = -(-a); this.mola.scale.setScalar(1); this.dir.quaternion.setFromAxisAngle(this.eixo, ester); this.rodaF.rotation.x = giroF; this.rodaT.rotation.x = giroT; this.ped.rotation.x = pedal; this.pe.forEach(m => m.rotation.x = -pedal); this.angP = pedal;
  }
  punho(s, out) { const p = this.info.punho; return out.set(s * p[0], p[1], p[2]).sub(this.A0).applyQuaternion(this.dir.quaternion).add(this.A0); }
  pedalPos(s, out) { const a = this.angP, y = -s * .165; return out.set(s * .128, .345 + y * Math.cos(a), y * Math.sin(a)); }
}
export const carregarBike = async (cfg, suj, s) => new Bike(await pacote('modelos'), cfg, suj, s);
