"""tools/paste_gaps.py: the places where a pasted document lost a formula, found on four pastes of 2026-12-10."""
import importlib.util
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("paste_gaps_tool", ROOT / "tools" / "paste_gaps.py")
pg = importlib.util.module_from_spec(_spec)
sys.modules["paste_gaps_tool"] = pg
_spec.loader.exec_module(pg)


def found(name):
    return pg.gaps((ROOT / "records" / name).read_text(encoding="utf-8"))


def texts(hits):
    return [s for _, _, s in hits]


def test_dropped_symbols_are_found():
    h51 = texts(found("pasted_harvest051_rh_grh_as_given_2026_12_10.md"))
    assert "for nonzero residues , with ." in h51 and "Let denote its centered symbol vectors." in h51
    f70 = texts(found("pasted_farm070_decimal_block_as_given_2026_12_10.md"))
    assert "But . Therefore," in f70 and "The residual is exactly . I have not assigned that residual to a particular operation without a defined rule." in f70


def test_dropped_displays_are_found():
    hits = found("pasted_concatenation_closure_3alpha_as_given_2026_12_10.md")
    kinds = [(k, s) for _, k, s in hits]
    assert any(k == "display after the colon missing" and s.endswith("produces the homogeneous linear congruence:") for k, s in kinds)
    assert any(k == "display after the colon missing" and s == "Define three divisor invariants of m and the residual coupling modulus r:" for k, s in kinds)
    assert sum(1 for k, _ in kinds if k == "blank display line (spaces only)") >= 2 and any(k == "empty bullets" for k, _ in kinds)


def test_colons_before_formulas_lists_and_tables_are_not_flagged():
    f94 = texts(found("pasted_farm094_first_principles_as_given_2026_12_10.md"))
    assert "Their sum remains constant:" not in f94                       # followed by L(d)+R(d)=428.
    h51 = texts(found("pasted_harvest051_rh_grh_as_given_2026_12_10.md"))
    assert "The documented timeline is:" not in h51                       # followed by a table
    assert pg.gaps("Define x and y:\nx = 1\n") == [] and pg.gaps("Steps:\n* one\n* two\n") == []
