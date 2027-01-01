"""Diagrams for Units 3 and 4."""
import math, random
from draw import *


def system():
    f = Fig("3.1.2-system_surroundings", 760, 380)
    f.rect(8, 8, 744, 364, W, L, 4, 16); f.cap(380, 40, "Surroundings")
    f.beaker(285, 90, 190, 220, 160); f.cap(380, 230, "System", 20)
    f.arr(60, 180, 262, 180, 6, s=16); f.text(150, 152, "+ q, heat in", 19); f.arr(262, 270, 60, 270, 6, s=16); f.text(150, 298, "− q, heat out", 19)
    f.arr(700, 180, 498, 180, 6, s=16); f.text(605, 152, "+ w, work in", 19); f.arr(498, 270, 700, 270, 6, s=16); f.text(605, 298, "− w, work out", 19)
    f.save()


def mb(E, T): return 2 * math.sqrt(E / math.pi) * T ** -1.5 * math.exp(-E / T)


def boltzmann():
    f = Fig("3.2.1-boltzmann", 760, 420)
    p = f.axes(70, 20, 660, 330, "Energy of a particle", "Number of particles", (0, 8), (0, .56))
    for T, c in ((1.5, V), (.95, L)):
        xs = [4 + 4 * i / 40 for i in range(41)]
        f.poly([p(4, 0)] + [p(x, mb(x, T)) for x in xs] + [p(8, 0)], 0, "none", c, close=True)
    f.poly([p(0, 0), p(8, 0)], 6)
    f.plot(p, lambda e: mb(e, .95), 0, 8); f.plot(p, lambda e: mb(e, 1.5), 0, 8, c=M, dash="14 9")
    f.line(*p(4, 0), *p(4, .3), 3.5, B, "4 9"); f.text(*p(4, .33), "Eₐ", 24)
    f.text(*p(1.15, .5), "cooler", 20, "start"); f.text(*p(2.25, .27), "hotter", 20, "start", M)
    f.text(*p(4.3, .17), "enough energy to react", 18, "start")
    f.save()


def calorimeter():
    f = Fig("3.2.3-calorimeter", 640, 430)
    f.path("M120,90 L150,400 H350 L380,90", 7); f.path("M148,90 L172,378 H328 L352,90", 4)
    f.raw(f'<path d="M159,190 L174,374 H326 L341,190 Z" fill="{V}"/>')
    f.rect(108, 66, 284, 24, L, B, 4, 6)
    f.rect(208, 12, 14, 300, W, B, 3.5, 7); f.line(215, 150, 215, 300, 5); f.circ(215, 305, 11)
    f.poly([(300, 20), (300, 330)], 4.5); f.ell(290, 332, 34, 9, "none", B)
    for y, t, x in ((30, "Thermometer", 222), (78, "Lid", 392), (150, "Two foam cups", 376), (250, "Solution", 334), (330, "Stirrer", 326)):
        f.line(x + 8, y, 430, y, 2.5, L); f.text(440, y, t, 20, "start")
    f.save()


def heating():
    f = Fig("3.2.4-heating_curve", 820, 440)
    # one mole of water, -20 to 120 C: heat added in kJ
    seg = [18.02 * 2.09 * 20 / 1000, 6.01, 18.02 * 4.18 * 100 / 1000, 40.7, 18.02 * 2.01 * 20 / 1000]
    T = [-20, 0, 0, 100, 100, 120]; q = [0]
    for s in seg: q.append(q[-1] + s)
    p = f.axes(95, 20, 690, 340, "Heat added (kJ)", "Temperature (°C)", (0, 57), (-35, 135), xo=46, yo=66)
    for t in (0, 100): f.line(*p(0, t), *p(57, t), 1.5, L, "3 7"); f.text(84, p(0, t)[1], t, 17, "end")

    f.poly([p(a, b) for a, b in zip(q, T)], 6)
    for v in (10, 20, 30, 40, 50): f.text(p(v, 0)[0], 377, v, 14, wt=500)
    f.text(*p(.9, -24), "ice", 18, "start"); f.text(*p(3.8, 13), "melting", 18); f.text(*p(13, 45), "liquid water", 18, "start")
    f.text(*p(34, 112), "boiling: 40.7 kJ", 20); f.text(*p(54.6, 126), "steam", 18, "end")
    f.save()


