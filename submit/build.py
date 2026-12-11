#!/usr/bin/env python3
"""Build the submission packages from paper_theory/ and paper_mechanism/.

Targets (each written to submit/<name>/, PDF copied to submit/pdf/<name>.pdf):
  A_tmlr     paper A, anonymous, for TMLR (upload the PDF on OpenReview)
  A_arxiv    paper A, [preprint] with authors from authors_A_arxiv.tex (upload the zip)
  B_neurips  paper B, anonymous, NeurIPS 2026 layout (neurips_2026.sty, 9-page main text, paper
             checklist); replace the .sty with neurips_2027.sty when it is released
  B_tmlr     paper B, anonymous, full-length TMLR layout (the former B_neurips)
  A_iclr, B_iclr  papers A and B, anonymous, in the ICLR 2027 layout (iclr2027_conference.sty);
             replace the .sty/.bst with the ICLR 2028 files when they are released
  A_icml     paper A, anonymous, ICML 2027 layout (icml2027.sty/.bst, two columns, 8-page main body)
  supp_A, supp_B  anonymised code supplements (zip): the scripts each paper names, the
             results/ folders they read (no checkpoints or logs) and a README to run them

Every package gets: comments stripped (arXiv publishes the source), unused files pruned,
a clean latexmk build, and a leak scan of the sources and of the PDF text. The comments
that carried TODO/FLAG/decision notes are not lost: they go to submit/stripped_notes.txt.

Usage:  python submit/build.py            (all targets)
        python submit/build.py A_tmlr B_neurips
Exit code 0 only if every requested target built and passed its checks.
"""
import ast
import importlib.util
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "submit"
PDF_DIR = OUT / "pdf"

PAPER_FILES = ["main.tex", "math_commands.tex", "refs.bib", "tmlr.sty", "tmlr.bst",
               "fancyhdr.sty", "natbib.sty", "iclr2027_conference.sty", "iclr2027_conference.bst",
               "icml2027.sty", "icml2027.bst", "neurips_2026.sty", "neurips_checklist.tex"]
# Style files of each layout; a package carries only those of its own layout.
VENUE_FILES = {"tmlr": ("tmlr.",), "iclr": ("iclr2027_conference.",), "icml": ("icml2027.",),
               "neurips": ("neurips_2026.", "neurips_checklist.")}

# Strings that must never reach a reviewer or the public source.
LEAK_ALWAYS = [r"/Users/", r"/mnt/", r"khoitm8", r"tmkhang", r"KhoiTrant",
               r"\bTODO\b", r"\bFLAG\b", r"DECISION", r"[Gg]roup decision",
               r"the assistant", r"PLACEHOLDER", r"forum\?id=XXXX"]
# Names, only for the anonymous builds. Word-bounded so "Transfer" etc. do not match.
LEAK_ANON = [r"gmail", r"\bKhang\b", r"\bKh[o\u00f4]i\b", r"\bTr[a\u1ea7]n\b", r"lab09"]
# Paper A must not point at paper B (TMLR forbids reuse with a parallel submission, and
# the A supplement must not carry B's files).
LEAK_A = [r"(?i)paper_?B", r"(?i)paper[ ~]B\b", r"(?i)paper[ ~]A\b", r"companion"]


class BuildError(Exception):
    pass


# --- comment stripping ----------------------------------------------------------------
def _comment_start(line):
    """Index of the first unescaped %, or -1."""
    i = 0
    while True:
        i = line.find("%", i)
        if i < 0:
            return -1
        bs = 0
        j = i - 1
        while j >= 0 and line[j] == "\\":
            bs += 1
            j -= 1
        if bs % 2 == 0:
            return i
        i += 1


def strip_comments(text, label):
    """Drop full-line comments; cut trailing ones to a bare % so no space is added."""
    if re.search(r"\\begin\{(verbatim|lstlisting|comment)\}", text):
        raise BuildError(f"{label}: has a verbatim-like environment; strip it by hand")
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        k = _comment_start(line)
        if k < 0:
            out.append(line)
            continue
        head = line[:k]
        if head.strip() == "":
            continue
        out.append(head + "%")
    return "\n".join(out) + "\n"


