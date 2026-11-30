"""Pixel icons and illustrations for ogbon.com, drawn on a grid the same way as the wordmark (assets/logo.svg):
square cells, 1-cell lines, no curves.

    python3 tools/pixel.py      then  python3 tools/pages.py  (and tools/og.py for the link previews)

Writes assets/icons.svg (the Apple and Windows logos are kept as they are), every illustration in
tools/partials/art/, the NAV_ICONS the page generator puts in the header, and the COVER and CHECKS
illustrations inlined in tools/social/social.html. Edit the drawings here, never the generated files."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Cell colours. "#" is the wordmark's purple; blue is the one focus colour, as on the rest of the site.
COL = {
    "#": "#320A37",   # outline
    "w": "#FFFFFF",   # fill
    "g": "#EFECF1",   # shade
    "l": "#C8C8FF",   # lilac
    "p": "#9C88A0",   # soft line (dotted and base lines)
    "B": "#1362DD",   # blue
    "b": "#5A95F2",   # light blue (top edges)
    "d": "#0E4CB0",   # dark blue (bottom edges)
    "c": "currentColor",
}


def runs(rows, unit=1, ox=0, oy=0):
    """Rows of characters → <rect>s, one per horizontal run of the same colour (like logo.svg)."""
    out = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            ch = row[x]
            if ch in COL:
                x0 = x
                while x < len(row) and row[x] == ch:
                    x += 1
                out.append(f'<rect x="{ox + x0 * unit:g}" y="{oy + y * unit:g}" width="{(x - x0) * unit:g}" '
                           f'height="{unit:g}" fill="{COL[ch]}"/>')
            else:
                x += 1
    return "".join(out)


# ---------------------------------------------------------------- icons (9 by 9, drawn in currentColor)

ICONS = {
    "monitor": """
#########
#.......#
#.......#
#.......#
#.......#
#########
....#....
..#####..
.........""",
    "list": """
.........
##.######
.........
.........
##.######
.........
.........
##.######
.........""",
    "shield": """
#########
#.......#
#.......#
#.......#
#.......#
.#.....#.
..#...#..
...#.#...
....#....""",
    "phone": """
..#####..
..#...#..
..#...#..
..#...#..
..#...#..
..#...#..
..#...#..
..#.#.#..
..#####..""",
    "key": """
.........
.###.....
#...#....
#.#.#####
#...#.#.#
.###..#.#
.........
.........
.........""",
    "code": """
.........
..#...#..
.#.....#.
#.......#
.#.....#.
..#...#..
.........
.........
.........""",
    "globe": """
...###...
.##.#.##.
.#..#..#.
#...#...#
#########
#...#...#
.#..#..#.
.##.#.##.
...###...""",
    "sim": """
.#####...
.#....#..
.#.....#.
.#.###.#.
.#.#.#.#.
.#.###.#.
.#.....#.
.#######.
.........""",
    "check": """
.........
.........
........#
.......##
##....##.
.##..##..
..####...
...##....
.........""",
    "x": """
.........
.#.....#.
..#...#..
...#.#...
....#....
...#.#...
..#...#..
.#.....#.
.........""",
    "arrow": """
.........
.........
....#....
.....#...
########.
.....#...
....#....
.........
.........""",
    "file": """
.#####...
.#...##..
.#....##.
.#.....#.
.#.###.#.
.#.....#.
.#.###.#.
.#.....#.
.#######.""",
    "chat": """
.........
#########
#.......#
#.#.#.#.#
#.......#
#########
.##......
.#.......
.........""",
    "naira": """
.#.....#.
.##....#.
#########
.#..#..#.
.#...#.#.
#########
.#....##.
.#.....#.
.........""",
    "money": """
.........
#########
#.#...#.#
#..###..#
#..#.#..#
#..###..#
#.#...#.#
#########
.........""",
    "lock": """
...###...
..#...#..
..#...#..
.#######.
.#.....#.
.#..#..#.
.#..#..#.
.#.....#.
.#######.""",
    "clock": """
...###...
.##...##.
.#..#..#.
#...#...#
#...###.#
#.......#
.#.....#.
.##...##.
...###...""",
    "plug": """
..#...#..
..#...#..
.#######.
.#.....#.
.#.....#.
..#...#..
...###...
....#....
....#....""",
    "plus": """
.........
....#....
....#....
....#....
.#######.
....#....
....#....
....#....
.........""",
}

