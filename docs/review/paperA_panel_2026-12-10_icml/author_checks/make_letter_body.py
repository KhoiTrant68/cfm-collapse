"""Regenerate letter_body.tex from ../revision_response.md.

pandoc gives the letter's two four-column tables `llll` columns, which run off the page; this
script gives them wrapped paragraph columns instead. Run in this folder:
    python3 make_letter_body.py
"""
import subprocess, sys

src = "../revision_response.md"
tex = subprocess.run(["pandoc", "-f", "gfm", "-t", "latex", "--shift-heading-level-by=1", src],
                     check=True, capture_output=True, text=True).stdout
col = lambda w: r">{\raggedright\arraybackslash}p{" + w + r"\linewidth}"
spec = "{@{}" + col("0.16") + col("0.09") + col("0.53") + col("0.11") + "@{}}"
old = r"\begin{longtable}[]{@{}llll@{}}"
n = tex.count(old)
if n != 2:
    sys.exit(f"expected 2 four-column tables, found {n}")
tex = tex.replace(old, r"\begin{longtable}[]" + spec)
open("letter_body.tex", "w", encoding="utf-8").write(tex)
print("letter_body.tex written")
