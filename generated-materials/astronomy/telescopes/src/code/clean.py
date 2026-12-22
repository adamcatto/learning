"""An interferometer from end to end: antennas, uv tracks, dirty image, CLEAN."""
import numpy as np
AS = np.pi / 180 / 3600                                   # arcsec in radians

def tracks(ants, dec, hours, lam):
    """ants: (n, 3) east, north, up in metres, at latitude +34.  Returns u, v in wavelengths."""
    lat = np.radians(34.);  E, N_, U = ants.T
    P = np.stack([-np.sin(lat)*N_ + np.cos(lat)*U, E, np.cos(lat)*N_ + np.sin(lat)*U])
    i, j = np.triu_indices(len(ants), 1);  bx, by, bz = (P[:, j] - P[:, i]) / lam
    H = np.radians(np.asarray(hours) * 15)[:, None];  d = np.radians(dec)
    u = np.sin(H) * bx + np.cos(H) * by
    v = -np.sin(d)*np.cos(H) * bx + np.sin(d)*np.sin(H) * by + np.cos(d) * bz
    return u.ravel(), v.ravel()

def grid_uv(u, v, n, cell):
    """Count samples in each Fourier cell.  cell = image pixel in radians."""
    S = np.zeros((n, n));  du = 1 / (n * cell)
    for s in (1, -1):                                     # the sky is real: V(-u) = V(u)*
        np.add.at(S, (np.round(s*v/du).astype(int) % n, np.round(s*u/du).astype(int) % n), 1)
    return (S > 0).astype(float)                          # uniform weighting

def clean(dirty, beam, gain=.1, niter=2000, stop=0.):
    """Hogbom CLEAN: find the peak, subtract a scaled beam there, repeat."""
    n = len(dirty);  res = dirty.copy();  model = np.zeros_like(dirty)
    for _ in range(niter):
        i, j = np.unravel_index(res.argmax(), res.shape)
        if res[i, j] < stop: break
        f = gain * res[i, j];  model[i, j] += f
        res -= f * np.roll(beam, (i - n//2, j - n//2), (0, 1))
    return model, res

def vla(scale=1.0):
    """A 27-antenna Y shape, like the Very Large Array (A configuration at scale 1)."""
    r = 21e3 * scale * (np.arange(1, 10) / 9)**1.716
    a = np.radians([5, 125, 245])
    return np.array([[q*np.sin(b), q*np.cos(b), 0] for b in a for q in r])

def make_sky(n, rng):
    y, x = np.mgrid[:n, :n] - n // 2;  sky = np.zeros((n, n))
    for i, j, s, f in [(0, 0, .7, 1.), (34, 58, 5, .02), (-34, -58, 6, .02)]:
        sky += f * np.exp(-((y - i)**2 + (x - j)**2) / 2 / s**2)
    for k in range(9, 52):                                # a pair of thin jets
        for s in (1, -1):
            sky[n//2 + s*int(.55*k + 2*np.sin(k/8)), n//2 + s*k] += .035
    return sky

def observe(sky, S, noise, rng):
    n = len(sky);  k = S > 0
    V = np.fft.fft2(np.fft.ifftshift(sky))
    V = V + noise * (rng.normal(size=S.shape) + 1j * rng.normal(size=S.shape))
    dirty = np.fft.fftshift(np.fft.ifft2(V * S).real) / S.mean()
    beam = np.fft.fftshift(np.fft.ifft2(S).real) / S.mean()
    return dirty, beam

if __name__ == "__main__":
    n, cell, lam = 256, .3 * AS, .06
    rng = np.random.default_rng(0);  sky = make_sky(n, rng)
    for name, hours in [("snapshot", [0.]), ("8-hour track", np.linspace(-4, 4, 97))]:
        S = grid_uv(*tracks(vla(1.), 45., hours, lam), n, cell)
        dirty, beam = observe(sky, S, .02, rng)
        far = np.hypot(*(np.mgrid[:n, :n] - n//2)) > 6
        side = np.abs(beam[far]).max()
        model, res = clean(dirty, beam)
        print(f"{name:13s} fills {100*S.mean():4.1f}% of the uv plane, worst sidelobe {side:.2f}, "
              f"residual rms {dirty.std():.3f} -> {res.std():.3f}")
