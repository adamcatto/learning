from _c import *
import coronagraph as co
# --- contrast vs separation, stars at 10 pc
f = fig(6.5, 3.3); ax = f.add_axes([.1, .15, .88, .78]); ax.set_xscale("log"); ax.set_yscale("log"); RE, AU = 6.371e6, 1.496e11
P = [("Venus", .72, .95, .65), ("Earth", 1, 1, .2), ("Mars", 1.52, .53, .15), ("Jupiter", 5.2, 11.2, .5), ("Saturn", 9.5, 9.4, .5), ("Neptune", 30, 3.9, .4)]
for n, a, R, al in P: c = al / np.pi * (R * RE / a / AU)**2 * 1.0; ax.plot(a / 10, c, "o", color=BLUE, ms=7, mec=PAPER, mew=1.3, zorder=5); label(ax, a / 10 * (1.12 if n != "Neptune" else .9), c, n, va="center", ha="left" if n != "Neptune" else "right"); print(n, f"{c:.1e}")
G = [("HR 8799 planets\n(young, hot, infrared)", .37, 1.1, 1.2e-5, 2e-4), ]
for n, a, b, lo, hi in G: ax.fill_between([a, b, 1.72 if 0 else b], lo, hi, color=RED, alpha=.25, lw=0); label(ax, .62, 3e-4, n, ha="center", va="bottom")
for n, s, c, col, x, y in [("8 m ground telescope, today", [.1, .2, .5, 2, 4], [3e-4, 1e-5, 1.5e-6, 6e-7, 5e-7], TEAL, 2.2, 1e-6), ("Roman coronagraph (goal)", [.15, .2, .45], [1e-8, 5e-9, 4e-9], GOLD, .3, 1.1e-8), ("future 6 m space telescope", [.055, .08, .5, 1], [3e-10, 7e-11, 5e-11, 5e-11], VIOLET, .62, 2e-11)]: ax.plot(s, c, color=col); label(ax, x, y, n, ha="center", va="bottom" if y > 1e-10 else "center")
ax.set_xlim(.03, 5); ax.set_ylim(2e-12, 5e-3); ax.set_xticks([.05, .1, .5, 1, 5], ["0.05", "0.1", "0.5", "1", "5"]); ax.set_xlabel("angle from the star, seen from 10 parsecs (arcsec)"); ax.set_title("Planet brightness ÷ star brightness"); ax.grid(axis="y"); save(f, "contrast")
# --- Lyot planes
n, pad = co.n, co.pad; E = co.soft(1.) + 0j; foc = co.F(E); fm = foc * (1 - np.exp(-(co.sep / 4)**2 * np.log(2))); ly = co.Fi(fm); fin = np.abs(co.F(ly * co.soft(.72)))**2; ref = co.contrast_scale(); f = fig(6.5, 1.75)
I = [("1  telescope pupil", crop(np.abs(E)**2, 90), dict(cmap=plate)), ("2  first focus", np.log10(crop(np.abs(foc)**2, 80) / (np.abs(foc)**2).max() + 1e-12), dict(cmap=plate, vmin=-5, vmax=0)), ("3  mask at focus", crop(np.exp(-(co.sep / 4)**2 * np.log(2)), 80), dict(cmap=plate)), ("4  next pupil: leak at rim", crop(np.abs(ly)**2, 90), dict(cmap=plate)), ("5  stop, then image", np.log10(crop(fin, 80) / ref + 1e-14), dict(cmap=plate, vmin=-12, vmax=-5))]
for i, (t, q, k) in enumerate(I): ax = bare(f.add_axes([i * .2016, 0, .194, .84]), t); ax.title.set_fontsize(7.8); ax.imshow(q, **k); (ax.add_patch(plt.Circle((90, 90), 64 * .72, fill=False, ec=RED, lw=1.4)) if i == 3 else None)
save(f, "lyot")
# --- ADI
rng = np.random.default_rng(3); k = np.hypot(*np.meshgrid(*[np.fft.fftfreq(n)] * 2)) * n / pad / 2; mk = lambda: np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.where(k > .4, (k + .4)**-1.3, 0)).real; S0 = mk(); S0 /= S0[co.r < 1].std(); fr = []; T = 12; from scipy.ndimage import rotate
for t in range(T):
    d = mk(); d /= d[co.r < 1].std(); ph = (S0 * 6 + d * .8) * 2 * np.pi / 1600; a = np.radians(-40 + 80 * t / (T - 1)); st = co.coronagraph(ph) / ref; xx = np.pi * 8 * (np.cos(a) * co.x + np.sin(a) * co.y); EE = co.soft(1.) * np.exp(1j * (ph + 2 * 0 + xx)); pl = np.abs(co.F(co.Fi(co.F(EE) * (1 - np.exp(-(co.sep / 4)**2 * np.log(2)))) * co.soft(.72)))**2 / ref; fr.append(crop(st + 1.2e-5 * pl, 110))
fr = np.array(fr); med = np.median(fr, 0); der = lambda q, t: rotate(q, -40 + 80 * t / (T - 1), reshape=False, order=1); out = np.mean([der(q - med, t) for t, q in enumerate(fr)], 0); f = fig(6.5, 1.95)
for i, (t, q, v) in enumerate([("frame 1", fr[0], 1.2e-5), ("frame 12, sky has turned", fr[-1], 1.2e-5), ("median: speckles only", med, 1.2e-5), ("subtract, derotate, stack", out, 6e-6)]): ax = bare(f.add_axes([i * .252, 0, .244, .88]), t); ax.imshow(q, cmap=plate, vmin=0, vmax=v); (ax.add_patch(plt.Circle((110 + 64, 110), 14, fill=False, ec=RED, lw=1.3)) if i == 3 else None)
save(f, "adi")
