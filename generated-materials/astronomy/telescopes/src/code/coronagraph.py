"""A Lyot coronagraph in four Fourier transforms."""
import numpy as np
from psf import grid
F  = lambda a: np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(a), norm="ortho"))
Fi = lambda a: np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(a), norm="ortho"))
n, pad = 1024, 8
x, y = grid(n, pad);  r = np.hypot(x, y)
sx, sy = np.meshgrid(*[(np.arange(n) - n // 2) / pad] * 2)
sep = np.hypot(sx, sy)                                            # sky angle in lambda/D

def soft(edge):                                                   # an apodised pupil
    return np.clip((edge - r) * n / 2 / pad + .5, 0, 1)

def coronagraph(phase=0., mask=4., stop=.72, tilt=0., band=True):
    """Return final intensity.  mask: half-width in lambda/D.  tilt: source angle in lambda/D."""
    E = soft(1.) * np.exp(1j * (phase + np.pi * tilt * x))        # 1. light enters the pupil
    foc = F(E)                                                    # 2. first focus
    if band: foc = foc * (1 - np.exp(-(sep / mask)**2 * np.log(2)))    #    block the star
    lyot = Fi(foc)                                                # 3. back to a pupil: the leak
    lyot = lyot * soft(stop)                                      #    now sits at the rim; trim it
    return np.abs(F(lyot))**2                                     # 4. final image

def contrast_scale(stop=.72):
    return coronagraph(stop=stop, band=False).max()

if __name__ == "__main__":
    ref = contrast_scale();  zone = (sep > 5) & (sep < 9)
    plain = np.abs(F(soft(1.)))**2;  plain /= plain.max()
    print(f"no coronagraph      mean light 5-9 lambda/D: {plain[zone].mean():.1e}")
    print(f"perfect optics      {coronagraph()[zone].mean() / ref:.1e}")
    # polishing errors: random ripples, weaker at finer scales
    rng = np.random.default_rng(1)
    k = np.hypot(*np.meshgrid(*[np.fft.fftfreq(n)] * 2)) * n / pad / 2
    spec = np.where(k > .4, (k + .4)**-1.3, 0)
    ripple = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * spec).real
    ripple /= ripple[r < 1].std()
    for nm in (10, 1, .1, .01):
        c = coronagraph(ripple * 2 * np.pi * nm / 600)[zone].mean() / ref
        print(f"{nm:5.2f} nm rms error   {c:.1e}")
    print(f"planet at 7 lambda/D keeps {coronagraph(tilt=7.).max() / ref * 100:.0f}% of its light")
