---
id: spectra
n: 10
part: Measuring
title: Splitting light
lede: An image tells you where. A spectrum tells you what it is made of, how hot it is, how fast it moves and how far away it lies.
---

In 1835 the philosopher Auguste Comte chose the composition of the stars as his example of something humans could never know. Within 25 years two chemists in Heidelberg had read it off sunlight. Each element absorbs its own set of exact colours, so a star's rainbow is crossed by dark lines like a bar code.

## Making a rainbow

A **grating** is a mirror ruled with thousands of parallel grooves, a distance $d$ apart. Light reflected from neighbouring grooves differs in path, and adds in step only when the difference is a whole number of wavelengths:

$$m\lambda = d\,(\sin\alpha + \sin\beta),$$ {#eq:grating}

with $\alpha$ the angle in, $\beta$ the angle out and $m$ a whole number, the **order**. Different colours leave at different angles. This is the chain of arrows from {@ch:diffraction} again: with many grooves the arrows line up at exactly the right angle, and curl into circles almost everywhere else.

{{fig spectrograph wide | A spectrograph. The slit selects a thin strip of sky. The collimator makes its light parallel, the grating sends each colour in its own direction, and the camera turns direction into position, once more.}}

## Resolving power

The sharpness of a spectrum is its **resolving power**

$$R = \frac{\lambda}{\Delta\lambda},$$ {#eq:R}

where $\Delta\lambda$ is the smallest difference in wavelength that can be separated. Since speed shifts wavelengths by $\Delta\lambda/\lambda = v/c$, the resolution in speed is simply $c/R$. With $R = 100{,}000$, that is 3 km/s.

{{widget slit | Widen the slit and you gain light but smear the lines. | slit-p | The same made-up star at three resolving powers. At R = 500 the three strongest lines merge into a dip. At 100,000 every line has a depth and a shape.}}

| $R$ | Good for |
|---|---|
| 100 | faint galaxies: distance and rough type |
| 2,000–5,000 | galaxies: composition, rotation, age |
| 20,000–50,000 | stars: chemistry element by element |
| 100,000+ | planets: velocities to metres per second, their atmospheres |

Each step up costs light: photons are shared among more pixels, and each pixel charges its read noise.

::: math Why spectrographs grow with telescopes
Set the grating at a steep angle $\theta$ with light returning nearly the way it came. {@eq:grating} becomes $m\lambda = 2d\sin\theta$. Differentiate at fixed order: a change $\Delta\lambda$ turns the beam by

$$\Delta\beta = \frac{m\,\Delta\lambda}{d\cos\theta} = 2\tan\theta\,\frac{\Delta\lambda}{\lambda}.$$

The slit must be as wide as the star image, an angle $\theta_s$ on the sky. By {@eq:magnification}, in a beam squeezed from the telescope's $D$ to the collimator's $d_c$ it looks $D/d_c$ times larger. Two colours separate when $\Delta\beta$ equals that:

$$R = \frac{2\tan\theta\;d_c}{\theta_s\,D}.$$

For fixed seeing, $d_c$ must grow in proportion to $D$. A 39 m telescope at $R=100{,}000$ with a 0.5″ slit and $\tan\theta=4$ needs a beam, and a grating, over a metre wide. The escapes are to slice the star's image into thin strips and lay them end to end, or to use adaptive optics to shrink $\theta_s$. At the diffraction limit $\theta_s = \lambda/D$, and $D$ drops out: $R = 2\tan\theta\,d_c/\lambda$, on a small bench.
:::

::: cards
Q: State the grating equation.
A: mλ = d (sin α + sin β). Neighbouring grooves differ in path by a whole number of wavelengths.
Q: Define resolving power, and give the velocity resolution it implies.
A: R = λ/Δλ, with velocity resolution c/R. R = 100,000 gives 3 km/s.
Q: Why does a seeing-limited spectrograph have to grow with its telescope?
A: The slit must match the star's image. Squeezing the beam from D to d_c magnifies that angle by D/d_c, so keeping R fixed needs d_c ∝ D.
:::

## Many orders, many objects

A square detector is a poor match for a long thin spectrum. An **echelle** grating works at a steep angle in high orders, $m\sim100$, so that many short pieces of spectrum land on top of each other. A second, weaker disperser at right angles separates them into a stack.

{{fig echelle wide | Left: a simulated echelle spectrum. Each stripe is one order, about 6 nm long, and the dark notches are the star's lines. False colours follow wavelength. Right: a grating's sharp orders (blue) under its blaze (red), the envelope set by the tilt of each groove.}}

For one spectrum at a time a slit will do. Modern instruments take thousands. The **DESI** instrument has 5,000 optical fibres, each placed on a galaxy by its own small robot in under two minutes. In its first five years it measured the distances of tens of millions of galaxies. An **integral field unit** splits a small image into tiles and disperses each one, so that every pixel of the picture has a spectrum.

## The Doppler shift

A source moving away at speed $v \ll c$ has all its lines stretched by $\Delta\lambda/\lambda = v/c$. For distant galaxies the expansion of space does the stretching, and $1+z = \lambda_{\text{observed}}/\lambda_{\text{emitted}}$ says by how much the universe has grown since the light left.

The most demanding use is to weigh planets. A planet and its star circle their common centre. Jupiter moves the Sun at 12.5 m/s, a sprint. The Earth moves it at 9 cm/s, a crawl. In 1995 Michel Mayor and Didier Queloz found that the star 51 Pegasi wobbled by 56 m/s every 4.2 days, and won a Nobel Prize for the first planet found around a normal star.

But a shift of 1 m/s moves a line by 1/1000 of a pixel. How can that be measured? {@eq:centroid} has the answer: a position can be found far better than a width, given photons enough. A star has thousands of lines, and all of them move together.

::: math The best possible velocity
Let the star at rest give flux $F_i$ in pixel $i$, in electrons. A small velocity $v$ changes it by $v\,F_i'$, where $F_i' = \partial F_i/\partial v$ is large on the steep sides of lines and zero in between. Least squares, exactly as in {@eq:optimal}, gives

$$\hat v = \frac{\sum_i F'_i\,(x_i - F_i)/F_i}{\sum_i F_i'^2/F_i}, \qquad \sigma_v = \left[\sum_i \frac{F_i'^2}{F_i}\right]^{-1/2}.$$

The sum in brackets is the **Fisher information** about $v$. It says how much the data can tell you, before you take them. Steep, deep, numerous lines are good, and hot or fast-spinning stars, with their broad shallow ones, are bad.
:::

{{code radial_velocity.py | Find a planet from a spectrum's wobble}}

{{fig rv wide | Left: part of the simulated star's spectrum at rest (blue) and moving at 3 km/s (red). Right: 40 measured velocities. The curve is the true motion. The errors are smaller than the dots.}}

The scatter, 1.02 m/s, is close to the theoretical floor, 0.91. In real instruments the enemy is drift: a 0.01 °C change moves the spectrum more than a planet does. So the best spectrographs sit in vacuum tanks held steady to a thousandth of a degree, are fed by fibres and are calibrated by lasers locked to atomic clocks. They hold to about 0.3 m/s. The Sun's own boiling surface shifts its lines by more than the Earth does, and separating the two is the open problem.

::: cards
Q: How can a shift of 1/1000 of a pixel be measured?
A: By averaging over a great many photons on the steep sides of thousands of lines that all shift together.
Q: How large is the velocity wobble that Jupiter and the Earth cause in the Sun?
A: 12.5 m/s and 9 cm/s.
:::

::: problems
P: A grating has 1,200 grooves per mm. Light arrives along the perpendicular ($\alpha=0$). At what angle does 600 nm light leave in first order? And in second?
S: $d = 833$ nm. $\sin\beta = 600/833 = 0.72$, so $\beta = 46°$. Second order needs $\sin\beta = 1.44$, which is impossible, so there is none.
P: A galaxy's hydrogen line, 656.3 nm in the lab, appears at 787.6 nm. What is its redshift, and how much has the universe grown since?
S: $1+z = 787.6/656.3 = 1.200$, so $z = 0.2$. Distances between galaxies have grown by 20%.
P: Two spectra have equal total photons. One star has 400 sharp lines, the other has 100 lines twice as wide and equally deep. Compare the velocity errors.
S: In each line, $\sum F'^2/F$ goes as (slope)² × width, that is $1/\text{width}$. So the information is $400/1$ against $100/2$, a ratio of 8, and the errors differ by $\sqrt8 = 2.8$.
:::
