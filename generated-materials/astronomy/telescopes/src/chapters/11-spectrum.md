---
id: spectrum
n: 11
part: The frontier
title: The other telescopes
lede: Visible light spans less than a factor of two in wavelength. The sky shines over a factor of 10¹⁵ or more, and each stretch needs a different idea of what a telescope is.
---

{{fig m51bands wide | The galaxy M51 in six kinds of light, from public archives. X-rays show black holes and gas at millions of degrees; ultraviolet shows stars born in the last hundred million years; infrared at 3.4 µm shows the old stars that hold most of the mass; at 12 µm, warm dust and large molecules.}}

None of the pictures in {@fig:m51bands} is the true one. Two principles from earlier chapters carry over to every wavelength: images are $\lambda/D$ wide, and surfaces must be accurate to $\lambda/14$ or so. The rest changes, because photon energy changes, and with it the way light meets matter.

| Band | Wavelength | Photon energy | Sees | Trick |
|---|---|---|---|---|
| Radio | 1 cm–30 m | < 0.1 meV | cold gas, jets, pulsars | record the wave itself |
| Sub-millimetre | 0.3–10 mm | 0.1–4 meV | dust, molecules, first light | high dry sites |
| Infrared | 1–300 µm | 4 meV–1 eV | cool stars, dusty places, early galaxies | cold telescopes |
| Visible | 0.4–0.7 µm | 2–3 eV | stars | – |
| Ultraviolet | 10–400 nm | 3–120 eV | hot stars, gas between galaxies | go to space |
| X-ray | 0.01–10 nm | 0.1–100 keV | million-degree gas, black holes | grazing mirrors |
| Gamma ray | < 10 pm | > 100 keV | explosions, cosmic accelerators | no mirrors at all |

## Radio: hearing the wave

A radio photon carries a millionth of the energy of a visible one. No detector notices a single one. But they arrive in such numbers that you can record the wave directly, as voltage in a wire, with amplitude *and* phase. That one fact makes the next chapter possible.

A radio telescope sees one spot at a time, its **beam**, $\lambda/D$ wide. At 21 cm even the 100 m Green Bank Telescope has a beam of 9′, a third of the Moon. Sharpness has to come from somewhere else.

Its surface, on the other hand, is easy. A reflector with rms surface error $\varepsilon$ has a gain, compared with an antenna that listens equally in all directions, of

