// Campo de capim em geometria: cada lâmina é uma fita curva, plantada em ladrilhos em volta da câmera, dobrada pelo vento e pela roda
import * as T from './lib/three.js';
import { M, altura, cam, ruido, agua } from './mundo.js';
import { G } from './terreno.js';
const rn = s => { let a = s >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
// por bioma: [cobertura 0..1, altura m, cor viva, cor seca, quanto é seco 0..1]
const BI = [
  [1, .24, [.075, .105, .026], [.23, .185, .085], .22], [.75, .17, [.045, .078, .020], [.15, .12, .055], .15], [.85, .42, [.105, .110, .034], [.31, .235, .105], .72], [.9, .27, [.078, .086, .030], [.215, .150, .070], .58], [1, .20, [.066, .096, .026], [.20, .165, .075], .20],
  [0], [.62, .16, [.042, .070, .022], [.14, .11, .05], .22], [.05, .22, [.12, .11, .05], [.33, .26, .14], .9], [.95, .30, [.074, .098, .028], [.24, .19, .085], .34], [1, .10, [.062, .100, .026], [.18, .16, .07], .08]];
const TS = 6, GR = 9; // ladrilho de 6 m; relevo amostrado em 9x9
export class Capim extends T.Group {
  constructor(q) {
    super(); this.q = q; this.R = [15, 27, 44][q]; this.dens = [11, 21, 34][q]; this.mx = Math.floor(TS * TS * this.dens); this.t = new Map(); this.livres = []; this.uP = { value: new T.Vector3(0, -99, 0) }; this.uR = { value: this.R }; this.vento = { value: new T.Vector2(1, .4) }; this.base = this.tufo([5, 6, 7][q]); this.mat = this.material();
  }
  /* um tufo: n lâminas de 5 vértices. pos = (lado, t, curva), aB = (dx, dz, ângulo, altura) */
  tufo(n) { const r = rn(5), P = [], B = [], I = []; for (let i = 0; i < n; i++) { const a = i / n * 6.283 + r() * 1.2, d = .02 + r() * .13, o = P.length / 3, cv = .25 + r() * .75, h = .55 + r() * .6, an = a + (r() - .5) * 1.4; for (const [s, t] of [[-1, 0], [1, 0], [-.78, .5], [.78, .5], [0, 1]]) { P.push(s, t, cv); B.push(Math.sin(a) * d, Math.cos(a) * d, an, h); } I.push(o, o + 1, o + 2, o + 2, o + 1, o + 3, o + 2, o + 3, o + 4); } return { p: new T.BufferAttribute(new Float32Array(P), 3), n: new T.BufferAttribute(new Float32Array(P.length).fill(1), 3), b: new T.BufferAttribute(new Float32Array(B), 4), i: new T.BufferAttribute(new Uint16Array(I), 1) }; }
  material() {
    const m = new T.MeshStandardMaterial({ side: T.DoubleSide, roughness: .72, envMapIntensity: .8 }); m.onBeforeCompile = sh => {
      Object.assign(sh.uniforms, { uT: G.uTempo, uV: this.vento, uPis: this.uP, uR: this.uR, uMolha: G.uMolha });
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aB,iA,iB,iC;varying vec3 vCo;varying float vTt;uniform float uT,uR,uMolha;uniform vec2 uV;uniform vec3 uPis;')
        .replace('#include <beginnormal_vertex>', `vec3 bw=(modelMatrix*vec4(iA.xyz,1.)).xyz;float cr=cos(iA.w),sr=sin(iA.w);vec2 of=vec2(aB.x*cr+aB.y*sr,-aB.x*sr+aB.y*cr)*(.8+iB.x*1.6);float an=aB.z+iA.w;vec2 dr=vec2(sin(an),cos(an));float ds=distance(bw.xz,cameraPosition.xz);
          float viv=smoothstep(0.,.12,uR/(uR+ds*2.2)*1.35-iB.w)*(1.-smoothstep(uR*.78,uR,ds));float hh=iB.x*aB.w*viv;float tt=position.y,cv=position.z*(.55+.9*iB.z);
          vec2 wp=bw.xz+of;float raj=sin(uT*.9+wp.x*.13+wp.y*.09)*.5+.5;float w=(sin(uT*2.3+wp.x*.7+wp.y*.5)*.35+sin(uT*5.1+wp.x*2.3)*.14+raj*.55);
          vec2 df=wp-uPis.xz;float pd=length(df),am=(1.-smoothstep(.10,.62,pd))*smoothstep(1.2,.2,abs(bw.y-uPis.y));
          vec2 inc=dr*cv*tt*tt*.62+uV*w*tt*tt*.34+df/max(pd,.05)*am*tt*.9;float sub=tt*(1.-.30*cv*tt)*(1.-am*.75)*(1.-uMolha*.12);
          vec3 objectNormal=normalize(vec3(-iB.y,1.6,-iC.x)+vec3(dr.x,0.,dr.y)*(.5*position.x*-.0+.45)*(.4+tt)+vec3(dr.y,0.,-dr.x)*position.x*.55);`)
        .replace('#include <begin_vertex>', `float lg=(.0032+.0042*iB.z)*(1.+ds*.085);vec3 transformed=iA.xyz+vec3(of.x,of.x*iB.y+of.y*iC.x-.015,of.y)+vec3(inc.x,sub,inc.y)*hh+vec3(dr.y,0.,-dr.x)*position.x*lg*step(.001,viv);vTt=tt;vCo=vec3(iC.y,iC.z,iC.w);`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vCo;varying float vTt;uniform float uMolha;').replace('#include <map_fragment>', 'diffuseColor.rgb=vCo*mix(.30,1.28,smoothstep(-.05,.95,vTt))*mix(1.,.80,uMolha);').replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.70,.38,uMolha);')
        .replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;float faceDirection=1.;')
        .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>\n#if NUM_DIR_LIGHTS>0\n{float tr=pow(max(dot(normalize(vViewPosition),-directionalLights[0].direction),0.),4.)*1.1+.10;reflectedLight.directDiffuse+=diffuseColor.rgb*directLight.color*tr*vec3(1.,1.02,.42)*.30*vTt;reflectedLight.directSpecular*=.35*vTt;reflectedLight.indirectDiffuse*=mix(.35,1.,vTt);reflectedLight.indirectSpecular*=vTt*.6;}\n#endif`);
    }; m.customProgramCacheKey = () => 'capim'; return m;
  }
  /* malha de um ladrilho: 12 floats por tufo (x,y,z,giro | altura,inclX,vigor,posto | inclZ,r,g,b), em ordem aleatória para poder rarear de longe */
  gerar(a, b) {
    const X0 = a * TS, Z0 = b * TS; if (X0 < 8 || Z0 < 8 || X0 > M.L - 16 || Z0 > M.L - 16) return null; const st = TS / (GR - 1), Y = this._y ||= new Float32Array(GR * GR), D = this._d ||= new Float32Array(GR * GR), e = {}, bi0 = cam(M.bio, X0 + 3, Z0 + 3), nv = G.uNeve.value > 1; let alg = false;
    for (let i = 0; i < GR; i++) for (let j = 0; j < GR; j++) { const x = X0 + j * st, z = Z0 + i * st; Y[i * GR + j] = altura(x, z, e); let u = 9; if (e.c) { const w = e.c.w[e.p | 0], s = e.c.s[e.p | 0]; u = s > 10 && s < 15 && s !== 13 ? Math.abs(e.d) / (w + .4) : e.c.pista ? Math.abs(e.d) / w * 1.0 : Math.abs(e.d) / (w + .2); } D[i * GR + j] = u; if (u > .5) alg = true; } if (!alg) return null;
    const o = this.livres.pop() || new Float32Array(this.mx * 12), r = rn(a * 7919 + b * 104729 + 13); let n = 0; const y0 = Y[GR * (GR >> 1) + (GR >> 1)];
    for (let k = 0; k < this.mx; k++) {
      const fx = r() * (GR - 1), fz = r() * (GR - 1), u = r(), v = r(), g = r(), q = r(), j = Math.min(GR - 2, fx | 0), i = Math.min(GR - 2, fz | 0), p = fx - j, s = fz - i, c = i * GR + j; const x = X0 + fx * st, z = Z0 + fz * st; let bi = cam(M.bio, x + (q - .5) * 7, z + (g - .5) * 7); if (bi === 5 && nv) bi = 3; const B = BI[bi]; if (!B[0]) continue;
      const d = (D[c] * (1 - p) + D[c + 1] * p) * (1 - s) + (D[c + GR] * (1 - p) + D[c + GR + 1] * p) * s; if (d < .56 + .42 * v) continue; const bor = Math.min(1, Math.max(0, (d - .60) / .8)); // rente e pisado na beira da trilha, alto lá fora
      const m1 = ruido(x * .13 + 31, z * .13), m2 = ruido(x * .47, z * .47 + 17), ma = m1 * .65 + m2 * .5; const den = cam(M.dens, x, z) / 255, cob = B[0] * (bi === 1 || bi === 6 ? 1 : 1 - den * .45); if (u > cob * Math.min(1, .48 + ma * 1.1)) continue;
      const y = (Y[c] * (1 - p) + Y[c + 1] * p) * (1 - s) + (Y[c + GR] * (1 - p) + Y[c + GR + 1] * p) * s, gx = (Y[c + 1] - Y[c]) / st, gz = (Y[c + GR] - Y[c]) / st, sl = Math.hypot(gx, gz); if (sl > .85 + v * .35) continue; if (y < agua(x, z) + .22) continue; if (this.proibido?.(x, z)) continue;
      const h = B[1] * (.45 + ma * .85) * (.6 + g * .75) * (.42 + .58 * bor), sc = Math.min(1, Math.max(0, B[4] * 1.1 + (m1 - .5) * 1.1 + (q - .5) * .55)), lz = .72 + .56 * v, l = n * 12; o[l] = x - X0; o[l + 1] = y - y0; o[l + 2] = z - Z0; o[l + 3] = q * 6.283; o[l + 4] = h; o[l + 5] = gx; o[l + 6] = g; o[l + 7] = k / this.mx; o[l + 8] = gz; for (let w = 0; w < 3; w++) o[l + 9 + w] = (B[2][w] * (1 - sc) + B[3][w] * sc) * lz; n++;
    }
    if (n < 4) { this.livres.push(o); return null; } const f = new T.InstancedBufferGeometry(); f.setAttribute('position', this.base.p); f.setAttribute('aB', this.base.b); f.setAttribute('normal', this.base.n); f.setIndex(this.base.i); const ib = new T.InstancedInterleavedBuffer(o.slice(0, n * 12), 12); this.livres.push(o); f.setAttribute('iA', new T.InterleavedBufferAttribute(ib, 4, 0)); f.setAttribute('iB', new T.InterleavedBufferAttribute(ib, 4, 4)); f.setAttribute('iC', new T.InterleavedBufferAttribute(ib, 4, 8)); f.instanceCount = n; f.boundingSphere = new T.Sphere(new T.Vector3(3, 0, 3), 6); const me = new T.Mesh(f, this.mat); me.receiveShadow = true; me.position.set(X0, y0, Z0); me.updateMatrix(); me.updateMatrixWorld(true); me.matrixAutoUpdate = false; me.userData = { n, p: ib }; return me;
  }
  limpar() { for (const m of this.t.values()) if (m) { this.remove(m); m.geometry.dispose(); } this.t.clear(); }
  /* c: câmera. orc: ms por quadro */
  atualizar(c, orc = 1.6) {
    const R = this.R, a0 = Math.floor((c.x - R) / TS), a1 = Math.floor((c.x + R) / TS), b0 = Math.floor((c.z - R) / TS), b1 = Math.floor((c.z + R) / TS), F = []; this.uR.value = R;
    for (const [k, m] of this.t) { const [a, b] = k.split(',').map(Number); if (Math.hypot((a + .5) * TS - c.x, (b + .5) * TS - c.z) > R + 12) { if (m) { this.remove(m); m.geometry.dispose(); } this.t.delete(k); } }
    for (let b = b0; b <= b1; b++) for (let a = a0; a <= a1; a++) { const d = Math.hypot((a + .5) * TS - c.x, (b + .5) * TS - c.z); if (d > R + 4.3) continue; const k = a + ',' + b; if (!this.t.has(k)) { F.push([d, a, b, k]); continue; } const m = this.t.get(k); if (m) { const p = Math.max(0, d - 4.3); m.geometry.instanceCount = Math.max(1, Math.ceil(m.userData.n * Math.min(1, R / (R + p * 2.2) * 1.35 + .02))); } } // rareia com a distância; o shader encolhe quem está para sumir
    F.sort((x, y) => x[0] - y[0]); const t0 = performance.now(); for (const [, a, b, k] of F) { const m = this.gerar(a, b); this.t.set(k, m); if (m) this.add(m); if (performance.now() - t0 > orc) break; } return !F.length;
  }
}
