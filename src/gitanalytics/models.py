from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Commit:
    sha: str
    name: str
    email: str
    date: datetime
    files: dict[str, tuple[int, int]] = field(default_factory=dict)


@dataclass
class Author:
    name: str
    email: str
    commits: int = 0
    added: int = 0
    removed: int = 0


@dataclass
class Report:
    directory: str
    total_commits: int
    authors: list[Author]
    windows: dict[str, int]
    weekdays: dict[str, int]
    hours: list[int]
    busiest_day: tuple[str, int] | None
    longest_streak: int
    top_files: list[tuple[str, int]]
    lines_added: int
    lines_removed: int
