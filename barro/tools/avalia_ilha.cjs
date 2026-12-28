// BICHO ILHADO: a partir de onde cada inimigo mora, quanto chão ele alcança com os próprios passos (mesma função que ele usa para andar)? Menos de 6 m2 = nasceu em cima de pedra ou preso num canto.
// node avalia_ilha.cjs [parte/total] [tipos] [porta]
const { chromium } = require('playwright'); (async () => {
  const [pt = '0/1', tipos = '', po = 8770] = process.argv.slice(2), [pi, pn] = pt.split('/').map(Number);
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 160, height: 90 } }); p.on('pageerror', e => console.log('ERRO', e.message));
  await p.addInitScript({ path: __dirname + '/leve.js' }); await p.goto('http://localhost:' + po + '/index.html?dbg&foto&rapido&semcena&semvista&deus'); await p.waitForFunction('window.pronto', null, { timeout: 60000 });
  const L = await p.evaluate(([pi, pn, tipos]) => {
    window.requestAnimationFrame = () => 0; J.manual = 1; const T = tipos ? tipos.split(',') : null, o = []; let nt = 0;
    jg.comeca({ v: 2, lc: 1, at: { forca: 6, vigor: 6, folego: 5, saber: 4 }, eq: { arma: 'espada' }, itens: { espada: 1 }, feit: '', nv: 3, vida: 999, mag: 9, qt: {}, concha: 0, conchas: {}, mel: {}, ent: 1, desab: 1, mare: 1, h: { d: {}, cen: {} } });
    BICHOS.forEach((m, i) => {
      if (i % pn !== pi || m.hp <= 0 || !m.anda || m.voa || ['canario', 'polvo', 'moreia', 'mare3', 'sanguessuga', 'centopeia'].includes(m.tipo) || T && !T.includes(m.tipo)) return; nt++;
      const G = .5, vis = new Set(['0,0']), q = [[0, 0, m.x, m.y, m.z]], s0 = [m.x, m.y, m.z], x0 = m.x, z0 = m.z; let n = 0;
      while (q.length && n < 60) { const [a, c, x, y, z] = q.shift(); n++; for (const [da, dc] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = (a + da) + ',' + (c + dc); if (vis.has(k)) continue; const tx = x0 + (a + da) * G, tz = z0 + (c + dc) * G; m.x = x; m.y = y; m.z = z; for (let t = 0; t < 12; t++) { const dx = tx - m.x, dz = tz - m.z, l = Math.hypot(dx, dz); if (l < .1) break; m.anda(dx / l, dz / l, 1 / 30, Math.min(2.2, l * 30)); } if (Math.hypot(m.x - tx, m.z - tz) < .2) { vis.add(k); q.push([a + da, c + dc, m.x, m.y, m.z]); } } }
      [m.x, m.y, m.z] = s0; if (n < 24) o.push(i + ' ' + m.tipo + ' ' + s0.map(v => v.toFixed(1)).join(',') + ' alcança só ' + (n * G * G).toFixed(1) + ' m2');
    }); return [nt, o];
  }, [pi, pn, tipos]); console.log(L[1].join('\n') || 'nenhum ilhado'); console.log('medidos ' + L[0]); await b.close();
})();
