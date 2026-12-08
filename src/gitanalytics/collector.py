from datetime import datetime

from git import Repo
from git.exc import GitCommandError, InvalidGitRepositoryError, NoSuchPathError

from gitanalytics.models import Commit

RECORD = "\x1e"
FIELD = "\x1f"
LOG_FORMAT = f"{RECORD}%H{FIELD}%aN{FIELD}%aE{FIELD}%aI"


class RepositoryError(Exception):
    pass


def open_repository(directory: str) -> Repo:
    try:
        return Repo(directory, search_parent_directories=True)
    except (InvalidGitRepositoryError, NoSuchPathError) as error:
        raise RepositoryError(f"Not a git repository: {directory}") from error


def collect_commits(
    repo: Repo,
    branch: str = "HEAD",
    since: str | None = None,
    until: str | None = None,
    author: str | None = None,
) -> list[Commit]:
    args = ["--numstat", f"--format={LOG_FORMAT}"]
    if since:
        args.append(f"--since={since}")
    if until:
        args.append(f"--until={until}")
    if author:
        args.append(f"--author={author}")
    try:
        output = repo.git.log(*args, branch, "--")
    except GitCommandError as error:
        if "does not have any commits" in str(error) or "unknown revision" in str(error):
            raise RepositoryError(f"No commits found for '{branch}'") from error
        raise RepositoryError(f"git log failed: {error}") from error
    return parse_log(output)


def parse_log(output: str) -> list[Commit]:
    commits = []
    for record in output.split(RECORD):
        if not record.strip():
            continue
        header, _, body = record.partition("\n")
        sha, name, email, date = header.split(FIELD)
        commit = Commit(sha, name, email, datetime.fromisoformat(date.replace("Z", "+00:00")))
        for line in body.splitlines():
            parts = line.split("\t")
            if len(parts) == 3:
                added, removed, path = parts
                commit.files[path] = (_count(added), _count(removed))
        commits.append(commit)
    return commits


def _count(value: str) -> int:
    return int(value) if value.isdigit() else 0
