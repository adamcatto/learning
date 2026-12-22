"""Simulate a raw detector frame, measure the gain from flats, and calibrate."""
import numpy as np
rng = np.random.default_rng(7)
N, GAIN, READ, BIAS = 256, 1.6, 4.0, 1000              # gain in e-/ADU, read noise in e-
y, x = np.mgrid[:N, :N]
qe    = 1 + rng.normal(0, .015, (N, N))                # pixels differ by 1.5%
qe   -= .25 * ((x-N/2)**2 + (y-N/2)**2) / N**2         # the corners are dimmer
qe[(x-70)**2 + (y-180)**2 < 100] *= .85                # a dust speck
dark  = rng.gamma(1.5, .01, (N, N))                    # dark current, e-/s
dark[rng.random((N, N)) < .002] = 8.                   # hot pixels

def expose(light, t):
    """light in photons/s/pixel -> raw counts (ADU)"""
    e = rng.poisson((light * qe + dark) * t) + rng.normal(0, READ, (N, N))
    return np.round(e / GAIN + BIAS)

stars = np.zeros((N, N))
for _ in range(60):
    f, u, v = 10**rng.uniform(1, 3.2), *rng.uniform(0, N, 2)
    stars += f * np.exp(-((x-u)**2 + (y-v)**2) / (2 * 1.8**2)) / (2 * np.pi * 1.8**2)
sky, T = 5., 60.

bias = np.median([expose(0*x, 0) for _ in range(25)], 0)
drk  = np.median([expose(0*x, T) - bias for _ in range(15)], 0)
flats = [expose(0*x + 4000., 5) for _ in range(15)]
flat = np.median([f - bias - drk * 5 / T for f in flats], 0);  flat /= flat.mean()
raw = expose(stars + sky, T)
sci = (raw - bias - drk) / flat                       # the whole recipe in one line

if __name__ == "__main__":
    # Photon transfer: Poisson light has variance = mean in electrons,
    # so in ADU the slope of variance against mean is 1 / gain
    pts = []
    for level in (200, 1000, 4000, 10000):
        a, b = expose(0*x + level, 1), expose(0*x + level, 1)
        pts.append((((a + b)/2 - bias).mean(), (a - b).var() / 2))
    slope, icpt = np.polyfit(*np.array(pts).T, 1)
    print(f"gain        true {GAIN:.2f}, measured {1/slope:.2f} e-/ADU")
    b1, b2 = expose(0*x, 0), expose(0*x, 0)
    print(f"read noise  true {READ:.2f}, measured {(b1 - b2).std() / np.sqrt(2) * GAIN:.2f} e-")
    blank = stars < .02
    print(f"background scatter: raw {raw[blank].std()*GAIN:.1f} e-, "
          f"calibrated {sci[blank].std()*GAIN:.1f} e-, "
          f"photon limit {np.sqrt(sky*T + READ**2):.1f} e-")
