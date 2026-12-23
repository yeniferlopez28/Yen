"""Monta el arte sobre las fotos siguiendo pliegues y luz de la tela."""
import os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
H = os.path.dirname(os.path.abspath(__file__)) + "/"
def put(base, art, cx, top, w, out):
    im = Image.open(H + base).convert("RGB"); a = Image.open(H + art).getchannel("A"); a = a.crop(a.getbbox())
    a = a.resize((w, round(a.height * w / a.width)), Image.LANCZOS)
    m = Image.new("L", im.size); m.paste(a, (round(cx - w / 2), top)); m = np.asarray(m, float) / 255
    L = im.convert("L"); f = lambda r: gaussian_filter(np.asarray(L, float), r)
    s = f(14); gy, gx = np.gradient(s); k = 9
    yy, xx = np.mgrid[:m.shape[0], :m.shape[1]].astype(float)
    x = np.clip(xx + np.clip(gx * k, -7, 7), 0, m.shape[1] - 2); y = np.clip(yy + np.clip(gy * k, -7, 7), 0, m.shape[0] - 2)
    x0, y0 = x.astype(int), y.astype(int); fx, fy = x - x0, y - y0
    m = (m[y0, x0]*(1-fx) + m[y0, x0+1]*fx)*(1-fy) + (m[y0+1, x0]*(1-fx) + m[y0+1, x0+1]*fx)*fy
    ref = np.median(s[m > .5]); shade = np.clip((s / ref) ** .42, .7, 1.08)          # luz general
    tex = 1 + (np.asarray(L, float) - f(3)) / 255 * 1.6                              # trama de la tela
    ink = np.clip(np.array([236, 235, 231]) * (shade * tex)[..., None], 0, 255); m = (m * .97)[..., None]
    r = Image.fromarray((np.asarray(im, float) * (1 - m) + ink * m).round().astype("uint8")); r.save(H + out, quality=93); return r
A = put("base-espalda.jpg", "fibo-espalda-A-blanco.png", 903, 850, 625, "mockup-espalda-A.jpg")
B = put("base-espalda.jpg", "fibo-espalda-B-blanco.png", 903, 870, 610, "mockup-espalda-B.jpg")
F = put("base-frente.jpg", "fibo-pecho-blanco.png", 1090, 470, 235, "mockup-frente.jpg")
for n, X in (("A", A), ("B", B)):
    s = Image.new("RGB", (3600, 2250)); s.paste(X, (0, 0)); s.paste(F, (1800, 0)); s.resize((2400, 1500), Image.LANCZOS).save(H + f"sudadera-fibo-{n}.jpg", quality=93)
