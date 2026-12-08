import argparse
import sys

from gitanalytics import __version__
from gitanalytics.analyzer import analyze
from gitanalytics.collector import RepositoryError, collect_commits, open_repository
from gitanalytics.formatters import format_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="gitanalytics", description="Analyze a git repository.")
    parser.add_argument("directory", nargs="?", default=".", help="repository path (default: current directory)")
    parser.add_argument("--branch", default="HEAD", help="branch, tag or revision to analyze (default: HEAD)")
    parser.add_argument("--since", help="only commits after this date, e.g. 2025-01-01 or '2 weeks ago'")
    parser.add_argument("--until", help="only commits before this date")
    parser.add_argument("--author", help="only commits whose author matches this pattern")
    parser.add_argument("--top", type=int, default=10, help="number of most changed files to list")
    parser.add_argument("--format", choices=["text", "json", "csv"], default="text", help="output format")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        repo = open_repository(args.directory)
        commits = collect_commits(repo, args.branch, args.since, args.until, args.author)
    except RepositoryError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    if not commits:
        print("Error: no commits match the given filters", file=sys.stderr)
        return 1
    report = analyze(commits, repo.working_tree_dir or args.directory, top=args.top)
    print(format_report(report, args.format))
    return 0
