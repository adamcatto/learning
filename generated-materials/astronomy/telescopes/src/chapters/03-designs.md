---
id: designs
n: 3
part: Seeing
title: Lenses, mirrors and the shapes of telescopes
lede: Four centuries of telescope design is the story of removing one flaw at a time without adding a worse one.
---

Galileo's telescopes of 1609 used lenses. Every large telescope today uses mirrors. The reason starts with a rainbow.

## Why lenses lost

Glass slows blue light more than red. A lens therefore bends blue more, and focuses it closer in. A star in focus in green is surrounded by a purple haze. This is **chromatic aberration**.

{{fig chromatic wide | Left: a single lens has a different focus for each colour (exaggerated). Right: the actual change for a simple lens of common BK7 glass, and for an achromat, a pair of different glasses whose errors nearly cancel.}}

Astronomers of the 1600s fought it with length. The blur shrinks relative to the image as focal ratio grows, so Hevelius built telescopes 45 metres long, slung from masts. In the 1700s the **achromat** arrived: a converging lens of one glass married to a weaker diverging lens of another, so that two colours share a focus ({@fig:chromatic}).

But a lens can be held only by its edge. Make it large and it sags under its own weight, and light must pass through all of its glass, flaws included. The largest ever used for research, 1.02 m across, was finished at Yerkes Observatory in 1897. No larger lens telescope has done research since.^[A 1.25 m lens telescope was built as an attraction for the 1900 Paris Exposition. It could not be aimed, nobody would buy it, and it was scrapped.]

A mirror treats every colour alike. It needs one perfect surface in place of four. And it can be supported from behind, everywhere. From then on, growth belonged to mirrors.

{{fig growth wide | The leading telescopes since 1609. On a logarithmic scale the growth is close to a straight line. Not every telescope of each era is shown. The ELT is under construction, with first light expected in 2029.}}

## Tracing rays

A paraboloid is perfect for a star on its axis. What about a star beside the axis? You could do pages of algebra, or let the computer follow rays. Each ray needs three steps: find where it hits, find the surface's perpendicular there, and reflect. Reflection reverses the part of the direction $\mathbf d$ that lies along the perpendicular $\mathbf n$:

$$\mathbf d' = \mathbf d - 2(\mathbf d\cdot\mathbf n)\,\mathbf n.$$ {#eq:reflect}

Mirrors are described by **conic sections**, a single family that includes spheres and paraboloids. The height at distance $r$ from the axis is

