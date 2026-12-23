"""Arte vectorial de la sudadera FIBO (todo en trazos, 1 tinta blanca).
pip install potracer fonttools pillow numpy shapely svgpathtools scipy · python3 arte.py"""
import math, os
import numpy as np, potrace
from PIL import Image
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely import affinity
from svgpathtools import parse_path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
H = os.path.dirname(os.path.abspath(__file__))
F = {k: TTFont(f"{H}/{v}") for k, v in dict(sans="Archivo-ExtraBold.ttf", serif="DMSerif-Italic.ttf").items()}

def text(s, x, y, size, font="sans", track=0, anchor="l", rot=0, about=(0, 0)):
    f = F[font]; gs = f.getGlyphSet(); cm = f.getBestCmap(); k = size / f["head"].unitsPerEm
    adv = [gs[cm[ord(c)]].width * k + track * size for c in s]; w = sum(adv) - track * size
    x -= {"l": 0, "r": w, "m": w / 2}[anchor]
    c0, s0 = math.cos(rot), math.sin(rot); ax, ay = about; out = SVGPathPen(gs, lambda v: f"{v:.2f}")
    for ch, a in zip(s, adv):
        dx, dy = x - ax, y - ay
        t = (k * c0, k * s0, k * s0, -k * c0, ax + dx * c0 - dy * s0, ay + dx * s0 + dy * c0)
        rec = DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(rec); rec.replay(TransformPen(out, t)); x += a
    return out.getCommands(), w

def logo(x, y, w, rot=0, about=(0, 0)):
    im = Image.open(f"{H}/../assets/fibo-logo.png").getchannel("A"); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    a = np.pad(np.array(im) > 127, 6); k = w / im.width; c0, s0 = math.cos(rot), math.sin(rot)
    def p(q):
        X, Y = x + (q.x - 6) * k - about[0], y + (q.y - 6) * k - about[1]
        return f"{about[0] + X * c0 - Y * s0:.2f} {about[1] + X * s0 + Y * c0:.2f}"
    d = ""
    for c in potrace.Bitmap(~a).trace(turdsize=50, alphamax=0.9, opttolerance=0.4):
        d += "M" + p(c.start_point)
        for s in c.segments:
            d += f"L{p(s.c)}L{p(s.end_point)}" if s.is_corner else f"C{p(s.c1)} {p(s.c2)} {p(s.end_point)}"
        d += "Z"
    return d

def star(cx, cy, R, r=.40, rot=0, stretch=(1, 1, 1, 1, 1), rnd=.045):
    """Estrella irregular con puntas apenas redondeadas, como recortada a mano."""
    P = []
    for i in range(10):
        a = rot - math.pi / 2 + i * math.pi / 5; q = R * (stretch[i // 2] if i % 2 == 0 else r)
        P.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    d = ""
    for i in range(0, 10, 2):
        a, b, c = P[i - 1], P[i], P[(i + 1) % 10]; m = lambda u, v, t: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t)
        u, v = m(b, a, rnd), m(b, c, rnd)
        d += f"{'M' if i == 0 else 'L'}{u[0]:.2f} {u[1]:.2f}Q{b[0]:.2f} {b[1]:.2f} {v[0]:.2f} {v[1]:.2f}L{c[0]:.2f} {c[1]:.2f}"
    return d + "Z"

def circ(x, y, r): return f"M{x-r:.2f} {y:.2f}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"


def poly(d):
    """Trazo SVG -> polígono (regla par-impar)."""
    g = Polygon()
    for sub in parse_path(d).continuous_subpaths():
        pts = []
        for s in sub:
            n = 1 if type(s).__name__ == "Line" else 20
            pts += [(s.point(k / n).real, s.point(k / n).imag) for k in range(n)]
        if len(pts) > 2: g = g.symmetric_difference(Polygon(pts).buffer(0))
    return g

def path(g):
    r = lambda c: "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in list(c)[:-1]) + "Z"
    return "".join(r(p.exterior.coords) + "".join(r(h.coords) for h in p.interiors)
                   for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon" and p.area > 1.5)

SABORES = ["CHOCOLATE", "BROWNIE", "COOKIES & CREAM", "FRUTOS ROJOS"]
def back(inv):
    A = math.radians(-8); C = (500, 505); kw = dict(rot=A, about=C)
    t = lambda *a, **k: text(*a, **k, **kw)[0]
    rp = lambda x, y: (C[0] + (x-C[0])*math.cos(A) - (y-C[1])*math.sin(A), C[1] + (x-C[0])*math.sin(A) + (y-C[1])*math.cos(A))
    st = poly(star(*((450, 505, 465) if inv else (478, 515, 545)), .42, math.radians(-7), (1, 1.02, .98, 1.0, .96)))
    lg = poly(logo(85, 330, 830, **kw))
    tx = [t("Con FIBO te encuentras", 958, 279, 43, font="serif", anchor="r"), t("BARRA DE PROTEÍNA", 958, 309, 21, anchor="r")]
    for x, s in ((794, "22g"), (888, None)):
        x, y = rp(x, 784); tx.append(circ(x, y, 44) + circ(x, y, 37))
        tx.append(text("22g", x, y + 11, 32, anchor="m", rot=A, about=(x, y))[0] if s else star(x, y + 1, 27, .42, A))
    # microtexto justificado: cada renglón arranca en otro sabor
    for n in range(6 if inv else 4):
        s = " / ".join(SABORES[(n + k) % 4] for k in range(4)); z = 21; w = text(s, 0, 0, z)[1]
        tx.append(t(s, 85, 762 + n * 25, z, track=(640 - w) / (len(s) - 1) / z))
    tx = unary_union([poly(d) for d in tx])
    if inv: g = st.symmetric_difference(lg).symmetric_difference(tx)
    else:   # letras 100% blancas; estrella rayada con aire alrededor de todo el texto
        rows = [box(-300, y, 1300, y + 3.2 + 7.3 * min(1, max(0, (y + 40) / 950))) for y in np.arange(-100, 1150, 14.5)]
        ray = affinity.rotate(unary_union(rows), -8, origin=C)
        r = st.intersection(ray).difference(lg.buffer(11, join_style="mitre")).difference(tx.buffer(15).buffer(-8))
        r = [p for p in r.geoms if p.buffer(-1.6).area > 12]   # fuera astillas que no se pueden imprimir
        g = unary_union(r + [lg, tx])
    return 1130, 1090, path(affinity.translate(g, 65, 45))

def front(): return 420, 150, logo(10, 20, 235) + star(330, 78, 72, .42, math.radians(-7), (1, 1.02, .98, 1, .96))

for n, (w, h, d), cm in (("espalda-A", back(False), 34), ("espalda-B", back(True), 34), ("pecho", front(), 10)):
    for suf, col in (("blanco", "#fff"), ("negro", "#000")):
        open(f"{H}/fibo-{n}-{suf}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{cm}cm" height="{cm*h/w:.2f}cm"><path fill="{col}" fill-rule="evenodd" d="{d}"/></svg>')
