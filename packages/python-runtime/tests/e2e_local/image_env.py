"""A minimal "image" interpreter for the local e2e: a venv holding only lokstep-runtime and its
dependency closure, as a Docker image would.

The development venv installs ``lokstep_runtime`` editable (its code lives in ``src/``, outside
site-packages), and ``lokstep-runtime hash`` rightly refuses that ("not installed in this
image"). So the run builds ``<run_dir>/image-venv`` with ``python -m venv --without-pip`` (no
download) and copies into its site-packages, without ``__pycache__``:

- ``src/lokstep_runtime`` (a plain, non-editable copy of the code under test);
- the runtime's installed distribution metadata and its dependency closure (``cryptography``,
  ``cffi``, ``pycparser``, ``httpx``, ``httpcore``, ``h11``, ``anyio``, ``certifi``, ``idna``,
  ``typing_extensions``) from the development venv.

Every runtime command of the run (``hash``, the CI subcommands and each validation) runs with
``<image-venv>/bin/python -I -B``: no script directory, no user site, no ``PYTHON*`` variables,
no bytecode written, so the R28 code-path check sees what it sees in a real image and the hashed
site-packages stays unchanged for the whole run.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import sysconfig
from pathlib import Path

import lokstep_runtime

CLOSURE = {
    "loknuslabs_lokstep_runtime",
    "cryptography",
    "cffi",
    "_cffi_backend",
    "pycparser",
    "httpx",
    "httpcore",
    "h11",
    "anyio",
    "certifi",
    "idna",
    "sniffio",
    "typing_extensions",
}


def _top_name(entry: str) -> str:
    name = entry.split(".", 1)[0] if not entry.endswith(".dist-info") else entry
    name = re.sub(r"-[^-]+\.dist-info$", "", name)
    return re.sub(r"[-.]+", "_", name).lower()


def make_image_venv(run_dir: Path) -> Path:
    """Create the image venv and return its interpreter."""
    venv = run_dir / "image-venv"
    subprocess.run(
        [sys.executable, "-m", "venv", "--without-pip", str(venv)], check=True, timeout=120
    )
    python = venv / "bin" / "python"
    target = Path(
        subprocess.run(
            [str(python), "-I", "-c", "import sysconfig; print(sysconfig.get_paths()['purelib'])"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    )
    source = Path(sysconfig.get_paths()["purelib"])
    ignore = shutil.ignore_patterns("__pycache__", "*.pyc")
    for entry in sorted(source.iterdir()):
        if _top_name(entry.name) not in CLOSURE:
            continue
        if entry.is_dir():
            shutil.copytree(entry, target / entry.name, symlinks=True, ignore=ignore)
        else:
            shutil.copy2(entry, target / entry.name)
    package = Path(lokstep_runtime.__file__).parent
    shutil.copytree(package, target / "lokstep_runtime", ignore=ignore)
    return python
