"""Diagrams for Units 5 and 6."""
import math
from draw import *


def zz(x, y, k, l=48, up=True):
    """k corners of a skeletal zigzag, starting at (x, y)."""
    return [(x + i * l * .866, y - (l / 2 if (i % 2 == 1) == up else 0)) for i in range(k)]


def hexa(x, y, r=46): return [polar(x, y, r, 90 - 60 * i) for i in range(6)]


def ring(f, x, y, r=46, dbl=(0, 2, 4), circle=False):
    """Hexagon; dbl lists the sides (i to i+1, clockwise from the top) that are double."""
    h = hexa(x, y, r); f.poly(h, 4.5, close=True)
    for i in dbl:
        (a, b), (c, d) = h[i], h[(i + 1) % 6]; k = .8
        a, b, c, d = x + (a - x) * k, y + (b - y) * k, x + (c - x) * k, y + (d - y) * k
        t = .1; f.line(a + (c - a) * t, b + (d - b) * t, c - (c - a) * t, d - (d - b) * t, 4)
    if circle: f.circ(x, y, r * .58, "none", B, 4)
    return h


def styles():
    f = Fig("5.1.2-drawing_styles", 820, 530); y = 125
    at = {}; bo = []
    for i in range(4):
        x = 95 + 72 * i; at[i] = (x, y, "C")
        if i: bo.append((i - 1, i, 1))
        at[f"u{i}"] = (x, y - 62, "O" if i == 1 else "H"); at[f"d{i}"] = (x, y + 62, "H"); bo += [(i, f"u{i}", 1), (i, f"d{i}", 1)]
    at["l"] = (33, y, "H"); at["r"] = (373, y, "H"); at["h"] = (at["u1"][0] - 48, y - 92, "H"); bo += [(0, "l", 1), (3, "r", 1), ("u1", "h", 1)]
    f.mol(at, bo); f.cap(203, 235, "Full structural", 16)
    f.text(620, y, "CH₃CH(OH)CH₂CH₃", 28); f.cap(620, 235, "Condensed", 16)
    p = zz(120, 420, 4, 62); f.poly(p, 5); f.mol({"c": (*p[1], ""), "o": (p[1][0], p[1][1] - 62, "OH", "s")}, [("c", "o", 1)], 26, 5); f.cap(203, 500, "Skeletal", 16)
    c = (610, 385); f.mol({"c": (*c, ""), "o": (610, 312, "OH", "s"), "e": (545, 425, "CH₃CH₂", "e"), "m": (682, 405, "CH₃", "s"), "h": (650, 448, "H")}, [("c", "o", 1), ("c", "e", 1), ("c", "m", "wedge"), ("c", "h", "dash")], 24)
    f.cap(620, 500, "Wedge and dash (3D)", 16); f.line(20, 262, 800, 262, 2, L, "4 9"); f.line(410, 20, 410, 510, 2, L, "4 9")
    f.save()


