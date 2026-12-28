// OS BICHOS ANDAM? Cada inimigo, no lugar onde mora, tenta andar em 16 direções por meio segundo com a velocidade dele.
// Mede só as direções livres (chão na frente, sem parede no caminho) e acusa quem anda menos de 70% do que devia.
// (Os eremitas ficaram semanas presos: a bola que mede a parede encostava no próprio chão torto, e nenhum teste via.)
// node avalia_anda.cjs [parte/total] [tipos] [porta]
const { chromium } = require('playwright'); (async () => {
  const [pt = '0/1', tipos = '', po = 8770] = process.argv.slice(2), [pi, pn] = pt.split('/').map(Number);
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 160, height: 90 } }); p.on('pageerror', e => console.log('ERRO', e.message));
  await p.addInitScript({ path: __dirname + '/leve.js' }); await p.goto('http://localhost:' + po + '/index.html?dbg&foto&rapido&semcena&semvista&deus'); await p.waitForFunction('window.pronto', null, { timeout: 60000 });
  const R = await p.evaluate(async ([pi, pn, tipos]) => {
    window.requestAnimationFrame = () => 0; J.manual = 1; const T = tipos ? tipos.split(',') : null, por = {};
    jg.comeca({ v: 2, lc: 1, at: { forca: 6, vigor: 6, folego: 5, saber: 4 }, eq: { arma: 'espada' }, itens: { espada: 1 }, feit: '', nv: 3, vida: 999, mag: 9, qt: {}, concha: 0, conchas: {}, mel: {}, ent: 1, desab: 1, mare: 1, h: { d: {}, cen: {} } });
    const L = BICHOS.filter((m, i) => m.hp > 0 && i % pn === pi && (!T || T.includes(m.tipo))); let nada = 0;
    for (const m of L) {
      const x0 = m.x, z0 = m.z, y0 = m.y, vel = m.vel || 1.6, dist = vel * .5; if (!m.anda || m.voa || m.tipo === 'canario') continue; /* o canário vive na gaiola */ let s = 0, n = 0;
      for (let a = 0; a < 16; a++) {
        const dx = Math.sin(a * .3927), dz = Math.cos(a * .3927); let ok = 1, py = y0; const rr = Math.max(m.rc || .4, .62);
        for (let k = 1; k <= 6 && ok; k++) { const q = (dist + rr) * k / 6, h = jg.piso(x0 + dx * q, py, z0 + dz * q, .15, .5, 1.2); if (h === null || Math.abs(h - py) > .28) ok = 0; else py = h; }
        for (const l of [-rr, 0, rr]) if (ok && jg.raio(x0 + dz * l, y0 + .75, z0 - dx * l, dx, 0, dz, dist + rr + .1) < dist + rr) ok = 0;
        if (!ok) continue; m.x = x0; m.z = z0; m.y = y0; for (let t = 0; t < 30; t++) m.anda(dx, dz, 1 / 60, vel); s += Math.max(0, (m.x - x0) * dx + (m.z - z0) * dz) / dist; n++;
      }
      m.x = x0; m.z = z0; m.y = y0; if (n < 2) { nada++; continue; } const q = por[m.tipo] ||= { n: 0, s: 0, ruim: [] }; q.n++; q.s += s / n; if (s / n < .7) q.ruim.push([x0.toFixed(0), y0.toFixed(0), z0.toFixed(0), Math.round(s / n * 100) + '%'].join(','));
    }
    return [por, nada];
  }, [pi, pn, tipos]);
  let mal = 0; for (const [k, q] of Object.entries(R[0]).sort((a, b) => a[1].s / a[1].n - b[1].s / b[1].n)) { if (q.ruim.length) mal++; console.log((q.ruim.length ? 'MAL ' : 'ok  ') + k.padEnd(12) + ' ' + q.n + ' bichos, média ' + Math.round(q.s / q.n * 100) + '%' + (q.ruim.length ? '  presos: ' + q.ruim.length + '  ' + q.ruim.slice(0, 5).join('  ') : '')); }
  console.log(mal ? 'MAL ' + mal + ' tipos' : 'TUDO ANDA', '(sem espaço livre para medir: ' + R[1] + ')'); await b.close();
})();
