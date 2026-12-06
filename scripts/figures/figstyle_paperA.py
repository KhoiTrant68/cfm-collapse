"""Figure style of this paper: the shared figstyle plus the roles of the 2026-12-03 audit.

    from figstyle_paperA import use_paper_style, COLORS, ATOM_FILL, B_RAMP, LW, ...

Only this paper's figure scripts import this module; scripts/figures/figstyle.py stays as it is. What it adds (docs/review/figures_audit_2026-12-03_paperA.md, cross-figure section):

* Colour roles, one meaning each across the paper:
    vermillion           a blend / off-support endpoint (and only that);
    blue (#0072B2)       the exact field;
    black / greys        training atoms, baselines, theory and reference lines;
    ATOM_FILL            identities of the three atoms a_1, a_2, a_3 in basin maps, a trio that is
                         validated together with the blend colour (below);
    B_RAMP               ordered parameters (B, w, ...): one-hue light-to-dark ramp, never categorical.
  No good/bad status colours (no green tick, no red cross).
* Validation with the dataviz skill's scripts/validate_palette.js (run 2026-12-03, light mode):
    ATOM_FILL + blend, "#4d9cc9,#66b566,#7262da,#D55E00" --pairs all:
        CVD worst 9.1 (deutan, PASS >= 8), normal-vision worst 16.1 (PASS >= 15), band and chroma PASS;
    B_RAMP "#56B4E9,#0072B2,#003a5c" --ordinal: monotone, gaps >= 0.06, light end 2.25:1, PASS.
  The two blend classes of a basin map (centre, edge midpoint) share the vermillion hue and differ
  by texture (hatching), so no second vermillion tint has to pass the gates.
* Line widths (pt): data 1.5, theory/reference 1.0 (dashed black), axes 0.8, schematic arrows 1.1.
* Font: the Helvetica clone of figstyle (Nimbus Sans / TeX Gyre Heros, same outlines); the TikZ
  figures of this paper use TeX Gyre Heros through \\figsf in paper_theory/main.tex, so text in the
  matplotlib and TikZ figures is one face.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt

# The scripts are run both as files (scripts/figures on sys.path) and as modules (repo root on it).
try:
    from scripts.figures import figstyle as _fs
except ImportError:  # pragma: no cover
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import figstyle as _fs

FULL_W = _fs.FULL_W
HALF_W = _fs.HALF_W
OI = dict(_fs.OI)
lead_text = _fs.lead_text
panel_title = _fs.panel_title
style = _fs.style

BLEND = OI["vermillion"]
EXACT = OI["blue"]
INK = "#1a1a1a"
GREY = "#555555"
LIGHT_GREY = "#9a9a9a"

COLORS = dict(_fs.COLORS)
COLORS.update({"blend": BLEND, "exact": EXACT, "ink": INK, "grey": GREY})

# a_1, a_2, a_3 (validated as a set with BLEND, see the module docstring)
ATOM_FILL = ("#4d9cc9", "#66b566", "#7262da")
# ordered parameters, light to dark (validated with --ordinal)
B_RAMP = ("#56B4E9", "#0072B2", "#003a5c")
# sequential ramp for a probability of a blend (Fig. signed and the phase diagram share it)
BLEND_RAMP = ("#fbe3d1", "#f4a46c", BLEND, "#8c3a00")

LW = {"data": 1.5, "theory": 1.0, "axes": 0.8, "arrow": 1.1, "thin": 0.6}
TITLE_PT = 8.0            # panel titles ("(a)  text"), the same in every figure
MIN_MARKER_PT = 3.0       # marker diameter in points (8 px^2 area at 150 dpi is about 2.9 pt)


def use_paper_style() -> None:
    """figstyle's rcParams with this paper's line widths."""
    _fs.use_paper_style()
    plt.rcParams.update({"lines.linewidth": LW["data"], "axes.linewidth": LW["axes"],
                         # panel titles 8 pt (bold letter, regular text), as every panel of this paper
                         "axes.titlesize": TITLE_PT, "legend.fontsize": 7})


def direct_label(ax, x, y, text: str, color: str = INK, **kw):
    """figstyle.direct_label at 7 pt in ink by default (text wears ink, the mark carries the hue)."""
    kw.setdefault("fontsize", 7)
    return _fs.direct_label(ax, x, y, text, color, **kw)


def assert_inside_canvas(fig, tol: float = 1e-6) -> None:
    """Every axes of a fixed-canvas figure must lie inside [0, 1] x [0, 1] figure coordinates."""
    for ax in fig.axes:
        p = ax.get_position()
        assert p.x0 >= -tol and p.y0 >= -tol and p.x1 <= 1 + tol and p.y1 <= 1 + tol, \
            f"axes outside the canvas: {p}"
