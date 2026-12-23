// Carregadores de dados binários + materiais comuns (lama, metal por vértice)
import * as T from './lib/three.js';
const TY = { f4: Float32Array, i2: Int16Array, u2: Uint16Array, u1: Uint8Array, i1: Int8Array };
const cacheBin = {};
export const base = new URL('../assets/', import.meta.url).href;
export function pacote(nome) {
  return cacheBin[nome] ||= Promise.all([fetch(base + nome + '.json').then(r => r.json()), fetch(base + nome + '.bin').then(r => r.arrayBuffer())]).then(([j, b]) => {
    const get = k => { const a = j.a[k]; if (!a) throw new Error('sem ' + k); return new TY[a[2]](b, a[0], a[1]); };
    return { j, get, has: k => !!j.a[k] };
  });
}
const tl = new T.TextureLoader(); const texs = {};
export function tex(n, o = {}) {
  const k = n + JSON.stringify(o); if (texs[k]) return texs[k];
  const t = texs[k] = tl.load(base + n, x => { if (o.vazio) x.dispose(); o.cb?.(x); }); if (o.vazio) { const c = document.createElement('canvas'); c.width = c.height = 1; const g = c.getContext('2d'); g.fillStyle = o.vazio; g.fillRect(0, 0, 1, 1); t.image = c; t.needsUpdate = true; /* cor lisa enquanto a foto não chega */ } t.colorSpace = o.linear ? T.NoColorSpace : T.SRGBColorSpace; t.wrapS = t.wrapT = o.rep ? T.RepeatWrapping : T.ClampToEdgeWrapping; t.anisotropy = o.an || 4; if (o.flip === false) t.flipY = false; return t;
}
export const RUIDO = /* glsl */`
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
`;
// uniforme global de lama por ciclista: {lama:0..1, molhado:0..1, cor}
export function novaSujeira() { return { uLama: { value: 0 }, uMolha: { value: 0 }, uCorLama: { value: new T.Color(.125, .082, .050) }, uVen: { value: 0 }, uTv: { value: 0 } }; }
/* injeta lama: quanto mais baixo/atrás, mais suja; textura por ruído 3D em espaço de repouso */
export function sujar(sh, suj, peso = '1.', extraV = '', coordV = 'position') {
  Object.assign(sh.uniforms, suj);
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRep;' + extraV.split('@@')[0]).replace('#include <begin_vertex>', `#include <begin_vertex>\nvRep=${coordV};` + (extraV.split('@@')[1] || ''));
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vRep;uniform float uLama,uMolha;uniform vec3 uCorLama;float gLama;' + RUIDO)
    .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
      {float n=vn3(vRep*38.)*.5+vn3(vRep*95.)*.32+vn3(vRep*11.)*.4;float p=${peso};gLama=smoothstep(1.02-uLama*p*.95,1.14-uLama*p*.8,n+.12*uLama*p);
      diffuseColor.rgb*=1.-.28*uMolha;roughnessFactor=mix(roughnessFactor,roughnessFactor*.42,uMolha*.7);
      vec3 cl=uCorLama*(.75+.6*vn3(vRep*60.));diffuseColor.rgb=mix(diffuseColor.rgb,cl,gLama*.94);roughnessFactor=mix(roughnessFactor,mix(.92,.32,uMolha),gLama);}`);
}
export function geo(p, nome, q) {
  const g = new T.BufferGeometry(), a = p.get(nome + '.pos'), f = new Float32Array(a.length); for (let i = 0; i < a.length; i++) f[i] = a[i] / q;
  g.setAttribute('position', new T.BufferAttribute(f, 3)); g.setAttribute('normal', new T.BufferAttribute(p.get(nome + '.nor'), 3, true)); g.setIndex(new T.BufferAttribute(p.get(nome + '.idx'), 1)); g.userData.mat = p.get(nome + '.mat'); return g;
}
/* paleta: [[cor, metal, rug]...] indexada pelo material do vértice */
export function pintar(g, pal) {
  const m = g.userData.mat, n = m.length; let c = g.attributes.color, r = g.attributes.mr;
  if (!c) { g.setAttribute('color', c = new T.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('mr', r = new T.BufferAttribute(new Float32Array(n * 2), 2)); }
  const P = pal.map(([k, a, b]) => { const q = new T.Color(k); return [q.r, q.g, q.b, a, b]; });
  for (let i = 0; i < n; i++) { const q = P[m[i]] || P[0]; c.setXYZ(i, q[0], q[1], q[2]); r.setXY(i, q[3], q[4]); }
  c.needsUpdate = r.needsUpdate = true; return g;
}
export function matPecas(suj, peso = 'clamp(1.25-vRep.y*.95,.25,1.2)', env = 1, arte = null) {
  const m = new T.MeshPhysicalMaterial({ vertexColors: true, metalness: 1, roughness: 1, envMapIntensity: env, clearcoat: .6, clearcoatRoughness: .18 });
  m.onBeforeCompile = sh => {
    sujar(sh, suj, peso, 'attribute vec2 mr;varying vec2 vMR;@@vMR=mr;');
    if (arte) Object.assign(sh.uniforms, arte.u); sh.fragmentShader = sh.fragmentShader.replace('varying vec3 vRep;', 'varying vec3 vRep;varying vec2 vMR;' + (arte ? arte.decl : '')).replace('#include <roughnessmap_fragment>', (arte ? arte.cor : '') + 'float roughnessFactor=vMR.y;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=vMR.x*(1.-gLama);').replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\n#ifdef USE_CLEARCOAT\nmaterial.clearcoat*=(1.-gLama)*step(vMR.y,.4);\n#endif');
  }; m.customProgramCacheKey = () => 'pecas' + peso + (arte ? 'arte' : ''); return m;
}
