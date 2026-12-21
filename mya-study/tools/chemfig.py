"""Tiny SVG drawing kit for exam figures (structures, shapes, orbitals, diagrams).

Figures are written minified to chem/img/<set>/<name>.svg and referenced in exam
markdown as ![alt](chem/img/<set>/<name>.svg). Line art stays SVG (smaller than
WebP and sharp at any zoom); use save_webp() only for raster images.
"""
import math, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = "font-family='Helvetica,Arial,sans-serif'"


def _n(x):
    s = f"{x:.1f}"
    return s[:-2] if s.endswith(".0") else s


class Fig:
    def __init__(self, w, h, scale=1.0):
        self.w, self.h, self.k, self.items = w, h, scale, []

    # ---- primitives -------------------------------------------------------
    def line(self, x1, y1, x2, y2, w=2, color="#111", dash=None):
        d = f" stroke-dasharray='{dash}'" if dash else ""
        self.items.append(f"<line x1='{_n(x1)}' y1='{_n(y1)}' x2='{_n(x2)}' y2='{_n(y2)}' stroke='{color}' stroke-width='{w}'{d}/>")

    def text(self, x, y, s, size=18, color="#111", anchor="middle", weight="normal", italic=False):
        """s may contain _{..} subscripts and ^{..} superscripts."""
        out, pos = [], 0
        for m in re.finditer(r"([_^])\{([^}]*)\}", s):
            if m.start() > pos:
                out.append(_esc(s[pos:m.start()]))
            dy = size * 0.3 if m.group(1) == "_" else -size * 0.4
            out.append(f"<tspan dy='{_n(dy)}' font-size='{_n(size*0.68)}'>{_esc(m.group(2))}</tspan><tspan dy='{_n(-dy)}'>\u200b</tspan>")
            pos = m.end()
        out.append(_esc(s[pos:]))
        st = " font-style='italic'" if italic else ""
        fw = f" font-weight='{weight}'" if weight != "normal" else ""
        self.items.append(f"<text x='{_n(x)}' y='{_n(y + size*0.35)}' font-size='{size}' fill='{color}' text-anchor='{anchor}'{fw}{st}>{''.join(out)}</text>")

    def circle(self, x, y, r, fill="none", stroke="#111", w=2):
        self.items.append(f"<circle cx='{_n(x)}' cy='{_n(y)}' r='{_n(r)}' fill='{fill}' stroke='{stroke}' stroke-width='{w}'/>")

    def ellipse(self, x, y, rx, ry, fill="none", stroke="#111", w=2, rot=0):
        t = f" transform='rotate({_n(rot)} {_n(x)} {_n(y)})'" if rot else ""
        self.items.append(f"<ellipse cx='{_n(x)}' cy='{_n(y)}' rx='{_n(rx)}' ry='{_n(ry)}' fill='{fill}' stroke='{stroke}' stroke-width='{w}'{t}/>")

    def rect(self, x, y, w, h, fill="none", stroke="#111", sw=2, r=0):
        self.items.append(f"<rect x='{_n(x)}' y='{_n(y)}' width='{_n(w)}' height='{_n(h)}' rx='{r}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>")

    def poly(self, pts, fill="#111", stroke="none", w=1):
        p = " ".join(f"{_n(a)},{_n(b)}" for a, b in pts)
        self.items.append(f"<polygon points='{p}' fill='{fill}' stroke='{stroke}' stroke-width='{w}'/>")

    def path(self, d, fill="none", stroke="#111", w=2):
        self.items.append(f"<path d='{d}' fill='{fill}' stroke='{stroke}' stroke-width='{w}'/>")

    def arrow(self, x1, y1, x2, y2, w=2, color="#111", head=10, both=False):
        self.line(x1, y1, x2, y2, w, color)
        for (a, b, c, d) in ([(x1, y1, x2, y2)] + ([(x2, y2, x1, y1)] if both else [])):
            ang = math.atan2(d - b, c - a)
            p1 = (c - head * math.cos(ang - 0.4), d - head * math.sin(ang - 0.4))
            p2 = (c - head * math.cos(ang + 0.4), d - head * math.sin(ang + 0.4))
            self.poly([(c, d), p1, p2], fill=color)

    # ---- chemistry helpers -----------------------------------------------
    def bond(self, a, b, order=1, gap=5, shrink=13, w=2, kind=None, color="#111"):
        """a, b = (x, y) atom centres. kind: None | 'wedge' | 'dash'. shrink keeps lines off labels (0 for bare C)."""
        (x1, y1), (x2, y2) = a, b
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        s1 = shrink if not isinstance(shrink, tuple) else shrink[0]
        s2 = shrink if not isinstance(shrink, tuple) else shrink[1]
        x1, y1, x2, y2 = x1 + ux * s1, y1 + uy * s1, x2 - ux * s2, y2 - uy * s2
        px, py = -uy, ux
        if kind == "wedge":
            self.poly([(x1, y1), (x2 + px * 5, y2 + py * 5), (x2 - px * 5, y2 - py * 5)], fill=color)
            return
        if kind == "dash":
            n = 7
            for i in range(1, n + 1):
                t = i / n
                cx, cy, hw = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, 5 * t
                self.line(cx + px * hw, cy + py * hw, cx - px * hw, cy - py * hw, 1.6, color)
            return
        offs = {1: [0], 2: [-gap / 2, gap / 2], 3: [-gap, 0, gap]}[order]
        for o in offs:
            self.line(x1 + px * o, y1 + py * o, x2 + px * o, y2 + py * o, w, color)

    def atom(self, x, y, s, size=20, color="#111"):
        self.text(x, y, s, size=size, color=color)

    def pair(self, x, y, ang, d=14, sep=4.5, r=2.4, color="#111"):
        """Lone pair at distance d from (x, y) in direction ang (degrees, 0 = right, 90 = up)."""
        a = math.radians(ang)
        cx, cy = x + d * math.cos(a), y - d * math.sin(a)
        px, py = math.sin(a), math.cos(a)
        for s in (-sep, sep):
            self.circle(cx + px * s, cy + py * s, r, fill=color, stroke="none", w=0)

    def dot(self, x, y, ang, d=14, r=2.4, color="#111"):
        a = math.radians(ang)
        self.circle(x + d * math.cos(a), y - d * math.sin(a), r, fill=color, stroke="none", w=0)

    def label(self, x, y, s, size=16, **kw):
        self.text(x, y, s, size=size, **kw)

    # ---- output -----------------------------------------------------------
    def svg(self):
        body = "".join(self.items)
        return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {self.w} {self.h}' width='{int(self.w*self.k)}' "
                f"height='{int(self.h*self.k)}' {FONT}><rect width='100%' height='100%' fill='#fff'/>{body}</svg>")

    def save(self, rel):
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(self.svg(), encoding="utf-8")
        return rel


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def save_webp(img, rel, quality=80):
    """Raster figures only: PIL image -> WebP."""
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    img.save(p, "WEBP", quality=quality, method=6)
    return rel


