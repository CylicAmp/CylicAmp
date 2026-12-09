"""tools/repo_missing_check.py and tools/run_all_scripts_sweep.py: the repository check of 2026-12-09 (what the repository names but does not contain)."""
import importlib.util
import pathlib
import subprocess
import sys
import time

import pytest
ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


RM = load("repo_missing_check_tool", "tools/repo_missing_check.py")
SW = load("run_all_scripts_sweep_tool", "tools/run_all_scripts_sweep.py")


def test_token_pattern_finds_paths_and_skips_urls():
    text = "see `math/theorems/foo_bar.py`, records/x_2026_12_09.md and https://example.org/a/b.py but not words"
    found = [m.group(1) for m in RM.TOKEN.finditer(text)]
    assert "math/theorems/foo_bar.py" in found and "records/x_2026_12_09.md" in found
    assert not any(f.startswith("http") for f in found if "://" in f)


def test_rename_map_follows_the_known_move_of_the_lemmas():
    ren = RM.rename_map()
    old = "math/theorems/theorem_283_negation_antipodal_gf37.py"
    if old not in ren and RM.git("rev-parse", "--is-shallow-repository").strip() == "true":
        pytest.skip("this clone lacks the history of the move; CI checks out one commit (Tests #764 failed here on 2026-12-09)")
    assert ren.get(old) == "math/lemmas/theorem_283_negation_antipodal_gf37.py"


def test_references_are_classified_and_the_framework_map_gap_is_found():
    tracked = RM.git("ls-files", "-z", z=True)
    stale, never, external = RM.section_refs(tracked)
    assert isinstance(stale, dict) and isinstance(never, dict) and isinstance(external, dict)
    named = {x for v in never.values() for x in v}
    assert {"nine_constant_system.py", "jacobi_fields.py"} <= named                 # named in cylicamp/FRAMEWORK_MAP.md, on no branch
    for d, pairs in stale.items():
        for old, new in pairs:
            assert (ROOT / new).exists(), (d, old, new)                             # every "moved" reference points at a file that exists


def test_sweep_candidates_skip_tests_and_skills():
    files = SW.candidates()
    assert len(files) > 1000
    assert not any("/test_" in f or f.startswith(("tests/", ".claude/", "lean/")) for f in files)
    assert "tools/ultimate_algorithms.py" in files


def test_sweep_classifies_exit_states():
    assert SW.classify(0, "", False) == "ok"
    assert SW.classify(1, "Traceback\nAssertionError: x", False) == "AssertionError"
    assert SW.classify(1, "ModuleNotFoundError: No module named 'q'", False) == "ModuleNotFoundError"
    assert SW.classify(None, "", True) == "timeout"


def test_run_one_runs_a_script_in_the_copy(tmp_path):
    (tmp_path / "good.py").write_text("print(1)\n")
    (tmp_path / "bad.py").write_text("assert 1 == 2\n")
    (tmp_path / "slow.py").write_text("import time; time.sleep(5)\n")
    assert SW.run_one(tmp_path, "good.py", 20)["status"] == "ok"
    assert SW.run_one(tmp_path, "bad.py", 20)["status"] == "AssertionError"
    assert SW.run_one(tmp_path, "slow.py", 1)["status"] == "timeout"


def test_run_one_does_not_wait_for_orphaned_workers(tmp_path):
    (tmp_path / "spawner.py").write_text("import subprocess, sys, time\nsubprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])\ntime.sleep(60)\n")
    t = time.time()
    r = SW.run_one(tmp_path, "spawner.py", 2)
    assert r["status"] == "timeout" and time.time() - t < 20                      # the first sweep hung here for minutes


def test_the_committed_sweep_partitions_into_six_classes_summing_to_137():
    import json
    data = json.loads((ROOT / "records" / "script_sweep_2026_12_09.json").read_text())
    part = SW.partition(data)
    assert {k: len(v) for k, v in part.items()} == {"environment, timeout or invocation": 90, "needs arguments, input or a key": 40, "exits 1 by design": 1,
                                                   "sweep artifact (fixed)": 1, "stale expectation (fixed)": 2, "code defect": 3}
    assert sum(len(v) for v in part.values()) == 137 == data["scripts"] - data["counts"]["ok"] and data["counts"]["ok"] == 1400
    assert len({f for v in part.values() for f in v}) == 137                                    # no script in two classes
