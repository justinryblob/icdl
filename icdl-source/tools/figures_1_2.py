"""Diagrams for Units 1 and 2."""
import math, random
from draw import *


def isotopes():
    f = Fig("1.1.2-isotopes", 760, 290)
    for i, (k, name) in enumerate([(0, "Hydrogen-1"), (1, "Hydrogen-2"), (2, "Hydrogen-3")]):
        x = 130 + 250 * i; y = 115
        f.circ(x, y, 92, "none", B, 5); f.minus(*polar(x, y, 92, 50), 16)
        if k == 0: f.plus(x, y, 24)
        if k == 1: f.ball(x + 20, y, 24, "", L); f.plus(x - 20, y, 24)
        if k == 2: f.ball(x - 22, y + 16, 24, "", L); f.ball(x + 22, y + 16, 24, "", L); f.plus(x, y - 20, 24)
        f.cap(x, 238, name); f.text(x, 265, ["1 proton", "1 proton, 1 neutron", "1 proton, 2 neutrons"][k], 17, wt=500)
    f.save()


def cathode_ray():
    f = Fig("1.2.1-cathode_ray", 780, 300)
    f.path("M110,85 H480 L640,35 Q690,140 640,245 L480,195 H110 Q70,140 110,85 Z", 5)
    f.line(115, 140, 75, 140, 5); f.line(115, 112, 115, 168, 9); f.cap(112, 222, "Cathode"); f.minus(50, 140, 15)
    f.line(190, 88, 190, 128, 9); f.line(190, 152, 190, 192, 9); f.cap(212, 62, "Anode")
    f.line(290, 110, 420, 110, 9); f.line(290, 172, 420, 172, 9); f.plus(355, 62, 17); f.minus(355, 222, 17)
    f.path("M118,140 H290 Q400,138 655,78", 6, L); f.cap(560, 268, "Glowing screen")
    f.head(560, 101, 14, 14, 5, L)
    f.save()


def gold_foil():
    f = Fig("1.2.2-gold_foil", 760, 400)
    for x in (350, 480):
        for y in (70, 200, 330):
            f.circ(x, y, 62, V); f.plus(x, y, 11)
    for y in (22, 135, 265, 378): f.arr(40, y, 730, y)
    f.path("M40,182 H290 Q360,178 392,120 L428,14", 4); f.head(428, 14, 71)
    f.path("M40,344 H290 Q352,352 400,372 L440,388", 4); f.head(440, 388, -22)
    f.arr(40, 206, 325, 204); f.path("M325,204 L120,232", 4, B, dash="2 9"); f.head(120, 232, 188)
    f.rect(8, 50, 176, 60, W, "none", 0); f.cap(95, 80, "Alpha particles", 16); f.cap(620, 200, "Gold atoms", 16)
    f.save()


def h_levels():
    f = Fig("1.2.3-hydrogen_levels", 720, 470)
    f.arr(70, 440, 70, 20, 6); f.cap(40, 230, "Energy", rot=-90)
    ys = {1: 420, 2: 285, 3: 170, 4: 105, 5: 65}
    for k, y in ys.items():
        f.line(110, y, 560, y, 5); f.text(575, y, f"n = {k}", 20, "start")
        f.text(645, y, f"−{13.6 / k ** 2:.2f} eV" if k > 1 else "−13.6 eV", 15, "start", M, 500)
    for x, k, t, c in ((180, 3, "656 nm", "red"), (320, 4, "486 nm", "blue-green"), (460, 5, "434 nm", "violet")):
        f.arr(x, ys[k] + 4, x, 279, 5, M); f.text(x + 12, 222, t, 18, "start", halo=True); f.text(x + 12, 246, c, 16, "start", wt=500, halo=True)
    f.cap(335, 355, "Levels not to scale", 14, c=M)
    f.save()


