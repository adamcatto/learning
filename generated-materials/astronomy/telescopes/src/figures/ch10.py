from _c import *
from matplotlib.patches import Rectangle as Rc
wave = lambda l: ["#5a2ca0", "#2563c9", "#0a9080", "#c98a00", "#d8343a"][int(np.clip(l * 5, 0, 4))]
# --- layout
f = fig(6.5, 2.35); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(-1, 13); ax.set_ylim(-2.6, 2.4); ax.set_aspect("equal"); lens = lambda x, y, h, a=0: ax.add_patch(plt.matplotlib.patches.Ellipse((x, y), .28, 2 * h, angle=a, fc=FILL, ec=INK, lw=1))
ax.plot([1, 1], [.12, 1.1], color=INK, lw=2.5); ax.plot([1, 1], [-.12, -1.1], color=INK, lw=2.5); label(ax, 1, 1.25, "slit", ha="center"); ax.plot([-.6, 1, -.6], [.43, 0, -.43], color=INK, lw=1); label(ax, -.95, -.55, "light from\ntelescope", va="top", fontsize=8)
for h in (-.8, 0, .8): ax.plot([1, 4, 6.4 - .55 * h], [0, h, h], color=INK, lw=1)
lens(4, 0, 1.05); label(ax, 4, 1.25, "collimator\nmakes rays parallel", ha="center"); g = np.array([-.55, 1.]); ax.plot([6.4 - .55 * 1.15, 6.4 + .55 * 1.15], [1.15, -1.15], color=INK, lw=3); label(ax, 6.5, 1.35, "grating sends each colour\na different way", ha="left")
for k, l in enumerate(np.linspace(.05, .95, 5)):
    a = np.radians(-14 - 7 * k + 9); d = np.array([np.cos(a), np.sin(a)]); c0 = np.array([6.4, 0]); L = 3.0; e = c0 + d * L; an = np.radians(-19); cam = np.array([9.25, -.95]); foc = cam + 2.6 * np.array([np.cos(an), np.sin(an)]) + np.array([-np.sin(an), np.cos(an)]) * 2.6 * np.tan(a - an)
    for h in (-.7, .7): p0 = np.array([6.4 - .55 * h, h]); tt = ((cam - p0) @ np.array([np.cos(an), np.sin(an)])) / (d @ np.array([np.cos(an), np.sin(an)])); p1 = p0 + tt * d; ax.plot([p0[0], p1[0], foc[0]], [p0[1], p1[1], foc[1]], color=wave(l), lw=1)
lens(9.25, -.95, 1.3, -19); label(ax, 9.2, -2.45, "camera", ha="center"); u = np.array([np.sin(np.radians(19)), np.cos(np.radians(19))]); c = np.array([11.71, -1.8]); ax.plot(*np.stack([c - u * .95, c + u * .95]).T, color=INK, lw=3); label(ax, 12.05, -1.75, "detector", va="center"); save(f, "spectrograph")
# --- one spectrum at three resolutions
rng = np.random.default_rng(9); L = np.linspace(515, 520, 6000); ln = [(516.73, .85), (517.27, .93), (518.36, .95)] + [(rng.uniform(515, 520), d) for d in rng.uniform(.1, .7, 60)]; s = np.ones_like(L)
for i, (c, d) in enumerate(ln): s *= 1 - d * np.exp(-((L - c) / (.022 if i < 3 else .006))**2 / 2)
from scipy.ndimage import gaussian_filter1d; f = fig(6.5, 3.3)
for i, R in enumerate([500, 5000, 100000]): q = gaussian_filter1d(s, 517.5 / R / 2.355 / (L[1] - L[0]), mode="nearest"); ax = f.add_axes([.06, .72 - i * .295, .93, .23]); ax.plot(L, q, color=BLUE, lw=1.2); ax.set_ylim(0, 1.08); ax.set_xlim(515, 520); ax.set_yticks([0, 1]); ax.set_title(f"R = {R:,}", pad=2); ax.set_xticks(range(515, 521), [] if i < 2 else None); 
ax.set_xlabel("wavelength (nm): a made-up star near the green magnesium triplet"); save(f, "slit-p")
# --- echellogram
f = fig(6.5, 2.75); n = 520; E = np.zeros((300, n)); rng = np.random.default_rng(2); col = np.zeros((300, n, 3)); lines = np.sort(rng.uniform(390, 710, 900)); dep = rng.uniform(.1, .95, 900); K = 85 * 420.
for m in range(52, 90):
    lc = K / m; w = lc / m * 1.25; lam = lc + (np.arange(n) - n / 2) / n * w; b = np.sinc((lam - lc) / (lc / m) * .95)**2; t = np.ones(n)
    for l, d in zip(lines, dep):
        if lam[0] < l < lam[-1]: t *= 1 - d * np.exp(-((lam - l) / (lc / 45000))**2 / 2)
    y0 = 12 + (lc - 412) / 285 * 268; x = np.arange(n); yy = y0 + 5 * ((x - n / 2) / n * 2)**2; F = b * t; c = np.array(plt.matplotlib.colors.to_rgb(plt.get_cmap("rainbow")(np.clip((lc - 400) / 300, 0, 1))))
    for r in range(300): g = np.exp(-((r - yy) / 1.25)**2 / 2); col[r] += (g * F)[:, None] * c
ax = bare(f.add_axes([0, 0, .62, 1])); ax.imshow(np.clip(col * 1.15, 0, 1), aspect="auto"); ax = f.add_axes([.71, .17, .28, .74]); sb = np.linspace(-3.2, 3.2, 1200); N = 6
ax.plot(sb, (np.sin(N * np.pi * sb) / np.where(np.abs(np.sin(np.pi * sb)) < 1e-9, 1, np.sin(np.pi * sb)) / N)**2, color=BLUE, lw=1.4); ax.plot(sb, np.sinc(.45 * (sb - 2))**2, color=RED, lw=1.4); ax.set_ylim(0, 1.12); ax.set_xticks(range(-3, 4)); ax.set_xlabel("order m"); ax.set_title("Grating: sharp orders under a blaze"); save(f, "echelle")
# --- radial velocity
import radial_velocity as rv
rng = np.random.default_rng(5); t = np.sort(rng.uniform(0, 12.6, 40)); cts = 200**2; K = 55.9; tr = lambda t: K * np.sin(2 * np.pi * t / 4.23); v = np.array([rv.velocity(rng.poisson(rv.star(a) * cts) / cts, cts) for a in tr(t)]); f = fig(6.5, 2.5)
ax = f.add_axes([.07, .19, .4, .7]); m = slice(4960, 5110); vk = (rv.lnlam[m] - rv.lnlam[5035]) * rv.C / 1e3; ax.plot(vk, rv.star(0)[m], color=BLUE); ax.plot(vk, rv.star(3000.)[m], color=RED, lw=1.3); ax.set_title("A star's lines, and the same moved 3 km/s"); ax.set_xlabel("velocity scale (km/s)"); ax.set_ylim(0, 1.05); label(ax, vk[2], .08, "a hot Jupiter moves them 50 times\nless than this; an Earth, 30,000 times less", fontsize=8)
ax = f.add_axes([.57, .19, .42, .7]); T = np.linspace(0, 12.6, 400); ax.plot(T, tr(T), color=GRID, lw=3); ax.plot(t, v, "o", color=BLUE, ms=5, mec=PAPER, mew=1); ax.set_xlabel("nights"); ax.set_title("Measured velocity (m/s)"); save(f, "rv")
