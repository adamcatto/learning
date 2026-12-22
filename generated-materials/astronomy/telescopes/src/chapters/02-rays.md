---
id: rays
n: 2
part: Seeing
title: Bending light to a point
lede: One principle, that light from a star must take equal time along every path, designs every lens and mirror in this booklet.
---

A star is so far away that its light reaches us as flat, parallel wave crests, like ocean swell from a distant storm. To make an image, we must turn those flat crests into curved ones that shrink to a point.

## Slowing light bends it

Light travels more slowly in glass than in air, by a factor $n$, the **refractive index**, about 1.5 for ordinary glass. When a crest meets glass at an angle, the part that enters first slows first, and the crest swings round, as a marching band turns when one end reaches mud.

{{fig refraction wide | Left: crests (blue) crowd together in glass, so the direction of travel (red) bends. Right: a lens is thickest in the middle, so it delays the middle of each crest most. Flat crests leave curved and close in on the focus.}}

Counting crests along the surface gives the rule. The spacing of crests along the boundary must match on both sides, so $\lambda_1/\sin\theta_1 = \lambda_2/\sin\theta_2$. The wavelength in glass is shorter by $n$, and we get **Snell's law**:

$$n_1 \sin\theta_1 = n_2\sin\theta_2.$$ {#eq:snell}

## Equal time: the master principle

There is a deeper way to say it. For light to pile up at a point, crests that left the star together must *arrive* together. Every route from star to focus must take the same time. This is **Fermat's principle**, applied to imaging, and it lets you design optics without tracing a single ray.

Try it on a mirror. Flat crests come straight down. We want every path, down to the mirror and up to the focus, to have the same length.

::: math The mirror that focuses perfectly
Put the bottom of the mirror at the origin and the focus at height $f$. A ray at distance $r$ from the axis comes down to the mirror at height $z$ and then travels to the focus. Measured from some high flat crest at height $H$, the path is

$$ (H - z) + \sqrt{r^2 + (f - z)^2}.$$

The ray along the axis ($r = 0$, $z = 0$) travels $H + f$. Set the two equal:

$$\sqrt{r^2 + (f-z)^2} = f + z \;\Rightarrow\; r^2 + f^2 - 2fz + z^2 = f^2 + 2fz + z^2 \;\Rightarrow\; z = \frac{r^2}{4f}.$$

That is a **parabola**. Spin it round its axis and you have a paraboloid, the shape of nearly every telescope's main mirror, satellite dish and car headlamp.
:::

{{fig fermat wide | Left: a paraboloid makes every path from a flat crest to the focus the same length. Right: a sphere, which is far easier to make, brings rays from its rim to a focus too close to the mirror.}}

A sphere is what you get when you grind two surfaces together at random, so it is the natural shape for glass workers. {@fig:fermat} shows its failure, called **spherical aberration**. Newton used a sphere in 1668 because he had no way to make a paraboloid. At his tiny size the difference hardly mattered.

::: cards
Q: State Fermat's principle as it applies to forming the image of a star.
A: Every path from a flat incoming wave crest to the focus must take the same time, so the light arrives in step.
Q: What mirror shape focuses light from a star on its axis to a perfect point, and what is its equation?
A: A paraboloid, z = r²/4f.
:::

## Angles become positions

Now add a second star, slightly off to one side. Its crests arrive tilted, and they focus at a different spot. This is the one fact to remember about imaging: **a telescope turns direction into position**.

{{fig platescale wide | Two stars, one straight ahead (blue) and one at angle θ (red). Rays through the centre of the lens are not bent, so the second image lands a distance fθ away.}}

Follow the ray through the centre of the lens in {@fig:platescale}. It goes straight, so the image lands at

$$s = f\,\theta \qquad\text{and the plate scale is}\qquad \frac{206{,}265''}{f}\ \text{per unit length.}$$ {#eq:platescale}

With $f = 10$ m, one arcsecond is 48 µm on the detector. A long focal length gives large, spread-out images; a short one packs more sky onto the same detector.

## Adding an eyepiece

A camera can sit at the focus. An eye cannot: it wants parallel light. So a visual telescope adds a second lens, the **eyepiece**, one focal length behind the focus. It turns each point back into a parallel beam, but at a steeper angle.

{{widget telescope | Light from two stars through a two-lens telescope. Angles and the eyepiece are exaggerated for clarity; the readings below are exact. Shorten the eyepiece's focal length and watch the magnification rise while the beam entering your eye shrinks. | telescope-p | Two stars (blue, red) through a two-lens telescope with three eyepieces. A shorter eyepiece makes the red beam leave at a steeper angle, which is magnification, and makes both beams thinner. Lengths are in units of an arbitrary scale; the objective is 1.6 wide.}}

Two similar triangles sharing the focus in {@fig:telescope} give everything:

$$M = \frac{f_{\text{objective}}}{f_{\text{eyepiece}}}, \qquad d_{\text{exit}} = \frac{D}{M}.$$ {#eq:magnification}

The **exit pupil** $d_{\text{exit}}$ is the width of the beam that leaves the eyepiece. If it is wider than your own pupil, about 7 mm in the dark, light is wasted. If it is thinner than about 0.5 mm, you have magnified past the detail available. So the useful range for a telescope of $D$ millimetres runs from about $M = D/7$ to $M = 2D$, whatever the box says.

::: cards
Q: Two stars are separated by angle θ. How far apart are their images at focal length f?
A: s = f θ, with θ in radians.
Q: What is the magnification of a telescope with objective focal length F₁ and eyepiece focal length F₂?
A: F₁ / F₂.
:::

## Focal ratio, and a limit you cannot beat

The **focal ratio** is $F = f/D$, written "f/8" for $F = 8$. It is the slimness of the light cone. A point source delivers light in proportion to $D^2$, however long the focus. An *extended* source, such as the glowing sky or a nebula, is spread over an area proportional to $f^2$, so its light per pixel goes as $D^2/f^2 = 1/F^2$. That is why photographers call low-$F$ lenses "fast".

::: math Why no telescope can make the sky brighter
Take a patch of sky of solid angle $\Omega$ (its area measured on the sky). A telescope of area $A$ collects light in proportion to the product $A\,\Omega$, called the **étendue**. Push that light through any set of lossless lenses and mirrors, and {@eq:magnification} says beams get narrower by $M$ while angles get larger by $M$. Area falls by $M^2$, solid angle rises by $M^2$, and

$$A_1\,\Omega_1 = A_2\,\Omega_2.$$

The étendue is conserved. So the light per unit area *per unit solid angle*, the **surface brightness**, cannot increase. Look at the Milky Way through any telescope ever made and each patch of it appears, at best, as bright as it does with your bare eye. It just looks *bigger*, and big faint things are easier to notice than small ones.

This is not an engineering limit. If optics could increase surface brightness, you could focus sunlight onto something until it was hotter than the Sun, and heat would flow from cold to hot by itself.
:::

Stars escape this limit because they are points: a telescope puts all the light from a larger area into the same tiny spot. So a larger telescope raises stars against the sky. This is why you can see stars in daylight through a telescope, and never a nebula.

::: cards
Q: Why can no telescope make a nebula look brighter per unit area than the naked eye sees it?
A: Étendue (area × solid angle) is conserved, so magnifying spreads the extra light over a proportionally larger apparent area.
Q: Why do stars, unlike nebulae, get brighter relative to the sky in a larger telescope?
A: They are unresolved points. All the collected light still goes into one spot, while the sky's surface brightness stays the same.
:::

::: problems
P: A 200 mm f/6 telescope is used with a 10 mm eyepiece. Find the focal length, magnification and exit pupil. Is the setup sensible?
S: $f = 6\times200 = 1200$ mm, $M = 1200/10 = 120$, and the exit pupil is $200/120 = 1.7$ mm. Yes: it lies between the limits of 29× and 400×.
P: A detector has 10 µm pixels. You want each pixel to cover 0.2″. What focal length do you need? If the telescope is 8 m across, what focal ratio is that?
S: From {@eq:platescale}, $f = 206{,}265 \times 10\,\text{µm}/0.2'' = 10.3$ m. The focal ratio is $10.3/8 = 1.29$. That is extremely fast, which is why wide-field cameras on large telescopes need such difficult optics. The Rubin Observatory works at f/1.23 with exactly these pixels.
P: Show that a spherical mirror of radius of curvature $R$ has focal length $R/2$ for rays near the axis.
S: Near the bottom, a sphere has height $z = R - \sqrt{R^2 - r^2} \approx r^2/2R$. Compare with the paraboloid $z = r^2/4f$. They match when $4f = 2R$, so $f = R/2$.
:::