def enth():
    f = Fig("3.3.1-enthalpy_diagrams", 800, 350)
    for x, t, a, b, s in ((60, "Exothermic", 90, 230, "ΔH < 0"), (470, "Endothermic", 230, 90, "ΔH > 0")):
        f.arr(x, 290, x, 25, 6); f.cap(x - 28, 160, "Enthalpy", 16, rot=-90)
        f.line(x + 30, a, x + 150, a, 7); f.text(x + 90, a + (-22 if a < b else 26), "reactants", 19)
        f.line(x + 175, b, x + 295, b, 7); f.text(x + 235, b + (-22 if b < a else 26), "products", 19)
        f.line(x + 150, a, x + 295, a, 2.5, L, "4 8"); f.arr(x + 235, a + (4 if a < b else -4), x + 235, b + (-7 if a < b else 7), 5, M)
        f.text(x + 248, 160, s, 20, "start", halo=True); f.cap(x + 160, 325, t, 18)
    f.save()


def hess():
    f = Fig("3.3.3-hess_cycle", 720, 360)
    f.rect(20, 30, 190, 66, V, B, 4, 10); f.text(115, 63, "C + O₂", 24)
    f.rect(500, 30, 200, 66, V, B, 4, 10); f.text(600, 63, "CO + ½O₂", 24)
    f.rect(265, 270, 190, 66, B, B, 4, 10); f.text(360, 303, "CO₂", 26, c=W)
    f.arr(222, 63, 488, 63, 6, s=16); f.text(355, 36, "ΔH = −110.5 kJ", 20)
    f.arr(130, 108, 262, 262, 6, M, s=16); f.text(178, 200, "−393.5", 20, "end"); f.arr(458, 262, 590, 108, 6, M, s=16); f.text(544, 200, "+283.0", 20, "start")
    f.text(360, 150, "−393.5 + 283.0", 19, wt=500); f.text(360, 177, "= −110.5", 19, wt=500)
    f.save()


def born():
    f = Fig("3.3.5-born_haber", 820, 560)
    Y = lambda e: 480 - (e + 411) * .385
    f.arr(40, 545, 40, 15, 6); f.cap(16, 280, "Enthalpy", 16, rot=-90)
    L_ = [(0, 80, 330, "Na(s) + ½Cl₂(g)", "t"), (107, 190, 440, "Na(g) + ½Cl₂(g)", "t"), (603, 300, 560, "Na⁺(g) + e⁻ + ½Cl₂(g)", "t"), (724, 410, 790, "Na⁺(g) + e⁻ + Cl(g)", "t"), (375, 540, 790, "Na⁺(g) + Cl⁻(g)", "r"), (-411, 80, 790, "NaCl(s)", "b")]
    for e, a, b, t, w in L_:
        f.line(a, Y(e), b, Y(e), 5); f.text({"b": a + 8, "t": a + 8, "r": a + 8}[w] if w != "r" else 556, Y(e) + (20 if w in "b" else -19) if w != "r" else Y(e) - 19, t, 18, "start", halo=True)
    def st(x, a, b, t, side="start", c=B):
        f.arr(x, Y(a) + (-3 if b > a else 3), x, Y(b) + (5 if b > a else -5), 5, c); f.text(x + (12 if side == "start" else -12), (Y(a) + Y(b)) / 2, t, 18, side, halo=True)
    st(290, 0, 107, "+107"); st(415, 107, 603, "+496"); st(545, 603, 724, "+121"); st(770, 724, 375, "−349", "end"); st(720, 375, -411, "−786 lattice", "end"); st(130, 0, -411, "−411")
    f.save()


def microstates():
    f = Fig("3.4.1-microstates", 820, 260); random.seed(3)
    A = [(40, 45), (95, 70), (150, 40), (60, 110), (125, 105), (165, 130), (35, 165), (90, 160), (145, 175), (168, 82)]
    Bp = [(50, 50), (150, 70), (90, 110), (40, 160), (160, 165), (235, 45), (320, 65), (275, 110), (225, 160), (330, 155)]
    for X, P, t in ((15, A, "All left: 1 way"), (435, Bp, "Five each side: 252 ways")):
        f.rect(X, 15, 370, 180, V, B, 5, 10); f.line(X + 185, 15, X + 185, 70, 4, L); f.line(X + 185, 140, X + 185, 195, 4, L)
        for x, y in P: f.circ(X + x, y + 2, 10)
        f.cap(X + 185, 230, t, 17, sp=1)
    f.save()


