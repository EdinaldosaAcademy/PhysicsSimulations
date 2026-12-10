"""Shared style for PhysicsSimulations figures.

Same visual identity as the dissertation figure scripts:
clean white background, navy text, gold/blue accents.
"""
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
NAVY = "#2c3e50"
DARK = "#1f3864"
GOLD = "#eab308"
BLUE = "#2563eb"
LIGHT_BLUE = "#a8d0f0"
RED = "#c0392b"


def apply_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.edgecolor": NAVY,
        "axes.labelcolor": NAVY,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "xtick.color": NAVY,
        "ytick.color": NAVY,
        "text.color": NAVY,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })


def save(fig, name):
    """Save figure to img/<name>.png at dpi=200."""
    p = ROOT / "img" / f"{name}.png"
    p.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p, dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"img/{name}.png  {p.stat().st_size} bytes")
