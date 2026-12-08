from collections import Counter
from datetime import date, datetime, timedelta, timezone

from gitanalytics.models import Author, Commit, Report

WINDOWS = {
    "last 1 hour": timedelta(hours=1),
    "last 1 day": timedelta(days=1),
    "last 1 week": timedelta(weeks=1),
    "last 1 month": timedelta(days=30),
    "last 1 year": timedelta(days=360),
}
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def analyze(commits: list[Commit], directory: str, now: datetime | None = None, top: int = 10) -> Report:
    now = now or datetime.now(timezone.utc)
    authors = _authors(commits)
    days = Counter(commit.date.date() for commit in commits)
    busiest = max(days.items(), key=lambda item: (item[1], item[0])) if days else None
    return Report(
        directory=directory,
        total_commits=len(commits),
        authors=authors,
        windows=_windows(commits, now),
        weekdays=_weekdays(commits),
        hours=_hours(commits),
        busiest_day=(busiest[0].isoformat(), busiest[1]) if busiest else None,
        longest_streak=_longest_streak(days),
        top_files=_top_files(commits, top),
        lines_added=sum(author.added for author in authors),
        lines_removed=sum(author.removed for author in authors),
    )


def _authors(commits: list[Commit]) -> list[Author]:
    by_email: dict[str, Author] = {}
    for commit in commits:
        author = by_email.setdefault(commit.email.lower(), Author(commit.name, commit.email))
        author.commits += 1
        for added, removed in commit.files.values():
            author.added += added
            author.removed += removed
    return sorted(by_email.values(), key=lambda author: (-author.commits, author.name))


def _windows(commits: list[Commit], now: datetime) -> dict[str, int]:
    return {
        label: sum(1 for commit in commits if timedelta(0) <= now - commit.date < span)
        for label, span in WINDOWS.items()
    }


def _weekdays(commits: list[Commit]) -> dict[str, int]:
    counts = Counter(commit.date.weekday() for commit in commits)
    return {name: counts.get(index, 0) for index, name in enumerate(WEEKDAYS)}


def _hours(commits: list[Commit]) -> list[int]:
    counts = Counter(commit.date.hour for commit in commits)
    return [counts.get(hour, 0) for hour in range(24)]


def _longest_streak(days: Counter[date]) -> int:
    longest = current = 0
    previous = None
    for day in sorted(days):
        current = current + 1 if previous and day - previous == timedelta(days=1) else 1
        longest = max(longest, current)
        previous = day
    return longest


def _top_files(commits: list[Commit], limit: int) -> list[tuple[str, int]]:
    counts = Counter(path for commit in commits for path in commit.files)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:limit]