def gsigns():
    f = Fig("3.6.1-gibbs_signs", 800, 430)
    p = f.axes(70, 20, 520, 370, "", "", (0, 1), (-1, 1)); f.cap(38, 205, "ΔG", 20, sp=0); f.cap(330, 415, "Temperature", 17)
    f.raw(f'<rect x="73" y="205" width="517" height="182" fill="{V}"/>'); f.line(*p(0, 0), *p(1, 0), 4, M);
    for a, b, c, d, t in ((.35, .85, M, None, "ΔH +, ΔS −: never"), (.7, -.55, B, None, "ΔH +, ΔS +: when hot"), (-.7, .5, B, "12 9", "ΔH −, ΔS −: when cold"), (-.35, -.85, M, "3 9", "ΔH −, ΔS +: always")):
        f.line(*p(0.01, a), *p(1, b), 5, c, d); f.text(600, p(0, b)[1], t, 17, "start")
    f.text(100, 368, "spontaneous below the line", 16, "start", wt=500); f.text(600, 205, "ΔG = 0", 17, "start", M)
    f.save()


def valley():
    f = Fig("3.6.4-gibbs_valley", 760, 420)
    p = f.axes(85, 20, 640, 320, "", "G of the mixture", (0, 1), (-1, .75))
    R = lambda x: (x * math.log(x) if x > 0 else 0) + ((1 - x) * math.log(1 - x) if x < 1 else 0)
    k = .9; g = lambda x: .35 - k * x + .62 * R(x)
    f.plot(p, g, 0, 1, 160); xm = 1 / (1 + math.exp(-k / .62)); x, y = p(xm, g(xm))
    f.circ(x, y, 10); f.line(x, y, x, 340, 3, M, "4 8"); f.text(x + 12, y - 36, "equilibrium: ΔG = 0", 19, "end")
    q = lambda v: (p(v, g(v))[0], p(v, g(v))[1] - 30)
    f.arr(*q(.2), *q(.36), 4, M); f.text(q(.3)[0], q(.3)[1] - 26, "Q < K, goes forward", 18, "start")
    f.arr(*q(.995), *q(.94), 4, M, s=9); f.text(718, q(1)[1] - 24, "Q > K", 18)
    f.cap(85, 366, "Pure reactants", 15, a="start"); f.cap(725, 366, "Pure products", 15, a="end")
    f.save()


def stability():
    f = Fig("3.7.3-stability", 760, 400)
    f.path("M60,110 C110,110 130,190 185,190 C245,190 260,70 325,70 C420,70 440,345 540,345 C620,345 640,290 700,270", 7)
    f.circ(185, 166, 21); f.circ(540, 321, 21, W, B, 5)
    f.arr(345, 185, 345, 77, 4, M, both=True); f.line(185, 190, 420, 190, 2.5, L, "4 8"); f.text(334, 135, "barrier", 20, "end")
    f.arr(672, 194, 672, 340, 4, M, both=True); f.line(440, 190, 690, 190, 2.5, L, "4 8"); f.line(560, 345, 690, 345, 2.5, L, "4 8"); f.text(660, 232, "ΔG < 0", 20, "end")
    f.text(185, 225, "kinetically stable", 19); f.text(540, 375, "thermodynamically stable", 19)
    f.arr(30, 380, 30, 30, 6); f.cap(56, 300, "Energy", 16, rot=-90)
    f.save()


def rate_curve():
    f = Fig("4.1.1-rate_curve", 720, 400)
    p = f.axes(75, 20, 610, 310, "Time", "Concentration", (0, 10), (0, 1.08))
    f.plot(p, lambda t: .12 + .88 * math.exp(-t / 2.2), 0, 10); f.plot(p, lambda t: .88 * (1 - math.exp(-t / 2.2)), 0, 10, c=M)
    f.line(*p(0, 1), *p(2.35, .06), 3.5, B, "5 9")
    f.text(*p(8, .2), "reactant", 20); f.text(*p(8, .94), "product", 20, c=M); 
    f.text(*p(2.9, .09), "slope = initial rate", 18, "start")
    f.save()


