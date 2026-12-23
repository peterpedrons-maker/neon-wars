// Ciclista: corpo MakeHuman (CC0) com morphs, cabelo, roupa de MTB, IK completo sobre a bike
import * as T from './lib/three.js';
import { pacote, geo, pintar, matPecas, novaSujeira, sujar, tex } from './modelo.js';
const V = T.Vector3, Q = T.Quaternion;
export const OPC = {
  genero: ['m', 'f'], etnia: ['cauc', 'afri', 'asia'],
  tons: ['#fff1e6', '#f3d3bb', '#e0b190', '#c98f68', '#a56b45', '#7d4c2f', '#573423', '#3b241a'],
  cabelo: ['nenhum', 'short04', 'short02', 'short01', 'short03', 'afro01', 'bob02', 'bob01', 'ponytail01', 'braid01', 'long01'],
  nomesCabelo: ['Careca', 'Militar', 'Curto', 'Topete', 'Franja', 'Black power', 'Chanel', 'Repicado', 'Rabo de cavalo', 'Trança', 'Longo'],
  corCabelo: ['#0f0c0a', '#2b1a11', '#4e2f1b', '#7a4a26', '#a8743c', '#d2a765', '#e6cf9f', '#8d2f17', '#6b6b6e', '#d9dadb', '#2358a8', '#b23a7a'],
  sobr: ['001', '006', '008', '009', '012'], olhos: ['Castanho', 'Azul', 'Verde', 'Cinza'],
  barba: ['Nenhuma', 'Por fazer', 'Cavanhaque', 'Bigode', 'Cheia'],
  morphs: ['quadrado', 'redondo', 'fino', 'queixo', 'narizG', 'narizP', 'aquilino', 'boca', 'olhos', 'macas', 'idade'],
  estampa: ['Lisa', 'Faixa', 'Diagonal', 'Montanha', 'Listras', 'Bicolor'], capacete: ['integral', 'aberto']
};
export const PADRAO = { nome: 'Novato', pais: 'BR', num: 27, genero: 'm', etnia: 'cauc', tom: 1, cabelo: 2, corCabelo: 1, sobr: 0, olhos: 0, barba: 0, morph: {}, camisa: { estampa: 3, a: '#17313a', b: '#f0480f', c: '#eceee8', manga: 1 }, calca: { a: '#1b1f22', b: '#f0480f', comp: .62 }, luva: '#f0480f', tenis: '#30363a', capacete: { a: '#eceee8', b: '#f0480f' }, lente: 0 };
const EX = 'attribute vec2 t2;varying vec2 vT;@@vT=t2;';
// camisa larga: o vento da descida bate por trás do corpo e nas mangas
const EXC = `attribute vec2 t2;varying vec2 vT;uniform float uVen,uTv;@@vT=t2;{float mg=smoothstep(.10,.45,t2.x)*(1.-smoothstep(.86,1.,t2.x)),co=(1.-smoothstep(.0,.05,t2.x))*smoothstep(-.02,-.10,position.z)*smoothstep(1.52,1.30,position.y);float so=max(mg,co*.9);
  float o1=sin(uTv*23.+position.y*17.+abs(position.x)*21.),o2=sin(uTv*37.+position.x*39.+position.y*11.),o3=sin(uTv*13.-position.y*9.);transformed+=normal*so*(uVen*(.0035+.0060*o1+.0045*o2+.0035*o3)+.0025);transformed.y-=mg*uVen*.010*(1.+.4*o3);}`;
