"""How well can two blurred stars be told apart?  Direct imaging vs the quantum limit."""
import numpy as np
from scipy.optimize import minimize_scalar
x = np.linspace(-12, 12, 4801);  dx = x[1] - x[0]            # units: sigma of the PSF
g = lambda x: np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
image = lambda s: (g(x - s/2) + g(x + s/2)) / 2              # two equal stars, separation s

def fisher_direct(s, h=1e-4):
    """Information per photon about s, from recording where photons land."""
    d = (image(s + h) - image(s - h)) / 2 / h
    return (d**2 / image(s)).sum() * dx
FISHER_QUANTUM = 1 / 4                                       # Tsang, Nair & Lu (2016)

def simulate(s, photons, trials, rng):
    """RMS error of the maximum-likelihood separation for both measurements."""
    direct, modes = [], []
    p = image(s) * dx;  p /= p.sum();  Q = s**2 / 16         # Hermite modes: Poisson, mean Q
    for _ in range(trials):
        n = rng.multinomial(photons, p)
        nll = lambda q: -(n * np.log(image(q))).sum()
        direct.append(minimize_scalar(nll, bounds=(0, 6), method="bounded").x)
        modes.append(4 * np.sqrt(rng.poisson(Q, photons).mean()))
    err = lambda e: np.sqrt(np.mean((np.array(e) - s)**2))
    return err(direct), err(modes)

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("separation   info per photon        rms error, 2000 photons")
    print("  (sigma)    direct / quantum       direct / mode sorting")
    for s in (.2, .5, 1., 2., 4.):
        a, b = simulate(s, 2000, 60, rng)
        print(f"{s:6.1f}       {fisher_direct(s):.4f} / {FISHER_QUANTUM:.4f}"
              f"        {a:.3f} / {b:.3f}")