def collision():
    f = Fig("4.1.2-collision", 800, 380)
    def no(x, y, flip):
        a, b = (("O", W), ("N", B)) if not flip else (("N", B), ("O", W)); f.ball(x, y, 26, a[0], a[1]); f.ball(x + 42, y, 26, b[0], b[1])
    def o3(x, y): f.ball(x + 42, y - 24, 26, "O", W); f.ball(x, y, 26, "O", W); f.ball(x + 84, y, 26, "O", W)
    no(50, 90, 0); f.arr(132, 90, 172, 90, s=11); o3(218, 95); f.arr(365, 90, 430, 90, 6, s=16)
    f.ball(490, 90, 26, "O", W); f.ball(572, 90, 26, "O", W); f.ball(531, 74, 26, "N"); f.ball(685, 90, 26, "O", W); f.ball(727, 90, 26, "O", W); f.text(628, 90, "+", 30)
    f.cap(400, 158, "N meets O: reaction", 17); f.line(40, 195, 760, 195, 2, L, "4 9")
    no(50, 280, 1); f.arr(132, 280, 172, 280, s=11); o3(218, 285); f.arr(365, 280, 430, 280, 6, s=16)
    f.arr(505, 280, 465, 280, s=11); no(545, 280, 1); o3(655, 285); f.cap(400, 350, "O meets O: they bounce off", 17)
    f.save()


def prof(f, x, y, w, h, a, b, t, xl="Reaction progress", dash=None, c=B, ax=True):
    if ax: f.poly([(x, y), (x, y + h), (x + w, y + h)], 6); f.cap(x + w / 2, y + h + 26, xl, 16); f.cap(x - 22, y + h / 2, "Energy", 16, rot=-90)
    Y = lambda v: y + h - v * h; x0, x1 = x + .06 * w, x + .94 * w; m = x + .5 * w
    f.path(f"M{x0},{Y(a)} H{x + .2 * w} C{x + .36 * w},{Y(a)} {x + .38 * w},{Y(t)} {m},{Y(t)} S{x + .64 * w},{Y(b)} {x + .8 * w},{Y(b)} H{x1}", 5.5, c, dash=dash)
    return Y


def profiles():
    f = Fig("4.2.2-energy_profiles", 820, 360)
    for x, a, b, t in ((55, .45, .18, "Exothermic"), (475, .2, .5, "Endothermic")):
        Y = prof(f, x, 15, 320, 265, a, b, .9); X = x + 160; f.line(x + 64, Y(a), x + 300, Y(a), 2.5, L, "4 8")
        f.arr(X, Y(a), X, Y(.9) + 6, 4, M, both=True); f.text(X + 10, Y(.62), "Eₐ", 22, "start", halo=True)
        f.arr(x + 282, Y(a), x + 282, Y(b) + (-6 if a > b else 6), 4, M); f.text(x + 274, Y((a + b) / 2), "ΔH", 20, "end", halo=True)
        f.text(x + 46, Y(a) - 20, "reactants", 16, wt=500); f.text(x + 280, Y(b) + (22 if a > b else -20), "products", 16, wt=500); f.cap(x + 160, 342, t, 17)
    f.save()


def arrhenius():
    f = Fig("4.2.3-arrhenius_plot", 700, 400)
    p = f.axes(85, 20, 580, 310, "", "", (0, 1), (0, 1)); f.text(50, 175, "ln k", 24); f.text(375, 358, "1/T", 24)
    a, b = p(.08, .9), p(.93, .12); f.line(*a, *b, 5.5)
    for t, d in ((.15, .02), (.35, -.02), (.55, .02), (.75, -.015), (.92, .01)):
        x = .08 + .85 * t; f.circ(*p(x, .9 - .78 * t + d), 8, W, B, 4)
    u = p(.42, .588); v = p(.64, .386); f.poly([u, (u[0], v[1]), v], 3, M, dash="4 8"); f.text(430, 130, "slope = −Eₐ/R", 22, "start")
    f.cap(95, 358, "Hot", 16, a="start"); f.cap(660, 358, "Cold", 16, a="end")
    f.save()


