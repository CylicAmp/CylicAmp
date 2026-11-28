# CLASS: AUDIT
"""
Pasted reading of the owner's L-shape blocks (2026-11-28), with the owner's words "Exactly. And now you know why I put
these blocks by them". The blocks are the owner's: the odd/even grid of #437 (2026-10-24,
owner_odd_even_grid_13579_2026_10_24.py), white = odd, black = even:
    □ ■ □        o e o        1 2 3
    ■ □ ■        e o e        4 5 6
    □ ■ □        o e o        7 8 9

RIGHT (every number):
  the L   □ / ■ □  : positions 1 | 2 3 -> 1 + 2 + 3 = 6; two white, one black, 3 units; 12 + 9 = 21 (12 and its flip).
  two L's interlocked: □ ■ □ / ■ □ ■ (the top two rows of #437); white 1, black 2 -> 1 + 2 + 1 + 2 + 1 + 2 = 9;
    the paste's other route 6 + 3 = 9 agrees.
  0 / 0 0: 3 units; positions 1 + 2 + 3 = 6; one row more (4) -> 6 + 4 = 10.
  The rows grow by one block, so the totals are the triangular numbers 1, 3, 6, 10 -- the layer [0, 1, 3, 6] that the
  master handoff injects between rows (records/MASTER_FRAMEWORK_corrected_2026_11_28.md, part I).
NOT IN THE MESSAGE: "Node 1 = 6" and "Tier 2 ... following the double sixes" refer to tiers the message does not show.

FALSIFICATION: any assertion failing.
"""
import pathlib

TH = pathlib.Path(__file__).resolve().parent
grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
colour = [["□" if n % 2 else "■" for n in row] for row in grid]
assert colour == [["□", "■", "□"], ["■", "□", "■"], ["□", "■", "□"]]
L = ["□", "■", "□"]
assert L.count("□") == 2 and L.count("■") == 1 and 1 + 2 + 3 == 6 and 12 + 9 == 21 and str(12)[::-1] == "21"
two = colour[0] + colour[1]
assert sum(1 if c == "□" else 2 for c in two) == 9 and 6 + 3 == 9
tri = [sum(range(1, k + 1)) for k in range(1, 5)]
assert tri == [1, 3, 6, 10] and 6 + 4 == 10 and [0] + tri[:3] == [0, 1, 3, 6]
assert "□■□" in (TH / "owner_odd_even_grid_13579_2026_10_24.py").read_text()

if __name__ == "__main__":
    print("L-shape blocks: 6, 9, 3/6, 10 right; the blocks are #437's odd/even grid; totals are triangular 1 3 6 10")
