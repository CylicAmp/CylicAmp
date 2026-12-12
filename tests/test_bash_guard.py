"""
Tests for .claude/hooks/bash_guard.py (PreToolUse hook, 2026-12-12).
Positive controls: the shapes of CI #546 / #558 (a line break between the run and the commit), CI #655 (a pipe after the run),
and pushes to branches other than CLAUDE.md's Active Branch. Negative controls: the commit chain this session used for a71415e7,
quoted pipes and quoted 'git push', heredocs that feed python, and the push to the active branch.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude" / "hooks" / "bash_guard.py"
spec = importlib.util.spec_from_file_location("bash_guard", HOOK)
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

ACTIVE = g.active_branch(str(ROOT))


def blocked(cmd):
    return g.check(cmd, str(ROOT), str(ROOT))


SESSION_CHAIN = (
    'cd /home/user/CylicAmp && S=/tmp/claude-0/s/254188553145/scratchpad && '
    'python3 math/theorems/pasted_egor_relativistic_time_audit_2026_12_12.py > $S/a1.out 2>&1 && '
    'python3 math/theorems/pasted_egor_relativistic_time_audit_nullcontrol_2026_12_12.py > $S/a2.out 2>&1 && '
    'python3 -m pytest -q tests/test_requirements_cover_imports.py > $S/a3.out 2>&1 && '
    'git add math/theorems/a.py records/b.md && git commit -q -m "EGOR relativistic time: audit\n\n'
    'Every register row reproduced (r_s | L_B; zenith).\nNull-control 10/10." && rm -rf $S/fc && '
    'git clone -q --depth 1 file:///home/user/CylicAmp $S/fc -b ' + str(ACTIVE) + ' && '
    '(cd $S/fc && python3 a.py > $S/f1.out 2>&1 && python3 b.py > $S/f2.out 2>&1) && '
    'git push -q -u origin ' + str(ACTIVE) + ' > $S/push.out 2>&1; echo rc=$?; tail -n 1 $S/a3.out'
)


def test_active_branch_read_from_claude_md():
    assert ACTIVE == "claude/add-torus-animation-6Ey5Z"


def test_allows_the_session_commit_chain():
    assert blocked(SESSION_CHAIN) is None


def test_blocks_pipe_after_run_ci655():
    m = blocked("python3 f.py | head && git add f.py && git commit -m x")
    assert m and "pipe" in m


def test_blocks_line_break_between_run_and_commit_ci546():
    cmd = "python3 f.py && cat >> notes.md <<'EOF'\nline | with pipe\nEOF\ngit add f.py notes.md && git commit -m x"
    m = blocked(cmd)
    assert m and "new line" in m


def test_blocks_semicolon():
    m = blocked("python3 f.py > o 2>&1; git commit -am x")
    assert m and ";" in m


def test_stdin_edit_script_is_not_a_run():
    # `python3 - <<EOF` edits files; the run it precedes is what must be chained to the commit
    cmd = "python3 - <<'EOF'\nprint(1 | 2)\nEOF\npython3 audit.py > o 2>&1 && git add x && git commit -m y"
    assert blocked(cmd) is None


def test_blocks_this_sessions_own_breaks():
    # 2026-12-10 / 12-11 commit chains of this session, found by replaying its commands through the guard
    piped = ("python3 - <<'EOF'\nm.write_text(s)\nEOF\npython3 math/theorems/pasted_even_metric_lattice_2x2_audit_2026_12_10.py "
             "| tail -1 && python3 math/theorems/pasted_even_metric_lattice_2x2_audit_nullcontrol_2026_12_10.py | tail -1 && "
             "git add records/x.md && git commit -q -m m")
    assert "pipe" in blocked(piped)
    split = ("python3 math/theorems/pasted_farm105_lean_identities_audit_2026_12_10.py > /tmp/o 2>&1 && python3 - <<'EOF'\n"
             "h.write_text(v)\nEOF\ngit add lean/CylicAmp/EGORIdentities.lean && git commit -q -m m")
    assert "new line" in blocked(split)
    framework = ("python3 .claude/skills/gf37-audit/audit.py 3435 225 > records/g.txt 2>&1; echo \"gf37 exit $?\"\n"
                 "python3 a.py > o 2>&1 && git add records/g.txt && git commit -q -m m")
    assert blocked(framework)


def test_pipe_in_a_later_command_is_fine():
    assert blocked("python3 a.py > o 2>&1 && tail -1 o | grep -q passed && git commit -m x") is None


def test_blocks_subshell_hiding_exit():
    assert blocked("(python3 f.py; echo done) && git commit -m x")


def test_allows_heredoc_before_run_chained():
    cmd = "cat > f.py <<'EOF'\nx = 1 | 2\nprint(x)\nEOF\npython3 f.py > o 2>&1 && git add f.py && git commit -q -m \"a | b\""
    assert blocked(cmd) is None


def test_allows_heredoc_start_line_ending_in_and():
    cmd = "python3 f.py > o 2>&1 && cat >> n.md <<'EOF' &&\nbody ; with | ops\nEOF\ngit add n.md && git commit -m x"
    assert blocked(cmd) is None


def test_allows_commit_message_from_heredoc_substitution():
    cmd = ("python3 f.py > o 2>&1 && git commit -q -m \"$(cat <<'EOF'\nTitle (with parens)\n\nBody: a | b ; c\nEOF\n)\" "
           "&& git push -u origin " + ACTIVE)
    assert blocked(cmd) is None


def test_allows_runs_without_commit():
    assert blocked("python3 a.py | head -5; python3 b.py > o; echo $?") is None


def test_allows_quoted_git_words():
    assert blocked('grep -n "git push origin main" CLAUDE.md; echo "python3 f.py | head && git commit"') is None


def test_allows_redirections():
    assert blocked("python3 f.py >o 2>&1 && python3 g.py &>p && git commit -m x") is None


def test_push_rules():
    assert blocked("git push -q -u origin " + ACTIVE + " > out 2>&1") is None
    assert blocked("git push origin HEAD:" + ACTIVE) is None
    for cmd in ("git push origin main", "git push -u origin HEAD:main", "git push origin +x:refs/heads/main",
                "git push origin --delete " + ACTIVE, "git push --all origin", "git push --mirror",
                "cd /home/user/CylicAmp && git push origin " + ACTIVE + " main"):
        assert blocked(cmd), cmd


def test_bare_push_uses_current_branch():
    cur = g.current_branch(str(ROOT))
    assert (blocked("git push") is None) == (cur == ACTIVE)


def test_hook_protocol_exit_codes():
    def run(cmd):
        p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd},
                           "cwd": str(ROOT)}), capture_output=True, text=True, env={"CLAUDE_PROJECT_DIR": str(ROOT), "PATH": "/usr/bin:/bin"})
        return p.returncode, p.stderr
    assert run("python3 f.py | tail && git commit -m x")[0] == 2
    assert run("git push origin main")[0] == 2
    assert run("ls -la")[0] == 0
    assert run("echo 'unclosed")[0] == 0          # unparsable: let through, never block on the guard's own failure
    p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"tool_name": "Read", "tool_input": {}}),
                       capture_output=True, text=True)
    assert p.returncode == 0


def test_settings_registers_the_guard():
    s = json.loads((ROOT / ".claude" / "settings.json").read_text())
    entries = s["hooks"]["PreToolUse"]
    assert any(e.get("matcher") == "Bash" and any("bash_guard.py" in h["command"] for h in e["hooks"]) for e in entries)
