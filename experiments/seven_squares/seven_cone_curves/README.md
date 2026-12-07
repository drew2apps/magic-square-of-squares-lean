# seven_cone_curves: the 28 cone supports left open, as curves (run 16, research round 14, sub-agent `conegeo`)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `CONE_CURVES.md` (statements 7H-G-1 … 7H-G-10) and `NOTES.md`. No support is closed here. The 88 sign
patterns of the 28 non-separable cone supports give 36 curves in 12 classes over ℚ (7H-G-2), irreducible and smooth in
the torus, of genus 35, 39, 45, 55, 63, 77 or 99 (7H-G-3); the visible automorphism group has order 2 or 4 and the
smallest visible quotient has genus 10, none hyperelliptic (7H-G-5); no non-trivial rational point of height ≤ 10⁴ on
the 12 curves (7H-G-9; 20 of 20 planted controls found); finitely many configurations per pattern by Faltings
(7H-G-10, ineffective). Why exactly six supports separate: 7H-G-6 (two equal minors in absolute value, or a zero one).

**Tier.** D (computed; 7H-G-2 and 7H-G-6 are written arguments). "No usable quotient" holds for the visible group
only; Jacobian factors are not excluded.

**Reviewer.** z50 (`reviews/review_z50.md`): 7H-G-6 holds on the 34 supports; the genus and the quotient genus
re-checked on two classes (`m = (6,20,21)`: 35 and 17; `m = (1,31,40)`: 63 and 31).

**Prior art.** The agent's searches (`CONE_CURVES.md` §9): nothing on these curves.

**Depends on.** Relation (E); PARI, numpy; `conegeo_genus_sage.py` needs passagemath (Singular). The two long outputs
(`conegeo_points.txt`, `conegeo_genus_sage.txt`) were not rerun after their header line was added (`NOTES.md`).

**Files.** As delivered; not in CI.