def ionic_radii():
    f = Fig("1.5.3-ionic_radii", 840, 290); s = .55; y = 125
    for x, r, t, q in ((115, 186, "Na", 186), (305, 102, "Na⁺", 102), (520, 99, "Cl", 99), (725, 181, "Cl⁻", 181)):
        f.ball(x, y, r * s, t, V if "⁺" not in t and "⁻" not in t else L, size=26); f.text(x, 262, f"{q} pm", 20)
    f.arr(224, y, 242, y, s=10); f.arr(583, y, 613, y, s=10)
    f.save()


def ionization():
    d = [1312, 2372, 520, 899, 801, 1086, 1402, 1314, 1681, 2081, 496, 738, 578, 786, 1012, 1000, 1251, 1521, 419, 590]
    el = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca".split()
    f = Fig("1.5.4-ionization_energy", 840, 440)
    p = f.axes(90, 25, 720, 345, "Atomic number", "", (0, 21), (0, 2500)); f.cap(22, 195, "Ionization energy (kJ/mol)", 16, rot=-90)
    for v in (500, 1000, 1500, 2000):
        f.line(*p(0, v), *p(21, v), 1.5, L, "3 7"); f.text(80, p(0, v)[1], v, 14, "end", wt=500)
    pts = [p(i + 1, v) for i, v in enumerate(d)]; f.poly(pts, 4)
    low = {"H", "Li", "Na", "K", "B", "O", "Al", "S"}
    for (x, y), e in zip(pts, el):
        f.circ(x, y, 7, W if e in ("B", "O", "Al", "S") else B, B, 3.5)
        f.text(x, y + (24 if e in low else -20), e, 17, halo=True)
    f.save()


def potential():
    f = Fig("1.6.1-potential_curve", 760, 450)
    De, a, r0 = 436, 0.0194, 74
    U = lambda r: De * ((1 - math.exp(-a * (r - r0))) ** 2 - 1)
    p = f.axes(110, 20, 610, 370, "", "", (20, 320), (-600, 420)); f.cap(50, 205, "Potential energy", rot=-90)
    f.cap(415, 420, "Distance between nuclei")
    f.line(*p(20, 0), *p(320, 0), 3, L, "4 9"); f.text(96, p(0, 0)[1], "0", 18, "end")
    lo = next(r for r in range(20, 74) if U(r) < 410)
    f.plot(p, U, lo, 318, 140)
    x, y = p(74, -436); f.circ(x, y, 9); f.line(x, y, x, p(0, 0)[1], 3, M, "4 8")
    f.text(x + 18, y + 22, "74 pm, −436 kJ/mol", 19, "start")
    f.text(250, 70, "Too close: nuclei repel", 18, "start"); f.text(510, 145, "Far apart: no force", 18); f.text(400, 265, "Attraction pulls them in", 18, "start")
    f.save()


def dipole():
    f = Fig("1.6.4-dipole", 560, 270)
    f.ell(330, 165, 190, 92, V); f.ell(165, 165, 90, 62, V)
    f.ball(165, 165, 30, "H", W, size=26); f.ball(340, 165, 50, "Cl", B, size=32); f.line(197, 165, 288, 165, 7)
    f.text(118, 100, "δ+", 30); f.text(478, 100, "δ−", 30, halo=False)
    f.arr(165, 40, 345, 40, 5); f.line(182, 28, 182, 52, 5)
    f.save()


def lewis():
    f = Fig("1.7.1-lewis_structures", 820, 250); y = 105; s = 30
    f.mol({"o": (120, 85, "O"), "a": (65, 135, "H"), "b": (175, 135, "H")}, [("o", "a", 1), ("o", "b", 1)], s)
    f.lone(120, 85, 125, 25); f.lone(120, 85, 55, 25)
    f.mol({"n": (320, 90, "N"), "a": (255, 90, "H"), "b": (385, 90, "H"), "c": (320, 155, "H")}, [("n", "a", 1), ("n", "b", 1), ("n", "c", 1)], s); f.lone(320, 90, 90, 25)
    f.mol({"c": (535, y, "C"), "a": (465, y, "O"), "b": (605, y, "O")}, [("c", "a", 2), ("c", "b", 2)], s)
    for d in (135, 225): f.lone(465, y, d, 26)
    for d in (45, -45): f.lone(605, y, d, 26)
    f.mol({"a": (700, y, "N"), "b": (772, y, "N")}, [("a", "b", 3)], s); f.lone(700, y, 180, 24); f.lone(772, y, 0, 24)
    for x, t in ((120, "Water"), (320, "Ammonia"), (535, "Carbon dioxide"), (736, "Nitrogen")): f.cap(x, 215, t, 15)
    f.save()


