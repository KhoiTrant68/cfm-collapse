"""Numbering concordance between paper A's conference submission and its extended version.

The conference submission (paper_theory/main_conf.tex, built as A_icml_conf / A_iclr_conf) and the
extended version in its supplementary material (paper_theory/main.tex, built as A_icml / A_iclr)
share their labels but number several appendix results, figures and tables differently. This script
reads the label numbers that submit/build.py keeps in submit/aux/<target>.aux and

  * writes a concordance (submission number -> extended-version number, for every shared label whose
    number differs) into main.tex between the BEGIN-CONCORDANCE / END-CONCORDANCE markers, printed
    only in the ICML and ICLR layouts;
  * writes the extended-version numbers of the results that are proved only there (the per-source
    trapping test, the post-handoff envelope, the retention rule and the lemmas behind them) into
    main_conf.tex between the BEGIN-SUPPNUMBERS / END-SUPPNUMBERS markers;
  * writes the extended-version number of every label that main_conf.tex cites through \\extref (the
    items cut from the conference appendix, printed there as Table S9, Appendix SF.2, ...) into
    main_conf.tex between the BEGIN-SNUMBERS / END-SNUMBERS markers, as \\snumdef lines.

A label on a paragraph inside an appendix (not on a sectioning command) takes the number of the
appendix around it. When such a label is cited in the submission and lands in a different appendix
of the extended version, the concordance names it through PARAGRAPH_NAMES; a shifted paragraph label
without an entry there stops the script.

Run it after building A_icml_conf, A_iclr_conf, A_icml and A_iclr, then rebuild all four (the
inserted text changes no number). With --check it changes nothing and exits 1 if either file would
change, so a stale concordance is caught.
submit/build.py calls check_packages when it builds supp_A, so an ICML package whose printed
numbers no longer match the shipped extended version stops the build.

Usage:  python scripts/checks/make_concordance_A.py [--check]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AUX = ROOT / "submit" / "aux"
EXT = ROOT / "paper_theory" / "main.tex"
CONF = ROOT / "paper_theory" / "main_conf.tex"
PAIRS = {"icml": ("A_icml_conf", "A_icml"), "iclr": ("A_iclr_conf", "A_iclr")}

# Label prefix -> printed name. Sectioning labels count only when the label sits on a real
# sectioning command (hyperref anchor section./subsection./...), not on a \phantomsection.
NAMES = {"thm": "Theorem", "prop": "Proposition", "lem": "Lemma", "cor": "Corollary",
         "ex": "Example", "rem": "Remark", "def": "Definition", "fact": "Fact",
         "fig": "Figure", "tab": "Table", "alg": "Algorithm"}
SECTION_PREFIXES = ("app", "apx", "sec")
SECTION_ANCHOR = re.compile(r"^(section|subsection|subsubsection|appendix|paragraph)\.")
# Paragraph labels whose enclosing appendix differs between the two versions.
PARAGRAPH_NAMES = {"apx:negprompt": "the negative-prompt paragraph",
                   "apx:certsink": "the certified sink test",
                   "apx:cutoff-law": "the paragraph on the mass near a tie at a positive cutoff",
                   "apx:published-studies": "the paragraph on published copying studies",
                   "apx:blend-records": "the paragraph on records from blends",
                   "apx:signed-check": "the check of random signed combinations"}
COMMENT = re.compile(r"(?m)(?<!\\)((?:\\\\)*)%.*$")  # an unescaped % and the rest of its line
NEWLABEL = re.compile(r"^\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}\{.*?\}\{([^}]*)\}")


def read_aux(target):
    path = AUX / f"{target}.aux"
    if not path.exists():
        sys.exit(f"missing {path}: build {target} with submit/build.py first")
    labels = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = NEWLABEL.match(line)
        if m:
            key, num, _page, anchor = m.groups()
            labels[key] = (num, anchor)
    return labels


def kind(key, anchor):
    prefix = key.split(":", 1)[0]
    if prefix in NAMES:
        return NAMES[prefix]
    if prefix in SECTION_PREFIXES and SECTION_ANCHOR.match(anchor):
        return "Appendix" if re.match(r"^[A-Z]", anchor.split(".", 1)[1]) else "Section"
    return None


def sort_key(num):
    parts = re.split(r"[.]", num)
    return [(0, int(p)) if p.isdigit() else (1, p) for p in parts]


def concordance(layout, conf_text=None):
    """Shifted labels of one layout. conf_text is the submission source whose citations count
    (default: paper_theory/main_conf.tex; build.py passes the packaged one)."""
    conf_t, ext_t = PAIRS[layout]
    conf, ext = read_aux(conf_t), read_aux(ext_t)
    if conf_text is None:
        conf_text = CONF.read_text(encoding="utf-8")
    # Citations inside comments do not count: the packaged source has none of them, and the writer
    # (main) and the build-time check (check_packages) must see the same set.
    conf_text = COMMENT.sub(r"\1", conf_text)
    cited = set(re.findall(r"\\(?:ref|eqref|cref)\{([^}]*)\}", conf_text))
    rows, missing, paras = [], [], []
    for key, (num, anchor) in conf.items():
        name = kind(key, anchor)
        if (name is None and key.split(":", 1)[0] in SECTION_PREFIXES and key in cited and num
                and key in ext and ext[key][0] != num):
            if key not in PARAGRAPH_NAMES:
                sys.exit(f"{layout}: shifted paragraph label {key} ({num} -> {ext[key][0]}) "
                         "needs an entry in PARAGRAPH_NAMES")
            paras.append((PARAGRAPH_NAMES[key], num, ext[key][0]))
            continue
        # A section label that the submission never cites (one on a running paragraph) is no citation to map.
        if name is None or not num or (name == "Section" and key not in cited):
            continue
        if key not in ext:
            missing.append(key)
            continue
        if ext[key][0] != num:
            rows.append((name, num, ext[key][0]))
    if missing:
        sys.exit(f"{layout}: labels of the submission missing from the extended version: {missing}")
    rows = sorted(set(rows), key=lambda r: (r[0] in ("Figure", "Table", "Algorithm"),
                                             r[0] == "Appendix", sort_key(r[1]), r[0], sort_key(r[2])))
    return rows, sorted(set(paras)), ext


KIND_PLURAL = {"Theorem": "results", "Proposition": "results", "Lemma": "results",
               "Corollary": "results", "Example": "results", "Remark": "results",
               "Definition": "results", "Fact": "results", "Figure": "figures", "Table": "tables",
               "Algorithm": "algorithms", "Appendix": "appendices", "Section": "sections"}


def concordance_paragraph(rows, paras):
    """The concordance paragraph of one layout, or None when no cited number differs."""
    if not (rows or paras):
        return None
    kinds = []
    for n, _a, _b in rows:
        if KIND_PLURAL[n] not in kinds:
            kinds.append(KIND_PLURAL[n])
    what = ", ".join(kinds[:-1]) + (" and " if len(kinds) > 1 else "") + kinds[-1] if kinds else "some items"
    items = "; ".join(f"{n}~{a} is {b}" for n, a, b in rows)
    items += "".join(f"; {d} of Appendix~{a} is in Appendix~{b}" for d, a, b in paras)
    return ("\\paragraph{Numbering of the submitted paper.} This extended version numbers "
            f"some {what} differently from the submitted "
            "paper. In the submitted paper's numbering: " + items.lstrip("; ") + ". Every other "
            "number cited in the submitted paper names the same item here.")


def render_concordance(rows_by_layout, paras_by_layout):
    out = ["% BEGIN-CONCORDANCE: written by scripts/checks/make_concordance_A.py, do not edit by hand."]
    for layout in ("icml", "iclr"):
        out.append(("\\ificml" if layout == "icml" else "\\else\\ificlr") + "%")
        para = concordance_paragraph(rows_by_layout[layout], paras_by_layout[layout])
        if para:
            out.append(para)
    out.append("\\fi\\fi")
    out.append("% END-CONCORDANCE")
    return "\n".join(out)


def supp_macros(ext, layout):
    """The \\SUPP* definitions: extended-version numbers of the results proved only there."""
    need = ["prop:certsink", "prop:handoff", "cor:handoff", "prop:retention",
            "lem:logit-dynamics", "lem:handoff-prior", "lem:handoff-odds"]
    lost = [k for k in need if k not in ext]
    if lost:
        sys.exit(f"{layout}: labels missing from the extended version: {lost}")
    n = {k: ext[k][0] for k in need}
    macros = {
        "SUPPTRAP": f"Proposition~{n['prop:certsink']}",
        "SUPPENVELOPE": f"Proposition~{n['prop:handoff']} and Corollary~{n['cor:handoff']}",
        "SUPPRETAIN": f"Proposition~{n['prop:retention']}",
        "SUPPHANDOFFLEMMAS": (f"Lemmas~{n['lem:logit-dynamics']}, {n['lem:handoff-prior']} and "
                              f"{n['lem:handoff-odds']}"),
    }
    return "".join(f"\\newcommand{{\\{k}}}{{{v}}}" for k, v in macros.items())


def suppnumbers_line(ext, layout):
    """The line of the SUPPNUMBERS block that the given layout reads."""
    return f"\\ificml{supp_macros(ext, 'icml')}%" if layout == "icml" else f"\\else{supp_macros(ext, 'iclr')}\\fi"


def render_suppnumbers(ext_by_layout):
    return "\n".join([
        "% BEGIN-SUPPNUMBERS: numbers of results proved only in the extended version (supplement);",
        "% written by scripts/checks/make_concordance_A.py from submit/aux, do not edit by hand.",
        suppnumbers_line(ext_by_layout["icml"], "icml"),
        suppnumbers_line(ext_by_layout["iclr"], "iclr"),
        "% END-SUPPNUMBERS",
    ])


EXTREF = re.compile(r"\\extref\{([^}]+)\}")


def snum_lines(ext, conf_text):
    """The \\snumdef lines: the extended-version number of every label cited through \\extref."""
    keys = sorted(set(EXTREF.findall(COMMENT.sub(r"\1", conf_text))))
    lost = [k for k in keys if k not in ext]
    if lost:
        sys.exit(f"labels cited through \\extref but missing from the extended version: {lost}")
    return [f"\\snumdef{{{k}}}{{{ext[k][0]}}}" for k in keys]


def render_snumbers(ext, conf_text):
    return "\n".join([
        "% BEGIN-SNUMBERS: extended-version numbers of the items cut from this version (\\extref);",
        "% written by scripts/checks/make_concordance_A.py from submit/aux, do not edit by hand.",
        *snum_lines(ext, conf_text),
        "% END-SNUMBERS",
    ])


def check_packages(layout, conf_pkg, ext_pkg):
    """Compare the packaged sources of one layout (texts of submit/<target>/main.tex) with the label
    numbers of the same builds (submit/aux). Returns the problems found; empty when the \\SUPP*
    numbers printed by the submission and the concordance printed by the extended version both
    match the extended version that is shipped."""
    rows, paras, ext = concordance(layout, conf_pkg)
    conf_t, ext_t = PAIRS[layout]
    problems = []
    if layout == "icml" and any(line not in conf_pkg for line in snum_lines(ext, conf_pkg)):
        problems.append(f"{conf_t} prints extended-version numbers (S...) that differ from {ext_t}; "
                        "run scripts/checks/make_concordance_A.py and rebuild")
    if suppnumbers_line(ext, layout) not in conf_pkg:
        problems.append(f"{conf_t} cites extended-version numbers ({chr(92)}SUPP*) that differ from {ext_t}; "
                        "run scripts/checks/make_concordance_A.py and rebuild")
    # The block is "\\ificml%", the ICML paragraph, "\\else\\ificlr%", the ICLR paragraph, "\\fi\\fi";
    # look for this layout's paragraph in its own branch (the two paragraphs are often equal).
    para = concordance_paragraph(rows, paras)
    body = "" if para is None else para + "\n"
    branch = ("\\ificml%\n" + body + "\\else\\ificlr%" if layout == "icml"
              else "\\else\\ificlr%\n" + body + "\\fi\\fi")
    if branch not in ext_pkg:
        problems.append(f"{ext_t} prints a numbering concordance that differs from {conf_t}; "
                        "run scripts/checks/make_concordance_A.py and rebuild")
    return problems


def splice(text, begin, end, block, path):
    i, j = text.find(begin), text.find(end)
    if i < 0 or j < 0:
        sys.exit(f"{path}: markers {begin} / {end} not found")
    j = text.index("\n", j) if "\n" in text[j:] else len(text)
    # the block replaces whole lines from the begin marker's line to the end marker's line
    i = text.rfind("\n", 0, i) + 1
    return text[:i] + block + text[j:]


def main():
    check = "--check" in sys.argv[1:]
    rows, paras, exts = {}, {}, {}
    for layout in PAIRS:
        rows[layout], paras[layout], exts[layout] = concordance(layout)
    ext_old = EXT.read_text(encoding="utf-8")
    conf_old = CONF.read_text(encoding="utf-8")
    ext_new = splice(ext_old, "% BEGIN-CONCORDANCE", "% END-CONCORDANCE", render_concordance(rows, paras), EXT)
    conf_new = splice(conf_old, "% BEGIN-SUPPNUMBERS", "% END-SUPPNUMBERS",
                      render_suppnumbers(exts), CONF)
    conf_new = splice(conf_new, "% BEGIN-SNUMBERS", "% END-SNUMBERS",
                      render_snumbers(exts["icml"], conf_new), CONF)
    stale = [p.name for p, a, b in ((EXT, ext_old, ext_new), (CONF, conf_old, conf_new)) if a != b]
    for layout in PAIRS:
        print(f"{layout}: {len(rows[layout])} shifted labels")
        for n, a, b in rows[layout]:
            print(f"  {n} {a} -> {b}")
        for d, a, b in paras[layout]:
            print(f"  {d}: Appendix {a} -> {b}")
    if check:
        if stale:
            print("stale:", ", ".join(stale))
            return 1
        print("concordance up to date")
        return 0
    if ext_new != ext_old:
        EXT.write_text(ext_new, encoding="utf-8")
    if conf_new != conf_old:
        CONF.write_text(conf_new, encoding="utf-8")
    print("updated:", ", ".join(stale) if stale else "nothing")
    return 0


if __name__ == "__main__":
    sys.exit(main())
