---
id: flaws
n: 5
part: Waves
title: Flawed mirrors, and how to measure them
lede: Every optical error is a dent in the wavefront. Learn to describe dents, to say how much they cost, and to find them from pictures of a star.
---

Hubble reached orbit in April 1990. Its mirror was among the smoothest ever made. Its first pictures were blurred. The mirror had been polished, with exquisite precision, to the wrong shape.

By the end of this chapter you will have repeated the detective work that found out by how much.

## Dents in the wave

A perfect telescope turns flat crests into spherical ones that shrink to the focus. A flaw anywhere, in a mirror, a lens or the air, delays part of the crest. What reaches the focus is a sphere with dents.

{{fig wavefront wide | Rays travel at right angles to the crests. A perfect sphere sends them all to one point. A dented one sends them past it.}}

The depth of the dent at each point of the aperture is the **wavefront error** $W(\mathbf x)$. A path error of $W$ turns that piece's arrow by $\phi = 2\pi W/\lambda$. The recipe of {@ch:diffraction} needs one change:

$$\text{PSF} = \left|\FT\!\left(A\,\e^{\i\phi}\right)\right|^2.$$ {#eq:psfphase}

One trap: light travels to a mirror *and back*, so a bump of height $h$ makes a wavefront error of $2h$.

## An alphabet of flaws

Any dent pattern can be written as a sum of standard shapes, just as a chord is a sum of notes. For round apertures the standard set is the **Zernike polynomials**.

{{widget zernike | Mix flaws with the sliders. The left panel is the wavefront, the right is the star it makes. Try coma alone, then try to hide spherical aberration by adding defocus. | zernike-p | The first Zernike shapes, 1 rad rms each (blue lags, red leads), and the star each one makes. Tip and tilt only move the star.}}

Learn to read stars in {@fig:zernike} and you can diagnose a telescope at a glance. A comet shape means coma: the mirrors are out of line. A cross, or a line that flips direction as you focus, means astigmatism: something is bent. Three corners mean the mirror is pinched by three supports.

::: math What makes Zernikes special
In polar coordinates with the edge at $r=1$, the low orders are

| Name | Shape |
|---|---|
| Tip, tilt | $2r\cos\theta,\quad 2r\sin\theta$ |
| Defocus | $\sqrt3\,(2r^2-1)$ |
| Astigmatism | $\sqrt6\,r^2\cos2\theta,\quad \sqrt6\,r^2\sin2\theta$ |
| Coma | $\sqrt8\,(3r^3-2r)\cos\theta,\quad \sqrt8\,(3r^3-2r)\sin\theta$ |
| Spherical | $\sqrt5\,(6r^4-6r^2+1)$ |

They are **orthogonal**: the average over the disc of the product of two different ones is zero, and of each one squared is one. So if $\phi = \sum_j a_j Z_j$, each $a_j$ is the rms size of that flaw alone, and the total is a Pythagorean sum,

$$\sigma^2 = a_2^2 + a_3^2 + a_4^2 + \dots$$

They are also *balanced*. Look at spherical aberration: the $r^4$ is the flaw, and the $-6r^2$ is a dose of defocus that makes the best of it.
:::

::: cards
Q: A bump of height h on a mirror causes what wavefront error?
A: 2h, since light crosses it twice.
Q: A star looks like a small comet everywhere in the field. What flaw is it, and what is the likely cause?
A: Coma, from misaligned mirrors.
:::

## How much does a flaw cost?

The **Strehl ratio** $S$ is the peak brightness of the star divided by what it would be with no flaw. Perfect is 1. There is a remarkably simple estimate:

$$S \approx \e^{-\sigma^2},$$ {#eq:strehl}

where $\sigma$ is the rms phase error in radians. The *shape* of the flaw hardly matters.

::: math Where it comes from
At the peak, all pieces of the mirror should add in line. The total arrow, divided by its perfect length, is the average of $\e^{\i\phi}$ over the aperture. For small errors with zero mean, expand:

$$\left\langle \e^{\i\phi}\right\rangle \approx 1 + \i\langle\phi\rangle - \tfrac12\langle\phi^2\rangle = 1 - \tfrac12\sigma^2.$$

Square it: $S\approx 1-\sigma^2 \approx \e^{-\sigma^2}$. The exponential form is exact when the phases are many, independent and bell-shaped, which is why it survives to large errors.
:::

{{fig strehl wide | Left: the estimate against exact calculations for 130 random mirrors. Right: a star as the flaw grows, given as rms fractions of a wave. The scale is the same in each.}}

At $\sigma = \lambda/14$ the Strehl ratio is 0.8. By **Maréchal's criterion** that counts as "diffraction-limited". For a mirror in green light it means a surface good to $550/14/2 = 20$ nm rms, about 100 atoms. For a radio dish at 21 cm it means 7 mm, which is why radio dishes can be made of chicken wire.

::: cards
Q: What is the Strehl ratio, and how do you estimate it?
A: Peak brightness relative to a perfect telescope. S ≈ exp(−σ²), with σ the rms wavefront phase in radians.
Q: What rms wavefront error counts as diffraction-limited (Maréchal)?
A: λ/14, which gives a Strehl ratio of 0.8.
:::

## The Hubble affair

A mirror is polished against a test instrument. Hubble's, the **null corrector**, had one lens 1.3 mm out of position. The polishers matched the mirror to the faulty instrument perfectly. The mirror's edge ended up 2.2 µm too low, 1/50 the width of a hair. Two simpler tests had shown something wrong. They were dismissed as less precise.

{{fig hubble wide | A simulation of Hubble's flaw applied to an image of M51. Left: as launched. Middle: the same blurred data after the Richardson–Lucy algorithm. Right: with corrected optics.}}

At first sight the loss in {@fig:hubble} is modest, since the galaxy is still there. The numbers are not. In the flawed image only about 11% of a star's light lands within 0.1″ of its centre, where 87% should. The Strehl ratio in green light was 0.09.

In December 1993 astronauts installed small mirrors with the opposite flaw. Dents add, so $W$ plus $-W$ is zero, and Hubble has been diffraction-limited since.

## Undoing blur by computer

In the three years between, astronomers did what they could in software. {@eq:convolution} says blur multiplies each ripple by a known number, so why not divide? Because the number is near zero for fine ripples, and dividing by it amplifies noise without limit.

The **Richardson–Lucy** algorithm is a better way, and it is still in use everywhere from Hubble to microscopes. Treat the image as counted photons, and search for the sky most likely to have produced those counts:

::: algo Richardson–Lucy deconvolution
1. Start with a flat guess $s$ for the sky.
2. Blur the guess: $m = s * \text{PSF}$.
3. Compare with the data by *ratio*: $q = \text{data}/m$.
4. Blur the ratio with the flipped PSF, and multiply the guess by it.
5. Repeat from 2. Stop early, before noise starts to clump into false stars.

In code, with `conv` an FFT convolution: `s *= conv(data / conv(s, psf), psf[::-1, ::-1])`. The guess can never become negative, which is the hidden outside knowledge that lets it do better than division.
:::

It restored much of the detail, but not the faint stars. Lost photons can be put back in place, but their noise comes with them.

## Finding the flaw from pictures of a star

To build the correcting mirrors, engineers needed to know $W$ precisely, and the only instrument they had was the telescope itself, in orbit. All it could send was pictures of stars. Pictures record brightness, $|E|^2$. The phase, which holds the answer, is lost.

The way out is to take several pictures with *known* extra defocus. Then only one wavefront is consistent with all of them, and you find it by bouncing between two places. At the image you know the brightness. At the aperture you know the outline of the mirror. In each place, keep the current phase and replace the size of the arrows with what you know.

{{code phase_retrieval.py | Recovering a mirror's error from three pictures}}

{{fig retrieval wide | The listing at work. Left: three simulated photographs, 10 million photons each. Right: the wavefront recovered from them, and the true one.}}

The answer is good to 0.015 radians, or $\lambda/400$. Teams did this for Hubble in 1990 and found the same conic constant as the faulty test instrument predicted: $-1.0139$ in place of $-1.0023$. The method was then promoted from autopsy to routine. JWST aligned its 18 segments in this way in 2022, and checks itself every few days.

::: history The value of a crude test
The faulty null corrector was the most precise instrument in the building. The two tests that disagreed with it were cruder, so they were overruled. The official inquiry's lesson applies to any measurement: a crude independent check that disagrees violently is worth more than a precise one that shares your assumptions.
:::

::: cards
Q: Why can you not undo blur by simply dividing by the transfer function?
A: It is near zero for fine detail, so division amplifies noise without limit.
Q: How does phase retrieval find a wavefront when cameras record only brightness?
A: It uses several images at known defocus, iterating between image and aperture, and imposes the known amplitudes in each while keeping the phase.
:::

::: problems
P: The Hubble flaw had 263 nm rms of wavefront error. Use {@eq:strehl} to predict the Strehl ratio at 550 nm. Why does it disagree with the true 0.09?
S: $\sigma = 2\pi\times263/550 = 3.0$ rad, so $\e^{-9} = 1.2\times10^{-4}$. The estimate fails for large smooth flaws. Its derivation needs small or random phases. Here a broad zone of the mirror still agrees with itself in phase, and that zone makes the sharp core that saved Hubble's early science.
P: Three independent sources of error have rms 30, 40 and 50 nm. What is the total, and the Strehl ratio at 1 µm?
S: Add squares: $\sqrt{900+1600+2500} = 71$ nm. $\sigma = 2\pi\times71/1000 = 0.44$ rad and $S = 0.82$. Tables like this, called **error budgets**, are how telescopes are designed.
P: A flawed mirror and its conjugate, $W$ and $-W(-\mathbf x)$, give identical in-focus images. Why did the listing use images out of focus?
S: One image cannot tell those two apart. Known defocus breaks the tie: it adds to one and partly cancels the other, so their out-of-focus images differ.
:::
