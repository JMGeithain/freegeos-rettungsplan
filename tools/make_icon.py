#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole von Rettungsplan, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: ein Fluchtplan mit gruener Kopfleiste, hellgruenem Flur,
Pfeil ins Freie, blauem Standort und rotem Loeschgeraet.
Dokumentsymbol: derselbe Plan kleiner auf einem Blatt mit Eselsohr und
zwei Blaettern dahinter.
Werkzeuge (GTool...) und Knoepfe mit Auswahl (GPick...): 19x15-Bilder, unten als Zeichenbild (ein Buchstabe je Punkt).

Erzeugt Rettungsplan/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BROWN, LGRAY, DGRAY, LBLUE, LCYAN, YELLOW, WHITE = 0, 6, 7, 8, 9, 11, 14, 15
BLUE, GREEN, RED, LGREEN = 1, 2, 4, 10


def new(w, h):
    return [[T] * w for _ in range(h)]


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


def plan(img, x0, y0, w, h, t, head):
    """Rettungsplan in das Feld x0,y0,w,h: gruene Kopfleiste, Flur mit
    Fluchtweg und Pfeil, blauer Standort, rotes Zeichen; t = Wanddicke,
    head = Hoehe der Kopfleiste"""
    x1, y1 = x0 + w, y0 + h
    rect(img, x0, y0, x1, y1, BLACK)
    rect(img, x0 + 1, y0 + 1, x1 - 1, y0 + head, GREEN)
    if head > 3:                                  # angedeutete Ueberschrift
        m = (head + 1) // 2
        rect(img, x0 + w // 5, y0 + m, x1 - w // 5, y0 + m + max(1, head // 4), WHITE)
    g0 = y0 + head
    rect(img, x0 + 1, g0, x1 - 1, y1 - 1, WHITE)
    a, b, c, d = x0 + 2, g0 + (2 if head > 3 else 1), x1 - 2, y1 - (3 if head > 3 else 2)
    rect(img, a, b, c, d, BLACK)
    rect(img, a + t, b + t, c - t, d - t, WHITE)
    fh = max(3, (d - b) * 36 // 100)              # Flur in der Mitte
    f0 = b + (d - b - fh) // 2
    rect(img, a + t, f0 - 1, c - t, f0 + fh + 1, BLACK)
    rect(img, a + t, f0, c, f0 + fh, LGREEN)      # rechts ins Freie
    for q in (33, 66):
        x = a + (c - a) * q // 100
        rect(img, x, b, x + 1, f0, BLACK)
        rect(img, x, f0 + fh, x + 1, d, BLACK)
    m = f0 + fh // 2
    if w > 24:
        r = max(1, fh // 3)                       # Pfeil nach rechts
        px = c - t - 3
        rect(img, a + w * 30 // 100, m, px, m + 1, GREEN)
        for k in range(r + 1):
            rect(img, px - k, m - k, px - k + 1, m + k + 1, GREEN)
        rect(img, a + t + 2, m - r + 1, a + t + 2 + 2 * r - 1, m + r, BLUE)
        rect(img, a + t + 2, b + t + 1, a + t + 2 + max(2, w // 12), b + t + 1 + max(2, w // 12), RED)
    else:
        rect(img, a + t + 1, m, a + t + 3, m + 1, BLUE)


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    if W >= 64:
        plan(img, 5, 1, 54, 38, 2, 8)
    elif W >= 48:
        plan(img, 4, 1, 40, 28, 1, 6)
    elif W >= 32:
        plan(img, 3, 0, 26, 20, 1, 4)
    else:
        plan(img, 0, 1, 15, 14, 1, 3)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear, t = {
        64: (4, 8, 48, 31, 4, 6, 2), 48: (3, 6, 36, 23, 3, 5, 2),
        32: (2, 4, 25, 15, 2, 4, 1), 15: (0, 4, 11, 11, 2, 3, 1)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    if W > 15:
        m = ear // 2 + 1
        plan(img, fx + m, fy + ear, fw - 2 * m - 1, fh - ear - m + 1, 1, 5 if W > 32 else 3)
    else:
        rect(img, 2, 8, 9, 13, GREEN)
        rect(img, 3, 10, 8, 11, WHITE)
    return img


# Werkzeugbilder: . durchsichtig, # schwarz, g dunkelgrau, h hellgrau,
# b blau, c hellblau, r rot, o braun, w weiss, y gelb
CH = {'.': T, '#': BLACK, 'g': DGRAY, 'h': LGRAY, 'b': LBLUE, 'c': LCYAN,
      'r': 4, 'G': GREEN, 'l': LGREEN, 'B': BLUE, 'o': BROWN, 'w': WHITE, 'y': YELLOW}
TOOLS = {
 'GPickSign': """
...................
.GGGGGGGG.rrrrrrrr.
.GGGwwGGG.rrwwrrrr.
.GGGwwGGG.rrwwrwrr.
.GwwwwwwG.rwwwrwwr.
.GGGwwGGG.rwwwwwwr.
.GGGwwGGG.rwwwrwrr.
...................
.yyyy##yyy.wwBwww..
.yyyy##yyy.wBBBww..
.yyyy##yyy.BBBBBw..
.yyyyyyyyy.BBBBBw..
.yyyy##yyy.wBBBww..
.yyyyyyyyy.wwBwww..
...................""",
 'GPickFrame': """
...................
.#################.
.#GGGGGGGGGGGGGGG#.
.#GGwwwwwwwwwwGGG#.
.#GGGGGGGGGGGGGGG#.
.#wwwwwwwwww#rrrr#.
.#wwwwwwwwww#wwww#.
.#w########w#wggw#.
.#w#llllll#w#wwww#.
.#w#llllll#w#GGGG#.
.#w########w#wggw#.
.#wwwwwwwwww#wwww#.
.#wwwwwwwwww#wggw#.
.#################.
...................""",
 'GPickWall': """
...................
.############......
.############..r...
.############.rrr..
.############..r...
.############..r...
.############..r...
.############.rrr..
.############..r...
...................
...................
.############..r...
.############.rrr..
.############..r...
...................""",
 'GPickDoor': """
.....o.............
.....oogg..........
.....o...gg........
.....o.....g.......
.....o......g......
.....o.......g.....
.....o.......g.....
######.......######
######.......######
######.......######
...................
.....r.......r.....
.....rrrrrrrrr.....
.....r.......r.....
...................""",
 'GPickWindow': """
...................
...................
######bbbbbbb######
######ccccccc######
######bbbbbbb######
######ccccccc######
######bbbbbbb######
...................
...................
.....r.......r.....
.....rrrrrrrrr.....
.....r.......r.....
...................
...................
...................""",
 'GPickName': """
...................
.#################.
.#wwwwwwwwwwwwwww#.
.#wBwwgggggggggww#.
.#wwwwwwwwwwwwwww#.
.#BBBBBBBBBBBBBBB#.
.#BwBBwwwwwwwBBBB#.
.#BBBBBBBBBBBBBBB#.
.#wwwwwwwwwwwwwww#.
.#wBwwggggggggwww#.
.#wwwwwwwwwwwwwww#.
.#wBwwgggggggwwww#.
.#wwwwwwwwwwwwwww#.
.#################.
...................""",
 'GPickFloor': """
...................
.#################.
.#lllllll#GGGGGGG#.
.#lllllll#GGGGGGG#.
.#lllllll#########.
.#lllllll#GGGGGGG#.
.#lllllll#GGGGGGG#.
.#lllllll#########.
.#lllllll#GGGGGGG#.
.#lllllll#GGGGGGG#.
.#lllllll#########.
.#lllllll#GGGGGGG#.
.#lllllll#GGGGGGG#.
.#################.
...................""",
 'GPickRoute': """
...................
...................
llllllllllllll.rrr.
llllllllllllll..r..
lllllllllGllll..r..
llllllllllGlll..r..
lllllllllllGll..r..
lGGGGGGGGGGGGl..r..
lllllllllllGll..r..
llllllllllGlll..r..
lllllllllGllll..r..
llllllllllllll..r..
llllllllllllll.rrr.
...................
...................""",
 'GToolYou': """
...................
.......BBBBB.......
.....BBBBBBBBB.....
....BBBBBBBBBBB....
...BBBBBBBBBBBBB...
...BBBBBBBBBBBBB...
..BBBBBBBBBBBBBBB..
..BBBBBBBBBBBBBBB..
..BBBBBBBBBBBBBBB..
...BBBBBBBBBBBBB...
...BBBBBBBBBBBBB...
....BBBBBBBBBBB....
.....BBBBBBBBB.....
.......BBBBB.......
...................""",
 'GToolFloor': """
...................
.#################.
.#lllllllllllllll#.
.#lllllllllllllll#.
.#lllllllllllllll#.
.#lllllllllllllll#.
.#lllllll#########.
.#lllllll#.........
.#lllllll#.........
.#lllllll#.........
.#lllllll#.........
.#lllllll#.........
.#lllllll#.........
.#########.........
...................""",
 'GToolRoute': """
...................
...................
...................
lllllllllllllllllll
llllllllllllGllllll
lllllllllllllGlllll
llllllllllllllGllll
lGGGGGGGGGGGGGGGlll
llllllllllllllGllll
lllllllllllllGlllll
llllllllllllGllllll
lllllllllllllllllll
...................
...................
...................""",
 'GToolWall': """
...................
...................
.######............
.######............
.######............
.######............
.#################.
.#################.
.#################.
.#################.
...................
.r...............r.
.rrrrrrrrrrrrrrrrr.
.r...............r.
...................""",
 'GToolRoom': """
...................
.#################.
.#################.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.##wwwwwwwwwwwww##.
.#################.
.#################.
...................""",
 'GToolDoor': """
.....o.............
.....oogg..........
.....o...gg........
.....o.....g.......
.....o......g......
.....o.......g.....
.....o.......g.....
.....o........g....
.....o........g....
.....o........g....
######........#####
######........#####
######........#####
...................
...................""",
 'GToolWindow': """
...................
...................
...................
...................
.....#.......#.....
######bbbbbbb######
######ccccccc######
######bbbbbbb######
######ccccccc######
######bbbbbbb######
.....#.......#.....
...................
...................
...................
...................""",
 'GToolSymbol': """
...................
..GGGGGGGGGGGGGGG..
..GGGGGGGGwwGGGGG..
..GwwwwwGGwwGGGGG..
..GwwwwGGGGGGGGGG..
..GwwwGGwwwwGGGGG..
..GwwGGwGwwGwGGGG..
..GwwGGGGwwGGwGGG..
..GwwwGGwwwwGGGGG..
..GwwGGwwGGwwGGGG..
..GwwwwwGGGGwGGGG..
..GwwwwGGGGwwGGGG..
..GGGGGGGGGGGGGGG..
..GGGGGGGGGGGGGGG..
...................""",
 'GToolDim': """
...................
.g...............g.
.g...............g.
.g...............g.
.g.....#..###....g.
.g....##..#......g.
.g.....#..##.....g.
.g.....#....#....g.
.g.....#.#.#.....g.
.gr.............rg.
.rrrrrrrrrrrrrrrrr.
rg.............r.g.
.g...............g.
...................
...................""",
 'GToolArea': """
...................
.#################.
.#wwwwwwwwwwwwwww#.
.#wwwwwwwwwwwwwww#.
.#ww##www#wwwwwww#.
.#w#ww#ww#wwwwwww#.
.#w#ww#ww###ww##w#.
.#w####ww#ww#w#ww#.
.#w#ww#ww#ww#w#ww#.
.#w#ww#ww###ww##w#.
.#wwwwwwwwwwwwwww#.
.#wwwwwwwwwwwwwww#.
.#wwwwwwwwwwwwwww#.
.#################.
..................."""}


def tool(txt):
    rows = txt.strip('\n').split('\n')
    assert len(rows) == 15 and all(len(r) == 19 for r in rows), [len(r) for r in rows]
    return [[CH[c] if c != '.' else T for c in r] for r in rows]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole von Rettungsplan (durchsichtig) */\n\n']
imgs = []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        imgs.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, txt in TOOLS.items():
    img = tool(txt)
    imgs.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'Rettungsplan', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))

# Vorschau auf Weiss und Grau, vierfach vergroessert
W = sum(len(i[0]) * 4 + 12 for i in imgs)
prev = Image.new('RGB', (W, 360))
for r, bg in enumerate(((255, 255, 255), (170, 170, 170))):
    prev.paste(bg, (0, r * 180, W, r * 180 + 180))
    x = 6
    for i in imgs:
        im = Image.new('RGB', (len(i[0]), len(i)), bg)
        for yy, rw in enumerate(i):
            for xx, v in enumerate(rw):
                if v != T:
                    im.putpixel((xx, yy), GEOS[v])
        prev.paste(im.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, r * 180 + 8))
        x += im.width * 4 + 12
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'rettungsplan-64x40.pcx'))
