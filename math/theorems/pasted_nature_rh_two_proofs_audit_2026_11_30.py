# CLASS: AUDIT
"""
Pasted article (2026-11-30): Nature news, D. Castelvecchi, "Mathematicians astounded by AI and human-written proofs of
iconic Riemann hypothesis", 20 Nov 2026, updated 23 Nov 2026, doi:10.1038/d41586-026-03812-7. Checked against the live
page and the primary sources on 2026-11-30 (eight web agents: four gathered, four re-fetched every source to refute it).
Earlier record of the same claim: jacobian_3d_hadamard_668_check_2026_11_21.py, item 8 (updated today).

THE ARTICLE -- every quote matches the live page word for word (Alpöge twice, Maynard twice, Vakil, Granville,
Buckmaster); no update after 23 Nov. Right: Riemann born 17 Sep 1826, 200 years before Sep 2026; the 1859 paper
("Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse", Monatsberichte, Nov 1859); seven Clay problems at
US$1 million, announced 24 May 2000; Clay's scientific office in Oxford since 2012 (corporate address Denver); an
AI-assisted Navier-Stokes result was announced in 2026 (8 Sep, not accepted under the Clay rules).

WRONG IN THE ARTICLE (each changes a fact):
  1. "If this were true, he showed, it would imply that prime numbers are scattered ... essentially random": Riemann did
     not show it. His paper says Li(x) is good to order x^(1/2) from the non-periodic terms only. H. von Koch, Acta Math.
     24 (printed Jul-Aug 1900, issued 1901), proved RH gives error at most a constant times sqrt(x) log x, and wrote that
     these were results "prevus deja par Riemann, mais qui ... n'ont pas encore ete demontres rigoureusement".
  2. "The IPO initially valued the company at US$1.5 trillion, but its valuation dropped on 19 November": priced at $83
     on Wed 18 Nov (the US$1.5-trillion valuation), opened $111.50 on Thu 19 Nov (+34.3%), closed $97.17 -- 12.9% below
     the open and 17.1% ABOVE the $83 price. It dropped only measured from the open. The announcement came Fri 20 Nov,
     one day after trading began ("just days after" is loose). Granville's timing claim rests on that drop.

THE AI-ASSISTED PROOF (L. Alpöge, Anthropic), status 2026-11-30:
  remark.pdf: 4 pages, created 20 Nov 12:52 UTC; credits "Claude" with no model name or version (Tao's 20 Nov post:
    "using an internal AI model"). Only Lean was released, no prose proof. Result obtained Mon 16 Nov per the PDF.
  Lean: 175,187 files, 17,374,215 lines, 15,531,759 of them code, no comments (the rest, 1,842,456, blank). The five
    headline theorems use only the three standard axioms (propext, Classical.choice, Quot.sound).
  Lean FRO / Mathlib certification of statement and proof: 21 Nov 13:55 UTC, statement compared with two tools.
  End-to-end runs (A. Sutherland, math.mit.edu/~drew/grh/, updated 27 Nov): Comparator exit 0 at 23 Nov 09:10:39 UTC
    after 64 h 8 min (built against a stub -- caveat on the page); lake comparator exit 0 at 25 Nov 21:49 UTC, started
    20 Nov 19:03 UTC, "Your solution is okay!". Both passed.
  Scope: "GRH here means Dirichlet L-functions: all moduli and all characters. Dedekind zeta functions, Hecke
    L-functions and automorphic L-functions in general are not among the statements that were checked." (The remark
    claims GRH and expects the Extended RH.)
  Checks that do not rest on Mathlib's zeta: Robin's and Lagarias's inequalities derived with no hypotheses (24 Nov),
    Schoenfeld's bound (26 Nov).
  A shorter version (Anthropic colleagues, 25 Nov) passed the paranoid comparator; it is stated over a later Mathlib,
    and the two Mathlib versions were not checked formally to be equivalent.
  Human-readable accounts so far are AI-written and partial: M. Rubinstein's guide v2 (265 pp., 22 Nov) reduces the main
    step to numbered hypotheses "none of them ... proved outright here"; R. Zhang's note (76 pp., 22 Nov) is "largely
    written by AI" and not checked against the Lean. An arXiv audit (2611.37492, 27 Nov) confirms a critic's point that
    a geometry predicate on the route is the constant True, and says this "is not a certification of the claimed proof".
  Said on record: Sutherland, "the chance that anything is fishy here is approximately zero"; Litt, "exceedingly likely
    to be correct ... No human understands it yet"; Radziwill, the four-page write-up contains "nonsensical
    statements"; Sarnak, "We don't want to get to the point where the companies decide what are theorems".

THE HUMAN PROOF (A. M. Masullo, posted by R. Vakil 20 Nov 18:18 UTC), status 2026-11-30:
  "The Music of the Primes", 940 pages, not on arXiv. Stanford's thesis record: PhD 2020 under B. Conrad (Nature
    right); the Mathematics Genealogy Project says 2019.
  Chapter 13, where GRH is to be deduced, is two pages (521-522) with placeholder footnotes ("Insert statement.").
  Masullo, 22 Nov: "The paper is in no way in a state that is fit for submission or dissemination." Conrad: "It's
    undergoing major revision." Vakil, 22 Nov: he had not yet looked at the document.
  Problems reported within hours, found with AI help: a gap at the prime 2, a counterexample to a uniform bound
    (p. 451), and a basis error (Schauder vs Markushevich, Baez). A Lean formalization (McCorvie) finds the argument
    rests on one unproved statement that is equivalent to GRH itself, and lists 293 printed statements proved false
    (not yet reviewed by a specialist).

FALSIFICATION: any assertion failing.
"""
import datetime as dt

