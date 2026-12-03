# EDM train.py with one compatibility shim for torch >= 2.2 (Sampler.__init__ takes no data_source).
import sys, os, runpy, torch.utils.data as tud
sys.path.insert(0, os.getcwd())
_orig = tud.Sampler.__init__
def _init(self, *args, **kwargs):
    _orig(self)
tud.Sampler.__init__ = _init
sys.argv = ["train.py"] + sys.argv[1:]
runpy.run_path("train.py", run_name="__main__")