def ozone():
    f = Fig("1.7.2-ozone_resonance", 720, 220); s = 32
    for x, l in ((150, 1), (560, 0)):
        a, b, c = (x, 85), (x - 85, 145), (x + 85, 145)
        f.mol({"a": (*a, "O"), "b": (*b, "O"), "c": (*c, "O")}, [("a", "b", 2 if l else 1), ("a", "c", 1 if l else 2)], s)
        f.lone(*a, 90, 26); f.text(a[0] + 26, 62, "+", 22)
        for (qx, qy), dbl, left in ((b, l, 1), (c, not l, 0)):
            ds = (180, 260) if left else (0, -80)
            for d in ds: f.lone(qx, qy, d, 27)
            if not dbl: f.lone(qx, qy, 100 if left else 80, 27); f.text(qx + (-32 if left else 32), qy - 28, "−", 24)
    f.arr(305, 120, 405, 120, 5, both=True)
    f.save()


def polarity():
    f = Fig("1.7.4-molecular_polarity", 760, 310); y = 130
    f.mol({"c": (190, y, "C"), "a": (80, y, "O"), "b": (300, y, "O")}, [("c", "a", 2), ("c", "b", 2)], 34)
    for a, b, t in ((165, 80, 148), (215, 300, 232)): f.arr(a, 75, b, 75, 5, M); f.line(t, 64, t, 86, 4, M)
    f.cap(190, 225, "Dipoles cancel", 16); f.cap(190, 262, "Nonpolar", 20)
    f.mol({"o": (570, 115, "O"), "a": (480, 185, "H"), "b": (660, 185, "H")}, [("o", "a", 1), ("o", "b", 1)], 34)
    f.arr(468, 150, 532, 100, 5, M); f.arr(672, 150, 608, 100, 5, M)
    f.arr(570, 82, 570, 18, 8); f.line(558, 70, 582, 70, 5)
    f.cap(570, 225, "Dipoles add up", 16); f.cap(570, 262, "Polar", 20)
    f.save()


def mo():
    f = Fig("1.7.5-mo_diagram", 800, 400)
    def box(x, y, k, s):
        f.rect(x - 24, y - 24, 48, 48, W, B, 4, 2)
        if k: f.arr(x - 8 * (k > 1), y + 15, x - 8 * (k > 1), y - 15, 3.5, s=9)
        if k > 1: f.arr(x + 8, y - 15, x + 8, y + 15, 3.5, s=9)
        if s: f.text(x, y + 42, s, 17)
    for cx, e, nm in ((175, 1, "H₂"), (625, 2, "He₂")):
        for y in (80, 260):
            f.line(cx - 100, 170, cx - 26, y, 2.5, L, "4 7"); f.line(cx + 100, 170, cx + 26, y, 2.5, L, "4 7")
        box(cx - 125, 170, e, "1s"); box(cx + 125, 170, e, "1s"); box(cx, 260, 2, "σ"); box(cx, 80, 0 if e == 1 else 2, "σ*")
        f.text(cx, 345, nm, 28, wt=700); f.cap(cx, 380, "Bond order " + ("1" if e == 1 else "0"), 16)
    f.arr(400, 310, 400, 40, 5); f.cap(424, 175, "Energy", 16, rot=-90)
    f.save()


