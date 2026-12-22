---
id: noise
n: 9
part: Measuring
title: Signal, noise and exposure time
lede: One formula tells you what any telescope can detect and how long it will take. It is the most used formula in observational astronomy.
---

Toss 100 coins and you expect 50 heads, but would not be surprised by 45 or 55. Count photons and the same happens. If a star should give you $N$ photons, repeated exposures scatter by $\sqrt N$. This is **photon noise**, and it belongs to light, not to your equipment.

So the useful measure of any observation is not how much light you caught but how far the signal stands above the scatter: the **signal-to-noise ratio**, S/N. If photon noise is all there is,

$$\text{S/N} = \frac{N}{\sqrt N} = \sqrt N .$$ {#eq:sqrtn}

Ten times better needs a hundred times the light. Almost everything in telescope design is an attempt to escape that square root.

{{widget etc | An exposure-time calculator with a picture. Find a star that you can only just see, then add aperture, darken the sky or sharpen the seeing. Sharper seeing is worth more than you expect. | etc-p | The same star at increasing signal-to-noise. At 2 you would swear nothing is there; at 5 you would bet on it; at 30 you could measure its brightness to 3%.}}

By custom, S/N = 5 counts as a detection. A chance fluctuation that large happens once in 3.5 million tries. That sounds strict until you recall that an image has millions of places to look.

## The CCD equation

A faint star sits on a bright sky. We measure light within a small circle, then subtract the sky, but the *noise* of the sky stays. Add every source of random error, as squares:

$$\text{S/N} = \frac{S\,t}{\sqrt{\,S\,t + n_{\text{pix}}\left(B\,t + d\,t + r^2\right)}}$$ {#eq:ccd}

with $S$ the electrons per second from the star, $B$ from the sky per pixel, $d$ the dark current, $r$ the read noise, and $n_{\text{pix}}$ the number of pixels under the star.^[The square of photon noise is the photon count itself, which is why $St$ and $Bt$ appear without squares.]

{{code snr.py | An exposure-time calculator}}

Read the output with care. A 20 cm telescope in a garden reaches magnitude 21, about as faint as the great Palomar photographic survey of the 1950s did with a mirror six times wider. The last line shows the square root: each fourfold increase in time buys a factor of 2.

{{fig regimes wide | Left: S/N against time. For a faint star it first rises in proportion to t, while read noise dominates, then bends to √t. Right: the faintest star reached in an hour. If a telescope's images sharpen as it grows (red), it gains far more.}}

## Three regimes

{@eq:ccd} has three simple limits. Knowing which you are in tells you how to spend money.

| Regime | Dominant noise | Time to reach a given S/N |
|---|---|---|
| Bright star | its own photons | $t \propto 1/D^2$ |
| Faint star, blurred by air | sky | $t \propto \text{(seeing)}^2/D^2$ |
| Faint star, diffraction-limited | sky | $t \propto 1/D^4$ |

::: math Where the fourth power comes from
Against a bright sky, $\text{S/N}\approx S\sqrt t/\sqrt{n_{\text{pix}}B}$, where $S\propto D^2$. The sky light under the star is $n_{\text{pix}}B \propto D^2\,w^2$, for a star image of width $w$. So

$$\text{S/N} \propto \frac{D^2\sqrt t}{D\,w} = \frac{D\sqrt t}{w}\qquad\Rightarrow\qquad t\propto\frac{w^2}{D^2}.$$

With seeing, $w$ is fixed and $t\propto D^{-2}$. At the diffraction limit $w\propto 1/D$ and $t\propto D^{-4}$. A larger mirror collects more star *and* admits less sky.
:::

From 8 m to 39 m the gain in time is a factor of 24 with blurred images and 560 with sharp ones. A night becomes a minute. The table also explains Hubble. With a 2.4 m mirror it outdid 10 m telescopes on the ground for faint points, because its images are ten times sharper and its sky is darker.

Halving the seeing is worth the same as doubling the mirror. It is a great deal cheaper, and it is why site testing takes years.

::: cards
Q: If photon noise dominates, how does S/N depend on the number of photons N?
A: S/N = √N.
Q: Write the CCD equation in words.
A: Signal divided by the root of the sum of variances: star photons, plus per pixel the sky photons, dark electrons and read noise squared.
Q: How does exposure time scale with diameter for faint stars, in the seeing limit and at the diffraction limit?
A: As D⁻² with fixed seeing, and D⁻⁴ at the diffraction limit.
Q: An observation reaches S/N 5 in one hour. How long for S/N 20?
A: 16 hours, if photon or sky noise dominates.
:::

## Best use of the pixels

How large a circle should you draw? A small one loses starlight, a large one collects sky. For a round bell-shaped star, the best radius is 0.67 times the full width at half maximum, as in the listing.

Better still, do not draw a circle. Weight each pixel by how much star you expect in it, given the noise there. If the PSF is $P_i$ and the variance of pixel $i$ is $V_i$,

$$\hat S = \frac{\sum_i P_i\,x_i/V_i}{\sum_i P_i^2/V_i}.$$ {#eq:optimal}

This **matched filter** is the best possible linear estimate, and it comes from least squares in one line. It returns in spectroscopy, in the search for planets and in the detection of gravitational waves.

## Position is cheaper than sharpness

A blurred star is wide, but its *centre* can be found far better than its width. Each photon lands with a scatter of about $w/2.355$ from the true centre, so the average of $N$ photons is off by

$$\sigma_{\text{pos}} \approx \frac{w}{2.355\,\sqrt N}\approx\frac{w}{2.355\times\text{S/N}} .$$ {#eq:centroid}

With 10,000 photons, a 1″ blur is located to 4 milliarcseconds. The Gaia satellite pushed this to about 20 microarcseconds for its brighter stars. It measured distances to more than a billion of them by watching them shift as the Earth goes round the Sun.

## How fast can you survey the sky?

Some questions need not one deep picture but the whole sky. Then what counts is how much sky you can cover to a given depth per hour. That goes as area times field of view, the **étendue** of {@ch:rays}, $A\,\Omega$.

{{fig etendue wide | The étendue of some imagers, in square metres times square degrees. Blue is on the ground, red is in space. Space telescopes win by sharpness and dark sky, not by étendue.}}

The Rubin Observatory began its ten-year survey in June 2026. It photographs the southern sky every few nights, and every point of it about 800 times. Each pass finds what has changed. The sum of all passes goes some 28 times fainter in flux than one.^[Because $\sqrt{800}\approx28$. That is 3.6 magnitudes.]

{{fig stack wide | Adding frames of a faint simulated M51. The noise falls as the square root of the number, so each panel costs ten times more than the one before.}}

::: key
Before asking for telescope time, work out which noise dominates. Then you know whether to ask for a bigger mirror, a better site, a darker night, a quieter detector or just more hours.
:::

::: cards
Q: How well can you locate the centre of a star image of width w with signal-to-noise ratio q?
A: About w / (2.355 q).
Q: What does étendue measure for a survey telescope?
A: Collecting area times field of view: how much sky it can cover to a given depth per unit of time.
:::

::: problems
P: The sky is 21.8 mag per square arcsecond. Within a circle of radius 0.47″ (for 0.7″ seeing), how much brighter is the sky than a star of magnitude 27?
S: The circle's area is 0.69 arcsec², so it holds a sky of magnitude $21.8 - 2.5\log_{10}0.69 = 22.2$. The difference of 4.8 magnitudes is a factor of 83. The largest telescopes routinely measure stars that add 1% to the light already there.
P: A planet crossing its star dims it by 0.01%. How many photons are needed to see that at S/N 5? How long does that take on a 1 m space telescope for a star of magnitude 10, at 50% efficiency?
S: You need $\sqrt N\times10^{-4} = 5$, so $N = 2.5\times10^9$. The star gives $8.8\times10^9\times10^{-4}\times0.785\times0.5 = 3.5\times10^5$ per second in the V band. That is 7,200 s, or two hours. This is why Kepler (0.95 m) could find planets the size of Earth, using a much wider band.
P: Derive {@eq:optimal} by minimising $\chi^2 = \sum_i (x_i - S P_i)^2/V_i$.
S: Set the derivative to zero: $-2\sum_i P_i(x_i - SP_i)/V_i = 0$. Solve for $S$.
P: Doubling the exposure costs time $t$. Doubling the mirror's diameter costs perhaps 6 times the money ({@ch:limits}). When is each better?
S: For one target, exposure is cheap. For a telescope busy for 30 years, a doubled mirror does 4 to 16 times as much science for 6 times the capital, and does things that no exposure can, such as resolving detail and catching brief events.
:::