def rate_laws():
    f = Fig("4.3.2-integrated_rate_laws", 840, 300)
    for x, t, y, up, s in ((50, "Zero order", "[A]", 0, "slope = −k"), (330, "First order", "ln [A]", 0, "slope = −k"), (610, "Second order", "1/[A]", 1, "slope = +k")):
        p = f.axes(x, 40, 200, 165, "Time", ""); f.text(x, 20, y, 21)
        f.line(*p(.03, .2 if up else .88), *p(.93, .9 if up else .15), 5.5); f.text(x + (20 if up else 195), 52, s, 17, "start" if up else "end", wt=500); f.cap(x + 100, 272, t, 17)
    f.save()


def catalyst():
    f = Fig("4.4.1-catalyst_profile", 720, 430)
    Y = prof(f, 75, 15, 610, 340, .42, .15, .94); prof(f, 75, 15, 610, 340, .42, .15, .66, dash="14 10", c=M, ax=False)
    f.line(230, Y(.42), 660, Y(.42), 2.5, L, "4 8"); f.arr(640, Y(.42), 640, Y(.15) - 7, 4, M); f.text(628, Y(.29), "ΔH", 21, "end")
    f.text(440, Y(.9), "without catalyst", 20, "start"); f.text(372, Y(.5), "with catalyst", 19, "middle", M)
    f.text(165, Y(.42) - 22, "reactants", 18); f.text(600, Y(.15) + 24, "products", 18)
    f.save()


def surface():
    f = Fig("4.4.2-surface_catalysis", 840, 290)
    for k, t in enumerate(("Adsorb", "Weaken", "Combine", "Leave")):
        x = 15 + 210 * k
        for i in range(6): f.circ(x + 15 + 30 * i, 205, 14, L, B, 3)
        for i in range(5): f.circ(x + 30 + 30 * i, 226, 14, L, B, 3)
        H = lambda a, b: f.ball(a, b, 12, "H", W, size=14); C = lambda a, b: f.ball(a, b, 18, "C", B, size=17)
        if k == 0:
            H(x + 30, 70); H(x + 50, 70); f.line(x + 105, 70, x + 145, 70, 11); f.line(x + 105, 70, x + 145, 70, 4, W); C(x + 105, 70); C(x + 148, 70); f.arr(x + 40, 95, x + 40, 145); f.arr(x + 126, 100, x + 126, 150)
        if k == 1: H(x + 15, 179); H(x + 48, 179); f.line(x + 105, 170, x + 148, 170, 6); C(x + 105, 172); C(x + 148, 172)
        if k == 2:
            H(x + 45, 179); f.line(x + 82, 150, x + 62, 172, 3, M, "3 7"); f.line(x + 95, 165, x + 138, 165, 6); f.line(x + 142, 160, x + 164, 138, 5); C(x + 95, 168); C(x + 138, 166); H(x + 166, 136); f.arr(x + 50, 160, x + 72, 148, 3, M, s=9)
        if k == 3:
            f.line(x + 68, 80, x + 112, 80, 6); f.line(x + 68, 80, x + 46, 58, 5); f.line(x + 112, 80, x + 134, 58, 5); C(x + 68, 80); C(x + 112, 80); H(x + 44, 56); H(x + 136, 56); f.arr(x + 90, 165, x + 90, 112)
        f.cap(x + 90, 268, f"{k + 1}. {t}", 17)
    f.save()


def enzyme():
    f = Fig("4.4.3-enzyme_kinetics", 720, 400)
    p = f.axes(90, 20, 595, 310, "Substrate concentration", "", (0, 10), (0, 1.15), xo=50); f.cap(62, 275, "Rate", rot=-90)
    f.plot(p, lambda s: s / (s + 1), 0, 10); f.line(*p(0, 1), *p(10, 1), 3, M, "5 9"); f.text(80, p(0, 1)[1], "Vₘₐₓ", 18, "end")
    f.poly([p(0, .5), p(1, .5), p(1, 0)], 3, M, dash="4 8"); f.text(80, p(0, .5)[1], "½Vₘₐₓ", 18, "end"); f.circ(*p(1, .5), 8); f.text(p(1, 0)[0], 352, "Kₘ", 20)
    f.text(*p(6.5, .72), "every active site busy", 19)
    f.o = [s.replace("Vₘₐₓ", 'V<tspan font-size="13" dy="5">max</tspan>') .replace("Kₘ", 'K<tspan font-size="14" dy="5">m</tspan>') for s in f.o]
    f.save()


