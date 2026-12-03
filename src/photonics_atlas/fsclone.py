"""Copy-on-write directory copies for temporary validation roots (tests, staging checks)."""

from __future__ import annotations

import ctypes
import os
import shutil
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any


def _clone_fn() -> Callable[[str, str], object]:
    """APFS copy-on-write clone (macOS clonefile): a copy of data/ takes no disk until a file in it is written, and a
    write changes only the copy. Elsewhere a plain copy."""
    if sys.platform != "darwin":
        return shutil.copy2
    clonefile = getattr(ctypes.CDLL(None, use_errno=True), "clonefile", None)
    if clonefile is None:  # macOS before 10.12
        return shutil.copy2
    clonefile.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_uint32]
    clonefile.restype = ctypes.c_int

    def clone(src: str, dst: str) -> object:
        if clonefile(os.fsencode(src), os.fsencode(dst), 0) != 0:
            shutil.copy2(src, dst)  # other volume or non-APFS
        return dst

    return clone


_CLONE = _clone_fn()


def clone_tree(src: Path, dst: Path, ignore: Any = None) -> Path:
    """shutil.copytree with copy-on-write clones of the files."""
    return Path(shutil.copytree(src, dst, ignore=ignore, copy_function=_CLONE))
