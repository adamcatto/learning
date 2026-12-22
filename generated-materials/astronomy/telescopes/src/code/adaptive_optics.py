"""A complete adaptive-optics loop: sense slopes, reconstruct, correct, repeat."""
import numpy as np
from turbulence import screen

SUB, PX = 16, 8                                  # 16x16 lenslets, 8 phase samples across each
N, TEL = SUB * PX, 8.0                           # 8 m telescope
c = (np.arange(N) - N/2 + .5) / (N/2);  X, Y = np.meshgrid(c, c)
A = np.hypot(X, Y) <= 1

def slopes(phase):
    """Shack-Hartmann: the mean x and y tilt (rad per lenslet) in each lenslet."""
    b = phase.reshape(SUB, PX, SUB, PX)
    sx = (b[:, :, :, -1] - b[:, :, :, 0]).mean(1) * PX / (PX - 1)
    sy = (b[:, -1, :, :] - b[:, 0, :, :]).mean(2) * PX / (PX - 1)
    return np.concatenate([sx[lit], sy[lit]])
lit = A.reshape(SUB, PX, SUB, PX).mean((1, 3)) > .5

# Deformable mirror: 17x17 actuators, each pushes up a pyramid-shaped bump
a = np.linspace(-1, 1, SUB + 1)
tent = lambda x, x0: np.clip(1 - np.abs(x - x0) * SUB / 2, 0, None)
acts = [(p, q) for p in a for q in a if np.hypot(p, q) < 1 + 1.2 / SUB]
bumps = np.array([np.outer(tent(c, q), tent(c, p)).ravel() for p, q in acts])

# Calibrate: poke each actuator, record the slopes, invert the matrix
M = np.array([slopes(b.reshape(N, N)) for b in bumps]).T
R = np.linalg.pinv(M, rcond=.03)

def strehl(ph): return np.abs(np.exp(1j * ph[A]).mean())**2

def run(steps=400, r0=.75, wind=12., rate=1000., gain=.45, noise=.12, delay=1, seed=0):
    """r0 is quoted at the science wavelength (K band here).  Returns Strehl vs time."""
    rng = np.random.default_rng(seed);  dx = TEL / N
    air = screen(1024, dx, r0, rng);  cmd = np.zeros(len(acts));  queue = [cmd] * (delay + 1)
    out = []
    for t in range(steps):
        s = int(t * wind / rate / dx) % 1024
        atm = np.roll(air, -s, 1)[:N, :N]                  # frozen flow: the wind blows it past
        res = atm - (queue[0] @ bumps).reshape(N, N)       # what is left after the mirror
        meas = slopes(res) + rng.normal(0, noise, M.shape[0])
        cmd = .999 * cmd + gain * (R @ meas)               # leaky integrator
        queue = queue[1:] + [cmd]
        out.append((strehl(atm), strehl(res)))
    return np.array(out), atm, res

if __name__ == "__main__":
    s, *_ = run(steps=300)
    print(f"{len(acts)} actuators, {M.shape[0]} slope measurements")
    print(f"no correction:   Strehl {s[50:, 0].mean():.3f}")
    for r in (1000, 300, 100):
        print(f"loop at {r:4d} Hz: Strehl {run(steps=300, rate=r)[0][50:, 1].mean():.2f}")