def equilibrium():
    f = Fig("4.5.1-dynamic_equilibrium", 840, 330)
    p = f.axes(60, 20, 330, 240, "Time", "Concentration", (0, 10), (0, 1.08)); e = lambda t: math.exp(-t / 1.6)
    f.plot(p, lambda t: .3 + .7 * e(t), 0, 10); f.plot(p, lambda t: .7 * (1 - e(t)), 0, 10, c=M); f.text(*p(7.8, .2), "reactant", 19); f.text(*p(7.8, .8), "product", 19, c=M)
    p = f.axes(490, 20, 330, 240, "Time", "Rate", (0, 10), (0, 1.08))
    f.plot(p, lambda t: .4 + .6 * e(t), 0, 10); f.plot(p, lambda t: .4 - .4 * e(t), 0, 10, c=M, dash="13 9"); f.text(*p(1.6, .85), "forward", 19, "start"); f.text(*p(2.6, .17), "reverse", 19, "start", M); f.text(*p(7.3, .53), "equal", 19)
    f.save()


def qk():
    f = Fig("4.5.2-q_versus_k", 760, 220)
    f.line(40, 110, 720, 110, 6); f.line(380, 82, 380, 138, 7); f.text(380, 56, "K", 32)
    for x, t, d, u in ((180, "Q < K", 1, "makes products"), (580, "Q > K", -1, "makes reactants")):
        f.circ(x, 110, 11); f.text(x, 76, t, 23); f.arr(x + 20 * d, 110, x + 150 * d, 110, 7, M, s=18); f.cap(x, 152, u, 16)
    f.text(380, 196, "Q = K: equilibrium", 18, wt=500)
    f.save()


def conj():
    f = Fig("4.6.1-conjugate_pairs", 760, 270)
    for x, t, u in ((90, "NH₃", "base"), (270, "H₂O", "acid"), (500, "NH₄⁺", "acid"), (680, "OH⁻", "base")): f.text(x, 135, t, 30); f.text(x, 167, u, 17, wt=500, c=M)
    f.text(180, 135, "+", 28); f.text(592, 135, "+", 28); f.equil(340, 420, 135)
    f.path("M90,108 V62 H500 V108", 4, M); f.cap(295, 38, "Conjugate pair", 16); f.path("M270,188 V222 H680 V188", 4, M); f.cap(475, 248, "Conjugate pair", 16)
    f.save()


def ph():
    f = Fig("4.6.2-ph_scale", 840, 250); X = lambda v: 45 + v * 53.5
    for i in range(14):
        f.raw(f'<rect x="{n(X(i))}" y="100" width="54" height="44" fill="{B if i < 3 else M if i < 5 else L if i < 7 else V if i < 10 else L if i < 12 else M}"/>')
    f.rect(45, 100, 749, 44, "none", B, 4, 3)
    for i in range(15): f.line(X(i), 144, X(i), 153, 3); f.text(X(i), 170, i, 17)
    for v, t, up in ((1.5, "stomach acid", 1), (2.3, "lemon", 2), (5, "coffee", 1), (7, "pure water", 1), (8.1, "sea water", 2), (10, "soap", 1), (13.5, "drain cleaner", 1)):
        y = 74 if up == 1 else 36; f.line(X(v), 100, X(v), y + 13, 2.5); f.circ(X(v), 100, 5); f.text(min(X(v), 775) - (24 if v == 1.5 else 0), y, t, 17)
    f.cap(X(0), 215, "← More acidic", 17, a="start"); f.cap(X(7), 215, "Neutral", 17); f.cap(X(14), 215, "More basic →", 17, a="end")
    f.save()


def pH(V_, Ka, Ca=.1, Va=25, Cb=.1):
    lo, hi = -14, 14; tot = Va + V_; A, Na = Ca * Va / tot, Cb * V_ / tot
    for _ in range(80):
        m = (lo + hi) / 2; h = 10 ** -m; a = A * Ka / (Ka + h)
        if Na + h - 1e-14 / h - a > 0: lo = m
        else: hi = m
    return m


