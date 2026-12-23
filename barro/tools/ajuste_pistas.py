"""Pós-processo de mundo.json: abre grampos fechados demais (raio < 5,5 m). Rodar depois de mundo.py.  uso: ajuste_pistas.py <assets>"""
import json, sys, numpy as np
P = sys.argv[1] + '/mundo.json'; J = json.load(open(P))
def raio(x, z, w=4):
    a = np.arctan2(z[w:-w] - z[:-2*w], x[w:-w] - x[:-2*w]); b = np.arctan2(z[2*w:] - z[w:-w], x[2*w:] - x[w:-w]); d = np.abs(np.arctan2(np.sin(b - a), np.cos(b - a))); l = (np.hypot(x[w:-w] - x[:-2*w], z[w:-w] - z[:-2*w]) + np.hypot(x[2*w:] - x[w:-w], z[2*w:] - z[w:-w])) / 2; r = np.full(len(x), 1e3); r[w:-w] = l / np.maximum(d, 1e-6); return r
for k, c in J['pistas'].items():
    x, z = np.array(c['x']), np.array(c['z']); x0, z0 = x.copy(), z.copy(); alvo = 4.6 if k == 'santos' else 5.6
    for it in range(400):
        r = raio(x, z); m = r < alvo
        if not m.any(): break
        w = np.convolve(m, np.ones(17), 'same').clip(0, 1) * np.convolve(m, np.hanning(33), 'same').clip(0, 1); w[:4] = w[-4:] = 0
        for a in (x, z): a[1:-1] += w[1:-1] * .5 * ((a[:-2] + a[2:]) / 2 - a[1:-1])
        # redistribui os pontos ao longo da curva para não embolar
        s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
    s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; u = np.linspace(0, s[-1], len(x)); y, b = np.array(c['y']), np.array(c['b'])
    f = np.interp(u, s, np.arange(len(x)));  X, Z = np.interp(u, s, x), np.interp(u, s, z)
    def rs(a): return np.interp(f, np.arange(len(x)), a)
    if it: c['x'], c['z'], c['y'], c['w'], c['k'], c['r'], c['b'] = [[round(float(v), 3) for v in a] for a in (X, Z, rs(c['y']), rs(c['w']), rs(c['k']), rs(c['r']), rs(b))]; inv = np.interp(np.arange(len(x)), f, np.arange(len(x))); c['s'] = [int(c['s'][min(len(x) - 1, int(round(v)))]) for v in f]; c['f'] = [[t, int(round(inv[i])), n, h] for t, i, n, h in c['f']]
    print(k, 'iter', it, 'raio min', round(float(raio(X, Z).min()), 1), 'desloc', round(float(np.hypot(x - x0, z - z0).max()), 1), 'comp', round(float(s[-1])))
json.dump(J, open(P, 'w'), separators=(',', ':'))
