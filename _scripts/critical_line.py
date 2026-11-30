"""Regenerate the homepage plate with Python, NumPy, SciPy >=1.15 and Matplotlib."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from scipy.special import loggamma, zeta


def hardy_z(height):
    """NIST DLMF §25.10: Z(t) = exp(i theta(t)) zeta(1/2 + it)."""
    theta = np.imag(loggamma(0.25 + 0.5j * height)) - 0.5 * height * np.log(np.pi)
    values = np.exp(1j * theta) * zeta(0.5 + 1j * height)
    np.testing.assert_allclose(values.imag, 0, atol=1e-11)
    return values.real


def plot():
    heights = np.linspace(10, 28, 721)
    values = hardy_z(heights)
    crossings = np.where(np.signbit(values[1:]) != np.signbit(values[:-1]))[0]
    roots = [brentq(hardy_z, heights[i], heights[i + 1]) for i in crossings]
    # LMFDB, https://www.lmfdb.org/zeros/zeta/ (imaginary parts).
    reference = [14.134725141735, 21.022039638772, 25.010857580146]
    np.testing.assert_allclose(roots, reference, rtol=0, atol=2e-12)

    paper, ink, teal, vermilion = "#f4efdf", "#192d31", "#12685e", "#af4329"
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 12, "mathtext.fontset": "stix"}):
        fig, ax = plt.subplots(figsize=(6.4, 3.5), facecolor=paper)
        fig.subplots_adjust(left=0.095, right=0.965, bottom=0.20, top=0.93)
        ax.set_facecolor(paper)
        ax.set(xlim=(10, 28), ylim=(-2.25, 3.15), xticks=[10, 15, 20, 25, 28], yticks=[-2, -1, 0, 1, 2, 3])
        ax.tick_params(axis="both", which="major", colors=ink, length=0, pad=6)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.grid(axis="y", color="#c9c9b9", linewidth=0.65)
        ax.axhline(0, color=ink, lw=0.9, zorder=2)
        ax.plot(heights, values, color=teal, lw=2.4, solid_capstyle="round", zorder=3)
        ax.scatter(roots, np.zeros(len(roots)), s=50, color=vermilion, edgecolor=paper, linewidth=1.3, zorder=4)
        for root, offset in zip(roots, [13, -20, 13]):
            ax.annotate(f"{root:.3f}", (root, 0), xytext=(-4, offset),
                        textcoords="offset points", ha="right", color=vermilion, fontsize=12.5)
        ax.set_xlabel(r"Height $t$ on the critical line", color=ink, labelpad=7)
        ax.text(-0.07, 1.018, r"$Z(t)$", color=ink, transform=ax.transAxes, fontsize=14)
        out = Path(__file__).resolve().parents[1] / "assets/img/critical-line.png"
        fig.savefig(out, dpi=200, facecolor=paper)
        plt.close(fig)
        print("Computed heights:", ", ".join(f"{root:.12f}" for root in roots))


if __name__ == "__main__":
    plot()
