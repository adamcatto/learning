from _c import *
import calibrate as cal
from matplotlib.patches import Rectangle as Rc
# --- CCD bucket brigade
f = fig(6.5, 2.3); q = np.array([3, 8, 5, 1]); rng = np.random.default_rng(1)
for s, t in enumerate(["1  expose: photons free electrons", "2  shift one pixel at a time", "3  read each packet at the end"]):
    ax = bare(f.add_axes([s * .338, 0, .32, .88]), t); ax.set_xlim(-.3, 5.6); ax.set_ylim(-1.1, 3.5)
    for k in range(5): ax.add_patch(Rc((k, 0), .9, 1.6, color=FILL)); ax.plot([k, k, k + .9, k + .9], [1.6, 0, 0, 1.6], color=INK, lw=1.4)
    for k, n in enumerate(q):
        x0 = k + (0 if s == 0 else 1 if s == 1 else 1)
        if s == 2 and k == 3: continue
        for e in range(n): ax.plot(x0 + .15 + .2 * (e % 4), .18 + .24 * (e // 4), "o", color=BLUE, ms=3.4)
    if s == 0:
        for k, n in enumerate(q): [arrow(ax, (k + .2 + .09 * e, 3.2 - .12 * (e % 3)), (k + .2 + .09 * e, 1.8), color=GOLD) for e in range(min(n, 6))]
    if s == 1: [ax.annotate("", (k + 1.35, 2.0), (k + .45, 2.0), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.3, connectionstyle="arc3,rad=-.45", mutation_scale=9)) for k in range(4)]
    if s == 2: ax.plot(4.45, .3, "o", color=BLUE, ms=3.4); arrow(ax, (4.45, 1.7), (4.45, 2.5), color=RED); label(ax, 4.45, 2.6, "amplifier +\ncounter", ha="center")
    label(ax, 2.7, -.35, "pixels: wells in silicon, held by voltage", ha="center", va="top", color=MUTE, fontsize=7.5)
save(f, "ccd")
# --- band gaps
f = fig(6.5, 2.3); ax = f.add_axes([.25, .19, .72, .78]); M = [("Silicon", 1.12, BLUE), ("Germanium", .67, BLUE), ("InGaAs", .75, BLUE), ("HgCdTe (JWST, 2.5 µm)", .48, TEAL), ("HgCdTe (JWST, 5 µm)", .235, TEAL), ("InSb", .23, BLUE), ("Si:As (JWST MIRI)", .044, TEAL)]
for i, (n, E, c) in enumerate(M): lc = 1.2398 / E; ax.barh(-i, np.log10(lc) + 1, left=-1, height=.55, color=c, lw=0); label(ax, np.log10(lc) + .03, -i, f"{lc:.1f} µm  (gap {E:g} eV)", va="center")
ax.set_yticks([-i for i in range(len(M))], [m[0] for m in M]); ax.set_xticks([-1, 0, 1, np.log10(30)], ["0.1", "1", "10", "30"]); ax.set_xlim(-1, 1.95); ax.set_xlabel("sees wavelengths up to (µm)"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, labelcolor=INK); save(f, "bandgap")
# --- calibration sequence
f = fig(6.5, 3.75); I = [("Raw frame", cal.raw, None), ("Bias: electronic offset", cal.bias, None), ("Dark: heat, hot pixels", cal.drk, (-2, 60)), ("Flat: pixel response", cal.flat, (.85, 1.06)), ("Result", cal.sci, None), ("What the sky sent", cal.stars * cal.T / cal.GAIN, None)]
for i, (t, d, v) in enumerate(I): ax = bare(f.add_axes([(i % 3) * .336, .5 - (i // 3) * .5, .328, .45]), t); v = v or ((np.percentile(d, 3), np.percentile(d, 99.5)) if i != 5 else (-20, np.percentile(cal.sci, 99.5) - np.median(cal.sci))); ax.imshow(d, cmap=plate if i != 3 else "gray", vmin=v[0], vmax=v[1])
save(f, "calib")
# --- photon transfer curve
f = fig(6.5, 2.6); ax = f.add_axes([.09, .19, .5, .72]); S = np.logspace(0, 5.3, 200); full = 1e5; rd, pr = 4., .012; ph = np.sqrt(S); ax.loglog(S, np.where(S < full, np.sqrt(rd**2 + S + (pr * S)**2), np.nan), color=INK, lw=2.4)
for y, c in ((np.full_like(S, rd), TEAL), (ph, BLUE), (pr * S, RED)): ax.loglog(S, y, color=c, lw=1.3)
rng = np.random.default_rng(0); x = np.logspace(.3, 4.9, 24); ax.plot(x, np.sqrt(rd**2 + x + (pr*x)**2) * rng.normal(1, .04, 24), "o", color=INK, ms=4, mec=PAPER, mew=.8); label(ax, 1.3, 2.3, "read noise"); label(ax, 1.6, 34, "photon noise, √S"); ax.plot([8, 150], [28, 14.5], color=MUTE, lw=.8); label(ax, 2.5e3, 9, "pixel-to-pixel\ndifferences, ∝ S", va="center"); ax.axvline(full, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, full * 1.1, 1.3, "full"); ax.set_ylim(1, 3e3); ax.set_xlim(1, 3e5); ax.set_xlabel("signal S (electrons)"); ax.set_title("Noise (electrons), simulated detector")
def star(p, dx, n): c = (np.arange(n) - n / 2 + .5) * p; k = np.arange(-.5, .5, .1) + .05; g = sum(np.exp(-((c + a * p - dx)**2) * 4 * np.log(2)) for a in k); return g
for i, (p, t) in enumerate([(2., "½ pixel per width"), (.5, "2 per width (Nyquist)"), (.2, "5 per width")]):
    n = int(6 / p); g = np.outer(star(p, .17, n), star(p, -.21, n)); ax = bare(f.add_axes([.68, .68 - i * .335, .13, .3])); ax.imshow(g, cmap=plate, vmin=0, vmax=g.max()); label(ax, 1.08, .5, t, transform=ax.transAxes, va="center")
save(f, "ptc")
