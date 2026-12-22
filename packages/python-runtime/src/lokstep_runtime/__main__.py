"""``python -I -m lokstep_runtime <command>``: the CLI without a script directory on sys.path."""

import sys

from lokstep_runtime.cli import main

sys.exit(main())
