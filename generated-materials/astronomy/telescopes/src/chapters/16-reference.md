---
id: reference
n: -
part: Reference
title: Formulas, numbers and words
lede: Everything worth having at hand, on a few pages.
---

## The fifteen formulas

| Idea | Formula | Where |
|---|---|---|
| Small angle | $\theta = 206{,}265''\,w/d$ | {@eq:small-angle} |
| Magnitudes | $F_1/F_2 = 10^{-0.4(m_1-m_2)}$ | {@eq:mag} |
| Photons, V band | $8.8\times10^9\times10^{-0.4m}$ per s per m² | {@eq:photons} |
| Plate scale | $s = f\theta$ | {@eq:platescale} |
| Magnification | $M = f_{\text{obj}}/f_{\text{eye}}$ | {@eq:magnification} |
| Diffraction | $\theta\approx\lambda/D$; $0.12''$ for 1 m in green | {@eq:lamd} |
| Image of a star | $\lvert\FT(A\,\e^{\i\phi})\rvert^2$ | {@eq:psfphase} |
| Strehl ratio | $S\approx\e^{-\sigma^2}$ | {@eq:strehl} |
| Seeing | $0.98\,\lambda/r_0$, with $r_0\propto\lambda^{6/5}$ | {@eq:seeing} |
| Signal to noise | $St/\sqrt{St + n(Bt+dt+r^2)}$ | {@eq:ccd} |
| Position accuracy | $w/(2.355\,\text{S/N})$ | {@eq:centroid} |
| Resolving power | $R=\lambda/\Delta\lambda$, velocity $c/R$ | {@eq:R} |
| Radiometer | $\Delta T = T_{\text{sys}}/\sqrt{\Delta\nu\,\tau}$ | {@eq:radiometer} |
| Surface roughness | gain falls as $\e^{-(4\pi\varepsilon/\lambda)^2}$ | {@eq:ruze} |
| Interferometer | $V(u,v)=\FT(I)$ at $(u,v)=\mathbf b/\lambda$ | {@eq:fringe} |

## Constants

| Quantity | Value |
|---|---|
| Speed of light $c$ | $2.998\times10^8$ m/s |
| Planck's constant $h$ | $6.626\times10^{-34}$ J s |
| Boltzmann's constant $k$ | $1.381\times10^{-23}$ J/K |
| Photon energy | 1.24 eV at 1 µm |
| Astronomical unit (Earth to Sun) | $1.496\times10^{11}$ m |
| Light year | $9.461\times10^{15}$ m |
| Parsec | $3.086\times10^{16}$ m = 3.26 light years |
| Flux of a magnitude-0 star, V band | 3,640 Jy = $3.64\times10^{-23}$ W/m²/Hz |
| 1 radian | 57.3° = 206,265″ |

## Symbols

| Symbol | Meaning |
|---|---|
| $D$, $f$, $F$ | aperture diameter, focal length, focal ratio $f/D$ |
| $\lambda$, $\nu$ | wavelength, frequency |
| $\theta$, $\Omega$ | angle, solid angle on the sky |
| $m$ | magnitude; also the order of a grating |
| $W$, $\phi$, $\sigma$ | wavefront error (length), its phase (radians), rms of the phase |
| $S$ | Strehl ratio; in {@ch:noise}, the star's signal |
| $r_0,\ \tau_0,\ \theta_0$ | patch size, coherence time and isoplanatic angle of the air |
| $B$, $\mathbf b$, $(u,v)$ | baseline; the same as a vector; the same in wavelengths |
| $V$, $I$ | visibility, sky brightness |
| $\FT$ | Fourier transform |
| $\mathcal I$ | Fisher information |

## Glossary

**Aberration.** A departure from perfect focusing that is due to the shape or position of the optics.

**Active optics.** Slow correction, over seconds to minutes, of a mirror's own bending. Compare *adaptive optics*.

**Adaptive optics.** Fast correction, hundreds of times a second, of the blur caused by the air.

**Airmass.** Length of the path through the atmosphere, relative to straight up.

**Aperture.** The opening that collects light; also its diameter.

**Baseline.** The separation between two telescopes of an interferometer.

**Cassegrain.** A telescope with a concave first mirror and a convex second one, which sends light back through a hole in the first.

**Closure phase.** The sum of measured phases round a triangle of telescopes. Errors of single telescopes cancel in it.

**Coma.** The off-axis flaw of a paraboloid, which makes stars look like comets.

**Contrast.** The brightness of a planet divided by that of its star.

**Coronagraph.** An instrument that blocks a star's light so that faint things beside it can be seen.

**Diffraction limit.** The sharpness, about $\lambda/D$, set by the wave nature of light.

**Étendue.** Collecting area times solid angle. No optics can reduce it without losing light.

**Flat field.** An image of an even light, used to correct for differences in sensitivity between pixels.

**Focal ratio.** Focal length divided by aperture, written f/8 and so on. Small numbers are called fast.

**Isoplanatic angle.** The angle over which light passes through nearly the same turbulence.

**MTF.** Modulation transfer function: the fraction of contrast that survives at each fineness of detail.

**Point spread function (PSF).** The image that a telescope makes of a point.

**Quantum efficiency.** The fraction of photons that a detector records.

**Read noise.** The random error added each time a pixel is read.

**Seeing.** The blur of a star caused by the air, as a width in arcseconds.

**Speckle.** A bright grain in the image of a star, made by flaws in the wavefront.

**Strehl ratio.** Peak brightness of a star's image relative to that of a perfect telescope.

**Visibility.** Strength and phase of the fringes from a pair of telescopes: one sample of the Fourier transform of the sky.

**Wavefront.** A surface of equal phase, the crest of a wave.

**Zernike polynomials.** A standard set of shapes for describing wavefront errors over a disc.
