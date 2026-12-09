"""tools/theorem_index.py must read the origin branches when no local scan/* branches exist (a fresh clone): before 2026-12-09 it fell back to HEAD, found 0 files and overwrote INDEX_ALL.md with an empty index."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("theorem_index_tool", ROOT / "tools" / "theorem_index.py")
TI = importlib.util.module_from_spec(_spec)
sys.modules["theorem_index_tool"] = TI
_spec.loader.exec_module(TI)


def test_branches_returns_label_and_ref_pairs():
    bs = TI.branches()
    assert bs and all(isinstance(b, tuple) and len(b) == 2 for b in bs)
    assert not any(label.endswith("HEAD") and ref != "HEAD" for label, ref in bs)


def test_scan_finds_numbered_files_without_scan_refs():
    records = TI.scan()
    assert len(records) > 300                                          # 352 on 2026-12-09
    assert all(r["numbers"] and r["path"].endswith((".py", ".md")) for r in records)
