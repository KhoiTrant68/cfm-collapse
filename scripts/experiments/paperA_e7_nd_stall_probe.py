"""Diagnose why ROS2 arms of the d-dimensional learned composition do not finish: integrates one arm of a
trained field (field.pt of paperA_e7_learned_composition_nd) with an instrumented copy of
learned_composition.ros2_states that logs, every K iterations, the number of unfinished sources, their tau and
step sizes, for a wall-clock budget.

    python -m scripts.experiments.paperA_e7_nd_stall_probe --run d8_cfm_x_s_seed0 --r 0.9 --minutes 20
"""
import argparse, inspect, math, pathlib, time, textwrap
import torch
import scripts.theory.learned_composition as lc
from scripts.experiments.paperA_e7_learned_composition_nd import FieldND, OUT, learned_mean, sources, unit_vector, w_c, B

src = inspect.getsource(lc.ros2_states)
hook = ("        if _ % 2000 == 0:\n"
        "            _log(_, act, tau, h)\n")
src = src.replace("        if len(act) == 0:\n            break\n", "        if len(act) == 0:\n            break\n" + hook)
src = src.replace("def ros2_states(", "def ros2_probe(_log, _deadline, ")
src = src.replace("    for _ in range(max_iter):\n", "    for _ in range(max_iter):\n        if time.time() > _deadline:\n            _log(_, (nxt < len(stops)).nonzero().squeeze(1), tau, h); return None\n")
ns = dict(vars(lc)); ns["time"] = time
exec(textwrap.dedent(src), ns)

ap = argparse.ArgumentParser()
ap.add_argument("--run", required=True); ap.add_argument("--r", type=float, required=True)
ap.add_argument("--minutes", type=float, default=20)
a = ap.parse_args()
d = int(a.run.split("_")[0][1:]); variant = "_".join(a.run.split("_")[1:-1])
dev = "cuda"
f = FieldND(variant, d, unit_vector(d)).to(dev)
f.load_state_dict(torch.load(pathlib.Path(OUT) / a.run / "field.pt", map_location=dev)); f.eval()
w = a.r * w_c()
F = learned_mean(f, [B, -B, None], [(1 + w) / 2, (1 + w) / 2, -w], dev) if a.r > 0 else learned_mean(f, [B, -B], [0.5, 0.5], dev)
t0 = time.time()
def log(it, act, tau, h):
    ta, ha = tau[act], h[act]
    print(f"iter {it} t={time.time()-t0:.0f}s unfinished {len(act)}"
          + (f" tau min/median {ta.min():.3f}/{ta.median():.3f} h min/median {ha.min():.2e}/{ha.median():.2e}" if len(act) else ""), flush=True)
ns["ros2_probe"](log, t0 + 60 * a.minutes, F, sources(d).to(dev), rtol=1e-5)
print("done", time.time() - t0)
