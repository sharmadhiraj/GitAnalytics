# GitAnalytics

Python CLI (`src/gitanalytics/`): `collector.py` runs one `git log --numstat` and parses it, `analyzer.py` builds a
`Report`, `formatters.py` renders text, JSON or CSV, `cli.py` wires the options.

- Setup: `pip install -e ".[dev]"`. Check: `ruff check . && ruff format --check . && pytest`.
- Tests build throwaway git repos with fixed dates (`tests/conftest.py`); pass explicit UTC offsets to date filters.
- Keep `main.py` as a thin shim so `python main.py <path>` keeps working.