def dispersion():
    f = Fig("1.8.1-dispersion", 730, 500)
    for i, (a, b, t) in enumerate([(0, 0, "Even clouds"), (-16, 0, "A random shift"), (-16, -16, "The neighbour follows")]):
        y = 85 + 160 * i
        for x, d in ((395, a), (610, b)):
            f.ell(x + d, y, 78, 62, V)
            if d: f.ell(x + d * 2.2, y, 38, 46, L)
            f.plus(x, y, 15)
            if d: f.text(x - 84 + d, y - 48, "δ−", 19); f.text(x + 76, y - 48, "δ+", 19)
        f.text(20, y, f"{i + 1}.", 24, "start"); f.text(52, y, t, 20, "start")
        if i == 2: f.arr(475, y, 498, y, 4, both=True, s=8)
    f.save()


def hydrides():
    f = Fig("1.8.2-hydride_boiling_points", 780, 480)
    p = f.axes(90, 25, 600, 390, "Period", "", (1.6, 5.2), (-200, 120)); f.cap(22, 215, "Boiling point (°C)", 17, rot=-90)
    for v in (-150, -100, -50, 0, 50, 100):
        f.line(*p(1.6, v), *p(5.2, v), 1.5, L, "3 7"); f.text(80, p(0, v)[1], str(v).replace("-", "−"), 15, "end", wt=500)
    for v in (2, 3, 4, 5): f.text(p(v, 0)[0], 428, v, 16)
    D = {"H₂O": ([100, -60, -41, -2], B, None, "H₂Te"), "HF": ([20, -85, -67, -35], M, "10 6", "HI"), "NH₃": ([-33, -88, -62, -17], B, "3 8", "SbH₃"), "CH₄": ([-161, -112, -88, -52], L, None, "SnH₄")}
    for k, (v, c, d, end) in D.items():
        pts = [p(i + 2, t) for i, t in enumerate(v)]; f.poly(pts, 4.5, c, dash=d)
        for q in pts: f.circ(*q, 6, W if d else c, c, 3)
        f.text(pts[0][0] + 14, pts[0][1] - (12 if k != "CH₄" else -12), k, 20, "start", halo=True); f.text(pts[3][0] + 16, pts[3][1], end, 17, "start")
    f.save()


def hbonds():
    f = Fig("1.8.2-hydrogen_bonds", 620, 500)
    def w(x, y, h1, h2, r=27, L1=62):
        for d in (h1, h2):
            hx, hy = polar(x, y, L1, d); f.line(x, y, hx, hy, 6); f.ball(hx, hy, 17, "H", W, size=18)
        f.ball(x, y, r, "O", B, size=24)
    c = (310, 210)
    ends = []
    for d in (218, -38):
        h = polar(*c, 62, d); o = polar(*c, 196, d); q = polar(*c, 166, d)
        g = polar(*c, 84, d); f.line(*g, *q, 4, M, "3 10"); ends.append(o)
    for d in (128, 52):
        h = polar(*c, 134, d); s = polar(*c, 32, d); e = polar(*c, 113, d); f.line(*s, *e, 4, M, "3 10"); ends.append(polar(*c, 196, d))
    w(*ends[0], 178, 282); w(*ends[1], 2, -102); w(*ends[2], -52, 52 + 128 - 20); w(*ends[3], 232, 232 - 212)
    w(*c, 218, -38)
    f.cap(310, 475, "Hydrogen bonds (dashed)", 16)
    f.save()


def lattice():
    f = Fig("1.8.4-ionic_lattice", 840, 330); r = 27; s = 58
    for X, sh in ((45, 0), (450, 1)):
        for j in range(4):
            for i in range(5):
                x = X + 27 + i * s + (s if sh and j < 2 else 0) ; y = 45 + j * s - (8 if sh and j < 2 else 0)
                (f.plus if (i + j) % 2 == 0 else f.minus)(x, y, r, **({"fill": V} if (i + j) % 2 else {}))
    f.arr(365, 130, 425, 130, 5); f.cap(190, 285, "Opposites face each other", 15); f.cap(620, 285, "Likes face likes: crack", 15)
    f.save()


