#!/usr/bin/env python3
"""Sicherheitszeichen nach ISO 7010 (Ordner zeichen/, SVG) in kurze
Polygonlisten fuer Rettungsplan umrechnen.

Jedes Zeichen wird zu einem Chunk aus Bytes:
    Anzahl der Flaechen, dann je Flaeche
    Farbe (COLOR_...), Punktzahl (low, high), Punkte x, y  (0 ... 240)
Flaechen mit Loechern sind ein einziger Linienzug, der ueber "Bruecken"
zu den Loechern und zurueck laeuft; mit der Gerade-ungerade-Regel
(RFR_ODD_EVEN) gefuellt ergibt das genau die richtige Flaeche.

Erzeugt Rettungsplan/gzeich.goh und icon/zeichen.png.
Aufruf:  python3 make_zeichen.py      (braucht svgelements, shapely, Pillow)"""
import glob, os
from svgelements import SVG, Shape, Path, Close, Move, Line
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, GeometryCollection
from shapely.ops import unary_union, polygonize
from shapely.affinity import affine_transform
from PIL import Image, ImageDraw

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
N = 240                                 # Kantenlaenge des Rasters
# Name -> Nummer und Farbe, wie in gobj.goh
COL = {'COLOR_WHITE': (255, 255, 255), 'COLOR_BLACK_PLAN': (0, 0, 0), 'COLOR_SAFETY_GREEN': (0, 132, 80),
       'COLOR_SAFETY_RED': (190, 25, 30), 'COLOR_SAFETY_BLUE': (0, 83, 155), 'COLOR_SAFETY_YELLOW': (249, 200, 0)}
# Reihenfolge wie in gsym.goh
ORDER = ('E001 E002 E003 E004 E007 E009 E010 E011 E012 E013 E016 E017 E024 E060 '
         'F001 F002 F003 F004 F005 F006 F016 P003 P011 P020 '
         'W001 W012 W021 W028 W029 W003 W009 W023 ARR ARF YOU').split()


def color(c):
    """naechste Sicherheitsfarbe"""
    r, g, b = c.red, c.green, c.blue
    if max(r, g, b) - min(r, g, b) < 40:
        return 'COLOR_WHITE' if r > 128 else 'COLOR_BLACK_PLAN'
    if r > 180 and g > 120 and b < 120:
        return 'COLOR_SAFETY_YELLOW'
    if r > g and r > b:
        return 'COLOR_SAFETY_RED'
    return 'COLOR_SAFETY_GREEN' if g > b else 'COLOR_SAFETY_BLUE'


def contours(path):
    """Kurven in kurze Strecken aufloesen"""
    out = []
    for sub in Path(path).as_subpaths():
        pts = []
        for seg in Path(sub):
            if isinstance(seg, Move):
                pts.append((seg.end.x, seg.end.y))
            elif isinstance(seg, (Line, Close)):
                if seg.end is not None:
                    pts.append((seg.end.x, seg.end.y))
            else:
                for i in range(1, 25):
                    p = seg.point(i / 24)
                    pts.append((p.x, p.y))
        if len(pts) > 1:
            out.append(pts)
    return out


def winding(pt, cs):
    n = 0
    x, y = pt
    for c in cs:
        for (x0, y0), (x1, y1) in zip(c, c[1:] + c[:1]):
            if (y0 <= y) != (y1 <= y):
                if x0 + (y - y0) * (x1 - x0) / (y1 - y0) > x:
                    n += 1 if y1 > y0 else -1
    return n


def fill_area(cs, evenodd):
    lines = [LineString(c + c[:1]) for c in cs if len(c) > 2]
    if not lines:
        return Polygon()
    keep = []
    for f in polygonize(unary_union(lines)):
        p = f.representative_point()
        w = winding((p.x, p.y), cs)
        if (w % 2) if evenodd else w:
            keep.append(f)
    return unary_union(keep)


def polys(g):
    if isinstance(g, Polygon):
        return [] if g.is_empty else [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)):
        return [p for q in g.geoms for p in polys(q)]
    return []


