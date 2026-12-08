#!/usr/bin/env python3
import sys
from pathlib import Path

if sys.version_info < (3, 10):  # noqa: UP036
    sys.exit("GitAnalytics requires Python 3.10 or newer")

sys.path.insert(0, str(Path(__file__).parent / "src"))

from gitanalytics.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
