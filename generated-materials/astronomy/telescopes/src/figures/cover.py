"""Cover: a white star through the JWST aperture. Every colour has its own pattern size."""
from _c import *
from PIL import Image
from scipy.ndimage import map_coordinates
n, pad = 2048, 8
P = psf_ = __import__("psf").psf(pupil("jwst", n, pad)); W, H = 1700, 2190; cy, cx = H * .38, W * .54; yy, xx = np.mgrid[:H, :W]; img = np.zeros((H, W, 3))
def rgb(l):                                                       # rough colour of a wavelength in nm
    g = lambda m, a, b: np.exp(-((l - m) / np.where(l < m, a, b))**2 / 2); X = 1.056 * g(599.8, 37.9, 31.0) + .362 * g(442, 16, 26.7) - .065 * g(501.1, 20.4, 26.2); Y = .821 * g(568.8, 46.9, 40.5) + .286 * g(530.9, 16.3, 31.1); Z = 1.217 * g(437, 11.8, 36) + .681 * g(459, 26, 13.8)
    return np.clip(np.array([[3.24, -1.54, -.5], [-.97, 1.88, .04], [.06, -.2, 1.06]]) @ [X, Y, Z], 0, None)
L = np.linspace(410, 690, 57); tot = sum(rgb(l) for l in L)
for l in L: s = l / 550 * 1.62; q = map_coordinates(P, [(yy - cy) / s + n // 2, (xx - cx) / s + n // 2], order=1); img += (q / l**2 * 550**2)[..., None] * rgb(l) / tot
v = img.max(2, keepdims=True); out = np.clip((np.log10(np.clip(v, 1e-9, None)) + 6.3) / 5.0, 0, 1)**1.2; c = img / np.clip(v, 1e-12, None); c = 1 - (1 - c) * np.clip(1.15 - out * .9, 0, 1); Image.fromarray((np.clip(c * out, 0, 1) * 255).astype(np.uint8)).save(f"{SRC}/cover.jpg", quality=86)
