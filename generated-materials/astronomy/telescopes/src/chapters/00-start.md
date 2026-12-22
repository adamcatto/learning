---
id: start
n: -
part: Before you begin
title: How to read this booklet
lede: Fifteen chapters, four parts, one idea at a time. Read them in order the first time.
---

A telescope is a machine for answering questions about things you can never touch. Everything we know about stars, galaxies and the age of the universe came down a tube of some kind as a trickle of light. This booklet explains how that trickle is caught, sharpened, recorded and turned into knowledge.

The path has four parts. **Seeing** builds a telescope out of lenses and mirrors, using only rays. **Waves** replaces rays with waves, which explains why size sets sharpness, what a flawed mirror does and how to undo the atmosphere. **Measuring** turns light into numbers with error bars. **The frontier** covers radio dishes, X-ray mirrors, telescopes as wide as the planet, and the hunt for other Earths.

## What you need

School algebra, and some patience with symbols. Where calculus appears, read $\int$ as "add up all the little pieces" and you will lose nothing. Complex numbers and Fourier transforms are built from scratch in {@ch:diffraction}, because so much depends on them.

## How the pages work

- The main column tells the whole story. If you read nothing else, read that.
- Notes in the margin add numbers, warnings and history.^[Like this one. On a phone they appear in the text, indented.]
- Grey boxes hold derivations. Skip them on a first pass; come back when you want to know *why*.
- Pink boxes state an idea worth memorising.
- Listings are complete Python programs. The output under each one is what the program really printed when the booklet was built. They need `numpy`, and a few need `scipy`. The files are in the `src/code` folder next to this booklet.
- In the web edition many figures are live: move the sliders. In the printed edition the same figure shows several settings side by side.
- **Recall cards** interrupt the text soon after each idea, and **problems** end each chapter. In print, the cards wait at the end of the chapter. They look trivial. They are not: trying to recall an answer, failing, and trying again a few days later is among the most reliable ways known to remember something. The web edition schedules them for you.

## Units you will meet

| Quantity | Unit | Feel for it |
|---|---|---|
| Angle | degree (°) | your little finger at arm's length |
| | arcminute (′) = 1/60 ° | the finest detail a good eye sees |
| | arcsecond (″) = 1/60 ′ | a coin seen from 4 km |
| | milliarcsecond (mas) | a person on the Moon seen from Earth |
| | microarcsecond (µas) | the thickness of a coin on the Moon |
| Wavelength | nanometre (nm), micrometre (µm) | green light is 550 nm, or 0.55 µm |
| Distance | light year, parsec (3.26 light years) | the nearest star is 1.3 parsecs away |

One conversion does most of the work in astronomy: **1 radian = 206,265 arcseconds**. A small angle in radians is simply width divided by distance, so an object of width $w$ at distance $d$ spans

$$\theta \approx \frac{w}{d}\ \text{radians} = 206{,}265\,\frac{w}{d}\ \text{arcseconds}.$$ {#eq:small-angle}

You will use {@eq:small-angle} on nearly every page.