$$G = \left(\frac{\pi D}{\lambda}\right)^2 \e^{-(4\pi\varepsilon/\lambda)^2}.$$ {#eq:ruze}

This is **Ruze's formula**, and you know it already: the first factor is $(D/\lambda)^2$ and the second is the Strehl ratio, {@eq:strehl}, with a wavefront error of $2\varepsilon$.

{{fig radio wide | Left: gain against wavelength for three dishes. Each improves towards short wavelengths until its surface becomes too rough. Right: a weak source, 1% of the receiver's own noise, emerges with time.}}

The receiver hisses, as every warm thing does. Radio astronomers state all powers as temperatures: a receiver system may have $T_{\text{sys}} = 25$ K, and a source may add 0.001 K. To see it, average. A bandwidth $\Delta\nu$ delivers about $\Delta\nu$ independent samples a second, so after a time $\tau$

$$\Delta T = \frac{T_{\text{sys}}}{\sqrt{\Delta\nu\,\tau}} .$$ {#eq:radiometer}

This **radiometer equation** is the $\sqrt N$ of {@ch:noise} in other clothes. With 1 GHz of bandwidth, one second suffices to reach 0.8 mK.

::: history A hiss from the sky
In 1964 Arno Penzias and Robert Wilson could not get rid of 3.5 K of excess noise in their horn antenna. They cooled things, checked the wiring and evicted two pigeons. The noise came from everywhere, day and night. It was the glow of the early universe, 13.8 billion years old and cooled by expansion to 2.7 K. A careful error budget had found the Big Bang.
:::

::: cards
Q: Which two rules hold for telescopes at every wavelength?
A: Images are about λ/D wide, and surfaces must be accurate to a small fraction (about λ/14 rms of wavefront).
Q: What can radio astronomers record that optical astronomers normally cannot?
A: The wave itself, with its phase, because the photons are so numerous and weak.
Q: State the radiometer equation.
A: ΔT = T_sys / √(Δν τ).
:::

## Infrared: a telescope that glows

Everything warm shines in the infrared. A telescope at room temperature, observing at 10 µm, is like a visible-light telescope made of light bulbs, used in daylight.

{{fig thermal wide | The glow of a telescope's own mirrors against the natural sky background in space. Beyond about 2 µm a warm mirror outshines the universe. Cooling to 45 K moves the crossing out beyond 15 µm.}}

That is the reason for JWST's odd shape: a sunshield the size of a tennis court, whose hot side faces the Sun at about 85 °C while the mirrors behind it sit at −230 °C. It is parked 1.5 million km away, where Sun, Earth and Moon are all on the same side, so that one shield blocks all three.

On the ground, astronomers nod the telescope between target and empty sky several times a minute, and subtract.

## X-rays: skipping stones

An X-ray that hits a mirror head-on goes straight in. But matter bends X-rays very slightly the *other* way: the index is just below 1. So a ray that arrives at a shallow enough angle cannot enter and reflects completely, as a flat stone skips off a pond. For gold at 1 keV "shallow" means below a few degrees; at 6 keV, less than one.

{{fig wolter wide | Left: Wolter's design. Rays graze a paraboloid, then a hyperboloid, and meet at a focus. Mirrors are nested like barrels to catch more light. Right: the reflectivity of gold collapses past a critical angle, sooner for harder X-rays.}}

One grazing paraboloid has terrible coma. In 1952 Hans Wolter showed that a second bounce, from a hyperboloid, removes most of it, for the same reason that a Ritchey–Chrétien has two mirrors. The **Chandra** observatory uses four nested pairs, the largest 1.2 m across, polished so well that if a mirror were the size of Earth its highest hill would be 2 m tall. It resolves 0.5″, still the best ever in X-rays, after 27 years in orbit.^[Not its diffraction limit, which would be a thousandth of that. Surface quality limits it. At a 1 nm wavelength, even hills a few atoms high scatter light.]

::: cards
Q: Why must infrared telescopes be cold?
A: Their own mirrors glow in the infrared and would outshine the sky beyond about 2 µm.
Q: How do X-ray mirrors work, and why are they nested?
A: X-rays reflect only at grazing angles, off a paraboloid then a hyperboloid. Each shell catches only a thin ring of light, so many are nested.
:::

## Gamma rays: no mirror at all

Above about 100 keV no mirror works well. Two ideas replace it.

**Cast a shadow.** A pinhole makes an image but wastes the light. Use thousands of holes, in a pattern chosen so that its shadow looks like a shifted copy of itself only at the correct shift. Every source casts its own copy of the shadow. The detector records a mess, and a correlation untangles it.

{{code coded_mask.py | See gamma rays with a sheet of lead and an FFT}}

{{fig coded wide | The listing's mask, the shadows of four sources on top of a strong background, and the decoded sky.}}

**Use the sky as the detector.** Gamma rays above 100 GeV are too rare for any satellite, which has an area of a square metre: a bright source may send a few a year. When one strikes the upper atmosphere it makes a cascade of electrons and positrons that outrun light *in air*. They make the optical version of a sonic boom, a blue flash of **Cherenkov light** 5 billionths of a second long, spread over a pool 250 m wide. Any telescope in the pool sees the shower. Your collecting area becomes 50,000 m².

{{fig shower wide | A gamma-ray shower. Each telescope sees it as a streak pointing back to its origin, and two streaks cross at the direction of the source.}}

## Not only light

The same logic, a large collecting area with a way of telling direction, has gone beyond light. IceCube watches a cubic kilometre of Antarctic ice for the Cherenkov flashes of neutrinos. LIGO's two pairs of 4 km arms are Michelson interferometers that feel space stretch by a thousandth of a proton's width. In August 2017 a pair of neutron stars collided, and was observed in gravitational waves and in light of nearly every band in {@fig:m51bands}.

::: cards
Q: How does a coded mask make an image without optics?
A: Each source casts a shifted shadow of a special hole pattern; correlating with the pattern recovers positions and brightnesses.
Q: Why can a modest Cherenkov telescope have a collecting area of 50,000 m²?
A: It detects a shower's light pool, about 250 m wide, wherever in the pool it stands. The atmosphere is the detector.
:::

::: problems
P: The FAST telescope in China illuminates 300 m of its dish. What is its beam at 21 cm, and how does it compare with your eye's resolution?
S: $1.03\times0.21/300 = 7.2\times10^{-4}$ rad $= 2.5'$. The largest single dish on Earth sees less sharply than your eye.
P: Find the wavelength at which a dish with surface error $\varepsilon$ has its highest gain.
S: Maximise $\ln G = -2\ln\lambda - (4\pi\varepsilon)^2/\lambda^2 + \text{const}$. The derivative is $-2/\lambda + 2(4\pi\varepsilon)^2/\lambda^3 = 0$, so $\lambda = 4\pi\varepsilon$. For Green Bank's 0.23 mm it is 2.9 mm, as in {@fig:radio}.
P: A source gives 0.5 mK in a receiver with $T_{\text{sys}} = 25$ K and a 100 kHz channel, for a spectral line. How long for S/N 5?
S: $\Delta T = 0.1$ mK is needed, so $\Delta\nu\,\tau = (25/10^{-4})^2 = 6.25\times10^{10}$ and $\tau = 6.25\times10^5$ s, about a week. Lines are expensive, because their bandwidth is small.
P: In the coded-mask listing the detector is swamped by a uniform background, yet the decoded background is flat. Why?
S: The decoding array has almost as many −1 as +1 entries, so uniform light cancels. What does not cancel is its photon noise, spread evenly over the image. That is the price of a coded mask: every source adds noise everywhere.
:::
