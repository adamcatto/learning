---
id: diffraction
n: 4
part: Waves
title: Why size sets sharpness
lede: Light is a wave, so even a flawless telescope smears a star into a small disc. Its image is the Fourier transform of its aperture, squared.
---

So far we have promised that a perfect paraboloid focuses a star to a perfect point. That is false, and the reason is the most important idea in this booklet.

## Adding little arrows

Light is a wave. At any place its strength swings up and down some $5\times10^{14}$ times a second. To describe such a swing we need its size and its timing, called **phase**. An arrow does both: its length is the size, its direction is the phase.^[Such an arrow is called a phasor. Written as a number it is $a\e^{\i\phi}$, with length $a$ and angle $\phi$. If complex exponentials are new to you, read $\e^{\i\phi}$ as "the arrow of length 1 pointing at angle $\phi$". To multiply two of them, add their angles.] One full turn of the arrow is one wavelength of extra path.

When waves meet, their arrows add head to tail. The brightness is the **square of the length** of the total.

Now consider the focus of a perfect telescope. Every piece of the mirror contributes one small arrow. Straight ahead, all paths are equal, so all arrows point the same way and form one long line: maximum brightness. Move sideways by a small angle, and light from one edge of the mirror now travels further than light from the other. The arrows fan out, and the chain curls.

{{fig phasors wide | The chain of arrows from 24 strips of a mirror, as we look further off centre. Red is the total. When one edge lags the other by a full wavelength, the chain closes into a circle and the total is zero.}}

At angle $\theta$ the edge-to-edge path difference is $D\sin\theta\approx D\theta$. The chain first closes when this equals one wavelength:

