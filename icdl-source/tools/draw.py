"""A tiny SVG drawing kit for ICDL's diagrams. Standard library only.

One blue, one lighter blue, white background, so every diagram matches the
hand-drawn images and survives the dark-mode inversion in style.css.
"""
import math
from pathlib import Path

B, M, L, V, W = "#3D6CF6", "#6D90F8", "#9EB5FA", "#DCE5FE", "#FFFFFF"
OUT = Path(__file__).resolve().parent.parent / "static" / "images"
FONT = "'Josefin Sans','Century Gothic','Avenir Next','Segoe UI',system-ui,Roboto,'Helvetica Neue',Arial,sans-serif"


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def polar(x, y, r, deg):
    a = math.radians(deg)
    return x + r * math.cos(a), y - r * math.sin(a)


class Fig:
    def __init__(self, name, w, h):
        self.name, self.w, self.h, self.o = name, w, h, []

    def save(self):
        (OUT / f"{self.name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'font-family="{FONT}" stroke-linecap="round" stroke-linejoin="round">\n'
            f'<rect width="{self.w}" height="{self.h}" fill="#FFFFFF"/>\n' + "\n".join(self.o) + "\n</svg>\n",
            encoding="utf-8")

    # ---- shapes
    def raw(self, s): self.o.append(s)

    def line(self, x1, y1, x2, y2, w=4, c=B, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{c}" stroke-width="{w}"{d}/>')

    def poly(self, pts, w=4, c=B, fill="none", dash=None, close=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        t = "polygon" if close else "polyline"
        self.raw(f'<{t} points="{" ".join(n(x) + "," + n(y) for x, y in pts)}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')

    def path(self, d, w=4, c=B, fill="none", dash=None):
        s = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{s}/>')

    def circ(self, x, y, r, fill=B, c="none", w=4, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{fill}" stroke="{c}" stroke-width="{w}"{d}/>')

    def ell(self, x, y, rx, ry, fill=L, c="none", w=4, rot=0):
        self.raw(f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry)}" fill="{fill}" stroke="{c}" stroke-width="{w}" transform="rotate({rot} {n(x)} {n(y)})"/>')

    def rect(self, x, y, w, h, fill=W, c=B, sw=4, r=6, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.raw(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"{d}/>')

    # ---- text
    def text(self, x, y, s, size=20, a="middle", c=B, wt=600, sp=0, rot=None, halo=False):
        t = f' transform="rotate({rot} {n(x)} {n(y)})"' if rot is not None else ""
        h = ' stroke="#FFFFFF" stroke-width="8" paint-order="stroke"' if halo else ""
        s = str(s).replace("&", "&amp;").replace("<", "&lt;")
        self.raw(f'<text x="{n(x)}" y="{n(y + size * .35)}" font-size="{size}" font-weight="{wt}" text-anchor="{a}" '
                 f'letter-spacing="{sp}" fill="{c}"{h}{t}>{s}</text>')

    def cap(self, x, y, s, size=18, **k):
        """Letter-spaced capitals, like the labels on the original images."""
        k.setdefault("sp", 1.6)
        # Units and formulas such as kJ, mL, pH and NaOH keep their own case.
        keep = lambda t: any(c.isupper() for c in t.strip("(")[1:])
        self.text(x, y, " ".join(t if keep(t) else t.upper() for t in s.replace("-", "- ").split(" ")).replace("- ", "-"), size, **k)

    # ---- arrows
    def head(self, x, y, deg, s=13, w=4, c=B):
        p, q = polar(x, y, s, deg + 145), polar(x, y, s, deg - 145)
        self.poly([p, (x, y), q], w, c)

    def arr(self, x1, y1, x2, y2, w=4, c=B, dash=None, both=False, s=13):
        self.line(x1, y1, x2, y2, w, c, dash)
        d = math.degrees(math.atan2(y1 - y2, x2 - x1))
        self.head(x2, y2, d, s, w, c)
        if both:
            self.head(x1, y1, d + 180, s, w, c)

    def curl(self, x1, y1, cx, cy, x2, y2, w=3.5, c=M, s=12):
        """Curly arrow: quadratic curve with the control point (cx, cy)."""
        self.path(f"M{n(x1)},{n(y1)} Q{n(cx)},{n(cy)} {n(x2)},{n(y2)}", w, c)
        self.head(x2, y2, math.degrees(math.atan2(cy - y2, x2 - cx)), s, w, c)

    def equil(self, x1, x2, y):
        self.line(x1, y - 6, x2, y - 6, 3.5); self.line(x2 - 12, y - 15, x2, y - 6, 3.5)
        self.line(x1, y + 6, x2, y + 6, 3.5); self.line(x1 + 12, y + 15, x1, y + 6, 3.5)

    # ---- atoms and ions
    def plus(self, x, y, r=22, solid=True):
        f, k = (B, W) if solid else (W, B)
        self.circ(x, y, r, f, B, 4)
        self.line(x - r * .5, y, x + r * .5, y, max(2.5, r * .16), k)
        self.line(x, y - r * .5, x, y + r * .5, max(2.5, r * .16), k)

    def minus(self, x, y, r=16, solid=False, fill=None):
        f, k = (B, W) if solid else (fill or W, B)
        self.circ(x, y, r, f, B, 4 if r > 12 else 3)
        self.line(x - r * .5, y, x + r * .5, y, max(2.5, r * .16), k)

    def ball(self, x, y, r, s="", fill=B, c=None, size=None):
        self.circ(x, y, r, fill, B, 3.5)
        if s:
            self.text(x, y, s, size or max(13, r * .95), c=c or (W if fill == B else B))

    # ---- molecules
    def mol(self, atoms, bonds, size=22, w=4):
        """atoms: key -> (x, y, label[, anchor[, colour]]); an empty label is a plain corner.
        anchor: 'm' centred, 's' first letter on the point, 'e' last letter on the point.
        bonds: (a, b, kind); kind 1, 2, 3, 'wedge', 'dash', 'dots', or '2l'/'2r' for an offset second line."""
        pos = {k: v[:2] for k, v in atoms.items()}

        def gap(k, ux, uy):
            lab = atoms[k][2]
            if not lab:
                return 0
            wide = size * .62 * len(lab) / 2 if (len(atoms[k]) < 4 or atoms[k][3] == "m") else size * .36
            return min(wide / max(abs(ux), 1e-6), size * .55 / max(abs(uy), 1e-6)) + 5

        for a, b, kind in bonds:
            (x1, y1), (x2, y2) = pos[a], pos[b]
            d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
            g1, g2 = gap(a, ux, uy), gap(b, ux, uy)
            x1, y1, x2, y2 = x1 + ux * g1, y1 + uy * g1, x2 - ux * g2, y2 - uy * g2
            px, py = -uy, ux
            if kind == "wedge":
                self.poly([(x1, y1), (x2 + px * 7, y2 + py * 7), (x2 - px * 7, y2 - py * 7)], 1, B, B, close=True)
            elif kind == "dash":
                for i in range(6):
                    t = (i + .5) / 6; h = 1.5 + 6 * t; x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
                    self.line(x + px * h, y + py * h, x - px * h, y - py * h, 3)
            elif kind == "dots":
                self.line(x1, y1, x2, y2, 3, M, "2 8")
            elif kind in ("2l", "2r"):
                s = 8 if kind == "2r" else -8
                i1, i2 = (0 if g1 else 7), (0 if g2 else 7)
                self.line(x1, y1, x2, y2, w)
                self.line(x1 + px * s + ux * i1, y1 + py * s + uy * i1, x2 + px * s - ux * i2, y2 + py * s - uy * i2, w)
            else:
                for o in {1: [0], 2: [-4.5, 4.5], 3: [-7.5, 0, 7.5]}[kind]:
                    self.line(x1 + px * o, y1 + py * o, x2 + px * o, y2 + py * o, w if kind < 3 else 3.2)
        for v in atoms.values():
            if v[2]:
                x, y, lab = v[:3]; an = v[3] if len(v) > 3 else "m"; col = v[4] if len(v) > 4 else B
                x += {"m": 0, "s": -size * .36, "e": size * .36}[an]
                self.text(x, y, lab, size, {"m": "middle", "s": "start", "e": "end"}[an], col, 700)

    def lone(self, x, y, deg, r=19, c=B):
        """A lone pair: two dots at distance r in the direction deg."""
        px, py = polar(x, y, r, deg); a = math.radians(deg)
        ox, oy = math.sin(a) * 5, math.cos(a) * 5
        self.circ(px + ox, py + oy, 3.2, c); self.circ(px - ox, py - oy, 3.2, c)

    def brackets(self, x, y, w, h, sup=""):
        for sx, d in ((x, 1), (x + w, -1)):
            self.poly([(sx + 10 * d, y), (sx, y), (sx, y + h), (sx + 10 * d, y + h)], 3.5)
        if sup:
            self.text(x + w + 14, y + 6, sup, 22)

    def water(self, x, y, face, r=13, s=1.0):
        """A little water molecule whose dipole (oxygen side) points at angle face."""
        for d in (52, -52):
            hx, hy = polar(x, y, r * 1.35 * s, face + 180 + d)
            self.circ(hx, hy, r * .68 * s, W, B, 2.5)
        self.circ(x, y, r * s, L, B, 2.5)

    def beaker(self, x, y, w, h, level, fill=V):
        self.rect(x + 2, y + h - level, w - 4, level - 2, fill, "none", 0, 8)
        self.path(f"M{x - 8},{y} L{x},{y + 6} V{y + h - 10} Q{x},{y + h} {x + 10},{y + h} H{x + w - 10} Q{x + w},{y + h} {x + w},{y + h - 10} V{y + 6} L{x + w + 8},{y}", 5)

    # ---- graphs
    def axes(self, x, y, w, h, xl="", yl="", xr=(0, 1), yr=(0, 1), size=18, xo=26, yo=24):
        """Axes with the origin at the bottom left; returns a data-to-page function."""
        self.poly([(x, y), (x, y + h), (x + w, y + h)], 6)
        if xl: self.cap(x + w / 2, y + h + xo, xl, size)
        if yl: self.cap(x - yo, y + h / 2, yl, size, rot=-90)
        return lambda a, b: (x + (a - xr[0]) / (xr[1] - xr[0]) * w, y + h - (b - yr[0]) / (yr[1] - yr[0]) * h)

    def plot(self, f, fn, a, b, k=90, **kw):
        self.poly([f(a + (b - a) * i / k, fn(a + (b - a) * i / k)) for i in range(k + 1)], **{"w": 5, **kw})
