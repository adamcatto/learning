---
id: arrays
n: 12
part: The frontier
title: Telescopes made of pieces
lede: You do not need the whole mirror. Two small telescopes measure one ripple of the sky exactly as a giant would, and with enough pairs you can build a telescope the size of the Earth.
---

To see 0.1″ in radio waves of 6 cm, {@eq:lamd} asks for a dish 120 km wide. Nobody will build it. But {@ch:diffraction} left a clue. A telescope measures ripples of the sky, and each ripple is measured by *pairs of points* on the mirror. The rest of the mirror is not needed for that ripple.

So keep two pieces, and throw the mirror away.

## Two telescopes, one ripple

{{fig fringes wide | Left: light from a star reaches one telescope later than the other, by a path B sin θ. Right: as the star drifts, the combined signal rises and falls. A larger source blurs its own fringes away.}}

A wave from direction $\theta$ travels an extra $B\sin\theta$ to reach the second telescope. When that is a whole number of wavelengths, the two signals add; half a wave more, and they cancel. So the pair responds to the sky in stripes, spaced

$$\Delta\theta = \lambda/B.$$ {#eq:fringe}

Now view a source with some width. Different parts lie on different stripes. If the source is much narrower than a stripe, it brightens and dims as one, and the **fringes** are strong. If it covers a whole stripe, its parts cancel, and the fringes vanish. The strength of the fringes, between 0 and 1, is called the **visibility**. By separating the telescopes until the fringes vanish, you measure the size of the source.

Albert Michelson and Francis Pease did it in 1920, with mirrors on a 6 m beam across the top of the 2.5 m Hooker telescope. Betelgeuse's fringes vanished at 3 m. It was the first measured size of a star other than the Sun: 0.047″.

::: math The visibility is a Fourier transform
Take a small patch of sky with brightness $I(\mathbf s)$, where $\mathbf s = (l,m)$ is a small angle from the centre. A patch at $\mathbf s$ reaches the two telescopes with a phase difference $2\pi\,\mathbf b\cdot\mathbf s/\lambda$. Multiply the two recorded voltages and average over time. Waves from different patches have random relative phase, so their cross terms average to zero, and only the sum of single patches is left:

$$V(u,v) = \iint I(l,m)\,\e^{-2\pi\i(ul+vm)}\,\dd l\,\dd m, \qquad (u,v) = \mathbf b/\lambda .$$

This is the **van Cittert–Zernike theorem**. Each pair of telescopes, at each moment, measures *one number of the Fourier transform of the sky*, at a point given by the separation of the pair in wavelengths. Both its size and its phase are meaningful.
:::

::: key
An interferometer does not take a picture. It samples the picture's list of ripples. Long baselines measure fine ripples, and short ones measure coarse ones.
:::

Different shapes leave different signatures, and with practice you can read them.

{{fig signatures wide | Fringe strength against baseline for four sources. A disc has a first zero at 1.22. Two stars go all the way back up. A ring has high side bumps. A soft blob fades and never returns. Remember the ring: you will meet it in the next chapter.}}

::: cards
Q: What single quantity does one pair of telescopes measure at one moment?
A: One complex value (size and phase) of the Fourier transform of the sky's brightness, at (u,v) = baseline/λ.
Q: What does it mean if fringes vanish as the baseline grows?
A: The source is resolved: it is about as wide as the fringe spacing λ/B.
:::

## Many telescopes, and a turning Earth

With $N$ telescopes there are $N(N-1)/2$ pairs. The 27 dishes of the Very Large Array make 351 pairs, so 351 ripples, at every instant. And the Earth turns. Seen from the source, the array rotates and stretches, and each pair sweeps out an arc in the $(u,v)$ plane. Martin Ryle called it Earth-rotation synthesis, and it won him a Nobel Prize.

{{widget array | Place your own telescopes. Drag the dots on the left. Watch how gaps in the ripples (middle) turn into artefacts in the image (right), and let the Earth turn to fill them. | array-p | A simulated Very Large Array observing a radio galaxy. Top: a snapshot. Bottom: eight hours, as the Earth turns. The beam is what a single point source would look like.}}

If you fill the missing ripples with zeros and transform back, you get the **dirty image**: the sky convolved with the **dirty beam**, the transform of your sampling pattern.

## Filling the gaps

The gaps cannot be filled by the data. The sky could hold any ripple there, and you would never know. To choose among all the skies that fit, you must add an assumption. The first and most famous choice assumes that the sky is mostly empty, with a few points of light:

::: algo CLEAN (Jan Högbom, 1974)
1. Find the brightest pixel of the dirty image.
2. Subtract 10% of its brightness, in the shape of the dirty beam, centred there. Note the position and the amount.
3. Repeat until only noise is left.
4. Draw every noted point as a neat, smooth spot of the natural width, and add what remains.
:::

{{code clean.py | An interferometer, from antennas to a clean image}}

It is greedy, simple and hard to beat. Under other names (matching pursuit, sparse recovery), it became a branch of mathematics decades later. Its rival is to write down the assumption openly, as smoothness or non-negativity, and solve one large optimisation. The next chapter does so.

::: cards
Q: How does the Earth's rotation help an interferometer?
A: It turns and foreshortens each baseline as seen from the source, so each pair sweeps an arc of (u,v) points.
Q: What are the dirty image and the dirty beam?
A: The dirty image is the inverse transform of the measured samples with zeros in the gaps. It equals the sky convolved with the dirty beam, the transform of the sampling pattern.
Q: What does CLEAN assume, and what does it do?
A: That the sky is a collection of points. It repeatedly finds the peak and subtracts a scaled beam there.
Q: Why does an interferometer miss smooth, extended emission?
A: That is made of coarse ripples, which only short baselines measure.
:::

## Beating the atmosphere with triangles

Air and electronics add an unknown delay above each telescope. In radio at long wavelengths you can calibrate it on a nearby bright source. At millimetre or visible wavelengths it changes in seconds or less, and the phase of every fringe is scrambled. Is it lost?

Not all of it. The errors belong to the *telescopes*, the phases to the *pairs*. The measured phase between telescopes $i$ and $j$ is $\phi_{ij} + e_i - e_j$. Add up the phases round a triangle:

$$\begin{aligned}&(\phi_{12} + e_1 - e_2) + (\phi_{23} + e_2 - e_3) + (\phi_{31} + e_3 - e_1)\\ &\qquad = \phi_{12}+\phi_{23}+\phi_{31}.\end{aligned}$$ {#eq:closure}

Every error appears twice, with opposite signs. The sum, called the **closure phase**, belongs to the sky alone.

{{fig closure wide | Left: three telescopes with unknown errors e. Right: the phase on each side of the triangle wanders at random, and the sum does not move.}}

Roger Jennison found this in 1958. With $N$ telescopes, a fraction $(N-2)/N$ of the phase information survives: a third with three, 93% with 27.

## Light is harder

Radio waves can be recorded, stored on disks with the time from an atomic clock, and combined later. So radio telescopes on different continents can work together, in **very long baseline interferometry**. Visible light swings a million times faster than electronics can follow. The beams themselves must be brought together, with path lengths equal to a fraction of a micrometre, along tunnels, while mirrors on rails make up for the Earth's rotation.

Even so, the four 8 m telescopes of the VLT are combined this way. The GRAVITY instrument there followed a star around the black hole at the centre of our galaxy, with positions good to some tens of microarcseconds, and saw its orbit turn as Einstein's theory predicts.

An array has the *sharpness* of its longest baseline, but only the *light* of its actual mirrors. It is a sparse giant, and it cannot see faint, smooth, extended things at all, because it has no short baselines to measure coarse ripples. Every array is a choice of what not to see.

::: cards
Q: Why is closure phase immune to the atmosphere?
A: Errors belong to individual telescopes; round a triangle each appears once with + and once with −, and cancels.
:::

::: problems
P: What baseline makes the fringes of a Sun-like star at 10 parsecs vanish, at 1.6 µm? (Its angular diameter is 0.93 mas.)
S: $B = 1.22\,\lambda/\theta = 1.22\times1.6\times10^{-6}/(4.5\times10^{-9}) = 433$ m. No optical array is this long yet. CHARA reaches 331 m. But sizes can be found from the partial drop in fringe strength, without reaching the zero.
P: How many independent closure phases do 8 telescopes give, and how many baselines?
S: Baselines: $8\times7/2 = 28$. There are 8 unknown errors, but one common shift changes nothing, so 7 combinations of phase are lost, and $28 - 7 = 21 = (N-1)(N-2)/2$ remain.
P: In `clean.py`, replace the uniform weighting by natural weighting, using the counts themselves instead of `S > 0`. What happens to the beam?
S: Cells sampled often are mostly short baselines, so the beam becomes wider with a broad skirt, while the noise falls. Every array observer must choose between sharpness and sensitivity.
:::
