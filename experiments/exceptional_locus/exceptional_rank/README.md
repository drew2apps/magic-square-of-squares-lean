# x8_exceptional_rank: the exceptional locus of the second descent, a uniform subfamily (run 16, agent X8)

Written with Claude (an AI model) for this project (agent I16a, the run-16 integrator).

**What.** `X8_REPORT.md` (X8's report, with review z45's replacement texts applied). On the square type, the 2-Selmer group
of the second-descent curve `E: y² = x(x + a²)(x − b²)` (`a = r² + 2rs − s²`, `b = |r² − 2rs − s²|`, `k = r² + s²`) and of its
twist is `2 + dim ker M` for a Rédei matrix `M` (Theorem B); prime-case congruences B1/B2; the Cassels–Tate pairing in the
prime case as a mod-16 law (Theorem P); step C uniform; Theorem U (a closure on an explicit family: 1,162 of 5,356
square-type ratios `M ≤ 30000`) and Theorem U′ (with Theorem G: 1,695; it closes (195,28)/(223,167) again without the
local class step). Nothing here changes the census (425 closed, 0 open since the third decision of run 17).

**Tier.** Theorems B, P, U, U′, B1/B2, step C: tier C (written proofs read by no person). Counts and checks: tier D.
Theorem P: tier C with Cassels' formula and the quartic supplementary law quoted. Theorem U′ is conditional on formula (3)
of note4 (Theorem G). The Hypothesis-H line: infinitude conditional on Schinzel's Hypothesis H; nine members
`w ≤ 2·10⁷` computed (review z45).

**Prior art (review z45).** Theorem B is published in substance for exactly this family: Z. Wang, arXiv:1703.05909
(2017), and Z. Wang–S. Zhang, arXiv:2303.05058 (2023; a revision dated 24 April 2026), Lemma 3.5 at `n = 1` (their
`E_{a,b}` is our `E(b, a)`). What remains this folder's: the specialised block form (B1/B2 as congruences), Theorem P,
Theorems U and U′ and the computations; these were not found in any source read (a bounded search; no "first" claim).

**Reviewer.** z45 (`reviews/review_z45.md`, scripts in `reviews/checks/z45/`): Theorem B holds; B1/B2 hold; Theorem P
holds with gaps (in its derivation; the final law confirmed by three independent kinds of evidence); step C holds; U, U′
hold (U′ as qualified); the counts hold exactly.

**Depends on.** Theorem E (`THEOREM_E_LEAN_READY.md`, tier C, review z29), Theorem G and formula (3) of note4 (tier C,
review z23) for U′, the Lean lemmas `quartic_b`, `quartic_b_frey`, `partner_forms`, Najman (arXiv:1005.0558, Theorem 1(i),
quoted; not needed when `65 ∤ k`), the repository's `scripts/census/second_descent/`, `scripts/census/g1_full/rank_second.py` and
`local_laws_and_pairings/good_prime_mechanism/`, `local_laws_and_pairings/pairing_conjecture/` (imported by the scripts).

**Files.** Scripts begin "Written by an AI model (X8)"; their `sys.path` lines were changed by the integrator to paths
relative to the file (`_I16A_ROOT`). Outputs `*.txt`, `*.jsonl` beside them. Not rerun in CI here except the lines listed
in `ci_new.yml` (run 16 block).
