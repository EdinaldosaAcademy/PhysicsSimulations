"""Graphite / graphene: honeycomb lattice and tight-binding band structure.

Run:  python3 src/graphite_honeycomb.py
Out:  img/graphite-honeycomb.png, img/graphene-bands.png

Physics
-------
Graphite is made of graphene sheets: carbon atoms on a honeycomb lattice
(two sublattices A and B, nearest-neighbour distance a = 1.42 A).
Nearest-neighbour tight binding with hopping t ~ 2.8 eV gives

    E(k) = +/- t * sqrt(3 + 2*cos(sqrt(3)*k_y*a)
                        + 4*cos(sqrt(3)/2 * k_y*a) * cos(3/2 * k_x*a))

The two bands touch at the Dirac points K and K' -- that is why graphene
is a zero-gap semimetal, and why graphite's in-plane transport is so
different from its out-of-plane transport.
"""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.style import apply_style, save, NAVY, GOLD, BLUE  # noqa: E402

A = 1.42   # C-C distance, angstrom
T = 2.8    # hopping, eV


def honeycomb_lattice():
    """Draw the honeycomb lattice with A/B sublattices."""
    apply_style()
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Graphene honeycomb lattice — sublattices A (gold) and B (blue)")

    # Honeycomb: rows of hexagons. Atom positions from the lattice vectors.
    a1 = np.array([np.sqrt(3) * A, 0.0])
    a2 = np.array([np.sqrt(3) / 2 * A, 3 / 2 * A])
    delta = np.array([0.0, A])  # B atom relative to A in the same cell
    pts_a, pts_b = [], []
    for i in range(-2, 4):
        for j in range(-1, 4):
            base = i * a1 + j * a2
            pts_a.append(base)
            pts_b.append(base + delta)
    pts_a = np.array(pts_a)
    pts_b = np.array(pts_b)
    # Bonds: each A atom connects to its 3 nearest B neighbours.
    for p in pts_a:
        for q in pts_b:
            if abs(np.linalg.norm(p - q) - A) < 0.05:
                ax.plot([p[0], q[0]], [p[1], q[1]], color="#9aa5b1", lw=1.2, zorder=1)
    ax.scatter(pts_a[:, 0], pts_a[:, 1], s=180, c=GOLD, edgecolors=NAVY, zorder=3, label="A")
    ax.scatter(pts_b[:, 0], pts_b[:, 1], s=180, c=BLUE, edgecolors=NAVY, zorder=3, label="B")
    ax.legend(loc="upper right", frameon=False)
    ax.set_xlim(-1, 12)
    ax.set_ylim(-2, 11)
    ax.annotate("a = 1.42 Å", xy=(0, -1.2), fontsize=11)
    save(fig, "graphite-honeycomb")


def band_structure():
    """Tight-binding bands along Gamma - K - M - Gamma."""
    apply_style()
    # High-symmetry points in units of 1/a.
    gamma = np.array([0.0, 0.0])
    K = np.array([2 * np.pi / (3 * A), 2 * np.pi / (3 * np.sqrt(3) * A)])
    M = np.array([np.pi / A, np.pi / (np.sqrt(3) * A)])
    segments = [(gamma, K, "Γ"), (K, M, "K"), (M, gamma, "M")]
    xs, e_plus, e_minus, ticks, labels = [], [], [], [0.0], ["Γ"]
    x = 0.0
    for p0, p1, _ in segments:
        n = 120
        for s in np.linspace(0, 1, n):
            k = p0 + s * (p1 - p0)
            kx, ky = k
            f = np.sqrt(3 + 2 * np.cos(np.sqrt(3) * ky * A)
                        + 4 * np.cos(np.sqrt(3) / 2 * ky * A) * np.cos(3 / 2 * kx * A))
            xs.append(x + s * np.linalg.norm(p1 - p0))
            e_plus.append(T * f)
            e_minus.append(-T * f)
        x += np.linalg.norm(p1 - p0)
        ticks.append(x)
        labels.append({"Γ": "Γ", "K": "K", "M": "M"}[segments[len(ticks) - 2][2]] if len(ticks) <= 3 else "Γ")
    labels = ["Γ", "K", "M", "Γ"]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(xs, e_plus, color=BLUE, lw=2, label="conduction (π*)")
    ax.plot(xs, e_minus, color=GOLD, lw=2, label="valence (π)")
    ax.axhline(0, color=NAVY, lw=0.8, ls="--")
    for t in ticks:
        ax.axvline(t, color="#d0d7de", lw=0.8)
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels)
    ax.set_xlim(0, xs[-1])
    ax.set_ylabel("Energy (eV)")
    ax.set_title("Graphene tight-binding bands — the bands touch at K (Dirac point)")
    ax.legend(frameon=False, loc="upper right")
    ax.grid(axis="y", color="#eef2f7")
    save(fig, "graphene-bands")


if __name__ == "__main__":
    honeycomb_lattice()
    band_structure()
    print("OK graphite_honeycomb")