# Small icons the page generator writes straight into the header.
CHEVRON = """
.......
.#...#.
..#.#..
...#...
......."""
ALERT = """
...###...
.##...##.
#...#...#
#...#...#
#...#...#
#.......#
#...#...#
.##...##.
...###..."""


def icon_rows(art):
    return [r.replace("#", "c") for r in art.strip("\n").splitlines()]


def inline_icon(art, cls, size):
    rows = icon_rows(art)
    w, h = len(rows[0]), len(rows)
    c = f' class="{cls}"' if cls else ""
    return (f'<svg{c} viewBox="0 0 {w} {h}" width="{size}" height="{size * h // w}" '
            f'shape-rendering="crispEdges" aria-hidden="true">{runs(rows)}</svg>')


def write_icons():
    path = ROOT / "assets/icons.svg"
    old = path.read_text()
    keep = "".join(re.findall(r'\s*<symbol id="(?:apple|windows)".*?</symbol>', old, re.S)[:2])
    symbols = "".join(f'\n  <symbol id="{k}" viewBox="0 0 9 9" shape-rendering="crispEdges">{runs(icon_rows(v))}</symbol>'
                      for k, v in ICONS.items())
    path.write_text('<svg xmlns="http://www.w3.org/2000/svg">\n  <!-- Pixel icons on a 9 by 9 grid, generated by '
                    'tools/pixel.py: <svg class="icon"><use href="assets/icons.svg#NAME"/> -->' + keep + symbols + "\n</svg>\n")


# ---------------------------------------------------------------- illustrations

class Art:
    """A grid of W by H cells, 8 units each, in a viewBox the same size as the illustration it replaces.
    Layers let a group carry one of the card animations in styles.css (rise, float, fade, leak, ping, travel-x)."""

    def __init__(self, vw, vh, unit=8):
        self.vw, self.vh, self.u = vw, vh, unit
        self.W, self.H = vw // unit, vh // unit
        self.oy = (vh - self.H * unit) / 2
        self.layers = []
        self.extra = ""
        self.layer(None)

    def layer(self, cls):
        self.cur = [["." for _ in range(self.W)] for _ in range(self.H)]
        self.layers.append((cls, self.cur))
        return self

    def put(self, x, y, c):
        if 0 <= y < self.H and 0 <= x < self.W:
            self.cur[y][x] = c

    def fill(self, x, y, w, h, c):
        for j in range(y, y + h):
            for i in range(x, x + w):
                self.put(i, j, c)

    def box(self, x, y, w, h, line="#", inside="w"):
        self.fill(x, y, w, h, inside)
        self.fill(x, y, w, 1, line); self.fill(x, y + h - 1, w, 1, line)
        self.fill(x, y, 1, h, line); self.fill(x + w - 1, y, 1, h, line)

    def block(self, x, y, w, h, top="b", face="B", bottom="d"):
        """A solid block with a lighter top edge and a darker bottom edge: the site's blue cube, flattened."""
        self.fill(x, y, w, h, face); self.fill(x, y, w, 1, top); self.fill(x, y + h - 1, w, 1, bottom)

    def slab(self, x, y, w, h):
        """A white block with an outline and a shaded bottom edge."""
        self.box(x, y, w, h); self.fill(x + 1, y + h - 2, w - 2, 1, "g")

    def dots(self, x0, y0, x1, y1, c="p", every=2):
        n = max(abs(x1 - x0), abs(y1 - y0))
        for i in range(0, n + 1, every):
            self.put(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)

    def ring(self, cx, cy, r, c):
        """A 1-cell circle (midpoint algorithm)."""
        x, y, err = r, 0, 1 - r
        while x >= y:
            for a, b in ((x, y), (y, x), (-x, y), (-y, x), (x, -y), (y, -x), (-x, -y), (-y, -x)):
                self.put(cx + a, cy + b, c)
            y += 1
            if err < 0:
                err += 2 * y + 1
            else:
                x -= 1
                err += 2 * (y - x) + 1

    def disc(self, cx, cy, r, c):
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if i * i + j * j <= r * r + r * 0.6:
                    self.put(cx + i, cy + j, c)

    def text(self, x, y, s):
        self.extra += f'<text x="{x}" y="{y}" text-anchor="middle">{s}</text>'

    def svg(self):
        body = ""
        for cls, g in self.layers:
            r = runs(["".join(row) for row in g], self.u, 0, self.oy)
            if r:
                body += f'<g class="{cls}">{r}</g>' if cls else r
        return (f'<svg viewBox="0 0 {self.vw} {self.vh}" shape-rendering="crispEdges" aria-hidden="true">'
                f"{body}{self.extra}</svg>")


