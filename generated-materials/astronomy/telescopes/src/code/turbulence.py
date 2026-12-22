"""Make a patch of turbulent air and look at a star through it."""
import numpy as np
from psf import grid, psf

def screen(n, dx, r0, rng):
    """Phase (rad) over n x n samples of spacing dx metres, Kolmogorov spectrum."""
    f = np.fft.fftfreq(n, dx);  fx, fy = np.meshgrid(f, f);  k = np.hypot(fx, fy)
    k[0, 0] = np.inf                                         # no power in the mean
    power = 0.0229 * r0**(-5/3) * k**(-11/3)                 # rad^2 m^2
    noise = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    return np.fft.ifft2(noise * np.sqrt(power) / (n * dx)).real * n * n

if __name__ == "__main__":
    rng = np.random.default_rng(3);  r0 = 0.10               # 10 cm: ordinary seeing at 500 nm
    big = [screen(1024, .05, r0, rng) for _ in range(6)]     # 51 m of air
    D = np.mean([np.mean((s[:, 4:] - s[:, :-4])**2) for s in big])
    print(f"mean square phase difference over 20 cm: {D:.1f} rad^2  (theory {6.88 * 2**(5/3):.1f})")

    # A 2 m telescope at 500 nm: many frozen instants, and their average
    n, tel, pad = 256, 2.0, 2
    x, y = grid(n, pad);  A = (np.hypot(x, y) <= 1).astype(float)
    L0 = 2 * tel * pad                                       # screen width = largest swirl, 8 m
    frames = [psf(A * np.exp(1j * screen(2*n, L0/2/n, r0, rng)[:n, :n])) for _ in range(300)]
    longexp = np.mean(frames, 0)
    mas = 500e-9 / tel / pad * 206265e3                      # milliarcsec per pixel
    width = lambda p: 2 * np.sqrt((p >= p.max() / 2).sum() / np.pi) * mas
    seeing = .98 * 500e-9 / r0 * 206265e3
    print(f"diffraction limit  {width(psf(A)):5.0f} mas")
    print(f"long exposure      {width(longexp):5.0f} mas")
    print(f"theory             {seeing:5.0f} mas for unlimited swirls, "
          f"{seeing * np.sqrt(1 - 2.183 * (r0/L0)**.356):.0f} mas with an 8 m largest swirl")