# --- per-target source edits ----------------------------------------------------------
def replace_once(text, old, new, label):
    c = text.count(old)
    if c != 1:
        raise BuildError(f"{label}: expected exactly one {old!r}, found {c}")
    return text.replace(old, new)


def edit_A_arxiv(text):
    text = replace_once(text, "\\else\n  \\usepackage{tmlr}\n",
                        "\\else\n  \\usepackage[preprint]{tmlr}\n", "A_arxiv")
    authors = (OUT / "authors_A_arxiv.tex").read_text(encoding="utf-8")
    authors = "\n".join(l for l in authors.splitlines() if not l.lstrip().startswith("%"))
    text = replace_once(text, "\\author{Anonymous authors}", authors.strip(), "A_arxiv")
    text = replace_once(text, " (anonymised for review):", ":", "A_arxiv")
    return text


def edit_neurips(text):
    # main.tex switches to neurips_2026.sty, the 9-page layout and the checklist when \neuripsversion
    # is defined (paper B only).
    return "\\def\\neuripsversion{}\n" + text


def edit_iclr(text):
    # main.tex switches to iclr2027_conference.sty (and its .bst) when \iclrversion is defined;
    # paper A also moves its \moveblock contents to the appendix in that mode.
    return "\\def\\iclrversion{}\n" + text


def edit_icml(text):
    # main.tex switches to icml2027.sty (and its .bst), two columns and the 8-page main body when
    # \icmlversion is defined; it also sets \iclrtrue, so the ICLR \moveblock moves apply, plus
    # the ICML-only \icmlmoveblock moves.
    return "\\def\\icmlversion{}\n" + text


TARGETS = {
    "A_tmlr": {"src": "paper_theory", "edit": None, "anon": True, "zip": False},
    "A_arxiv": {"src": "paper_theory", "edit": edit_A_arxiv, "anon": False, "zip": True},
    "B_neurips": {"src": "paper_mechanism", "edit": edit_neurips, "anon": True, "zip": False},
    "B_tmlr": {"src": "paper_mechanism", "edit": None, "anon": True, "zip": False},
    "A_iclr": {"src": "paper_theory", "edit": edit_iclr, "anon": True, "zip": False},
    "A_icml": {"src": "paper_theory", "edit": edit_icml, "anon": True, "zip": False},
    "B_iclr": {"src": "paper_mechanism", "edit": edit_iclr, "anon": True, "zip": False},
    # Parallel conference version of A with a shortened appendix (main_conf.tex, built as main.tex);
    # main.tex stays the full source for A_tmlr, A_arxiv, A_iclr and A_icml.
    "A_icml_conf": {"src": "paper_theory", "main": "main_conf.tex", "edit": edit_icml,
                    "anon": True, "zip": False},
    "A_iclr_conf": {"src": "paper_theory", "main": "main_conf.tex", "edit": edit_iclr,
                    "anon": True, "zip": False},
}


def run(cmd, cwd, log):
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, errors="replace")
    log.write_text(p.stdout, encoding="utf-8")
    return p.returncode


