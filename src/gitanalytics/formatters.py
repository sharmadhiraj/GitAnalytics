import csv
import io
import json
from dataclasses import asdict

from gitanalytics.models import Report

DIVIDER = "=" * 90
BAR_WIDTH = 30


def format_report(report: Report, output_format: str) -> str:
    return {"text": to_text, "json": to_json, "csv": to_csv}[output_format](report)


def _percent(count: int, total: int) -> float:
    return round(count / total * 100, 1) if total else 0.0


def _bar(count: int, peak: int) -> str:
    return "#" * round(count / peak * BAR_WIDTH) if peak else ""


def to_text(report: Report) -> str:
    total = report.total_commits
    lines = [DIVIDER, f"Repository directory: {report.directory}", f"Total commits found: {total}"]
    lines += [f"Lines added: {report.lines_added}, removed: {report.lines_removed}", DIVIDER]

    lines.append("Commits by author:")
    for author in report.authors:
        lines.append(
            f"{author.commits} commits ({_percent(author.commits, total)}%) "
            f"+{author.added}/-{author.removed} from {author.name} <{author.email}>"
        )
    lines.append(DIVIDER)

    lines.append("Commits by time:")
    for label, count in report.windows.items():
        lines.append(f"{count} commits ({_percent(count, total)}%) in {label}")
    lines.append(DIVIDER)

    peak = max(report.weekdays.values(), default=0)
    lines.append("Commits by weekday:")
    lines += [f"{day} {count:>5} {_bar(count, peak)}" for day, count in report.weekdays.items()]
    lines.append(DIVIDER)

    peak = max(report.hours, default=0)
    lines.append("Commits by hour of day:")
    lines += [f"{hour:02d}h {count:>5} {_bar(count, peak)}" for hour, count in enumerate(report.hours) if count]
    lines.append(DIVIDER)

    if report.busiest_day:
        lines.append(f"Busiest day: {report.busiest_day[0]} ({report.busiest_day[1]} commits)")
    lines += [f"Longest streak: {report.longest_streak} day(s) in a row", DIVIDER]

    lines.append("Most changed files:")
    lines += [f"{count} commits  {path}" for path, count in report.top_files]
    lines.append(DIVIDER)
    return "\n".join(lines)


def to_json(report: Report) -> str:
    return json.dumps(asdict(report), indent=2)


def to_csv(report: Report) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(["name", "email", "commits", "percent", "added", "removed"])
    for author in report.authors:
        writer.writerow(
            [
                author.name,
                author.email,
                author.commits,
                _percent(author.commits, report.total_commits),
                author.added,
                author.removed,
            ]
        )
    return buffer.getvalue()
