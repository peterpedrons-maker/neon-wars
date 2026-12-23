// Poses do ciclista em função do estado físico. O corpo é uma massa separada: fica em pé, absorve, recolhe, senta para pedalar.
import * as T from './lib/three.js';
const V = T.Vector3, Q = T.Quaternion, E = new T.Euler(), cl = (x, a, b) => x < a ? a : x > b ? b : x;
export const alvos = () => ({ quadril: { pos: new V(), quat: new Q() }, peito: new Q(), cabeca: new Q(), maoL: { pos: new V(), eixo: new V(), dir: new V() }, maoR: { pos: new V(), eixo: new V(), dir: new V() }, peL: { pos: new V(), quat: new Q() }, peR: { pos: new V(), quat: new Q() } });
const eq = (x, y, z, o) => o.setFromEuler(E.set(x, y, z, 'YXZ')), H = new V(), D = new V();
/* s: { corpo, pitch, roll, senta, selim, olha, pose, pedalando, sprint, ar, tailQ,
        gir (pedalada em pé 0..1), fase (pedivela), ata (postura de ataque 0..1), aero (turbo 0..1), fora (pé no chão na derrapagem, + = esquerda),
        par (parado, pé no chão), tr (trepidação), t, flip, spin, cai (descendo no ar), nod, festa } */
