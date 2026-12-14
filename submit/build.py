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
  A_icml_conf, A_iclr_conf  paper A's conference version (main_conf.tex, shortened appendix) in the
             ICML and ICLR layouts; A_icml and A_iclr built from main.tex are its extended versions
  supp_A, supp_B  anonymised code supplements (zip): the scripts each paper names, the
             results/ folders they read (no checkpoints or logs) and a README to run them.
             supp_A ships submit/pdf/A_icml.pdf as extended_version.pdf, so it needs A_icml and
             A_icml_conf built from the current sources (it checks their numbering concordance)
  A_restyle_icml_conf, B_restyle_neurips  restyled drafts of A_icml_conf and B_neurips from
             paper_restyle/A_icml and paper_restyle/B_neurips; built only when named

Every package gets: comments stripped (arXiv publishes the source), unused files pruned,
a clean latexmk build, and a leak scan of the sources and of the PDF text. The comments
that carried TODO/FLAG/decision notes are not lost: they go to submit/stripped_notes.txt.
Only a paper that passed its checks reaches submit/pdf, with its label numbers and a record of
the sources it was built from (submit/aux/<name>.aux, <name>.sources.json). In the supplements, lab
paths, user names and the repository name are replaced (SUPP_SUBST), git object ids of this repository
become zeros and PDF dates UTC (anonymize_shipped); then the name of every file, the text and bytes of
every file and of every archive member, and the text of every PDF are scanned (scan_shipped).

Usage:  python submit/build.py            (all targets, in the order of ALL_TARGETS)
        python submit/build.py A_tmlr B_neurips