def titration_curves():
    f = Fig("4.6.5-titration_curves", 760, 480)
    p = f.axes(85, 20, 640, 385, "Volume of NaOH (mL)", "pH", (0, 50), (0, 14), xo=54, yo=55)
    for v in range(0, 15, 2): f.text(74, p(0, v)[1], v, 16, "end", wt=500)
    for v in (10, 20, 30, 40, 50): f.text(p(v, 0)[0], 418, v, 14, wt=500)
    xs = [i / 10 for i in range(0, 501)] + [24.9 + i / 200 for i in range(41)]; xs.sort()
    f.line(*p(25, 0), *p(25, 13.3), 2.5, L, "4 8")
    f.poly([p(x, pH(x, 1e6)) for x in xs], 5); f.poly([p(x, pH(x, 1.8e-5)) for x in xs], 5, M, dash="14 9")
    f.circ(*p(25, 7), 9); e = pH(25, 1.8e-5); f.circ(*p(25, e), 9, W, B, 4)
    f.text(*p(26.6, 7), "equivalence, pH 7.0", 18, "start"); f.text(*p(26.6, e), f"equivalence, pH {e:.1f}", 18, "start")
    f.circ(*p(12.5, 4.74), 6, W, M, 4); f.text(*p(13, 3.9), "buffer region", 18, c=M); f.text(*p(3, 2.0), "strong acid", 18, "start"); f.text(*p(1.2, 4.9), "weak acid", 18, "start", M)
    f.save()


def galvanic():
    f = Fig("4.7.3-galvanic_cell", 800, 500)
    f.beaker(70, 240, 250, 210, 155); f.beaker(480, 240, 250, 210, 155)
    f.rect(125, 190, 42, 225, L, B, 4, 3); f.rect(633, 190, 42, 225, M, B, 4, 3); f.text(146, 220, "Zn", 20); f.text(654, 220, "Cu", 20, c=W)
    f.poly([(146, 190), (146, 75), (350, 75)], 5); f.poly([(450, 75), (654, 75), (654, 190)], 5); f.circ(400, 75, 48, W, B, 5); f.text(400, 75, "1.10 V", 21)
    f.arr(215, 52, 305, 52, 4, M); f.text(260, 30, "e⁻", 22, c=M); f.arr(500, 52, 590, 52, 4, M); f.text(545, 30, "e⁻", 22, c=M)
    d = "M255,345 V225 Q255,180 300,180 H500 Q545,180 545,225 V345"; f.path(d, 38, B); f.path(d, 30, W)
    f.cap(400, 180, "Salt bridge", 15);
    f.arr(390, 226, 305, 226, 3.5, M, s=10); f.text(366, 248, "anions", 17, c=M); f.arr(410, 226, 495, 226, 3.5, M, s=10); f.text(434, 248, "cations", 17, c=M)
    f.text(212, 385, "Zn²⁺", 20); f.text(212, 420, "SO₄²⁻", 18, wt=500); f.text(590, 385, "Cu²⁺", 20); f.text(580, 420, "SO₄²⁻", 18, wt=500)
    f.cap(195, 478, "Anode: oxidation", 16, sp=1); f.cap(605, 478, "Cathode: reduction", 16, sp=1)
    f.save()


def triangle():
    f = Fig("4.7.4-e_k_g_triangle", 700, 430)
    P = {"ΔG°": (350, 70), "K": (110, 350), "E°": (590, 350)}
    f.poly(P.values(), 6, close=True)
    for t, (x, y) in P.items(): f.circ(x, y, 50, B if t == "ΔG°" else V, B, 5); f.text(x, y, t, 28, c=W if t == "ΔG°" else B)
    f.text(200, 190, "ΔG° = −RT ln K", 21, "end"); f.text(500, 190, "ΔG° = −nFE°", 21, "start"); f.text(350, 388, "E° = (RT/nF) ln K", 21)
    f.save()


ALL = [system, boltzmann, calorimeter, heating, enth, hess, born, microstates, gsigns, valley, stability, rate_curve, collision, profiles, arrhenius,
       rate_laws, catalyst, surface, enzyme, equilibrium, qk, conj, ph, titration_curves, galvanic, triangle]
if __name__ == "__main__":
    for fig in ALL: fig()
