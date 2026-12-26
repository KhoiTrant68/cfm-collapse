"""One visual language for every figure in the two papers.

This module holds the choices that must be the same everywhere: fonts and sizes, what each colour
means, panel titles and direct labels.

Colours are Okabe-Ito, which stays legible in greyscale and for colour-blind
readers, and every role below keeps its colour across all figures: a reader who
learns "vermillion is what the model generated" in Figure 1 keeps that in the
appendix.

    from scripts.figures.figstyle import use_paper_style, COLORS, panel_title
"""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Okabe-Ito, fixed order.
OI = {
    "black": "#000000", "orange": "#E69F00", "sky": "#56B4E9",
    "green": "#009E73", "yellow": "#F0E442", "blue": "#0072B2",
    "vermillion": "#D55E00", "purple": "#CC79A7",
}

# What each colour *means*. Fixed for the whole paper.
COLORS = {
    "source": OI["sky"],          # x_0 ~ pi_0, where trajectories start
    "atom": OI["black"],          # training examples x^i
    "generated": OI["vermillion"],  # what the flow actually produces
    "reference": OI["blue"],      # the kernel reference law / true posterior
    "theory": OI["black"],        # a predicted value (drawn dashed)
    "path": "#6E6E6E",            # integrated trajectories
    "accent": OI["green"],        # a second measured series when one is not enough
}


# Print widths in inches. Draw every figure at the narrowest width it is printed at
# (\includegraphics[width=\textwidth] -> FULL_W), so that the font sizes below are the
# sizes on paper: 8 pt text next to 10 pt body text, as in NeurIPS/ICML/ICLR papers.
# ICLR and NeurIPS set a 5.5 in text block, TMLR 6.5 in. Drawn at 6.5 in, a full-width figure
# shrank by 0.85 in the conference layouts and its 7 pt floor printed at 5.9 pt; drawn at 5.5 in it
# prints at size there and is enlarged by 1.18 in TMLR (7 pt -> 8.3 pt).
FULL_W = 5.5      # ICLR/NeurIPS \textwidth; TMLR's 6.5 in scales the figure by 1.18

# Roles for the two-paper split: the exact field versus a trained network.
COLORS.update({"exact": OI["blue"], "learned": OI["vermillion"]})


# TrueType copies of a URW Helvetica clone, written by scripts/figures/make_tt_fonts.py: Nimbus Sans on lab09,
# TeX Gyre Heros (the same outlines, shipped with MiKTeX/TeX Live) elsewhere. FIGFONTS=<dir> points here.
# TrueType is needed for clean Type 42 embedding (the OpenType/CFF original is flagged by poppler).
TT_FONT_DIR = Path(os.environ.get("FIGFONTS", "/mnt/data/khoitm8/cache/fonts"))


def _register_tt_fonts() -> None:
    from matplotlib import font_manager
    if TT_FONT_DIR.is_dir():
        for f in sorted(TT_FONT_DIR.glob("*.ttf")):
            font_manager.fontManager.addfont(str(f))


def _cm_star() -> None:
    r"""Take \star from cmmi10 (slot 0x3F, as in TeX) instead of STIX.

    matplotlib's cm set has no entry for \star and falls back to STIXGeneral, which would put a
    second serif font into every figure that writes m^\star or v^\star.
    """
    from matplotlib import _mathtext_data
    _mathtext_data.latex_to_bakoma.setdefault(r"\star", ("cmmi10", 0x3F))


# No text below this size (points, at the drawn width, which is the printed width). Math sub- and
# superscripts are scaled from their base size by mathtext and stay smaller, as they do in the body.
MIN_FONT_PT = float(os.environ.get("FIG_MIN_PT", "7.0"))


def _floor_font_size() -> None:
    """Raise every font size below MIN_FONT_PT to it (labels, ticks, legends, annotations)."""
    from matplotlib.font_manager import FontProperties
    if getattr(FontProperties.set_size, "_floored", False):
        return
    orig = FontProperties.set_size

    def set_size(self, size):
        orig(self, size)
        if self._size < MIN_FONT_PT:
            self._size = MIN_FONT_PT

    set_size._floored = True
    FontProperties.set_size = set_size
    FontProperties.set_fontsize = set_size