def load(name):
    """[(Farbe, Flaeche)], unten zuerst; Raster 0..N, y nach unten"""
    svg = SVG.parse(os.path.join(root, 'zeichen', name + '.svg'), reify=True)
    lay = []
    for e in svg.elements():
        if not isinstance(e, Shape) or e.values.get('display') == 'none':
            continue
        cs = contours(e)
        rule = (e.values.get('fill-rule') or '') + (e.values.get('style') or '')
        if e.fill is not None and e.fill.value is not None and e.fill.alpha:
            g = fill_area(cs, 'evenodd' in rule)
            if not g.is_empty:
                lay.append((color(e.fill), g))
        if e.stroke is not None and e.stroke.value is not None and e.stroke_width:
            w = e.implicit_stroke_width if hasattr(e, 'implicit_stroke_width') else e.stroke_width
            closed = any(isinstance(s, Close) for s in Path(e))
            g = unary_union([LineString(c + (c[:1] if closed else [])).buffer(
                w / 2, join_style=1 if closed else 2, cap_style=2) for c in cs])
            lay.append((color(e.stroke), g))
    x0, y0, x1, y1 = unary_union([g for _, g in lay]).bounds
    s = N / max(x1 - x0, y1 - y0)
    lay = [(c, affine_transform(g, [s, 0, 0, s, -x0 * s, -y0 * s])) for c, g in lay]
    return lay, round((x1 - x0) * s), round((y1 - y0) * s)


def own(name):
    """eigene Zeichen: Richtungspfeile und Standort des Betrachters"""
    sq = Polygon([(0, 0), (N, 0), (N, N), (0, N)])
    if name == 'YOU':
        return [('COLOR_SAFETY_BLUE', Point(N / 2, N / 2).buffer(N / 2, 12))], N, N
    c = {'ARR': 'COLOR_SAFETY_GREEN', 'ARF': 'COLOR_SAFETY_RED'}[name]
    inner = Polygon([(6, 6), (N - 6, 6), (N - 6, N - 6), (6, N - 6)])
    arrow = Polygon([(206, 120), (126, 40), (82, 40), (144, 102), (34, 102),
                     (34, 138), (144, 138), (82, 200), (126, 200)])
    return [('COLOR_WHITE', sq), (c, inner), ('COLOR_WHITE', arrow)], N, N


def string(p):
    """Aussenring und Loecher zu einem Linienzug verbinden"""
    rings = []
    for r in [p.exterior] + list(p.interiors):
        q = [(min(N, max(0, round(x))), min(N, max(0, round(y)))) for x, y in r.coords[:-1]]
        q = [a for i, a in enumerate(q) if a != q[i - 1]]
        if len(q) > 2:
            rings.append(q)
    if not rings:
        return []
    out = []
    for r in rings:
        out += r + r[:1]
    for r in reversed(rings[:-1]):
        out.append(r[0])
    return out


def main():
    txt = ['/* Erzeugt von tools/make_zeichen.py aus zeichen/*.svg (ISO 7010)\n'
           ' * Aufbau: Anzahl Flaechen, je Flaeche Farbe, Punktzahl (low, high),\n'
           ' * Punkte x,y im Raster 0..240 */\n\n']
    sheet = Image.new('RGB', (8 * 130, ((len(ORDER) + 7) // 8) * 130), (225, 225, 225))
    part = 0
    size = 99999
    most = 0
    for k, name in enumerate(ORDER):
        lay, w, h = own(name) if name in ('ARR', 'ARF', 'YOU') else load(name)
        data, n = [], 0
        img = Image.new('RGB', (N * 2, N * 2), (225, 225, 225))
        d = ImageDraw.Draw(img)
        for c, g in lay:
            for p in polys(g.simplify(0.45)):
                if p.area < 6:
                    continue
                s = string(p)
                if not s:
                    continue
                n += 1
                most = max(most, len(s))
                data += [c, len(s) & 255, len(s) >> 8] + [v for xy in s for v in xy]
                m = Image.new('1', img.size)        # Kontrolle mit denselben Punkten
                ex = [(x * 2, y * 2) for x, y in s]
                ImageDraw.Draw(m).polygon(ex, fill=1)
                img.paste(COL[c], mask=m)
        if size + len(data) > 7000:                 # Resourcen klein halten
            if part:
                txt.append('@end SignData%d;\n\n' % part)
            part += 1
            size = 0
            txt.append('@start SignData%d, data;\n' % part)
        size += len(data)
        vals = [str(n)] + [str(v) for v in data]
        rows = [', '.join(vals[i:i + 20]) for i in range(0, len(vals), 20)]
        txt.append('@chunk byte Z%s[] = {\n  %s\n};\n' % (name, ',\n  '.join(rows)))
        im = img.resize((120, 120), Image.LANCZOS)
        sheet.paste(im, (k % 8 * 130 + 5, k // 8 * 130 + 5))
        print(name, w, h, n, 'Flaechen', len(data), 'Byte')
    txt.append('@end SignData%d;\n' % part)
    open(os.path.join(root, 'Rettungsplan', 'gzeich.goh'), 'w').write(''.join(txt))
    sheet.save(os.path.join(root, 'icon', 'zeichen.png'))
    print('Teile:', part)
    print('groesste Punktzahl:', most)


main()
