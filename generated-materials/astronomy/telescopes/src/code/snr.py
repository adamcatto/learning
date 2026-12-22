"""A working exposure-time calculator."""
import numpy as np
from photons import photon_rate

def snr(mag, t, D, fwhm, sky=21.8, pix=.2, read=3., dark=.001, thru=.35, frames=1):
    """Signal-to-noise for a star, V band.  fwhm in arcsec, sky in mag/arcsec^2."""
    r = .67 * fwhm                                   # near-optimal aperture radius
    S = photon_rate(mag, D, throughput=thru) * t * .71    # that aperture holds 71% of a Gaussian
    area = np.pi * r**2;  npix = max(area / pix**2, 1)
    B = photon_rate(sky, D, throughput=thru) * t * area
    return S / np.sqrt(S + B + dark * t * npix + frames * npix * read**2)

def limit(target, **k):
    """Faintest magnitude reaching the target S/N (bisection)."""
    lo, hi = 0., 40.
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if snr(m, **k) > target else (lo, m)
    return lo

setups = {
    "20 cm backyard":  dict(D=.2, fwhm=2.5, sky=20.5, pix=1.0),
    "8 m, seeing 0.7": dict(D=8., fwhm=.7),
    "Hubble 2.4 m":    dict(D=2.4, fwhm=.07, sky=22.8, pix=.04),
    "39 m with AO":    dict(D=39., fwhm=.005, pix=.002),
}

if __name__ == "__main__":
    for name, s in setups.items():
        print(f"{name:16s} 1 h, S/N=5 limit: V = {limit(5, t=3600, frames=6, **s):.1f}")
    a = setups["8 m, seeing 0.7"]
    print("8 m, V=24:", "  ".join(f"{t} s -> S/N {snr(24, t, **a):.0f}" for t in (60, 240, 960)))
