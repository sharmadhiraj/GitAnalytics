# Git Analytics

Fast, zero-config insights for any git repository: commits per author, lines changed, activity heatmap, streaks and
the most changed files. Readable in the terminal, scriptable as JSON or CSV.

## Install

```
pip install .
```

Python 3.10 or newer. The only dependency is GitPython.

## Usage

```
gitanalytics                      # analyze the current directory
gitanalytics /path/to/repo        # analyze another repository
gitanalytics --since "2 weeks ago" --author ann
gitanalytics --branch develop --format json
```

| Option | Meaning |
|---|---|
| `--branch REV` | branch, tag or revision (default `HEAD`) |
| `--since DATE`, `--until DATE` | limit the date range |
| `--author PATTERN` | only matching authors |
| `--top N` | how many most changed files to list (default 10) |
| `--format text\|json\|csv` | output format (CSV lists authors) |

Authors are merged by email (case-insensitive) and respect `.mailmap`. Without installing, `python main.py [path]`
still works from a clone.

## Example

```
==========================================================================================
Repository directory: /Users/dhirajsharma/Drive/Desk/Personal/Projects/Python/GitAnalytics
Total commits found: 13
Lines added: 492, removed: 361
==========================================================================================
Commits by author:
13 commits (100.0%) +492/-361 from Dhiraj Sharma <sharmadhiraj.np@gmail.com>
==========================================================================================
Commits by time:
0 commits (0.0%) in last 1 hour
0 commits (0.0%) in last 1 day
0 commits (0.0%) in last 1 week
0 commits (0.0%) in last 1 month
2 commits (15.4%) in last 1 year
==========================================================================================
Commits by weekday:
Mon     0 
Tue     1 ####
Wed     2 ########
Thu     8 ##############################
Fri     1 ####
Sat     0 
Sun     1 ####
==========================================================================================
Commits by hour of day:
08h     5 ##############################
09h     2 ############
10h     2 ############
16h     1 ######
17h     1 ######
19h     2 ############
==========================================================================================
Busiest day: 2019-01-24 (8 commits)
Longest streak: 1 day(s) in a row
==========================================================================================
Most changed files:
8 commits  main.py
4 commits  .gitignore
4 commits  README.md
4 commits  committer.py
3 commits  requirements.txt
==========================================================================================
```

## What you get

- Total commits, lines added and removed
- Commits per author with percentage and lines changed
- Commits in the last hour, day, week, month and year
- Commits by weekday and hour of day (author local time)
- Busiest day and longest streak of consecutive days
- Most changed files

## Development

```
pip install -e ".[dev]"
ruff check . && pytest
```

## Upgrading from the old script

`python main.py <path>` still works. Output now includes more sections, and `gitanalytics` is the preferred command.
See [CHANGELOG.md](CHANGELOG.md).

## Feedback

Suggestions, bug reports and contributions are welcome.
