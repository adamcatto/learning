from _c import *
# --- refraction by slowing wavefronts
f = fig(6.5, 2.5); ax = bare(f.add_axes([0, 0, .55, 1])); ax.set_aspect("equal"); ax.set_xlim(-3, 3); ax.set_ylim(-2.1, 2.1)
ax.add_patch(plt.Rectangle((-3, -2.1), 6, 2.1, color=FILL, lw=0)); a1 = np.radians(45); a2 = np.arcsin(np.sin(a1) / 1.5)
d1 = np.array([np.sin(a1), -np.cos(a1)]); d2 = np.array([np.sin(a2), -np.cos(a2)])
for k in np.arange(-7, 8):
    x0 = k * .62                                        # where this crest meets the surface
    for d, up in ((d1, 1), (d2, -1)):
        t = np.array([-d[1], d[0]]) * up; t = t if t[1] * up > 0 else -t; L = np.linspace(0, 9, 200)
        x, y = x0 + L * t[0], L * t[1]; ok = (np.abs(x) < 2.99) & (np.abs(y) < 2.09); ax.plot(x[ok], y[ok], color=BLUE, lw=1.1)
ax.axhline(0, color=INK, lw=1); p = -d1 * 2.7
arrow(ax, p, (0, 0), color=RED, lw=1.8, mutation_scale=11); arrow(ax, (0, 0), d2 * 2.2, color=RED, lw=1.8, mutation_scale=11); ax.plot([0, 0], [-2, 2], color=MUTE, lw=.8, ls=(0, (5, 4)))
label(ax, -.42, 1.0, "$θ_1$", fontsize=10); label(ax, .13, -1.1, "$θ_2$", fontsize=10)
label(ax, 1.5, 1.8, "air: light at speed c", bbox=dict(fc=PAPER, ec="none", pad=1.5)); label(ax, 1.2, -1.95, "glass: speed c / 1.5", bbox=dict(fc=FILL, ec="none", pad=1.5))
ax = bare(f.add_axes([.6, 0, .4, 1])); ax.set_aspect("equal"); ax.set_xlim(-1.75, 2.7); ax.set_ylim(-1.5, 1.5)
y = np.linspace(-1, 1, 60); w = .32 * (1 - y**2); ax.fill(np.r_[-w, w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1)
for h in np.linspace(-.85, .85, 7):
    q = .32 * (1 - h * h); ax.plot([-1.7, -q], [h, h], color=RED, lw=1.1); ax.plot([-q, q, 2.2], [h, h * .97, 0], color=RED, lw=1.1)
for r in (.5, .9, 1.3, 1.7): t = np.radians(np.linspace(180 - 22, 180 + 22, 40)); ax.plot(2.2 + r * np.cos(t), r * np.sin(t), color=BLUE, lw=1)
for x in (-1.5, -1.15, -.8): ax.plot([x, x], [-1, 1], color=BLUE, lw=1)
label(ax, 0, 1.15, "a lens delays the middle most,\nso flat crests become curved", ha="center"); label(ax, 2.25, -.3, "focus", ha="center")
save(f, "refraction")
# --- parabola as equal-path curve
f = fig(6.5, 2.7)
for i, (ttl, K) in enumerate([("Paraboloid: all paths equal, one focus", -1), ("Sphere: edge rays cross too soon", 0)]):
    ax = bare(f.add_axes([i * .51, 0, .49, .92]), ttl); ax.set_aspect("equal"); F = 1.3; R = 2 * F; x = np.linspace(-1.5, 1.5, 200)
    z = lambda s: s**2 / (R * (1 + np.sqrt(1 - (1 + K) * s**2 / R**2)))
    ax.plot(x, z(x), color=INK, lw=2.2); ax.set_xlim(-1.75, 1.75); ax.set_ylim(-.12, 2.05)
    for h in np.linspace(-1.4, 1.4, 9):
        zz = z(h); n = np.array([h, (1 + K) * zz - R]); n /= np.hypot(*n); d = np.array([0, -1.]); o = d - 2 * (d @ n) * n
        t = (F - zz) / o[1] * (1.13 if K == 0 else 1); ax.plot([h, h], [1.95, zz], color=BLUE, lw=1); ax.plot([h, h + t * o[0]], [zz, zz + t * o[1]], color=RED, lw=1)
    if K == -1: ax.plot(0, F, "o", color=INK, ms=5); label(ax, .1, F + .1, "focus"); ax.plot([-1.6, 1.6], [1.8, 1.8], color=MUTE, lw=.8, ls=(0, (5, 4))); label(ax, 1.62, 1.86, "a flat wave crest", ha="right", color=MUTE, fontsize=8)
save(f, "fermat")
# --- plate scale
f = fig(6.5, 2.0); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(-3.2, 5.4); ax.set_ylim(-1.35, 1.35); y = np.linspace(-1, 1, 50); w = .16 * (1 - y**2)
ax.fill(np.r_[-w, w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1); fl, t = 4., .17
for h in (-.85, 0, .85):
    line(ax, [-3, 0, fl], [h, h, 0], BLUE, 1.2); line(ax, [-3, 0, fl], [h + 3 * t, h, -fl * t], RED, 1.2)
ax.plot([fl, fl], [-1.1, .5], color=INK, lw=2); ax.plot(fl, 0, "o", color=BLUE, ms=6); ax.plot(fl, -fl * t, "o", color=RED, ms=6)
arrow(ax, (.1, -1.22), (fl, -1.22), arrowstyle="<|-|>"); label(ax, 2, -1.17, "focal length f", ha="center", va="bottom"); arrow(ax, (fl + .25, 0), (fl + .25, -fl * t), arrowstyle="<|-|>"); label(ax, fl + .33, -.35, "s = f θ", va="center", fontweight="bold")
label(ax, -3.1, .93, "star 2", ha="left", va="bottom"); label(ax, -3.1, -.78, "star 1", ha="left"); label(ax, -1.25, .06, "θ", fontsize=11); label(ax, fl, .58, "detector", ha="center")
save(f, "platescale")
# --- two-lens telescope at three eyepieces
f = fig(6.5, 3.5)
for i, (fo, fe) in enumerate([(5., 1.6), (5., .8), (5., .4)]):
    ax = bare(f.add_axes([0, .68 - i * .33, 1, .31])); ax.set_xlim(-1.8, 10.6); ax.set_ylim(-1.1, 1.1); t = .05; D = .8
    for x, h, w0 in ((0, D + .1, .1), (fo + fe, .62, .08)): y = np.linspace(-h, h, 40); w = w0 * (1 - (y / h)**2); ax.fill(np.r_[x - w, x + w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1)
    ep = fe * (fo + fe) / fo
    for h in (-D, 0, D):
        for th, c in ((0, BLUE), (-t, RED)):
            yf = th * fo; ye = h + (yf - h) / fo * (fo + fe); sl = (yf - h) / fo - ye / fe; X = fo + fe + 1.35; ax.plot([-1.7, 0, fo + fe, X], [h - 1.7 * th, h, ye, ye + sl * (X - fo - fe)], color=c, lw=1)
    label(ax, 10.6, .3, f"$f_e$ = {fe:g}:  magnifies {fo/fe:.1f}×", ha="right", fontweight="bold"); label(ax, 10.6, -.1, f"exit beam {2*D*fe/fo:.2f} wide", ha="right", color=MUTE)
save(f, "telescope-p")