# the article's background
assert 1826 + 200 == 2026
assert dt.date(2026, 11, 20).strftime("%A") == "Friday" and dt.date(2026, 11, 19).strftime("%A") == "Thursday"
assert dt.date(2026, 11, 18).strftime("%A") == "Wednesday" and dt.date(2026, 11, 16).strftime("%A") == "Monday"
assert (dt.date(2026, 11, 20) - dt.date(2026, 11, 19)).days == 1                    # announcement one day after trading
assert 7 * 1 == 7 and 2000 + 26 == 2026                                              # seven problems; 26 years

# fault 2: the prices
IPO, OPEN, CLOSE = 83.00, 111.50, 97.17
assert round((OPEN / IPO - 1) * 100, 1) == 34.3
assert round((CLOSE / OPEN - 1) * 100, 1) == -12.9
assert round((CLOSE / IPO - 1) * 100, 1) == 17.1 and CLOSE > IPO                    # above the US$1.5T price

# the Lean development and the end-to-end runs
assert 17374215 - 15531759 == 1842456
run1_end = dt.datetime(2026, 11, 23, 9, 10, 39)
assert (run1_end - dt.timedelta(hours=64, minutes=8)).strftime("%d %H:%M") == "20 17:02"
run2 = dt.datetime(2026, 11, 25, 21, 49) - dt.datetime(2026, 11, 20, 19, 3)
assert abs(run2.total_seconds() / 60 - (122 * 60 + 45)) <= 1                        # 122 h 45 min, to the minute
assert run1_end > dt.datetime(2026, 11, 21, 13, 55)                                  # both runs finished after the certification

# the human manuscript
PAGES, CH13 = 940, (521, 522)
assert CH13[1] - CH13[0] + 1 == 2 and CH13[1] < PAGES
assert 2020 - 2019 == 1                                                               # Stanford vs genealogy record

if __name__ == "__main__":
    print("Nature quotes right; 'he showed' wrong (von Koch 1901); 'valuation dropped' only from the open ($97.17 > $83)")
    print("AI proof: both end-to-end runs passed (23 and 25 Nov); scope Dirichlet L-functions; no human-readable proof")
    print("human proof: 940 pages, chapter 13 placeholders, central step equivalent to GRH and unproved")