def build_paper(name, notes):
    cfg = TARGETS[name]
    src = ROOT / cfg["src"]
    dst = OUT / name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    # Each package carries only its own venue's style files (the latexmk shim lists every file it saw).
    base = name[:-len("_conf")] if name.endswith("_conf") else name
    layout = base.rsplit("_", 1)[1] if base.endswith(("_iclr", "_icml", "_neurips")) else "tmlr"
    skip = tuple(p for k, ps in VENUE_FILES.items() if k != layout for p in ps)
    for f in [f for f in PAPER_FILES if not f.startswith(skip)]:
        if f.startswith(VENUE_FILES["neurips"]) and not (src / f).exists():
            continue  # the NeurIPS files exist only in paper_mechanism/
        if not (src / f).exists():
            raise BuildError(f"{name}: missing {src / f}")
        shutil.copy2(src / f, dst / f)
    shutil.copytree(src / "figures", dst / "figures")
    if cfg.get("main"):
        shutil.copy2(src / cfg["main"], dst / "main.tex")

    main = (dst / "main.tex").read_text(encoding="utf-8")
    # tmlr.sty prints \openreview only with [accepted]; the placeholder id is dead weight.
    main = re.sub(r"\\newcommand\{\\openreview\}\{[^\n]*\}\n", "", main)
    if cfg["edit"]:
        main = cfg["edit"](main)
    (dst / "main.tex").write_text(main, encoding="utf-8")
    for tex in [dst / "main.tex", dst / "math_commands.tex"] + sorted(dst.glob("figures/**/*.tex")):
        rel = f"{name}/{tex.relative_to(dst).as_posix()}"
        tex.write_text(strip_comments(tex.read_text(encoding="utf-8"), rel),
                       encoding="utf-8")

    if shutil.which("latexmk") is None:
        raise BuildError("latexmk not found on PATH")
    rc = run(["latexmk", "-pdf", "-recorder", "-interaction=nonstopmode", "-halt-on-error",
              "main.tex"], dst, OUT / f"{name}.buildlog")
    log = (dst / "main.log").read_text(encoding="utf-8", errors="replace") \
        if (dst / "main.log").exists() else ""
    if rc != 0 or not (dst / "main.pdf").exists():
        raise BuildError(f"{name}: latexmk failed (rc={rc}), see submit/{name}.buildlog")
    bad = sorted(set(re.findall(r"(?:Citation|Reference) `[^']+' [^\n]*undefined", log)))
    bad += ["multiply defined labels"] if "multiply defined" in log else []
    bad += ["rerun needed"] if "Rerun to get" in log else []
    if bad:
        raise BuildError(f"{name}: " + "; ".join(bad[:10]))
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    # Keep the label numbers for scripts/checks/make_concordance_A.py (the package itself drops .aux).
    (OUT / "aux").mkdir(exist_ok=True)
    shutil.copy2(dst / "main.aux", OUT / "aux" / f"{name}.aux")

    # Keep only what LaTeX actually read, plus the .bbl (arXiv does not need the .bib).
    used = set()
    for line in (dst / "main.fls").read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT "):
            p = Path(line[6:].strip())
            p = p if p.is_absolute() else (dst / p)
            try:
                used.add(p.resolve().relative_to(dst.resolve()).as_posix())
            except ValueError:
                pass  # TeX distribution file
    PDF_DIR.mkdir(exist_ok=True)
    shutil.copy2(dst / "main.pdf", PDF_DIR / f"{name}.pdf")
    keep = {u for u in used if not u.endswith((".aux", ".out", ".toc"))} | {"main.tex", "main.bbl"}
    for f in sorted(dst.rglob("*"), reverse=True):
        rel = f.relative_to(dst).as_posix()
        if f.is_file() and rel not in keep:
            f.unlink()
        elif f.is_dir() and not any(f.iterdir()):
            f.rmdir()

    leaks = scan_dir(dst, cfg["anon"], name.startswith("A_"))
    leaks += scan_pdf(PDF_DIR / f"{name}.pdf", cfg["anon"], name.startswith("A_"))
    if not cfg["anon"]:
        leaks += [f"{name}: PDF has no author block"] if "Anonymous authors" in \
            pdf_text(PDF_DIR / f"{name}.pdf") else []
    if leaks:
        raise BuildError(f"{name}: leak scan failed:\n  " + "\n  ".join(leaks[:30]))

    if cfg["zip"]:
        make_zip(dst, OUT / f"{name}_source.zip")
    return f"{pages.group(1) if pages else '?'} pages, {len(keep)} files"


# --- leak scan ------------------------------------------------------------------------
def patterns(anon, is_A):
    return LEAK_ALWAYS + (LEAK_ANON if anon else []) + (LEAK_A if is_A else [])