def boxes(f, items, y, w=170, h=76, size=20):
    for x, t, fill in items:
        f.rect(x, y, w, h, fill, B, 4, 10)
        ls = t.split("\n")
        for i, l in enumerate(ls): f.text(x + w / 2, y + h / 2 + (i - (len(ls) - 1) / 2) * 25, l, size, c=W if fill == B else B)


def mole_map():
    f = Fig("2.2.2-mole_map", 840, 250)
    boxes(f, [(10, "GRAMS", W), (335, "MOLES", B), (660, "PARTICLES", W)], 87)
    f.arr(190, 105, 325, 105); f.text(257, 80, "÷ molar mass", 18); f.arr(325, 145, 190, 145); f.text(257, 172, "× molar mass", 18)
    f.arr(515, 105, 650, 105); f.text(582, 80, "× 6.022 × 10²³", 18); f.arr(650, 145, 515, 145); f.text(582, 172, "÷ 6.022 × 10²³", 18)
    f.save()


def stoich():
    f = Fig("2.4.1-stoichiometry_path", 860, 200)
    boxes(f, [(5, "grams of A", W), (235, "moles of A", V), (475, "moles of B", V), (705, "grams of B", W)], 60, 150)
    for a, b, t, u in ((160, 230, "÷ M", "of A"), (390, 470, "ratio", "B / A"), (630, 700, "× M", "of B")):
        f.arr(a, 98, b, 98); f.text((a + b) / 2, 72, t, 18); f.text((a + b) / 2, 124, u, 16, wt=500)
    for i, x in enumerate((195, 430, 665)): f.ball(x, 170, 16, str(i + 1), B, size=17)
    f.save()


def limiting():
    f = Fig("2.4.2-limiting_reagent", 800, 340)
    f.rect(10, 15, 330, 260, W, L, 4, 14); f.rect(460, 15, 330, 260, W, L, 4, 14); f.arr(360, 145, 440, 145, 6, s=16)
    N2 = lambda x, y: (f.ball(x - 17, y, 20, "N"), f.ball(x + 17, y, 20, "N"))
    H2 = lambda x, y: (f.ball(x - 11, y, 13, "H", W), f.ball(x + 11, y, 13, "H", W))
    def NH3(x, y):
        for d in (210, 270, 330): f.ball(*polar(x, y, 30, d), 13, "H", W)
        f.ball(x, y, 20, "N")
    for p in ((75, 60), (230, 115), (90, 205)): N2(*p)
    for p in ((180, 50), (290, 50), (60, 130), (150, 150), (290, 185), (200, 235)): H2(*p)
    for p in ((520, 60), (650, 65), (530, 180), (660, 190)): NH3(*p)
    N2(735, 130)
    f.cap(175, 310, "3 N₂ + 6 H₂", 20, sp=1); f.cap(625, 310, "4 NH₃ + 1 N₂ left over", 20, sp=1)
    f.save()


def hydration():
    f = Fig("2.5.1-hydration", 760, 350)
    for x, t, s in ((190, "Na⁺", 1), (570, "Cl⁻", 0)):
        r = 34 if s else 54
        f.ball(x, 160, r, t, B if s else L, size=24)
        for i in range(6):
            d = 30 + 60 * i; px, py = polar(x, 160, r + (30 if s else 42), d); f.water(px, py, d + 180 if s else d, 17)
    f.cap(190, 325, "Oxygen side in", 17); f.cap(570, 325, "Hydrogen side in", 17)
    f.save()


