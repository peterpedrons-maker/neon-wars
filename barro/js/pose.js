// Poses do ciclista em função do estado físico. O corpo é uma massa separada: fica em pé, absorve, recolhe, senta para pedalar.
import * as T from './lib/three.js';
const V = T.Vector3, Q = T.Quaternion, E = new T.Euler(), cl = (x, a, b) => x < a ? a : x > b ? b : x;
export const alvos = () => ({ quadril: { pos: new V(), quat: new Q() }, peito: new Q(), cabeca: new Q(), maoL: { pos: new V(), eixo: new V(), dir: new V() }, maoR: { pos: new V(), eixo: new V(), dir: new V() }, peL: { pos: new V(), quat: new Q() }, peR: { pos: new V(), quat: new Q() } });
const eq = (x, y, z, o) => o.setFromEuler(E.set(x, y, z, 'YXZ')), H = new V(), D = new V();
/* s: { corpo:{x,y,z}, pitch, roll (do grupo da bike), senta 0..1, olha (yaw da cabeça), wy, pose:{nohand,superman,table,whip,dir}, tail, pump, sprint(fase), agach, genero } */
export function posar(b, s, o, f = 0) {
  const c = s.corpo || H.set(0, 0, 0), se = s.senta || 0, rec = Math.max(0, -c.y), P = s.pose || {}, nh = P.nohand || 0, su = P.superman || 0, tb = P.table || 0, wh = P.whip || 0, pit = s.pitch || 0, rol = s.roll || 0, esc = f ? .925 : 1;
  // quadril: em pé nos pedais, um pouco atrás do movimento central
  let y = (1.115 + c.y) * (f ? .955 : 1), z = -.205 + c.z - rec * .34, x = c.x; y += (s.sobe || 0); y = y * (1 - se) + (.975 + (s.selim || 0)) * se; z = z * (1 - se) - .175 * se; x *= 1 - se;
  // tronco: ~38° em pé; dobra quando recolhe; compensa a inclinação da bike para ficar na vertical do mundo
  let inc = .57 + rec * 1.32 - c.z * .55 + pit * .42 * (1 - se * .5); inc = inc * (1 - se) + (.60 + pit * .5) * se + (s.sprint || 0) * .10; inc = cl(inc, .12, 1.32); const lr = -rol * .42 + c.x * .35, tw = s.olha ? s.olha * .22 : 0;
  if (su) { const l = (p, q) => p + (q - p) * su; y = l(y, 1.25 * (f ? .97 : 1)); z = l(z, -.50); x = l(x, 0); inc = l(inc, 1.16); } if (tb) { y += tb * .05; x -= tb * .05 * (P.dir || 1); } if (nh) { inc -= nh * .42; y += nh * .05; }
  o.quadril.pos.set(x, y, z); eq(inc * .66 + su * .35, tw * .5, lr * .5, o.quadril.quat); eq(inc + .16, tw, lr, o.peito); eq(cl(.10 + pit * .75 - (s.ar ? .10 : 0), -.5, .6), (s.olha || 0) + tw, lr * .3 - rol * .35, o.cabeca);
  for (const [k, sg] of [['L', 1], ['R', -1]]) {
    const m = o['mao' + k]; b.punho(sg, m.pos); m.eixo.set(sg, .06, -.10).applyQuaternion(b.dir.quaternion).normalize(); m.dir.set(sg * .02, -.42 - rec * .3, .88).normalize();
    if (nh) { H.set(sg * (.62 + .06 * Math.sin(nh * 3)), y + .52, z + .30); m.pos.lerp(H, nh); D.set(-sg * .1, .4, -1).normalize(); m.eixo.lerp(D, nh).normalize(); D.set(sg * .8, .5, .1).normalize(); m.dir.lerp(D, nh).normalize(); }
    const p = o['pe' + k]; b.pedalPos(sg, p.pos); p.pos.y += .013; let a = cl(-(p.pos.z) * .9, -.2, .2) * (s.pedalando ? 1.6 : .5) + .06; if (su) { H.set(sg * .13, y + .04, z - .76); p.pos.lerp(H, su); a += su * 1.35; } if (s.tailQ) { H.set(sg * .16, .62, .02 + .05 * sg); p.pos.lerp(H, s.tailQ); }
    eq(a, sg * .14, 0, p.quat);
  }
  o.cot = (.62 + rec * .75) * (1 - se * .35); o.cotY = -.42 + rec * 1.3 - se * .5; o.cotZ = -.75 + rec * .35; o.joe = .20 + rec * .62 + (s.ar ? .06 : 0) - se * .12; return o;
}
/* em pé ao lado da bike (garagem, criação, pódio) */
export function emPe(o, t = 0, f = 0, var_ = 0) {
  const r = Math.sin(t * 1.3) * .006, hy = f ? .845 : .915; o.quadril.pos.set(Math.sin(t * .45) * .012, hy + r * .4, 0); eq(0, 0, Math.sin(t * .45) * .02, o.quadril.quat); eq(.03 + r * 2, Math.sin(t * .3) * .04, 0, o.peito); eq(-.03, Math.sin(t * .37) * .12, 0, o.cabeca); const k = f ? .92 : 1;
  for (const [n, sg] of [['L', 1], ['R', -1]]) { const m = o['mao' + n], p = o['pe' + n]; if (var_ === 1) { m.pos.set(sg * .16 * k, hy + .20, .20); m.eixo.set(sg * .3, .9, .2); m.dir.set(-sg * .9, .1, .4).normalize(); } else if (var_ === 2) { m.pos.set(sg * .34, hy + .92 + r * 3, .10); m.eixo.set(0, .1, sg * 1); m.dir.set(sg * .15, 1, 0).normalize(); } else { m.pos.set(sg * .27 * k, hy - .07 + r, .06); m.eixo.set(0, 0, 1); m.dir.set(sg * .08, -1, .08).normalize(); } p.pos.set(sg * .115, 0, .06); eq(0, sg * .2, 0, p.quat); }
  o.cot = .6; o.cotY = -.2; o.cotZ = -1; o.joe = .15; return o;
}
