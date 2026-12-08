# Changelog

## 1.0.0

- Installable package with a `gitanalytics` command and `python -m gitanalytics`; `main.py` remains as a shim.
- Filters: `--branch`, `--since`, `--until`, `--author`.
- Authors merged by case-insensitive email and `.mailmap` (fixes duplicate authors).
- Lines added and removed per author, weekday and hour heatmap, busiest day, longest streak, most changed files.
- `--format json` and `--format csv`.
- Clear errors and exit code 1 for a bad path, an empty repository or filters that match nothing.
- Requires Python 3.10+. Tests and CI added.

Migration: replace `python main.py <path>` with `gitanalytics <path>`; text output gained sections but keeps the
"Commits by author" and "Commits by time" blocks.
