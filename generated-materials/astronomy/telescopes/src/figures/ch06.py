from _c import *
from psf import grid, psf
from turbulence import screen
# --- seeing: aperture vs r0
f = fig(6.5, 4.0); rng = np.random.default_rng(11); n, pad = 256, 4; x, y = grid(n, pad); A = (np.hypot(x, y) <= 1) * 1.; r0 = .1
for i, D in enumerate([.1, .5, 2., 8.]):
    dx = D * pad / n; sc = lambda: screen(512, dx, r0, rng)[:n, :n]; ph = sc(); q = np.where(A > 0, ph - ph[A > 0].mean(), np.nan); L = 4 * max(1, D / .5)**.6
    ax = bare(f.add_axes([i * .252, .69, .244, .26]), f"D = {D*100:.0f} cm" if D < 1 else f"D = {D:.0f} m"); ax.imshow(crop(q, 34), cmap=diverge, vmin=-3 * np.nanstd(q), vmax=3 * np.nanstd(q))
    lamD = 500e-9 / D * 206265; half = 1.6; N = int(half / (lamD / pad)) if D < 1 else 0
    if D >= 2: nn, pp = (512, 2) if D < 4 else (1024, 2); X, Y = grid(nn, pp); AA = (np.hypot(X, Y) <= 1) * 1.; dd = D * pp / nn; gen = lambda: psf(AA * np.exp(1j * screen(2 * nn, max(dd, 16 / nn / 2) if 0 else dd, r0, rng)[:nn, :nn])); px = lamD / pp
    else: gen = lambda: psf(A * np.exp(1j * sc())); px = lamD / pad
    fr = [gen() for _ in range(60 if D < 8 else 14)]; h = max(2, int(half / px)); h = min(h, fr[0].shape[0] // 2 - 1)
    for j, P in enumerate([fr[0], np.mean(fr, 0)]): ax = bare(f.add_axes([i * .252, .345 - j * .345, .244, .32])); ax.imshow(crop(P, h)**.7, cmap=plate, extent=[-h * px, h * px] * 2, interpolation="bicubic" if D < 1 else "nearest"); ax.set_xlim(-half, half); ax.set_ylim(-half, half); ax.add_patch(plt.Rectangle((-half, -half), 2*half, 2*half, fill=False, ec=GRID))
    if i == 0:
        for j, t in enumerate(["instant", "long exposure"]): ax = f.axes[1 + j]; label(ax, -1.5, 1.25, t, va="center")
save(f, "seeing-p")
# --- resolution vs diameter
f = fig(6.5, 2.6); ax = f.add_axes([.09, .18, .5, .72]); D = np.logspace(-1.7, 1.7, 200); d = lambda l: .98 * l / D * 206265
for l, r, c, t in ((5e-7, .15, BLUE, "0.5 µm"), (2.2e-6, .15 * 4.4**1.2, RED, "2.2 µm")):
    ax.loglog(D, np.hypot(d(l), .98 * l / r * 206265), color=c); ax.loglog(D, d(l), color=c, lw=1.2, ls=(0, (5, 3)))
label(ax, 4, .78, "0.5 µm", va="bottom"); label(ax, 4, .33, "2.2 µm", va="bottom"); label(ax, .025, .012, "dashed: no air", color=MUTE)
ax.set_xlabel("telescope diameter (m)"); ax.set_title("Image width (arcsec)"); ax.set_yticks([.01, .1, 1, 10], ["0.01", "0.1", "1", "10"]); ax.set_xticks([.1, 1, 10], ["0.1", "1", "10"]); ax.set_ylim(.004, 8); ax.set_xlim(.02, 45); ax.grid()
ax = f.add_axes([.68, .18, .31, .72]); z = np.linspace(0, 20, 300); cn = 5.94e-53 * (21/27)**2 * (z*1e3)**10 * np.exp(-z) + 2.7e-16 * np.exp(-z/1.5) + 1.7e-14 * np.exp(-z/.1); ax.semilogx(cn, z, color=BLUE); ax.set_title("Turbulence with height (km)"); ax.set_xlabel("strength $C_n^2$ (m$^{-2/3}$)"); ax.set_ylim(0, 20); ax.set_xlim(1e-19, 3e-14)
label(ax, 3e-16, .3, "ground layer", va="bottom"); label(ax, 4e-17, 12.5, "jet stream"); save(f, "limits6")
# --- lucky imaging
rng = np.random.default_rng(5); n, pad, D, r0 = 128, 4, 1.2, .2; x, y = grid(n, pad); A = (np.hypot(x, y) <= 1) * 1.; fr = []
for _ in range(1500): ph = screen(256, D * pad / n, r0, rng)[:n, :n]; fr.append(psf(A * np.exp(1j * ph))[20:108, 20:108])
pk = np.array([q.max() for q in fr]); o = np.argsort(-pk); rec = lambda q: np.roll(q, (44 - np.array(np.unravel_index(q.argmax(), q.shape))), (0, 1)); f = fig(6.5, 2.35); ax = f.add_axes([.03, .2, .36, .68]); ax.hist(pk, 40, color=BLUE, rwidth=.85); ax.axvline(pk[o[15]], color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, pk[o[15]] + .01, ax.get_ylim()[1] * .8, "best 1%"); ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.set_xlabel("sharpness (Strehl) of each 10 ms frame"); ax.set_xlim(0, pk.max() * 1.25)
for i, (t, q) in enumerate([("average of all", np.mean(fr, 0)), ("all, recentred", np.mean([rec(q) for q in fr], 0)), ("best 1%, recentred", np.mean([rec(fr[k]) for k in o[:15]], 0))]): ax = bare(f.add_axes([.42 + i * .196, .1, .188, .78]), t); ax.imshow(q[16:72, 16:72]**.7, cmap=plate)
save(f, "lucky")
# --- atmospheric windows with telescopes (schematic)
f = fig(6.5, 3.1); ax = f.add_axes([.02, .16, .96, .5]); L = np.logspace(-13, 2.3, 3000); lg = np.log10(L); sm = lambda a, b, w: 1 / (1 + np.exp(-(lg - a) / w)) * 1 / (1 + np.exp((lg - b) / w)); T = .95 * sm(np.log10(3.05e-7), np.log10(1.05e-6), .012) + 1.0 * sm(np.log10(1.2e-2), np.log10(14), .1)
for c, w, h in [(1.24e-6, .06e-6, .9), (1.65e-6, .15e-6, .95), (2.2e-6, .18e-6, .9), (3.8e-6, .35e-6, .85), (4.75e-6, .12e-6, .5), (10.5e-6, 1.9e-6, .8), (19e-6, 2e-6, .35), (3.5e-4, 2.2e-5, .45), (4.5e-4, 3e-5, .45), (8.6e-4, 5e-5, .75), (1.3e-3, 2e-4, .9), (3.2e-3, 5e-4, .95), (8e-3, 1.8e-3, .95)]: T = np.maximum(T, h * np.exp(-((L - c) / w)**4))
ax.fill_between(L, T, color=BLUE, alpha=.85, lw=0); ax.set_xscale("log"); ax.set_xlim(1e-13, 2e2); ax.set_ylim(0, 1.02); ax.spines["left"].set_visible(False); ax.set_yticks([]); ax.set_xticks([1e-12, 1e-9, 1e-6, 1e-3, 1, 100], ["1 pm", "1 nm", "1 µm", "1 mm", "1 m", "100 m"]); ax.set_xlabel("wavelength"); label(ax, 1.5e-13, .08, "sky opaque to the ground", color=MUTE); label(ax, 2.7e-7, .5, "visible", color=INK, rotation=90, ha="right", va="center"); label(ax, .4, .5, "radio window", ha="center", color="#ffffff", fontweight="bold")
for a, b, t, y, c in [(2e-13, 1.2e-11, "Fermi", 1.13, RED), (1.2e-10, 6e-9, "Chandra", 1.13, RED), (1e-7, 1.7e-6, "Hubble", 1.13, RED), (6e-7, 2.8e-5, "JWST", 1.33, RED), (3.2e-7, 1.05e-6, "Rubin", 1.53, TEAL), (1e-12, 1e-12 * 1.0001, "", 1.5, RED), (3e-4, 9e-3, "ALMA", 1.13, TEAL), (7e-3, 4.3, "VLA", 1.33, TEAL), (.6, 6, "SKA-Low", 1.13, TEAL)]:
    if t: ax.plot([a, b], [y, y], color=c, lw=4, clip_on=False, solid_capstyle="round"); label(ax, np.sqrt(a * b), y + .045, t, ha="center", va="bottom")
label(ax, 2e-13, 1.72, "in space", va="center"); label(ax, 2e-11, 1.72, "on the ground", va="center"); ax.plot(1.3e-13, 1.72, "o", color=RED, clip_on=False); ax.plot(1.25e-11, 1.72, "o", color=TEAL, clip_on=False); save(f, "windows")
# --- airmass, extinction, dispersion
f = fig(6.5, 2.4); al = np.linspace(8, 90, 200); X = 1 / np.sin(np.radians(al + 244 / (165 + 47 * al**1.1)))
ax = f.add_axes([.06, .19, .4, .7]); 
for k, c, t in ((.45, VIOLET, "U"), (.12, TEAL, "V"), (.05, RED, "I")): ax.plot(al, 100 * 10**(-.4 * k * X), color=c, label=f"{t} band")
ax.legend(loc="lower right"); ax.set_xlabel("altitude (degrees)"); ax.set_title("Starlight that gets through (%)"); ax.set_ylim(0, 100); ax.set_xlim(8, 90); ax.set_xticks([10, 30, 50, 70, 90])
nr = lambda l: (64.328 + 29498.1 / (146 - l**-2) + 255.4 / (41 - l**-2)) * 1e-6 * .75; ax = f.add_axes([.56, .19, .42, .7]); L = np.linspace(.35, 1., 100)
for a, c in ((70, BLUE), (45, TEAL), (30, RED)): y = 206265 * (nr(L) - nr(.55)) / np.tan(np.radians(a)); ax.plot(L * 1000, y, color=c, label=f"altitude {a}°")
ax.legend(loc="upper right"); ax.set_xlabel("wavelength (nm)"); ax.set_title("Shift relative to green light (arcsec)"); ax.set_xlim(350, 1000); save(f, "airmass")
