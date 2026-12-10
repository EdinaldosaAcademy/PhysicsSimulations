"""Animation: charge carriers drifting in crossed E and B fields.

Run:  python3 src/hall_animation.py
Out:  img/hall-animation.gif

A charge moving with velocity v in a magnetic field B feels the Lorentz
force q * v x B, so its trajectory bends into a circle (cyclotron motion).
With an electric field along x added, the guiding centre drifts sideways
-- the E x B drift -- and charge piles up on one side of the sample.
That pile-up is the Hall voltage. The animation shows electrons (blue)
and holes (red) curving in opposite senses.
"""
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common.style import apply_style, NAVY, BLUE, RED  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def trajectory(q, n=400, dt=0.02):
    """Circular motion of a charge in B (out of page), plus drift along +x."""
    omega = q * 1.0  # cyclotron frequency, sign follows charge
    t = np.arange(n) * dt
    x = 0.15 * t + 0.35 * np.sin(omega * t)
    y = 0.35 * (1 - np.cos(omega * t))
    return x, y


def main():
    apply_style()
    xe, ye = trajectory(-1)
    xh, yh = trajectory(+1)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.set_xlim(0, 6)
    ax.set_ylim(-0.2, 1.4)
    ax.set_xlabel("x — current direction")
    ax.set_ylabel("y — Hall direction")
    ax.set_title("Hall effect: electrons and holes curve in opposite senses\n(B out of the page, E along +x)")
    ax.grid(color="#eef2f7")
    (le,) = ax.plot([], [], color=BLUE, lw=1.5, label="electrons")
    (lh,) = ax.plot([], [], color=RED, lw=1.5, label="holes")
    pe, = ax.plot([], [], "o", color=BLUE, ms=7)
    ph, = ax.plot([], [], "o", color=RED, ms=7)
    ax.legend(frameon=False, loc="upper right")

    def update(i):
        i = max(i, 2)
        le.set_data(xe[:i], ye[:i])
        lh.set_data(xh[:i], yh[:i])
        pe.set_data([xe[i - 1]], [ye[i - 1]])
        ph.set_data([xh[i - 1]], [yh[i - 1]])
        return le, lh, pe, ph

    anim = FuncAnimation(fig, update, frames=len(xe), interval=30, blit=True)
    out = ROOT / "img" / "hall-animation.gif"
    anim.save(out, writer=PillowWriter(fps=30))
    plt.close(fig)
    print(f"img/hall-animation.gif  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
    print("OK hall_animation")
