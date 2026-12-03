"""Paper B only: the colour and line roles shared by its figures (on top of figstyle.py, which paper A also uses).

Style guide (figure audit of 2026-12-03, docs/review/figures_audit_2026-12-03_paperB.md, "Cross-figure
consistency"):

  * colour = which field produced the thing: vermillion the network D_theta, blue the exact field m*,
    black a training (reference) image;
  * line style = reference set of the exact field: solid seen (training images), dashed unseen (as many
    images the model never saw), with filled markers for seen and hollow markers for unseen;
  * grey = the paired seen-minus-unseen difference (a grey 95% band around a dark line, zero line in grey);
  * for curves of the seen/unseen test that are not tied to one field (=L, landing), seen is black and
    unseen mid-grey, so the encoding survives greyscale print and every colour-vision deficiency;
  * x-axis names: "swap level s" when the x-variable is the swap level, "noise level sigma" otherwise;
  * no "choice"/"chosen" wording in titles, labels or legends: "=L", "landing", "swap level s".

    from scripts.figures.figstyle_paperB import ROLE, SEEN, UNSEEN, DIFF, seen_kw, unseen_kw, swap_axis
"""
from __future__ import annotations

import numpy as np

from scripts.figures.figstyle import COLORS, OI

# What each colour means in paper B.
ROLE = {
    "network": OI["vermillion"],   # D_theta, the trained denoiser
    "exact": OI["blue"],           # m*, the exact field (posterior mean over the reference images)
    "image": OI["black"],          # a training / reference image
}
assert ROLE["network"] == COLORS["learned"] and ROLE["exact"] == COLORS["exact"]

SEEN = "#000000"        # seen arm (training images)
UNSEEN = "#7a7a7a"      # unseen arm (held-out images)
DIFF = "#333333"        # paired difference: line
BAND = "#cfcfcf"        # paired difference: 95% band
ZERO = "#9a9a9a"        # zero / reference rules
NEUTRAL_FRAME = "#c4c4c4"

LW, MS = 1.2, 3.0
SWAP_LEVELS = (5.0, 2.0, 1.0, 0.5, 0.2, 0.1, 0.05, 0.02)


def seen_kw(color: str = SEEN, marker: str = "o", lw: float = LW, ms: float = MS) -> dict:
    return dict(color=color, ls="-", lw=lw, marker=marker, ms=ms, mfc=color, mec=color, mew=0.8)


def unseen_kw(color: str = UNSEEN, marker: str = "o", lw: float = LW, ms: float = MS) -> dict:
    return dict(color=color, ls=(0, (3.2, 1.6)), lw=lw, marker=marker, ms=ms, mfc="white", mec=color, mew=0.9)


def swap_axis(ax, label: bool = True, ticks=(5, 1, 0.1), lim=(7.0, 0.014)) -> None:
    """Log swap-level axis, decreasing to the right (sampling runs left to right)."""
    ax.set_xscale("log")
    ax.set_xlim(*lim)
    ax.set_xticks(list(ticks))
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    ax.minorticks_off()
    if label:
        ax.set_xlabel("swap level $s$")


def assert_close(name: str, got, want, tol: float = 5e-4) -> None:
    """Plotted value == value printed in the paper (to its last digit)."""
    got = np.asarray(got, float)
    want = np.asarray(want, float)
    if got.shape != want.shape or np.any(np.abs(got - want) > tol):
        raise AssertionError(f"{name}: plotted {got.tolist()} != paper {want.tolist()}")
