"""Check a finished figure PDF for text that collides with other text or with drawn marks.

figcheck.py checks matplotlib figures through their artists; it cannot see TikZ figures, and it
trusts matplotlib's text extents. This check works on the PDF itself, so it covers both:

  1. text on text: the word boxes that pdftotext reports (pdftotext -bbox-layout), shrunk by a
     margin, may not intersect unless the two words are neighbours on one line;
  2. text on marks: the page is rendered without its text (Ghostscript -dFILTERTEXT); inside each
     word box the rendering must be a flat colour (a panel fill, a tile, white), so a line, marker
     or edge that crosses a word shows up as pixels far from the box's median colour;
  3. text off the page.

  PYTHONPATH=. python -m scripts.figures.pdf_textcheck paper_theory/figures/*.pdf
  PYTHONPATH=. python -m scripts.figures.pdf_textcheck --figures-only submit/pdf/A_icml.pdf

Exit status 1 if any file has a hit. --png DIR writes each hit file with the hits outlined.
Words inside raster images (the image tiles) are never reported: an image tile has no text.
Text deliberately set on marks (a percentage inside its own bar) can be listed with --allow,
as a regular expression matched against the word.
"""
from __future__ import annotations

import argparse
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

DPI = 300
SHRINK_Y = 0.22      # fraction of the word height removed at top and bottom (font boxes include
                     # ascender/descender space that real glyphs rarely fill)
SHRINK_X = 0.4       # pt removed at left and right
INK_DELTA = 90       # summed |RGB| distance from the box median that counts as a foreign mark
INK_FRAC = 0.035     # fraction of such pixels in a word box that counts as a hit
MIN_FOREIGN_PX = 6   # and at least this many pixels (at 300 dpi)

MINUS_RE = re.compile("[¡−]")
ACCENTS = set("^~¹∙b´`¨˙ˆ˜")
WORD_RE = re.compile(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
PAGE_RE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', re.S)
LINE_RE = re.compile(r'<line[^>]*>(.*?)</line>', re.S)


def words_by_page(pdf: Path, first: int | None, last: int | None):
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "w.html"
        cmd = ["pdftotext", "-bbox-layout"]
        if first:
            cmd += ["-f", str(first)]
        if last:
            cmd += ["-l", str(last)]
        subprocess.run(cmd + [str(pdf), str(out)], check=True)
        text = out.read_text(errors="replace")
    pages = []
    for pm in PAGE_RE.finditer(text):
        W, H, body = float(pm.group(1)), float(pm.group(2)), pm.group(3)
        words = []
        for li, lm in enumerate(LINE_RE.finditer(body)):
            for wi, wm in enumerate(WORD_RE.finditer(lm.group(1))):
                x0, y0, x1, y1 = map(float, wm.groups()[:4])
                words.append(dict(box=(x0, y0, x1, y1), text=html.unescape(wm.group(5)),
                                  line=li, idx=wi))
        pages.append((W, H, words))
    return pages


def render_textless(pdf: Path, page: int, td: Path) -> np.ndarray:
    out = td / f"p{page}.png"
    subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-dFILTERTEXT",
                    "-dMaxBitmap=10000",  # gs 9.55 filters no text on a page small enough to skip banding
                    "-sDEVICE=png16m", f"-r{DPI}", f"-dFirstPage={page}", f"-dLastPage={page}",
                    "-dTextAlphaBits=1", "-dGraphicsAlphaBits=4",
                    f"-sOutputFile={out}", str(pdf)], check=True)
    return np.asarray(Image.open(out).convert("RGB")).astype(int)


def shrunk(b):
    x0, y0, x1, y1 = b
    h = y1 - y0
    return (x0 + SHRINK_X, y0 + SHRINK_Y * h, x1 - SHRINK_X, y1 - SHRINK_Y * h)


def inter(a, b):
    return max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))


def figure_regions(img):
    """Boxes (pt) of the drawn regions of a page: the non-white pixels of the textless rendering,
    dilated by 6 pt, as connected pieces at least 0.6 in wide and tall. On a page of a paper these
    are the figures; rules, fraction bars and table lines stay below the size."""
    from scipy import ndimage
    ink = np.abs(img - 255).sum(axis=2) > 30
    grown = ndimage.binary_dilation(ink, iterations=int(6 * DPI / 72))
    lab, _ = ndimage.label(grown)
    s = 72.0 / DPI
    out = []
    for sl in ndimage.find_objects(lab):
        h, w = sl[0].stop - sl[0].start, sl[1].stop - sl[1].start
        if h > 0.6 * DPI and w > 0.6 * DPI:
            out.append((sl[1].start * s, sl[0].start * s, sl[1].stop * s, sl[0].stop * s))
    return out


