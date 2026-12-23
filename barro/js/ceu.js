// Céu (fotos HDRI CC0), sol, perspectiva aérea, sombra das montanhas, água e chuva
import * as T from './lib/three.js';
import { tex, base } from './modelo.js';
import { M } from './mundo.js';
import { G } from './terreno.js';
/* dados compartilhados por TODOS os materiais: cor do horizonte por azimute, neblina, sombra longa.
   (Float32Array e texturas com clone próprio são passados por referência quando o three copia os uniformes) */
const unica = t => { t.clone = () => t; return t; };
const SN = 1024, dSom = new Uint8Array(SN * SN * 4).fill(255), tSom = unica(new T.DataTexture(dSom, SN, SN)); tSom.minFilter = tSom.magFilter = T.LinearFilter; tSom.needsUpdate = true;
export const FOG = {
  uSolD: { value: new Float32Array([0, 1, 0]) }, uSolC: { value: new Float32Array([1, 1, 1]) }, uHor: { value: new Float32Array(48) },
  uFog: { value: new Float32Array([1e-4, 60, .02, 0]) }, uFogE: { value: new Float32Array([1, 1, 1]) }, uSom: { value: tSom }, uSomL: { value: new Float32Array([4096, 60]) }
};
const NEB = /* glsl */`
uniform vec3 uSolD,uSolC,uFogE,uHor[16];uniform vec4 uFog;
vec3 corHor(vec3 r){float u=(atan(r.z,r.x)/6.2831853+.5)*16.-.5;float i=floor(u),f=u-i;f=f*f*(3.-2.*f);return mix(uHor[int(mod(i,16.))],uHor[int(mod(i+1.,16.))],f);}
vec3 corNeb(vec3 r){float c=max(dot(r,uSolD),0.);return corHor(r)+uSolC*(pow(c,5.)*.016+pow(c,32.)*.055);}
vec3 passaNeb(vec3 v){float d=length(v),b=uFog.z,t=b*v.y;float h=exp(-b*max(cameraPosition.y-uFog.y,0.))*(abs(t)>1e-3?(1.-exp(-t))/t:1.);return exp(-d*(uFog.x*uFogE+vec3(uFog.w*min(h,3.))));}
`;
{
  const C = T.ShaderChunk; C.fog_pars_vertex = '#ifdef USE_FOG\nvarying vec3 vFogW;\n#endif'; C.fog_vertex = '#ifdef USE_FOG\nvFogW=(vec4(mvPosition.xyz,0.)*viewMatrix).xyz;\n#endif';
  C.fog_pars_fragment = `#ifdef USE_FOG
  uniform vec3 fogColor;varying vec3 vFogW;uniform float fogDensity;uniform sampler2D uSom;uniform vec2 uSomL;` + NEB + `
  /* rg: altura (16 bits) até onde o relevo faz sombra; b: copa entre o ponto e o sol; a: copa por cima */
  float solRel(vec3 p){vec2 s=texture2D(uSom,p.xz/uSomL.x).rg;return smoothstep(-6.,-.5,p.y-(s.r*65280.+s.g*255.)/65536.*uSomL.y);}
  vec2 copa(vec3 p){return texture2D(uSom,p.xz/uSomL.x).ba;}
  #endif`;
  C.fog_fragment = '#ifdef USE_FOG\n{vec3 r=normalize(vFogW);gl_FragColor.rgb=mix(corNeb(r),gl_FragColor.rgb,passaNeb(vFogW));}\n#endif';
  // sombra longa multiplica o sol em todos os materiais iluminados
  C.lights_fragment_begin = C.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', 'getDirectionalLightInfo( directionalLight, directLight );\n#ifdef USE_FOG\ndirectLight.color*=solRel(vFogW+cameraPosition);\n#endif');
  C.aomap_fragment = '#ifdef USE_FOG\n{float k=mix(1.,.34,copa(vFogW+cameraPosition).y);reflectedLight.indirectDiffuse*=k;reflectedLight.indirectSpecular*=k;}\n#endif\n' + C.aomap_fragment;
  for (const k in T.ShaderLib) if (T.ShaderLib[k].uniforms?.fogDensity) Object.assign(T.ShaderLib[k].uniforms, FOG);
}
const DEC = 'vec3 dec(vec3 t){return t/max(vec3(1.02)-t,vec3(.02))*1.02;}';
/* sI = sol; irr = quanto do sol da foto; fa = extinção por metro; fh = neblina baixa [densidade, queda com a altura]; el/cor sobrescrevem a foto */
export const CLIMAS = {
  claro: { ceu: 'claro', sI: 9.6, cor: '#fff3e2', fa: 1.15e-4, fe: [.62, .95, 1.5], fh: [2e-4, .012], ceuK: 1, molha: 0, chuva: 0, bloom: .16, ev: 1, frio: 0 },
  tarde: { ceu: 'tarde', el: 15, sI: 10.5, cor: '#ffd9a6', fa: 1.2e-4, fe: [.7, .95, 1.35], fh: [3.2e-4, .012], ceuK: 1, molha: 0, chuva: 0, bloom: .22, ev: 1, frio: 0 },
  por: { ceu: 'por', el: 9.5, sI: 7.2, cor: '#ffb070', fa: 1.25e-4, fe: [.8, .95, 1.25], fh: [4e-4, .012], ceuK: 1, molha: 0, chuva: 0, bloom: .28, ev: .95, frio: 0 },
  deserto: { ceu: 'deserto', el: 12, sI: 8.2, cor: '#ffbd82', fa: 1.5e-4, fe: [.75, .95, 1.3], fh: [3e-4, .010], ceuK: 1, molha: 0, chuva: 0, bloom: .22, ev: 1, frio: 0 },
  nublado: { ceu: 'nublado', sI: 1.5, cor: '#fff6ea', fa: 2.2e-4, fe: [.85, 1, 1.15], fh: [6e-4, .014], ceuK: .95, molha: .3, chuva: 0, bloom: .14, ev: .95, frio: .3 },
  chuva: { ceu: 'chuva', sI: .55, cor: '#e6eef8', fa: 6.5e-4, fe: [.94, 1, 1.06], fh: [1.3e-3, .012], ceuK: .9, molha: 1, chuva: 1, bloom: .2, ev: .86, frio: .6 },
  neblina: { ceu: 'neblina', el: 30, sI: 4.6, cor: '#fff0d6', fa: 6.5e-4, fe: [.93, 1, 1.08], fh: [3e-3, .022], ceuK: 1, molha: .45, chuva: 0, bloom: .3, ev: .95, frio: .1 }
};
let CEUS;
export class Ceu {
  constructor(cena, ren) {
    this.cena = cena; this.ren = ren; this.pm = new T.PMREMGenerator(ren);
    this.mat = new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, depthTest: false, fog: false, toneMapped: false, uniforms: { t: { value: null }, k: { value: 1 }, rot: { value: 0 }, nev: { value: 0 }, disco: { value: 1 }, ...FOG }, vertexShader: 'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(modelViewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',
      fragmentShader: `varying vec3 d;uniform sampler2D t;uniform float k,rot,nev,disco;${NEB}${DEC}void main(){vec3 r=normalize(d);float u=atan(r.z,r.x)/6.2831853+.5+rot;float el=asin(clamp(r.y,-1.,1.))/1.5707963;float v=clamp((el*.5+.0150)/.515,.004,.996);vec2 uv=vec2(fract(u),v);vec2 dx=dFdx(uv),dy=dFdy(uv);if(abs(dx.x)>.5)dx.x=0.;if(abs(dy.x)>.5)dy.x=0.;
      vec3 c=dec(textureGrad(t,uv,dx,dy).rgb)*k;float s=max(dot(r,uSolD),0.);c+=disco*uSolC*(smoothstep(.99994,.99998,s)*160.+pow(s,1400.)*1.1+pow(s,90.)*.035);float ho=smoothstep(.13,-.01,r.y);c=mix(c,corNeb(r),max(nev*smoothstep(.75,.0,r.y),ho*ho));gl_FragColor=vec4(c,1.);}` });
    this.dome = new T.Mesh(new T.SphereGeometry(1, 48, 24), this.mat); this.dome.frustumCulled = false; this.dome.renderOrder = -100; cena.add(this.dome); cena.fog = new T.FogExp2('#aabbcc', .001);
    const s = this.sol = new T.DirectionalLight('#fff', 4); s.castShadow = true; s.shadow.mapSize.set(2048, 2048); s.shadow.bias = -.0004; s.shadow.normalBias = .035; this.raio(38); s.shadow.radius = 2.2; cena.add(s, s.target); this.dir = new T.Vector3(0, 1, 0); this.chuva(); this.aguas();
  }
  raio(r) { this.R = r; const c = this.sol.shadow.camera; c.left = c.bottom = -r; c.right = c.top = r; c.near = 1; c.far = 420; c.updateProjectionMatrix(); }
  /* az: azimute do sol no mundo (rad); y0: altura do fundo do vale, onde a neblina se deita */
  async clima(nome, az = -2.2, y0 = 60) {
    CEUS ||= await fetch(base + 'ceus.json').then(r => r.json()); const c = CLIMAS[nome], S = CEUS[c.ceu]; this.nome = nome; this.c = c;
    const t = await new Promise(r => { const q = tex(`ceu_${c.ceu}.webp`, { cb: () => r(q) }); if (q.image?.complete) r(q); }); t.wrapS = T.RepeatWrapping; t.generateMipmaps = true; t.anisotropy = 8; const el = (c.el || S.el) * Math.PI / 180, U = this.mat.uniforms;
    this.dir.set(Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az)); const rot = S.u - (az / 6.2831853 + .5); U.t.value = t; U.k.value = c.ceuK; U.rot.value = rot; U.nev.value = { neblina: .75, chuva: .35 }[nome] || 0; U.disco.value = c.sI > 4 ? 1 : 0;
    const cor = new T.Color(c.cor); FOG.uSolD.value.set(this.dir.toArray()); FOG.uSolC.value.set([cor.r * c.sI, cor.g * c.sI, cor.b * c.sI]);
    for (let i = 0; i < 16; i++) { const u = (((i + .5) / 16 + rot) % 1 + 1) % 1 * 16 - .5, a = Math.floor(u), f = u - a, p = S.hor[(a + 16) % 16], q = S.hor[(a + 17) % 16]; for (let k = 0; k < 3; k++) FOG.uHor.value[i * 3 + k] = (p[k] * (1 - f) + q[k] * f) * c.ceuK * .92; }
    FOG.uFog.value.set([c.fa, y0, c.fh[1], c.fh[0]]); FOG.uFogE.value.set(c.fe); this.sol.color.copy(cor); this.sol.intensity = c.sI; this.sol.shadow.intensity = c.sI > 4 ? 1 : .8; G.uMolha.value = c.molha; G.uChuva.value = c.chuva; this.pt.visible = c.chuva > 0; this.uCh.luz.value = c.ceuK;
    this.sombraLonga(el, az);
    // ambiente: céu + chão iluminado
    const s = new T.Scene(), d = this.dome.clone(); s.add(d); U.disco.value = 0; const kc = .17 * (c.sI * Math.sin(el) + 3) / Math.PI, ch = new T.Mesh(new T.CircleGeometry(40, 24), new T.MeshBasicMaterial({ color: new T.Color(1.05 * kc, .98 * kc, .78 * kc), side: T.DoubleSide, fog: false, toneMapped: false })); ch.rotation.x = -Math.PI / 2; ch.position.y = -2; s.add(ch); this.env?.dispose(); const rt = this.pm.fromScene(s, .015, .1, 100); this.env = rt; this.cena.environment = rt.texture; this.cena.environmentIntensity = c.sI > 4 ? .62 : .95; U.disco.value = c.sI > 4 ? 1 : 0;
  }
  /* varre o mapa na direção do sol: altura até onde a montanha faz sombra + luz que atravessa a copa da mata */
  sombraLonga(el, az) {
    const N = M.N, H = M.H, tg = Math.tan(el) * M.CEL, dx = Math.cos(az), dz = Math.sin(az), m = Math.max(Math.abs(dx), Math.abs(dz)), px = dx / m, pz = dz / m, passo = tg / m, S = new Float32Array(N * N), K = new Float32Array(N * N), eixoX = Math.abs(dx) >= Math.abs(dz), alt = 15, esc = 1000; const queda = Math.min(1, passo / alt), D = M.dens;
    for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { // a: ao longo do eixo principal, começando do lado do sol
      const j = eixoX ? (px > 0 ? N - 1 - a : a) : b, i = eixoX ? b : (pz > 0 ? N - 1 - a : a), k = i * N + j, u = j + px, v = i + pz; let s = -100, c = 0; if (u >= 0 && v >= 0 && u <= N - 1 && v <= N - 1) { let A, B, f; if (eixoX) { const i0 = Math.floor(v); f = v - i0; A = i0 * N + u; B = Math.min(N - 1, i0 + 1) * N + u; } else { const j0 = Math.floor(u); f = u - j0; A = v * N + j0; B = v * N + Math.min(N - 1, j0 + 1); } s = Math.max(H[A] * (1 - f) + H[B] * f, S[A] * (1 - f) + S[B] * f) - passo; c = K[A] * (1 - f) + K[B] * f; } S[k] = s; K[k] = c * (1 - queda) + D[k] / 255 * queda; }
    for (let k = 0; k < N * N; k++) { const q = Math.max(0, Math.min(65535, S[k] / esc * 65536)) | 0; dSom[k * 4] = q >> 8; dSom[k * 4 + 1] = q & 255; dSom[k * 4 + 2] = K[k] * 255; dSom[k * 4 + 3] = D[k]; } tSom.needsUpdate = true; FOG.uSomL.value.set([M.L, esc]);
  }
  aguas() {
    this.ag = []; const faz = (sx, sz, x, y, z) => { const m = new T.ShaderMaterial({ transparent: true, uniforms: { uS: { value: M.tS }, uRu: { value: M.tR }, uL: { value: M.L }, uT: G.uTempo, tC: this.mat.uniforms.t, rot: this.mat.uniforms.rot, kC: this.mat.uniforms.k, ...FOG }, vertexShader: 'varying vec3 w;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',
      fragmentShader: `varying vec3 w;uniform sampler2D uS,uRu,tC;uniform float uL,uT,rot,kC;${NEB}${DEC}
      vec2 onda(vec2 P,float e,vec2 v,float d){float px=d*.0016*e*256.;return (textureLod(uRu,P*e+uT*v,max(0.,log2(max(px,1e-3)))).rg-.5)*2.;}
      void main(){vec2 P=w.xz;vec3 V=w-cameraPosition;float d=length(V);V/=d;float ras=max(.06,-V.y);float dd=d/ras*.35;
      vec2 a=mat2(.8,.6,-.6,.8)*P,b=mat2(.31,-.95,.95,.31)*P;vec2 n=onda(P,.0071,vec2(.0021,.0013),dd)*.55+onda(a,.023,vec2(-.004,.0052),dd)*.6+onda(b,.071,vec2(.011,.007),dd)*.42+onda(a,.23,vec2(-.02,.031),dd)*.26;
      n*=mix(1.,.16,smoothstep(120.,1100.,d));n+=(texture2D(uRu,P*.0009+uT*.0006).rg-.5)*.22+(texture2D(uRu,mat2(.6,.8,-.8,.6)*P*.0031).ba-.5)*.16;vec3 N=normalize(vec3(n.x*.30,1.,n.y*.30));vec2 q=P/uL;bool den=q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.;float pr=den?texture2D(uS,q).a*12.:12.;float vN=max(dot(-V,N),.02);float rg=.05+.22*smoothstep(20.,900.,d);float F=.02+.98*pow(1.-vN,5./(1.+2.2*rg));
      vec3 r=reflect(V,N);r.y=abs(r.y)+rg*.35;r=normalize(r);float el=asin(clamp(r.y,0.,1.))/1.5707963;vec3 ce=dec(textureLod(tC,vec2(fract(atan(r.z,r.x)/6.2831853+.5+rot),clamp((el*.5+.015)/.515,.01,.99)),2.5+rg*10.).rgb)*kC;
      vec3 fu=mix(vec3(.030,.105,.085),vec3(.004,.020,.030),smoothstep(0.,8.,pr));vec3 c=mix(fu*(1.2+uSolC*max(uSolD.y,0.)*.35),ce,clamp(F,0.,1.));
      float e=mix(900.,60.,smoothstep(0.,1200.,d));c+=uSolC*pow(max(dot(normalize(uSolD-V),N),0.),e)*(e+8.)*.0060*(.2+F);
      float es=smoothstep(.65,.0,pr+(texture2D(uRu,P*.06+uT*.01).r-.5)*1.1)*smoothstep(.30,.62,texture2D(uRu,P*.21-uT*.02).g*.6+texture2D(uRu,P*.63+uT*.016).b*.5);c=mix(c,vec3(.75)*(corHor(vec3(1.,0.,0.))*.5+uSolC*max(uSolD.y,0.)*.22),es*.8);
      c=mix(corNeb(V),c,passaNeb(w-cameraPosition));gl_FragColor=vec4(c,clamp(smoothstep(.0,.8,pr)*.62+.36*smoothstep(.0,2.6,pr)+es*.3,0.,1.));}` }); const p = new T.Mesh(new T.PlaneGeometry(sx, sz), m); p.rotation.x = -Math.PI / 2; p.position.set(x, y, z); p.renderOrder = 5; this.cena.add(p); this.ag.push(p); };
    const l = M.J.lago; faz(14000, 8000, 2048, 0, 7300); faz(1120, 700, l[0], l[3], l[1]);
  }
  /* riscos finos em quadriláteros voltados para a câmera, alongados pela velocidade relativa */
  chuva() {
    const n = 4200, g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array([-1, 0, 0, 1, 0, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); const s = new Float32Array(n * 4); for (let i = 0; i < n * 4; i++) s[i] = Math.random(); g.setAttribute('s', new T.InstancedBufferAttribute(s, 4)); g.instanceCount = n;
    this.uCh = { t: G.uTempo, c: { value: new T.Vector3() }, v: { value: new T.Vector3() }, luz: { value: 1 } };
    this.pt = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, side: T.DoubleSide, uniforms: this.uCh, vertexShader: 'attribute vec4 s;uniform float t;uniform vec3 c,v;varying float a;varying vec2 q;void main(){vec3 B=mix(vec3(9.,8.,9.),vec3(38.,22.,38.),step(.35,s.w));vec3 vv=vec3(2.6,-11.-4.*s.w,.7);vec3 p=s.xyz*B+vv*t;vec3 o=mod(p-c,B)-B*vec3(.5,.42,.5);vec3 vr=vv-v;vec3 tp=o+c;vec3 ax=vr*.020;vec3 lado=normalize(cross(vr,o));float d=length(o);float lg=max(.0011,d*.00055);vec3 w=tp+ax*position.y+lado*position.x*lg;q=vec2(position.x,position.y);a=min(1.,.0011/max(.00055*d,1e-4)*1.6)*smoothstep(.25,1.1,d)*(1.-smoothstep(12.,19.,d))*(.10+.16*s.w);gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}', fragmentShader: 'varying float a;varying vec2 q;uniform float luz;void main(){float e=max(0.,1.-q.x*q.x)*smoothstep(0.,.25,q.y)*smoothstep(1.,.6,q.y);gl_FragColor=vec4(vec3(1.35,1.42,1.5)*luz,clamp(a*e,0.,1.));}' })); this.pt.frustumCulled = false; this.pt.visible = false; this.pt.renderOrder = 20; this.cena.add(this.pt);
  }
  seguir(alvo, camera, vel) { this.dome.position.copy(camera.position); const s = this.sol, r = this.R, tx = 2 * r / s.shadow.mapSize.x; // encaixa no texel
    const f = this._f ||= new T.Object3D(); f.position.set(0, 0, 0); f.lookAt(this.dir); const X = new T.Vector3(1, 0, 0).applyQuaternion(f.quaternion), Y = new T.Vector3(0, 1, 0).applyQuaternion(f.quaternion), a = Math.round(alvo.dot(X) / tx) * tx, b = Math.round(alvo.dot(Y) / tx) * tx, c = alvo.dot(this.dir); s.target.position.copy(X.multiplyScalar(a)).add(Y.multiplyScalar(b)).addScaledVector(this.dir, c); s.position.copy(s.target.position).addScaledVector(this.dir, 200); s.target.updateMatrixWorld(); this.uCh.c.value.copy(camera.position); if (vel) this.uCh.v.value.copy(vel); }
}
