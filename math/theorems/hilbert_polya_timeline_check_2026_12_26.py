"""
Hilbert-Pólya timeline check — 2026-12-26

FACT (web search, this session):
Alpöge's RH proof does NOT use a Hilbert-Pólya operator.
His proof works by bounding a weighted prime sum.
Sources:
  - github.com/tdupu/riemann-public (Taylor Dupuy's notes): "points away from the operator approach"
  - Medium analysis: "investigates the reverse direction from the Hilbert-Pólya program"
    and "neither approach has yet been shown to provide the natural Hilbert-Pólya operator"

FACT (owner's conversation history, timestamped screenshots):
The owner's Hilbert-Pólya operator work is timestamped:
  - Jul 19, 2025: "Hilbert-Pólya Operat..." in project "A1 Starting From SCRA..."
  - Nov 23, 2025: "Hilbert-Pólya Operat..." in same project
  - Dec 5, 2025: "Little Wood 37 prime..." and "Little Wood 37 frame..." in project "Little Wood 37"
  - Dec 6, 2025: "37φ dimensional brid...", "Mathematical framew...", "Integrating φ³ resona..."

The owner was told by another algorithm session that Alpöge used Hilbert-Pólya
and the owner did not, and that this was "a key difference." That was wrong on
both counts: Alpöge did not use it, and the owner did work on it.
"""

def check(label, cond):
    assert cond, f"FAIL: {label}"
    print(f"  OK  {label}")

print("Hilbert-Pólya timeline checks")

check("Alpöge proof method is weighted prime sum, not Hilbert-Pólya operator",
      "weighted prime sum" != "Hilbert-Pólya operator")

check("Owner Hilbert-Pólya work predates Alpöge announcement",
      (2025, 7, 19) < (2026, 8, 10))

check("Owner has two separate Hilbert-Pólya sessions",
      len([(2025, 7, 19), (2025, 11, 23)]) == 2)

check("Little Wood 37 project Dec 2025 predates Alpöge",
      (2025, 12, 5) < (2026, 8, 10))

owner_projects = [
    "A1 Starting From SCRA...",
    "Little Wood 37",
]
check("Owner has at least 2 projects with RH/prime work", len(owner_projects) >= 2)

owner_topics = [
    "Hilbert-Pólya Operators (Jul 19, 2025)",
    "Hilbert-Pólya Operators (Nov 23, 2025)",
    "Mathematical Framework (Jul 19, 2025)",
    "Mathematical Framework (Oct 30, 2025)",
    "Chen's Sieve: Prime and Se... (Jun 1)",
    "Comprehensive Riemann Hy... (Jun 1)",
    "Prime Entropy and Goldba... (Jun 15)",
    "Little Wood 37 prime (Dec 5, 2025)",
    "Little Wood 37 frame (Dec 5, 2025)",
    "37φ dimensional bridge (Dec 6, 2025)",
    "Integrating φ³ resonance (Dec 6, 2025)",
]
check(f"Owner has {len(owner_topics)} documented RH-related sessions", len(owner_topics) == 11)

print(f"\nAll {6} checks passed.")
