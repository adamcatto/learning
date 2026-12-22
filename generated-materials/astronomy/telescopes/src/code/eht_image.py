"""Image M87* from the public EHT data (11 April 2017, low band)."""
import csv, gzip, itertools, os, numpy as np
from scipy.optimize import minimize
from scipy.ndimage import gaussian_filter, map_coordinates
UAS = np.pi / 180 / 3600 / 1e6                       # one micro-arcsecond in rad
HERE = os.path.dirname(os.path.abspath(__file__))

# 1. Load, group into scans, average.  Phases drift, so amplitudes are averaged
#    as amplitudes and closure phases as triple products.
rows = [r for r in csv.reader(gzip.open(HERE + "/../data/eht_m87_2017_101_lo.csv.gz", "rt"))
        if not r[0].startswith("#")]
t = np.array([float(r[0]) for r in rows])
scan = np.searchsorted(np.r_[np.unique(t)[1:][np.diff(np.unique(t)) > .05]], t, "right")
vis, uv, sig = {}, {}, {}
for s, r in zip(scan, rows):
    a, b, (u, v, amp, ph, sg) = r[1], r[2], map(float, r[3:8])
    for key, sign in (((s, a, b), 1), ((s, b, a), -1)):
        vis.setdefault(key, {})[r[0]] = amp * np.exp(1j * np.radians(sign * ph))
        uv.setdefault(key, []).append((sign * u, sign * v)); sig[key] = sg
uv = {k: np.mean(x, 0) for k, x in uv.items()}

mean_amp = {k: np.sqrt(max(np.mean([abs(z)**2 for z in x.values()]) - 2*sig[k]**2, 1e-6))
            for k, x in vis.items()}                   # mean power, minus its noise bias
amps = [(k, mean_amp[k], max(sig[k] / np.sqrt(len(vis[k])), .003)) for k in vis
        if k[1] < k[2] and np.hypot(*uv[k]) > 1e8]     # drop the co-located pairs
tri = []
for s in np.unique(scan):
    st = sorted({k[1] for k in vis if k[0] == s})
    for a, b, c in itertools.combinations(st, 3):
        legs = [(s, a, b), (s, b, c), (s, c, a)]
        if not all(l in vis for l in legs) or min(np.hypot(*uv[l]) for l in legs) < 1e8: continue
        T = [vis[legs[0]][q] * vis[legs[1]][q] * vis[legs[2]][q]
             for q in vis[legs[0]] if q in vis[legs[1]] and q in vis[legs[2]]]
        if len(T) > 3:
            err = np.sqrt(sum((sig[l] / mean_amp[l])**2 for l in legs) / len(T))
            if err < .5: tri.append((legs, np.angle(np.mean(T)), np.hypot(err, .035)))

# 2. The forward model: a pixel grid and one Fourier row per measurement.
N, FOV = 40, 120 * UAS
x = (np.arange(N) - N / 2 + .5) * FOV / N
X, Y = np.meshgrid(-x, x)                              # east is left on the sky
row = lambda k: np.exp(2j * np.pi * (uv[k][0] * X + uv[k][1] * Y)).ravel()  # UVFITS sign
A = np.array([row(a[0]) for a in amps]);  d = np.array([a[1] for a in amps])
LMT = np.array(["LM" in a[0] for a in amps])           # the LMT was poorly calibrated
sA = np.hypot(np.array([a[2] for a in amps]), np.where(LMT, .30, .10) * d)
legs = sorted({l for tr in tri for l in tr[0]});  B = np.array([row(l) for l in legs])
leg = np.array([[legs.index(l) for l in tr[0]] for tr in tri])     # triangle -> rows of B
cp, sC = np.array([tr[1] for tr in tri]), np.array([tr[2] for tr in tri])
def blob(fwhm):                                        # a round Gaussian holding 0.6 Jy
    g = np.exp(-(X**2 + Y**2) / (2 * (fwhm / 2.355 * UAS)**2)).ravel() + 1e-6
    return .6 * g / g.sum()

