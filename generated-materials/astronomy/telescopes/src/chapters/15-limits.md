---
id: limits
n: 15
part: The frontier
title: Limits, and how to design a telescope
lede: What is the best that any telescope can do? And if you had to build one, where would you start?
---

You now know what limits telescopes: photons, waves, air, detectors, stray light. This last chapter puts them together. First we ask what is possible in principle, then we design something.

{{fig landscape wide | Telescopes placed by what they collect and how sharply they see. Upper right is better. Interferometers lie high for their size. Colours show the kind of light. Areas and resolutions are round numbers.}}

## The Rayleigh limit is not a limit

In {@ch:diffraction} two stars closer than $1.22\,\lambda/D$ merged into one blob. But the blob is still slightly too wide, and with enough photons you could measure that. So what is the true limit?

The right tool is **Fisher information**. If each photon lands at $x$ with probability $p(x;s)$, which depends on the unknown separation $s$, then a single photon tells you

$$\mathcal I(s) = \int \frac{1}{p}\left(\frac{\partial p}{\partial s}\right)^2\dd x, \qquad \sigma_s \ge \frac{1}{\sqrt{N\,\mathcal I(s)}}.$$ {#eq:fisher}

No method of analysis can beat that bound.^[We met it before as the floor on a velocity in {@ch:spectra}, and {@eq:centroid} is the same bound for a position.] For two equal stars seen by a camera, $\mathcal I(s)$ falls to **zero** as $s\to0$. When they are close, a small change in separation hardly changes the blob. This was known as Rayleigh's curse, and for a century it was taken as final.

But it is a statement about cameras. A camera records where photons land, and so throws away their phase. In 2016 Mankei Tsang, Ranjith Nair and Xiao-Ming Lu calculated the most that *any* measurement allowed by quantum mechanics could extract. The answer is constant. It does not fall at all.

{{fig fisher wide | Left: information per photon about the separation of two equal stars. A camera (blue) goes blind below the Rayleigh limit. Quantum mechanics (red) sets no such limit. Right: simulated measurements with 2,000 photons.}}

::: math How to measure it
Sort light by *shape* instead of place. A single star on the axis makes a field shaped like the PSF, call it mode 0. Mode 1 is the same bell multiplied by $x$: positive on one side, negative on the other. By symmetry a star exactly on the axis sends **nothing** into mode 1. A star shifted by $s/2$ sends a fraction $(s/4\sigma)^2$ of its light there.

So look at mode 1 with a photon counter. If there is only one star it stays dark. Each click is evidence for two. Counting clicks gives $s$, with constant precision however small $s$ is, because you are measuring a small thing against zero and not against a bright blob.

And that is a coronagraph. Block what looks like a star on the axis and examine what is left.
:::

{{code rayleigh_curse.py | Beating the Rayleigh limit}}

At a separation of 0.5σ, a sixth of Rayleigh's, the camera errs by 0.18 and the mode sorter by 0.046. It would take the camera about 15 times more photons to match it. Laboratory versions work. Telescopes are starting to try, and the difficulty is the usual one: the atmosphere spoils the modes.

The lesson goes beyond two stars. **Ask what the photons know, then ask whether your instrument is listening.**

::: cards
Q: What is Rayleigh's curse?
A: For a camera, the information per photon about the separation of two stars falls to zero as they get closer than the diffraction limit.
Q: Is Rayleigh's curse fundamental?
A: No. The quantum limit is constant with separation. Sorting light by spatial mode, instead of recording positions, can approach it.
Q: What does Fisher information tell an instrument designer?
A: The best precision that any analysis could reach with a given measurement, before taking any data.
:::

## Design one yourself

Let us design a telescope to answer one question: *is there oxygen in the air of an Earth-like planet around a Sun-like star?* Start from the question, and let each chapter fix one number.

| Step | Reasoning | Result |
|---|---|---|
| Wavelength | Oxygen has a strong band at 760 nm | $\lambda = 0.76$ µm |
| Angle | 1 AU at 10 parsecs | 0.1″ |
| Aperture | Coronagraphs work beyond about $3\lambda/D$, so $D > 3\lambda/\theta$ | $D > 4.7$ m; choose 6 m to reach more stars |
| Site | Contrast $10^{-10}$ cannot be reached through moving air | space |
| Mirror | Too wide for a rocket in one piece | folded segments |
| Optical error | One ripple of 2 pm makes a false Earth ({@ch:planets}) | picometre stability |
| Pointing | A small fraction of $\lambda/D = 26$ mas | under 1 mas |
| Spectrograph | The band is about 1% wide | $R\approx70$–140 |
| Photons | 0.003 per second per element | days per planet |
| Detector | Each count must beat the noise | photon counting, almost no dark current |
| Sample | If a tenth of stars have such a planet, expect 25 from 250 | five to ten years |

That is, give or take, the Habitable Worlds Observatory. Each row follows from one formula in this booklet. Real design begins when the rows start to fight each other: segments cost stability, a longer wavelength costs resolution, more stars cost time per star.

### Error budgets

The rows are managed with a table. State the total error allowed, and divide it among causes, as squares. For a ground-based 8 m telescope in the near infrared, aiming at a Strehl ratio of 0.6 at 1.65 µm, {@eq:strehl} allows 188 nm:

| Cause | Allowed (nm rms) |
|---|---|
| Actuator spacing | 110 |
| Loop delay | 90 |
| Sensor noise | 80 |
| Polishing and alignment | 60 |
| Vibration | 50 |
| Differences between sensor and camera | 40 |
| **Root of the sum of squares** | **185** |

It has two uses. It turns one impossible demand into six difficult ones, which can be given to six teams. And it shows where money is wasted. Halving the smallest term gains 3 nm. Halving the largest gains 26.

### What it costs

Collected over history, the cost of telescopes has grown roughly as $D^{2.5}$. At fixed technology a 39 m telescope would cost 50 times an 8 m one. The ELT costs about €1.5 billion, perhaps ten times an 8 m. Every leap in size has come from an idea that broke the curve: silvered glass, honeycombs, thin mirrors, segments, computers in place of stiffness.

## What comes next

- **Rubin** began its ten-year survey in June 2026: the whole southern sky every few nights.
- **Roman** launched in August 2026 and is starting work: Hubble's sharpness over a field a hundred times wider.
- **ELT**: a 39 m mirror in Chile's Atacama desert. First light is planned for 2029, science from the end of 2030.
- **SKA**: two radio arrays, in South Africa and Australia, being built and joined up in stages.
- **LISA**: three spacecraft 2.5 million km apart, to hear gravitational waves from merging giant black holes in the late 2030s.
- **Habitable Worlds Observatory**: the design above, under study.

The history of the subject gives one strong prediction. Galileo did not look for moons round Jupiter, nor Penzias and Wilson for the Big Bang. Every time we have opened a new corner of {@fig:landscape}, the most important discovery was not in the proposal.

## Now go and look

- **With your eyes.** Join an astronomy club. A 20 cm telescope shows Saturn's rings, a hundred galaxies and the crescent of Venus, and no picture prepares you for Saturn.
- **With archives.** Most professional data become public. JWST and Hubble images are at the MAST archive, Chandra, ESO, ALMA and the EHT have their own. The star in {@fig:jwst}, the galaxy in {@fig:m51bands} and the black hole in {@fig:ehtimage} were made from them.
- **With code.** Change the listings. Give `psf.py` your own telescope. Add a wind to `turbulence.py`. Break `eht_image.py` and find out what it takes.

At the start we said that a telescope catches light and separates directions. You can now say it properly. It samples a wave from the sky, imperfectly and noisily, and everything after that is inference.

::: cards
Q: How do errors combine in an error budget, and what follows?
A: As the root of the sum of squares, so effort belongs on the largest terms; shrinking small ones gains almost nothing.
Q: Roughly how does the cost of a telescope scale with diameter?
A: Historically about as D^2.5 at fixed technology. New ideas have repeatedly broken the curve.
Q: What is the first step in designing a telescope?
A: The scientific question. It fixes wavelength, angle, contrast and photon count, which fix the rest.
:::

::: problems
P: Design a telescope to see a Jupiter-like planet ($10^{-9}$, 5.2 AU) around a star at 10 parsecs, at 600 nm. What is the smallest aperture, and what surface stability does it need?
S: The angle is 0.52″ $= 2.5\times10^{-6}$ rad. $D > 3\lambda/\theta = 0.71$ m. A ripple of brightness $10^{-9}$ has $a = 2\sqrt{10^{-9}} = 6.3\times10^{-5}$ rad, or 6 pm of wavefront. A small telescope is enough in size. Stability is the whole problem.
P: In the budget above, a new sensor halves the noise term, or for the same money, a faster computer cuts the delay term by a third. Which is better?
S: Sensor: noise falls from 80 to 40, removing $6400-1600 = 4800$ nm². Computer: $90\to60$ removes $8100-3600 = 4500$ nm². The sensor, narrowly.
P: Design your own. Choose a question that interests you, and fill in the table: wavelength, angle, aperture, site, optics, photons, detector, time. Which row nearly kills it?
S: There is no model answer. If a row nearly kills it, look for the trick: go to another wavelength, use many small telescopes, let the target move, count photons one by one, or change the question. Nearly every instrument in this booklet began that way.
:::
