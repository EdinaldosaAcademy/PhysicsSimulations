"""Magnetotransport in graphite: the arm resistance ratio R_A / R_B vs B.

Run:  python3 src/magnetotransport.py
Out:  img/magnetotransport-ratio.png

Physics
-------
In the dissertation experiment a graphite device shaped like an "L" has
two perpendicular arms, A and B. At low field their resistances are
nearly equal (R_A/R_B ~ 1.16, the geometric ratio of the arms). Above
~20 T the ratio deviates: at 4 K it falls to ~0.90 near 55 T
(normalised Gamma ~ 0.78, about a 22% relative deviation), and the
effect weakens with temperature, returning near the reference at 150 K.

IMPORTANT — data provenance: the curves plotted here are APPROXIMATE
digitised readings from Table 4 of the dissertation (graphical reading,
not raw measured data). They are in data/magnetotransport-approx.csv
and are labelled approximate in the figure and in the CSV header.
They illustrate the effect for teaching/simulation; exact reproduction
needs the published LNCMI data. Do not present them as measured data.
"""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.style import apply_style, save, NAVY, GOLD, BLUE, RED  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main():
    apply_style()
    data = np.genfromtxt(ROOT / "data" / "magnetotransport-approx.csv",
                         delimiter=",", skip_header=4)
    B = data[:, 0]
    curves = {"4 K": (data[:, 1], BLUE), "50 K": (data[:, 4], GOLD), "150 K": (data[:, 6], RED)}
    fig, ax = plt.subplots(figsize=(8, 5))
    for label, (y, color) in curves.items():
        ax.plot(B, y, color=color, lw=2, label=label)
    ax.axhline(1.16, color=NAVY, lw=1, ls="--", label="low-field reference ≈ 1.16")
    ax.axvline(20, color="#9aa5b1", lw=1, ls=":")
    ax.annotate("deviation starts\nabove ~20 T", xy=(21, 0.95), fontsize=10)
    ax.set_xlabel("Magnetic field B (T)")
    ax.set_ylabel("Resistance ratio R_A / R_B")
    ax.set_title("Graphite 'L' device: arm ratio vs magnetic field\n(APPROXIMATE digitised curves — see data/)", fontsize=12)
    ax.set_xlim(0, 68)
    ax.legend(frameon=False, title="Temperature")
    ax.grid(color="#eef2f7")
    save(fig, "magnetotransport-ratio")


if __name__ == "__main__":
    main()
    print("OK magnetotransport")
