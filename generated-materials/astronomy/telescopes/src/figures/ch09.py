from _c import *
from snr import snr, limit, setups
from photons import photon_rate
# --- regimes
f = fig(6.5, 2.7); ax = f.add_axes([.08, .18, .52, .72]); t = np.logspace(-2, 5, 200); k = dict(D=8., fwhm=.7, read=5.)
for m, c in ((16, BLUE), (22, TEAL), (26, RED)): ax.loglog(t, [snr(m, a, **k) for a in t], color=c); label(ax, 1.25e5, snr(m, 1e5, **k), f"V = {m}", va="center")
a = np.array([.03, .5]); ax.plot(a, .035 * a / a[0], color=INK, lw=1); label(ax, .045, .028, "∝ t (read noise)", fontsize=8); a = np.array([2e2, 2e4]); ax.plot(a, .55 * (a / a[0])**.5, color=INK, lw=1); label(ax, 2.5e3, .9, "∝ √t (photon noise)", fontsize=8)
ax.axhline(5, color=MUTE, lw=1.4, ls=(0, (5, 3))); label(ax, .012, 6, "5: a detection"); ax.set_ylim(.02, 1.5e5); ax.set_xlim(.01, 1e5); ax.set_yticks([.1, 1, 10, 100, 1000], ["0.1", "1", "10", "100", "1,000"]); ax.set_xlabel("exposure (seconds)"); ax.set_title("Signal-to-noise, 8 m telescope")
ax = f.add_axes([.74, .18, .25, .72]); D = np.logspace(-.7, 1.6, 40)
for kk, c, s in ((dict(fwhm=.7), BLUE, "seeing"), (None, RED, "diffraction")): ax.semilogx(D, [limit(5, t=3600., frames=6, D=d, **(kk or dict(fwhm=max(.206265 * .55 / d * 1.03, .001), pix=.206265 * .55 / d / 2))) for d in D], color=c); 
label(ax, 1.4, 24.5, "0.7″ seeing"); label(ax, .9, 30.8, "diffraction\nlimited", ha="center"); ax.set_xticks([.2, 1, 5, 39], ["0.2", "1", "5", "39"]); ax.minorticks_off(); ax.set_xlabel("diameter (m)"); ax.set_title("Faintest star in 1 h (V)"); ax.set_ylim(20, 35); save(f, "regimes")
# --- simulated star at growing S/N
f = fig(6.5, 1.9); rng = np.random.default_rng(12); n = 41; yy, xx = np.mgrid[:n, :n] - n // 2; g = np.exp(-(xx**2 + yy**2) / 2 / 2.1**2); g /= g.sum(); ap = np.hypot(xx, yy) <= .67 * 2.355 * 2.1; sky = 200.
for i, s in enumerate([2, 3, 5, 10, 30]): e = np.sqrt(sky * ap.sum()); S = (s**2 + np.sqrt(s**4 + 4 * s**2 * e**2)) / 2 / .71; im = rng.poisson(S * g + sky); ax = bare(f.add_axes([i * .2016, 0, .194, .88]), f"S/N = {s}"); ax.imshow(im, cmap=plate, vmin=sky - 25, vmax=sky + 25 + 45 * max(1, s / 10))
save(f, "etc-p")
# --- etendue
f = fig(6.5, 2.5); ax = f.add_axes([.27, .18, .68, .8]); T = [("Hubble ACS", 2.4, .87, .0031, RED), ("JWST NIRCam", 5.68, 1, .0027, RED), ("SDSS", 2.5, .77, 1.5, BLUE), ("Roman WFI", 2.36, .85, .281, RED), ("ZTF", 1.22, .8, 47., BLUE), ("Subaru HSC", 8.2, .85, 1.77, BLUE), ("Rubin", 6.42, 1, 9.6, BLUE)]
T = sorted([(n, np.pi / 4 * d * d * q * fov, c) for n, d, q, fov, c in T], key=lambda q: q[1]); print("etendue", [(a, round(b, 3)) for a, b, _ in T])
for i, (n, e, c) in enumerate(T): ax.barh(i, np.log10(e) + 2.5, left=-2.5, height=.55, color=c, lw=0); label(ax, np.log10(e) + .04, i, f"{e:.3g}", va="center")
ax.set_yticks(range(len(T)), [q[0] for q in T]); ax.set_xticks([-2, -1, 0, 1, 2], ["0.01", "0.1", "1", "10", "100"]); ax.set_xlim(-2.5, 3); ax.set_xlabel("survey speed: collecting area × field (m² deg², log scale)"); ax.spines["left"].set_visible(False); ax.tick_params(axis="y", length=0, labelcolor=INK); save(f, "etendue")
# --- stacking real structure
s = m51_sky(200); f = fig(6.5, 1.85); e = s * 260 + 8
for i, k in enumerate([1, 10, 100, 1000]): im = rng.poisson(e * .06 * k) / k / .06 + rng.normal(0, 3 / .06 / np.sqrt(k), e.shape); ax = bare(f.add_axes([i * .252, 0, .244, .88]), f"{k:,} frame" + "s" * (k > 1)); ax.imshow(im, cmap=plate, vmin=8, vmax=75)
save(f, "stack")