def lewis(f, atoms, bonds=(), pairs=None, charges=None, dots=None, size=22, dx=0, dy=0, color="#111"):
    """Draw a Lewis structure.
    atoms: {key: (x, y, label)}; bonds: [(k1, k2, order)] or (k1, k2, order, 'dative');
    pairs: {key: [angles]} lone pairs; dots: {key: [angles]} single electrons;
    charges: {key: '+' | '–' | '2–' ...} drawn at upper right."""
    pairs, charges, dots = pairs or {}, charges or {}, dots or {}
    for k, (x, y, s) in atoms.items():
        f.atom(x + dx, y + dy, s, size=size, color=color)
    for b in bonds:
        a, c, o = b[0], b[1], b[2]
        (x1, y1, s1), (x2, y2, s2) = atoms[a], atoms[c]
        sh = (size * 0.62 if len(s1) < 2 else size * 0.9, size * 0.62 if len(s2) < 2 else size * 0.9)
        if len(b) > 3 and b[3] == "dative":
            import math as _m
            L = _m.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
            f.arrow(x1 + dx + ux * sh[0], y1 + dy + uy * sh[0], x2 + dx - ux * sh[1], y2 + dy - uy * sh[1], w=2, head=9)
        else:
            f.bond((x1 + dx, y1 + dy), (x2 + dx, y2 + dy), order=o, shrink=sh, gap=6)
    for k, angs in pairs.items():
        x, y, s = atoms[k]
        for a in angs:
            f.pair(x + dx, y + dy, a, d=size * 0.72, sep=4, r=2.3)
    for k, angs in dots.items():
        x, y, s = atoms[k]
        for a in angs:
            f.dot(x + dx, y + dy, a, d=size * 0.72, r=2.5)
    for k, q in charges.items():
        x, y, s = atoms[k]
        f.circle(x + dx + size * 0.8, y + dy - size * 0.72, size * 0.33, fill="#fff", stroke=color, w=1.3)
        f.text(x + dx + size * 0.8, y + dy - size * 0.74, q, size=int(size * 0.55), color=color)


def _spins(n_orb, n_e):
    """Hund filling: list per orbital of 'u', 'ud' or ''."""
    occ = [""] * n_orb
    for i in range(n_e):
        k = i % n_orb if i < n_orb else (i - n_orb) % n_orb
        occ[k] += "u" if i < n_orb else "d"
    return occ


def mo_level(f, x, y, n_orb, n_e, w=34, gap=10, label=None, label_side="right", size=13):
    """Draw n_orb degenerate levels centred at x, filled with n_e electrons (Hund's rule)."""
    total = n_orb * w + (n_orb - 1) * gap
    x0 = x - total / 2
    for i, o in enumerate(_spins(n_orb, n_e)):
        xa = x0 + i * (w + gap)
        f.line(xa, y, xa + w, y, w=2.2)
        cx = xa + w / 2
        if o == "u":
            f.arrow(cx, y + 9, cx, y - 13, w=1.6, head=6)
        elif o == "ud":
            f.arrow(cx - 5, y + 9, cx - 5, y - 13, w=1.6, head=6)
            f.arrow(cx + 5, y - 13, cx + 5, y + 9, w=1.6, head=6)
    if label:
        if label_side == "right":
            f.text(x0 + total + 8, y, label, size=size, anchor="start")
        else:
            f.text(x0 - 8, y, label, size=size, anchor="end")
    return (x0, x0 + total)
