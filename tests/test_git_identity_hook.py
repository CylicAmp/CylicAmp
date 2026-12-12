"""
.claude/git_identity.sh installs a commit-msg hook (CLAUDE.md, 2026-10-15): the owner's name as author and committer, a Session:
trailer, and since 2026-12-12 no Co-Authored-By line (the hook removes it). Run in a scratch repository, never this one.
"""
import os
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".claude" / "git_identity.sh"


def test_commit_msg_hook(tmp_path):
    env = dict(os.environ, CLAUDE_CODE_SESSION_ID="", CLAUDE_CODE_REMOTE_SESSION_ID="cse_TEST123", GIT_CONFIG_GLOBAL=os.devnull)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True, env=env)
    subprocess.run(["bash", str(SCRIPT)], cwd=tmp_path, check=True, env=env, capture_output=True)
    (tmp_path / "f.txt").write_text("x\n")
    subprocess.run(["git", "add", "f.txt"], cwd=tmp_path, check=True, env=env)
    msg = "Title\n\nBody line.\n\nCo-Authored-By: Someone <x@example.com>\nco-authored-by: other <y@example.com>\n"
    subprocess.run(["git", "commit", "-q", "-m", msg], cwd=tmp_path, check=True, env=env)
    log = subprocess.run(["git", "log", "-1", "--format=%an|%cn|%B"], cwd=tmp_path, check=True, env=env,
                         capture_output=True, text=True).stdout
    assert log.startswith("Michael Warren Song|Michael Warren Song|Title")
    assert "co-authored-by" not in log.lower()
    assert "Session: https://claude.ai/code/session_TEST123" in log
    assert "Body line." in log


def test_script_does_nothing_outside_a_session(tmp_path):
    env = dict(os.environ, CLAUDE_CODE_SESSION_ID="", CLAUDE_CODE_REMOTE_SESSION_ID="", GIT_CONFIG_GLOBAL=os.devnull)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True, env=env)
    subprocess.run(["bash", str(SCRIPT)], cwd=tmp_path, check=True, env=env)
    assert not (tmp_path / ".git" / "hooks" / "commit-msg").exists()