def shield_widths(half, tall):
    """Half-width of each row of a shield: straight sides for the top half, then one cell narrower per row."""
    straight = tall // 2
    return [w for w in (half if i < straight else half - (i - straight + 1) for i in range(tall)) if w > 0]


def shield(a, cx, top, half, tall, c, outline):
    ws = shield_widths(half, tall)
    for i, w in enumerate(ws):
        if not outline or i in (0, len(ws) - 1):
            a.fill(cx - w, top + i, 2 * w, 1, c)
        else:
            a.put(cx - w, top + i, c); a.put(cx + w - 1, top + i, c)


def cover():
    a = Art(320, 180)
    shield(a, 20, 2, 9, 19, "l", True)
    shield(a, 20, 5, 6, 14, "B", False)
    a.fill(14, 5, 12, 1, "b")
    for x, y in [(16, 10), (17, 11), (18, 12), (19, 11), (20, 10), (21, 9), (22, 8), (23, 7)]:
        a.put(x, y, "w"); a.put(x, y + 1, "w")
    return a.svg()


def score():
    a = Art(320, 180)
    base = 18
    for i, h in enumerate([3, 5, 7]):
        a.box(8 + i * 6, base - h, 4, h + 1)
    a.fill(4, base + 1, 32, 1, "p")
    for x, y in [(10, 12), (13, 11), (16, 10), (19, 9), (22, 8), (25, 6), (28, 4)]:
        a.put(x, y, "l")
    a.layer("rise")
    a.block(26, base - 10, 4, 11)
    return a.svg()


def checks():
    a = Art(320, 180)
    for i, x in enumerate([4, 15, 26]):
        a.box(x, 3, 10, 8)
        a.fill(x, 3, 10, 2, "#")
        a.fill(x + 2, 6, 6 if i != 1 else 4, 1, "l"); a.fill(x + 2, 8, 4, 1, "l")
    a.dots(9, 14, 31, 14)
    for x in (9, 20, 31):
        a.fill(x, 13, 1, 3, "#")
    a.layer("travel-x")
    a.block(7, 12, 4, 5)
    for x, s in ((72, "website"), (160, "api"), (250, "cloud")):
        a.text(x, 160, s)
    return a.svg()


def coverage():
    a = Art(320, 180)
    blue = {(2, 0), (2, 1)}
    for r in range(3):
        for c in range(5):
            if (c, r) not in blue:
                a.slab(6 + c * 6, 3 + r * 6, 5, 5)
    a.layer("fade")
    for c, r in blue:
        a.block(6 + c * 6, 3 + r * 6, 5, 5)
    return a.svg()


def fixlist():
    a = Art(320, 180)
    a.slab(9, 15, 22, 4)
    a.slab(9, 10, 22, 4)
    a.layer("float")
    a.block(9, 4, 22, 4)
    return a.svg()


def model():
    a = Art(320, 180)
    a.box(4, 6, 10, 8)
    a.fill(5, 7, 8, 1, "g")
    a.fill(2, 14, 14, 2, "#")
    a.fill(3, 14, 12, 1, "g")
    a.dots(16, 10, 18, 10)
    a.dots(24, 10, 26, 10)
    for k in range(3):
        a.slab(27, 4 + k * 5, 9, 4)
        a.fill(29, 5 + k * 5, 1, 1, "l"); a.fill(31, 5 + k * 5, 3, 1, "l")
    a.layer("float")
    a.block(19, 8, 5, 5)
    return a.svg()


