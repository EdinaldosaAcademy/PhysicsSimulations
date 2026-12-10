"""Hall effect: classical and two-band (multiband) Hall resistance.

Run:  python3 src/hall_effect.py
Out:  img/hall-effect.png, img/hall-two-band.png

Physics
-------
A current I along x in a magnetic field B along z deflects carriers
sideways (Lorentz force). Charge piles up on one side until the Hall
electric field balances it, giving a transverse voltage

    V_H = I * B / (n * e * d)          (single carrier type)

so R_xy = V_H / I = B / (n*e*d) is linear in B, and its sign tells
whether the carriers are electrons (negative) or holes (positive).

With two carrier types (electrons + holes, as in graphite) R_xy(B)
is no longer linear: it bends and can even change sign with B.
That curvature is the fingerprint of multiband transport, and it is
why a single-band Hall analysis fails for graphite.
"""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.style import apply_style, save, NAVY, GOLD, BLUE, RED  # noqa: E402

E_CHARGE = 1.602e-19  # C


def single_carrier():
    """R_xy vs B for electrons and holes; Hall voltage vs carrier density."""
    apply_style()
    B = np.linspace(0, 10, 200)  # tesla
    d = 100e-9                   # sample thickness, m
    n = 1e24                     # carriers per m^3
    rxy_e = -B / (n * E_CHARGE * d)   # electrons, ohms
    rxy_h = +B / (n * E_CHARGE * d)   # holes, ohms

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.2))
    ax1.plot(B, rxy_e, color=BLUE, lw=2, label="electrons")
    ax1.plot(B, rxy_h, color=RED, lw=2, label="holes")
    ax1.set_xlabel("Magnetic field B (T)")
    ax1.set_ylabel("Hall resistance R_xy (Ω)")
    ax1.set_title("Single carrier: R_xy is linear in B")
    ax1.legend(frameon=False)
    ax1.grid(color="#eef2f7")

    n_range = np.logspace(22, 26, 200)
    vh = 1e-3 * 5 / (n_range * E_CHARGE * d)  # I=1 mA, B=5 T
    ax2.plot(n_range, vh * 1e3, color=NAVY, lw=2)
    ax2.set_xscale("log")
    ax2.set_yscale("log")
    ax2.set_xlabel("Carrier density n (m$^{-3}$)")
    ax2.set_ylabel("Hall voltage V_H (mV)")
    ax2.set_title("V_H falls as 1/n (I = 1 mA, B = 5 T)")
    ax2.grid(color="#eef2f7")
    fig.tight_layout()
    save(fig, "hall-effect")


def two_band():
    """Two-band Hall resistance: curvature and sign change.

    Conductivity tensor for carrier i: sigma_xx_i = n_i e mu_i / (1 + (mu_i B)^2),
    sigma_xy_i = +/- n_i e mu_i^2 B / (1 + (mu_i B)^2)  (+ holes, - electrons).
    R_xy = sigma_xy / (sigma_xx^2 + sigma_xy^2), summed over carriers.
    """
    apply_style()
    B = np.linspace(0, 60, 400)
    # Graphite-like: compensated-ish, electrons slightly more mobile.
    n_e, mu_e = 3.0e24, 0.35   # m^-3, m^2/(V s)
    n_h, mu_h = 2.6e24, 0.22
    d = 100e-9
    sxx = (n_e * E_CHARGE * mu_e / (1 + (mu_e * B) ** 2)
           + n_h * E_CHARGE * mu_h / (1 + (mu_h * B) ** 2))
    sxy = (-n_e * E_CHARGE * mu_e**2 * B / (1 + (mu_e * B) ** 2)
           + n_h * E_CHARGE * mu_h**2 * B / (1 + (mu_h * B) ** 2))
    rxy = sxy / (sxx**2 + sxy**2) / d

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(B, rxy, color=NAVY, lw=2)
    ax.axhline(0, color="#9aa5b1", lw=0.8)
    ax.set_xlabel("Magnetic field B (T)")
    ax.set_ylabel("Hall resistance R_xy (Ω)")
    ax.set_title("Two-band Hall effect: R_xy bends and changes sign —\nthe fingerprint of multiband transport in graphite")
    ax.grid(color="#eef2f7")
    ax.annotate("electrons dominate\nat high B", xy=(45, rxy[300]), xytext=(28, rxy[300] * 0.4),
                arrowprops=dict(arrowstyle="->", color=NAVY), fontsize=10)
    save(fig, "hall-two-band")


if __name__ == "__main__":
    single_carrier()
    two_band()
    print("OK hall_effect")
