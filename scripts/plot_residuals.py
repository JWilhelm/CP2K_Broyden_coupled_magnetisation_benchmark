"""Density residual per SCF step, current CP2K master 0fa5e2d5b4 vs this PR, for two bcc Fe cases."""
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, MultipleLocator

repo = Path(sys.argv[1])
step_line = re.compile(r"^\s+(\d+)\s+(?:NoMix|Broy\.)/Diag\.\s+\S+\s+\S+\s+(\S+)\s+(-?\d+\.\d+)")


def residual_history(out_file):
    steps, residuals = [], []
    for line in out_file.read_text().splitlines():
        m = step_line.match(line)
        if m:
            steps.append(int(m.group(1)))
            residuals.append(float(m.group(2)))
    return steps, residuals


cases = [
    ("a", "Fe_bcc_k4_a0.2", "bcc Fe, 4x4x4 k-points", 20, "upper right", "residuals_bcc_Fe_k4.png"),
    ("b", "Fe_bcc_k2_a0.2", "bcc Fe, 2x2x2 k-points", 50, "upper right", "residuals_bcc_Fe_k2.png"),
]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
for label, case, title, step_spacing, legend_loc, png in cases:
    fig, ax = plt.subplots(figsize=(5.5, 3.6))
    for build, name, style in [("master0fa", "current CP2K master 0fa5e2d5b4", "-"),
                               ("broydenpr", "this PR", "--")]:
        steps, res = residual_history(repo / build / "fe" / case / "run.out")
        ax.semilogy(steps, res, style, color="black" if build == "master0fa" else "tab:red", lw=1.4, label=name)
    ax.set_xlabel("SCF step")
    ax.set_ylabel("density residual")
    ax.set_xlim(0, None)
    ax.axhline(1e-6, color="gray", lw=0.8, ls=":")
    ax.text(0.15 * ax.get_xlim()[1], 1.4e-6, "EPS_SCF", color="gray", fontsize=9)
    ax.xaxis.set_major_locator(MultipleLocator(step_spacing))
    ax.xaxis.set_minor_locator(MultipleLocator(step_spacing / 5))
    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=12))
    ax.set_ylim(1e-7, 1e3)
    ax.grid(True, which="major", color="0.85", lw=0.6)
    ax.set_title(title, fontsize=11)
    ax.legend(loc=legend_loc, frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1)
    ax.text(0.02, 0.97, f"({label})", transform=ax.transAxes, va="top", ha="left", fontsize=12)
    fig.tight_layout()
    fig.savefig(repo / "figures" / png, dpi=200)
    print(png, case)
