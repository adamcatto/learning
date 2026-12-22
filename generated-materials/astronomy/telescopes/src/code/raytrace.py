"""Trace rays off a conic mirror and measure the blur, in arcseconds."""
import numpy as np

def trace(K, D=1.0, F=4.0, field=0.0, rings=24):
    """Mirror of diameter D, focal ratio F, conic constant K (0 sphere, -1 paraboloid).
    Star `field` arcseconds off axis.  Returns angles (arcsec) where rays cross focus."""
    R = 2 * F * D                                        # radius of curvature = 2 f
    # 1. A bundle of parallel rays, spread evenly over the mirror
    r = D / 2 * np.sqrt((np.arange(rings) + .5) / rings)
    a = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    x, y = (r[:, None] * np.cos(a)).ravel(), (r[:, None] * np.sin(a)).ravel()
    t = field / 206265
    d = np.array([np.sin(t), 0, -np.cos(t)])             # travelling down onto the mirror
    # 2. Where they hit: the height ("sag") of a conic surface
    s2 = x**2 + y**2
    z = s2 / (R * (1 + np.sqrt(1 - (1 + K) * s2 / R**2)))
    # 3. The surface normal there, from the gradient of  s^2 - 2Rz + (1+K)z^2 = 0
    n = np.stack([x, y, (1 + K) * z - R]);  n /= np.linalg.norm(n, axis=0)
    # 4. Reflect:  d' = d - 2 (d.n) n
    out = d[:, None] - 2 * (d @ n) * n
    # 5. Continue to the focal plane z = R/2 and convert position to angle
    s = (R / 2 - z) / out[2]
    f = R / 2
    return np.stack([x + s * out[0], y + s * out[1]]) / f * 206265

def rms(p): return np.sqrt(((p - p.mean(1, keepdims=True))**2).sum(0).mean())

if __name__ == "__main__":
    for name, K in [("sphere", 0), ("paraboloid", -1)]:
        for field in (0, 300):
            blur = rms(trace(K, field=field))
            print(f"{name:10s}  star {field:3d} arcsec off axis:  rms blur {blur:6.2f} arcsec")
