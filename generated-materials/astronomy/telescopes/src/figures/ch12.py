from _c import *
import clean as cl
from scipy.special import j0, j1
# --- two telescopes and fringes
f = fig(6.5, 2.9); ax = bare(f.add_axes([0, 0, .47, 1])); ax.set_xlim(-2.4, 2.4); ax.set_ylim(-1.15, 3.1); ax.set_aspect("equal"); th = np.radians(28); u = np.array([np.sin(th), np.cos(th)])
for x in (-1.4, 1.4): t = np.linspace(-.42, .42, 30); R = lambda a, b: (x + a * np.cos(th) + b * np.sin(th), -a * np.sin(th) + b * np.cos(th)); ax.plot(*R(t, .8 * t**2), color=INK, lw=2.6); ax.plot([x, x], [-.04, -.45], color=INK, lw=1.4); a0 = np.array([x, 0]) + u * (1.3 if x > 0 else 3.0); arrow(ax, a0, np.array([x, 0]) + u * .12, color=RED, lw=1.3)
p = np.array([-1.4, 0]) + u * 2.8 * np.sin(th); ax.plot([1.4, p[0]], [0, p[1]], color=BLUE, lw=1.2, ls=(0, (5, 3))); ax.plot([-1.4, p[0]], [0, p[1]], color=GOLD, lw=4, alpha=.55, zorder=0); label(ax, -1.25, .85, "extra path\nB sin θ", ha="right"); arrow(ax, (-1.4, -.62), (1.4, -.62), arrowstyle="<|-|>"); label(ax, 0, -.68, "baseline B", ha="center", va="top"); label(ax, .35, .95, "wave crest", rotation=-28, color=MUTE, fontsize=8)
ax.plot([-1.4, 0, 1.4], [-.45, -.45, -.45], alpha=0); x = np.linspace(-3, 3, 500)
for i, (s, t) in enumerate([(0., "point star: visibility 1.0"), (.55, "small disc"), (1.22, "disc as wide as 1.22 fringes: 0")]): V = 1 if s == 0 else 2 * j1(np.pi * s) / (np.pi * s); ax = bare(f.add_axes([.54, .69 - i * .325, .45, .25]), t if i != 1 else f"small disc: visibility {V:.1f}"); ax.plot(x, 1 + V * np.cos(2 * np.pi * x), color=BLUE); ax.set_ylim(-.05, 2.1); ax.axhline(0, color=GRID, lw=1)
save(f, "fringes")
# --- visibility signatures
f = fig(6.5, 2.35); q = np.linspace(0, 3, 400)
for i, (t, V, d) in enumerate([("Uniform disc", lambda q: np.abs(2 * j1(np.pi * q + 1e-9) / (np.pi * q + 1e-9)), 0), ("Two equal stars", lambda q: np.abs(np.cos(np.pi * q)), 1), ("Thin ring", lambda q: np.abs(j0(np.pi * q)), 2), ("Soft blob", lambda q: np.exp(-(np.pi * q)**2 / 4 / np.log(2)), 3)]):
    ax = f.add_axes([.04 + i * .245, .2, .215, .38]); ax.plot(q, V(q), color=BLUE); ax.set_ylim(0, 1.05); ax.set_xlim(0, 3); ax.set_yticks([0, 1]); ax.set_xticks(range(4)); m = np.linspace(-1.3, 1.3, 90); X, Y = np.meshgrid(m, m); r = np.hypot(X, Y); I = [r < .5, (np.hypot(X - .5, Y) < .09) | (np.hypot(X + .5, Y) < .09), abs(r - .5) < .06, np.exp(-r**2 * 4 * np.log(2))][d]; ax = bare(f.add_axes([.04 + i * .245, .64, .215, .28]), t); ax.imshow(I * 1., cmap=plate)
f.text(.5, .03, "baseline × source size / λ", ha="center", fontsize=9, color=INK); save(f, "signatures")
# --- uv coverage, beam, dirty, clean
n, cell, lam = 256, .3 * cl.AS, .06; rng = np.random.default_rng(0); sky = cl.make_sky(n, rng); f = fig(6.5, 3.55); from scipy.ndimage import gaussian_filter
for r, (nm, h) in enumerate([("One moment", [0.]), ("Eight hours", np.linspace(-4, 4, 97))]):
    u, v = cl.tracks(cl.vla(1.), 45., h, lam); Sg = cl.grid_uv(u, v, n, cell); d, b = cl.observe(sky, Sg, .02, rng); mod, res = cl.clean(d, b, niter=3000); fin = gaussian_filter(mod, 1.1) * 2 * np.pi * 1.21 + res
    P = [("uv samples", None), ("beam", b), ("dirty image", d), ("after CLEAN", fin)]
    for i, (t, q) in enumerate(P):
        ax = bare(f.add_axes([.03 + i * .245, .5 - r * .5, .235, .43]), t if r == 0 else None)
        if i == 0: ax.plot(np.r_[u, -u] / 1e3, np.r_[v, -v] / 1e3, ".", color=BLUE, ms=1.6 if r == 0 else .5, rasterized=True); ax.set_aspect("equal"); ax.set_xlim(-620, 620); ax.set_ylim(-620, 620); label(ax, -.06, .5, nm, rotation=90, va="center", ha="right", transform=ax.transAxes, fontweight="bold")
        elif i == 1: ax.imshow(b, cmap=plate, vmin=-.02, vmax=.3)
        else: ax.imshow(np.arcsinh(np.clip(q, -.05, None) * 60), cmap=plate, vmin=-.6, vmax=4.)
save(f, "array-p")
# --- closure
f = fig(6.5, 2.2); ax = bare(f.add_axes([0, 0, .42, 1])); ax.set_xlim(-2.5, 2.5); ax.set_ylim(-1.5, 2.1); P = np.array([[-1.4, -.6], [1.4, -.6], [0, 1.4]])
for i in range(3): a, b = P[i], P[(i + 1) % 3]; ax.plot(*zip(a, b), color=BLUE, lw=1.6); m = (a + b) / 2; label(ax, *(m * [2.0, 1.75] + ([0, 0] if i == 0 else [0, .1])), ["φ₁₂ + e₁ − e₂", "φ₂₃ + e₂ − e₃", "φ₃₁ + e₃ − e₁"][i], ha="center", va="center", fontsize=8)
for i, p in enumerate(P): ax.plot(*p, "o", color=INK, ms=17); ax.text(*p, i + 1, color=PAPER, ha="center", va="center", fontweight="bold")
rng = np.random.default_rng(4); t = np.arange(60); ph = np.array([.5, -.9, 1.1]); er = np.cumsum(rng.normal(0, .55, (3, 60)), 1)
for j, (ttl, Y, k) in enumerate([("Phase on each baseline: scrambled by the air", [ph[i] + er[i] - er[(i+1)%3] for i in range(3)], 1), ("Their sum: steady", [sum(ph[i] + er[i] - er[(i+1)%3] for i in range(3)) + rng.normal(0, .12, 60)], 0)]):
    ax = f.add_axes([.5, .57 - j * .5, .48, .32]); [ax.plot(t, (y + np.pi) % (2 * np.pi) - np.pi, "o", ms=2.6, color=c) for y, c in zip(Y, C if k else [INK])]; ax.set_ylim(-3.4, 3.4); ax.set_yticks([-np.pi, 0, np.pi], ["−180°", "0", "180°"]); ax.set_xticks([]); ax.set_title(ttl)
save(f, "closure")