export function posar(b, s, o, f = 0) {
  const c = s.corpo || H.set(0, 0, 0), se = s.senta || 0, rec = Math.max(0, -c.y), P = s.pose || {}, nh = P.nohand || 0, su = P.superman || 0, tb = P.table || 0, pit = s.pitch || 0, rol = s.roll || 0, gir = (s.gir || 0) * (1 - se), ata = (s.ata || 0) * (1 - se), aero = (s.aero || 0) * (1 - se), par = s.par || 0, cf = Math.cos(s.fase || 0), sf = Math.sin(s.fase || 0), t = s.t || 0, tr = Math.min(1, s.tr || 0), n1 = Math.sin(t * 47) * .6 + Math.sin(t * 71 + 1) * .4, n2 = Math.sin(t * 39 + 2), fl = Math.min(1, Math.abs(s.flip || 0) * 1.6), sp = s.spin || 0;
  // quadril: em pé nos pedais, um pouco atrás do movimento central
  let y = (1.115 + c.y) * (f ? .955 : 1), z = -.205 + c.z - rec * .34, x = c.x; y = y * (1 - se) + (.975 + (s.selim || 0)) * se; z = z * (1 - se) - .175 * se; x *= 1 - se;
  // pedalada em pé: o peso cai de um pedal para o outro e sobe duas vezes por volta
  y += gir * (.018 + .026 * Math.cos((s.fase || 0) * 2 + .6)) - ata * .025 - aero * .10 + tr * n1 * .010; z += gir * .115 - ata * .05 - aero * .05; x += gir * .058 * cf + par * .07; if (se) { y += se * .006 * Math.sin((s.fase || 0) * 2); x += se * .012 * cf; }
  // tronco: ~38° em pé; dobra quando recolhe; compensa a inclinação da bike para ficar na vertical do mundo
  let inc = .50 + rec * 1.22 - c.z * .55 + pit * .42 * (1 - se * .5); inc = inc * (1 - se) + (.60 + pit * .5) * se + gir * .03 + ata * .05 + aero * .16 + tr * n2 * .018 - par * .22; inc = cl(inc, .12, 1.36);
  let lr = -rol * .46 + c.x * .35 - gir * .075 * cf, tw = (s.olha || 0) * .30 + gir * .085 * sf - rol * .16; if (s.fora) { lr -= s.fora * .06; x -= s.fora * .05; }
  if (fl) { y -= fl * .10; inc = inc + fl * .16; } const l3 = (p, q) => p + (q - p) * su; if (su) { y = l3(y, 1.27 * (f ? .97 : 1)); z = l3(z, -.52); x = l3(x, 0); inc = l3(inc, 1.18); } if (tb) { y += tb * .06; x -= tb * .07 * (P.dir || 1); lr += tb * .16 * (P.dir || 1); } if (nh) { inc -= nh * .50; y += nh * .06; z += nh * .03; }
  o.quadril.pos.set(x, y, z); eq(inc * .66 + su * .35, tw * .4 - gir * .07 * sf, lr * .5 + gir * .06 * cf, o.quadril.quat); eq(inc + .16, tw, lr, o.peito);
  // cabeça: olha para a saída da curva, estabiliza o horizonte, procura o pouso
  let hx = -.16 + pit * .62 - rec * .25 - (s.ar ? .06 : 0) + (s.cai || 0) * .20 + cl(s.nod || 0, -.25, .3) - ata * .05 - aero * .10 - nh * .30, hy = (s.olha || 0) * 1.35 + tw; if (s.flip) hx += (s.flip > 0 ? -.55 : .45) * fl; if (sp) hy += cl(sp * 2, -.95, .95); eq(cl(hx, -.75, .8), cl(hy, -1.15, 1.15), lr * .3 - rol * .38, o.cabeca);
  for (const [k, sg] of [['L', 1], ['R', -1]]) {
    const m = o['mao' + k]; b.punho(sg, m.pos); m.eixo.set(sg, .06, -.10).applyQuaternion(b.dir.quaternion).normalize(); m.dir.set(sg * .02, -.42 - rec * .3, .88).normalize();
    if (nh) { const bat = s.festa ? Math.sin(t * 9 + (sg > 0 ? 0 : 1.2)) * .07 : .03 * Math.sin(t * 13 + sg); H.set(sg * (s.festa ? .50 : .74), y + (s.festa ? .80 : .50) + bat, z + .26); m.pos.lerp(H, nh); if (nh < .95) m.pos.y += Math.sin(nh * Math.PI) * .10; D.set(-sg * .1, .4, -1).normalize(); m.eixo.lerp(D, nh).normalize(); D.set(sg * (s.festa ? .25 : .9), s.festa ? 1 : .42, .1).normalize(); m.dir.lerp(D, nh).normalize(); }
    const p = o['pe' + k]; b.pedalPos(sg, p.pos); p.pos.y += .013; const emp = -(p.pos.z) / .165; /* calcanhar desce empurrando, ponta desce puxando */ let a = cl(-(p.pos.z) * .9, -.2, .2) * (s.pedalando ? 1.9 : .4) + (s.pedalando ? .10 : -.09 - ata * .06) + emp * 0, lat = 0;
    const fo = Math.max(0, (s.fora || 0) * sg); if (fo > .01) { H.set(sg * .47, .085, .40); p.pos.lerp(H, fo); p.pos.y += Math.sin(fo * Math.PI) * .10; a = a * (1 - fo) - .20 * fo; lat = fo; } if (par && sg > 0) { H.set(.37, .03 - .37 * .13, -.02); p.pos.lerp(H, par); a *= 1 - par; lat = Math.max(lat, par * .5); }
    if (su) { H.set(sg * (.12 + .05 * Math.sin(t * 3)), y + .05, z - .78); p.pos.lerp(H, su); a += su * 1.35; } if (s.tailQ) { H.set(sg * .17, .66, .02 + .06 * sg); p.pos.lerp(H, s.tailQ); }
    eq(a, sg * (.14 + lat * .35), 0, p.quat);
    // joelho e cotovelo de fora abrem na curva
    const dentro = cl(rol * -sg * 1.3, -1, 1); o['joe' + k] = .22 + rec * .66 + (s.ar ? .10 : 0) - se * .14 + ata * .12 + Math.max(0, dentro) * .55 + lat * .5 - gir * .05 + par * (sg > 0 ? .3 : 0); o['cot' + k] = (.62 + rec * .65 + ata * .38 + gir * .10) * (1 - se * .35) + Math.max(0, -dentro) * .45;
  }
  o.cotY = -.42 + rec * 1.3 - se * .5 + ata * .26 - aero * .12; o.cotZ = -.75 + rec * .35 + ata * .15; return o;
}
/* em pé ao lado da bike (garagem, criação, pódio) */
export function emPe(o, t = 0, f = 0, var_ = 0) {
  const r = Math.sin(t * 1.3) * .006, hy = f ? .845 : .915; o.quadril.pos.set(Math.sin(t * .45) * .012, hy + r * .4, 0); eq(0, 0, Math.sin(t * .45) * .02, o.quadril.quat); eq(.03 + r * 2, Math.sin(t * .3) * .04, 0, o.peito); eq(-.03, Math.sin(t * .37) * .12, 0, o.cabeca); const k = f ? .92 : 1;
  for (const [n, sg] of [['L', 1], ['R', -1]]) { const m = o['mao' + n], p = o['pe' + n]; if (var_ === 1) { m.pos.set(sg * .16 * k, hy + .20, .20); m.eixo.set(sg * .3, .9, .2); m.dir.set(-sg * .9, .1, .4).normalize(); } else if (var_ === 2) { m.pos.set(sg * .34, hy + .92 + r * 3, .10); m.eixo.set(0, .1, sg * 1); m.dir.set(sg * .15, 1, 0).normalize(); } else { m.pos.set(sg * .27 * k, hy - .07 + r, .06); m.eixo.set(0, 0, 1); m.dir.set(sg * .08, -1, .08).normalize(); } p.pos.set(sg * .115, 0, .06); eq(0, sg * .2, 0, p.quat); }
  o.cotL = o.cotR = .6; o.cotY = -.2; o.cotZ = -1; o.joeL = o.joeR = .15; return o;
}
