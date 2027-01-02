#!/usr/bin/env python3
"""Thu vien ve hinh SVG dung chung. Cac file ve_hinh_cXX.py import tu day."""
import re, os
from html import escape
OUT = os.path.dirname(os.path.abspath(__file__))
INK, BLUE, RED, GREEN, GRAY = '#1f2933', '#1d5fa8', '#b3261e', '#2e7d32', '#6b7785'
FB, FY, FG, FR = '#e8f1fb', '#fff4d6', '#e6f4ea', '#fdeaea'

class Fig:
    def __init__(s, name, w, h, title):
        s.name, s.w, s.h, s.title, s.e = name, w, h, title, []
    def add(s, x): s.e.append(x)
    def text(s, x, y, t, a='middle', size=15, fill=INK, bold=False):
        """Ho tro chi so: t_{cq}, q^{+}. y la duong giua dong chu."""
        out, back = '', 0
        for m in re.finditer(r'_\{(.*?)\}|\^\{(.*?)\}|((?:(?![_^]\{).)+)', t):
            if m[3] is not None:
                out += f'<tspan dy="{back}">{escape(m[3])}</tspan>'; back = 0
            else:
                d = 4 if m[1] is not None else -6
                out += f'<tspan dy="{back + d}" font-size="{size*.75:.0f}">{escape(m[1] or m[2])}</tspan>'; back = -d
        s.add(f'<text x="{x}" y="{y + size*.35:.1f}" text-anchor="{a}" font-size="{size}" fill="{fill}"'
              + (' font-weight="bold"' if bold else '') + f'>{out}</text>')
    def line(s, *p, arrow=False, both=False, dash=False, color=INK, w=1.8):
        d = ' '.join(f'{x},{y}' for x, y in p)
        s.add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}"'
              + (f' marker-end="url(#a{color[1:]})"' if arrow or both else '')
              + (f' marker-start="url(#a{color[1:]})"' if both else '')
              + (' stroke-dasharray="5 4"' if dash else '') + '/>')
    def curve(s, d, color=INK):
        s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8" marker-end="url(#a{color[1:]})"/>')
    def box(s, x, y, w, h, t='', fill=FB, size=15, r=4, stroke=INK):
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
        ls = t.split('\n')
        for i, l in enumerate(ls):
            if l: s.text(x + w/2, y + h/2 + (i - (len(ls)-1)/2)*size*1.3, l, size=size)
    def dot(s, x, y): s.add(f'<circle cx="{x}" cy="{y}" r="3.8" fill="{INK}"/>')
    def ff(s, x, y, w, h, t, fill=FY):
        s.box(x, y, w, h, t, fill)
        c = x + w/2
        s.add(f'<polyline points="{c-8},{y+h} {c},{y+h-11} {c+8},{y+h}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    def mux(s, x, y, w, h, labels=('0', '1')):
        s.add(f'<polygon points="{x},{y} {x+w},{y+18} {x+w},{y+h-18} {x},{y+h}" fill="{FG}" stroke="{INK}" stroke-width="1.8"/>')
        for i, l in enumerate(labels): s.text(x + 10, y + h*(i*2+1)/(2*len(labels)), l, size=13)
    def state(s, x, y, t, sub=None, r=38):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{FB}" stroke="{INK}" stroke-width="1.8"/>')
        s.text(x, y - (9 if sub else 0), t, bold=True)
        if sub: s.text(x, y + 12, sub, size=13)
    def dim(s, x1, x2, y, t, color=BLUE, ty=-14):
        s.line((x1, y), (x2, y), both=True, color=color, w=1.5); s.text((x1+x2)/2, y + ty, t, fill=color, size=14)
    def save(s):
        mk = ''.join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                     f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in (INK, BLUE, RED, GREEN, GRAY))
        open(f'{OUT}/{s.name}.svg', 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" '
            f'font-family="\'DejaVu Sans\', \'Noto Sans\', Arial, sans-serif"><title>{escape(s.title)}</title><defs>{mk}</defs>'
            f'<rect width="{s.w}" height="{s.h}" fill="#ffffff"/>' + '\n'.join(s.e) + '</svg>\n')

    def bus(s, y, x0, w, vals, fill=FB, h=14):
        """Dang song bus: cac gia tri lien tiep bang nhau duoc gop."""
        i = 0
        while i < len(vals):
            j = i
            while j < len(vals) and vals[j] == vals[i]: j += 1
            a, b = x0 + w*i, x0 + w*j
            s.add(f'<polygon points="{a},{y} {a+6},{y-h} {b-6},{y-h} {b},{y} {b-6},{y+h} {a+6},{y+h}" fill="{fill}" stroke="{INK}" stroke-width="1.6"/>')
            s.text((a+b)/2, y, str(vals[i])); i = j
    def wave(s, y, x0, w, vals, color=INK, h=14):
        pts = []
        for i, v in enumerate(vals):
            yy = y - h if v else y + h
            pts += [(x0 + w*i, yy), (x0 + w*(i+1), yy)]
        s.line(*pts, color=color, w=2)
    def clock(s, y, x0, w, n, h=14):
        pts = [(x0, y + h)]
        for i in range(n): pts += [(x0+w*i, y+h), (x0+w*i, y-h), (x0+w*(i+.5), y-h), (x0+w*(i+.5), y+h)]
        s.line(*pts, (x0 + w*n, y + h))
    def group(s, x, y, w, h, color):
        """Khung khoanh nhom (bia Karnaugh) hoac khung nhan manh."""
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-width="2.6"/>')
    def gate(s, x, y, kind, fill=FB):
        """Cong logic cao 44, dau vao tai y+12 va y+32 (NOT: y+22). Tra ve toa do x cua dau ra (y+22)."""
        st = f'fill="{fill}" stroke="{INK}" stroke-width="1.8"'
        base = {'NAND': 'AND', 'NOR': 'OR', 'XNOR': 'XOR'}.get(kind, kind)
        if base == 'AND': d, e = f'M{x},{y} h28 a22,22 0 0 1 0,44 h-28 z', x + 50
        elif base == 'NOT': d, e = f'M{x},{y+2} L{x+36},{y+22} L{x},{y+42} z', x + 36
        else: d, e = f'M{x},{y} c20,0 38,4 52,22 c-14,18 -32,22 -52,22 q14,-22 0,-44 z', x + 52
        s.add(f'<path d="{d}" {st}/>')
        if base == 'XOR': s.add(f'<path d="M{x-8},{y} q14,22 0,44" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        if kind in ('NOT', 'NAND', 'NOR', 'XNOR'):
            s.add(f'<circle cx="{e+5}" cy="{y+22}" r="5" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'); e += 10
        return e
    def cells(s, x, y, w, h, vals, fill=FB, size=15):
        """Mot hang o ke nhau. fill la mot mau hoac danh sach mau."""
        for i, v in enumerate(vals):
            s.box(x + w*i, y, w, h, str(v), fill if isinstance(fill, str) else fill[i], size, 0)
    def ticks(s, x0, w, n, y=14):
        s.text(12, y, 'chu kỳ', 'start', 12, GRAY)
        for i in range(n): s.text(x0 + w*(i+.5), y, str(i), size=12, fill=GRAY)
