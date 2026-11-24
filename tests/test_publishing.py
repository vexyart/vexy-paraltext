# this_file: tests/test_publishing.py
"""A new tag triggers the release workflow. Retrying the same tag needs one dispatch."""

from importlib import import_module
from pathlib import Path
from unittest.mock import Mock, call

import pytest


@pytest.mark.parametrize("flag", ["*", "="])
def test_python_release_when_tag_pushed_then_only_ci_can_publish(flag, monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(Path(__file__).resolve().parents[1] / "scripts"))
    release = import_module("release")
    tag = "v1.2.3"
    ref = f"refs/tags/{tag}"
    repo = "https://github.com/vexyart/vexy-paraltext.git"
    status = f"=\tHEAD:refs/heads/main\t[up to date]\n{flag}\t{ref}:{ref}\tstatus"
    run = Mock(side_effect=[status, "abc", f"abc\trefs/heads/main\nabc\t{ref}", ""])
    monkeypatch.setattr(release, "run", run)

    release.push(tmp_path, "origin", "main", tag, repo)

    expected = [
        call(tmp_path, "git", "push", "--porcelain", "--atomic", "origin", "HEAD:refs/heads/main", ref, capture=True),
        call(tmp_path, "git", "rev-parse", "HEAD", capture=True),
        call(tmp_path, "git", "ls-remote", "origin", "refs/heads/main", f"{ref}*", capture=True),
    ]
    if flag == "=":
        expected.append(call(tmp_path, "gh", "workflow", "run", "release.yml", "--repo", repo, "-f", f"tag={tag}"))
    assert run.call_args_list == expected
