from _c import *
import adaptive_optics as ao
from psf import grid, psf
from matplotlib.patches import FancyBboxPatch as Bx, Rectangle as Rc
# --- the loop
f = fig(6.5, 2.75); ax = bare(f.add_axes([0, 0, 1, 1])); ax.set_xlim(0, 13); ax.set_ylim(0, 5.5); xs = np.linspace(0, 1, 60); rough = lambda s: .13 * (np.sin(9 * xs + s) + .6 * np.sin(17 * xs + 2 * s) + .4 * np.sin(29 * xs))
for x0 in (.4, 1.0, 1.6): ax.plot(x0 + rough(1), 3.1 + 1.6 * xs, color=RED, lw=1.5)
label(ax, .1, 5.05, "bumpy wavefront from the star"); arrow(ax, (2.1, 3.9), (3.5, 3.9))
r = .9 * rough(1); ax.plot(4.0 + r, 3.1 + 1.6 * xs, color=INK, lw=3.5); [ax.plot([4.0 + r[k], 4.75], [3.1 + 1.6 * xs[k]] * 2, color=MUTE, lw=2) for k in range(4, 60, 9)]; ax.add_patch(Rc((4.75, 3.0), .22, 1.8, color=INK)); label(ax, 4.45, 5.05, "deformable mirror", ha="center")
label(ax, 4.45, 2.68, "(drawn unfolded)", ha="center", color=MUTE, fontsize=7.5)
for x0 in (5.7, 6.2, 6.7): ax.plot([x0, x0], [3.1, 4.7], color=BLUE, lw=1.5)
arrow(ax, (7.0, 3.9), (7.9, 3.9)); ax.plot([8.0, 8.5], [3.4, 4.4], color=INK, lw=2.5); label(ax, 8.3, 4.6, "beam splitter", ha="center"); arrow(ax, (8.6, 3.9), (10.3, 3.9)); ax.add_patch(Rc((10.4, 3.4), 1.0, 1.0, color=INK)); label(ax, 11.55, 3.9, "science\ncamera", va="center"); arrow(ax, (8.25, 3.4), (8.25, 2.15))
for x, t in ((8.25, "wavefront sensor\nmeasures slopes"), (4.45, "computer\nslopes → commands")): ax.add_patch(Bx((x - 1.45, .75), 2.9, 1.25, boxstyle="round,pad=0,rounding_size=.12", fc=FILL, ec="none")); label(ax, x, 1.38, t, ha="center", va="center")
arrow(ax, (6.75, 1.38), (5.95, 1.38)); arrow(ax, (4.45, 2.05), (4.45, 2.55)); label(ax, 6.35, .3, "500 to 2,000 times a second", ha="center", fontweight="bold"); save(f, "aoloop")
# --- Shack-Hartmann spots
s, atm, res = ao.run(steps=250); f = fig(6.5, 2.75); P = np.where(ao.A, atm - atm[ao.A].mean(), np.nan); v = np.nanstd(P) * 2.5
ax = bare(f.add_axes([0, 0, .31, .88]), "Wavefront, 8 m aperture"); ax.imshow(P, cmap=diverge, vmin=-v, vmax=v)
g = np.zeros((16 * 16,) * 2); b = atm.reshape(16, 8, 16, 8).transpose(0, 2, 1, 3)
for i in range(16):
    for j in range(16):
        if ao.lit[i, j]: g[i*16:(i+1)*16, j*16:(j+1)*16] = np.fft.fftshift(np.abs(np.fft.fft2(np.exp(1j * b[i, j]), (16, 16)))**2)
