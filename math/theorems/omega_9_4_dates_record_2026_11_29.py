# CLASS: RECORD
"""
9/4 and the matrix multiplication exponent -- dates (2026-11-29), after a screenshot of OpenAI's preprint
"The matrix multiplication exponent is nine fourths" (24 Nov 2026).

THE PREPRINT (sources, fetched 2026-11-29): OpenAI, 24 Nov 2026, 111 pages, no named author, not peer-reviewed: omega = 9/4
  over every field; at least ceil(n^(9/4)/2) multiplication/division gates for n x n matrices. Its upper bound comes from
  an earlier OpenAI preprint of 2 Oct 2026 (9/4 over the complex numbers); the Lean formalization covers a narrower case
  (division-free circuits). Before October the best published upper bound was about 2.3712.
  github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026
THE REPO: 9/4 appears in the owner's work as a step of the owner's halving of 9 (#368, file committed 2026-10-19):
  9 / 2 = 4.5 -> / 2 = 2.25 -> / 2 = 1.125 ("1 +3 twos"). The repo holds no work on matrix multiplication or its exponent
  (searched every file and every branch's history, 2026-11-29). The owner's matrix work here is the permanent /
  determinant mod-9 criterion of 2026-11-28 (math/permanent_mod9/), a different question.
ASKED: any dated work of the owner's on matrix multiplication held outside the repo.
"""
import pathlib
from fractions import Fraction as F

TH = pathlib.Path(__file__).resolve().parent
assert F(9, 2) / 2 == F(9, 4) == F(225, 100) and F(9, 4) / 2 == F(1125, 1000)
assert "2.25" in (TH / "owner_1125_1137_ones_by_zeros_2026_10_19.py").read_text()
assert (TH.parent / "permanent_mod9" / "note.pdf").exists()

if __name__ == "__main__":
    print("9/4: the owner's 9 -> 4.5 -> 2.25 -> 1.125 (#368, 2026-10-19); no matrix-multiplication work in the repo")
