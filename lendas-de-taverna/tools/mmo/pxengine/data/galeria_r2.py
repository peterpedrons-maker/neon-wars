"""galeria de conferencia: galeria_r2.py saida.png [chaves...]  (frente/lado/costas, parado e ataque)"""
import sys
from PIL import Image
import chibi as C
from r2_units import R2C
out = sys.argv[1]; keys = sys.argv[2:] or list(R2C)
cells = []
for k in keys:
    ap = R2C[k]
    for v in ('down', 'right', 'up'):
        if ap['cls'] == 'archer':
            import export_atlas as X; f = C.anim(v, 'walk', 'archer', X.archer_ps('idle', v), ap, dense=1)[0][0]
        else: f = C.anim(v, 'idle', ap['cls'], None, ap, dense=1)[0][0]
        cells.append(f.crop(f.getbbox()))
CW = max(c.width for c in cells) + 6; CH = max(c.height for c in cells) + 6; n = 6
S = Image.new('RGBA', (CW * n, CH * ((len(cells) + n - 1) // n)), (150, 128, 96, 255))
for i, c in enumerate(cells): S.alpha_composite(c, ((i % n) * CW + (CW - c.width) // 2, (i // n) * CH + CH - 3 - c.height))
S = S.resize((S.width * 2, S.height * 2), Image.NEAREST); S.save(out); print(S.size)