$$\theta \approx \frac{\lambda}{D}.$$ {#eq:lamd}

That is the size of a star's image. No mention of glass quality, focal length or magnification. **A bigger mirror gives a smaller spot because its edges are further apart**, so a smaller tilt is enough to put them out of step.

## The image of a star

For a round mirror the strips have different lengths, and the exact calculation gives the **Airy pattern**: a bright core surrounded by faint rings.

{{fig airy wide | The image of a star in a perfect round telescope. Left: brightness on a logarithmic scale, so the rings show. Right: a cut through the middle. The first bright ring reaches only 1.7% of the peak.}}

Memorise three numbers. The core's full width at half its peak is $1.03\,\lambda/D$. The first dark ring has radius $1.22\,\lambda/D$. And 84% of the light falls inside it. For green light:

$$\theta \approx \frac{0.12''}{D/1\,\text{m}} \quad\text{at}\quad \lambda = 550\ \text{nm}.$$ {#eq:rule}

::: math The arrow sum is a Fourier transform
Label a point on the aperture by its position $\mathbf{x}$ and let $A(\mathbf x)$ be 1 where light gets through and 0 where it does not. In direction $\boldsymbol\theta$, light from $\mathbf x$ has extra path $\mathbf x\cdot\boldsymbol\theta$, so its arrow turns through $2\pi\,\mathbf x\cdot\boldsymbol\theta/\lambda$. The total is

$$E(\boldsymbol\theta) = \int A(\mathbf x)\,\e^{-2\pi \i\,\mathbf x\cdot\boldsymbol\theta/\lambda}\,\dd^2x, \qquad I(\boldsymbol\theta) = |E(\boldsymbol\theta)|^2.$$

This sum of "every part of the input, each turned by an angle proportional to position" has a name: the **Fourier transform**. For a disc it can be done exactly, and gives

$$I(\theta) = I_0\left[\frac{2J_1(u)}{u}\right]^2, \qquad u = \frac{\pi D\theta}{\lambda},$$

where $J_1$ is a Bessel function, a relative of the sine for round problems. Its first zero is at $u = 3.832$, which gives $\theta = 1.22\,\lambda/D$.
:::

The image of a point source is called the **point spread function**, or PSF. The computer finds it for any shape of aperture with one call to the fast Fourier transform:

{{code psf.py | The image of a star is an FFT}}

Those three numbers fall out of a dozen lines. More important, nothing in `psf` knows about circles, so give it something else.

{{widget aperture | Paint your own aperture and see the star it makes. Try a thin horizontal slit, two dots, or JWST with its struts. Drag to paint; the image is computed in your browser each time. | aperture-p | Six apertures (top) and the images of a star that they make (bottom, logarithmic scale). Every straight edge throws light out at right angles to itself. Two small holes make stripes, the seed of {@ch:arrays}.}}

Three patterns in {@fig:aperture} are worth taking away:

- **Narrow in the aperture means wide in the image.** A thin slit gives a wide smear across its thin direction.
- **Straight edges make spikes.** The four spikes on stars in Hubble pictures come from the four thin vanes that hold its second mirror. JWST's six come from its hexagonal outline.
- **Two holes make fringes**, the finer the further apart they are.

::: cards
Q: Why is the image of a star at least λ/D wide?
A: At angle λ/D off centre, light from opposite edges of the aperture differs by a full wavelength in path, so contributions cancel. Closer in they do not.
Q: For a perfect circular aperture: the width at half maximum, the radius of the first dark ring, and the light inside it?
A: 1.03 λ/D, 1.22 λ/D, 84%.
Q: What is the diffraction limit of a 1 m telescope in green light?
A: About 0.12 arcseconds. It scales as 1/D and as λ.
Q: How do you compute a telescope's point spread function from its aperture?
A: Fourier transform the aperture function (including phase errors) and take the squared magnitude.
Q: Why do bright stars in Hubble images have four spikes?
A: Straight edges diffract light perpendicular to themselves. The four vanes holding the secondary mirror make four spikes.
:::

## A test on a real star

The claim is strong: a real telescope, one that cost ten billion dollars, takes a picture of a star, and the picture is the squared Fourier transform of a drawing of its mirror. So check it.

{{fig jwst wide | Left: a drawing of JWST's mirror, Fourier-transformed at 2 µm and squared. Right: a real star photographed by JWST in July 2022, straight from the public archive. Same scale and stretch.}}

Eighteen hexagons went in, and the same spiked snowflake came out of the computer and of the telescope. Compared pixel by pixel on a logarithmic scale, the two have a correlation of 0.79.

## Two stars

When can you tell two stars from one? Lord Rayleigh proposed a simple convention: when the peak of one falls on the first dark ring of the other, $1.22\,\lambda/D$ apart.

{{widget resolve | Slide two equal stars together, and change the mirror's size. Watch the dip between the peaks vanish. | resolve-p | Two equal stars at four separations. The dip between them vanishes near 0.95 λ/D.}}

Rayleigh's limit is a convention, not a law. With enough photons you can measure that a blob is slightly too wide for one star, well below $\lambda/D$. How far below is a question about information, and {@ch:limits} gives the surprising answer.

::: key
A perfect telescope of diameter $D$ blurs each point into a disc about $\lambda/D$ radians wide. The image of a star is $|\FT(\text{aperture})|^2$.
:::

## Pictures as sums of ripples

The Fourier transform has a second meaning, which you will need for the rest of the booklet. **Any picture is a sum of ripples**: striped waves of brightness, each with a direction, a fineness, a strength and a shift.

{{fig ripples wide | M51 rebuilt from its ripples, coarse ones first. Bottom: the finest ripple used in each case. Coarse ripples give the layout; fine ones give the edges and stars.}}

The Fourier transform of a picture is the list of those ripples. Fineness is counted in cycles per radian and called **spatial frequency**. A picture and its list of ripples contain exactly the same information.

This makes blur simple. A telescope replaces every point of the sky with a copy of the PSF, an operation called **convolution**. Blurring a ripple cannot change its direction or fineness; it only lowers its contrast. So in the language of ripples a telescope just multiplies:

$$\FT(\text{image}) = \FT(\text{sky}) \times \FT(\text{PSF}).$$ {#eq:convolution}

The multiplier, $|\FT(\text{PSF})|$, is the **modulation transfer function**, or MTF. It says how much contrast survives at each fineness.

{{fig mtf wide | Left: the fraction of contrast that survives, for a clear mirror, one with a central hole, and one with a flawed surface. Right: a wheel of stripes seen through a clear telescope. Near the hub the stripes are too fine, and vanish into grey.}}

::: math Why there is a hard edge
The image field is $\FT(A)$ and the image is its squared size. Fourier transforms turn products into overlaps, so the transform of the PSF is the overlap of the aperture with a shifted copy of itself, its **autocorrelation**:

$$\text{MTF}(\mathbf f) \propto \int A(\mathbf x)\,A(\mathbf x+\lambda\mathbf f)\,\dd^2x .$$

Slide the copy by more than $D$ and there is no overlap. So ripples finer than $D/\lambda$ cycles per radian are not faint in the image, they are **absent**. No processing can restore them without outside knowledge.

It also has a physical reading. A pair of points on the mirror separated by $\mathbf b$ measures one ripple of the sky, of frequency $\mathbf b/\lambda$. The MTF counts how many such pairs the mirror has. A telescope is a machine full of point pairs, and you could measure ripples one pair at a time with two small telescopes. {@ch:arrays} does.
:::

::: cards
Q: What does blurring do to a single ripple (one spatial frequency)?
A: Only lowers its contrast (and may shift it); direction and fineness do not change.
Q: What is the finest ripple that a telescope of diameter D can transmit?
A: D/λ cycles per radian. Finer ones are absent from the image, not just faint.
:::

::: problems
P: What is the diffraction limit ($1.03\lambda/D$) of your eye in green light, with a 3 mm pupil? Compare with the 1′ the eye achieves.
S: $1.03\times550\times10^{-9}/0.003 = 1.9\times10^{-4}$ rad $= 39''$. The eye achieves 60″. Evolution has come within a factor of two of the limit set by physics.
P: JWST (6.5 m) works at 2 µm and Hubble (2.4 m) at 0.55 µm. Which is sharper?
S: $\lambda/D$ is $3.1\times10^{-7}$ rad (63 mas) for JWST and $2.3\times10^{-7}$ (47 mas) for Hubble. Hubble, slightly. JWST was made large to keep infrared pictures roughly as sharp as Hubble's visible ones.
P: Without computing, sketch the image of a star through an aperture that is a tall thin rectangle. Then check with `psf.py`.
S: Narrow in the aperture means wide in the image. A tall thin slit gives a spot that is short vertically and wide horizontally, crossed by dark bands at equal steps of $\lambda/\text{width}$ horizontally and $\lambda/\text{height}$ vertically. In code: `psf(((abs(x) < .1) & (abs(y) < .8)).astype(float))`.
P: A central obstruction lowers the MTF at coarse detail but slightly raises it near the limit. Explain with point pairs.
S: Blocking the centre removes pairs of points that are close together (coarse ripples) but no pairs that span the full diameter. After normalising by the total light, which has fallen, the widest pairs are a larger *share*.
:::
