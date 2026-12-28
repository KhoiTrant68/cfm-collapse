# submit/

`build.py` builds the PDFs of the two papers and their code supplements. Run it from the repository root:

```bash
uv run python submit/build.py                        # everything
uv run python submit/build.py A_icml_conf supp_A     # only some targets
```

| Target | What it is | Output |
|:--|:--|:--|
| `A_icml_conf` | paper A, short version (`paper_theory/main_conf.tex`) in the ICML layout | `submit/pdf/A_icml_conf.pdf` |
| `A_icml` | paper A, extended version (`paper_theory/main.tex`) in the same layout | `submit/pdf/A_icml.pdf` |
| `B_neurips` | paper B (`paper_mechanism/main.tex`) in the NeurIPS layout | `submit/pdf/B_neurips.pdf` |
| `supp_A`, `supp_B` | the scripts each paper names and the results they read | `submit/supp_A.zip`, `submit/supp_B.zip` |

The papers need `latexmk` and `pdftotext`. `supp_A` also needs current builds of `A_icml_conf` and `A_icml`.

Every package is anonymous. Comments are stripped, the build starts clean, and the sources, the PDFs and every file of
the supplements are scanned for names, machine paths and open notes. A target fails when the scan finds something, when
a supplement passes 95 MB, or when the main body of `A_icml_conf` runs past page 8. The notes that were stripped are
listed in `submit/stripped_notes.txt`.

Before sharing a build, check the printed numbers against the saved outputs. Each run reads one version of paper A:

```bash
PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py
PAPER_A_TEX=paper_theory/main_conf.tex PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py
```
