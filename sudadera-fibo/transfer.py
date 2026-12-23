"""Hojas para papel transfer de TELA OSCURA: el blanco lo pone el papel, se imprime el negro.
Se recorta por la orilla negra. No va en espejo. Usa arte.py; PDF con transfer.js"""
from arte import *
def pieza(g, aire, w_cm):
    sil = unary_union(g.buffer(aire + 30).buffer(-30))          # silueta única, fácil de recortar
    sil = unary_union([Polygon(p.exterior) for p in getattr(sil, "geoms", [sil])]).simplify(.5)
    x0, y0, x1, y1 = sil.bounds; k = w_cm / (x1 - x0)
    print("piezas a recortar:", len(getattr(sil, "geoms", [sil])), f"{w_cm} x {(y1-y0)*k:.1f} cm")
    return (lambda X, Y: f'<g transform="translate({X} {Y}) scale({k}) translate({-x0} {-y0})"><path d="{path(sil)}" fill="#000"/><path d="{path(g)}" fill="#fff" fill-rule="evenodd"/></g>'), (y1 - y0) * k
pec = poly(front()[2])
for v in "AB":
  esp = poly(back(v == "B")[2])
  for n, W, Hh, we, wp in (("carta", 21.59, 27.94, 20, 9), ("tabloide", 27.94, 43.18, 26.3, 10)):
      a, ha = pieza(esp, 13, we); b, hb = pieza(pec, 13, wp)
      y = .8; yb = y + ha + 1; assert yb + hb < Hh - .6, (yb + hb, Hh)
      open(f"{H}/transfer-{v}-{n}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}cm" height="{Hh}cm">{a((W-we)/2, y)}{b((W-wp)/2, yb)}</svg>')