def groups():
    f = Fig("5.1.3-functional_groups", 860, 620)
    def cell(i): return 15 + 210 * (i % 4), 10 + 205 * (i // 4)
    N = ["Alkene", "Alkyne", "Arene", "Halogenoalkane", "Alcohol", "Ether", "Aldehyde", "Ketone", "Carboxylic acid", "Ester", "Amine", "Amide"]
    for i, t in enumerate(N):
        x, y = cell(i); f.rect(x, y, 200, 192, W, L, 3, 12); f.text(x + 100, y + 168, t, 19)
        X, Y_ = x + 100, y + 80
        co = lambda a, b, lab, an="s": f.mol({"c": (X, Y_ + 10, "C"), "o": (X, Y_ - 48, "O"), "l": (X - 52, Y_ + 42, a), "r": (X + 52, Y_ + 42, lab, an)}, [("c", "o", 2), ("c", "l", 1), ("c", "r", 1)], 24)
        if t == "Alkene": f.mol({"a": (X - 32, Y_, "C"), "b": (X + 32, Y_, "C"), "1": (X - 66, Y_ - 36, ""), "2": (X - 66, Y_ + 36, ""), "3": (X + 66, Y_ - 36, ""), "4": (X + 66, Y_ + 36, "")}, [("a", "b", 2), ("a", "1", 1), ("a", "2", 1), ("b", "3", 1), ("b", "4", 1)], 26)
        if t == "Alkyne": f.mol({"a": (X - 32, Y_, "C"), "b": (X + 32, Y_, "C"), "1": (X - 82, Y_, ""), "2": (X + 82, Y_, "")}, [("a", "b", 3), ("a", "1", 1), ("b", "2", 1)], 26)
        if t == "Arene": ring(f, X, Y_, 50)
        if t == "Halogenoalkane": f.mol({"r": (X - 35, Y_, "R"), "x": (X + 35, Y_, "X")}, [("r", "x", 1)], 30); f.text(X, Y_ + 45, "X = F, Cl, Br, I", 15, wt=500)
        if t == "Alcohol": f.mol({"r": (X - 40, Y_, "R"), "x": (X + 24, Y_, "OH", "s")}, [("r", "x", 1)], 30)
        if t == "Ether": f.mol({"r": (X - 62, Y_, "R"), "o": (X, Y_, "O"), "x": (X + 62, Y_, "R")}, [("r", "o", 1), ("o", "x", 1)], 30)
        if t == "Aldehyde": co("R", 0, "H", "m")
        if t == "Ketone": co("R", 0, "R", "m")
        if t == "Carboxylic acid": co("R", 0, "OH")
        if t == "Ester": co("R", 0, "OR")
        if t == "Amine": f.mol({"r": (X - 42, Y_, "R"), "x": (X + 18, Y_, "NH₂", "s")}, [("r", "x", 1)], 30)
        if t == "Amide": co("R", 0, "NH₂")
    f.save()


def pentanes():
    f = Fig("5.2.2-pentane_isomers", 800, 260)
    f.poly(zz(45, 125, 5, 55), 5); p = zz(335, 125, 4, 55); f.poly(p, 5); f.line(*p[1], p[1][0], p[1][1] - 55, 5)
    for d in (45, 135, 225, 315): f.line(680, 100, *polar(680, 100, 55, d), 5)
    for x, t, b in ((140, "Pentane", "36 °C"), (406, "2-methylbutane", "28 °C"), (680, "2,2-dimethylpropane", "9.5 °C")): f.text(x, 195, t, 20); f.text(x, 226, f"boils at {b}", 18, wt=500)
    f.save()


def naming():
    f = Fig("5.3.1-naming_example", 700, 350); p = zz(110, 170, 6, 92)
    c2, c3 = p[1], p[2]; f.line(*c2, c2[0], c2[1] - 78, 9, L); f.poly([c3, (c3[0], c3[1] + 78), (c3[0] + 68, c3[1] + 117)], 9, L)
    f.poly(p, 6)
    for i, (x, y) in enumerate(p): f.ball(x + (-24 if i == 1 else 24 if i == 2 else 0), y + (-28 if i % 2 else 28) + (8 if i == 1 else -8 if i == 2 else 0), 15, str(i + 1), B, size=17)
    f.text(c2[0] + 18, c2[1] - 66, "methyl", 22, "start", M); f.text(c3[0] + 84, c3[1] + 108, "ethyl", 22, "start", M); f.text(600, 60, "hexane", 24, "end")
    f.text(350, 330, "3-ethyl-2-methylhexane", 24)
    f.save()


def cistrans():
    f = Fig("5.4.1-cis_trans", 760, 280)
    for x, t, r in ((190, "cis-but-2-ene", 1), (570, "trans-but-2-ene", 0)):
        g = ("CH₃", "H") if r else ("H", "CH₃")
        f.mol({"a": (x - 42, 110, "C"), "b": (x + 42, 110, "C"), "1": (x - 88, 52, "H₃C", "e", B), "2": (x - 88, 168, "H"), "3": (x + 88, 52, g[0], "s"), "4": (x + 88, 168, g[1], "s")}, [("a", "b", 2), ("a", "1", 1), ("a", "2", 1), ("b", "3", 1), ("b", "4", 1)], 26)
        f.text(x, 230, t, 23); f.text(x, 258, "methyls on the same side" if r else "methyls on opposite sides", 16, wt=500)
    f.save()


def enantiomers():
    f = Fig("5.4.2-enantiomers", 720, 330)
    f.line(360, 15, 360, 270, 4, L, "10 10"); f.cap(360, 298, "Mirror", 16)
    for x, s in ((180, -1), (540, 1)):
        c = (x, 145); P = lambda d, r=92: (x + s * r * math.cos(math.radians(d)), 145 - r * math.sin(math.radians(d)))
        f.mol({"c": (*c, "C"), "h": (*P(90), "H"), "f": (*P(205), "F"), "b": (*P(-15, 98), "Br"), "l": (*P(-62, 98), "Cl")}, [("c", "h", 1), ("c", "f", 1), ("c", "b", "wedge"), ("c", "l", "dash")], 28)
    f.save()


def rs():
    f = Fig("5.4.3-rs_configuration", 760, 380)
    for x, t, s in ((190, "R", 1), (570, "S", -1)):
        y = 155; P = {1: 90, 2: -30 if s > 0 else 210, 3: 210 if s > 0 else -30}
        for k, d in P.items(): f.line(*polar(x, y, 24, d), *polar(x, y, 78, d), 6); f.ball(*polar(x, y, 100, d), 24, str(k), B, size=24)
        f.circ(x, y, 24, V, B, 4); f.text(x, y, "4", 20, c=M)
        for a, b in ((62, 0), (-58, -122)):
            if s < 0: a, b = 180 - a, 180 - b
            p, q = polar(x, y, 122, a), polar(x, y, 122, b)
            f.path(f"M{n(p[0])},{n(p[1])} A122,122 0 0 {1 if s > 0 else 0} {n(q[0])},{n(q[1])}", 4.5, M); f.head(*q, b - 90 * s, 15, 4.5, M)
        f.text(x, 312, t, 34, wt=700); f.cap(x, 348, "Clockwise" if s > 0 else "Anticlockwise", 17)
    f.text(380, 275, "4 points away", 17, wt=500)
    f.save()


def hbr():
    f = Fig("5.5.1-hbr_addition", 860, 290)
    f.mol({"a": (45, 205, "CH₃"), "b": (105, 165, "CH"), "c": (190, 165, "CH₂", "s")}, [("a", "b", 1), ("b", "c", 2)], 24)
    f.mol({"h": (165, 65, "H"), "b": (245, 65, "Br")}, [("h", "b", 1)], 26); f.text(140, 46, "δ+", 17); f.text(276, 46, "δ−", 17)
    f.curl(150, 152, 120, 105, 148, 78); f.curl(205, 54, 225, 15, 243, 44)
    f.arr(285, 165, 335, 165, 5)
    f.mol({"a": (385, 205, "CH₃"), "b": (445, 165, "CH"), "c": (505, 205, "CH₃")}, [("a", "b", 1), ("b", "c", 1)], 24); f.text(445, 190, "+", 26, c=M)
    f.text(532, 75, "Br", 26); f.lone(532, 75, 180, 26); f.lone(532, 75, 90, 22); f.lone(532, 75, 0, 26); f.lone(532, 75, -90, 22); f.text(562, 55, "−", 24)
    f.curl(503, 84, 462, 95, 447, 145)
    f.arr(590, 165, 640, 165, 5)
    f.mol({"a": (685, 205, "CH₃"), "b": (748, 165, "CH"), "c": (811, 205, "CH₃"), "r": (748, 95, "Br")}, [("a", "b", 1), ("b", "c", 1), ("b", "r", 1)], 24)
    for x, t in ((150, "Propene + HBr"), (445, "Carbocation (secondary)"), (748, "2-bromopropane")): f.text(x, 262, t, 18, wt=500)
    f.save()


def benzene():
    f = Fig("5.5.3-benzene", 720, 220)
    ring(f, 110, 110, 75); f.arr(215, 110, 295, 110, 5, both=True); ring(f, 400, 110, 75, (1, 3, 5)); f.text(515, 110, "=", 44); ring(f, 620, 110, 75, (), True)
    f.save()


def eas():
    f = Fig("5.5.4-eas_mechanism", 840, 310); r = 62
    h = ring(f, 95, 180, r); f.text(210, 60, "E", 30); f.text(232, 46, "+", 24)
    m = ((h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2); f.curl(m[0] + 4, m[1] - 6, 140, 85, 190, 66)
    f.arr(210, 180, 300, 180, 5); f.text(255, 155, "slow", 19)
    h = ring(f, 410, 180, r, (2, 4)); f.mol({"c": (*h[0], ""), "e": (372, 66, "E"), "h": (450, 66, "H")}, [("c", "e", 1), ("c", "h", 1)], 28); f.text(h[1][0] + 18, h[1][1] - 8, "+", 28, c=M)
    f.curl(434, 92, 490, 105, (h[0][0] + h[1][0]) / 2 + 6, (h[0][1] + h[1][1]) / 2 - 5)
    f.arr(525, 180, 615, 180, 5); f.text(570, 155, "fast", 19)
    h = ring(f, 710, 180, r); f.mol({"c": (*h[0], ""), "e": (710, 58, "E")}, [("c", "e", 1)], 28); f.text(805, 180, "+ H⁺", 24)
    for x, t in ((95, "Ring attacks"), (410, "Ring broken"), (710, "Ring restored")): f.text(x, 282, t, 18, wt=500)
    f.save()


def sn():
    f = Fig("5.6.1-sn1_sn2", 920, 560)
    def tet(x, y, s, lab=""):
        """Three groups leaning away from side s; the fourth goes on side s."""
        f.mol({"c": (x, y, "C"), "1": (x - s * 30, y - 62, "A"), "2": (x - s * 48, y + 48, "B"), "3": (x - s * 2, y + 66, "D")}, [("c", "1", 1), ("c", "2", "wedge"), ("c", "3", "dash")], 22)
    f.cap(45, 28, "SN2", 24, a="start"); y = 130
    f.text(50, y, "Nu", 26); f.text(76, y - 18, "−", 22); f.lone(50, y, 0, 27); f.curl(84, y - 8, 125, y - 48, 166, y - 10)
    tet(185, y, 1); f.mol({"c": (185, y, "C"), "x": (258, y, "X")}, [("c", "x", 1)], 24); f.curl(222, y - 8, 240, y - 50, 258, y - 20)
    f.arr(290, y, 350, y, 5)
    f.brackets(375, 45, 230, 175, "‡"); f.mol({"c": (490, y, "C"), "n": (405, y, "Nu"), "x": (572, y, "X"), "1": (490, y - 62, "A"), "2": (462, y + 58, "B"), "3": (520, y + 52, "D")}, [("c", "n", "dots"), ("c", "x", "dots"), ("c", "1", 1), ("c", "2", "wedge"), ("c", "3", "dash")], 22)
    f.arr(640, y, 700, y, 5)
    tet(790, y, -1); f.mol({"c": (790, y, "C"), "n": (725, y, "Nu")}, [("c", "n", 1)], 24); f.text(855, y, "+ X⁻", 19)
    f.text(185, 236, "attack from behind", 17, wt=500); f.text(490, 240, "one step", 17, wt=500); f.text(780, 236, "turned inside out", 17, wt=500)
    f.line(20, 268, 860, 268, 2, L, "4 9")
    f.cap(45, 298, "SN1", 24, a="start"); y = 405
    tet(110, y, 1); f.mol({"c": (110, y, "C"), "x": (183, y, "X")}, [("c", "x", 1)], 24); f.curl(147, y - 8, 165, y - 50, 183, y - 20)
    f.arr(225, y, 300, y, 5); f.text(262, y - 24, "slow", 18); f.text(262, y + 26, "− X⁻", 18, wt=500)
    f.mol({"c": (410, y, "C"), "1": (410, y - 62, "A"), "2": (378, y + 52, "B"), "3": (446, y + 48, "D")}, [("c", "1", 1), ("c", "2", "wedge"), ("c", "3", "dash")], 22); f.text(430, y - 20, "+", 24, c=M)
    f.text(330, y - 40, "Nu⁻", 20, c=M); f.arr(352, y - 30, 388, y - 8, 3.5, M, s=10); f.text(498, y - 40, "Nu⁻", 20, c=M); f.arr(472, y - 30, 434, y - 6, 3.5, M, s=10)
    f.arr(535, y, 600, y, 5); f.text(567, y - 24, "fast", 18)
    tet(690, y, -1); f.mol({"c": (690, y, "C"), "n": (630, y, "Nu")}, [("c", "n", 1)], 22); f.text(765, y, "+", 26)
    tet(840, y, 1); f.mol({"c": (840, y, "C"), "n": (896, y, "Nu")}, [("c", "n", 1)], 22)
    f.text(110, 515, "leaving group goes first", 17, wt=500); f.text(410, 515, "flat carbocation", 17, wt=500); f.text(765, 515, "both mirror images", 17, wt=500)
    f.save()


def oxidation():
    f = Fig("5.6.2-alcohol_oxidation", 860, 540); s = 24
    def alc(x, y, a, b, c="H"): f.mol({"c": (x, y, "C"), "o": (x, y - 55, "OH", "s"), "r": (x - 58, y, a), "h": (x + 58, y, b), "d": (x, y + 52, c)}, [("c", "o", 1), ("c", "r", 1), ("c", "h", 1), ("c", "d", 1)], s)
    def car(x, y, b, an="m"): f.mol({"c": (x, y, "C"), "o": (x, y - 58, "O"), "r": (x - 52, y + 32, "R"), "h": (x + 52, y + 32, b, an)}, [("c", "o", 2), ("c", "r", 1), ("c", "h", 1)], s)
    ys = (90, 265, 440)
    for y, t in zip(ys, ("Primary", "Secondary", "Tertiary")): f.cap(10, y, t, 17, a="start")
    alc(225, ys[0], "R", "H"); f.arr(320, ys[0], 395, ys[0], 5); f.text(357, ys[0] - 24, "[O]", 20); car(480, ys[0] + 5, "H"); f.arr(575, ys[0], 650, ys[0], 5); f.text(612, ys[0] - 24, "[O]", 20); car(740, ys[0] + 5, "OH", "s")
    f.text(480, 158, "aldehyde", 18, wt=500); f.text(740, 158, "carboxylic acid", 18, wt=500)
    alc(225, ys[1], "R", "R"); f.arr(320, ys[1], 395, ys[1], 5); f.text(357, ys[1] - 24, "[O]", 20); car(480, ys[1] + 5, "R"); f.text(480, 333, "ketone", 18, wt=500); f.text(600, ys[1], "stops here", 19, "start", M)
    alc(225, ys[2], "R", "R", "R"); f.arr(320, ys[2], 395, ys[2], 5, L); f.line(345, ys[2] - 16, 369, ys[2] + 16, 5); f.line(345, ys[2] + 16, 369, ys[2] - 16, 5); f.text(420, ys[2], "no reaction: no H on the carbon", 19, "start", M)
    for y in (182, 357): f.line(10, y, 850, y, 2, L, "4 9")
    f.save()


def nucadd():
    f = Fig("5.6.3-nucleophilic_addition", 840, 290); s = 26; y = 140
    f.mol({"c": (170, y, "C"), "o": (170, y - 75, "O"), "a": (115, y + 45, "R"), "b": (225, y + 45, "R")}, [("c", "o", 2), ("c", "a", 1), ("c", "b", 1)], s); f.text(192, y - 14, "δ+", 17, "start"); f.text(192, y - 88, "δ−", 17, "start")
    f.text(45, y - 10, "Nu", s); f.text(72, y - 28, "−", 22); f.lone(45, y - 10, 0, 28); f.curl(80, y - 14, 115, y - 50, 150, y - 10); f.curl(184, y - 36, 218, y - 50, 190, y - 72)
    f.arr(270, y, 335, y, 5)
    def tet(x, o, an): f.mol({"c": (x, y, "C"), "o": (x, y - 75, o, an), "n": (x - 65, y, "Nu"), "a": (x - 30, y + 58, "R"), "b": (x + 55, y + 30, "R")}, [("c", "o", 1), ("c", "n", 1), ("c", "a", 1), ("c", "b", 1)], s)
    tet(440, "O", "m"); f.text(464, y - 92, "−", 24); f.lone(440, y - 75, 180, 20); f.lone(440, y - 75, 90, 20); f.lone(440, y - 75, 0, 20); f.text(515, 30, "H⁺", 24); f.curl(464, y - 80, 488, y - 70, 506, 46)
    f.arr(560, y, 625, y, 5); tet(735, "OH", "s")
    for x, t in ((150, "1. Attack"), (440, "2. Pick up H⁺"), (735, "3. Done")): f.text(x, 255, t, 20, wt=500)
    f.save()


def ester():
    f = Fig("5.6.4-esterification", 880, 270); s = 23; y = 125
    f.rect(122, 138, 148, 48, V, L, 3, 22, "6 7")
    f.mol({"m": (30, y + 36, "CH₃"), "c": (85, y, "C"), "o": (85, y - 62, "O"), "h": (140, y + 36, "OH", "s")}, [("m", "c", 1), ("c", "o", 2), ("c", "h", 1)], s); f.text(195, y + 36, "+", 24)
    f.mol({"h": (246, y + 36, "H"), "o": (300, y + 36, "O"), "e": (352, y + 36, "CH₂CH₃", "s")}, [("h", "o", 1), ("o", "e", 1)], s)
    f.equil(440, 512, y + 34); f.text(476, y - 6, "H⁺", 20)
    f.mol({"m": (560, y + 36, "CH₃"), "c": (615, y, "C"), "o": (615, y - 62, "O"), "x": (668, y + 36, "O"), "e": (718, y, "CH₂CH₃", "s")}, [("m", "c", 1), ("c", "o", 2), ("c", "x", 1), ("x", "e", 1)], s)
    f.text(836, y + 36, "+ H₂O", 23)
    for x, t in ((85, "ethanoic acid"), (335, "ethanol"), (655, "ethyl ethanoate"), (836, "water")): f.text(x, 222, t, 18, wt=500)
    f.save()


def curly():
    f = Fig("5.7.1-curly_arrows", 820, 250); y = 130
    f.text(60, y, "HO", 30); f.text(92, y - 22, "−", 24); f.lone(72, y, 0, 30); f.lone(72, y, 90, 24); f.lone(72, y, -90, 24)
    f.mol({"c": (225, y, "H₃C", "e"), "b": (325, y, "Br")}, [("c", "b", 1)], 30)
    f.curl(110, y - 10, 160, y - 75, 212, y - 24); f.curl(276, y - 10, 300, y - 70, 326, y - 26)
    f.arr(395, y, 475, y, 5); f.mol({"o": (535, y, "HO", "e"), "c": (600, y, "CH₃", "s")}, [("o", "c", 1)], 30); f.text(678, y, "+", 28); f.text(735, y, "Br", 30); f.text(766, y - 22, "−", 24)
    for d, r in ((90, 24), (180, 30), (0, 30), (-90, 24)): f.lone(735, y, d, r)
    f.ball(160, 38, 15, "1", B, size=17); f.ball(302, 42, 15, "2", B, size=17)
    f.text(225, 215, "from electrons, to atoms that want them", 18, wt=500)
    f.save()


def rmap():
    f = Fig("5.7.2-reaction_map", 880, 650); X = (125, 445, 765); Y = (50, 215, 380, 545)
    N = {"Alkane": (0, 0), "Alkene": (1, 0), "Ketone": (2, 0), "Halogenoalkane": (0, 1), "Alcohol": (1, 1), "Aldehyde": (2, 1), "Nitrile": (0, 2), "Ester": (1, 2), "Carboxylic acid": (2, 2), "Amine": (0, 3), "Amide": (1, 3)}
    def t(x, y, s, a="middle"): f.text(x, y, s, 17, a, M, 600, halo=True)
    f.arr(345, 50, 225, 50); t(285, 28, "H₂, Ni")
    f.arr(125, 78, 125, 184); t(137, 130, "Br₂, UV", "start")
    f.arr(350, 76, 205, 184); t(318, 100, "HBr", "end"); f.arr(238, 184, 384, 78); t(330, 158, "KOH, ethanol")
    f.arr(450, 78, 450, 184); t(462, 130, "H₂O, H⁺", "start"); f.arr(428, 184, 428, 78)
    f.arr(230, 215, 340, 215); t(285, 238, "NaOH(aq)")
    f.arr(545, 192, 668, 76); t(600, 128, "[O], secondary")
    f.arr(550, 215, 660, 215); t(605, 238, "[O], primary")
    f.arr(125, 243, 125, 349); t(137, 296, "KCN", "start"); f.path("M30,243 C8,330 8,440 40,514", 4); f.head(40, 514, -65); t(40, 448, "NH₃", "start")
    f.arr(125, 408, 125, 514); t(137, 450, "H₂, Ni", "start")
    f.arr(445, 243, 445, 349); t(457, 296, "+ acid, H⁺", "start"); f.arr(660, 380, 550, 380); t(605, 403, "+ alcohol, H⁺")
    f.arr(765, 243, 765, 349); t(777, 296, "[O]", "start")
    f.poly([(200, 408), (200, 468), (720, 468), (720, 412)], 4); f.head(720, 412, 90); t(460, 446, "H₃O⁺, heat")
    f.arr(230, 545, 340, 545); t(285, 568, "+ acid"); f.poly([(800, 408), (800, 545), (554, 545)], 4); f.head(554, 545, 180); t(680, 568, "+ amine (as acyl chloride)")
    for k, (i, j) in N.items():
        w = 196; f.rect(X[i] - w / 2, Y[j] - 26, w, 52, B if k in ("Alcohol", "Halogenoalkane") else V, B, 4, 10); f.text(X[i], Y[j], k, 20, c=W if k in ("Alcohol", "Halogenoalkane") else B)
    f.text(440, 625, "Alcohol back to alkene: concentrated H₂SO₄ and heat.  [O] = oxidizing agent", 17, wt=500)
    f.save()


def ir():
    f = Fig("5.7.3-ir_spectrum", 800, 400)
    p = f.axes(75, 20, 690, 290, "", "Transmittance", (-4000, -500), (0, 1.05))
    P = [(2980, 22, .5), (2940, 20, .38), (2900, 24, .25), (1715, 16, .86), (1460, 18, .32), (1415, 14, .25), (1365, 14, .5), (1170, 18, .55), (945, 16, .22), (760, 16, .18), (590, 18, .25)]
    f.plot(p, lambda v: .95 * math.prod(1 - a * math.exp(-((-v - c) / w) ** 2 / 2) for c, w, a in P), -4000, -500, 700, w=4)
    for v in (4000, 3000, 2000, 1500, 1000, 500): x = p(-v, 0)[0]; f.line(x, 310, x, 318, 3); f.text(x, 334, v, 16, wt=500)
    f.text(420, 372, "Wavenumber (cm⁻¹)", 19); x, y = p(-1715, .11); f.text(x - 18, y - 8, "C=O, 1715", 21, "end"); x, y = p(-2945, .24); f.text(x, y + 6, "C–H", 21)
    f.text(*p(-3450, .78), "no O–H here", 17, c=M, wt=500); x, y = p(-3450, .88); f.line(x - 62, y, x + 62, y, 2.5, L, "4 7"); f.cap(p(-950, 0)[0], 290, "Fingerprint", 14, c=M)
    f.save()


def peptide():
    f = Fig("5.7.4-peptide_bond", 820, 430); s = 24; y = 95
    def aa(x, r, first):
        f.mol({"n": (x, y, "H₂N" if first else "NH", "e" if first else "m"), "a": (x + 62, y, "CH"), "r": (x + 62, y + 58, r), "c": (x + 125, y, "C"), "o": (x + 125, y - 58, "O"), "h": (x + 175, y, "OH", "s")}, [("n", "a", 1), ("a", "r", 1), ("a", "c", 1), ("c", "o", 2), ("c", "h", 1)], s)
    f.rect(252, 70, 148, 50, V, L, 3, 22, "6 7") 
    aa(95, "R", 1); f.text(325, y, "+", 24); f.text(375, y, "H", s); f.line(388, y, 412, y, 4); aa(435, "R′", 0)
    f.arr(400, 170, 400, 232, 6, s=16); f.text(422, 200, "− H₂O", 22, "start")
    y2 = 320; f.rect(292, 240, 142, 110, V, "none", 0, 16)
    f.mol({"n": (130, y2, "H₂N", "e"), "a": (200, y2, "CH"), "r": (200, y2 + 58, "R"), "c": (318, y2, "C"), "o": (318, y2 - 58, "O"), "m": (405, y2, "NH"), "b": (490, y2, "CH"), "q": (490, y2 + 58, "R′"), "d": (570, y2, "C"), "p": (570, y2 - 58, "O"), "h": (630, y2, "OH", "s")},
          [("n", "a", 1), ("a", "r", 1), ("a", "c", 1), ("c", "o", 2), ("c", "m", 1), ("m", "b", 1), ("b", "q", 1), ("b", "d", 1), ("d", "p", 2), ("d", "h", 1)], s)
    f.cap(363, 378, "Peptide bond", 16)
    f.save()


def fullmap():
    f = Fig("6.2-full_mole_map", 880, 440); c = (300, 220)
    S = [("grams", 300, 45, "÷ M", 316, 130, "start"), ("particles", 90, 130, "÷ Nₐ", 180, 196, "middle"), ("litres of solution", 122, 320, "× c", 175, 258, "middle"), ("litres of gas", 300, 395, "PV/RT", 316, 310, "start"), ("charge (It)", 520, 345, "÷ F", 420, 262, "start")]
    for t, x, y, l, lx, ly, a in S:
        dx, dy = c[0] - x, c[1] - y; d = math.hypot(dx, dy); f.line(x, y, c[0] - dx / d * 72, c[1] - dy / d * 72, 4, M)
        f.head(c[0] - dx / d * 72, c[1] - dy / d * 72, math.degrees(math.atan2(-dy, dx)), 13, 4, M); w = 34 + len(t) * 10.5
        f.rect(x - w / 2, y - 25, w, 50, W, B, 4, 10); f.text(x, y, t, 19); f.text(lx, ly, l, 19, a, B, 600, halo=True)
    f.circ(*c, 64, B); f.text(300, 207, "moles", 22, c=W); f.text(300, 234, "of A", 22, c=W)
    f.circ(770, 220, 64, V, B, 5); f.text(770, 207, "moles", 22); f.text(770, 234, "of B", 22)
    f.line(372, 220, 698, 220, 12); f.path("M410,214 Q535,110 660,214", 5); [f.line(x, 214, x, 220 - 104 * .5 * 4 * ((x - 410) / 250) * (1 - (x - 410) / 250) - 3, 3) for x in (460, 510, 560, 610)]
    f.text(535, 140, "mole ratio", 22)
    f.save()


def haber():
    f = Fig("6.7.1-haber_process", 860, 350)
    def b(x, w, t, u, fill=W):
        f.rect(x, 80, w, 100, fill, B, 4.5, 12); c = W if fill == B else B; f.text(x + w / 2, 115, t, 20, c=c); f.text(x + w / 2, 146, u, 16, c=c, wt=500)
    b(110, 160, "Compress", "about 200 atm"); b(345, 180, "Iron catalyst", "400 to 500 °C", B); b(600, 160, "Cool", "NH₃ turns liquid", V)
    f.arr(20, 105, 102, 105, 5); f.text(52, 82, "N₂", 21); f.arr(20, 155, 102, 155, 5); f.text(52, 180, "3H₂", 21)
    f.arr(278, 130, 337, 130, 5); f.arr(533, 130, 592, 130, 5); f.arr(720, 188, 720, 262, 6, s=16); f.text(720, 288, "liquid NH₃", 21)
    f.poly([(640, 188), (640, 240), (190, 240), (190, 192)], 5, M, dash="12 9"); f.head(190, 190, 90, 14, 5, M); f.text(415, 266, "unreacted N₂ and H₂ go round again", 18, c=M)
    f.cap(190, 48, "Equilibrium", 15, c=M); f.cap(435, 48, "Kinetics", 15, c=M); f.cap(680, 48, "Structure", 15, c=M)
    f.save()


def lithium():
    f = Fig("6.7.2-lithium_ion", 800, 430)
    f.rect(70, 120, 660, 240, V, B, 5, 12); f.rect(85, 135, 190, 210, W, B, 4, 6); f.rect(525, 135, 190, 210, W, B, 4, 6); f.line(400, 125, 400, 355, 5, L, "10 9")
    for i in range(5): f.line(98, 155 + 42 * i, 262, 155 + 42 * i, 6, B); f.line(538, 155 + 42 * i, 702, 155 + 42 * i, 11, L)
    for x, y in ((130, 176), (215, 176), (170, 218), (235, 260), (140, 302), (585, 218), (660, 302)): f.ball(x, y, 14, "Li", B, size=13)
    for y in (205, 275): f.ball(325, y, 15, "Li", B, size=13); f.arr(348, y, 385, y, 4, M); f.arr(425, y, 500, y, 4, M)
    f.poly([(180, 132), (180, 55), (345, 55)], 5); f.poly([(455, 55), (620, 55), (620, 132)], 5); f.rect(345, 28, 110, 54, W, B, 5, 12); f.text(400, 55, "phone", 20)
    f.arr(215, 32, 300, 32, 4, M); f.text(200, 32, "e⁻", 21, "end", M); f.arr(490, 32, 575, 32, 4, M); f.text(590, 32, "e⁻", 21, "start", M)
    f.cap(180, 388, "Graphite (anode)", 16, sp=1); f.cap(620, 388, "Metal oxide (cathode)", 16, sp=1); f.cap(400, 388, "Separator", 14, c=M, sp=1); f.text(400, 415, "Li⁺ through the electrolyte", 16, c=M, wt=500)
    f.save()


def micelle():
    f = Fig("6.7.5-micelle", 820, 430)
    f.minus(55, 150, 24, True); p = zz(84, 158, 11, 27); f.poly([(79, 150)] + p, 5, M)
    f.text(55, 205, "head", 20); f.text(55, 229, "loves water", 16, wt=500); f.text(220, 205, "tail", 20); f.text(220, 229, "loves grease", 16, wt=500)
    c = (600, 215); f.circ(*c, 78, L); k = 18
    for i in range(k):
        a = math.radians(360 / k * i); pts = []
        for j in range(8):
            r = 148 - j * 13; o = 5 if j % 2 else -5; pts.append((c[0] + r * math.cos(a) - o * math.sin(a), c[1] + r * math.sin(a) + o * math.cos(a)))
        f.poly(pts, 3.5, M); f.minus(c[0] + 165 * math.cos(a), c[1] + 165 * math.sin(a), 17, True)
    f.circ(*c, 42, L); f.text(600, 215, "grease", 20)
    f.cap(600, 412, "Micelle", 17); f.cap(190, 412, "One soap molecule", 17)
    f.save()


ALL = [styles, groups, pentanes, naming, cistrans, enantiomers, rs, hbr, benzene, eas, sn, oxidation, nucadd, ester, curly, rmap, ir, peptide, fullmap, haber, lithium, micelle]
if __name__ == "__main__":
    for fig in ALL: fig()
