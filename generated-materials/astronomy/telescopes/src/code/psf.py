"""The image of a star is |Fourier transform of the aperture|^2."""
import numpy as np

def grid(n, pad):
    """Pupil coordinates in units of the aperture radius; the array is `pad` diameters wide."""
    c = (np.arange(n) - n // 2) * 2 * pad / n
    return np.meshgrid(c, c)

def psf(pupil):
    """Image-plane intensity.  One output pixel = (lambda / D) / pad."""
    field = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(pupil)))
    return np.abs(field)**2 / np.abs(pupil).sum()**2            # peak = 1 when perfect

if __name__ == "__main__":
    n, pad = 2048, 16
    x, y = grid(n, pad);  r = np.hypot(x, y)
    p = psf((r <= 1).astype(float))
    cut = p[n // 2, n // 2:]                                     # from the peak outwards
    ang = np.arange(len(cut)) / pad                              # in units of lambda/D
    k = np.argmax(np.diff(cut) > 0);  a, b, c = cut[k-1:k+2]     # lowest sample, then a parabola
    zero = (k + (a - c) / (a - 2*b + c) / 2) / pad
    fwhm = 2 * np.interp(-.5, -cut[:pad * 2], ang[:pad * 2])
    X, Y = np.meshgrid(*[(np.arange(n) - n // 2) / pad] * 2)
    inside = lambda q: p[np.hypot(X, Y) <= q].sum() / p.sum()
    print(f"first dark ring  {zero:.2f} lambda/D")
    print(f"width at half    {fwhm:.2f} lambda/D")
    print(f"light inside the first dark ring  {100 * inside(1.22):.0f}%")
    lam, D = 550e-9, 2.4
    print(f"Hubble at 550 nm: {fwhm * lam / D * 206265 * 1000:.0f} milliarcseconds")
