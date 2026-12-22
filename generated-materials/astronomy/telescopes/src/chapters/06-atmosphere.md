---
id: air
n: 6
part: Waves
title: Looking through moving air
lede: The atmosphere turns every large telescope on the ground into a 10 cm one. To beat it you must first know it well.
---

Look along a hot road in summer and the distance shimmers. Warm air is thinner than cool air and bends light a little less. Now look up through ten kilometres of the same thing. Stars twinkle because pockets of warm and cool air drift across your line of sight and focus and defocus the light.

A flat crest from a star keeps its shape for thousands of years, then in the last 30 microseconds it is crumpled.

## The size of a crumple

How badly? The key number is the **Fried parameter** $r_0$: the width of a patch over which the wavefront is still almost flat, about 1 radian rms. At a good site in green light, $r_0 \approx 10$–20 cm.

Everything follows from comparing $D$ with $r_0$:

- **$D < r_0$.** The telescope sees a flat patch that merely tilts. The star is sharp and jitters about.
- **$D \gg r_0$.** The aperture holds $(D/r_0)^2$ patches, all out of step. Each instant shows a cloud of bright **speckles**, each as fine as the telescope's true limit. In a long exposure they average to a round blur of width

$$\text{seeing} \approx 0.98\,\frac{\lambda}{r_0}.$$ {#eq:seeing}

With $r_0 = 10$ cm at 500 nm that is 1.0″, whatever the size of the mirror.

{{widget seeing | A star seen through air that blows past. Raise D and the single sharp spot shatters into speckles, while the long exposure stops improving at λ/r₀. | seeing-p | The same air above four telescopes, with r₀ = 10 cm. Top: the wavefront across each aperture. Middle: a 10 ms exposure, 3″ wide. Bottom: an average of many. Speckles get finer with D. The blur does not.}}

Newton understood it in 1704: telescopes "cannot be so formed as to take away that confusion of the Rays which arises from the Tremors of the Atmosphere", and the only remedy was "a most serene and quiet Air, such as may perhaps be found on the tops of the highest Mountains". Observatories have been moving uphill ever since.

::: cards
Q: What does the Fried parameter r₀ mean, and what is its typical value in green light?
A: The width of a patch over which the wavefront is flat to about 1 radian rms. About 10–20 cm at a good site.
Q: What is the seeing-limited image width?
A: About 0.98 λ/r₀, independent of telescope diameter when D is much larger than r₀.
Q: What is a speckle?
A: One of many bright grains in a short exposure through turbulence. Each is about λ/D across, the telescope's true diffraction limit.
:::

## The mathematics of tremors

Wind stirs the air in large swirls. Large swirls break into smaller ones, and those into smaller still, until friction turns them to heat at a few millimetres. In 1941 Andrey Kolmogorov saw that between the largest and smallest scales nothing sets a preferred size, so the statistics must follow a power law, and units alone fix the power.

::: math From swirls to seeing
Let energy flow down the cascade at a rate $\varepsilon$ per kilogram (units m²/s³). The typical speed difference $\delta v$ across a distance $\ell$ can depend only on $\varepsilon$ and $\ell$. The only combination with units of speed is $(\varepsilon\ell)^{1/3}$. So $\delta v^2 \propto \ell^{2/3}$. Temperature differences are carried along by the swirls and follow the same law, and so does the refractive index:

$$\langle [n(\mathbf x) - n(\mathbf x+\boldsymbol\ell)]^2\rangle = C_n^2\,\ell^{2/3}.$$

Light crossing a layer of thickness $\gg\ell$ adds up many independent swirls, which contributes one more power of $\ell$. The mean squared phase difference between two points a distance $\ell$ apart, called the **structure function**, becomes

$$\mathcal D_\phi(\ell) = 6.88\left(\frac{\ell}{r_0}\right)^{5/3}, \qquad r_0 = \left[0.423\,k^2\sec z\int C_n^2(h)\,\dd h\right]^{-3/5}$$

with $k = 2\pi/\lambda$ and $z$ the angle from the zenith. The odd constant 6.88 is chosen so that $r_0$ is the telescope diameter beyond which you gain little resolution.

Since $k^2\to\lambda^{-2}$, raising to $-3/5$ gives

$$r_0 \propto \lambda^{6/5}, \qquad \text{seeing} \propto \lambda/r_0 \propto \lambda^{-1/5}.$$

A patch is 10 cm in green light, 60 cm at 2.2 µm and 4 m at 10 µm. Infrared astronomers live under a much kinder sky.
:::

To simulate air, reverse the logic. A power law in $\ell$ is a power law in ripples, with power $0.0229\,r_0^{-5/3}k^{-11/3}$ at $k$ cycles per metre. So draw random ripples with those strengths and add them up, with one FFT.

{{code turbulence.py | Simulated air, and a star seen through it}}

The simulation agrees with the theory at both ends.^[The simulated seeing falls between the two predictions because its largest swirls are about 8 m wide. In real air the largest are around 20 to 30 m, so large telescopes do see slightly better than {@eq:seeing} says.] A 2 m telescope that should deliver 65 milliarcseconds delivers 810.

{{fig limits6 wide | Left: image width against telescope size through typical air (solid) and in space (dashed). Right: where the turbulence is, in a standard model of a good site. Most is in the lowest kilometre, with a second layer near the jet stream.}}

## Two more numbers

The air is not frozen. The wind carries its pattern across the telescope at speed $v\approx10$ m/s, so a patch survives for the **coherence time**

$$\tau_0 \approx 0.31\,\frac{r_0}{v} \approx 3\ \text{ms}.$$ {#eq:tau0}

And the turbulence is high up. Two stars separated by a small angle shine through different patches of it. The angle over which their wavefronts still agree is the **isoplanatic angle**, with $\bar h$ a typical height of 5 km:

$$\theta_0 \approx 0.31\,\frac{r_0}{\bar h} \approx 1.3''.$$ {#eq:theta0}

Size, time and angle: $r_0$, $\tau_0$ and $\theta_0$. Every method of beating the atmosphere is a negotiation with these three, and all three grow as $\lambda^{6/5}$.

::: cards
Q: How does r₀ depend on wavelength, and what follows for infrared observing?
A: r₀ ∝ λ^(6/5). Patches are larger, change more slowly and span wider angles, so infrared is much easier to correct.
Q: Name the three numbers that characterise turbulence for imaging, and typical green-light values.
A: Patch size r₀ ≈ 10 cm, coherence time τ₀ ≈ 3 ms, isoplanatic angle θ₀ ≈ 1–2 arcseconds.
:::

## Getting lucky

One method needs only a fast camera. Expose for 10 ms, less than it takes the air to change much. By pure chance, the wavefront is sometimes nearly flat. Keep those frames, shift them so the brightest speckles line up, and add.

{{fig lucky wide | Lucky imaging, simulated for a telescope six patches wide. Left: the sharpness of 1,500 frames. Right: the average of all; all after recentring; and the best 1% after recentring.}}

David Fried worked out the odds in 1978: a sharp frame turns up with probability about $5.6\,\e^{-0.156\,(D/r_0)^2}$. At $D/r_0 = 7$ that is one in 400. At $D/r_0 = 30$ it is one in $10^{60}$. So amateurs use it on Jupiter with spectacular results, and nobody uses it on an 8 m telescope.

## The air also dims, colours and glows

Air does more than blur.

- **It blocks.** Most wavelengths never reach the ground. That is why X-ray, ultraviolet and most infrared telescopes are in space.

{{fig windows wide | Which light reaches the ground (blue). Bars show where some telescopes work. We can see the stars because eyes evolved to use the visible window.}}

- **It dims.** The path through the air relative to straight up is the **airmass** $X\approx\sec z$. In magnitudes the loss is $kX$, with $k\approx0.12$ in the green at a good site.
- **It spreads colours.** Air bends blue light more than red, so a star low in the sky becomes a small vertical spectrum. Spectrographs and large telescopes carry correcting prisms.
- **It glows.** Even at a perfect site, the moonless sky shines at about magnitude 21.8 per square arcsecond in the green, from excited atoms 90 km up and sunlight on interplanetary dust. {@ch:noise} shows how much this costs.

{{fig airmass wide | Left: the fraction of light that arrives, against height above the horizon. Right: how far a star's image shifts with colour. At 30° altitude, blue and red images are separated by more than the seeing.}}

A great site is therefore high (less air and less water vapour), dry, dark, and in smooth airflow, such as an isolated peak near a cold ocean. Mauna Kea, the Chilean Andes and La Palma all qualify.

::: cards
Q: Why does lucky imaging fail for an 8 m telescope?
A: The chance of a flat wavefront falls as exp(−0.156 (D/r₀)²), which is hopeless when D/r₀ is large.
:::

::: problems
P: The seeing is 0.8″ at 500 nm. What are $r_0$ at 500 nm and at 2.2 µm, and what is the seeing at 2.2 µm?
S: $r_0 = 0.98\times500\times10^{-9}\times206{,}265/0.8 = 0.126$ m. At 2.2 µm multiply by $4.4^{1.2} = 5.92$: 0.75 m. The seeing becomes $0.8\times4.4^{-0.2} = 0.59''$.
P: How many independent patches cover an 8 m mirror in the first case, and how many seconds pass before they are all replaced, if the wind blows at 10 m/s?
S: $(8/0.126)^2 \approx 4{,}000$ patches. The wind crosses the mirror in 0.8 s. But the image changes completely once the pattern has moved by about one patch, 0.0126 s, and correcting it well needs updates about every 4 ms.
P: Why do stars twinkle, but planets hardly at all?
S: Twinkling is the focusing of light by swirls about as wide as $\sqrt{\lambda h}\approx7$ cm, which is larger than your pupil. A planet's disc, tens of arcseconds wide, covers many isoplanatic angles. Each point on it twinkles by itself, and the sum is steady.
:::
