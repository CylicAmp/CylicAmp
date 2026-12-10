"""tools/check_sha256sums.py: MATCH / MISMATCH / MISSING / BAD LINE per entry of a SHA256SUMS list."""
import hashlib
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("check_sha256sums_tool", ROOT / "tools" / "check_sha256sums.py")
cs = importlib.util.module_from_spec(_spec)
sys.modules["check_sha256sums_tool"] = cs
_spec.loader.exec_module(cs)


def test_match_mismatch_missing_and_bad_line(tmp_path):
    (tmp_path / "p1").mkdir()
    (tmp_path / "p1" / "a.txt").write_bytes(b"abc")
    (tmp_path / "p1" / "b.txt").write_bytes(b"changed")
    good = hashlib.sha256(b"abc").hexdigest()
    assert good == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"     # FIPS 180-2 test vector
    lst = "\n".join([f"{good}  p1/a.txt", f"{good}  p1/b.txt", f"{good}  p1/c.txt", "not a checksum line", ""])
    res = cs.check(lst, tmp_path)
    assert [r[0] for r in res] == ["MATCH", "MISMATCH", "MISSING", "BAD LINE"]
    assert res[1][2] == hashlib.sha256(b"changed").hexdigest()
    assert cs.exit_code(res) == 1
    assert cs.exit_code(res[:1]) == 0 and cs.exit_code([res[0], res[2]]) == 2


def test_binary_marker_and_uppercase(tmp_path):
    (tmp_path / "x.bin").write_bytes(b"")
    h = hashlib.sha256(b"").hexdigest().upper()
    assert [r[0] for r in cs.check(f"{h} *x.bin\n", tmp_path)] == ["MATCH"]


def test_owner_list_is_well_formed():
    text = (ROOT / "records" / "sha256sums_p36_p42_as_given_2026_12_10.txt").read_text()
    res = cs.check(text, ROOT / "nonexistent_dir_for_this_test")
    assert len(res) == 12 and all(r[0] == "MISSING" for r in res)
    assert sorted({r[1].split("/")[0] for r in res}) == ["p36", "p40", "p41", "p42"]
