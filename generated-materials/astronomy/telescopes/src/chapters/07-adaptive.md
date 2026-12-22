---
id: ao
n: 7
part: Waves
title: Untwinkling the stars
lede: Measure the dents in the wave, push a flexible mirror into the opposite shape, and do it again a thousand times a second.
---

In 1953 Horace Babcock proposed a cure for the atmosphere. If you know the shape of the crumpled wavefront, reflect it off a mirror bent into half that shape, and it comes out flat. The catch was the deadline: by {@eq:tau0}, the air changes completely in a few thousandths of a second. It took until 1989 for astronomers to make it work.

{{fig aoloop wide | The adaptive optics loop. The mirror's correction is applied before the sensor, so the sensor sees only what is left over.}}

## Seeing the dents

How do you measure the shape of a wave when detectors see only brightness? One answer is the **Shack–Hartmann sensor**. Put a grid of tiny lenses across the beam. Each makes its own image of the star. Where the wavefront is tilted, the image shifts, because direction becomes position {@eq:platescale}.

{{fig shwfs wide | One instant of air above an 8 m telescope. Left: the wavefront. Middle: the spots made by a 16 × 16 grid of small lenses. Right: the shift of each spot from the centre of its box, which is the local slope.}}

So you get the *slopes* of the wavefront at a few hundred places. You must find the surface that has those slopes.

## From slopes to commands

Behind the thin mirror sit pushers, called **actuators**. The neat way to connect sensor and mirror is to ask the machine. Poke actuator 1, record all the slopes it causes, and write them as the first column of a matrix $M$. Poke actuator 2, and so on. For a set of pokes $\mathbf a$, the slopes will be $\mathbf s = M\mathbf a$.

Now run it backwards. Given slopes, find the pokes that best explain them, in the sense of least squares:

$$\mathbf a = R\,\mathbf s, \qquad R = (M^{\mathsf T}M)^{-1}M^{\mathsf T}.$$ {#eq:recon}

One warning. Some patterns, such as moving every actuator together, make no slope at all. The sensor is blind to them, $M^{\mathsf T}M$ cannot be inverted, and noise would drive them wild. The remedy is to throw away the directions to which the sensor is nearly blind. That is what `rcond` does in the listing.

## Closing the loop

The sensor sits *after* the mirror and sees only the leftover error. So each step adds a correction to what is already there:

$$\mathbf a_{t+1} = 0.999\,\mathbf a_t - g\,R\,\mathbf s_t .$$ {#eq:integrator}

The **gain** $g$ is about 0.3 to 0.5. Why not 1? Because the measurement is already out of date when it is applied. A full correction to an old error overshoots, and the loop begins to oscillate. Low gain is stable and slow, high gain is fast and noisy.^[The factor 0.999 is a slow leak. It lets the mirror forget patterns that the sensor cannot see. The listing defines its mirror with the opposite sign, hence its plus.]

{{code adaptive_optics.py | A complete adaptive optics system in 50 lines}}

{{widget ao | A working adaptive optics system. Open and close the loop, then degrade it: fewer actuators, more delay, shorter wavelength. | aorun | The listing at work on an 8 m telescope at 2.2 µm. The Strehl ratio climbs from 0.002 to about 0.7 within ten milliseconds of closing the loop.}}

From 0.002 to 0.6: the star's peak gets 300 times brighter, with not a single extra photon collected.

::: cards
Q: What does a Shack–Hartmann sensor measure?
A: The local slope of the wavefront at many places, from the shift of the star's image behind each small lens.
Q: How do you find the matrix that connects a deformable mirror to the wavefront sensor?
A: Poke each actuator in turn and record the slopes; these are its columns. Invert it by least squares, dropping the nearly invisible patterns.
Q: Why is the loop gain less than 1?
A: The measurement is late and noisy. Full correction of an out-of-date error overshoots and makes the loop unstable.
:::

## What limits it

Each imperfection leaves some wavefront variance. The variances add, and {@eq:strehl} turns the total into a Strehl ratio.

| Error | Variance (rad²) | Cure |
|---|---|---|
| Fitting: actuators a distance $d$ apart miss finer dents | $0.28\,(d/r_0)^{5/3}$ | more actuators |
| Delay $\tau$ | $(\tau/\tau_0)^{5/3}$ | faster loop, prediction |
| Angle $\theta$ between target and guide star | $(\theta/\theta_0)^{5/3}$ | closer star, several stars |
| Sensor noise | $\propto 1/N_{\text{photons}}$ | brighter star |

Every term contains $r_0$, $\tau_0$ or $\theta_0$, and all three grow as $\lambda^{6/5}$. That is why adaptive optics works beautifully at 2 µm and only a few instruments manage it in green light.

{{fig aomodes wide | Left: the same wavefront error in nanometres hurts short wavelengths far more. Right: the problem of finding a star. A star to the side samples the wrong air. A laser star is close by and low, so its light forms a cone. Several lasers cover the whole column.}}

## Making your own star

The last row holds the real difficulty. To beat the noise you need about 100 photons, per small lens, per thousandth of a second. Only stars brighter than about magnitude 11 deliver that. They must also lie within 20″ or so of your target. Under 1% of the sky qualifies.

So astronomers make stars. A layer of sodium atoms, left by burning meteors, floats 90 km up. A yellow laser tuned to 589 nm makes a spot of it glow. Point the laser where you like, and you have a **laser guide star**.

It has two flaws. It is only 90 km away, so its light fills a cone and misses the outer part of the high air. And the laser beam itself wanders on its way up, so it cannot measure overall tilt. You still need one natural star for that, but it can be faint and far off.

The answer to the cone is more lasers. With several stars you see the same air from several angles, and can work out its structure in three dimensions, exactly like a medical CT scan. Names multiply from there: **laser tomography** makes one sharp point; **multi-conjugate** systems use several flexible mirrors in series to sharpen a field an arcminute wide; **ground-layer** systems correct only the lowest air, for a modest gain over a wide field; **extreme** systems use thousands of actuators on one bright star, to hunt for its planets ({@ch:planets}).

The ELT has the idea built in. Its fourth mirror, 2.4 m wide and 2 mm thick, floats on magnets driven by more than 5,000 actuators, up to a thousand times a second.

::: key
Adaptive optics concentrates light. For faint points against a bright sky the required exposure falls as $1/D^4$ instead of $1/D^2$ ({@ch:noise}). That is the case for giant telescopes in one sentence, and it holds only if adaptive optics works.
:::

::: cards
Q: Name the four main error terms in adaptive optics.
A: Fitting (actuator spacing), delay, angle to the guide star, and sensor noise.
Q: What is a laser guide star and what can it not measure?
A: A spot of sodium atoms 90 km up, lit by a laser. It cannot measure overall tip and tilt, and because it is near it suffers the cone effect.
:::

::: problems
P: You want the fitting error alone to allow a Strehl ratio of 0.9 at 2.2 µm, where $r_0 = 0.6$ m. What actuator spacing do you need, and how many actuators on an 8 m mirror? Repeat for 0.55 µm.
S: $\sigma^2 = -\ln 0.9 = 0.105$, so $(d/r_0)^{5/3} = 0.376$ and $d = 0.556\,r_0 = 0.33$ m. That is $\frac\pi4(8/0.33)^2 \approx 450$ actuators. At 0.55 µm, $r_0$ is $4^{1.2} = 5.3$ times smaller, so you need 28 times more: about 12,600, running 5 times faster.
P: How bright must a star be to give 100 detected photons to each 0.5 m subaperture every 2 ms, if 30% of photons in a band of fractional width 0.16 are detected?
S: From {@eq:photons}: $8.8\times10^9\times0.25\times0.3\times0.002 = 1.3\times10^6$ photons at magnitude 0. Dropping to 100 is a factor of $1.3\times10^4$, or 10.3 magnitudes. Using a wider band gains another magnitude.
P: In the listing, set `gain=0.9` and `delay=2`. What happens, and why?
S: The Strehl ratio falls to zero. With `delay=1` the same gain still gives 0.58. The loop corrects errors that it has already corrected but has not yet seen the effect of. The longer the delay, the smaller the largest stable gain.
:::
