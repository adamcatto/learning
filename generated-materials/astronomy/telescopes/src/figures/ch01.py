from _c import *
from photons import photon_rate
# --- ladder of angles
f = fig(6.5, 3.5); ax = f.add_axes([0, 0, 1, 1]); bare(ax); ax.set_xlim(4.2, -6.2); ax.set_ylim(0, 1)
ax.plot([3.9, -5.6], [.5, .5], color=INK, lw=1.2)
for e in range(3, -6, -1): ax.plot([e, e], [.485, .515], color=INK, lw=.8)
for e, s in [(np.log10(3600), "1°"), (np.log10(60), "1′"), (0, "1″"), (-3, "1 mas"), (np.log10(1e-6)+.55, "")]:
    if s: ax.plot([e, e], [.47, .53], color=INK, lw=1.8); label(ax, e, .435, s, ha="center", fontweight="bold")
top = [(1865, "Moon", .60), (45, "Jupiter", .60), (.1, "Pluto", .60), (.045, "Betelgeuse's\ndisc", .74), (5e-4, "Sun at\n30 light years", .60), (42e-6, "M87* black\nhole ring", .60)]
for a, s, y in top:
    e = np.log10(a); ax.plot([e, e], [.52, y - .01], color=BLUE, lw=1); ax.plot(e, .5, "o", ms=6, color=BLUE, mec=PAPER, mew=1.2, zorder=5); label(ax, e, y, s, ha="center", va="bottom")
bot = [(60, "human eye", .33), (1.0, "10 cm telescope,\nor any size\nthrough bad air", .33), (.05, "Hubble", .33), (.0116, "39 m ELT\n(1.6 µm: 11 mas)", .19), (3e-3, "VLTI\n130 m", .33), (20e-6, "Event Horizon\nTelescope", .33)]
for a, s, y in bot:
    e = np.log10(a); ax.plot([e, e], [.48, y + .01], color=RED, lw=1); ax.plot(e, .5, "D", ms=5, color=RED, mec=PAPER, mew=1.2, zorder=5); label(ax, e, y, s, ha="center", va="top")
label(ax, 4.1, .93, "Things to see (how wide they look)", color=INK, fontweight="bold"); label(ax, 4.1, .03, "Finest detail an instrument can show", fontweight="bold")
ax.plot(4.15, .945, "o", color=BLUE, ms=6, clip_on=False); ax.plot(4.15, .045, "D", color=RED, ms=5, clip_on=False)
for t in ax.texts[-2:]: t.set_x(4.05)
save(f, "angles")
# --- buckets: same field, growing apertures
rng = np.random.default_rng(4); n = 150; f = fig(6.5, 2.05)
xy = rng.uniform(5, n - 5, (420, 2)); m = 12 + 12 * rng.power(3.0, 420); yy, xx = np.mgrid[:n, :n]
base = np.zeros((n, n))
for (x, y), q in zip(xy, m): base += 10**(-.4 * q) * np.exp(-((xx - x)**2 + (yy - y)**2) / 2 / 1.3**2) / (2*np.pi*1.3**2)
for i, (D, s) in enumerate([(.05, "5 cm"), (.25, "25 cm"), (1., "1 m"), (8., "8 m")]):
    r = photon_rate(0, D, throughput=.4) * 10; img = rng.poisson(base * r + photon_rate(26.5, D) * 10)
    ax = bare(f.add_axes([i * .252, 0, .244, .86]), f"{s}:  {photon_rate(18, D, throughput=.4)*10:,.0f} photons");
    sky = photon_rate(26.5, D) * 10; ax.imshow(np.arcsinh((img - sky) / np.sqrt(sky + 1) / 5), cmap=plate, vmin=.12, vmax=[2, 3, 4, 5.5][i])
save(f, "buckets")
# --- magnitude scale
f = fig(6.5, 2.6); ax = f.add_axes([.02, .2, .96, .7]); ax.set_xlim(-28.5, 32.5); ax.set_ylim(0, 1); ax.spines["left"].set_visible(False); ax.set_yticks([])
ax.set_xticks(range(-25, 31, 5)); ax.set_xlabel("apparent magnitude   (smaller is brighter; 5 magnitudes = a factor of 100)")
for x, s, y in [(-26.7, "Sun", .2), (-12.7, "full Moon", .2), (-4.6, "Venus", .45), (0, "Vega", .2), (6, "eye limit", .45), (14, "Pluto", .2), (21.3, "20 cm telescope\nlimit (1 h)", .5), (27.4, "8 m limit\n(1 h)", .2), (31, "Hubble\ndeepest", .55)]:
    ax.plot([x, x], [0, y - .02], color=GRID, lw=1); ax.plot(x, 0, "o", color=BLUE, ms=6, clip_on=False, zorder=4); label(ax, x, y, s, ha="center", va="bottom")
for x in (0, 10, 20, 30):
    label(ax, x, .9, ["$9×10^9$", "$9×10^5$", "88", "0.009"][x // 10], ha="center", fontweight="bold")
label(ax, -3, .9, "photons per second on 1 m² (visible band):", ha="right", color=MUTE)
save(f, "mags")
# --- aperture buys two things
from scipy.ndimage import gaussian_filter
s = m51_sky(260); f = fig(6.5, 3.05); rng = np.random.default_rng(1)
def view(blur, ph): b = gaussian_filter(s, blur) if blur else s; return rng.poisson((b + .004) * ph) / ph
T = [("Few photons, blurred", 6, 12), ("Many photons, blurred", 6, 4e4), ("Many photons, sharp", 0, 4e4)]
for i, (t, b, p) in enumerate(T):
    v = view(b, p); ax = bare(f.add_axes([i * .336, 0, .328, .92]), t); ax.imshow(np.arcsinh(np.clip(v, 0, None) * 12), cmap=plate, vmin=.03, vmax=2.2)
save(f, "twogains")
