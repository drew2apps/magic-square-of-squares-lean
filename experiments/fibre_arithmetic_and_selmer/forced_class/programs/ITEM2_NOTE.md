Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (the "wall" session); source file `r27/item2/NOTE.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Item 2: the pairing ⟨(1, 2b, 2b), s⟩: formula, a second implementation, and checks

AI-written (Claude), unreviewed. Nobody has checked any of this.

**What was asked:** a closed form for ⟨c, s⟩ (c = (1, 2b, 2b), s ∈ Sel²(E′)) as a product of Hilbert symbols in the
manner of DES-12. It was to be checked against rank_second.py's DFull and against a second implementation of my own,
on 300+ ratios with two seeds each, controls included.

**What was obtained:**
- (a) A second implementation of Cassels' pairing (cassels_own.py), independent of the repository.
- (b) Full agreement with DFull: 312 ratios, 3,726 pairings, no difference.
- (c) The formula in Cassels' form with explicit tangent forms, and a reduction of all its conic data to one norm
  equation V² − dU² = a (checked: 60 ratios, 320 pairings).
- (d) No DES-12-style closed form with no conic point. The reason is in §3.

## 1. The formula (Cassels' conic method, as stated in Fisher–Schaefer–Stoll 2010 §3; DES-12's assignment)
Shift x ↦ x + e1: E′: y² = x(x − α)(x − γ), with α = −2b m² a, γ = 2b n² a, a = m² − n². Let d = sqf(2b) and
2b = d k². The covering of c is
  D_c:  u² = x,   d·um² = u² − α,   d·us² = u² − γ.
Its three conics are:
- Q_s (omits us): u² − d um² = α w²
- Q_m (omits um): u² − d us² = γ w²
- Q_r (omits u): d um² − d us² = (γ − α) w²

Take a rational point on each and let l_s, l_m, l_r be the tangent forms there. For s = (s1, s2, s3), with
s3 = s1 s2 mod squares:
  ⟨c, s⟩ = Π_v (l_s(P_v), s3)_v · (l_m(P_v), s2)_v · (l_r(P_v), s1)_v,
over P_v ∈ D_c(Q_v), one point per place. Only v = ∞, 2 and the primes of m n a b s and of the conic points
contribute.

In the coordinates of item 1 (z0² = n²X + m², z1² = m²X + n², z2² = 2b(X + 1)), we have u = mn·z2, um = k m·z0,
us = k n·z1. The conics become:
- Q_r: m²z0² − n²z1² = ab, with the polynomial point (m, n); its tangent form is m³z0 − n³z1 − ab
  (times 2b on D_c).
- Q_s: 2b z0² − n²z2² = 2ab.
- Q_m: 2b z1² − m²z2² = −2ab.

## 2. Reduction to one norm equation (normform.py; checked)
Suppose V² − dU² = a has a rational solution. Then:
- Q_s has the point (u, um, w) = (d k m U, k m V, 1).
- Q_m has (d k n U2, k n W2, 1), where W2 + U2√d = (V + U√d)(x0 + y0√d), x0 = (m + n)/(m − n), y0 = k/(m − n).
  This is an element of norm −1, because (m + n)² − 2b = −(m − n)².
- Q_r has (k m², k n², 1).

So ⟨c, s⟩ is a function of the ratio and of one solution of V² − dU² = a. That equation is solvable iff
(d, a)_v = 1 at every v, which is implied by c ∈ Sel². PARI's qfsolve reported it insoluble at 1036:265 and
1149:820; both fail the edge-norm law (557 ≡ 5 mod 8 divides b exactly once at 1036:265).

Check (check_normform.py): on 60 ratios (census and B3000), the pairing computed with these points and with qfsolve's
points agreed on all 320 Selmer basis elements.

A bug was found and fixed on the way. cassels_own.py took the places from int() of the conic-point coordinates, so the
primes of denominators were dropped. With qfsolve's integral points this changes nothing, so the 312-ratio comparison
is unaffected. With the norm-equation points (fractions) it gave wrong values until fixed; normform.py now scales the
points to primitive integer vectors.

## 3. Why there is no DES-12-style closed form here
In DES-12 (E_08, E_LU under H2) all three conics have points polynomial in m, n, so every local term reduces to Hilbert
symbols of polynomials. Here only Q_r does. Q_s and Q_m need a solution of V² − dU² = a, and those solutions are not
polynomial in m, n. The local terms at the primes of V, U, k depend on that solution individually; only their product
is independent of it. I did not find a way to evaluate them without the solution. A closed form would need either a
polynomial solution on a subfamily or a local evaluation of those terms, as DES-32 does in its prime case.

Item 3 has a subfamily where s's own covering has two polynomial conic points; it hits the same obstacle on the third
conic.

## 4. Checks
**(a) Own implementation against the repository (compare.py; summary in compare_summary.txt).** cassels_own.py uses
its own Hilbert symbols (Serre's formulas; self-test passes), its own p-adic square roots and local points
(witness.py), and PARI only for qfsolve and factoring. Nothing is taken from the repository.

Ratio sets (ratio_sets.txt, drawn with seed 20261205 earlier in the session; the drawing script was not kept):
- 100 edge-norm ratios from class_selmer_15000_list.txt (A15000)
- 150 random edge-norm ratios with 50 ≤ m ≤ 3000 (B3000)
- 50 census pairs
- 20 controls with b or b/2 a square, m < 400

That is 316 distinct ratios (4 census pairs also lie in another set). For each ratio, every Selmer basis element plus
3 random sums (testing linearity) was paired with c by DFull twice and by cassels_own.py with seeds 1 and 2. Ten early
ratios used every element of the span instead (fullspan_partial/).

| set | ratios | pairings | agree | differ | pairing −1 | ratios closed |
|---|---|---|---|---|---|---|
| A15000 | 98 | 2,129 | 2,129 | 0 | 790 | 66 |
| B3000 | 148 | 1,144 | 1,144 | 0 | 304 | 80 |
| census | 46 | 323 | 323 | 0 | 39 | 9 |
| control | 20 | 130 | 130 | 0 | 0 | 0 |
| total | 312 | 3,726 | 3,726 | 0 | 1,133 | 155 |

On 4 ratios (2021:640, 2176:1025, 13225:5248, 13489:13056) the repository's DFull stopped with "no local point found"
at 2, so there was nothing to compare. All 20 controls give +1. When b/2 is a square, c is trivial; when b is a
square, c = (1, 2, 2), and I did not check whether that is the class of a rational point.

**(b) Against class_selmer_15000_list.txt (crosstab15000.py → crosstab15000.txt).** The list has 8,739 ratios with
5005 ≤ m ≤ 15000; 5,789 of them satisfy the edge-norm law, and DFull failed on 104 of those. On the other 5,685, the
forced class closes 3,889 (68%; "closed" means some s ∈ Sel² pairs to −1 with c). The list's number (the classes left
by the local tests of class_selmer.py) is 0 for 3,548 of the closed ratios and positive for 341.

The 341 are not a contradiction. The list's count is from local tests, before any Cassels–Tate step, so a positive
count is not a surviving tuple after the pairing. The conductor's 932 of 937 is a different statement, about the
four-form ratios. As a bug check, 20 of the 341 were drawn and run through both programs: 184 of 184 pairings agree,
and every one of the 20 has a −1.

Also checked: 627:364, 991:263, 223:167, 609:200, 809:409, 719:161, 440:279, 861:620 and 143:28 are all open (every
pairing +1), which is consistent with the repository needing other routes there and with the rational point at 143:28.
5623:1017 and 3320:2303 fail the law.

**Coverage, stated over its own list.** 68% is over the law-satisfying ratios of the 15000 list (5,685), not the
census's 425, and not round 26's survivor filter. The conductor's "about 57%" is over another set, which I did not
reconstruct.

## 5. Prior art
- DES-12 (the closed form on E_08, E_LU; its §8 says Cassels' formula evaluated there "adds nothing to the theory").
- K71-CT: Kepler71 evaluated Cassels' formula numerically on full-2-torsion curves of this problem, with the covering
  class (1, s, s) of the diagonal cells.
- TOOL-06 (rank_second.py; Kepler71's descent/ctp.sage is an earlier open implementation).
- Fisher–Schaefer–Stoll 2010 (the formula).
- Cassels 1998 (not opened).

cassels_own.py is one more implementation of a standard method. Nothing in this item is claimed as new.

## Files
- cassels_own.py: own pairing.
- witness.py: local points of D; imports ../els_D2.py.
- compare.py: the comparison.
- normform.py, check_normform.py: the norm-equation points.
- crosstab15000.py: the list cross-check.
- summarize.py: the table above.
- Outputs: cmp_*.txt, fullspan_partial/, basis_v1_partial/ (an earlier, slower run; same verdicts), cmp_test.txt (the
  first 12-ratio test, 704 pairings), compare_summary.txt, normform_check.out, crosstab15000.txt,
  flag20_compare.txt.

Commands and times are in the top-level README.