ax = bare(f.add_axes([.335, 0, .31, .88]), "What the sensor sees"); ax.imshow(g**.6, cmap=plate, extent=[0, 16, 0, 16]); [(ax.axhline(k, color=GRID, lw=.5), ax.axvline(k, color=GRID, lw=.5)) for k in range(17)]
sl = ao.slopes(atm); q = np.argwhere(ao.lit); n = len(q); ax = bare(f.add_axes([.67, 0, .31, .88]), "Slopes measured"); ax.set_aspect("equal"); ax.quiver(q[:, 1], q[:, 0], sl[:n], sl[n:], color=BLUE, angles="xy", scale_units="xy", scale=np.abs(sl).max() / 1.6, width=.006); ax.set_xlim(-1, 16); ax.set_ylim(-1, 16); save(f, "shwfs")
# --- before and after
f = fig(6.5, 2.4); full = lambda ph: psf(np.pad(ao.A * np.exp(1j * ph), 192)); a, r = full(atm), full(res); R = np.where(ao.A, res - res[ao.A].mean(), np.nan)
for i, (t, d, k) in enumerate([("Before: phase", P, dict(cmap=diverge, vmin=-v, vmax=v)), ("After, same scale", R, dict(cmap=diverge, vmin=-v, vmax=v)), ("Star before", crop(a / a.max(), 30)**.6, dict(cmap=plate)), ("Star after", crop(r / r.max(), 30)**.6, dict(cmap=plate))]): ax = bare(f.add_axes([[0, .185, .38, .565][i], .16, .175, .7]), t); ax.set_anchor("N"); ax.imshow(d, **k)
ax = f.add_axes([.8, .3, .195, .52]); ax.plot(np.arange(60), s[:60, 1], color=BLUE); ax.set_ylim(0, 1); ax.set_xlabel("milliseconds"); ax.set_title("Strehl"); save(f, "aorun")
# --- Strehl vs wavelength and guide stars geometry
f = fig(6.5, 2.7); ax = f.add_axes([.06, .17, .4, .74]); L = np.linspace(.4, 5, 200)
for w, c, t in ((60, VIOLET, "60 nm: extreme AO"), (150, BLUE, "150 nm: bright star"), (300, TEAL, "300 nm: laser star")): ax.plot(L, np.exp(-(2 * np.pi * w / 1000 / L)**2), color=c, label=t)
ax.legend(loc="lower right"); ax.set_xlabel("wavelength (µm)"); ax.set_title("Strehl ratio for a given residual error"); ax.set_ylim(0, 1); ax.set_xlim(.4, 5)
for i, t in enumerate(["natural star", "one laser star", "several stars"]):
    ax = bare(f.add_axes([.53 + i * .16, .02, .15, .86]), t); ax.set_xlim(-1.2, 1.2); ax.set_ylim(-.25, 3.4)
    for y, k in ((.55, 5), (1.7, 9)): xx = np.linspace(-1.15, 1.15, 80); ax.plot(xx, y + .05 * np.sin(k * xx) + .04 * np.sin(2.3 * k * xx), color=MUTE, lw=1.2)
    ax.plot([-.6, .6], [0, 0], color=INK, lw=3); ax.fill([-.6, .6, .6, -.6], [0, 0, 3.4, 3.4], color=BLUE, alpha=.13, lw=0)
    if i == 0: ax.fill([-.6, .6, 1.15, -.05], [0, 0, 3.4, 3.4], color=RED, alpha=.22, lw=0); label(ax, 0, -.2, "star is off to\none side", ha="center", va="top", fontsize=7.5)
    if i == 1: ax.fill([-.6, .6, 0], [0, 0, 2.7], color=GOLD, alpha=.5, lw=0); ax.plot(0, 2.7, "*", color=GOLD, ms=9); label(ax, 0, -.2, "cone misses\nhigh air", ha="center", va="top", fontsize=7.5)
    if i == 2: [(ax.fill([-.6, .6, x], [0, 0, 2.7], color=GOLD, alpha=.28, lw=0), ax.plot(x, 2.7, "*", color=GOLD, ms=8)) for x in (-.75, 0, .75)]; label(ax, 0, -.2, "tomography\nfills the volume", ha="center", va="top", fontsize=7.5)
save(f, "aomodes")
