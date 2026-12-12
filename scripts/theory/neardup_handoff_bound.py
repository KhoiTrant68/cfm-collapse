"""Post-handoff bound for the near-duplicate composition runs (panel 2026-12-10, item S25).

Runs the unchanged test of paperA_handoff_bound.py (the a posteriori envelope after the two-atom handoff
and the single-atom retention rule of App. "A bound after the two-atom handoff") on the runs of
scripts/experiments/cifar_neardup_composition.py. Each near-duplicate instance is the seed-0 draw plus
one partner image (N = 2001), so it is run once per instance, with the instance loaded from the data file
of that run and the solver's own classes in place of the replay classes (the solver already uses the
corrected classifier, classify_profile).

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.neardup_handoff_bound [--procs 16]
Output: results/cifar_composition_neardup_20261210/handoff_bound_train{partner}/summary.json, per_source.csv
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys

import numpy as np

from scripts.theory import paperA_handoff_bound as hb

RUN = pathlib.Path("results/cifar_composition_neardup_20261210")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--procs", type=int, default=16)
    args = ap.parse_args()
    summary = json.loads((RUN / "summary.json").read_text())
    # Before any work: paperA_handoff_bound.py reads every pair_*.json of a run's staging folder, and this
    # script replaces only its own links there.
    bad = []
    for rec in summary["pairs"]:
        want = f"pair_{rec['instance_index_in_draw']}_{rec['instance_index_partner']}_B1.json"
        for name in rec["runs"]:
            gdir = RUN / f"handoff_bound_input_train{rec['partner']}" / name
            if (gdir.exists() or gdir.is_symlink()) and not gdir.is_dir():
                bad.append(f"{gdir} (not a folder; the staging folder goes there)")
            for p in sorted(gdir.glob("pair_*.json")) if gdir.is_dir() else []:
                if p.name != want:
                    bad.append(f"{p} (another pair file, which the bound would read as well)")
                elif not p.is_symlink():
                    bad.append(f"{p} (not a symbolic link; the staging link goes there)")
    if bad:
        raise SystemExit("remove these staging entries first:\n  " + "\n  ".join(bad))
    for rec in summary["pairs"]:
        data = np.load(rec["data"])
        X = data["X"].astype(np.float64)
        i, j = rec["instance_index_in_draw"], rec["instance_index_partner"]
        groups, replay_dir = {}, RUN / f"handoff_bound_input_train{rec['partner']}"
        replay_dir.mkdir(exist_ok=True)
        for name in rec["runs"]:
            src = RUN / name / f"pair_{i}_{j}_B1.json"
            d = json.loads(src.read_text())
            replay = {f"{i}/{j}": {str(float(r["ratio"])): {"classes": r["classes"]} for r in d["rows"]}}
            g = f"neardup_{name}"
            (replay_dir / f"{g}.json").write_text(json.dumps(replay))
            # the run directory holds both instances' files; give the checker this instance's file only,
            # through a relative link made afresh on each run, so a moved or copied checkout still resolves it
            gdir = replay_dir / name
            gdir.mkdir(exist_ok=True)
            link = gdir / src.name
            if link.is_symlink():
                link.unlink()
            elif link.exists():
                raise SystemExit(f"{link} is not a symbolic link (the staging link to {src} goes there); remove it")
            link.symlink_to(os.path.relpath(src, gdir))
            groups[g] = gdir
        hb.GROUPS = groups
        hb.REPLAY = replay_dir
        hb.OUT = RUN / f"handoff_bound_train{rec['partner']}"
        hb.load = lambda X=X: (X, None)
        hb._G.clear()
        sys.argv = ["paperA_handoff_bound", "--groups", *groups, "--procs", str(args.procs)]
        print(f"== pair {i}/{j} (train {rec['in_draw']} + {rec['partner']}), groups {list(groups)}", flush=True)
        hb.main()


if __name__ == "__main__":
    main()
