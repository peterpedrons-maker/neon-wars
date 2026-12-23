// Terreno: quadtree com LOD + fitas detalhadas nas pistas/estradas + material multi-camada (16 texturas em array)
import * as T from './lib/three.js';
import { base } from './modelo.js';
import { M, altura, caminhos, temCaminhoPerto, agua, relevoRapido } from './mundo.js';
export const G = { uMolha: { value: 0 }, uTempo: { value: 0 }, uChuva: { value: 0 }, uNeve: { value: 640 }, uSA: { value: null }, uSAo: { value: new T.Vector4(0, 0, 1, 0) }, uPed: { value: new T.Vector3(1, 1, 1) }, uQd: { value: 0 } }; // clima global; uNeve = altitude da neve (0 = pelo bioma); uSA = silhueta das árvores no chão
// por bioma: chão, chão de mata, rocha, escala da inclinação p/ rocha | tinta
const BI = [[0, 1, 6, .34], [0, 1, 6, .40], [8, 1, 6, .36], [8, 2, 15, .30], [0, 2, 6, .34], [9, 9, 6, .30], [0, 2, 15, .36], [10, 7, 7, .26], [0, 1, 6, .34], [0, 1, 6, .4]];
const TIN = [[1.10, .96, .74], [.80, .95, .74], [1.18, 1.0, .74], [.98, .96, .80], [.94, 1.02, .82], [1, 1, 1], [.80, .92, .74], [1.0, .90, .80], [1.08, 1.04, .85], [1.10, .95, .74]];
let mat, matF; const S = 32, NV = S + 1;
export async function atlas(n, sz, lin = 4) { const im = await createImageBitmap(await (await fetch(base + n)).blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); const c = new OffscreenCanvas(sz * 4, sz * lin), x = c.getContext('2d', { willReadFrequently: true }); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, sz * 4, sz * lin); return x; }
export async function prepararTerreno(q = 512) {
  const [a, b, h] = await Promise.all([atlas('chao.webp', q), atlas('chao_n.webp', q), atlas('chao_h.webp', q)]); const n = q * q * 4, A = new Uint8Array(n * 16), B = new Uint8Array(n * 16);
  for (let i = 0; i < 16; i++) { const g = x => x.getImageData(i % 4 * q, (i >> 2) * q, q, q).data, p = g(a), r = g(b), s = g(h); for (let k = 0; k < n; k += 4) { const o = i * n + k; A[o] = p[k]; A[o + 1] = p[k + 1]; A[o + 2] = p[k + 2]; A[o + 3] = s[k]; B[o] = r[k]; B[o + 1] = r[k + 1]; B[o + 2] = r[k + 2]; B[o + 3] = 255; } }
  const arr = (d, srgb) => { const t = new T.DataArrayTexture(d, q, q, 16); t.format = T.RGBAFormat; t.colorSpace = srgb ? T.SRGBColorSpace : T.NoColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; };
  const N = M.N, id = new Uint8Array(N * N), s4 = new Uint8Array(N * N * 4); for (let i = 0; i < N * N; i++) { id[i] = M.bio[i]; s4[i * 4] = M.dens[i]; s4[i * 4 + 1] = M.ao[i]; s4[i * 4 + 2] = M.umid[i]; const x = (i % N + .5) * M.CEL, z = ((i / N | 0) + .5) * M.CEL; s4[i * 4 + 3] = Math.max(0, Math.min(255, (agua(x, z) - M.H[i]) * 21)); }
  const tId = M.tId = new T.DataTexture(id, N, N, T.RedFormat); tId.needsUpdate = true; tId.clone = () => tId; const tS = new T.DataTexture(s4, N, N); tS.minFilter = tS.magFilter = T.LinearFilter; tS.needsUpdate = true; tS.clone = () => tS; M.tS = tS;
  const R = 256, rd = new Uint8Array(R * R * 4); { const lat = {}, v = (x, y, f, c) => { const k = f * 8 + c, L = lat[k] ||= Float32Array.from({ length: f * f }, Math.random); const X = x / R * f, Y = y / R * f, i = X | 0, j = Y | 0, a = X - i, b = Y - j, u = a * a * (3 - 2 * a), w = b * b * (3 - 2 * b), g = (p, q) => L[(q % f) * f + p % f]; return (g(i, j) * (1 - u) + g(i + 1, j) * u) * (1 - w) + (g(i, j + 1) * (1 - u) + g(i + 1, j + 1) * u) * w; }; for (let y = 0; y < R; y++) for (let x = 0; x < R; x++) for (let c = 0; c < 4; c++) rd[(y * R + x) * 4 + c] = 255 * Math.min(1, Math.max(0, (v(x, y, 8, c) * .5 + v(x, y, 16, c) * .28 + v(x, y, 32, c) * .15 + v(x, y, 64, c) * .1 - .5) * 1.5 + .5)); }
  const tR = new T.DataTexture(rd, R, R); tR.wrapS = tR.wrapT = T.RepeatWrapping; tR.minFilter = T.LinearMipmapLinearFilter; tR.magFilter = T.LinearFilter; tR.generateMipmaps = true; tR.needsUpdate = true; M.tR = tR;
  const U = { uC: { value: arr(A, true) }, uN: { value: arr(B, false) }, uId: { value: tId }, uS: { value: tS }, uRu: { value: tR }, uB: { value: BI.map(a => new T.Vector4(...a)) }, uTin: { value: TIN.map(a => new T.Vector3(...a)) }, uL: { value: M.L }, uMolha: G.uMolha, uTempo: G.uTempo, uChuva: G.uChuva, uNeve: G.uNeve, uSA: G.uSA, uSAo: G.uSAo, uPed: G.uPed }; M.U = U;
  const faz = fita => { const m = new T.MeshStandardMaterial({ roughness: 1, metalness: 0 }); if (fita) { m.polygonOffset = true; m.polygonOffsetFactor = -1; m.polygonOffsetUnits = -1; } m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U); patch(sh); }; m.customProgramCacheKey = () => 'terreno'; return m; }; mat = faz(false); matF = faz(true); return mat;
}
function patch(sh) {
  sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aT;attribute float aL;attribute vec2 aM;varying vec3 vW;varying vec3 vNg;varying vec4 vT;flat varying float vL;flat varying float vL2;varying float vLw;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;vNg=normal;vT=aT;vL=aL;vL2=aM.x;vLw=aM.y;');
  sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>
  precision highp sampler2DArray;uniform sampler2DArray uC,uN;uniform sampler2D uId,uS,uRu;uniform vec4 uB[10];uniform vec3 uTin[10];uniform float uL,uMolha,uTempo,uChuva,uNeve;uniform sampler2D uSA;uniform vec4 uSAo;uniform vec3 uPed;varying vec3 vW;varying vec3 vNg;varying vec4 vT;flat varying float vL;flat varying float vL2;varying float vLw;
  vec3 gN;float gR;float gAO;float gSol=1.;float gEs=1.;
  vec4 ca(float i,vec2 uv){return texture(uC,vec3(uv,i));}
  // mato de verdade é oliva, não verde-limão: tira cor e clareza só do que é verde
  vec3 nat(vec3 c){float v=smoothstep(-.10,.12,(c.g-c.r)/max(c.g,1e-3));float l=dot(c,vec3(.28,.62,.10));vec3 k=mix(vec3(l),c,.70)*vec3(1.05,.90,.92);float m=max(k.r,k.g);k*=m<.08?1.:(.08+.09*(1.-exp(-(m-.08)/.09)))/m;return mix(c,k,v);}
  void junta(inout vec4 c,inout vec3 n,vec4 c2,vec3 n2,float w){float a=c.a*.6+(1.-w),b=c2.a*.6+w;float m=max(a,b)-.22;float p=max(a-m,0.),q=max(b-m,0.);float t=q/(p+q+1e-5);c=mix(c,c2,t);n=mix(n,n2,t);}
  `).replace('#include <map_fragment>', `
  {vec3 Ng=normalize(vNg);vec2 P=vW.xz;float dist=length(vW-cameraPosition);vec3 n1=texture2D(uRu,P*.0043).rgb,n2=texture2D(uRu,P*.031).rgb;vec2 jp=P+(n1.xy-.5)*70.+(n2.xy-.5)*16.;
   int b=int(texture2D(uId,jp/uL).r*255.+.5);if(b==5&&uNeve>1.)b=3;vec4 s=texture2D(uS,P/uL);vec4 B=uB[b];vec3 tin=uTin[b];float perto=1.-smoothstep(45.,130.,dist);
   float lon=smoothstep(14.,70.,dist);float Lp=vL;if(vLw>.001&&vL2>0.&&vLw+(texture2D(uRu,P*.11).r-.5)*.55+(texture2D(uRu,P*.47).b-.5)*.5+(texture2D(uRu,P*2.1).g-.5)*.35>.5)Lp=vL2;
   // relevo por paralaxe: o olho "entra" nos buracos do chão perto da câmera; e o sol rasante faz sombra pedra a pedra
   float pp=(1.-smoothstep(9.,16.,dist))*smoothstep(.55,.8,Ng.y),hP=.5;float lay=vT.x>.45?Lp:B.x;float ek=vT.x>.45?.40:.36,pf=lay==9.?.03:(lay==7.||lay==6.)?.05:.075;if(vT.x>.45&&Lp>10.5&&Lp<14.5&&Lp!=13.)pf=.018;
   if(pp>.01){vec3 Vd=normalize(cameraPosition-vW);vec2 st=-Vd.xz/max(dot(Vd,Ng),.22)*pf*pp/NPASSO;float z=1.,dz=1./NPASSO,ha=1.,za=1.;vec2 q=P;for(float i=0.;i<NPASSO;i+=1.){hP=ca(lay,q*ek).a;if(hP>=z)break;ha=hP;za=z;z-=dz;q+=st;}float d1=hP-z,d0=za-ha;q-=st*clamp(d1/(d1+d0+1e-4),0.,1.);P=mix(P,q,step(z,1.));
    #if NUM_DIR_LIGHTS>0
    vec3 Lw=normalize((vec4(directionalLights[0].direction,0.)*viewMatrix).xyz);vec2 ls=Lw.xz/max(Lw.y,.18)*pf;float h0=ca(lay,P*ek).a,o=0.;for(int i=1;i<4;i++){float f=float(i)*.17;o=max(o,(ca(lay,(P+ls*f)*ek).a-h0-f)*3.2);}gSol*=1.-clamp(o,0.,.85)*pp;
    #endif
   }
   {vec2 q=(vW.xz-uSAo.xy)/uSAo.z;if(uSAo.w>.5&&q.x>0.&&q.y>0.&&q.x<1.&&q.y<1.){float bo=smoothstep(.5,.42,max(abs(q.x-.5),abs(q.y-.5)));gSol*=1.-texture2D(uSA,q).r*bo*smoothstep(24.,38.,dist)*.9;gSol*=mix(exp(-copa(vW).x*2.2),1.,bo);}else gSol*=exp(-copa(vW).x*2.2);}
   vec2 u1=P*.36,u2=P*.083;
   vec4 c=mix(ca(B.x,u1),ca(B.x,u2),.25+.5*lon);vec3 n=perto>.01?texture(uN,vec3(u1,B.x)).rgb:vec3(.5,.5,.85);
   c.rgb*=tin*(.80+.42*n1.z)*mix(vec3(1.),vec3(1.10,1.02,.78),smoothstep(.5,.85,n1.x)*.8);
   if(b!=5&&b!=7&&b!=2){float ma=smoothstep(.40,.66,n2.x*.55+texture2D(uRu,P*.11).g*.45+(c.a-.5)*-.25)*(b==9?.35:.8);vec4 cs=mix(ca(b==0||b==8||b==9?2.:1.,u1*1.2),ca(1.,u2*2.1),.3);cs.rgb*=vec3(1.15,1.12,.95);c=mix(c,cs,ma);n=mix(n,vec3(.5,.5,.9),ma*.5);}
   if(b==0||b==1||b==4||b==6||b==9||b==8){c.rgb*=mix(vec3(1.),vec3(.82,.95,.85),smoothstep(.35,.7,n2.z));}
   float fino=1.-smoothstep(3.,11.,dist);if(fino>.01){vec4 d=ca(B.x,u1*3.7+.3);c.rgb*=mix(1.,.62+.76*d.a,fino*.75);n.xy+=(texture(uN,vec3(u1*3.7+.3,B.x)).xy-.5)*.55*fino;}
   float fW=smoothstep(.30,.62,s.r+(n2.z-.5)*.5);if(fW>.01&&b!=5){vec4 c2=mix(ca(B.y,u1*1.1),ca(B.y,u2*1.3),.2+.4*lon);vec3 q=perto>.01?texture(uN,vec3(u1*1.1,B.y)).rgb:vec3(.5,.5,.85);c2.rgb*=.85+.4*n1.y;if(b==1||b==6)c2.rgb*=vec3(.86,1.,.80);junta(c,n,c2,q,fW);}
   if(b==5)c.rgb=mix(vec3(dot(c.rgb,vec3(.33))),c.rgb,.35)*vec3(1.42,1.46,1.54);else if(b==7)c.rgb=mix(vec3(dot(c.rgb,vec3(.3,.59,.11))),c.rgb,.74)*vec3(.98,.98,1.);
   float sl=1.-Ng.y+(n2.x-.5)*.16+(n1.y-.5)*.06;float rW=smoothstep(B.w*.62,B.w*1.05,sl);vec3 nr=vec3(0.);
   if(b==5)rW=smoothstep(.30,.42,sl+.06*(n2.y-.5));
   if(rW>.01){vec3 a=abs(Ng);vec2 ur=(a.x>a.z?vW.zy:vW.xy)*vec2(1.,-1.);if(a.y>.86)ur=P;float es=b==7?.085:.13;vec4 c2=mix(ca(B.z,ur*es),ca(B.z,ur*es*.27),.35+.3*lon);vec3 q=perto>.01?texture(uN,vec3(ur*es,B.z)).rgb:vec3(.5,.5,.85);if(b==7){float fx=texture2D(uRu,vec2(vW.y*.011+n1.x*.05,.3)).r;c2.rgb*=mix(vec3(.80,.62,.55),vec3(1.12,1.02,.92),smoothstep(.3,.7,fx));}if(b!=7){ // pedra de verdade: manchas, camadas, escorrido de água, líquen e grão fino
       float v=texture2D(uRu,ur*.043).r,ca1=texture2D(uRu,vec2(vW.y*.085+n2.x*.5,ur.x*.007)).g,es2=smoothstep(.32,.62,texture2D(uRu,vec2(ur.x*.19+n2.y*.2,vW.y*.016)).b),pr=1.-smoothstep(12.,60.,dist);
       vec4 d=ca(B.z,ur*es*3.9+.37);c2.rgb*=mix(1.,.42+1.05*d.a,.35+.55*pr);c2.a=c2.a*.7+d.a*.3;if(perto>.01)q.xy+=(texture(uN,vec3(ur*es*3.9+.37,B.z)).xy-.5)*.8*pr;
       c2.rgb*=mix(vec3(.60,.585,.56),vec3(1.16,1.11,1.02),v)*mix(.70,1.10,ca1)*mix(vec3(.66,.66,.64),vec3(1.),es2)*1.30*uPed;
       float lq=smoothstep(.60,.78,n2.z*.55+d.a*.45);c2.rgb=mix(c2.rgb,c2.rgb*vec3(1.12,1.05,.62),lq*.7);if(b==1||b==6||b==0||b==4)c2.rgb=mix(c2.rgb,vec3(.055,.075,.022)*(.6+d.a),smoothstep(.62,.90,n2.x*.6+(1.-es2)*.22+Ng.y*.35)*.75);}
     else c2.rgb*=.8+.4*n1.x;junta(c,n,c2,q,rW);}
   if(b==5||(uNeve>1.&&vW.y>uNeve-60.)){float nv=smoothstep(.40,.24,sl)*(b==5?1.:smoothstep(uNeve-40.,uNeve+50.,vW.y+n1.x*60.));vec4 c2=ca(9.,u1*.6);c2.rgb=mix(vec3(dot(c2.rgb,vec3(.33))),c2.rgb,.3)*vec3(1.40,1.45,1.53);junta(c,n,c2,vec3(.5,.5,.45),nv);}
   float praia=smoothstep(4.2,1.6,vW.y+n2.x*1.6)*step(vW.y,8.);if(praia>.01){vec4 c2=ca(10.,u1*.7);c2.rgb*=vec3(1.02,.98,.88);junta(c,n,c2,vec3(.5,.5,.8),praia);}
   c.rgb=nat(c.rgb);
   float mud=vT.y,um=abs(vT.z),brd=vT.x-smoothstep(b==5?.86:.56,b==5?1.2:.98,um+(n2.y-.5)*.62+(texture2D(uRu,P*.33).g-.5)*.60+(texture2D(uRu,P*1.7).b-.5)*.30)*.80;float tw=smoothstep(.30,.62,brd+(n2.y-.5)*.34+(texture2D(uRu,P*.19).r-.5)*.34);tw*=1.-.75*smoothstep(350.,1300.,dist);float por=1.;float urb=Lp>10.5&&Lp<14.5&&Lp!=13.?1.:0.;if(urb>.5)tw=smoothstep(.30,.62,vT.x+(n2.y-.5)*.2);float li=0.;
   if(tw>.01){float L=Lp;bool dur=urb>.5;float es=dur?.42:.40;vec4 c2=mix(ca(L,P*es),ca(L,P*es*.31),dur?.12:.28);vec3 q=perto>.01?texture(uN,vec3(P*es,L)).rgb:vec3(.5,.5,.85);
     if(L==3.)c2.rgb*=(b==6?vec3(.66,.60,.54):b==4?vec3(.80,.77,.74):vec3(.90,.86,.80));if(L==4.){c2.rgb*=vec3(.62,.86,.86);vec4 c6=ca(13.,P*es*.8);float te=smoothstep(.30,.72,n2.y*.6+texture2D(uRu,P*.17).b*.4+(c6.a-.5)*.35);c2=mix(c2,vec4(c6.rgb*vec3(1.14,.74,.55),c6.a),te*.72);q=mix(q,perto>.01?texture(uN,vec3(P*es*.8,13.)).rgb:q,te*.72);}if(L==13.)c2.rgb*=vec3(.95,.93,.90);
     if(fino>.01){vec4 d=ca(L,P*es*3.3+.6);c2.rgb*=mix(1.,.64+.72*d.a,fino*.7);q.xy+=(texture(uN,vec3(P*es*3.3+.6,L)).xy-.5)*.5*fino;}
     if(!dur&&L!=9.&&L!=7.){li=exp(-pow(vT.z*1.75+(n2.x-.5)*1.1+(n1.z-.5)*.9,2.));c2.rgb*=mix(1.06,.80,li)*(.84+.32*n2.z);q.xy=mix(q.xy,vec2(.5),li*.35);
       float so=smoothstep(.35,.95,um)*(1.-li);vec4 c4=ca(B.y==9.?B.x:B.y,P*.52);float fo=smoothstep(.52,.70,texture2D(uRu,P*.27).b*.55+c4.a*.42+so*.22-.10);c2.rgb=mix(c2.rgb,c4.rgb*tin,fo*.75*perto);}
     if(L==9.){c2.rgb*=mix(vec3(1.),vec3(.86,.90,.97),exp(-pow(vT.z*1.6,2.)));}
     junta(c,n,c2,q,tw);por=mix(1.,dur?.45:1.,tw);
     if(mud>.01){vec4 c3=ca(5.,P*.33);vec3 q3=texture(uN,vec3(P*.33,5.)).rgb;c3.rgb*=vec3(.92,.84,.76);junta(c,n,c3,q3,smoothstep(.12,.88,mud+(n2.x-.5)*.5+(texture2D(uRu,P*.43).g-.5)*.4)*tw);}}
   // floresta vista de longe
   float cp=smoothstep(330.,640.,dist)*smoothstep(.42,.70,s.r);if(cp>.01){vec3 k=texture2D(uRu,P*.043).rgb*.45+texture2D(uRu,mat2(.8,.6,-.6,.8)*P*.0171).gbr*.55;k=clamp((k-.5)*1.25+.5,0.,1.);vec3 v=(b==1?vec3(.040,.068,.026):b==6?vec3(.026,.045,.024):vec3(.040,.060,.028))*(.45+1.3*k.x);c.rgb=mix(c.rgb,v,cp);Ng=normalize(Ng+vec3(k.y-.5,0.,k.z-.5)*1.5*cp);rW*=1.-cp;}
   // água: umidade, poças
   float mol=max(uMolha*(.72+.28*n2.y),max(mud*tw*.85,smoothstep(2.6,.4,vW.y)*step(vW.y,8.)*.8))*por;float gro=n.z;c.rgb*=mix(1.,.50+.12*n1.x,mol*(b==5?.1:1.));gro=mix(gro,gro*.52,mol);
   float baixo=texture2D(uRu,P*.034+.37).g*.58+texture2D(uRu,P*.15).b*.42;float po=smoothstep(.02,.10,baixo-.66+max(uMolha-.35,0.)*.20+mud*tw*.24+li*tw*uMolha*.09-(c.a-.5)*.16)*smoothstep(.55,.9,mol)*smoothstep(.93,.985,Ng.y)*(b==5?0.:1.)*(1.-urb*.55)*mix(.45,1.,tw)*(1.-smoothstep(60.,150.,dist));
   vec3 nn=(rW>.5&&abs(Ng.y)<.86)?vec3((abs(Ng.x)>abs(Ng.z)?vec3(0.,-(n.y-.5),n.x-.5):vec3(n.x-.5,-(n.y-.5)*-1.,0.))):vec3(n.x-.5,0.,-(n.y-.5));
   gN=normalize(Ng+nn*(2.1*perto+.25));if(po>.01){vec2 rp=texture2D(uRu,P*.9+uTempo*.11).rg-.5+(texture2D(uRu,P*1.3-uTempo*.13).ba-.5);gN=normalize(mix(gN,normalize(vec3(rp.x*(.03+.16*uChuva),1.,rp.y*(.03+.16*uChuva))),po));c.rgb=mix(c.rgb,c.rgb*vec3(.50,.46,.40),po);gro=mix(gro,.04,po);}
   float ro2=max(rW,tw*urb);gEs=mix(mix(.10,.55,max(ro2,mol*.45)),.62,po)*mix(1.,.35,s.r*(1.-tw*.5));gR=clamp(max(gro,mix(.62,.0,max(po,max(ro2,mol)))),.03,1.);gAO=mix(1.,s.g,.55)*mix(1.,.70,smoothstep(.35,.8,s.r)*(1.-cp)*(1.-tw*.4));diffuseColor.rgb=c.rgb*mix(1.,.55+.5*c.a,.55*perto*(1.-po));}
  `).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gR;').replace('#include <normal_fragment_maps>', 'normal=normalize((viewMatrix*vec4(gN,0.)).xyz);').replace('#include <lights_fragment_begin>', T.ShaderChunk.lights_fragment_begin.replace('solRel(vFogW+cameraPosition)', 'solRel(vFogW+cameraPosition)*gSol')).replaceAll('NPASSO', '10.').replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse*=gAO;reflectedLight.indirectSpecular*=gAO*gEs;reflectedLight.directSpecular*=min(1.,gEs*2.2);');
}
// ------------------------------------------------ geometria
const res = {}; let IDX;
function indices() { const a = []; for (let i = 0; i < S; i++) for (let j = 0; j < S; j++) { const p = i * NV + j; a.push(p, p + NV, p + 1, p + 1, p + NV, p + NV + 1); } let o = NV * NV; const bor = [[...Array(NV).keys()], [...Array(NV).keys()].map(j => S * NV + j), [...Array(NV).keys()].map(i => i * NV), [...Array(NV).keys()].map(i => i * NV + S)]; bor.forEach((b, k) => { for (let j = 0; j < S; j++) { const p = b[j], q = b[j + 1], r = o + j, s = o + j + 1; if (k === 0 || k === 3) a.push(p, q, r, q, s, r); else a.push(p, r, q, q, r, s); } o += NV; }); return new T.BufferAttribute(new Uint16Array(a), 1); }
const NT = NV * NV + 4 * NV, hb = new Float32Array((NV + 2) * (NV + 2)), livres = [];
function noMesh(x0, z0, tam) {
  IDX ||= indices(); let m = livres.pop(); if (!m) { const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(NT * 3), 3)); g.setAttribute('normal', new T.BufferAttribute(new Float32Array(NT * 3), 3)); g.setAttribute('aT', new T.BufferAttribute(new Float32Array(NT * 4), 4)); g.setAttribute('aL', new T.BufferAttribute(new Float32Array(NT), 1)); g.setIndex(IDX); g.boundingSphere = new T.Sphere(); m = new T.Mesh(g, mat); m.receiveShadow = true; m.matrixAutoUpdate = false; }
  const g = m.geometry, p = g.attributes.position.array, n = g.attributes.normal.array, t = g.attributes.aT.array, L = g.attributes.aL.array, c = tam / S, W = NV + 2; const cam = temCaminhoPerto(x0 - c, z0 - c, x0 + tam + c, z0 + tam + c); let mn = 1e9, mx = -1e9;
  for (let i = 0; i < W; i++) for (let j = 0; j < W; j++) hb[i * W + j] = c <= 8 ? altura(x0 + (j - 1) * c, z0 + (i - 1) * c) : relevoRapido(x0 + (j - 1) * c, z0 + (i - 1) * c);
  for (let i = 0; i < NV; i++) for (let j = 0; j < NV; j++) {
    const k = i * NV + j, h = (i + 1) * W + j + 1, x = x0 + j * c, z = z0 + i * c; let y = hb[h]; const nx = hb[h - 1] - hb[h + 1], nz = hb[h - W] - hb[h + W], l = Math.hypot(nx, 2 * c, nz); n[k * 3] = nx / l; n[k * 3 + 1] = 2 * c / l; n[k * 3 + 2] = nz / l; let tw = 0, mu = 0, u = 0, la = 3;
    if (cam && c <= 16) { altura(x, z, res); if (res.c) { tw = res.a; const q = res.p | 0; la = res.c.s[q]; mu = res.c.lama[q]; u = res.d / res.c.w[q]; y -= Math.min(1, tw * 1.6) * (.10 + c * .10); } } t[k * 4] = tw; t[k * 4 + 1] = mu; t[k * 4 + 2] = u; t[k * 4 + 3] = 0; L[k] = la; p[k * 3] = j * c; p[k * 3 + 1] = y; p[k * 3 + 2] = i * c; if (y < mn) mn = y; if (y > mx) mx = y;
  }
  let o = NV * NV; const sk = c * 1.4 + .3; for (let b = 0; b < 4; b++) for (let j = 0; j < NV; j++, o++) { const k = b === 0 ? j : b === 1 ? S * NV + j : b === 2 ? j * NV : j * NV + S; for (let q = 0; q < 3; q++) { p[o * 3 + q] = p[k * 3 + q]; n[o * 3 + q] = n[k * 3 + q]; } p[o * 3 + 1] -= sk; for (let q = 0; q < 4; q++) t[o * 4 + q] = t[k * 4 + q]; L[o] = L[k]; }
  for (const a of ['position', 'normal', 'aT', 'aL']) g.attributes[a].needsUpdate = true; g.boundingSphere.center.set(tam / 2, (mn + mx) / 2, tam / 2); g.boundingSphere.radius = Math.hypot(tam * .71, (mx - mn) / 2 + sk); m.position.set(x0, 0, z0); m.updateMatrix(); m.updateMatrixWorld(true); m.userData.y = [mn, mx]; return m;
}
const OFX = [-1, -.72, -.5, -.36, -.25, -.14, -.05, .05, .14, .25, .36, .5, .72, 1];
function fita(c, i0, i1) { // trecho [i0,i1] do caminho
  const passo = c.pista ? .5 : 2, a = i0, b = Math.min(c.n - 1.001, i1), q = Math.max(1, Math.round((b - a) * c.ds / passo)), K = c.pista ? OFX.length : 9, n = (q + 1) * K, g = new T.BufferGeometry(), p = new Float32Array(n * 3), t = new Float32Array(n * 4), L = new Float32Array(n), M = new Float32Array(n * 2), e = {}; if (!c.sb) { c.sb = Array.from(c.s); for (let k = 0; k < c.n; k++) if (c.sb[k] === 5) c.sb[k] = k ? c.sb[k - 1] : 3; } const RB = Math.max(1, Math.round(4.5 / c.ds)); const ox = c.x[i0], oz = c.z[i0], N3 = new Float32Array(n * 3);
  for (let s = 0; s <= q; s++) { const pp = a + (b - a) * s / q; c.em(pp, e); const nx = -e.tz, nz = e.tx, w = e.w, bl = c.bl, ii = e.i; let La = c.sb[ii], Lb = La, wb = 0, lm = 0; for (let k = -6; k <= 6; k++) lm += c.lama[Math.min(c.n - 1, Math.max(0, Math.round(pp) + k))] / 13; /* troca de piso: 9 m de mistura em vez de um corte reto */ for (let k = Math.max(0, ii - RB); k <= Math.min(c.n - 2, ii + RB); k++) if (c.sb[k] !== c.sb[k + 1] && Math.abs(pp - k - .5) <= RB) { La = c.sb[k]; Lb = c.sb[k + 1]; wb = (pp - k - .5) / RB * .5 + .5; break; }
    for (let k = 0; k < K; k++) { const u = c.pista ? OFX[k] : -1 + 2 * k / (K - 1), R = w + bl, d = c.pista ? (Math.abs(u) <= .5 ? u / .5 * w : Math.sign(u) * (w + (Math.abs(u) - .5) / .5 * bl)) : (k === 0 || k === K - 1 ? Math.sign(u) * R : k === 1 || k === K - 2 ? Math.sign(u) * (w + bl * .35) : (k - (K - 1) / 2) / ((K - 5) / 2) * w), x = e.x + nx * d, z = e.z + nz * d, j = s * K + k; let y = altura(x, z, res); if (c.esc[ii] && Math.abs(d) < w + .4) y -= .32; if (k === 0 || k === K - 1) y -= .22; p[j * 3] = x - ox; p[j * 3 + 1] = y; p[j * 3 + 2] = z - oz; const ad = Math.abs(d); t[j * 4] = ad <= w ? 1 : Math.max(0, 1 - (ad - w) / (bl * .62)); t[j * 4 + 1] = lm; t[j * 4 + 2] = d / w; L[j] = La; M[j * 2] = Lb; M[j * 2 + 1] = wb; altura(x - .2, z); const e2 = .22, hx = altura(x - e2, z) - altura(x + e2, z), hz = altura(x, z - e2) - altura(x, z + e2), l = Math.hypot(hx, 2 * e2, hz); N3[j * 3] = hx / l; N3[j * 3 + 1] = 2 * e2 / l; N3[j * 3 + 2] = hz / l; } }
  const I = []; for (let s = 0; s < q; s++) for (let k = 0; k < K - 1; k++) { const v = s * K + k; I.push(v, v + 1, v + K, v + 1, v + K + 1, v + K); }
  g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(N3, 3)); g.setAttribute('aT', new T.BufferAttribute(t, 4)); g.setAttribute('aL', new T.BufferAttribute(L, 1)); g.setAttribute('aM', new T.BufferAttribute(M, 2)); g.setIndex(I); g.computeBoundingSphere(); const m = new T.Mesh(g, matF); m.receiveShadow = true; m.position.set(ox, 0, oz); m.updateMatrix(); m.updateMatrixWorld(true); m.matrixAutoUpdate = false; m.renderOrder = c.pista ? 2 : 1; return m;
}
export class Terreno extends T.Group {
  constructor() { super(); this.nos = new Map(); this.fit = new Map(); this.fila = []; this.fator = 1.75; this.alcF = 190; this.alcE = 420; this.seg = []; this.gambiarra = null;
    for (const c of caminhos) { const m = c.pista ? 40 : 14; for (let i = 0; i < c.n - 1; i += m) { const j = Math.min(c.n - 1, i + m), k = (i + j) >> 1; this.seg.push({ c, i, j, x: c.x[k], z: c.z[k], id: c.ci + ':' + i }); } } }
  /* orc: ms por quadro; Infinity na carga */
  atualizar(cx, cy, cz, orc = 3) {
    const quer = new Map(), F = this.fator; const rec = (x, z, t) => { const dx = Math.max(x - cx, 0, cx - x - t), dz = Math.max(z - cz, 0, cz - z - t), h = relevoRapido(x + t / 2, z + t / 2), dy = Math.max(0, Math.abs(cy - h) - t * .5), d = Math.hypot(dx, dz, dy); if (t > 32 && d < t * F * .5 + 12) { const q = t / 2; const f = [[x, z], [x + q, z], [x, z + q], [x + q, z + q]]; for (const [a, b] of f) rec(a, b, q); } else quer.set(x + ',' + z + ',' + t, [x, z, t, d]); }; rec(0, 0, M.L);
    const t0 = performance.now(); const falta = []; for (const [k, v] of quer) if (!this.nos.has(k)) falta.push([v[3], k, v]); falta.sort((a, b) => a[0] - b[0]); let feito = 0;
    for (const [, k, v] of falta) { if (performance.now() - t0 > orc && feito) break; const m = noMesh(v[0], v[1], v[2]); this.add(m); this.nos.set(k, m); feito++; }
    const comp = feito === falta.length; if (comp) { for (const [k, m] of this.nos) if (!quer.has(k)) { this.remove(m); this.nos.delete(k); livres.push(m); } } else for (const [k, m] of this.nos) if (!quer.has(k)) { // só remove se já coberto pelos filhos/pai
      const [x, z, t] = k.split(',').map(Number); let ok = true; for (const [q, v] of quer) if (v[0] < x + t && v[0] + v[2] > x && v[1] < z + t && v[1] + v[2] > z && !this.nos.has(q)) { ok = false; break; } if (ok) { this.remove(m); this.nos.delete(k); livres.push(m); } }
    // fitas
    const fF = []; for (const s of this.seg) { const d = Math.hypot(s.x - cx, s.z - cz), al = s.c.pista ? this.alcF : this.alcE; if (d < al) { if (!this.fit.has(s.id)) fF.push([d, s]); } else if (d > al * 1.12 && this.fit.has(s.id)) { const m = this.fit.get(s.id); this.remove(m); m.geometry.dispose(); this.fit.delete(s.id); } }
    fF.sort((a, b) => a[0] - b[0]); for (const [, s] of fF) { if (performance.now() - t0 > orc * 1.5 && feito) break; feito++; const m = fita(s.c, s.i, s.j); this.add(m); this.fit.set(s.id, m); }
    return comp && (!fF.length || orc === Infinity);
  }
}
