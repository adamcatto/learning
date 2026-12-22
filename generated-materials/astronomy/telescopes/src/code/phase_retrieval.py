"""Work out a mirror's error from pictures of a star (Gerchberg-Saxton / Misell)."""
import numpy as np
from psf import grid
F  = lambda a: np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(a)))
Fi = lambda a: np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(a)))

n = 256
x, y = grid(n, 2);  r = np.hypot(x, y);  A = ((r <= 1) & (r > .33)).astype(float)
focus = np.sqrt(3) * (2 * r**2 - 1) * A                     # defocus, 1 rad rms
sph   = np.sqrt(5) * (6 * r**4 - 6 * r**2 + 1) * A          # spherical aberration
truth = 1.0 * sph + .25 * np.sqrt(6) * r**2 * np.cos(2 * np.arctan2(y, x)) * A

# The data: images at three focus settings, with photon noise.  Intensities only.
rng = np.random.default_rng(1)
shifts = [-3.0, 0.0, 3.0]
data = []
for s in shifts:
    I = np.abs(F(A * np.exp(1j * (truth + s * focus))))**2
    data.append(np.sqrt(rng.poisson(I / I.sum() * 1e7)))

def retrieve(steps=150):
    pupil = A.astype(complex)
    for k in range(steps):
        guesses = []
        for s, amp in zip(shifts, data):
            img = F(pupil * np.exp(1j * s * focus))              # to the image...
            img = amp * np.exp(1j * np.angle(img))               # keep phase, impose amplitude
            guesses.append(Fi(img) * np.exp(-1j * s * focus))    # ...and back
        pupil = A * np.exp(1j * np.angle(np.mean(guesses, 0)))   # impose the known aperture
    return np.angle(pupil)

if __name__ == "__main__":
    est = retrieve();  on = A > 0
    piston = np.angle(np.exp(1j * (est - truth))[on].sum())      # a constant phase is invisible
    est = np.angle(np.exp(1j * (est - piston)))
    err = est - truth
    print(f"true wavefront error  {truth[on].std():.2f} rad rms")
    print(f"error of the estimate {err[on].std():.3f} rad rms")
    basis = np.stack([A[on], focus[on], sph[on]], 1)
    print(f"spherical term: true 1.00, recovered {np.linalg.lstsq(basis, est[on])[0][2]:.2f} rad")