def response():
    a = Art(320, 180)
    a.ring(20, 11, 8, "p")
    a.dots(4, 18, 12, 14)
    a.box(2, 17, 3, 3)
    a.disc(20, 11, 2, "B")
    a.layer("fade")
    a.ring(20, 11, 5, "B")
    return a.svg()


def cctv():
    a = Art(320, 180)
    a.fill(4, 5, 1, 13, "p"); a.fill(4, 5, 2, 1, "p"); a.fill(4, 17, 2, 1, "p")
    a.fill(4, 11, 4, 1, "p")
    a.box(8, 8, 15, 7)
    a.fill(13, 11, 7, 1, "l")
    for x, (y0, y1) in zip((23, 24), ((9, 13), (8, 14))):
        a.put(x, y0, "#"); a.put(x, y1, "#")
    a.fill(25, 7, 1, 9, "#")
    a.dots(27, 7, 37, 3)
    a.dots(27, 15, 37, 17)
    a.fill(27, 20, 11, 1, "p")
    a.fill(27, 20, 6, 1, "B")
    a.fill(32, 19, 2, 3, "B")
    a.layer("fade")
    a.fill(10, 10, 2, 2, "B")
    return a.svg()


def apis():
    a = Art(240, 140, unit=6)
    for x in (4, 26):
        a.slab(x, 6, 10, 10)
        a.fill(x + 2, 9, 6, 1, "l"); a.fill(x + 2, 11, 4, 1, "l")
    a.dots(15, 10, 25, 10)
    a.layer("leak")
    a.block(18, 9, 4, 4)
    return a.svg()


def forgotten():
    a = Art(240, 140, unit=6)
    for r in range(2):
        for c in range(3):
            a.slab(3 + c * 7, 6 + r * 5, 6, 4)
    a.dots(24, 14, 29, 14)
    a.layer("fade")
    a.block(30, 12, 7, 5)
    return a.svg()


def identity():
    a = Art(240, 140, unit=6)
    a.fill(3, 18, 34, 1, "p")
    for x in (6, 16):
        a.box(x, 4, 8, 14)
        a.fill(x + 3, 6, 2, 2, "#")
        a.fill(x + 2, 11, 4, 1, "l"); a.fill(x + 2, 13, 3, 1, "l")
    a.layer("float")
    a.block(26, 4, 8, 14)
    a.fill(29, 6, 2, 2, "w")
    a.fill(28, 11, 4, 1, "b"); a.fill(28, 13, 3, 1, "b")
    return a.svg()


def logic():
    a = Art(240, 140, unit=6)
    for x in range(2, 39, 2):
        a.put(x, 8, "p")
    for x, n in ((6, 2), (16, 3), (26, 3)):
        for k in range(n):
            a.slab(x, 17 - k * 3, 8, 3)
    a.layer("float")
    a.block(26, 3, 8, 4)
    return a.svg()


ART = {"cover": cover, "score": score, "checks": checks, "coverage": coverage, "fixlist": fixlist,
       "forgotten": forgotten, "identity": identity, "logic": logic, "model": model, "response": response,
       "cctv": cctv, "apis": apis}


def write_art():
    for name, draw in ART.items():
        (ROOT / f"tools/partials/art/{name}.svg").write_text(draw() + "\n")


def write_social():
    path = ROOT / "tools/social/social.html"
    s = path.read_text()
    for const, name in (("COVER", "cover"), ("CHECKS", "checks")):
        s = re.sub(rf"^const {const} = `.*?`;$", lambda m: f"const {const} = `{ART[name]()}`;", s, flags=re.M)
    path.write_text(s)


NAV_ICONS = {"chevron": inline_icon(CHEVRON, "", 14), "alert": inline_icon(ALERT, "nav-incident-icon", 18)}

if __name__ == "__main__":
    write_icons()
    write_art()
    write_social()
    print(f"{len(ICONS)} icons, {len(ART)} illustrations")