export class Ciclista extends T.Group {
  constructor(ph, pm, cfg, suj = novaSujeira(), simples = false) {
    super(); this.ph = ph; this.pm = pm; this.suj = suj; this.simples = simples; this.J = ph.j.bones; this.ossos = this.J.map(n => { const b = new T.Bone(); b.name = n; return b; }); this.ossos.forEach(b => { this.add(b); b.matrixAutoUpdate = true; });
    this.malhas = {}; this.cap = 'integral'; this.usaCap = true; this.montar(cfg);
  }
  b(n) { return this.ossos[this.J.indexOf(n)]; }
  montar(cfg) {
    this.cfg = cfg = { ...PADRAO, ...cfg, camisa: { ...PADRAO.camisa, ...cfg?.camisa }, calca: { ...PADRAO.calca, ...cfg?.calca }, capacete: { ...PADRAO.capacete, ...cfg?.capacete } };
    for (const k in this.malhas) { const m = this.malhas[k]; m.removeFromParent(); m.geometry.dispose(); m.material.dispose?.(); } this.malhas = {};
    const p = this.ph, s = cfg.genero, q = p.j.q, raw = p.get(s + '.pos'), P = this.P = new Float32Array(raw.length); for (let i = 0; i < P.length; i++) P[i] = raw[i] / q;
    const mo = { ...cfg.morph }; if (cfg.etnia === 'afri') mo.afro = 1; if (cfg.etnia === 'asia') mo.asia = 1;
    for (const k in mo) { const w = mo[k]; if (!w || !p.has(`morph.${k}.${s}.i`)) continue; const I = p.get(`morph.${k}.${s}.i`), D = p.get(`morph.${k}.${s}.d`), f = w / q / 4; for (let i = 0; i < I.length; i++) { const v = I[i] * 3; P[v] += D[i * 3] * f; P[v + 1] += D[i * 3 + 1] * f; P[v + 2] += D[i * 3 + 2] * f; } }
    const jt = p.get(s + '.joints'); this.rest = this.J.map((_, i) => new V(jt[i * 3], jt[i * 3 + 1], jt[i * 3 + 2])); const gp = p.get(s + '.grip'), g3 = i => new V(gp[i * 3], gp[i * 3 + 1], gp[i * 3 + 2]); this.pega = { L: { c: g3(0), ax: g3(1).normalize(), al: g3(2).normalize() }, R: { c: g3(3), ax: g3(4).normalize(), al: g3(5).normalize() } };
    const inv = this.rest.map(r => new T.Matrix4().makeTranslation(-r.x, -r.y, -r.z)); this.esq = new T.Skeleton(this.ossos, inv); this.ossos.forEach((b, i) => { b.position.copy(this.rest[i]); b.quaternion.identity(); });
    this.bases(); this.vestir();
  }
  skinned(nome, g, mat, sombra = true) { const m = new T.SkinnedMesh(g, mat); m.frustumCulled = false; m.castShadow = sombra; m.receiveShadow = !this.simples; this.add(m); m.bind(this.esq, new T.Matrix4()); this.malhas[nome] = m; return m; }
  refGeo(nome) { const p = this.ph, r = p.get(nome + '.ref'), g = new T.BufferGeometry(), f = new Float32Array(r.length * 3); for (let i = 0; i < r.length; i++) { const v = r[i] * 3; f[i * 3] = this.P[v]; f[i * 3 + 1] = this.P[v + 1]; f[i * 3 + 2] = this.P[v + 2]; } this.fim(g, nome, f); this.normaisPorRef(g, r); return g; }
  fim(g, nome, f) { const p = this.ph; g.setAttribute('position', new T.BufferAttribute(f, 3)); if (p.has(nome + '.uv')) g.setAttribute('uv', new T.BufferAttribute(p.get(nome + '.uv'), 2)); g.setIndex(new T.BufferAttribute(p.get(nome + '.idx'), 1)); if (p.has(nome + '.si')) { g.setAttribute('skinIndex', new T.BufferAttribute(p.get(nome + '.si'), 4)); g.setAttribute('skinWeight', new T.BufferAttribute(p.get(nome + '.sw'), 4, true)); } else { const n = f.length / 3, a = new Uint8Array(n * 4), b = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { a[i * 4] = 4; b[i * 4] = 255; } g.setAttribute('skinIndex', new T.BufferAttribute(a, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(b, 4, true)); } g.computeVertexNormals(); }
  normaisPorRef(g, r) { const N = g.attributes.normal, m = new Map(); for (let i = 0; i < r.length; i++) { let a = m.get(r[i]); if (!a) m.set(r[i], a = [0, 0, 0]); a[0] += N.getX(i); a[1] += N.getY(i); a[2] += N.getZ(i); } for (let i = 0; i < r.length; i++) { const a = m.get(r[i]), l = Math.hypot(...a) || 1; N.setXYZ(i, a[0] / l, a[1] / l, a[2] / l); } }
  peca(nome) { const p = this.ph, r = p.get(nome + '.r'), w = p.get(nome + '.w'), o = p.get(nome + '.o'), n = r.length / 3, f = new Float32Array(n * 3), P = this.P, g = new T.BufferGeometry(); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { let v = o[i * 3 + k]; for (let a = 0; a < 3; a++) v += P[r[i * 3 + a] * 3 + k] * w[i * 3 + a]; f[i * 3 + k] = v; } this.fim(g, nome, f); return g; }
  /* a pele que fica debaixo da roupa entra 1,4 cm: nunca fura a camisa quando o braço dobra */
  recolher() { const g = this.malhas.pele.geometry, p = g.attributes.position, n = g.attributes.normal, si = g.attributes.skinIndex, sw = g.attributes.skinWeight, R = this.rest, mc = !!this.cfg.camisa.manga, id = k => this.J.indexOf(k), pun = Math.abs(R[id('handL')].x), cot = Math.abs(R[id('foreL')].x), T1 = [id('hips'), id('spine'), id('chest'), id('clavL'), id('clavR'), id('armL'), id('armR')], F1 = [id('foreL'), id('foreR')]; for (let i = 0; i < p.count; i++) { let w = 0, f = 0; for (let k = 0; k < 4; k++) { const b = si.getComponent(i, k), q = sw.getComponent(i, k); if (T1.includes(b)) w += q; if (F1.includes(b)) f += q; } const ax = Math.abs(p.getX(i)); let d = Math.min(1, Math.max(0, (w - .55) * 3)); if (!mc && ax > cot * .8) d = 0; if (mc && f > .4) d = Math.min(1, Math.max(0, (pun - .035 - ax) / .03)); if (d > 0) p.setXYZ(i, p.getX(i) - n.getX(i) * .014 * d, p.getY(i) - n.getY(i) * .014 * d, p.getZ(i) - n.getZ(i) * .014 * d); } }
  uvAtlas(g, x, y, w, h) { const u = g.attributes.uv.clone(); for (let i = 0; i < u.count; i++) u.setXY(i, x + u.getX(i) * w, y + u.getY(i) * h); g.setAttribute('uv', u); }
  roupa(nome) { const p = this.ph, s = this.cfg.genero, a = p.get(`${nome}.${s}.pos`), f = new Float32Array(a.length), q = p.j.q; for (let i = 0; i < f.length; i++) f[i] = a[i] / q; const g = new T.BufferGeometry(); this.fim(g, nome, f); g.setAttribute('t2', new T.BufferAttribute(p.get(`${nome}.${s}.t`), 2)); return g; }
  vestir() {
    const c = this.cfg, suj = this.suj, sp = this.simples, dupla = T.DoubleSide;
    // pele
    const pele = new T.MeshPhysicalMaterial({ map: tex(`pele_${c.genero}_${c.etnia}.webp`, { vazio: { cauc: '#c99a80', asia: '#c79a78', afri: '#6b4a3a' }[c.etnia] }), roughness: .56, sheen: .35, sheenRoughness: .5, sheenColor: new T.Color('#ff9a7a').multiplyScalar(.35), envMapIntensity: .8 });
    const base = { cauc: 1, asia: 1, afri: 6 }[c.etnia], alvo = new T.Color(OPC.tons[c.tom]), ref = new T.Color(OPC.tons[base]); pele.color.setRGB(Math.min(2.2, alvo.r / ref.r), Math.min(2.2, alvo.g / ref.g), Math.min(2.2, alvo.b / ref.b));
    const hd = this.rest[4], bar = c.genero === 'm' ? c.barba : 0, uBar = { value: new T.Vector4(bar, hd.y, hd.z, 0) }, uCB = { value: new T.Color(OPC.corCabelo[c.corCabelo]).multiplyScalar(.6) }, rasp = { value: c.cabelo === 0 ? .25 : c.cabelo === 1 ? .7 : .92 };
    pele.onBeforeCompile = sh => { sujar(sh, suj, 'clamp(1.25-vRep.y*.62,.18,1.)'); Object.assign(sh.uniforms, { uBar, uCB, rasp }); sh.fragmentShader = sh.fragmentShader.replace('varying vec3 vRep;', 'varying vec3 vRep;uniform vec4 uBar;uniform vec3 uCB;uniform float rasp;').replace('#include <map_fragment>', `#include <map_fragment>
      {vec3 h=vRep-vec3(0.,uBar.y,uBar.z);float ax=abs(h.x);float fio=vn3(vRep*vec3(900.,420.,900.))*.6+vn3(vRep*1500.)*.4;float b=uBar.x,m=0.;
       float hy=h.y+.0265;float quei=smoothstep(.034,.006,(fio-.5)*.012+hy+.006-ax*.32)*smoothstep(-.012,.030,h.z)*smoothstep(-.074,-.050,hy);
       float bocaL=smoothstep(.030,.022,length(vec2(ax*.72,(hy+.008)*1.9)));
       float big=smoothstep(.0088,.0025,abs(hy-.0120-ax*-.16)+(fio-.5)*.005)*smoothstep(.033,.020,ax+(fio-.5)*.012)*smoothstep(.06,.08,h.z);
       if(b>.5&&b<1.5)m=max(quei*(1.-bocaL*.9),big)*.42;else if(b>1.5&&b<2.5)m=max(smoothstep(.030,.018,ax)*quei*(1.-bocaL),big)*.92;else if(b>2.5&&b<3.5)m=big;else if(b>3.5)m=max(quei*(1.-bocaL),big);
       m*=mix(.55,1.,fio);diffuseColor.rgb=mix(diffuseColor.rgb,uCB*(.55+fio*.7),clamp(m*(b<1.5?1.:1.15),0.,.96));
       float cr=rasp>.9?smoothstep(.095,.125,h.y+max(0.,-h.z)*.9-max(0.,h.z-.01)*.75):smoothstep(.075,.10,h.y+max(0.,-h.z)*.75-max(0.,h.z-.07)*1.2);diffuseColor.rgb=mix(diffuseColor.rgb,uCB*(.6+fio*.5),cr*rasp);}`); }; pele.customProgramCacheKey = () => 'pele';
    this.skinned('pele', this.refGeo('pele'), pele); this.recolher();
    // tecido
    const tecido = (cor, chave, extra, peso, rug = .82) => { const m = new T.MeshStandardMaterial({ color: cor, roughness: rug, side: dupla, envMapIntensity: .75 }); m.onBeforeCompile = sh => { sujar(sh, suj, peso, extra?.v || EX); sh.fragmentShader = sh.fragmentShader.replace('varying vec3 vRep;', 'varying vec3 vRep;varying vec2 vT;' + (extra?.decl || '')).replace('void main() {', `float dobra(vec3 p){p+=.030*vec3(vn3(p*11.),vn3(p*11.+7.),vn3(p*11.+13.));float s=sign(p.x);float a=vn3(vec3(p.x*9.,p.y*30.+s*p.x*22.,p.z*9.)),b=vn3(vec3(p.x*17.,p.y*52.-s*p.x*30.,p.z*17.)+5.);a=1.-abs(2.*a-1.);b=1.-abs(2.*b-1.);return a*a*.72+b*b*.28;}\nvoid main() {`).replace('#include <map_fragment>', '#include <map_fragment>\n' + (extra?.cor || '') + '{float l=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb=mix(vec3(l),diffuseColor.rgb,.84)*.78;}').replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n{float e=.0035;vec3 p0=vRep;float h0=dobra(p0);vec3 gr=vec3(dobra(p0+vec3(e,0,0))-h0,dobra(p0+vec3(0,e,0))-h0,dobra(p0+vec3(0,0,e))-h0)/e*.0095;normal=normalize(normal-(viewMatrix*vec4(gr,0.)).xyz);diffuseColor.rgb*=.60+.52*h0;float px=length(fwidth(vRep))*900.;normal=normalize(normal+(viewMatrix*vec4(sin(vRep.y*2400.+sin(vRep.x*1300.)*1.5),cos(vRep.x*2400.),sin(vRep.z*2400.),0.)).xyz*.09*(1.-smoothstep(.8,2.4,px)));}`); if (extra?.u) Object.assign(sh.uniforms, extra.u); }; m.customProgramCacheKey = () => chave; return m; };
    const est = this.estampa(), uE = { value: est }, uMg = { value: c.camisa.manga ? 1.2 : .40 }, cM = { value: new T.Color(c.camisa.b) }, cA = { value: new T.Color(c.camisa.a) };
    this.skinned('camisa', this.roupa('camisa'), tecido('#ffffff', 'camisa', { v: EXC, u: { uE, uMg, cM, cA, uCen: { value: new V((this.rest[6].x - this.rest[10].x), this.rest[2].y, this.rest[2].z) } }, decl: 'uniform sampler2D uE;uniform float uMg;uniform vec3 cM,cA,uCen;', cor: `if(vT.x>uMg)discard;{float fr=step(uCen.z+.0,vRep.z);vec2 uv=vec2(vRep.x*(fr>.5?1.:-1.)/.52+.5,(vRep.y-uCen.y+.42)/.76);uv.x=clamp(uv.x,.01,.99)*.5+(fr>.5?0.:.5);vec3 k=texture2D(uE,uv).rgb;float mg=smoothstep(.02,.06,vT.x);vec3 ms=mix(cA,cM,smoothstep(.012,.0,abs(fract(vT.x*3.2-.1)-.5)-.2));k=mix(k,mix(cA,cM,step(uMg-.035,vT.x)),mg);diffuseColor.rgb=k;}` }, 'clamp(1.35-vRep.y*.72,.25,.9)'));
    const uC = { value: c.calca.comp }, cb = { value: new T.Color(c.calca.b) };
    this.skinned('calca', this.roupa('calca'), tecido(c.calca.a, 'calca', { u: { uC, cb }, decl: 'uniform float uC;uniform vec3 cb;', cor: `if(vT.y>uC)discard;{float s=smoothstep(.055,.075,abs(vRep.x)-.05-vT.y*.08);diffuseColor.rgb=mix(diffuseColor.rgb,cb,step(uC-.014,vT.y)*.8);}` }, 'clamp(1.5-vRep.y*.9,.4,1.2)', .7));
    this.inflar(this.malhas.calca.geometry, -.002); this.inflar(this.malhas.camisa.geometry, .003); this.skinned('gola', this.gola(this.malhas.camisa.geometry), tecido(new T.Color(c.camisa.a).multiplyScalar(.72), 'gola', null, '.3', .9));
    if (c.calca.comp < .8) this.skinned('joelheira', this.roupa('joelheira'), tecido('#141618', 'joel', null, '1.05', .6)); this.skinned('meia', this.roupa('meia'), tecido(new T.Color(c.camisa.a).lerp(new T.Color(c.camisa.c), .12), 'meia', { cor: 'if(vT.y<.74||vRep.y<.105)discard;' }, '1.25'));
    const lv = new T.MeshStandardMaterial({ color: c.luva, roughness: .7 }); lv.onBeforeCompile = sh => { sujar(sh, suj, '.75', 'varying vec3 vNr;@@vNr=normal;'); sh.fragmentShader = sh.fragmentShader.replace('varying vec3 vRep;', 'varying vec3 vRep;varying vec3 vNr;').replace('#include <map_fragment>', '{vec3 n=normalize(vNr);float d=smoothstep(.25,.45,n.y),l=dot(diffuseColor.rgb,vec3(.3,.59,.11));vec3 k=mix(vec3(l),diffuseColor.rgb,.84)*.72;float ct=smoothstep(.35,.65,vn3(vRep*vec3(210.,60.,210.)));k*=.82+.25*ct;diffuseColor.rgb=mix(vec3(.018,.019,.021)*(.8+.5*vn3(vRep*420.)),k,d);}'); }; lv.customProgramCacheKey = () => 'luva'; this.skinned('luva', this.refGeo('luva'), lv); this.inflar(this.malhas.luva.geometry, .0025);
    const tn = new T.MeshStandardMaterial({ map: tex('tenis.webp'), color: new T.Color(c.tenis).multiplyScalar(2.6), roughness: .7 }); tn.onBeforeCompile = sh => { sujar(sh, suj, '1.3'); sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '{vec4 t=texture2D(map,vMapUv);float l=dot(t.rgb,vec3(.3,.5,.2));float br=smoothstep(.45,.75,l)*(1.-smoothstep(.0,.25,t.b-t.r));diffuseColor.rgb=mix(diffuseColor.rgb*(l*.9+.10),vec3(.62),br*.8);}'); }; tn.customProgramCacheKey = () => 'tenis'; this.skinned('tenis', this.peca('tenis'), tn);
    // rosto
    const ol = new T.MeshPhysicalMaterial({ map: tex('olhos.webp'), roughness: .08, clearcoat: 1, envMapIntensity: 1.1 }), go = this.peca('olhos'); this.uvAtlas(go, c.olhos * .25, 0, .25, 1); this.skinned('olhos', go, ol, false);
    const pl = tex('pelos.webp', {}), cor = new T.Color(OPC.corCabelo[c.corCabelo]), gs = this.peca('sobr.' + OPC.sobr[c.sobr]); this.uvAtlas(gs, (c.sobr % 2) * .5, 1 - ((c.sobr >> 1) + 1) / 3, .5, 1 / 3);
    const mpelo = (corv, a = .35) => { const m = new T.MeshStandardMaterial({ map: pl, color: corv, transparent: true, alphaTest: .05, roughness: .7, side: dupla, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1 }); m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', 'diffuseColor.a*=texture2D(map,vMapUv).a;'); }; m.customProgramCacheKey = () => 'pelo'; return m; };
    this.skinned('sobr', gs, mpelo(cor.clone().multiplyScalar(.55)), false); const gc = this.peca('cilios'); this.uvAtlas(gc, .5, 0, .5, 1 / 3); this.skinned('cilios', gc, mpelo(new T.Color('#0b0806')), false);
    // cabelo
    if (c.cabelo > 0) {
      const id = OPC.cabelo[c.cabelo], n = ['short01', 'short02', 'short03', 'short04', 'afro01', 'bob01', 'bob02', 'long01', 'ponytail01', 'braid01'].indexOf(id), g = this.peca('cabelo.' + id); this.uvAtlas(g, n % 4 * .25, 1 - ((n >> 2) + 1) / 3, .25, 1 / 3);
      const m = new T.MeshPhysicalMaterial({ map: tex('cabelo.webp'), color: cor, roughness: .54, side: dupla, alphaTest: .42, sheen: .5, sheenRoughness: .35, sheenColor: cor.clone().multiplyScalar(1.4), specularIntensity: .55 }); m.alphaToCoverage = true;
      const gan = { short01: 5.5, short02: 2.6, short03: 2.2, short04: 5.5, afro01: 5., bob01: 6., bob02: 1.35, long01: 2.8, ponytail01: 2.6, braid01: 4.6 }[id]; m.onBeforeCompile = sh => { sh.uniforms.gan = { value: gan }; sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float gan;').replace('#include <map_fragment>', 'vec4 tc=texture2D(map,vMapUv);float lu=dot(tc.rgb,vec3(.33));float lb=dot(texture2D(map,vMapUv,3.2).rgb,vec3(.33));float fio=gan==5.?1.:clamp(pow((lu+.004)/(lb+.004),2.6),.18,2.6);diffuseColor.rgb*=clamp((.16+lu*gan*1.1)*fio,0.,2.4);float jt=fract(52.9829189*fract(dot(floor(vMapUv*vec2(9000.,6800.)),vec2(.06711056,.00583715))));diffuseColor.a*=clamp(tc.a+(jt-.5)*.42*step(tc.a,.97),0.,1.);'); }; m.customProgramCacheKey = () => 'cabelo'; this.skinned('cabelo', g, m);
    }
    this.capacetes(); this.verCapacete(this.usaCap ? this.cap : null);
  }
  inflar(g, d) { const p = g.attributes.position, n = g.attributes.normal; for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) + n.getX(i) * d, p.getY(i) + n.getY(i) * d, p.getZ(i) + n.getZ(i) * d); }
  /* gola: acha a borda do pescoço na camisa, alisa o contorno e costura uma tira canelada por cima */
  gola(g) {
    const p = g.attributes.position, I = g.index.array, m = new Map(), y0 = this.rest[3].y - .15, k = (a, b) => a < b ? a * 65536 + b : b * 65536 + a; for (let i = 0; i < I.length; i += 3) for (let e = 0; e < 3; e++) { const q = k(I[i + e], I[i + (e + 1) % 3]); m.set(q, (m.get(q) || 0) + 1); }
    const S = new Set(); for (const [q, n] of m) if (n === 1) for (const v of [q / 65536 | 0, q % 65536]) if (p.getY(v) > y0 && Math.abs(p.getX(v)) < .14) S.add(v); let cx = 0, cz = 0; for (const v of S) { cx += p.getX(v) / S.size; cz += p.getZ(v) / S.size; }
    let L = [...S].map(v => { const x = p.getX(v) - cx, z = p.getZ(v) - cz; return { v, a: Math.atan2(x, z), r: Math.hypot(x, z), y: p.getY(v) }; }).sort((a, b) => a.a - b.a); const N = L.length; for (let t = 0; t < 14; t++) L = L.map((o, i) => { const a = L[(i + N - 1) % N], b = L[(i + 1) % N]; return { ...o, r: (a.r + b.r + o.r * 2) / 4, y: (a.y + b.y + o.y * 2) / 4 }; });
    const PF = [[.004, -.010], [.0065, -.004], [.0060, .006], [.0030, .0125], [-.0015, .0125], [-.0030, .004], [-.0030, -.006]], K = PF.length, f = new Float32Array(N * K * 3), si = new Uint8Array(N * K * 4), sw = new Uint8Array(N * K * 4), t2 = new Float32Array(N * K * 2), ix = [], A = g.attributes.skinIndex, W = g.attributes.skinWeight;
    L.forEach((o, i) => { p.setXYZ(o.v, cx + Math.sin(o.a) * o.r, o.y - .002, cz + Math.cos(o.a) * o.r); PF.forEach(([dr, dy], j) => { const q = i * K + j; f[q * 3] = cx + Math.sin(o.a) * (o.r + dr); f[q * 3 + 1] = o.y + dy; f[q * 3 + 2] = cz + Math.cos(o.a) * (o.r + dr); for (let c = 0; c < 4; c++) { si[q * 4 + c] = A.array[o.v * 4 + c]; sw[q * 4 + c] = W.array[o.v * 4 + c]; } if (j < K - 1) { const n = (i + 1) % N * K + j; ix.push(q, n, q + 1, q + 1, n, n + 1); } }); });
    const h = new T.BufferGeometry(); h.setAttribute('position', new T.BufferAttribute(f, 3)); h.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); h.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true)); h.setAttribute('t2', new T.BufferAttribute(t2, 2)); h.setIndex(ix); h.computeVertexNormals(); return h;
  }
  estampa() {
    const c = this.cfg, k = c.camisa, cv = document.createElement('canvas'); cv.width = 1024; cv.height = 512; const x = cv.getContext('2d');
    for (const o of [0, 512]) {
      x.save(); x.beginPath(); x.rect(o, 0, 512, 512); x.clip(); x.translate(o, 0); x.fillStyle = k.a; x.fillRect(0, 0, 512, 512); x.fillStyle = k.b; const e = k.estampa;
      if (e === 1) { x.fillRect(0, 190, 512, 92); x.fillStyle = k.c; x.fillRect(0, 178, 512, 8); x.fillRect(0, 286, 512, 8); }
      if (e === 2) { x.beginPath(); x.moveTo(0, 420); x.lineTo(512, 120); x.lineTo(512, 250); x.lineTo(0, 550); x.fill(); x.fillStyle = k.c; x.beginPath(); x.moveTo(0, 396); x.lineTo(512, 96); x.lineTo(512, 108); x.lineTo(0, 408); x.fill(); }
      if (e === 3) { const pol = (cor, b, a) => { x.fillStyle = cor; x.beginPath(); x.moveTo(0, 512); a.forEach(([u, v]) => x.lineTo(u, v + b)); x.lineTo(512, 512); x.fill(); }; pol(k.c, -14, [[0, 330], [90, 250], [150, 290], [256, 180], [330, 270], [400, 225], [512, 320]]); pol(k.b, 0, [[0, 330], [90, 250], [150, 290], [256, 180], [330, 270], [400, 225], [512, 320]]); pol(k.a, 96, [[0, 300], [110, 260], [200, 320], [300, 240], [420, 310], [512, 270]]); }
      if (e === 4) for (let i = 0; i < 9; i++) x.fillRect(0, 40 + i * 58, 512, 20 - i);
      if (e === 5) { x.fillRect(256, 0, 256, 512); x.fillStyle = k.c; x.fillRect(250, 0, 12, 512); }
      x.textAlign = 'center'; x.fillStyle = k.c;
      if (!o) { x.font = 'italic 900 60px "Big Shoulders Display", Impact, sans-serif'; x.fillText('BARRO', 256, 150); }
      else { x.lineWidth = 10; x.strokeStyle = k.a; x.font = '800 40px "Big Shoulders Display", Impact, sans-serif'; x.strokeText((c.nome || '').toUpperCase().slice(0, 14), 256, 140); x.fillText((c.nome || '').toUpperCase().slice(0, 14), 256, 140); x.font = '900 190px "Big Shoulders Display", Impact, sans-serif'; x.strokeText(c.num, 256, 318); x.fillText(c.num, 256, 318); } x.restore();
    }
    const t = new T.CanvasTexture(cv); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t;
  }
  capacetes() {
    const p = this.pm, q = p.j.q, cab = this.b('head'), c = this.cfg; if (this.gCap) this.gCap.removeFromParent(); this.gCap = new T.Group(); cab.add(this.gCap); const e = c.genero === 'f' ? .955 : 1; this.gCap.scale.setScalar(e); const topoM = p.get('cabeca')[3]; let topo = 0; const r = this.ph.get('pele.ref'); for (const i of r) topo = Math.max(topo, this.P[i * 3 + 1]); this.gCap.position.set(0, (topo - this.rest[4].y) - topoM * e, c.genero === 'f' ? .001 : 0);
    const tinta = h => { const k = new T.Color(h), l = k.r * .3 + k.g * .59 + k.b * .11; return k.lerp(new T.Color(l, l, l), .12).multiplyScalar(.80); }, cc = p.get('cabeca');
    const mat = matPecas(this.suj, 'clamp(.55+vRep.z*2.2,.2,1.)', 1, { u: { uCap: { value: new V(cc[0], cc[1], cc[2]) }, uCb: { value: tinta(c.capacete.b) } }, decl: 'uniform vec3 uCap,uCb;float fx1(float f,float a,float b){float w=max(fwidth(f),1e-5);return smoothstep(a-w,a+w,f)*(1.-smoothstep(b-w,b+w,f));}', cor: `if(abs(vMR.y-.26)<.002){vec3 q=vRep-uCap;float s=q.y+.040+q.z*.42,lat=smoothstep(.030,.045,abs(q.x)+max(0.,-q.z-.1));vec3 pr=vec3(.012,.013,.015);
      float b=fx1(s+.05*smoothstep(-.02,.14,q.z),-.030,.004)*lat;diffuseColor.rgb=mix(diffuseColor.rgb,uCb,b);diffuseColor.rgb=mix(diffuseColor.rgb,pr,fx1(s+.05*smoothstep(-.02,.14,q.z),-.039,-.032)*lat);diffuseColor.rgb=mix(diffuseColor.rgb,uCb,fx1(s,.013,.019)*lat*step(q.z,.03));
      float tp=step(.045,q.y);diffuseColor.rgb=mix(diffuseColor.rgb,pr,fx1(abs(q.x),-1.,.0205-.05*max(0.,-q.z))*tp);diffuseColor.rgb=mix(diffuseColor.rgb,uCb,fx1(abs(q.x),-1.,.0150-.05*max(0.,-q.z))*tp);diffuseColor.rgb*=.93+.10*vn3(vRep*26.);}` }); mat.side = T.DoubleSide; const pal = [['#15171a', 0, .74], ['#' + tinta(c.capacete.a).getHexString(), .02, .26], ['#' + tinta(c.capacete.b).getHexString(), .02, .30], ['#777', 1, .35]]; this.capM = {};
    for (const n of ['integral', 'aberto', 'oculos']) { const m = new T.Mesh(pintar(geo(p, n, q), pal), mat); m.castShadow = true; this.gCap.add(m); this.capM[n] = m; }
    const cl = [['#ff9a35', '#401000'], ['#3aa0ff', '#02143a'], ['#2ad19a', '#01251a'], ['#1a1c1e', '#000000']][c.lente || 0]; const l = new T.Mesh(geo(p, 'lente', q), new T.MeshPhysicalMaterial({ color: new T.Color(cl[0]).multiplyScalar(.62), metalness: 1, roughness: .13, envMapIntensity: 1.15, iridescence: .6, iridescenceIOR: 1.6, emissive: cl[1], emissiveIntensity: .03, side: T.DoubleSide })); this.gCap.add(l); this.capM.lente = l;
  }
  /* tipo: 'integral' | 'aberto' | null */
  verCapacete(t) { this.cap = t || this.cap; this.usaCap = !!t; const M = this.capM; M.integral.visible = t === 'integral'; M.oculos.visible = M.lente.visible = t === 'integral'; M.aberto.visible = t === 'aberto'; if (this.malhas.cabelo) this.malhas.cabelo.visible = !t || (this.cfg.cabelo >= 6 && t !== 'integral' && false); if (this.malhas.cabelo && t && this.cfg.cabelo >= 8) this.rabo(t); }
  rabo() { /* cabelo comprido: mostra só o que sai por baixo do capacete */ const m = this.malhas.cabelo; m.visible = true; const y = this.rest[4].y + .015; if (m.userData.corte) { m.userData.corte.value = y; return; } }
  // -------------------------------------------------------------- pose
  bases() {
    const R = this.rest, i = n => this.J.indexOf(n), d = (a, b) => R[i(b)].clone().sub(R[i(a)]); this.LB = {};
    for (const [n, a, b, c, pol] of [['L', 'armL', 'foreL', 'handL', 0], ['R', 'armR', 'foreR', 'handR', 0], ['l', 'thighL', 'calfL', 'footL', 1], ['r', 'thighR', 'calfR', 'footR', 1]]) {
      const u = d(a, b), f = d(b, c), l1 = u.length(), l2 = f.length(); u.normalize(); f.normalize(); let nr = new V().crossVectors(u, f); if (pol) nr.set(1, 0, 0); else if (nr.length() < .06) nr.set(0, n === 'L' ? 1 : -1, 0).multiplyScalar(-1); nr.normalize(); this.LB[n] = { a, b, c, l1, l2, u: basis(u, nr), f: basis(f, nr) };
    }
  }
  /* alvos no espaço do grupo. h: {pos,quat}; peito: quat; cabeca: quat; maoL/R:{pos, eixo(polegar->dedo mínimo)}, peL/R:{pos,quat}, cot: abertura dos cotovelos, joe: abertura dos joelhos */
  posar(o) {
    const R = this.rest, B = this.ossos, J = this.J, id = n => J.indexOf(n), off = (a, b) => t1.copy(R[id(b)]).sub(R[id(a)]);
    const set = (n, p, q) => { const b = B[id(n)]; b.position.copy(p); b.quaternion.copy(q); };
    set('hips', o.quadril.pos, o.quadril.quat); const qs = q1.copy(o.quadril.quat).slerp(o.peito, .5); set('spine', v1.copy(off('hips', 'spine')).applyQuaternion(o.quadril.quat).add(o.quadril.pos), qs);
    const sp = B[id('spine')].position; set('chest', v2.copy(off('spine', 'chest')).applyQuaternion(qs).add(sp), o.peito); const cp = B[id('chest')].position; const qn = q2.copy(o.peito).slerp(o.cabeca, .5); set('neck', v3.copy(off('chest', 'neck')).applyQuaternion(o.peito).add(cp), qn); set('head', v1.copy(off('neck', 'head')).applyQuaternion(qn).add(B[id('neck')].position), o.cabeca);
    for (const s of ['L', 'R']) {
      const sg = s === 'L' ? 1 : -1, m = o['mao' + s], pg = this.pega[s]; set('clav' + s, v1.copy(off('chest', 'clav' + s)).applyQuaternion(o.peito).add(cp), o.peito); let S = v2.copy(off('clav' + s, 'arm' + s)).applyQuaternion(o.peito).add(B[id('clav' + s)].position);
      // clavícula acompanha um pouco a mão
      const dm = v3.copy(m.pos).sub(S); q3.setFromUnitVectors(t2.copy(off('clav' + s, 'arm' + s)).applyQuaternion(o.peito).normalize(), t3.copy(t2).multiplyScalar(.5).add(dm.multiplyScalar(.38)).normalize()); q3.slerp(ID, .55).multiply(o.peito); B[id('clav' + s)].quaternion.copy(q3); S = v2.copy(off('clav' + s, 'arm' + s)).applyQuaternion(q3).add(B[id('clav' + s)].position);
      // mão: eixo do punho no guidão; direção mistura antebraço
      const al = t4.copy(m.pos).sub(S).normalize(), ax = t5.copy(m.eixo).normalize(); if (m.dir) al.lerp(m.dir, .65).normalize(); al.addScaledVector(ax, -al.dot(ax)).normalize(); const qa = basisQ(pg.al, pg.ax, al, ax, q4); const W = v4.copy(R[id('hand' + s)]).sub(pg.c).applyQuaternion(qa).add(m.pos);
      this.ik(s, S, W, v5.set(sg * (o['cot' + s] ?? .9), o.cotY ?? .35, o.cotZ ?? -.55).applyQuaternion(o.peito), qa);
    }
    for (const [k, s, sg] of [['l', 'L', 1], ['r', 'R', -1]]) { const f = o['pe' + s], S = v2.copy(off('hips', 'thigh' + s)).applyQuaternion(o.quadril.quat).add(o.quadril.pos); const at = v4.copy(R[id('foot' + s)]).sub(t1.set(R[id('foot' + s)].x, .012, R[id('foot' + s)].z + .092)).applyQuaternion(f.quat).add(f.pos); this.ik(k, S, at, v5.set(sg * (o['joe' + s] ?? .35), .1, 1), f.quat); }
    this.esqSujo = true;
  }
  ik(k, S, W, polo, qf) {
    const L = this.LB[k], B = this.ossos, id = n => this.J.indexOf(n), d = a1.copy(W).sub(S); let D = d.length(); const mx = (L.l1 + L.l2) * .998; if (D > mx) { D = mx; } d.normalize(); const x = (L.l1 * L.l1 - L.l2 * L.l2 + D * D) / (2 * D), h = Math.sqrt(Math.max(0, L.l1 * L.l1 - x * x)); const pp = a2.copy(polo).addScaledVector(d, -polo.dot(d)).normalize(); const E = a3.copy(S).addScaledVector(d, x).addScaledVector(pp, h), Wf = a4.copy(S).addScaledVector(d, D);
    const d1 = a5.copy(E).sub(S).normalize(), d2 = a6.copy(Wf).sub(E).normalize(), n = a7.crossVectors(d1, d2); if (n.lengthSq() < 1e-6) n.crossVectors(d1, pp).negate(); n.normalize(); if (k === 'l' || k === 'r') { if (n.x < 0) n.negate(); }
    const b1 = B[id(L.a)], b2 = B[id(L.b)], b3 = B[id(L.c)]; b1.position.copy(S); qBasis(L.u, d1, n, b1.quaternion); b2.position.copy(E); qBasis(L.f, d2, n, b2.quaternion); b3.position.copy(Wf); b3.quaternion.copy(qf);
  }
}
const ID = new Q(), nv = () => new V(), [v1, v2, v3, v4, v5, t1, t2, t3, t4, t5, a1, a2, a3, a4, a5, a6, a7] = Array.from({ length: 17 }, nv), q1 = new Q(), q2 = new Q(), q3 = new Q(), q4 = new Q(), m1 = new T.Matrix4(), m2 = new T.Matrix4();
function basis(d, n) { const z = new V().crossVectors(d, n).normalize(), n2 = new V().crossVectors(z, d); return new T.Matrix4().makeBasis(d, n2, z).transpose(); }
const _z = new V(), _n = new V(); function qBasis(inv, d, n, out) { _z.crossVectors(d, n).normalize(); _n.crossVectors(_z, d); m1.makeBasis(d, _n, _z).multiply(inv); return out.setFromRotationMatrix(m1); }
function basisQ(al, ax, al2, ax2, out) { const a = new V().copy(al).addScaledVector(ax, -al.dot(ax)).normalize(); m2.copy(basis(a, ax)); return qBasis(m2, al2, ax2, out); }
export const carregarCiclista = async (cfg, suj, s) => { const [h, m] = await Promise.all([pacote('humano'), pacote('modelos')]); return new Ciclista(h, m, cfg, suj, s); };
