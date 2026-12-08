import json
from datetime import datetime, timezone

import pytest

from gitanalytics.analyzer import analyze
from gitanalytics.cli import main
from gitanalytics.collector import RepositoryError, collect_commits, open_repository


def report_for(repo, **filters):
    handle = open_repository(str(repo))
    commits = collect_commits(handle, **filters)
    now = datetime(2025, 1, 10, tzinfo=timezone.utc)
    return analyze(commits, str(repo), now=now)


def test_authors_merge_by_case_insensitive_email(repo):
    report = report_for(repo)
    assert [(a.name, a.commits) for a in report.authors] == [("Ann", 2), ("Bob", 1)]


def test_lines_added_and_removed(repo):
    report = report_for(repo)
    assert report.lines_added == 3 + 1 + 1 + 1
    assert report.lines_removed == 0


def test_top_files_and_streak(repo):
    report = report_for(repo)
    assert report.top_files[0] == ("a.txt", 3)
    assert report.longest_streak == 2
    assert report.busiest_day[1] == 1


def test_heatmap(repo):
    report = report_for(repo)
    assert report.weekdays["Mon"] == 1
    assert report.hours[23] == 1
    assert sum(report.hours) == 3


def test_windows(repo):
    report = report_for(repo)
    assert report.windows["last 1 day"] == 1
    assert report.windows["last 1 week"] == 3


def test_filters(repo):
    assert report_for(repo, author="Bob").total_commits == 1
    assert report_for(repo, since="2025-01-08").total_commits == 1
    assert report_for(repo, until="2025-01-06T12:00:00+00:00").total_commits == 1


def test_empty_repository_raises(empty_repo):
    with pytest.raises(RepositoryError):
        collect_commits(open_repository(str(empty_repo)))


def test_not_a_repository(tmp_path):
    with pytest.raises(RepositoryError):
        open_repository(str(tmp_path / "missing"))


def test_cli_json(repo, capsys):
    assert main([str(repo), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["total_commits"] == 3


def test_cli_csv_and_text(repo, capsys):
    assert main([str(repo), "--format", "csv"]) == 0
    assert capsys.readouterr().out.splitlines()[1].startswith("Ann,")
    assert main([str(repo)]) == 0
    assert "Commits by author:" in capsys.readouterr().out


def test_cli_errors_exit_one(empty_repo, tmp_path, capsys):
    assert main([str(empty_repo)]) == 1
    assert main([str(tmp_path / "nope")]) == 1
    assert "Error" in capsys.readouterr().err


def test_cli_no_matches(repo, capsys):
    assert main([str(repo), "--author", "nobody"]) == 1
