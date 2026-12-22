from _c import *
from raytrace import trace, rms
# --- chromatic aberration
f = fig(6.5, 2.35); ax = bare(f.add_axes([0, 0, .56, .93]), "One lens: blue focuses short of red"); ax.set_xlim(-1.2, 5.4); ax.set_ylim(-1.15, 1.15)
y = np.linspace(-1, 1, 50); w = .2 * (1 - y**2); ax.fill(np.r_[-w, w[::-1]], np.r_[y, y[::-1]], color=FILL, ec=INK, lw=1)
for c, fl in ((BLUE, 3.3), (TEAL, 3.9), (RED, 4.5)):
    for h in (-.9, .9): ax.plot([0, 5.3], [h, h - h / fl * 5.3], color=c, lw=1.2)
    ax.plot(fl, 0, "o", color=c, ms=6, mec=PAPER, mew=1.2, zorder=5)
for h in (-.9, .9): ax.plot([-1.2, 0], [h, h], color=INK, lw=1.2)
ax = f.add_axes([.66, .2, .33, .66]); L = np.linspace(.4, .7, 100)
nB = lambda l: np.sqrt(1 + 1.03961212*l**2/(l**2-.00600069867) + .231792344*l**2/(l**2-.0200179144) + 1.01046945*l**2/(l**2-103.560653))
nF = lambda l: np.sqrt(1 + 1.34533359*l**2/(l**2-.00997743871) + .209073176*l**2/(l**2-.0470450767) + .937357162*l**2/(l**2-111.886764))
s = lambda F: 100 * (F / F[np.argmin(abs(L - .55))] - 1); f1 = 1 / (nB(L) - 1); Vb, Vf = [(n(.5876) - 1) / (n(.4861) - n(.6563)) for n in (nB, nF)]
pb, pf = Vb / (Vb - Vf), -Vf / (Vb - Vf); P = pb * (nB(L) - 1) / (nB(.5876) - 1) + pf * (nF(L) - 1) / (nF(.5876) - 1)
ax.plot(L * 1000, s(f1), color=RED); ax.plot(L * 1000, s(1 / P), color=BLUE); ax.set_xlabel("wavelength (nm)"); ax.set_title("Change in focal length (%)")
label(ax, 470, -2.0, "single lens"); label(ax, 600, -.5, "achromat"); ax.set_ylim(-2.8, 1.6); print("chromatic", s(f1)[[0, -1]], s(1/P).min(), s(1/P).max())
save(f, "chromatic")
# --- spots vs conic constant
f = fig(6.5, 3.3)
for j, F in enumerate((8., 3.)):
    for i, (K, name) in enumerate([(0, "sphere"), (-.7, "K = −0.7"), (-1, "paraboloid"), (-1.3, "K = −1.3")]):
        ax = bare(f.add_axes([.09 + i * .23, .50 - j * .49, .215, .41])); p = trace(K, F=F, field=600.); p -= p.mean(1, keepdims=True)
        L = 6 if F == 8 else 60; ax.scatter(*p, s=1.2, color=BLUE, lw=0); ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_aspect("equal"); ax.add_patch(plt.Rectangle((-L, -L), 2*L, 2*L, fill=False, ec=GRID, lw=1))
        if j == 0: ax.set_title(name, fontsize=9)
        ax.text(0, -L*1.06, f"rms {rms(p):.1f}″", fontsize=8, ha="center", va="top")
        if i == 0: label(ax, -L*1.12, 0, f"f/{F:.0f}\n(box {2*L}″)", ha="right", va="center")
save(f, "conic-p")
# --- telescope designs, traced
def surf(R, K, z0, s=1): return lambda r: z0 + s * r**2 / (R * (1 + np.sqrt(np.clip(1 - (1 + K) * r**2 / R**2, 0, None))))
def hit(p, d, S):                                          # Newton on z - S(r) = 0
    t = (S(0.) - p[1]) / d[1]
    for _ in range(40): q = p + t * d; g = q[1] - S(q[0]); h = 1e-5; q2 = p + (t + h) * d; t -= g * h / ((q2[1] - S(q2[0])) - g)
    q = p + t * d; e = 1e-5; n = np.array([-(S(q[0] + e) - S(q[0] - e)) / 2 / e, 1]); n /= np.hypot(*n); return q, d - 2 * (d @ n) * n