def electrolytes():
    f = Fig("2.5.3-electrolytes", 840, 320); random.seed(4)
    for k, (x, t, u) in enumerate([(30, "Strong", "all ions"), (310, "Weak", "a few ions"), (590, "Non-electrolyte", "no ions")]):
        f.beaker(x, 20, 210, 220, 180)
        sp = [(x + 32 + 49 * i + 24 * (j % 2 == 1) * (i < 3), 90 + 42 * j) for j in range(4) for i in range(4 - j % 2)]
        ions = {0: 14, 1: 4, 2: 0}[k]
        for i, (a, b) in enumerate(sp):
            if k == 0 or (k == 1 and i in (1, 5, 8, 12)): (f.plus if (i % 2 == 0 if k == 0 else i in (1, 8)) else f.minus)(a, b, 14)
            else: f.ball(a - 9, b, 11, "", B if k == 1 else L); f.ball(a + 9, b, 11, "", W if k == 1 else L)
        f.cap(x + 105, 270, t, 17); f.text(x + 105, 297, u, 17, wt=500)
    f.save()


def dilution():
    f = Fig("2.6.2-dilution", 660, 330)
    f.beaker(50, 20, 200, 240, 95); f.beaker(410, 20, 200, 240, 205); f.arr(285, 140, 375, 140, 6, s=16); f.cap(330, 112, "+ water", 15)
    a = [(75, 190), (108, 185), (145, 192), (182, 186), (222, 190), (80, 232), (118, 228), (155, 236), (190, 228), (226, 234)]
    b = [(440, 80), (500, 95), (575, 78), (450, 140), (535, 135), (585, 165), (440, 200), (500, 185), (540, 225), (470, 240)]
    for q in a + b: f.circ(*q, 8)
    f.cap(150, 295, "Concentrated", 17); f.cap(510, 295, "Dilute", 17)
    f.save()


def titration():
    f = Fig("2.6.3-titration", 560, 520)
    f.line(90, 490, 330, 490, 9); f.line(120, 490, 120, 30, 7); f.line(120, 120, 222, 120, 6)
    f.rect(224, 70, 32, 215, V, "none", 0, 0); f.path("M222,20 V290 L235,310 V335 M258,20 V290 L245,310 V335", 4.5)
    for i in range(12): f.line(222, 50 + 19 * i, 234 if i % 2 else 240, 50 + 19 * i, 2.5)
    f.line(222, 312, 262, 312, 7); f.circ(240, 352, 4)
    f.path("M196,460 L209,430 H271 L284,460 Q292,480 278,482 H202 Q188,480 196,460Z", 0, "none", L)
    f.path("M225,375 V400 L183,468 Q176,485 195,485 H285 Q304,485 297,468 L255,400 V375 M218,374 H262", 5)
    f.text(285, 140, "Burette: NaOH,", 20, "start"); f.text(285, 166, "known concentration", 20, "start")
    f.text(290, 312, "Tap", 20, "start"); f.text(320, 430, "Flask: acid, unknown,", 20, "start"); f.text(320, 456, "with indicator", 20, "start")
    f.save()


def gas_laws():
    f = Fig("2.7.1-gas_laws", 840, 320)
    p = f.axes(50, 25, 200, 180, "Volume", "Pressure"); f.plot(p, lambda v: .1 / v, .11, .97)
    p = f.axes(330, 25, 200, 180, "Temperature", "Volume"); f.line(*p(0, 0), *p(.35, .3), 5, L, "4 10"); f.line(*p(.35, .3), *p(.95, .815), 5)
    p = f.axes(610, 25, 200, 180, "Temperature", "Pressure"); f.line(*p(0, 0), *p(.35, .3), 5, L, "4 10"); f.line(*p(.35, .3), *p(.95, .815), 5)
    for x, t, e in ((150, "Boyle", "PV = constant"), (430, "Charles", "V/T = constant"), (710, "Gay-Lussac", "P/T = constant")):
        f.cap(x, 268, t, 18); f.text(x, 297, e, 18, wt=500)
    for x in (330, 610): f.text(x, 222, "0 K", 14, wt=500)
    f.save()


ALL = [isotopes, cathode_ray, gold_foil, h_levels, ionic_radii, ionization, potential, dipole, lewis, ozone, polarity, mo, dispersion,
       hydrides, hbonds, lattice, mole_map, stoich, limiting, hydration, electrolytes, dilution, titration, gas_laws]
if __name__ == "__main__":
    for fig in ALL: fig()