def scan_text(text, where, anon, is_A):
    hits = []
    for pat in patterns(anon, is_A):
        for m in re.finditer(pat, text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append(f"{where}:{line}: {pat} -> {text[max(0, m.start()-30):m.end()+30]!r}")
    return hits


def scan_dir(d, anon, is_A):
    hits = []
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.suffix in {".tex", ".bbl", ".py", ".sh", ".ps1", ".toml",
                                         ".md", ".yaml", ".yml", ".json", ".txt", ".cfg"}:
            hits += scan_text(f.read_text(encoding="utf-8", errors="replace"),
                              f.relative_to(OUT).as_posix(), anon, is_A)
    return hits


def pdf_text(pdf):
    if shutil.which("pdftotext") is None:
        raise BuildError("pdftotext not found on PATH (needed for the PDF leak scan)")
    p = subprocess.run(["pdftotext", str(pdf), "-"], stdout=subprocess.PIPE, text=True,
                       errors="replace")
    return p.stdout


def scan_pdf(pdf, anon, is_A):
    hits = scan_text(pdf_text(pdf), pdf.name, anon, is_A)
    if shutil.which("pdfinfo"):
        info = subprocess.run(["pdfinfo", str(pdf)], stdout=subprocess.PIPE, text=True,
                              errors="replace").stdout
        hits += scan_text(info, pdf.name + " (metadata)", anon, is_A)
    return hits


def make_zip(d, zpath):
    if zpath.exists():
        zpath.unlink()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(d).as_posix())


# --- code supplements -----------------------------------------------------------------
# Lab paths in the code are replaced by a neutral root; these files are lab tooling only.
SUPP_SKIP = {"build_papers.sh", "kaggle_session.sh", "kaggle_heff.sh", "kaggle_split.sh",
             "make_tt_fonts.py"}
SUPP_SUBST = [(r"/mnt/data/khoitm8", "/path/to/workdir"), (r"\bon lab09\b", "on the compute server")]
# verify_paper_numbers.py checks numbers of both papers (it reads A and B joined), so
# the folders only it reads are paper A's and stay out of B's supplement.
RES_REF_IGNORE = {"supp_B": {"verify_paper_numbers.py", "learned_composition.py"},
                  "supp_A": set()}
# Raw per-seed arrays left out to stay under TMLR's 100 MB cap. The summaries computed from
# them (summary.json, tables.json, SUMMARY.md) stay, so every printed number is still there;
# rerunning the generator rebuilds the arrays. (glob under results/, why, how to regenerate)
RES_OMIT = {
    "supp_A": [("learned_composition_20261021/*/final_states.npz",
                "endpoint arrays of the 1-D learned-composition runs",
                "scripts/theory/learned_composition.py"),
               ("learned_composition_20261021/*/field_diagnostics.npz",
                "field diagnostics of the same runs",
                "scripts/theory/learned_composition.py"),
               ("paperA_e7_20261203/offsupport_sscd/cifar2000_seed*.npz",
                "the per-seed draws of 2000 CIFAR-10 training images as arrays (25 MB each)",
                "scripts/experiments/paperA_e7_offsupport_sscd.py"),
               ("paperA_proofs_20261203/cifar2000_seed0.npz",
                "the 2000-image CIFAR-10 instance of the handoff bound as an array (36 MB)",
                "scripts/theory/paperA_cifar_instance.py"),
               ("cifar_composition_neardup_20261210/data_seed0_plus_train*.npz",
                "the two 2001-image near-duplicate CIFAR-10 instances as arrays (71 MB each)",
                "scripts/experiments/cifar_neardup_composition.py")],
    "supp_B": [("paperB_20261201/reference_sets/cifar10_test.npz",
                "the 10,000 CIFAR-10 test images as an array (123 MB)",
                "scripts/mechanism/prepare_e1.py"),
               ("paperB_20261203/reference_sets/cifar10_test_dedup.npz",
                "the deduplicated CIFAR-10 test images as an array (118 MB)",
                "scripts/mechanism/prepare_e3.py"),
               ("paperB_20261203/*/endpoints.npz",
                "float16 endpoints of the E3 swaps, input of the feature-space check (40 MB each)",
                "scripts/mechanism/run_paperB_e3.sh")],
}
# B-only files kept out of A's supplement.
SUPP_A_RENAME = {"paperB_verify_uncertainty.py": None}  # B-only checker; dropped from A