Exit code 0 only if every requested target built and passed its checks.
"""
import ast
import bz2
import codecs
import datetime
import gzip
import hashlib
import importlib.util
import io
import json
import lzma
import os
import re
import shutil
import subprocess
import sys
import zipfile
import zlib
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
LEAK_ALWAYS = [r"/Users/", r"/mnt/", r"(?i)khoitm8", r"(?i)tmkhang", r"(?i)KhoiTrant", r"/tmp/claude-\d",
               r"\bTODO\b", r"\bFLAG\b", r"DECISION", r"[Gg]roup decision",
               r"the assistant", r"PLACEHOLDER", r"forum\?id=XXXX"]
# Machine paths and user names, searched in the raw bytes of every file a package ships, whatever its type,
# in UTF-8 and in the UTF-16 and UTF-32 forms (NumPy stores string arrays in UTF-32), and in what the files
# hold packed: zip and .npz members, gzip, bzip2 and xz content, PDF streams (scan_bytes, scan_shipped).
LEAK_ID = ["/Users/", "/mnt/", "khoitm8", "tmkhang", "KhoiTrant", "/tmp/claude-"]
LEAK_ID_RE = re.compile(b"|".join(re.escape(s.encode(enc)) for s in LEAK_ID
                                  for enc in ("utf-8", "utf-16-le", "utf-16-be", "utf-32-le", "utf-32-be")),
                        re.IGNORECASE)
# Names, host names and affiliations, only for the anonymous builds. Word-bounded so "Transfer" etc. do
# not match. The repository's name leads to the authors' public repository.
LEAK_ANON = [r"gmail", r"\bKhang\b", r"\bKh[o\u00f4]i\b", r"\bTr[a\u1ea7]n\b", r"(?i)lab-?09", r"(?i)nexai",
             r"\bFPT\b", r"\bNTNU\b", r"(?i)Norwegian University", r"(?i)cfm[-_]collapse"]
# Supplements only. Code may carry TODO/FLAG/DECISION notes. The names count in any case and between any
# two non-letters, so file names and identifiers such as Khang_notes.txt or run_khang count too.
NOTE_MARKERS = (r"\bTODO\b", r"\bFLAG\b", r"DECISION")
LEAK_SUPP = [
    r"(?i)(?<![a-z])(?:khang|kh[o\u00f4]i|tr[a\u1ea7]n|fpt|ntnu)(?![a-z])",
    # e-mail addresses, except the placeholder of the ICML template
    r"(?<![A-Za-z0-9._%+-])(?!anon\.email@domain\.com\b)[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*"
    r"\.[A-Za-z]{2,}",
    # home folders (conda-forge's build root is nobody's)
    r"/home/(?!conda/)[^/\s'\"]+", r"/root/", r"(?i)\b[a-z]:[\\/]+users[\\/]",
    # accounts on code and data hosts; the third-party code the papers use is allowed by name
    r"(?i)\b(?:github\.com|gitlab\.com|bitbucket\.org|huggingface\.co|kaggle\.com|wandb\.ai)/(?!NVlabs/)[\w.-]+",
    # Vietnamese letters: working notes in another language than the papers'
    r"[\u0110\u0111\u01a0\u01a1\u01af\u01b0\u1ea0-\u1ef9]",
]
# Paper A must not point at paper B (TMLR forbids reuse with a parallel submission, and
# the A supplement must not carry B's files).
LEAK_A = [r"(?i)paper_?B", r"(?i)paper[ ~]B\b", r"(?i)paper[ ~]A\b", r"companion"]
# Nor paper B at paper A; B's own names (paperB_..., "paper B") are fine.
LEAK_B = [r"(?<![A-Za-z])[Pp]aper[ ~_-]?A(?![A-Za-z])", r"paper_theory"]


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
    # Restyled drafts in paper_restyle/ (copies of the sources above, rewritten in a new style); they
    # are built only on request, not by the default run, and supp_A/supp_B never read them.
    "A_restyle_icml_conf": {"src": "paper_restyle/A_icml", "main": "main_conf.tex", "edit": edit_icml,
                            "anon": True, "zip": False},
    "B_restyle_neurips": {"src": "paper_restyle/B_neurips", "edit": edit_neurips, "anon": True,
                          "zip": False},
    "A_iclr_conf": {"src": "paper_theory", "main": "main_conf.tex", "edit": edit_iclr,
                    "anon": True, "zip": False},
}


def run(cmd, cwd, log):
    # TZ=UTC: a PDF date written in local time would carry the authors' time zone (scan_pdf checks it).
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, errors="replace", env={**os.environ, "TZ": "UTC"})
    log.write_text(p.stdout, encoding="utf-8")
    return p.returncode


def layout_of(name):
    """Venue layout of a paper target: tmlr, iclr, icml or neurips."""
    base = name[:-len("_conf")] if name.endswith("_conf") else name
    return base.rsplit("_", 1)[1] if base.endswith(("_iclr", "_icml", "_neurips")) else "tmlr"


def paper_inputs(name):
    """(source, path in the package) of every file a paper target is built from; the author block
    that edit_A_arxiv reads has no path in the package (None)."""
    cfg = TARGETS[name]
    src = ROOT / cfg["src"]
    # Each package carries only its own venue's style files (the latexmk shim lists every file it saw).
    skip = tuple(p for k, ps in VENUE_FILES.items() if k != layout_of(name) for p in ps)
    pairs = []
    for f in PAPER_FILES:
        if f.startswith(skip) or (cfg.get("main") and f == "main.tex"):
            continue
        if f.startswith(VENUE_FILES["neurips"]) and not (src / f).exists():
            continue  # the NeurIPS files exist only in paper_mechanism/
        pairs.append((src / f, f))
    if cfg.get("main"):
        pairs.append((src / cfg["main"], "main.tex"))
    pairs += [(p, p.relative_to(src).as_posix()) for p in sorted((src / "figures").rglob("*")) if p.is_file()]
    if cfg["edit"] is edit_A_arxiv:
        pairs.append((OUT / "authors_A_arxiv.tex", None))
    return pairs


def file_sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_digest(name):
    """sha256 of every source of a paper target, keyed by its path under ROOT."""
    return {p.relative_to(ROOT).as_posix(): file_sha256(p) for p, _ in paper_inputs(name) if p.exists()}


def build_paper(name, notes):
    cfg = TARGETS[name]
    dst = OUT / name
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    for p, rel in paper_inputs(name):
        if rel is None:
            continue  # read by the target's edit
        if not p.exists():
            raise BuildError(f"{name}: missing {p}")
        (dst / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst / rel)
    # The sources as the build found them; supp_A compares them with the current ones (stale_sources).
    digest = source_digest(name)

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
    # The label numbers, for scripts/checks/make_concordance_A.py (the package itself drops .aux).
    aux = (dst / "main.aux").read_bytes()

    # Keep only what LaTeX actually read, plus the .bbl (arXiv does not need the .bib) and the PDF.
    used = set()
    for line in (dst / "main.fls").read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("INPUT "):
            p = Path(line[6:].strip())
            p = p if p.is_absolute() else (dst / p)
            try:
                used.add(p.resolve().relative_to(dst.resolve()).as_posix())
            except ValueError:
                pass  # TeX distribution file
    keep = {u for u in used if not u.endswith((".aux", ".out", ".toc"))} | {"main.tex", "main.bbl", "main.pdf"}
    for f in sorted(dst.rglob("*"), reverse=True):
        rel = f.relative_to(dst).as_posix()
        if f.is_file() and rel not in keep:
            f.unlink()
        elif f.is_dir() and not any(f.iterdir()):
            f.rmdir()

    pdf, paper = dst / "main.pdf", name[0]
    leaks = scan_dir(dst, cfg["anon"], paper)
    leaks += [h for f in source_files(dst) for h in
              scan_text(f.relative_to(dst).as_posix(), f"{name} (file name)", cfg["anon"], paper)]
    leaks += scan_pdf(pdf, cfg["anon"], paper, where=f"{name}.pdf")
    leaks += scan_bytes([pdf] + (source_files(dst) if cfg["zip"] else []))
    if not cfg["anon"]:
        leaks += [f"{name}: PDF has no author block"] if "Anonymous authors" in pdf_text(pdf) else []
    if leaks:
        raise BuildError(f"{name}: leak scan failed:\n  " + "\n  ".join(leaks[:30]))

    if cfg["zip"]:
        make_zip(dst, OUT / f"{name}_source.zip", source_files(dst))
    # Publish only a package that passed every check: its PDF, its label numbers and the record of
    # what it was built from, which supp_A checks before it ships A_icml as the extended version.
    PDF_DIR.mkdir(exist_ok=True)
    (OUT / "aux").mkdir(exist_ok=True)
    shutil.copy2(pdf, PDF_DIR / f"{name}.pdf")
    (OUT / "aux" / f"{name}.aux").write_bytes(aux)
    record = {"pdf_sha256": file_sha256(PDF_DIR / f"{name}.pdf"), "sources": digest}
    (OUT / "aux" / f"{name}.sources.json").write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                                                      encoding="utf-8")
    n = len(source_files(dst))
    return f"{pages.group(1) if pages else '?'} pages, {n} source files" + (" (the zip)" if cfg["zip"] else "")


# Build outputs that a latexmk run can leave beside the sources (the latexmk shim lists every file
# of the folder as read); a source zip carries none of them: arXiv builds from main.bbl, without
# the .bib, and the logs and the PDF are not sources.
NOT_SOURCE = (".aux", ".out", ".toc", ".log", ".blg", ".bib", ".fls", ".fdb_latexmk", ".synctex.gz",
              ".xdv")


def source_files(d):
    return [f for f in sorted(d.rglob("*")) if f.is_file() and f != d / "main.pdf"
            and not f.name.endswith(NOT_SOURCE)]


# --- leak scan ------------------------------------------------------------------------
def patterns(anon, paper, supp=False):
    """The leak patterns of a package of paper "A" or "B"; with supp, of a supplement: no note markers,
    plus the names, addresses, accounts and letters of LEAK_SUPP."""
    pats = LEAK_ALWAYS + (LEAK_ANON if anon else []) + (LEAK_A if paper == "A" else LEAK_B)
    if supp:
        pats = [p for p in pats if p not in NOTE_MARKERS] + LEAK_SUPP
    return pats


def scan_text(text, where, anon, paper, supp=False):
    hits = []
    for pat in patterns(anon, paper, supp):
        for m in re.finditer(pat, text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append(f"{where}:{line}: {pat} -> {text[max(0, m.start()-30):m.end()+30]!r}")
    return hits


SCAN_SUFFIX = {".tex", ".bbl", ".py", ".sh", ".ps1", ".toml", ".md", ".yaml", ".yml", ".json", ".txt",
               ".cfg"}
# Suffixes of saved results that are text besides TEXT_SUFFIX and SCAN_SUFFIX (a file without a suffix,
# such as STATUS or LICENSE, counts as text too).
TEXTY_SUFFIX = {".tsv", ".out", ".patch", ".diff", ".log", ".ini", ".rst", ".lock", ".csv"}


def texty(name):
    suffix = Path(name).suffix.lower()
    return suffix in SCAN_SUFFIX or suffix in TEXT_SUFFIX or suffix in TEXTY_SUFFIX or suffix == ""


def is_text(data):
    """UTF-8 text without NUL bytes (saved results also come as .csv, .tsv, .out, .patch, ...)."""
    if b"\0" in data[:8192]:
        return False
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    return True


UNICODE_BOMS = ((codecs.BOM_UTF32_LE, "utf-32-le"), (codecs.BOM_UTF32_BE, "utf-32-be"),
                (codecs.BOM_UTF16_LE, "utf-16-le"), (codecs.BOM_UTF16_BE, "utf-16-be"), (codecs.BOM_UTF8, "utf-8"))
# Which bytes of each 4-byte group are NUL in ASCII text written in a Unicode form without a byte-order mark.
NUL_LAYOUT = {"utf-32-le": (0, 1, 1, 1), "utf-32-be": (1, 1, 1, 0), "utf-16-le": (0, 1, 0, 1),
              "utf-16-be": (1, 0, 1, 0)}


def text_codec(data, texty=False):
    """(encoding, byte-order mark) under which data reads as text, or None: UTF-8 without NUL bytes; UTF-16
    or UTF-32 with a byte-order mark, or without one where the NUL bytes sit as they do for ASCII text in
    that form; with texty (a file that is text by its suffix), any other text without NUL bytes, as Latin-1
    so that no byte is lost."""
    for bom, enc in UNICODE_BOMS:
        if data.startswith(bom):
            try:
                data[len(bom):].decode(enc)
            except UnicodeDecodeError:
                return None
            return enc, bom
    if is_text(data):
        return "utf-8", b""
    n = min(len(data), 4096) // 4 * 4
    if n >= 8 and b"\0" in data[:n]:
        zeros = [data[k:n:4].count(0) / (n // 4) for k in range(4)]
        for enc, layout in NUL_LAYOUT.items():
            if all(z >= 0.9 if nul else z <= 0.1 for z, nul in zip(zeros, layout)):
                try:
                    text = data.decode(enc)
                except UnicodeDecodeError:
                    return None
                sample = text[:2000]
                ok = sum(c.isprintable() or c in "\t\n\r\f" for c in sample) >= 0.95 * len(sample)
                return (enc, b"") if ok else None
    if texty and b"\0" not in data:
        return "latin-1", b""
    return None


def text_of(data, texty=False):
    """data as text (text_codec), or None."""
    codec = text_codec(data, texty)
    return None if codec is None else data[len(codec[1]):].decode(codec[0])


def scan_dir(d, anon, paper):
    """Text scan of the files of a paper package with a SCAN_SUFFIX suffix (its .bib and .sty files name
    other people)."""
    hits = []
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.suffix in SCAN_SUFFIX:
            text = text_of(f.read_bytes(), texty=True)
            if text is not None:
                hits += scan_text(text, f.relative_to(OUT).as_posix(), anon, paper)
    return hits


MAX_DEPTH = 4
READ_ERRORS = (zipfile.BadZipFile, NotImplementedError, RuntimeError, OSError, EOFError, ValueError,
               zlib.error, lzma.LZMAError)


def members(data, name="", depth=0):
    """(where, name, bytes, kind) of what data holds packed, MAX_DEPTH levels deep: the members of a zip (an
    .npz, a torch file) and the content of a gzip, bzip2 or xz file (kind "member"), the Flate streams of a
    PDF (kind "stream"). A member that cannot be read comes with bytes None."""
    out = []
    if depth >= MAX_DEPTH:
        return out

    def add(where, inner, blob):
        out.append((where, inner, blob, "member"))
        if blob is not None:
            out.extend((where + w, n, b, k) for w, n, b, k in members(blob, inner, depth + 1))

    if data[:4] == b"PK\x03\x04":
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except READ_ERRORS:
            return [("::(zip directory)", name, None, "member")]
        with z:
            for info in z.infolist():
                if info.is_dir():
                    continue
                try:
                    blob = z.read(info)
                except READ_ERRORS:
                    blob = None
                add(f"::{info.filename}", info.filename, blob)
    elif data[:2] == b"\x1f\x8b" or (data[:3] == b"BZh" and data[4:10] == b"1AY&SY") or data[:6] == b"\xfd7zXZ\0":
        try:
            blob = (gzip.decompress(data) if data[:2] == b"\x1f\x8b" else
                    bz2.decompress(data) if data[:3] == b"BZh" else lzma.decompress(data))
        except READ_ERRORS:
            blob = None
        add("::unpacked", re.sub(r"\.(?:gz|bz2|xz)$", "", name), blob)
    elif data[:5] == b"%PDF-":
        view = memoryview(data)
        for k, m in enumerate(re.finditer(rb"stream\r?\n", data)):
            try:
                out.append((f"::stream{k}", "", zlib.decompressobj().decompress(view[m.end():]), "stream"))
            except zlib.error:
                pass  # not a Flate stream
    return out


def byte_hits(where, blob):
    return [f"{where}: {m.group().decode('latin-1')!r} -> {bytes(blob[max(0, m.start() - 30):m.end() + 30])!r}"
            for m in LEAK_ID_RE.finditer(blob)]


def scan_bytes(files, base=OUT):
    """LEAK_ID hits in the bytes of files and of what they hold packed (members()); a member that cannot be
    read counts as a hit."""
    hits = []
    for f in files:
        data, rel = f.read_bytes(), f.relative_to(base).as_posix()
        hits += byte_hits(rel, data)
        for where, _, blob, _ in members(data, f.name):
            hits += [f"{rel}{where}: cannot be read, so it cannot be scanned"] if blob is None \
                else byte_hits(rel + where, blob)
    return hits


def npy_header(raw):
    """(numpy, shape, fortran order, dtype) of a .npy file; ValueError if it is not one numpy reads."""
    import numpy as np
    fp = io.BytesIO(raw)
    version = np.lib.format.read_magic(fp)
    read = {(1, 0): np.lib.format.read_array_header_1_0, (2, 0): np.lib.format.read_array_header_2_0}.get(version)
    if read is None:
        raise ValueError(f".npy format {version} is not read here")
    return (np,) + tuple(read(fp))


def npy_text(raw):
    """The strings of a .npy array as text: the elements of a str or bytes array, the str and bytes fields
    of a structured one, and for an array of Python objects the Latin-1 view of its pickle, where strings
    sit as they are; "" for numbers. ValueError if it cannot be read."""
    np, _, _, dtype = npy_header(raw)
    if dtype.hasobject:
        return raw.decode("latin-1")
    names = [n for n in dtype.names or () if dtype.fields[n][0].kind in "US"]
    if dtype.kind not in "US" and not names:
        return ""
    a = np.lib.format.read_array(io.BytesIO(raw), allow_pickle=False)
    cols = [a[n] for n in names] if names else [a]
    return "\n".join(x.decode("latin-1") if isinstance(x, bytes) else str(x)
                     for c in cols for x in np.asarray(c).ravel().tolist())


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_text(data):
    """The text chunks (tEXt, zTXt, iTXt) of a PNG as text; ValueError if one cannot be read."""
    out, pos = [], 8
    while pos + 8 <= len(data):
        n, kind = int.from_bytes(data[pos:pos + 4], "big"), data[pos + 4:pos + 8]
        body, pos = data[pos + 8:pos + 8 + n], pos + 12 + n
        try:
            if kind == b"tEXt":
                out.append(body.decode("latin-1").replace("\0", ": ", 1))
            elif kind == b"zTXt":
                key, _, rest = body.partition(b"\0")
                out.append(key.decode("latin-1") + ": " + zlib.decompress(rest[1:]).decode("latin-1"))
            elif kind == b"iTXt":
                key, _, rest = body.partition(b"\0")
                flag, rest = rest[0], rest[2:]
                _, _, rest = rest.partition(b"\0")
                tkey, _, text = rest.partition(b"\0")
                text = zlib.decompress(text) if flag else text
                out.append(key.decode("latin-1") + ": " + tkey.decode("utf-8", "replace") + " "
                           + text.decode("utf-8", "replace"))
        except (zlib.error, IndexError) as e:
            raise ValueError(f"PNG {kind.decode('latin-1')} chunk: {e}") from None
        if kind == b"IEND":
            break
    return "\n".join(out)


def blob_text(name, data):
    """The text a shipped file or member holds: the strings of a .npy array, the text chunks of a PNG, or
    the file itself as text (text_codec); None if it holds none. ValueError if it cannot be read."""
    if data[:6] == b"\x93NUMPY":
        return npy_text(data)
    if data[:8] == PNG_MAGIC:
        return png_text(data)
    return text_of(data, texty(name))


# Hexadecimal tokens that may name a git object (7 to 40 digits, at least one of them a letter).
HEX_ID = re.compile(r"(?<![0-9A-Za-z])(?=[0-9]*[a-f])[0-9a-f]{7,40}(?![0-9A-Za-z])")


def repo_object_ids(tokens):
    """The tokens that name an object of this repository (a commit, tree or blob, also abbreviated or
    ambiguous); None if git cannot tell (not a checkout, no git). Reads only."""
    tokens = sorted(set(tokens))
    if not tokens:
        return set()
    try:
        p = subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), "cat-file", "--batch-check"],
                           input="\n".join(tokens) + "\n", stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                           text=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    answers = p.stdout.splitlines()
    if len(answers) != len(tokens):
        return None
    return {t for t, a in zip(tokens, answers) if not a.endswith(" missing")}


def pdf_text(pdf):
    if shutil.which("pdftotext") is None:
        raise BuildError("pdftotext not found on PATH (needed for the PDF leak scan)")
    p = subprocess.run(["pdftotext", str(pdf), "-"], stdout=subprocess.PIPE, text=True,
                       errors="replace")
    return p.stdout


PDF_TZ = re.compile(r"(?m)^(CreationDate|ModDate):\s*\S*?([+-]\d\d(?::?\d\d)?)\s*$")


def scan_pdf(pdf, anon, paper, where=None, supp=False):
    """The text and the metadata (Info and XMP) of a PDF; its dates must be in UTC."""
    where = where or pdf.name
    hits = scan_text(pdf_text(pdf), where, anon, paper, supp)
    if shutil.which("pdfinfo"):
        for args in (["-isodates"], ["-meta"]):
            info = subprocess.run(["pdfinfo", *args, str(pdf)], stdout=subprocess.PIPE, text=True,
                                  errors="replace").stdout
            hits += scan_text(info, where + " (metadata)", anon, paper, supp)
            hits += [f"{where} (metadata): {m.group(1)} in the time zone {m.group(2)}; dates must be in UTC"
                     for m in PDF_TZ.finditer(info) if m.group(2).strip("+-:0")]
    return hits


PDF_DATE = re.compile(rb"(/(?:CreationDate|ModDate)\s*\(D:)(\d{14})([+-])(\d\d)'(\d\d)('?\))")


def pdf_dates_to_utc(data):
    """data (a PDF) with the dates of its Info dictionary written in UTC: D:YYYYMMDDHHmmSS+hh'mm' becomes the
    same instant +00'00', of the same length, so the cross-reference offsets hold. None if nothing changes
    (dates inside compressed object streams are not reached: scan_pdf checks those)."""
    def utc(m):
        delta = datetime.timedelta(hours=int(m.group(4)), minutes=int(m.group(5)))
        t = datetime.datetime.strptime(m.group(2).decode(), "%Y%m%d%H%M%S")
        t = t - delta if m.group(3) == b"+" else t + delta
        return m.group(1) + t.strftime("%Y%m%d%H%M%S").encode() + b"+00'00" + m.group(6)
    new = PDF_DATE.sub(utc, data)
    return None if new == data else new


def rewritten(data, name, subst):
    """data with subst applied to its text, kept in its encoding (text_codec), or to the string arrays of an
    .npz or .npy; None if nothing changes or data holds no text. ValueError if an .npz member cannot be read."""
    if not subst:
        return None
    if data[:4] == b"PK\x03\x04" and name.endswith(".npz"):
        return subst_npz(data, subst)
    if data[:6] == b"\x93NUMPY":
        return subst_npy(data, subst)
    if data[:5] == b"%PDF-" or data[:8] == PNG_MAGIC:
        return None
    codec = text_codec(data, texty(name))
    if codec is None:
        return None
    enc, bom = codec
    text = new = data[len(bom):].decode(enc)
    for pat, rep in subst:
        new = re.sub(pat, rep, new)
    return None if new == text else bom + new.encode(enc)


def shipped_texts(f):
    """(where, kind, text or None, blob) for a shipped file and what it holds packed; text None where there
    is none, and the error message for a member that cannot be read."""
    data = f.read_bytes()
    for where, name, blob, kind in [("", f.name, data, "member")] + members(data, f.name):
        if blob is None:
            yield where, "unreadable", "cannot be read", None
            continue
        if kind == "stream":
            yield where, "stream", None, blob
            continue
        try:
            yield where, "member", blob_text(name, blob), blob
        except ValueError as e:
            yield where, "unreadable", f"cannot be read ({e})", blob


def anonymize_shipped(d):
    """Rewrite in a supplement what would identify the authors and can be rewritten: the ids of this
    repository's git objects in every text file and string array (run records name the commit that ran, in
    code_commit.txt, and blobs, in the index lines of code_diff.patch; a reviewer could look one up and find
    the authors' public repository) become zeros, and the Info dates of every PDF are written in UTC.
    Returns the files whose ids were replaced."""
    files = sorted(p for p in d.rglob("*") if p.is_file())
    tokens = set()
    for f in files:
        for _, kind, text, _ in shipped_texts(f):
            if kind == "member" and text:
                tokens.update(HEX_ID.findall(text))
    ids = repo_object_ids(tokens) or set()
    subst = [(re.compile(r"(?<![0-9A-Za-z])(?:" + "|".join(map(re.escape, sorted(ids, key=len, reverse=True)))
                         + r")(?![0-9A-Za-z])"), lambda m: "0" * len(m.group()))] if ids else []
    changed = []
    for f in files:
        data = f.read_bytes()
        try:
            new = rewritten(data, f.name, subst)
        except ValueError:
            new = None  # the scan reports the unreadable member
        if new is not None:
            changed.append(f)
        if f.suffix.lower() == ".pdf":
            new = pdf_dates_to_utc(new or data) or new
        if new is not None:
            f.write_bytes(new)
    return changed


def scan_shipped(name, d, paper):
    """Leak scan of a supplement: the name of every file; for every file and every member it holds packed,
    the raw bytes against LEAK_ID and the text (text_codec, string arrays, PNG text) against the supplement
    patterns; the text and metadata of every PDF (scan_pdf); hexadecimal tokens anywhere against the git
    objects of this repository. A member that cannot be read is a hit: it cannot be scanned."""
    hits, tokens = [], {}
    for f in sorted(p for p in d.rglob("*") if p.is_file()):
        rel = f.relative_to(d).as_posix()
        hits += scan_text(rel, f"{name} (file name)", True, paper, supp=True)
        for where, kind, text, blob in shipped_texts(f):
            at = f"{name}/{rel}{where}"
            if kind == "unreadable":
                hits.append(f"{at}: {text}, so it cannot be scanned")
            if blob is None:
                continue
            hits += byte_hits(at, blob)
            if kind == "member" and text is not None:
                hits += scan_text(text, at, True, paper, supp=True)
            for t in HEX_ID.findall(text if kind == "member" and text is not None else blob.decode("latin-1")):
                tokens.setdefault(t, at)
        if f.suffix.lower() == ".pdf":
            # the extended version is a paper: its references name other people, as in the paper builds
            hits += scan_pdf(f, True, paper, where=f"{name}/{rel}", supp=f.name != "extended_version.pdf")
    ids = repo_object_ids(tokens)
    if ids is None:
        print(f"[note] {name}: not in a git checkout, so git object ids were not checked")
    else:
        hits += [f"{tokens[t]}: {t!r} is a git object of this repository" for t in sorted(ids)]
    return hits


def make_zip(d, zpath, files=None):
    if zpath.exists():
        zpath.unlink()
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(d.rglob("*")) if files is None else files:
            if f.is_file():
                z.write(f, f.relative_to(d).as_posix())


# --- code supplements -----------------------------------------------------------------
# Lab paths in the code are replaced by a neutral root; these files are lab tooling only.
SUPP_SKIP = {"build_papers.sh", "kaggle_session.sh", "kaggle_heff.sh", "kaggle_split.sh",
             "make_tt_fonts.py"}
SUPP_SUBST = [(r"/mnt/data/khoitm8", "/path/to/workdir"), (r"\bon lab09\b", "on the compute server"),
              # the working folder of the paper B runs on the Jupyter server
              (r"/home/jovyan/cfm-research", "/path/to/workdir"),
              # an agent's scratch folder, whose name carries the user's home folder (pip freeze lines)
              (r"/tmp/claude-\d+/[^/\s]+/[0-9a-f-]{36}/scratchpad", "/path/to/scratch"),
              # pip freeze lines of editable installs from a personal repository (other projects of
              # the same environment)
              (r"(?m)^-e (?:git|hg|svn|bzr)\+\S+", "# an editable install from a version-control URL (left out)"),
              (r"(?m)^([A-Za-z0-9._-]+) @ (?:git|hg|svn|bzr)\+\S+", r"\1  # installed from a version-control URL (left out)"),
              # the repository's name leads to the authors' public repository (pyproject.toml and uv.lock
              # rename it consistently, so uv sync --locked still holds)
              (r"cfm-collapse", "supplement")]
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
                "scripts/theory/paperA_draw_geometry.py --write-draws"),
               ("paperA_proofs_20261203/cifar2000_seed0.npz",
                "the 2000-image CIFAR-10 instance of the handoff bound as an array (36 MB)",
                "scripts/theory/paperA_cifar_instance.py"),
               ("cifar_composition_neardup_20261210/data_seed0_plus_train*.npz",
                "the two 2001-image near-duplicate CIFAR-10 instances as arrays (74 MB each)",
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


def stale_sources(target):
    """How submit/pdf/<target>.pdf differs from a build of the current sources, by the record its build
    left in submit/aux (source and PDF hashes, so mtimes do not matter): None if there is no PDF, an
    empty list if it is such a build."""
    pdf = PDF_DIR / f"{target}.pdf"
    if not pdf.exists():
        return None
    try:
        record = json.loads((OUT / "aux" / f"{target}.sources.json").read_text(encoding="utf-8"))
        built, pdf_sha = record["sources"], record["pdf_sha256"]
        if not isinstance(built, dict) or not isinstance(pdf_sha, str):
            raise TypeError("not a record of build_paper")
    except (OSError, ValueError, KeyError, TypeError):
        return ["no record of its sources in submit/aux"]
    now = source_digest(target)
    changed = sorted(k for k in built.keys() | now.keys() if built.get(k) != now.get(k))
    problems = []
    if changed:
        more = f" and {len(changed) - 3} more" if len(changed) > 3 else ""
        problems.append("changed since: " + ", ".join(changed[:3]) + more)
    if file_sha256(pdf) != pdf_sha:
        problems.append("the PDF is not the one its build wrote")
    return problems


def check_built(target):
    """Why submit/pdf/<target>.pdf is not a build of the current sources (empty if it is)."""
    stale = stale_sources(target)
    if stale is None:
        return [f"build {target} first"]
    if stale:
        return [f"submit/pdf/{target}.pdf is not a build of the current sources ({'; '.join(stale)}); "
                f"rebuild {target}"]
    return []


def git_state():
    """(tracked, changed): files git tracks and tracked files that differ from HEAD, as paths under the
    checkout; None outside a git checkout or without git. Reads only: git status with
    --no-optional-locks does not write the index back, while git diff would refresh it."""
    def git(*args):
        return subprocess.run(["git", "--no-optional-locks", "-C", str(ROOT), *args], stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL, check=True).stdout.decode("utf-8", "surrogateescape")
    try:
        top = Path(git("rev-parse", "--show-toplevel").strip())
        tracked = {top / s for s in git("ls-files", "-z", "--full-name").split("\0") if s}
        fields = git("status", "--porcelain=v1", "-z", "--untracked-files=no").split("\0")
    except (OSError, subprocess.CalledProcessError):
        return None
    changed, k = set(), 0
    while k < len(fields):
        entry, k = fields[k], k + 1
        if len(entry) > 3:
            changed.add(top / entry[3:])
            if "R" in entry[:2] or "C" in entry[:2]:
                k += 1  # a rename or copy is followed by its source path
    return tracked, changed


def build_supp(name, notes):
    paper = "paper_theory" if name == "supp_A" else "paper_mechanism"
    tex = (ROOT / paper / "main.tex").read_text(encoding="utf-8")
    if name == "supp_A":
        # A_icml_conf / A_iclr_conf point to "the supplementary material" for the material they cut;
        # the full anonymous ICML build (from main.tex) carries it, so it must be a build of the
        # current sources that passed its checks (build_paper records both). The conference PDF cites
        # results of this extended version by number (\SUPP* macros) and the extended version maps
        # the conference numbers (its concordance paragraph); both are written from submit/aux, so
        # check them against the packages that were actually built.
        problems = check_built("A_icml_conf") + check_built("A_icml")
        problems = problems or check_concordance("icml")
        # A_iclr_conf prints the numbers of A_iclr (the ICLR extended version, not shipped here);
        # that pair is checked when both are builds of the current sources, and otherwise only
        # reported: rebuild both and rerun supp_A (or make_concordance_A.py --check) before an ICLR
        # submission.
        if not check_built("A_iclr_conf") + check_built("A_iclr"):
            problems += check_concordance("iclr")
        else:
            print("[note] supp_A: A_iclr_conf/A_iclr not built from the current sources, "
                  "ICLR numbering not checked")
        if problems:
            raise BuildError("supp_A: " + "; ".join(problems))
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
                             "make_cifar_composition_figure.py",
                             # writes the omitted seed draws (RES_OMIT) and the geometry the paper reads off them
                             "paperA_draw_geometry.py"})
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
    shipped = []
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
        shipped.append(f)
    subst = SUPP_SUBST
    res_files, res_sources = copy_results(name, dst, subst, tex)
    shipped += res_sources
    if name == "supp_A":
        figures = Path("paper_theory/figures")
        (dst / figures).mkdir(parents=True, exist_ok=True)
        for file in ["fig_cifar_composition.json", "fig_cifar_curve.json", "fig_cifar_composition.pdf"]:
            shutil.copy2(ROOT / figures / file, dst / figures / file)
            shipped.append(ROOT / figures / file)
    write_supp_readme(name, dst, tex, res_files)
    if name == "supp_A":
        shutil.copy2(PDF_DIR / "A_icml.pdf", dst / "extended_version.pdf")
        with open(dst / "README.md", "a", encoding="utf-8") as fh:
            fh.write("\n## Extended version\n\n`extended_version.pdf` is the paper with the full appendix. "
                     "The conference PDF refers to it as the supplementary material for the copy-detection "
                     "sweep, the fixed-step stress-test comparison, the per-source trapping test, the "
                     "orientation scans, the post-handoff envelope and retention rule with their proofs, "
                     "and the incomplete learned grid in d = 8 and d = 32.\n")
    # Rewrite what can be rewritten (git object ids, PDF dates), then scan everything that ships, the
    # extended version included (scan_shipped).
    ids_in = anonymize_shipped(dst)
    if ids_in:
        names = [f.relative_to(dst).as_posix() for f in ids_in]
        with open(dst / "README.md", "a", encoding="utf-8") as fh:
            fh.write("\n## Anonymisation\n\nGit object ids of the code's repository are replaced by zeros in "
                     + ", ".join(f"`{n}`" for n in names[:6]) + (f" and {len(names) - 6} more files"
                                                                  if len(names) > 6 else "") + ".\n")
    leaks = scan_shipped(name, dst, "A" if name == "supp_A" else "B")
    if leaks:
        raise BuildError(f"{name}: leak scan failed:\n  " + "\n  ".join(leaks[:30]))
    # The zip is what a clean checkout would give only if every shipped file is committed as it is.
    state = git_state()
    if state is not None:
        tracked, changed = state
        for what, bad in [("not tracked by git", [f for f in shipped if f not in tracked]),
                          ("changed since the last commit", [f for f in shipped if f in changed])]:
            if bad:
                names = [f.relative_to(ROOT).as_posix() for f in bad]
                print(f"[note] {name}: {len(names)} shipped files {what}: " + ", ".join(names[:6])
                      + (", ..." if len(names) > 6 else ""))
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
# Working notes in results/ folders that no script reads, written in another language than the papers'
# (they name a compute server too): they stay in the repository and out of the supplements.
RES_SKIP_NAME = re.compile(r"^NOTES_vi\.md$")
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
    """Copy the results/ entries of a supplement; returns the shipped paths and their source files."""
    copied, sources = [], []
    omit = {q.resolve() for pat, _, _ in RES_OMIT[name] for q in (ROOT / "results").glob(pat)}
    named = tex_results(tex)
    missing = [r for r in named if not (ROOT / "results" / r).exists()]
    if missing:
        raise BuildError(f"{name}: results/ folders named in the paper do not exist: {missing}")
    # every results/ path the paper names is shipped at the same relative path (panel item S8, 2026-12-05)
    res_root = (ROOT / "results").resolve()
    outside = []
    for r in sorted(set(referenced_results(name, dst)) | set(named)):
        src = ROOT / "results" / r
        target = dst / "results" / r
        if res_root not in src.resolve().parents:
            print(f"[note] {name}: results/{r} is a link out of results/; its files are packed from there")
        # Links inside it are not packed (rglob does not enter linked folders either). The staging links
        # of neardup_handoff_bound.py point to files that ship at their own paths (the script remakes the
        # links); a link out of results/ would pull in files nobody chose to ship, so it is reported.
        items = [src] if src.is_file() else sorted(src.rglob("*"))
        for f in items:
            if f.is_symlink():
                if res_root not in f.resolve().parents:
                    outside.append(f.relative_to(ROOT).as_posix())
                continue
            if not f.is_file() or f.suffix in RES_SKIP_SUFFIX or f.resolve() in omit or RES_SKIP_NAME.search(f.name):
                continue
            out = target if src.is_file() else target / f.relative_to(src)
            out.parent.mkdir(parents=True, exist_ok=True)
            # Text of any encoding and the string arrays of .npz/.npy files get the substitutions (a lab path,
            # say, in NumPy's build configuration); everything else, and text without a match, ships byte
            # for byte, and the leak scans see it.
            try:
                new = rewritten(f.read_bytes(), f.name, subst)
            except ValueError as e:
                raise BuildError(f"{name}: {f.relative_to(ROOT).as_posix()}: {e}") from None
            if new is None:
                shutil.copy2(f, out)
            else:
                out.write_bytes(new)
            copied.append(out.relative_to(dst).as_posix())
            sources.append(f)
    if outside:
        print(f"[note] {name}: {len(outside)} links out of results/ not packed: " + ", ".join(outside[:6])
              + (", ..." if len(outside) > 6 else ""))
    return copied, sources


def subst_strings(np, a, subst):
    """The str or bytes array a with subst applied to every element; None if nothing changes."""
    old = [s.decode("latin-1") if isinstance(s, bytes) else s for s in a.ravel().tolist()]
    new = old
    for pat, rep in subst:
        new = [re.sub(pat, rep, s) for s in new]
    if new == old:
        return None
    if a.dtype.kind == "S":
        new = [s.encode("latin-1") for s in new]
    width = max([1, a.dtype.itemsize // (4 if a.dtype.kind == "U" else 1)] + [len(s) for s in new])
    dtype = np.dtype(f"{a.dtype.kind}{width}")
    return np.array(new, dtype=dtype.newbyteorder(">") if a.dtype.byteorder == ">" else dtype).reshape(a.shape)


def subst_npy(raw, subst):
    """The .npy file raw with subst applied to its strings if it is a str or bytes array; None if it is not
    or nothing changes. Arrays of Python objects are not unpickled: a path inside one stays as it is, and
    scan_shipped reads the strings of the pickle."""
    try:
        np, _, _, dtype = npy_header(raw)
    except (ImportError, ValueError):
        return None
    if dtype.kind not in "US":
        return None
    new = subst_strings(np, np.lib.format.read_array(io.BytesIO(raw), allow_pickle=False), subst)
    if new is None:
        return None
    buf = io.BytesIO()
    np.lib.format.write_array(buf, new, allow_pickle=False)
    return buf.getvalue()


def subst_npz(data, subst):
    """The .npz in data with subst applied to its string arrays, or None if none of them changes. The other
    members keep their bytes. ValueError if a member cannot be read."""
    try:
        zin = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        return None
    members, changed = [], False
    with zin:
        for info in zin.infolist():
            try:
                raw = zin.read(info)
            except READ_ERRORS as e:
                raise ValueError(f"member {info.filename} cannot be read ({e})") from None
            if info.filename.endswith(".npy"):
                new = subst_npy(raw, subst)
                if new is not None:
                    raw, changed = new, True
            members.append((info, raw))
    if not changed:
        return None
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as zout:
        for info, raw in members:
            # a fresh entry (the old one's extra fields describe the old sizes)
            entry = zipfile.ZipInfo(info.filename, date_time=info.date_time)
            entry.compress_type, entry.external_attr = info.compress_type, info.external_attr
            zout.writestr(entry, raw)
    return out.getvalue()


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
minutes. Training and sampling scripts rebuild those outputs from scratch; the image-scale
ones need a GPU and download CIFAR-10 or MNIST on first use. Many scripts write by default to
the `results/` folder that holds their saved outputs and replace the files there: to compare
a rerun with the saved results, run it in a copy of this folder, or pass a new output folder
where the script takes one (`--out`). Paths shown as `/path/to/workdir` stand for a local
working directory; set them on the command line or edit the default.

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


# Every target, ordered so that supp_A finds both pairs it checks (A_icml_conf/A_icml and
# A_iclr_conf/A_iclr) already built.
ALL_TARGETS = ["A_icml_conf", "A_iclr_conf", "A_icml", "A_iclr", "A_tmlr", "A_arxiv",
               "B_neurips", "B_tmlr", "B_iclr", "supp_A", "supp_B"]
# Built only when named on the command line.
ON_REQUEST = ["A_restyle_icml_conf", "B_restyle_neurips"]
assert set(ALL_TARGETS) | set(ON_REQUEST) == set(TARGETS) | {"supp_A", "supp_B"}, "ALL_TARGETS is out of date"


def main(argv):
    names = argv or ALL_TARGETS
    notes, ok = open_notes(), True
    for name in names:
        # A failed target must not leave an older, unchecked upload file behind.
        for stale in [OUT / f"{name}.zip", OUT / f"{name}_source.zip", PDF_DIR / f"{name}.pdf",
                      OUT / "aux" / f"{name}.sources.json"]:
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
