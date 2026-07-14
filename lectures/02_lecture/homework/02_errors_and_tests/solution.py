import importlib.util
import os

_spec = importlib.util.spec_from_file_location(
    "_solution_task",
    os.path.join(os.path.dirname(__file__), "task.py"),
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
app = _mod.app