$$z(r) = \frac{r^2}{R\left(1+\sqrt{1-(1+K)\,r^2/R^2}\right)},$$ {#eq:conic}

where $R$ is the radius of curvature at the centre and $K$ the **conic constant**: 0 for a sphere, between 0 and −1 for an ellipsoid, −1 for a paraboloid, below −1 for a hyperboloid.

{{code raytrace.py | A ray tracer for any conic mirror}}

The sphere is hopeless: a 25-arcsecond smear, on and off axis alike. The paraboloid is perfect in the centre and gets worse to the side. Its off-axis blur is shaped like a comet, hence its name, **coma**.

{{widget conic | Trace the rays yourself. Set K to −1 and the star on axis: the spot vanishes. Now move the star off axis, and see how much faster the damage grows at a low focal ratio. The circle on the right is one arcsecond across at the centre. | conic-p | Where rays land for a star 10 arcminutes off axis, for four mirror shapes and two focal ratios. The faster mirror (bottom) is far less forgiving. Note the change of scale.}}

Experts carry two approximate rules, which {@fig:conic} obeys. For a mirror of focal ratio $F$,

$$\text{sphere: blur} \approx \frac{1}{128F^3}\ \text{rad}, \qquad \text{paraboloid: coma} \approx \frac{3\theta}{16F^2}.$$ {#eq:blur}

Fast mirrors give short, stiff, cheap telescopes and need far smaller domes. They also punish errors as $F^2$ or $F^3$. Telescope design lives in that tension.

::: cards
Q: Give three reasons why large telescopes use mirrors instead of lenses.
A: No chromatic aberration; a mirror can be supported across its whole back while a lens is held only at the edge; only one surface must be perfect and light does not pass through the glass.
Q: What are the conic constants of a sphere, a paraboloid and a hyperboloid?
A: K = 0, K = −1, and K < −1.
Q: What aberration remains in a paraboloid for stars off the axis, and how does it scale?
A: Coma. The blur is proportional to field angle and to 1/F², where F is the focal ratio.
:::

## Add a second mirror

A single mirror puts its focus in the middle of the incoming light. The classic fixes are in {@fig:designs}.

{{fig designs wide | Six ways to fold light, with rays traced through the first four and the last; the three-mirror design is schematic. Black: mirrors. Blue: where the image forms.}}

- **Newtonian.** A flat mirror sends the focus out to the side. Simple, cheap, and the amateur's favourite.
- **Cassegrain.** A convex second mirror sends the light back through a hole in the first. It also makes the cone slimmer, so a long focal length fits in a short tube. Most large telescopes are of this type.
- **Gregorian.** A concave second mirror placed beyond the focus. Longer, but it gives a real intermediate focus where a stop can block stray light.
- **Schmidt camera.** A spherical mirror has no preferred axis, so its error is the same in every direction. One thin corrector plate at the centre of curvature repairs it over an enormous field of 5° or more.
- **Three-mirror anastigmat.** Each extra curved mirror gives the designer more numbers to choose, and each number can cancel one flaw.
- **Off-axis.** Use only one side of the paraboloid and nothing blocks the light. Loved by radio astronomers and planet hunters ({@ch:planets}).

::: math Counting flaws against freedoms
Expand the errors of any symmetric optical system in powers of field angle and aperture, and at the first level that matters there are five, named after Ludwig von Seidel: **spherical aberration, coma, astigmatism, field curvature** and **distortion**. Distortion moves images without blurring them, so four blur the picture.

Each mirror offers its conic constant and its curvature and position. Fixing the focal length and the back focus uses some of these up. What is left:

- One mirror: choose $K$, cancel spherical aberration. Paraboloid.
- Two mirrors: choose $K_1, K_2$, cancel spherical aberration *and* coma. Both turn out to be hyperboloids. This is the **Ritchey–Chrétien**, used by Hubble, Keck and the VLT.
- Three mirrors: also cancel astigmatism, and with the right curvatures field curvature. This is the **anastigmat**, used by JWST and Rubin.

Rubin needs it: its field is 3.5° across, more than forty times the Moon's area, at f/1.23.
:::

::: cards
Q: What does a Ritchey–Chrétien telescope correct that a classical Cassegrain does not?
A: Coma. Two hyperboloidal mirrors cancel both spherical aberration and coma.
:::

## Making a mirror eight metres wide, or thirty-nine

A mirror must hold its shape to a small fraction of a wavelength, about 25 nm for visible light ({@ch:flaws}). Scale an 8 m mirror up to the size of the Mediterranean, and its tallest ripple may be 1 cm.^[The Mediterranean is about 3,700 km long. $25\,\text{nm}\times3.7\times10^{6}\,\text{m}/8\,\text{m} \approx 1$ cm.] A solid block stiff enough to do that would weigh hundreds of tonnes and take all night to reach the temperature of the air. There are three ways out:

- **Honeycomb.** Cast the glass over hundreds of hexagonal cores. The result is stiff, and 80% air. Rubin and the Giant Magellan Telescope use 8.4 m honeycombs.
- **Meniscus.** Give up on stiffness. The VLT's mirrors are 8.2 m wide and only 17.5 cm thick, floating on 150 motorised supports that correct their shape every minute or so. This is **active optics**.
- **Segments.** Build the mirror from hexagons about 1.4 m across, each with its own positioners, and use sensors on the edges to keep them in line to a few nanometres. Keck proved it in 1993. Nothing limits the size but money.

{{fig mirrors wide | Primary mirrors at the same scale. The ELT drawing has the real number of segments, 798.}}

## Pointing it

The Earth turns 15 arcseconds every second, so every star drifts out of view unless the telescope follows. The old solution, the **equatorial mount**, tilts one axis to be parallel to the Earth's; one steady motor then cancels the rotation. But it must hold a huge weight at an angle. Nearly every large telescope since the 1980s uses the **alt-azimuth** mount instead, which moves up–down and round, like a cannon. It is compact and strong. It needs two motors at ever-changing speeds, and a computer.

It has a stranger cost. As an alt-azimuth telescope tracks, the sky *rotates* about the target:

$$\frac{\text{d}q}{\text{d}t} = 15.04^\circ/\text{h}\times\frac{\cos\phi\,\cos A}{\cos a}$$ {#eq:fieldrot}

for latitude $\phi$, azimuth $A$ and altitude $a$. The camera must turn to match. Straight overhead, $\cos a \to 0$ and the rate goes to infinity, so there is a blind spot at the zenith that no alt-azimuth telescope can track through.

{{fig fieldrot wide | Left: a long exposure on an alt-azimuth mount that tracks its guide star perfectly, but does not turn its camera. Right: how fast the field turns across the sky.}}

In {@ch:planets} this nuisance becomes a tool: planets rotate with the sky while the telescope's own flaws stay still, so the rotation tells one from the other.

::: cards
Q: Name the three ways of making very large mirrors.
A: Stiff honeycomb castings, thin menisci with active supports, and segments with edge sensors.
Q: Why does an alt-azimuth telescope need a rotating camera?
A: The sky turns about the target as the telescope tracks (field rotation), at a rate that becomes infinite at the zenith.
:::

::: problems
P: Use {@eq:blur} to find the coma of an f/2 paraboloid for a star 1 arcminute off axis. Is it hidden by 0.7″ seeing?
S: $3\times60''/(16\times4) = 2.8''$. No. A bare f/2 mirror is usable over only a few arcseconds, so all fast telescopes need extra mirrors or a lens corrector.
P: What is the smallest focal ratio at which a 20 cm *spherical* mirror is as good as a paraboloid for visual use? Take the diffraction blur, 1.03 λ/D at 550 nm ({@ch:diffraction}), as the standard.
S: Diffraction gives $1.03\times550\times10^{-9}/0.2 = 2.8\times10^{-6}$ rad. Set $1/(128F^3)$ equal to it: $F^3 = 1/(128\times2.8\times10^{-6}) = 2{,}760$, so $F \approx 14$. That is why beginners' mirror-making books recommend small mirrors of long focus: a sphere is then good enough.
P: Modify the ray tracer to include a flat detector placed slightly inside the focus of the sphere, and find the position that gives the smallest rms blur.
S: Replace the target plane `R / 2` in step 5 by a variable and scan it. For $D = 1$ m at f/4 the best plane is 5 mm closer to the mirror than the paraxial focus, and the rms blur falls from 25.4″ to 8.4″. Defocus and spherical aberration partly cancel. The same trade reappears for waves in {@ch:flaws}, where the best-focus version of spherical aberration is one of the Zernike shapes.
:::
