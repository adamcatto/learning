"""Data and helpers shared by the figure scripts."""
from plots import *
import numpy as np, sys, os
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def m51(k):
    return np.load(f"{SRC}/data/m51.npz")[k].astype(np.float32)
def stretch(a, lo, hi, q=8.):
    """arcsinh stretch to 0..1 between percentiles lo and hi"""
    a, b = np.nanpercentile(a, [lo, hi])
    return lambda x: np.clip(np.arcsinh(q * np.clip((x - a) / (b - a), 0, None)) / np.arcsinh(q), 0, 1)
def m51_sky(n=256):
    """Clean, positive, sharp-ish optical image of M51 on n x n pixels, peak 1 (i band)."""
    a = np.clip(m51("i")[70:650, 70:650], 0, 12000); from scipy.ndimage import zoom, gaussian_filter
    a = zoom(gaussian_filter(a, .6 * 580 / n / 2.355), n / 580, order=1); a = a - np.percentile(a, 3); return np.clip(a, 0, None) / a.max()
def line(ax, xs, ys, c=INK, lw=1.4, **k): return ax.plot(xs, ys, color=c, lw=lw, **k)
def pupil(kind, n=512, pad=4, eps=0.0, spider=0.0):
    """Apertures by name, on psf.grid coordinates (radius 1)."""
    from psf import grid
    x, y = grid(n, pad); r = np.hypot(x, y); A = ((r <= 1) & (r >= eps)).astype(float)
    if kind == "square": A = ((abs(x) < .8) & (abs(y) < .8)).astype(float)
    if kind == "triangle": A = ((y > -.5) & (y < 1 - np.sqrt(3) * abs(x))).astype(float)
    if kind == "jwst":
        A = np.zeros_like(x); P = 1.32 / 3.25; q = P / 2 * .985
        for a in range(-2, 3):
            for b in range(-2, 3):
                if max(abs(a), abs(b), abs(a + b)) > 2 or (a, b) == (0, 0): continue
                cx, cy = P * .8660254 * b, P * (a + b / 2); u, v = x - cx, y - cy
                A[(abs(v) < q) & (abs(u * .8660254 + v / 2) < q) & (abs(u * .8660254 - v / 2) < q)] = 1
        w = .1 / 3.25 / 2 * 1.4; A[(abs(x) < w) & (y > 0)] = 0
        for s in (1, -1): A[(abs(x * np.cos(np.radians(30)) * s + y * np.sin(np.radians(30))) < w) & (y < 0) & (x * s > 0)] = 0
    if spider: A[(abs(x) < spider) | (abs(y) < spider)] = 0
    return A
def crop(a, h): c = a.shape[0] // 2; return a[c - h:c + h + 1, c - h:c + h + 1]
def logim(ax, p, dec=4, cmap=plate, **k): ax.imshow(np.log10(np.clip(p / p.max(), 1e-12, 1)), cmap=cmap, vmin=-dec, vmax=0, **k)