def script_files(base):
    """scripts/<role>/<name> by file name (names are unique across folders)."""
    return {p.name: p for p in (base / "scripts").rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


def named_scripts(tex):
    names = re.findall(r"\\texttt\{([A-Za-z0-9_\\]+\.(?:py|sh))\}", tex)
    return sorted({n.replace("\\_", "_") for n in names})


def local_imports(path, pool):
    """Names of local modules (in pool) that a script imports, transitively."""
    seen, todo = set(), [path]
    while todo:
        p = todo.pop()
        if p in seen or p.suffix != ".py":
            seen.add(p)
            continue
        seen.add(p)
        try:
            tree = ast.parse(p.read_text(encoding="utf-8"))
        except SyntaxError as e:
            raise BuildError(f"cannot parse {p}: {e}")
        for node in ast.walk(tree):
            mods = []
            if isinstance(node, ast.Import):
                mods = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                mods = [node.module]
            for m in mods:
                parts = m.split(".")
                # "scripts.foo" / "src.a.b" resolve under ROOT; a bare "foo" is a sibling.
                cand = [ROOT.joinpath(*parts).with_suffix(".py"),
                        ROOT.joinpath(*parts) / "__init__.py"]
                if len(parts) == 1 and parts[0] in pool:
                    cand.insert(0, pool[parts[0]])
                hit = next((c for c in cand if c.exists()), None)
                if hit is not None:
                    todo.append(hit)
    return seen


def build_supp(name, notes):
    paper = "paper_theory" if name == "supp_A" else "paper_mechanism"
    tex = (ROOT / paper / "main.tex").read_text(encoding="utf-8")
    dst = OUT / name
    if dst.exists():
        shutil.rmtree(dst)
    scripts = script_files(ROOT)
    pool = {p.stem: p for p in scripts.values() if p.suffix == ".py"}
    pool.update({p.stem: p for p in (ROOT / "src").glob("*.py")})
    files = set()
    missing = []
    script_names = set(named_scripts(tex))
    if name == "supp_A":
        script_names.update({"audit_cifar_handoffs.py", "test_cifar_pair_profile.py",
                             "make_cifar_composition_figure.py"})
    for s in sorted(script_names):
        cand = [scripts.get(s), ROOT / "src" / s]
        hit = next((c for c in cand if c is not None and c.exists()), None)
        if hit is None:
            missing.append(s)
            continue
        files |= local_imports(hit, pool)
    for s in ["train_exp2", "train_exp3"] if name == "supp_B" else []:
        files |= local_imports(ROOT / "src" / f"{s}.py", pool)
    if missing:
        raise BuildError(f"{name}: scripts named in {paper}/main.tex not found: {missing}")
    # The whole src/ package: scripts import it as "src.<sub>.<mod>", so ship all of it.
    files |= {p for p in (ROOT / "src").rglob("*.py") if "__pycache__" not in p.parts}
    for extra in ["pyproject.toml", "uv.lock", "LICENSE"]:
        if (ROOT / extra).exists():
            files.add(ROOT / extra)
    if (ROOT / "configs").exists():
        files |= {p for p in (ROOT / "configs").rglob("*") if p.is_file()}
    for f in sorted(files):
        if f.name in SUPP_SKIP or (name == "supp_A" and f.name in SUPP_A_RENAME):
            continue
        rel = f.relative_to(ROOT)
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        text = f.read_text(encoding="utf-8", errors="replace")
        for pat, rep in SUPP_SUBST:
            text = re.sub(pat, rep, text)
        out.write_text(text, encoding="utf-8")
    subst = SUPP_SUBST
    res_files = copy_results(name, dst, subst, tex)
    if name == "supp_A":
        figures = Path("paper_theory/figures")
        (dst / figures).mkdir(parents=True, exist_ok=True)
        for file in ["fig_cifar_composition.json", "fig_cifar_curve.json", "fig_cifar_composition.pdf"]:
            shutil.copy2(ROOT / figures / file, dst / figures / file)
    write_supp_readme(name, dst, tex, res_files)
    leaks = scan_dir(dst, True, name == "supp_A")
    # Code may carry TODO/FLAG notes legitimately; only identity and cross-paper hits count.
    leaks = [h for h in leaks if not re.search(r"TODO|FLAG|DECISION", h.split("->")[0])]
    if leaks:
        raise BuildError(f"{name}: leak scan failed:\n  " + "\n  ".join(leaks[:30]))
    if name == "supp_A":
        # A_icml_conf / A_iclr_conf point to "the supplementary material" for the material they cut;
        # the full anonymous ICML build (from main.tex, leak-scanned when it was built) carries it.
        full = PDF_DIR / "A_icml.pdf"
        if not full.exists():
            raise BuildError("supp_A: build A_icml first; its PDF is the extended appendix")
        shutil.copy2(full, dst / "extended_version.pdf")
        # The conference PDF cites results of this extended version by number (\SUPP* macros) and
        # the extended version maps the conference numbers (its concordance paragraph); both are
        # written from submit/aux, so check them against the packages that were actually built.
        problems = check_concordance("icml")
        # A_iclr_conf prints the numbers of A_iclr (the ICLR extended version, not shipped here);
        # check that pair too whenever both were built, so an ICLR submission cannot go stale.
        if all((OUT / t / "main.tex").exists() for t in ("A_iclr_conf", "A_iclr")):
            problems += check_concordance("iclr")
        else:
            print("[note] supp_A: A_iclr_conf/A_iclr not built, ICLR numbering not checked")
        if problems:
            raise BuildError("supp_A: " + "; ".join(problems))
        with open(dst / "README.md", "a", encoding="utf-8") as fh:
            fh.write("\n## Extended version\n\n`extended_version.pdf` is the paper with the full appendix. "
                     "The conference PDF refers to it as the supplementary material for the copy-detection "
                     "sweep, the fixed-step stress-test comparison, the per-source trapping test, the "
                     "orientation scans, the post-handoff envelope and retention rule with their proofs, "
                     "and the incomplete learned grid in d = 8 and d = 32.\n")
    zpath = OUT / f"{name}.zip"
    make_zip(dst, zpath)
    mb = zpath.stat().st_size / 1e6
    if mb > SUPP_MAX_MB:
        raise BuildError(f"{name}: {zpath.name} is {mb:.0f} MB, over the {SUPP_MAX_MB} MB cap")
    n = sum(1 for p in dst.rglob("*") if p.is_file())
    return f"{n} files ({len(res_files)} from results/), zip {mb:.1f} MB"


# --- saved results ----------------------------------------------------------------------
# OpenReview caps supplementary material at about 100 MB; stay under it with margin.
SUPP_MAX_MB = 95
# Run logs carry host names and shell history and are not needed to rerun the analyses.
RES_SKIP_SUFFIX = {".log", ".pt", ".pth", ".ckpt"}
TEXT_SUFFIX = {".json", ".csv", ".yaml", ".yml", ".md", ".txt", ".sh", ".py", ".tex"}


def referenced_results(name, dst):
    """results/ entries named in the copied code, mapped back to their real names."""
    refs = set()
    for f in list(dst.rglob("*.py")) + list(dst.rglob("*.sh")):
        if f.name in RES_REF_IGNORE[name]:
            continue
        refs |= set(re.findall(r"results/([A-Za-z0-9_.-]+)", f.read_text(encoding="utf-8")))
    entries = {p.name for p in (ROOT / "results").iterdir()}
    out = set()
    for r in refs:
        r = r.rstrip(".")
        if r in entries:
            out.add(r)
        else:
            # f-string prefixes such as "s10_cifar_transfer_" match their dated folders
            out |= {e for e in entries if e.startswith(r) and r.endswith("_")}
    return sorted(out)


def tex_results(tex):
    """results/ entries the paper itself names (\\texttt{results/\\iclrallow name/...}), top folder only."""
    t = tex.replace("\\iclrallow", "").replace("\\_", "_").replace("\\allowbreak", "")
    return sorted({m.split("/")[0].rstrip(".") for m in re.findall(r"results/\s*([A-Za-z0-9_.\-/]+)", t)} - {""})


def copy_results(name, dst, subst, tex=""):
    copied = []
    omit = {q.resolve() for pat, _, _ in RES_OMIT[name] for q in (ROOT / "results").glob(pat)}
    named = tex_results(tex)
    missing = [r for r in named if not (ROOT / "results" / r).exists()]
    if missing:
        raise BuildError(f"{name}: results/ folders named in the paper do not exist: {missing}")
    # every results/ path the paper names is shipped at the same relative path (panel item S8, 2026-12-05)
    for r in sorted(set(referenced_results(name, dst)) | set(named)):
        src = ROOT / "results" / r
        target = dst / "results" / r
        items = [src] if src.is_file() else sorted(p for p in src.rglob("*") if p.is_file())
        for f in items:
            if f.suffix in RES_SKIP_SUFFIX or f.resolve() in omit:
                continue
            out = target if src.is_file() else target / f.relative_to(src)
            out.parent.mkdir(parents=True, exist_ok=True)
            if f.suffix in TEXT_SUFFIX:
                text = f.read_text(encoding="utf-8", errors="replace")
                for pat, rep in subst:
                    text = re.sub(pat, rep, text)
                out.write_text(text, encoding="utf-8")
            else:
                shutil.copy2(f, out)
            copied.append(out.relative_to(dst).as_posix())
    return copied


def first_doc_line(path):
    try:
        doc = ast.get_docstring(ast.parse(path.read_text(encoding="utf-8"))) or ""
    except SyntaxError:
        doc = ""
    line = doc.strip().splitlines()[0] if doc.strip() else ""
    return line.replace("|", "/")


SUPP_README = """# Code for "{title}"

Anonymised supplementary material. It contains the code behind every number and figure of
the paper and the saved outputs those numbers are computed from.

## Setup

Python 3.10 to 3.12 and [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Without uv, `pip install torch numpy matplotlib pyyaml pandas torchvision` works too.
Run everything from this folder, so that `src` and `scripts` import as packages:

```bash
uv run python -m scripts.<folder>.<name> --help
```

Figure scripts import their style as a sibling module; run them as files:
`PYTHONPATH=. python scripts/figures/<name>.py`.

## What is where

- `src/`: models, flows, samplers and metrics shared by all scripts.
- `scripts/`: one script per experiment, analysis or figure (table below), in folders by role
  (`figures/`, `theory/`, `mechanism/`, `experiments/`, `checks/`, `infra/`).
- `configs/`: training configurations.
- `results/`: the saved outputs the paper's numbers are read from. Model checkpoints and
  run logs are left out to keep the archive small.

The reproducibility statement at the end of the paper says which script produces which
figure, table or number. Analysis and figure scripts read `results/` and run on a CPU in
minutes. Training and sampling scripts rebuild those outputs from scratch; they write to a
new folder, so they never overwrite the saved results, and the image-scale ones need a GPU
and download CIFAR-10 or MNIST on first use. Paths shown as `/path/to/workdir` stand for a
local working directory; set them on the command line or edit the default.

{cifar}## Scripts named in the paper

| Script | Purpose |
|---|---|
{rows}

## Saved results included

{results}
{omitted}"""


def write_supp_readme(name, dst, tex, res_files):
    m = re.search(r"\\title\{(.*?)\}\s*\n", tex, re.S)
    title = re.sub(r"\\mbox\{([^}]*)\}", r"\1", re.sub(r"\\\\\s*", " ", m.group(1))).strip() if m else "the paper"
    rows = []
    shipped = script_files(dst)
    for s in named_scripts(tex):
        f = next((p for p in [shipped.get(s), dst / "src" / s] if p is not None and p.exists()), None)
        if f is None:
            continue
        rows.append(f"| `{f.relative_to(dst).as_posix()}` | {first_doc_line(f) if f.suffix == '.py' else 'shell driver'} |")
    tops = sorted({"/".join(r.split("/")[:2]) for r in res_files})
    results = "\n".join(f"- `{t}`" for t in tops) or "None."
    omitted = ""
    if RES_OMIT[name]:
        omitted = ("\nLeft out to keep the archive under 100 MB (the summaries computed from them "
                   "are included; rerun the script to rebuild them):\n\n" + "\n".join(
                       f"- `results/{pat}`: {why} (`{how}`)" for pat, why, how in RES_OMIT[name]) + "\n")
    cifar = "" if name != "supp_A" else """## Reproduce the CIFAR-10 midpoint figure on a CPU

From the root of an extracted copy, run the following commands with NumPy, SciPy,
Matplotlib and Pillow installed. The saved handoffs and the native RGB images for all eight pairs are included.

```bash
python -m scripts.theory.replay_cifar_composition
python scripts/theory/audit_cifar_handoffs.py --compare-replays results/cifar_composition_replay --sources-csv audit_sources.csv > audit.json
python scripts/figures/make_theory_cifar_composition_figure.py
```

The first command rebuilds the source labels and summary for the eight selected pairs,
twelve random pairs and four tolerance checks. It starts from the archived handoffs
of the 2,000-image calculation and preserves the decisions made before handoff.
The older summary files in the two dated input directories describe the original
classification. The corrected results are in `results/cifar_composition_replay/`.
The second command independently brackets the basin boundary and compares each signed
endpoint with the replay. A mismatch makes the command exit with an error. The
saved comparison and its compressed source rows are in the `audit/` subdirectory of the
corrected results.
The final command redraws both panels of `paper_theory/figures/fig_cifar_composition.pdf`
and writes the pair curves to `fig_cifar_curve.json` beside it.
Run `python -m unittest scripts.checks.test_cifar_pair_profile` for the regression on source 23
of pair 1104/1984 and additional solver checks. The [numerical report](results/cifar_composition_replay/README.md)
gives the commands for the fresh 2,000-image spot checks and translated positive control.

"""
    (dst / "README.md").write_text(
        SUPP_README.format(title=title, rows="\n".join(rows), results=results, omitted=omitted, cifar=cifar),
        encoding="utf-8")


def check_concordance(layout):
    """Problems with the numbers that the conference package and the extended version cite of each
    other (scripts/checks/make_concordance_A.py), against the packages in submit/."""
    path = ROOT / "scripts" / "checks" / "make_concordance_A.py"
    try:
        spec = importlib.util.spec_from_file_location("make_concordance_A", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        pkgs = [OUT / target / "main.tex" for target in mod.PAIRS[layout]]
        missing = [p.parent.name for p in pkgs if not p.exists()]
        if missing:
            return [f"build {' and '.join(missing)} first"]
        return mod.check_packages(layout, *(p.read_text(encoding="utf-8") for p in pkgs))
    except SystemExit as e:  # the script stops on missing labels or aux files
        return [str(e)]
    except Exception as e:  # a missing or broken script must fail this target, not the whole run
        return [f"concordance check ({layout}) failed: {type(e).__name__}: {e}"]


def open_notes():
    """Comments with open notes in the paper sources (line numbers of the originals)."""
    notes = []
    for paper in ["paper_theory", "paper_mechanism"]:
        d = ROOT / paper
        for tex in [d / "main.tex", d / "math_commands.tex"] + sorted(d.glob("figures/**/*.tex")):
            for n, line in enumerate(tex.read_text(encoding="utf-8").splitlines(), 1):
                k = _comment_start(line)
                if k >= 0 and re.search(r"TODO|FLAG|DECISION|[Gg]roup decision|Draft by|the assistant", line[k:]):
                    notes.append(f"{tex.relative_to(ROOT).as_posix()}:{n}: {line[k:].strip()}")
    return notes


def main(argv):
    names = argv or ["A_tmlr", "A_arxiv", "B_neurips", "B_tmlr", "supp_A", "supp_B"]
    notes, ok = open_notes(), True
    for name in names:
        # A failed target must not leave an older, unchecked upload file behind.
        for stale in [OUT / f"{name}.zip", OUT / f"{name}_source.zip", PDF_DIR / f"{name}.pdf"]:
            if stale.exists():
                stale.unlink()
        try:
            if name in TARGETS:
                msg = build_paper(name, notes)
            elif name in ("supp_A", "supp_B"):
                msg = build_supp(name, notes)
            else:
                raise BuildError(f"unknown target {name}")
            print(f"[ok]   {name}: {msg}")
        except BuildError as e:
            ok = False
            print(f"[FAIL] {e}")
    (OUT / "stripped_notes.txt").write_text(
        "Comments with open notes; build.py strips them from the packages, so resolve\n"
        "them in the paper sources listed here, not in submit/.\n\n" + "\n".join(notes) + "\n",
        encoding="utf-8")
    print(f"open notes stripped: {len(notes)} (submit/stripped_notes.txt)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
