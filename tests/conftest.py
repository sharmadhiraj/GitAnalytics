import os
import subprocess

import pytest


def commit(repo, name, email, date, files, message="change"):
    for path, content in files.items():
        target = repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "a") as handle:
            handle.write(content)
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": name,
        "GIT_AUTHOR_EMAIL": email,
        "GIT_AUTHOR_DATE": date,
        "GIT_COMMITTER_NAME": name,
        "GIT_COMMITTER_EMAIL": email,
        "GIT_COMMITTER_DATE": date,
    }
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True, env=env)
    subprocess.run(["git", "commit", "-q", "-m", message], cwd=repo, check=True, env=env)


@pytest.fixture
def empty_repo(tmp_path):
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=tmp_path, check=True)
    return tmp_path


@pytest.fixture
def repo(empty_repo):
    commit(empty_repo, "Ann", "ann@x.com", "2025-01-06T10:00:00+00:00", {"a.txt": "1\n2\n3\n"})
    commit(empty_repo, "Ann", "ANN@x.com", "2025-01-07T11:00:00+00:00", {"a.txt": "4\n", "b.txt": "x\n"})
    commit(empty_repo, "Bob", "bob@x.com", "2025-01-09T23:00:00+00:00", {"a.txt": "5\n"})
    return empty_repo
