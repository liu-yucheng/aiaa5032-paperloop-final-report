"""Load the drawing helpers of make-figures.py without running its main pass."""

import importlib.util
import pathlib

_PATH = pathlib.Path(__file__).with_name("make-figures.py")
_SPEC = importlib.util.spec_from_file_location("group_figures", _PATH)
_MODULE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MODULE)

COLORS = _MODULE.COLORS
box = _MODULE.box
arrow = _MODULE.arrow
save = _MODULE.save
TEXT = "#262626"
PREVIEW = _MODULE.PREVIEW
ROOT = _MODULE.ROOT