f = fig(6.5, 4.9); T = ["Newtonian", "Cassegrain", "Gregorian", "Schmidt camera", "Three-mirror anastigmat", "Off-axis Gregorian"]
def draw(ax, S, r0, r1, c=INK): r = np.linspace(r0, r1, 60); ax.plot(r, S(r), color=c, lw=2.4, solid_capstyle="butt")
for i, t in enumerate(T):
    ax = bare(f.add_axes([(i % 3) * .34, .5 - (i // 3) * .5, .32, .44]), t); ax.set_aspect("equal"); ax.set_xlim(-1.35, 1.35); ax.set_ylim(-.75, 2.75)
    H = [-.95, -.62, -.32, .32, .62, .95]; top = 2.65
    if i == 0:
        S = surf(6.4, -1, 0); draw(ax, S, -1, 1); ax.plot([-.44, .3], [1.66, 2.4], color=INK, lw=2.4); ax.plot([-1.02, -1.02], [.1, 1.8], color=GRID, lw=1.5); ax.plot([1.02, 1.02], [.1, 2.6], color=GRID, lw=1.5)
        for h in (-.95, -.7, -.48, .48, .7, .95): q, d = hit(np.array([h, top]), np.array([0, -1.]), S); k = (2.1 + q[0] - q[1]) / (d[1] - d[0]); m = q + k * d; ax.plot([h, q[0], m[0], -1.1], [top, q[1], m[1], 2.1], color=RED, lw=.9)
        ax.plot([-1.12, -1.12], [1.93, 2.27], color=BLUE, lw=3); label(ax, -1.34, 1.72, "focus", fontsize=8, va="top", bbox=dict(fc=PAPER, ec="none", pad=1))
    if i in (1, 2):
        f1 = 2.0; S = surf(2 * f1, -1, 0); hole = .17; [draw(ax, S, *r) for r in ((-1, -hole), (hole, 1))]; zf = -.45
        # secondary conic with foci at the prime focus f1 and at zf
        z2 = 1.45 if i == 1 else 2.38; a = abs(f1 - z2); b = z2 - zf; m = b / a
        if i == 1: R2 = 2 * a * b / (b - a); K2 = -((m + 1) / (m - 1))**2; s2 = 1
        else: R2 = 2 * a * b / (a + b); K2 = -((m - 1) / (m + 1))**2; s2 = -1
        S2 = surf(R2, K2, z2, s2); rm = (.33 if i == 1 else .24); draw(ax, S2, -rm, rm)
        for h in ([-.95, -.65, -.4, .4, .65, .95]):
            q, d = hit(np.array([h, top]), np.array([0, -1.]), S); q2, d2 = hit(q, d, S2); k = (zf - q2[1]) / d2[1]; e = q2 + k * d2; ax.plot([h, q[0], q2[0], e[0]], [top, q[1], q2[1], e[1]], color=RED, lw=.9)
        ax.plot([-.17, .17], [zf, zf], color=BLUE, lw=3); label(ax, .25, zf - .03, "focus", fontsize=8, va="center")
    if i == 3:
        S = surf(2.6, 0, 0); draw(ax, S, -1.15, 1.15); r = np.linspace(-.8, .8, 80); ax.fill_between(r, 2.6 + .5 * (r**4 - .6 * r**2) * .5, 2.5, color=FILL, ec=INK, lw=1); g = np.radians(np.linspace(-12, 12, 30)); ax.plot(1.3 * np.sin(g), 2.6 - 1.3 * np.cos(g), color=BLUE, lw=3)
        for an, c in ((0, RED), (np.radians(9), TEAL)):
            for h in (-.72, -.36, .36, .72): d = np.array([-np.sin(an), -np.cos(an)]); q, o = hit(np.array([h, 2.5]), d, S); tgt = np.array([-1.3 * np.sin(an), 2.6 - 1.3 * np.cos(an)]); ax.plot([h - d[0] * .15, h, q[0], tgt[0]], [2.65, 2.5, q[1], tgt[1]], color=c, lw=.9)
        label(ax, -.75, 2.2, "corrector plate", fontsize=8, bbox=dict(fc=PAPER, ec="none", pad=1)); label(ax, .35, 1.42, "curved focus", fontsize=8, bbox=dict(fc=PAPER, ec="none", pad=1))
    if i == 4:
        ax.set_ylim(-.75, 2.75); M1 = lambda r: .16 * r**2; draw(ax, M1, -1, -.55); draw(ax, M1, .55, 1); r = np.linspace(-.5, .5, 40); ax.plot(r, 1.62 + .12 * r**2, color=INK, lw=2.4); ax.plot(r, -.12 + .3 * r**2, color=INK, lw=2.4)
        for h in (-.95, -.6, .6, .95): s = np.sign(h); a = abs(h); m2 = s * a * .5; m3 = s * (.08 + (a - .55) * .75 + .05); P = [(h, top), (h, M1(h)), (m2, 1.62 + .12 * m2**2), (m3, -.12 + .3 * m3**2), (s * .02 * a, .92)]; ax.plot(*zip(*P), color=RED, lw=.9)
        ax.plot([-.22, .22], [.92, .92], color=BLUE, lw=3); label(ax, 1.0, -.15, "M1", fontsize=8); label(ax, .62, 1.6, "M2", fontsize=8); label(ax, .52, -.2, "M3", fontsize=8)
    if i == 5:
        S = surf(3.0, -1, 0); draw(ax, S, -.05, 1.25); F1 = 1.5; zf = .35; a = 0.33; z2 = F1 + a; b = z2 - zf; m = b / a; S2 = surf(2 * a * b / (a + b), -((m - 1) / (m + 1))**2, z2, -1); draw(ax, S2, -.36, .02)
        for h in (.15, .4, .65, .9, 1.15): q, d = hit(np.array([h, top]), np.array([0, -1.]), S); q2, d2 = hit(q, d, S2); k = (zf - q2[1]) / d2[1]; e = q2 + k * d2; ax.plot([h, q[0], q2[0], e[0]], [top, q[1], q2[1], e[1]], color=RED, lw=.9)
        ax.plot([-.15, .15], [zf, zf], color=BLUE, lw=3); label(ax, -1.3, 1.0, "nothing blocks\nthe beam", fontsize=8)
save(f, "designs")
# --- mirrors to scale
f = fig(6.5, 3.5); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_aspect("equal"); ax.set_xlim(0, 118); ax.set_ylim(-5, 60)
def hexes(cx, cy, pitch, keep, c):
    n = 0
    for q in range(-25, 26):
        for r in range(-25, 26):
            x, y = pitch * (q + r / 2), pitch * r * .8660254; d = np.hypot(x, y)
            if keep(x, y, d): n += 1; ax.add_patch(plt.matplotlib.patches.RegularPolygon((cx + x, cy + y), 6, radius=pitch / 1.7320508 * .95, orientation=0, color=c, lw=0))
    return n
LO, HI = 5.35, 19.5
print("ELT segs", hexes(23, 33, 1.265, lambda x, y, d: LO < d < HI, BLUE))
for k in range(7):
    a = np.radians(60 * k + 30); q = (0, 0) if k == 6 else (8.7 * np.cos(a), 8.7 * np.sin(a)); ax.add_patch(plt.Circle((60 + q[0], 33 + q[1]), 4.2, color=BLUE, lw=0))
hexes(85, 40.5, 1.56, lambda x, y, d: .5 < d < 4.9, BLUE); hexes(85, 24, 1.32, lambda x, y, d: .5 < d < 2.75, RED)
ax.add_patch(plt.Circle((102, 40.5), 4.1, color=BLUE, lw=0)); ax.add_patch(plt.Circle((102, 24), 4.2, color=BLUE, lw=0)); ax.add_patch(plt.Circle((102, 24), 2.55, color=PAPER, lw=0))
ax.add_patch(plt.Circle((113, 40.5), 1.2, color=RED, lw=0)); ax.add_patch(plt.Circle((113, 24), 1.27, color=BLUE, lw=0)); ax.add_patch(plt.Circle((113, 33), .02, color=INK))
for x, y, s in [(23, 9.5, "ELT  39 m\n798 segments"), (60, 17.5, "Giant Magellan\n7 × 8.4 m"), (85, 33.8, "Keck  10 m"), (85, 19, "JWST  6.5 m"), (102, 34.5, "VLT  8.2 m"), (102, 17.9, "Rubin  8.4 m"), (113, 37.2, "Hubble\n2.4 m"), (113, 20.9, "Mt Wilson\n2.5 m, 1917")]: label(ax, x, y, s, ha="center", va="top", fontsize=8)
px, py = 74, 9; ax.add_patch(plt.Circle((px, py + 1.55), .16, color=INK)); ax.plot([px, px], [py + .75, py + 1.35], color=INK, lw=1.6); ax.plot([px - .2, px, px + .2], [py, py + .8, py], color=INK, lw=1.1); label(ax, px + 1.2, py + .2, "a person, 1.75 m", fontsize=8)
ax.plot(70, 1, "s", color=BLUE, ms=6); label(ax, 71.5, .2, "on the ground"); ax.plot(90, 1, "s", color=RED, ms=6); label(ax, 91.5, .2, "in space"); ax.set_ylim(-1, 55)
save(f, "mirrors")
# --- growth of aperture
f = fig(6.5, 3.0); ax = f.add_axes([.09, .15, .89, .8]); ax.set_yscale("log")
L = [(1609, .015, "Galileo"), (1673, .20, "Hevelius"), (1824, .24, "Dorpat"), (1888, .91, "Lick"), (1897, 1.02, "Yerkes")]
M = [(1668, .033, "Newton"), (1721, .15, "Hadley"), (1789, 1.26, "Herschel"), (1845, 1.83, "Rosse"), (1917, 2.54, "Hooker"), (1948, 5.08, "Palomar"), (1975, 6.0, "BTA-6"), (1993, 10., "Keck"), (2009, 10.4, "GTC"), (2029, 39.3, "ELT")]
Sp = [(1990, 2.4, "Hubble"), (2021.98, 6.5, "JWST"), (2026.66, 2.4, "Roman")]
for D, c, s in ((L, TEAL, "lenses"), (M, BLUE, "mirrors"), (Sp, RED, "in space")):
    x, y, n = zip(*D); ax.plot(x, y, "o" if c != RED else "D", color=c, ms=7 if c != RED else 6, mec=PAPER, mew=1.4, label=s, zorder=4)
    for a, b, t in D:
        dx, ha = (3.5, "left") if t not in ("Yerkes", "GTC", "Lick", "Roman", "Dorpat", "BTA-6", "ELT", "Hooker") else (-3.5, "right"); q = dict(Yerkes=(3.5, "left"), Lick=(-3.5, "right"), GTC=(3.5, "left"), Keck=(-3.5, "right"), JWST=(3.5, "left"), Hubble=(-3.5, "right"), Palomar=(-3.5, "right"), **{"BTA-6": (2, "left")}, Roman=(3.5, "left")).get(t, (dx, ha)); label(ax, a + q[0], b * {"Palomar": 1.35, "BTA-6": .72, "Hooker": 1.3, "ELT": 1, "Keck": 1.35}.get(t, 1), t, ha=q[1], va="center", fontsize=8)
yr = np.array([1600, 2035]); al = np.array(sorted(L + M))[:, :2].astype(float); k = np.polyfit(al[:, 0], np.log2(al[:, 1]), 1); print("doubling yrs", 1 / k[0]); ax.plot(yr, 2**np.polyval(k, yr), color=MUTE, lw=1.5, ls=(0, (6, 4)), zorder=1); label(ax, 1722, .055, f"doubles every {1/k[0]:.0f} years", color=MUTE)
ax.set_xlim(1595, 2062); ax.set_ylim(.01, 80); ax.set_yticks([.01, .1, 1, 10], ["1 cm", "10 cm", "1 m", "10 m"]); ax.set_title("Diameter of the leading telescopes"); ax.legend(loc="lower right"); ax.grid(axis="y")
save(f, "growth")
# --- field rotation
f = fig(6.5, 2.65); lat = np.radians(30)
ax = bare(f.add_axes([0, 0, .42, .9]), "Alt-azimuth mount, no derotator"); ax.set_aspect("equal"); ax.set_xlim(-1.05, 1.05); ax.set_ylim(-1.05, 1.05); rng = np.random.default_rng(8)
for x, y, s in zip(*rng.uniform(-1, 1, (2, 70)), rng.uniform(.6, 2.2, 70)):
    r, a = np.hypot(x, y), np.arctan2(y, x); t = np.linspace(0, np.radians(14), 20)
    if r < 1: ax.plot(r * np.cos(a + t), r * np.sin(a + t), color=INK, lw=s)
ax.plot(0, 0, "+", color=RED, ms=9, mew=1.6); label(ax, .06, .05, "guide star", color=INK, fontsize=8)
ax = f.add_axes([.52, .17, .44, .72]); az = np.radians(np.linspace(0, 360, 241)); al = np.radians(np.linspace(10, 89.3, 120)); A, H = np.meshgrid(az, al); R = 15.04 * np.cos(lat) * np.cos(A) / np.cos(H)
im = ax.contourf(np.degrees(A), np.degrees(H), np.abs(R), levels=[0, 5, 10, 20, 40, 80, 4000], colors=["#f3f5f9", "#cfdcf4", "#9fbaea", "#6a92da", "#2f62b8", "#123373"]); ax.set_xticks([0, 90, 180, 270, 360], ["N", "E", "S", "W", "N"]); ax.set_ylabel("altitude (degrees)"); ax.set_title("Field rotation (degrees per hour), latitude 30°")
for x, y, s, c in [(90, 40, "<5", "#17181c"), (180, 25, "10–20", "#17181c"), (180, 62, "20–40", "#ffffff"), (180, 76, "40–80", "#ffffff")]: ax.text(x, y, s, ha="center", va="center", fontsize=8, color=c)
save(f, "fieldrot")
