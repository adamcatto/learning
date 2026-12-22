from _c import *
from scipy.ndimage import gaussian_filter
# --- M51 in six bands from archive data
f = fig(6.5, 4.75); B = [("xray", "X-ray, 0.4–7 keV  (Chandra)", 1.6), ("fuv", "Far ultraviolet, 0.15 µm  (GALEX)", 0), ("g", "Green, 0.48 µm  (Pan-STARRS)", 0), ("i", "Near infrared, 0.75 µm  (Pan-STARRS)", 0), ("w1", "Infrared, 3.4 µm  (WISE)", 0), ("w3", "Infrared, 12 µm  (WISE)", 0)]
for i, (k, t, g) in enumerate(B): a = m51(k); a = gaussian_filter(a, g) if g else a; s = stretch(a, 45 if k != "xray" else 30, 99.6 if k != "xray" else 99.8, 14); ax = bare(f.add_axes([(i % 3) * .336, .5 - (i // 3) * .5, .328, .46]), t); ax.title.set_fontsize(7.8); ax.imshow(s(a)[60:660, 60:660][::1, ::1], cmap=glow)
save(f, "m51bands", dpi=170)
# --- Ruze + dish
f = fig(6.5, 2.5); ax = f.add_axes([.08, .19, .42, .7]); lam = np.logspace(-.7, 2.3, 300)
for D, e, c, t in ((305, 2.2, TEAL, "Arecibo 305 m, 2.2 mm"), (100, .23, BLUE, "Green Bank 100 m, 0.23 mm"), (12, .025, RED, "ALMA 12 m, 0.025 mm")): G = (np.pi * D * 1e3 / lam)**2 * np.exp(-(4 * np.pi * e / lam)**2); ax.loglog(lam, G, color=c); label(ax, {305: 40, 100: 5, 12: .22}[D], G.max() * 1.5, t.split(",")[0], ha="left" if D == 12 else "center")
ax.set_ylim(1e4, 6e10); ax.set_xlim(.2, 200); ax.set_xticks([1, 10, 100], ["1 mm", "1 cm", "10 cm"]); ax.set_xlabel("wavelength"); ax.set_title("Gain, and where surface error kills it")
rng = np.random.default_rng(3); n = 220; x = np.linspace(-6, 6, n); sig = .012 * np.exp(-x**2 / 2)
for i, tau in enumerate([1, 100, 10000]): ax = f.add_axes([.62, .69 - i * .255, .36, .2]); ax.plot(x, 1 + sig + rng.normal(0, .05 / np.sqrt(tau), n), color=BLUE, lw=.9); ax.set_xticks([]); ax.set_yticks([]); [s.set_visible(False) for s in ax.spines.values()]; ax.set_title(["1 s", "100 s", "3 h: a source 1% of the noise power"][i], fontsize=8.5, fontweight="normal", pad=1)
save(f, "radio")
# --- grazing incidence
f = fig(6.5, 2.6); ax = bare(f.add_axes([0, 0, .56, .9]), "Two grazing bounces to a focus"); ax.set_xlim(-1.9, 10.4); ax.set_ylim(-1.35, 1.35); fo = 10.
def shell(r0, c):
    al = np.arctan(r0 / fo) / 4; p = 2 * r0 * np.tan(2*al) if 0 else r0 * np.tan(2 * al)              # paraboloid r^2 = 2 p z' ... traced below as straight cones
    x = np.array([-1.0, 0, 1.0]); r = np.array([r0 + np.tan(al), r0, r0 - np.tan(3 * al)])
    for s in (1, -1):
        ax.plot(x[:2], s * r[:2], color=BLUE, lw=2.4); ax.plot(x[1:], s * r[1:], color=TEAL, lw=2.4)
        a = r0 + .5 * np.tan(al); h = (-.5, a); m2 = .45; r2 = r0 - m2 * np.tan(3 * al); ax.plot([-1.9, h[0], m2, fo], [s * a, s * a, s * r2, 0], color=RED, lw=1)
for r in (1.15, .85, .6): shell(r, 0)
label(ax, -1.9, -1.33, "paraboloid", fontsize=8); label(ax, 1.15, -1.18, "hyperboloid", fontsize=8); label(ax, 10, .13, "focus", ha="right"); label(ax, 4.6, -1.05, "angles enlarged about 5×", color=MUTE, fontsize=8)
ax = f.add_axes([.65, .19, .34, .7]); th = np.linspace(.05, 3.5, 300); from numpy import sqrt
for E, c in ((1., BLUE), (6., RED)):                                          # Fresnel, gold: optical constants near 1 and 6 keV
    d, b = {1.: (2.1e-3, 9.5e-4), 6.: (7.6e-5, 8.2e-6)}[E]; nn = 1 - d + 1j * b; s = np.sin(np.radians(th)); q = sqrt(nn**2 - np.cos(np.radians(th))**2); ax.plot(th, 100 * abs((s - q) / (s + q))**2, color=c); 
label(ax, 2.2, 66, "1 keV"); label(ax, .85, 30, "6 keV"); ax.set_ylim(0, 100); ax.set_xlim(0, 3.5); ax.set_xlabel("grazing angle (degrees)"); ax.set_title("Reflectivity of gold (%)"); save(f, "wolter")
# --- coded mask
import coded_mask as cm
f = fig(6.5, 2.4)
for i, (t, d) in enumerate([("Mask (dark = open)", cm.mask), ("Shadows on the detector", cm.detector), ("Decoded sky", np.clip(cm.image, 0, None))]): ax = bare(f.add_axes([i * .336, 0, .328, .9]), t); ax.imshow(d, cmap=plate)
save(f, "coded")
# --- air shower
rng = np.random.default_rng(6); f = fig(6.5, 2.6); ax = bare(f.add_axes([0, 0, .5, .97])); ax.set_xlim(-3.4, 3.4); ax.set_ylim(0, 10.4)
def br(x, y, a, n):
    if n == 0 or y < 4: return
    L = rng.uniform(.5, .95); x2, y2 = x + L * np.sin(a), y - L * np.cos(a); ax.plot([x, x2], [y, y2], color=BLUE if n % 2 else VIOLET, lw=.4 + n * .14)
    for s in (-1, 1): br(x2, y2, a + s * rng.uniform(.03, .16), n - 1)
ax.plot([0, 0], [10.4, 9.2], color=RED, lw=2); label(ax, .15, 9.9, "gamma ray, 1 TeV"); br(0, 9.2, 0, 8); ax.fill([-.35, .35, 2.9, -2.9], [7, 7, .35, .35], color=BLUE, alpha=.13, lw=0); label(ax, -3.3, 2.2, "Cherenkov\nlight pool,\n250 m wide", fontsize=8); ax.plot([-3.4, 3.4], [.3, .3], color=INK, lw=1)
for x in (-1.6, 0, 1.6): t = np.linspace(-.35, .35, 20); ax.plot(x + t, .55 + t**2, color=INK, lw=2.4)
label(ax, 1.0, 6.2, "shower of electrons\nand positrons", fontsize=8); xx, yy = np.meshgrid(np.linspace(-3, 3, 40), np.linspace(-3, 3, 40)); 
for i, (ang, cx, cy, t) in enumerate([(.6, .9, .7, "camera 1"), (2.2, -.9, .9, "camera 2")]): u = (xx - cx) * np.cos(ang) + (yy - cy) * np.sin(ang); w = -(xx - cx) * np.sin(ang) + (yy - cy) * np.cos(ang); im = rng.poisson(9 * np.exp(-u**2 / 1.3 - w**2 / .16) + .35); ax = bare(f.add_axes([.52 + i * .245, .12, .235, .72]), t); ax.imshow(im * (np.hypot(xx, yy) < 3), cmap=plate, extent=[-3, 3, -3, 3]); r = np.linspace(-4, 4, 2); ax.plot(cx + r * np.cos(ang), cy + r * np.sin(ang), color=RED, lw=1, ls=(0, (4, 3))); ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); ax.plot(0, .08 * 0 + (cy - cx * np.tan(ang)), "+", color=RED, ms=10, mew=1.8) if i > 9 else None
save(f, "shower")
# --- thermal glow of the telescope
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .88, .72]); L = np.logspace(-.3, 1.6, 300); h, c, k = 6.626e-34, 2.998e8, 1.381e-23; Bq = lambda T, e: e * 2 * c / (L * 1e-6)**4 / (np.exp(np.clip(h * c / (L * 1e-6) / k / T, 0, 600)) - 1) * 1e-6 / 4.25e10
zod = 46 * (L / .5)**-.9 + Bq(265, 9e-8)        # scattered sunlight + dust glow, dark direction
for T, e, cc, t in ((280, .1, RED, "ground, 280 K"), (290, .05, VIOLET, "Hubble, 290 K"), (45, .05, BLUE, "JWST, 45 K")): ax.loglog(L, Bq(T, e), color=cc)
ax.loglog(L, zod, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, 2.0, 1e5, "mirrors at room temperature:\nHubble, or any on the ground", ha="right"); label(ax, 17, .3, "JWST mirrors\nat 45 K"); label(ax, .55, 80, "natural sky glow, seen from space"); ax.set_ylim(1e-4, 1e8); ax.set_xlim(.5, 40); ax.set_xticks([1, 10], ["1", "10"]); ax.set_xlabel("wavelength (µm)"); ax.set_title("Background (photons / s / m² / µm / arcsec²)"); save(f, "thermal")