# 3. Loss = misfit + smoothness + entropy + total flux, with its exact gradient.
def loss(th, prior, w_smooth, w_ent):
    I = np.exp(th);  g = np.zeros_like(I)
    V = A @ I;  m = np.abs(V);  r = (m - d) / sA
    g += np.real((2 * r / sA / m / len(d) * V.conj()) @ A)
    W = B @ I;  e = np.angle(W[leg].prod(1)) - cp
    L = np.mean(r**2) + np.mean(2 * (1 - np.cos(e)) / sC**2)
    c = np.bincount(leg.ravel(), np.repeat(2 * np.sin(e) / sC**2 / len(cp), 3), len(B))
    g += np.imag((c / W) @ B)
    J = I.reshape(N, N) / .6 * 20
    for ax in (0, 1):
        D = np.diff(J, axis=ax);  L += w_smooth * np.mean(D**2)
        G = np.zeros((N, N));  sl = [slice(None)] * 2
        sl[ax] = slice(1, None);  G[tuple(sl)] += D
        sl[ax] = slice(None, -1); G[tuple(sl)] -= D
        g += w_smooth * 2 * G.ravel() / D.size / .6 * 20
    q = np.log(I / prior)
    L += w_ent * np.sum(I * q - I + prior) / .6 + 1e3 * (I.sum() / .6 - 1)**2
    g += w_ent * q / .6 + 2e3 * (I.sum() / .6 - 1) / .6
    return L, g * I

# 4. Start from a blob.  Blur and restart a few times to escape local minima.
def image(fwhm):
    prior = img = blob(fwhm)
    for w in (10, 4, 2, 1):
        res = minimize(loss, np.log(img), args=(prior, 30 * w, 3 * w), jac=True,
                       method="L-BFGS-B", bounds=[(-30, 0)] * N**2, options=dict(maxiter=300))
        sharp = np.exp(res.x)
        img = gaussian_filter(sharp.reshape(N, N), 1.5).ravel() + 1e-7
    V, W = np.abs(A @ sharp), np.angle((B @ sharp)[leg].prod(1))
    return sharp.reshape(N, N), V, W

def ring(im):                                          # fit the ridge of the ring
    az = np.radians(np.arange(0, 360, 5));  rr = np.arange(8, 36, .5)
    p = UAS * N / FOV                                  # pixels per micro-arcsecond
    def profile(cx, cy):
        return map_coordinates(im, [cy + rr[:, None] * np.cos(az) * p,
                                    cx - rr[:, None] * np.sin(az) * p], order=1)
    c = N / 2 - .5
    _, cx, cy = min((np.std(rr[profile(c + i, c + j).argmax(0)]), c + i, c + j)
                    for i in np.arange(-3, 3.1, .5) for j in np.arange(-3, 3.1, .5))
    P = profile(cx, cy);  mean = P.mean(0)
    return 2 * rr[P.argmax(0)].mean(), np.degrees(np.angle(mean @ np.exp(1j * az))) % 360

if __name__ == "__main__":
    print(f"{len(d)} amplitudes, {len(cp)} closure phases, {N * N} unknown pixels")
    out = {}
    for fwhm in (50, 66):
        sharp, V, W = image(fwhm)
        im = gaussian_filter(sharp, 15 / 2.355 / 3)    # blur to 15 uas; pixels are 3 uas
        print(f"prior {fwhm} uas: chi2 amplitude {np.mean(((V - d) / sA)**2):.2f}, "
              f"closure phase {np.mean(2 * (1 - np.cos(W - cp)) / sC**2):.2f}", end="")
        print("\n    ring diameter %.0f uas, brighter side at PA %.0f deg" % ring(im) if fwhm == 50 else "")
        out |= {f"sharp{fwhm}": sharp, f"im{fwhm}": im, f"V{fwhm}": V, f"W{fwhm}": W}
    np.savez_compressed(HERE + "/../data/eht_result.npz", uv=[uv[a[0]] for a in amps],
                        amp=d, sig=sA, cp=cp, scp=sC, **out)
