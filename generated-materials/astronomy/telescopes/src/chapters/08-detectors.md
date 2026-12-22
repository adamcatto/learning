---
id: detectors
n: 8
part: Measuring
title: Catching every photon
lede: The best detectors record more than nine photons in ten. Turning their output into honest numbers takes four extra exposures and one line of arithmetic.
---

For 250 years the detector on every telescope was a human eye. It misses nine photons in ten, forgets everything after a tenth of a second and cannot be checked later. Photographic plates, from the 1880s, could stare for hours, but caught only one or two photons in a hundred. Today's silicon chips catch more than 90. Swapping film for a chip made every telescope on Earth behave as if its mirror were seven times wider.

## A photon frees an electron

In silicon, electrons are bound to their atoms. To free one costs a fixed minimum energy, the **band gap**: 1.12 electronvolts. A photon carries

$$E = \frac{hc}{\lambda} = \frac{1.24\ \text{eV}}{\lambda/1\,\text{µm}}.$$ {#eq:energy}

If that exceeds the gap, the photon is absorbed and frees one electron.^[Not two, for visible light. An X-ray photon has energy to spare and frees one electron for every 3.65 eV. So an X-ray camera counts electrons to learn the *energy* of each photon, and every X-ray image is also a crude spectrum.] If it does not, the photon passes through as if the silicon were glass. So silicon goes blind beyond 1.1 µm, and infrared astronomy needs other crystals.

{{fig bandgap wide | The longest wavelength that each detector material can see. JWST's detectors are in green. A small gap has a price: heat frees electrons too, so infrared detectors must be cold. Those of MIRI run at 7 K.}}

::: cards
Q: Why can silicon not detect light beyond 1.1 µm?
A: Such photons carry less than silicon's band gap of 1.12 eV, so they cannot free an electron and pass through.
Q: Why must infrared detectors be cold?
A: Their band gap is small, so heat frees electrons as easily as light does. The camera's own warmth would also shine on them.
:::

## Buckets in a row

The chip is divided into **pixels** by voltages that make small wells where electrons collect. When the exposure ends, a **charge-coupled device** (CCD) passes its charge from pixel to pixel, like a line of people with buckets, to one amplifier at the corner.

{{fig ccd wide | A CCD in three acts. The charge moves; the amplifier does not.}}

Moving charge is almost perfect: 99.9999% survives each step. A **CMOS** chip instead has an amplifier in each pixel. It reads much faster and dominates phones, and now many telescopes. Infrared detectors work in a similar way: they can be read again and again as the charge builds up, which reduces noise and catches cosmic rays in the act.

The output is a number, in "counts" or ADU, not electrons. The conversion is the **gain** $g$, in electrons per count.

## Four kinds of noise

- **Photon noise.** Photons arrive at random. If you expect $N$, you get $N\pm\sqrt N$. No detector can avoid it.
- **Dark current.** Heat frees electrons without light. Cooling to −100 °C all but stops it in silicon.
- **Read noise.** The amplifier adds an error of 2 to 5 electrons at each reading, light or no light.
- **Pixel differences.** Pixels differ in sensitivity by a percent or so. This error grows with the signal, so without correction it limits bright measurements.

There is a beautiful trick here. How do you measure a gain, when you cannot see the electrons? Use the noise.

::: math Weighing electrons with their own randomness
Shine a steady light. The mean count is $\bar S = N/g$. The variance of $N$ is $N$, for photons, so in counts the variance is

$$V = \frac{N}{g^2} + \frac{\sigma_{\text{read}}^2}{g^2} = \frac{\bar S}{g} + \frac{\sigma^2_{\text{read}}}{g^2}.$$

Take pairs of frames at several light levels and plot variance against mean. You get a straight line with slope $1/g$. Subtracting the two frames of a pair first removes the pixel differences, which are the same in both. This is the **photon transfer curve**, the first thing measured on any new detector.
:::

{{fig ptc wide | Left: the noise of one pixel against its signal. Read noise dominates at the bottom, photons in the middle, pixel differences at the top. Right: the same star sampled by large, right-sized and small pixels.}}

::: cards
Q: Name the four noise sources in a detector pixel, and how each scales with signal S.
A: Read noise (constant), dark current (its own square root), photon noise (√S), pixel differences (∝ S).
Q: How do you measure the gain of a detector without seeing any electrons?
A: Plot variance against mean for flat light. Photon statistics make the slope 1/gain.
:::

## How large a pixel?

A picture holds no ripples finer than $D/\lambda$ cycles per radian ({@ch:diffraction}). To record a ripple you need at least two samples per cycle, which is the **Nyquist** rule. So use pixels of $\lambda/2D$, or in practice two to three pixels across the width of a star. Larger ones lose detail; much smaller ones add read noise for nothing.

## From raw frame to honest picture

A raw frame is not a picture of the sky. It is

$$\text{raw} = \text{bias} + \text{dark}\times t + \text{flat}\times\text{sky}\times t .$$ {#eq:raw}

So measure each of the unwanted terms separately, and undo them in reverse order:

::: algo Calibrating an image
1. **Bias**: many zero-second exposures. Take their median.
2. **Dark**: many exposures as long as the real one, with the shutter closed. Subtract the bias, take the median.
3. **Flat**: many exposures of an evenly lit screen or the twilight sky. Subtract bias and dark, take the median, divide by the mean.
4. **Science**: $(\text{raw} - \text{bias} - \text{dark}) / \text{flat}$.

The median, because a cosmic ray that hits one frame of fifteen does not move it at all. Many frames, because calibration noise is added to your picture.
:::

{{code calibrate.py | Simulate a detector, measure its gain, calibrate a frame}}

{{fig calib wide | The frames made by the listing. The dust speck, dark corners and hot pixels in the raw frame are gone in the result.}}

The scatter of the blank sky falls to the limit set by photons alone. That is the definition of a job well done: nothing left but physics.

## Beyond counting charge

Some detectors avoid read noise altogether. **Electron-multiplying** CCDs turn each electron into hundreds before reading, so that single photons stand out. **Superconducting** detectors, colder than 0.1 K, sense the tiny warming or the broken electron pairs from each photon, and so record its arrival time and its colour as well. And at wavelengths beyond a fifth of a millimetre, photons are too feeble to free anything. There you measure warmth, with a **bolometer**, or treat light as a wave and amplify it, as radio does ({@ch:spectrum}).

::: cards
Q: How many pixels should cover the width of a star?
A: At least two (Nyquist), typically two to three.
Q: Write the calibration recipe in one line.
A: (raw − bias − dark) / flat.
:::

::: problems
P: A pixel holds up to 100,000 electrons and the converter outputs 16 bits (0–65,535). What gain just uses the full range? Is the rounding error important if read noise is 4 e⁻?
S: $g = 100{,}000/65{,}535 = 1.5$ e⁻ per count. Rounding to whole counts adds $g/\sqrt{12} = 0.44$ e⁻. In quadrature with 4 e⁻ that is negligible.
P: You need 1,000 electrons per pixel to beat read noise, and your sky gives 0.5 per second. You could take one 2,000 s exposure or 200 of 10 s. Compare the read noise if it is 4 e⁻ per reading.
S: One exposure: 4 e⁻, against a photon noise of $\sqrt{1000} = 32$. Two hundred exposures: $4\sqrt{200} = 57$ e⁻, worse than the photon noise. But one long exposure collects many cosmic rays and cannot be cleaned by a median. A handful of exposures, about 5 of 400 s (9 e⁻), is the usual compromise.
P: How good must the flat field be to measure a star to 0.1%? How many electrons per pixel must the flats contain, if the star covers 20 pixels?
S: Errors in 20 pixels average to $\epsilon/\sqrt{20}$, so each pixel may be wrong by 0.45%. That needs $1/0.0045^2 \approx 50{,}000$ electrons per pixel: one well-exposed flat in principle, ten or more in practice.
:::
