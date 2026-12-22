"""Weigh a planet: measure a star's velocity to better than 1/1000 of a pixel."""
import numpy as np
C = 299792458.
rng = np.random.default_rng(5)
R, PX = 100_000, 3                                     # resolving power, pixels per element
lnlam = np.arange(np.log(500e-9), np.log(520e-9), 1 / (R * PX))      # log grid: a Doppler
lam = np.exp(lnlam)                                                  # shift is a translation
lines = rng.uniform(500e-9, 520e-9, 400);  depth = rng.uniform(.05, .7, 400)

def star(v):
    """Normalised spectrum of a star moving at v m/s (lines about 6 km/s wide)."""
    s = np.ones_like(lam);  w = 2.6e3 / C
    for l, d in zip(lines, depth):
        s *= 1 - d * np.exp(-((lnlam - np.log(l) - v / C) / w)**2 / 2)
    return s

template = star(0.)
slope = (star(5.) - star(-5.)) / 10                    # change in flux per m/s

def velocity(obs, counts):
    """Least-squares shift: project the residual on the template's slope."""
    w = counts / template                              # inverse variance for photon noise
    return (w * slope * (obs - template)).sum() / (w * slope**2).sum()

def limit(counts):                                     # the Fisher-information floor
    return 1 / np.sqrt((counts * slope**2 / template).sum())

if __name__ == "__main__":
    counts = 200**2                                    # S/N = 200 per pixel
    print(f"one pixel = {C / R / PX:.0f} m/s;  photon-noise floor = {limit(counts):.2f} m/s")
    t = np.sort(rng.uniform(0, 12.6, 40))              # nights
    true = 55.9 * np.sin(2 * np.pi * t / 4.23)         # a 51 Pegasi b
    got = np.array([velocity(rng.poisson(star(v) * counts) / counts, counts) for v in true])
    print(f"scatter about the true curve = {(got - true).std():.2f} m/s")
    P = np.linspace(2, 10, 4000)
    def power(p):
        M = np.stack([np.sin(2*np.pi*t/p), np.cos(2*np.pi*t/p), np.ones_like(t)], 1)
        return ((M @ np.linalg.lstsq(M, got, rcond=None)[0] - got)**2).sum()
    best = P[np.argmin([power(p) for p in P])]
    print(f"best period = {best:.2f} days (true 4.23)")
