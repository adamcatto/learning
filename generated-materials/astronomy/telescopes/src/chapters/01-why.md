---
id: why
n: 1
part: Seeing
title: What a telescope is for
lede: Not magnifying. A telescope collects more light than an eye can, and separates directions an eye would blur together.
---

Look at Vega, the bright star high overhead on northern summer nights. The light entering your eye left it 25 years ago, spread over a sphere 50 light years across, and still about 340,000 particles of it, **photons**, pass through your pupil every second.

Now look at a star a million times fainter. Your eye would catch one photon every three seconds. It cannot build a picture out of that. The star is there and its light is falling on you. You are just not catching enough of it.

That is the first job of a telescope: **be a bigger bucket**.

{{fig buckets wide | The same patch of sky through four apertures, ten seconds each, simulated photon by photon and printed as a negative. The numbers are the photons collected from one 18th-magnitude star. The stars were always there.}}

In {@fig:buckets} nothing changes from left to right except the width of the opening. A bucket of diameter $D$ has area $\pi D^2/4$, so doubling the diameter catches four times the light. The 8 m telescope catches 1.3 million times more than your pupil does.

## The second job: tell directions apart

Light arriving from two nearby points in the sky arrives from two slightly different directions. An instrument that cannot separate those directions blurs the points into one. The smallest separation it can show is its **resolution**, measured as an angle.

Your eye manages about one arcminute, 1/60 of a degree. That is why Jupiter looks like a dot, and why nobody before 1610 knew that it had moons. {@fig:angles} shows how far instruments have pushed since.

{{fig angles wide | Angles in the sky, from one degree on the left to ten microarcseconds on the right. Each tick is a factor of ten. Blue circles are things to look at; red diamonds are the finest detail an instrument can show. A circle can be seen as more than a dot only by instruments to its right.}}

Two facts in that picture should bother you. A 10 cm telescope and a giant one are listed together at one arcsecond, because the air blurs both ({@ch:air}). And the instruments furthest right are not single telescopes at all ({@ch:arrays}).

Light and sharpness are separate gifts, and both come from size.

{{fig twogains wide | What aperture buys, shown on a real image of the galaxy M51. Left to middle: collecting more photons removes the grain but adds no detail. Middle to right: better resolution adds detail that no number of photons could.}}

::: key
A telescope does two things that matter. It **collects** light, in proportion to $D^2$. It **resolves** directions, to an angle proportional to $1/D$. Magnification is a detail, and any eyepiece can supply as much as you like.
:::

::: cards
Q: What two things does a larger aperture improve, and how does each scale with diameter D?
A: Light collected, as D². Resolution, with the smallest resolvable angle scaling as 1/D.
Q: How many arcseconds are in one radian?
A: 206,265.
:::

## How bright is bright?

Astronomers inherited a strange scale from antiquity: the brightest stars were "first magnitude", the faintest visible ones "sixth". So **smaller numbers are brighter**. The modern version makes it exact: a difference of 5 magnitudes is a factor of 100 in light.

$$\frac{F_1}{F_2} = 10^{-0.4\,(m_1 - m_2)} \qquad\Longleftrightarrow\qquad m_1 - m_2 = -2.5 \log_{10}\frac{F_1}{F_2}$$ {#eq:mag}

Here $F$ is **flux**: energy arriving per second per square metre. One magnitude is a factor of $100^{1/5} \approx 2.512$. A useful accident: for small differences, 0.01 magnitude is about 1% in brightness.

{{fig mags wide | The magnitude scale. The range from the Sun to the faintest galaxies Hubble has recorded is 58 magnitudes, a factor of 10²³ in light.}}

## Counting photons

Magnitudes become useful when you turn them into photons, because photons are what you count and counting is what limits you ({@ch:noise}).

A star of magnitude zero delivers $F_0 = 3.64\times10^{-23}$ watts per square metre for each hertz of frequency in green light.^[In radio astronomers' units, 3,640 janskys. One jansky is $10^{-26}$ W/m²/Hz. This number defines the zero of the V ("visual") magnitude scale.] One photon carries energy $E = h\nu$, where $h$ is Planck's constant and $\nu$ the frequency. Through a filter of width $\Delta\nu$ the number of photons per second per square metre is

$$n = \frac{F_0\,\Delta\nu}{h\nu}\,10^{-0.4m} = \frac{F_0}{h}\,\frac{\Delta\lambda}{\lambda}\,10^{-0.4m} \approx 8.8\times10^{9}\times10^{-0.4m}.$$ {#eq:photons}

The frequency cancelled: only the *fractional* width of the filter matters, 0.16 for the V band.

{{code photons.py | Photons per second from a star}}

Read the last line of the output. A faint galaxy sends the 39 m Extremely Large Telescope 26 photons a second, and sends your eye one photon every two weeks. That ratio, 31 million, is the whole argument for building the thing.

::: cards
Q: Star A is magnitude 10 and star B is magnitude 15. Which is brighter and by what factor?
A: A, by a factor of 100. Smaller magnitudes are brighter, and 5 magnitudes is a factor of 100.
Q: Roughly how many visible-band photons per second per square metre arrive from a magnitude-0 star?
A: About 9 × 10⁹.
:::

## Then why not just magnify?

Magnifying spreads the light you have over a larger area. If the image contains no more detail, you get a bigger blur, and a dimmer one. A 60 mm toy telescope advertised at "600×" shows exactly that. The first question about any telescope is its diameter. The second is how well it uses it. The rest of this booklet is about the second.

::: cards
Q: Why does extra magnification not reveal extra detail?
A: It spreads the same light and the same blur over a larger area. Detail is fixed by the resolution, which is set by aperture (and the air).
:::

::: problems
P: The full Moon has magnitude −12.7 and the Sun −26.7. How many full Moons would light a scene like the Sun does?
S: The difference is 14.0 magnitudes, so the ratio is $10^{0.4\times14.0} = 10^{5.6} \approx 400{,}000$.
P: Betelgeuse is about 760 times the Sun's diameter ($1.39\times10^{9}$ m) and 550 light years away (one light year is $9.46\times10^{15}$ m). What angle does it span?
S: $w = 760\times1.39\times10^{9} = 1.06\times10^{12}$ m and $d = 550\times9.46\times10^{15} = 5.2\times10^{18}$ m. Then $\theta = 206{,}265\,w/d = 0.042''$, or 42 mas. It is among the largest star discs in the sky, and still as small as a coin 100 km away.
P: How long must a 2.4 m telescope with 35% overall efficiency stare to collect 100 photons from a magnitude-29 galaxy in the V band?
S: The listing gives 0.1 photons per second at perfect efficiency (0.100 to three figures), so 0.035 per second in practice. That is $100/0.035 \approx 2{,}900$ s, about 48 minutes, just to *receive* them. {@ch:noise} shows that the sky's own glow makes the real time far longer.
:::
