---
id: planets
n: 14
part: The frontier
title: A firefly beside a lighthouse
lede: To photograph another Earth you must remove ten billion photons of starlight for every one you want to keep.
---

We know of more than 6,000 planets around other stars. Nearly all were found by their effect on the star, as in {@ch:spectra}. Only a few dozen have been *seen*. Seeing one matters, because light from the planet itself can be split into a spectrum, and could show oxygen, water or life.

Two numbers describe the difficulty. The **separation**: the Earth seen from 10 parsecs (33 light years) is 0.1″ from the Sun. And the **contrast**: how much fainter the planet is.

::: math How faint is a reflecting planet?
A planet of radius $R_p$ at distance $a$ from its star catches a fraction $\pi R_p^2/4\pi a^2$ of the star's light. It reflects part of that, and at half phase spreads it so that we receive, with reflectivity $A_g$,

$$C \approx \frac{A_g}{\pi}\left(\frac{R_p}{a}\right)^2.$$

For Earth, $R_p/a = 4.3\times10^{-5}$ and $A_g = 0.2$, so $C = 1.2\times10^{-10}$: one part in eight billion. For Jupiter, $1.3\times10^{-9}$.
:::

{{fig contrast wide | The planets of our own solar system seen from 10 parsecs (blue dots), and the faintest companions that different telescopes can see near a star. Curves are approximate. Everything photographed so far lies in the red box or above: young giants, still glowing from their birth.}}

Now recall the Airy pattern. At 0.1″ from its star, an 8 m telescope still shows rings a few ten-thousandths as bright as the peak. The planet is a million times fainter than the ring it sits on.

## A trick with two focuses

In 1930 Bernard Lyot wanted to see the Sun's faint corona without waiting for an eclipse. His **coronagraph** works for any star, and here is the idea in full.

Put a small dark spot at the focus, where the star's image falls. That stops most of its light. But the rings remain, and to a wave, blocking the centre of an image is like removing its coarse ripples, so what is left is concentrated at sharp *edges*. Let the light spread out again to a new image of the mirror. The leftover starlight now sits in a bright rim. **So put a slightly smaller hole there and cut off the rim.** A planet beside the star misses the dark spot, fills the second pupil evenly and loses only a little.

{{widget corona | Block the star, trim the rim, and find the planet. Then raise the mirror error by a tenth of a nanometre at a time, and see why this is hard. | lyot | Light passing through a coronagraph: the pupil, the first focus (logarithmic), the soft mask, the next pupil with the leftover starlight around its rim, and the final image (logarithmic, same scale as 2) after a stop at the red circle has removed it.}}

{{code coronagraph.py | A coronagraph in four Fourier transforms}}

With perfect optics the starlight falls from $10^{-4}$ to $2\times10^{-10}$ of its peak. Good enough for an Earth. Then look at the next lines.

## Speckles

An error of 10 nm, superb by the standards of {@ch:flaws}, ruins it a hundred thousand times over. A flaw in the mirror spreads some light into **speckles**, and a speckle looks exactly like a planet. How good must the mirror be?

::: math One ripple, two false planets
Give the wavefront a single ripple of small height $a$ radians, $\phi = a\cos(2\pi m x/D)$. Then

$$\e^{\i\phi}\approx 1 + \i\phi = 1 + \frac{\i a}{2}\,\e^{2\pi\i mx/D} + \frac{\i a}{2}\,\e^{-2\pi\i mx/D}.$$

Each exponential is a tilted plane wave, so each makes a copy of the star, at $\pm m\lambda/D$, with relative brightness $(a/2)^2$. To keep that below $10^{-10}$ needs $a < 2\times10^{-5}$ rad, which at 600 nm is 2 **picometres**. An atom is 100 times larger.
:::

That is not a polishing requirement, since deformable mirrors can cancel static errors. It is a *stability* requirement: nothing may drift by that much between one correction and the next.

::: cards
Q: What is the contrast between Earth and the Sun in visible light, and their separation seen from 10 parsecs?
A: About 10⁻¹⁰, at 0.1 arcseconds.
Q: Describe the steps of a Lyot coronagraph.
A: A mask at the focus blocks the star's core; the leftover starlight gathers at the rim of the next pupil image; a slightly undersized stop there removes it; then form the final image.
Q: A wavefront ripple of amplitude a radians makes speckles of what brightness?
A: (a/2)² of the star, on both sides of it.
:::

## Telling planets from flaws

If you cannot remove a speckle, find a way to recognise it.

**Rotate.** A telescope on an alt-azimuth mount sees the sky turn {@eq:fieldrot}, while the speckles come from its own optics and stay still. Leave the camera un-rotated on purpose. The median of all frames contains the speckles but not the planet, which never stays in one place. Subtract it, turn each frame back and add. This is **angular differential imaging**.

{{fig adi wide | Angular differential imaging, simulated. The planet swings round the star from frame to frame, the speckles do not. After subtraction and derotation only the planet (circled) is left.}}

**Change colour.** A speckle's distance from the star grows with $\lambda$. A planet's does not.

**Use the spectrum.** At high resolution, a planet's lines are its own, and shifted by its orbital speed of kilometres per second. A speckle carries the star's lines.

**Go to longer waves.** At 10 µm the Earth glows by itself, and the contrast improves to $10^{-7}$. But resolution is 15 times worse, so it needs an interferometer in space.

**Block the star outside the telescope.** A **starshade**, a petal-shaped screen 50 m wide, flying tens of thousands of km in front of a space telescope, would keep the starlight from ever entering. None has flown yet.

## Where we stand

From the ground, extreme adaptive optics on 8 m telescopes reaches about $10^{-6}$, enough for young giant planets that still glow at 1,000 K. The four planets of HR 8799 have been watched moving on their orbits for more than fifteen years. NASA's Roman telescope, launched in August 2026, carries the first coronagraph in space with active mirrors, meant to show that $10^{-8}$ or better is possible. A telescope of 6 to 8 m designed for $10^{-10}$, the Habitable Worlds Observatory, is being studied for the 2040s. The next chapter designs it.

::: cards
Q: How does angular differential imaging separate planets from speckles?
A: With the camera fixed to the telescope, the sky (and planet) rotates while speckles stay. Subtract the median, derotate and add.
Q: Why must an Earth-imaging telescope be stable to picometres?
A: A ripple of 2 pm makes a false planet at 10⁻¹⁰ contrast, as bright as an Earth.
:::

::: problems
P: The Sun would have magnitude 4.8 at 10 parsecs. How bright is an Earth there? How many photons per second does a 6 m telescope catch from it in the V band?
S: $C=1.2\times10^{-10}$ is 24.8 magnitudes, so $V = 29.6$. From {@eq:photons}: $8.8\times10^9\times10^{-11.84}\times28.3 = 0.36$ per second, before losses.
P: To see oxygen's band at 760 nm you need $R\approx70$ and about 100 photons per element. If the total efficiency is 10%, how long does it take?
S: The V band, of fractional width 0.16, holds $0.16\times70 = 11$ elements, so each gets $0.36\times0.1/11 = 0.0033$ photons per second. One hundred take 30,000 s, or 8.5 hours. With leftover starlight and dust as background, expect days.
P: Why does the listing fade the mask softly instead of using a hard disc?
S: A hard edge at the focus is a feature with many fine ripples, which spread leftover starlight over the *whole* second pupil and not just its rim. The stop could then not remove it. Multiply by `sep > mask` instead and the leftover light rises from $2\times10^{-10}$ to $8\times10^{-6}$.
:::
