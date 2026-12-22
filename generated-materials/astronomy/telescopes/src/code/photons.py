"""How many photons does a star send us?"""
import numpy as np
h = 6.626e-34                                   # Planck's constant, J s

def photon_rate(mag, D, band=0.16, F0=3640e-26, throughput=1.0):
    """Photons per second from a star of magnitude `mag` into a telescope of diameter D (m).
    F0 is the flux of a magnitude-0 star in W/m^2/Hz (V band); band is (width)/(wavelength)."""
    flux = F0 * 10 ** (-0.4 * mag)              # W per m^2 per Hz
    per_area = flux * band / h                  # photons per second per m^2
    return throughput * per_area * np.pi * D**2 / 4

if __name__ == "__main__":
    eye = 0.007                                 # a dark-adapted pupil, 7 mm
    for name, m in [("Vega", 0), ("faintest naked-eye star", 6),
                    ("brightest quasar, 3C 273", 12.9), ("Hubble-deep-field galaxy", 29)]:
        print(f"{name:26s} m={m:<5}  eye {photon_rate(m, eye):9.2g}/s   "
              f"2.4 m {photon_rate(m, 2.4):9.2g}/s   39 m {photon_rate(m, 39):9.2g}/s")