def use_paper_style() -> None:
    """Apply the shared rcParams. Call once at the top of every figure script."""
    _register_tt_fonts()
    _cm_star()
    _floor_font_size()
    plt.rcParams.update({
        "figure.dpi": 150, "savefig.dpi": 300,
        "font.family": "sans-serif",
        "font.sans-serif": ["Nimbus Sans TT", "TeX Gyre Heros TT", "Helvetica", "Arial",
                            "Liberation Sans", "DejaVu Sans"],
        # Words in the sans text font, math in Computer Modern, as in the body of the papers and in
        # the TikZ figures. No STIX fallback: every math glyph comes from the cm set. Panel letters
        # are bold sans text (lead_text below), not $\mathbf{...}$, which cm would set in bold serif.
        "mathtext.fontset": "cm", "mathtext.fallback": "cm",
        "font.size": 8, "axes.titlesize": 8.5, "axes.titleweight": "normal",
        "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
        "legend.fontsize": 7, "legend.frameon": False, "legend.handlelength": 1.6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.8, "axes.edgecolor": "#333333", "axes.labelcolor": "#222222",
        "xtick.color": "#333333", "ytick.color": "#333333",
        "xtick.major.width": 0.8, "ytick.major.width": 0.8,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "xtick.minor.size": 1.5, "ytick.minor.size": 1.5,
        # No grid by default (figures4papers convention); a panel that needs reference lines draws
        # them explicitly with ax.axhline / ax.axvline.
        "axes.grid": False, "grid.color": "#e6e6e6", "grid.alpha": 1.0,
        "grid.linewidth": 0.5, "axes.axisbelow": True,
        "lines.linewidth": 1.6, "lines.markersize": 3.5,
        "axes.titlepad": 4.0, "axes.labelpad": 2.5,
        "figure.constrained_layout.use": False,
        "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def lead_text(target, x: float, y: float, letter: str, text: str = "", **kw):
    """'(a)  text' at (x, y): the letter in bold sans, the text in regular weight.

    ``target`` is an axis or a figure, and ``kw`` goes to both parts (``transform``, ``fontsize``,
    ``ha`` is ignored: the pair is left-aligned at x). Returns the letter's Text.
    """
    from matplotlib.text import Annotation
    kw.pop("ha", None)
    va = kw.pop("va", "bottom")
    kw["clip_on"] = False
    t1 = target.text(x, y, f"({letter})", fontweight="bold", ha="left", va=va, **kw)
    if text:
        kw.pop("transform", None)
        ann = Annotation("  " + text, xy=(1, 0), xycoords=t1, ha="left", va="bottom", **kw)
        target.add_artist(ann)
    return t1


def panel_title(ax, letter: str, text: str = "", **kw) -> None:
    """Left-aligned panel title with a bold letter: '(a)' bold, then plain text."""
    fs = kw.pop("fontsize", plt.rcParams["axes.titlesize"])
    pad = kw.pop("pad", plt.rcParams["axes.titlepad"])
    from matplotlib.transforms import offset_copy
    tr = offset_copy(ax.transAxes, fig=ax.figure, x=0, y=pad, units="points")
    lead_text(ax, 0.0, 1.0, letter, text, transform=tr, fontsize=fs, **kw)


def direct_label(ax, x, y, text: str, color: str, *, ha: str = "left", va: str = "center",
                 dx: float = 4.0, dy: float = 0.0, **kw):
    """Label a line at a data point in its own colour (instead of a legend)."""
    return ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points",
                       ha=ha, va=va, color=color, fontsize=kw.pop("fontsize", 7.5), **kw)


def style(ax) -> None:
    """Thin the spines and ticks of one axis."""
    ax.tick_params(length=2.5, width=0.8)
    for s in ("left", "bottom"):
        ax.spines[s].set_linewidth(0.8)


def panel_tag(ax, letter: str, dx: float = -0.04, dy: float = 1.06) -> None:
    """(a), (b), ... above the top-left corner of a panel."""
    ax.text(dx, dy, f"({letter})", transform=ax.transAxes, ha="left", va="bottom",
            fontsize=10.5, fontweight="bold")
