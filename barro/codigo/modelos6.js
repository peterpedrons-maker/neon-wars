// Peças da leva 1 do bestiário: a faca de amarras e a corda do escaler (Matias), a mão e o véu da Santa.
export function poe6({ ARMA, FAZ, h }) {
  const { M4, mt, malha, cabo, reta, elipse, colarF, Forma } = h;
  Object.assign(ARMA, {
    amarras: () => reta({ L: .33, w: .023, e: .006, lam: 'aco', met: 'ferrugem', cl: [1.05, 1.05, 1.08], cm: [1.1, .95, .85], g: .030, curva: .11, punho: [-.09, .035], cab: 'corda', ponta: .13 }),
    // a mão que ela erguia para abençoar, quebrada no pulso e presa num cabo de picareta
    maosanta() { const H = new Forma(), C = new Forma(), G = new Forma(), s = 'salchao'; C.torno([[0, -.20], [.024, -.195], [.019, -.14], [.0175, .22], [.022, .32], [0, .33]], 8, 'tabua2', null, 0, .8); cabo(C, -.14, .08, .0205, 'corda');
      H.torno([[0, .42], [.036, .425], [.040, .46], [.036, .50], [.044, .54]], 9, s, null, 0, 1); H.torno([[.044, 0], [.060, .05], [.064, .10], [.052, .135], [0, .145]], 10, s, new M4().makeTranslation(0, .535, 0).multiply(new M4().makeScale(.52, 1, 1.05)), 0, 1);
      const dedo = (z, y, L, a, b, R = .0165) => { const A = mt(0, y, z, b, 0, a); H.torno([[R, -.02], [R * 1.05, L * .45], [R * .86, L * .52], [R * .9, L * .9], [0, L]], 7, s, A, 0, 1); }; dedo(-.044, .655, .125, .05, -.10); dedo(-.015, .670, .145, .02, -.02); dedo(.016, .662, .075, .75, .04); dedo(.044, .645, .060, .85, .12, .0145); dedo(-.058, .585, .095, .10, -.95, .0185);
      for (const y of [.235, .285]) G.torno([[.046, -.012], [.060, 0], [.046, .012]], 8, 'corda', mt(0, y, 0, .1), 0, 2); for (let i = 0; i < H.P.length; i += 3) { H.P[i] *= 1.35; H.P[i + 1] = .26 + (H.P[i + 1] - .44) * 1.35; H.P[i + 2] *= 1.35; } return [malha(H, { esp: .7, cor: [1.35, 1.42, 1.5] }), malha(C, { cor: [1.05, .95, .85] }), malha(G, { cor: [1.1, 1, .9] })]; } });
  Object.assign(FAZ, {
    veusal() { const F = new Forma(), G = new Forma(); elipse([[.315, -.40], [.265, -.22], [.220, .0], [.185, .13], [.115, .21], [0, .235]], 1.10, 'salchao', 16, F, null, 2); for (let k = 0; k < 9; k++) { const a = k / 9 * 6.283 + .2, R = .285; G.torno([[.011, 0], [.014, -.05 - (k % 3) * .025], [0, -.10 - (k % 3) * .04]], 5, 'cristal', mt(Math.sin(a) * R, -.385, Math.cos(a) * R * 1.1), 0, 1); } return [malha(F, { duplo: 1, esp: .4, cor: [1.25, 1.32, 1.42] }), malha(G, { duplo: 1, esp: 1.4, cor: [1.2, 1.4, 1.5], brilho: .25 })]; },
    cordao: () => colarF('corda', () => { const F = new Forma(), G = new Forma(); F.torno([[.046, -.012], [.056, 0], [.046, .012], [.036, 0], [.046, -.012]], 12, 'ferrugem', mt(0, -.245, 0, 1.57), 0, 2); for (const [y, k] of [[-.17, .030], [-.195, .026]]) G.torno([[k * .7, -.012], [k, 0], [k * .7, .012]], 8, 'corda', mt(0, y, 0, .3), 0, 2); return [malha(F, { esp: 1.1, cor: [1.4, 1.2, 1.05] }), malha(G, { cor: [1.2, 1.1, .95] })]; }) });
}