def inside(b, regions):
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    return any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in regions)


def check_page(W, H, words, img, allow, figures_only=False):
    hits = []
    if figures_only:
        regions = figure_regions(img)
        words = [w for w in words if inside(w["box"], regions)]
    sb = [shrunk(w["box"]) for w in words]
    # 1. text on text
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            a, b = words[i], words[j]
            if a["line"] == b["line"] and abs(a["idx"] - b["idx"]) == 1:
                continue
            ar = inter(sb[i], sb[j])
            if ar <= 0:
                continue
            # a math accent or a stacked script (the hat of \hat X, the tilde of \tilde D) is a
            # one-glyph word set over its base by design
            if min(len(a["text"]), len(b["text"])) == 1 and (
                    a["text"] in ACCENTS or b["text"] in ACCENTS):
                continue
            small = min((sb[k][2] - sb[k][0]) * (sb[k][3] - sb[k][1]) for k in (i, j))
            if small > 0 and ar / small > 0.08:
                hits.append(("text/text", a["text"] + " | " + b["text"], a["box"], b["box"]))
    # 2. text on marks, 3. off page
    s = DPI / 72.0
    for w, b in zip(words, sb):
        x0, y0, x1, y1 = w["box"]
        if w["text"] in ("¡", "−"):  # a rule-drawn minus, with no reliable box
            continue
        if x0 < -1.0 or y0 < -1.0 or x1 > W + 1.0 or y1 > H + 1.0:
            hits.append(("off page", w["text"], w["box"], None))
            continue
        if allow and allow.search(w["text"]):
            continue
        # matplotlib draws the minus of mathtext and fraction bars as filled rules, not glyphs, so
        # they stay in the textless rendering; pdftotext reports that minus as "¡"
        if MINUS_RE.search(w["text"]):
            continue
        X0, Y0, X1, Y1 = (int(round(v * s)) for v in b)
        if X1 - X0 < 3 or Y1 - Y0 < 3:
            continue
        patch = img[Y0:Y1, X0:X1].reshape(-1, 3)
        med = np.median(patch, axis=0)
        far = np.abs(patch - med).sum(axis=1) > INK_DELTA
        n = int(far.sum())
        if n >= MIN_FOREIGN_PX and n / len(patch) > INK_FRAC:
            hits.append(("text/mark", f"{w['text']} ({100 * n / len(patch):.0f}% foreign px)",
                         w["box"], None))
    return hits


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("pdfs", nargs="+", type=Path)
    ap.add_argument("--pages", help="first-last (default: all)")
    ap.add_argument("--allow", help="regex of words allowed on marks")
    ap.add_argument("--figures-only", action="store_true",
                    help="on pages of a paper: check only the words inside drawn figure regions")
    ap.add_argument("--png", type=Path, help="write marked-up PNGs of the pages with hits here")
    a = ap.parse_args(argv)
    first = last = None
    if a.pages:
        first, last = (int(v) for v in a.pages.split("-"))
    allow = re.compile(a.allow) if a.allow else None
    bad = 0
    for pdf in a.pdfs:
        pages = words_by_page(pdf, first, last)
        nh = 0
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            for k, (W, H, words) in enumerate(pages):
                pno = (first or 1) + k
                if not words:
                    continue
                img = render_textless(pdf, pno, td)
                hits = check_page(W, H, words, img, allow, a.figures_only)
                for kind, txt, b1, b2 in hits:
                    print(f"{pdf}:{pno}: {kind}: {txt}  at ({b1[0]:.0f},{b1[1]:.0f})")
                nh += len(hits)
                if hits and a.png:
                    a.png.mkdir(parents=True, exist_ok=True)
                    subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", "-f", str(pno),
                                    "-l", str(pno), str(pdf), str(td / "v")], check=True)
                    im = Image.open(td / "v.png").convert("RGB")
                    d = ImageDraw.Draw(im)
                    f = 150 / 72
                    for _, _, b1, b2 in hits:
                        for bb in (b1, b2):
                            if bb:
                                d.rectangle([bb[0] * f, bb[1] * f, bb[2] * f, bb[3] * f],
                                            outline=(255, 0, 0), width=2)
                    im.save(a.png / f"{pdf.stem}_p{pno}.png")
        print(f"== {pdf}: {'OK' if nh == 0 else f'{nh} hit(s)'}")
        bad += nh > 0
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
