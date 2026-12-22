"""See gamma rays with no optics: a shadow mask and a correlation (MURA)."""
import numpy as np
p = 53                                                    # a prime of the form 4m + 1
residues = {i * i % p for i in range(1, p)}
c = np.array([1 if i in residues else -1 for i in range(p)])
mask = (np.outer(c, c) == 1).astype(float)                # open where the signs agree
mask[0, :] = 0;  mask[1:, 0] = 1
decode = 2 * mask - 1;  decode[0, 0] = 1                  # the matching decoding array

corr = lambda a, b: np.fft.ifft2(np.fft.fft2(a) * np.conj(np.fft.fft2(b))).real

rng = np.random.default_rng(2)
sky = np.zeros((p, p))
for i, j, f in [(12, 15, 60), (30, 34, 25), (33, 39, 25), (41, 11, 12)]:
    sky[i, j] = f
# Every source casts a shifted copy of the mask's shadow on the detector
shadow = np.fft.ifft2(np.fft.fft2(sky) * np.fft.fft2(mask)).real
detector = rng.poisson(np.clip(shadow, 0, None) + 40.)    # plus a strong background
image = corr(detector, decode)

if __name__ == "__main__":
    spike = corr(mask, decode)
    print(f"mask open fraction {mask.mean():.2f}")
    print(f"point response: peak {spike[0, 0]:.0f}, "
          f"largest sidelobe {np.abs(spike).ravel()[1:].max():.0e}")
    print(f"detector contrast from the brightest source: {60 / detector.mean():.2f} of the mean level")
    s = image[sky == 0].std()
    for i, j in np.argwhere(sky > 0): print(f"source at ({i},{j}): {image[i, j] / s:5.1f} sigma")
