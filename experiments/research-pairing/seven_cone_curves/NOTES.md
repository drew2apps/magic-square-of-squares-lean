Written by an AI model, not read by a person.

# NOTES for seven_cone_curves (sub-agent "conegeo", round 14, 29 November 2026)

Tier D. Main text: `CONE_CURVES.md` (statements 7H-G-1 … 7H-G-10). No support is closed here; the result is a
description of the 28 non-separable cone supports as curves, and a negative statement about descent on them.
File names carry the prefix `conegeo_` (the two sibling agents write into folders of the same name in their own
copies; only `CONE_CURVES.md` and `NOTES.md` are unprefixed, as the task asked).

## Files

| file | what | needs | run time (machine shared, load 3–7) |
|---|---|---|---|
| `CONE_CURVES.md` | statements, tables, what resists, prior art searched | – | – |
| `conegeo_lib.py` | list parser, lattice, invariant `(m; η)`, reduced triple, circle model, exact helpers | Python only | – |
| `conegeo_classify.py` → `.txt` | counts; (E) versus (C); reduced models; factorisation; singular points (toric, and on `ℙ¹ × ℙ¹`); classes; table per support | PARI | 30 s |
| `conegeo_models.py` → `.txt` | the 48 polynomials `R_{m,η}(t, r)` in full; characters `(X, Y)` for the 112 patterns; plane models of `C/ι` | Python only | 2 s |
| `conegeo_quotients.py` → `.txt` | visible automorphisms, fixed points, quotient genera (two ways), edge-direction index, ramification of the block-level curve, `#C(𝔽_p)` | numpy | 1 s |
| `conegeo_canonical.py` → `.txt` | differentials of the quotients, Max Noether count, not hyperelliptic | PARI | 15 s |
| `conegeo_traces.py` → `.txt` | Frobenius traces of the 36 Jacobian pieces at 33 primes | numpy | 8 s |
| `conegeo_points.py` → `.txt` | torsion points; exact bounded search on the 12 curves (height ≤ 10⁴) and the 88 block-level curves (height ≤ 3000); 20 planted controls | numpy, PARI | about 12 min for the saved run (`… conegeo_points.py 10000 3000`; the defaults are 3000 and 1000) |
| `conegeo_genus_sage.py` → `.txt` | Singular genus of one model per class and of quotient models | **Sage (passagemath)** | up to 100 s per curve, about 25 min in all |

Run from the repository root: `python3 -I experiments/research-pairing/seven_cone_curves/<script>.py`. Every script
ends with `# matches` or `# DIFFERS`. The saved `conegeo_points.txt` was produced with the arguments `10000 3000`.
The Singular script reports computations that do not finish within its time limit as "not finished" (this depends
on the load of the machine and is not counted as a difference). The two long outputs (`conegeo_points.txt`,
`conegeo_genus_sage.txt`) were produced before the scripts were made to print the header line; that first line was
added to these two files by hand, nothing else in them was touched, and they were not re-run afterwards
(`conegeo_points.py` was re-run only with the small bounds 30 and 10, with the same verdict).

## What is proved (arguments written out in CONE_CURVES.md)

- 7H-G-1: (C) = (E)/(2i e²); the three levels.
- 7H-G-2: the lattice torus `T_Λ = {x ∈ U³ : x^m = 1}` and the invariant `(m; η)`; identification of sign patterns by
  2-torsion translations.
- 7H-G-3, formulas for the number of interior points (hexagon / parallelogram).
- 7H-G-4: trivial rational points = torsion points; 16 at block level; a non-torsion point is a configuration; no
  rational point at the boundary.
- 7H-G-5: `ι` has 4 fixed points, `ισ₀` none, `σ₀` exists iff `Σm` even; quotient genera by Riemann–Hurwitz (given
  7H-G-3).
- 7H-G-6: no (R2)-type separation unless two minors agree in absolute value or one vanishes.
- 7H-G-7: boundary dictionary; twists of torus covers are indexed by the block primes.
- 7H-G-10: finiteness for all blocks (Faltings; given 7H-G-3).

## What is computed (exact) and tested, with counts

- Counts: 54 lines, 34 supports with OPEN[cone] = 9 + 25, 112 patterns; families 3 / 3 / 28 supports, 12 / 12 / 88
  patterns.
- (E) versus (C): 672 exact evaluations; reduced model at the image point: 504; polynomial against definition: 240;
  mirror test of the sign convention: 34 supports.
- 88 patterns → 36 invariants → 12 classes (translation identities checked as polynomial identities).
- Non-degeneracy: 0 singular points in the torus for 36 of 36 invariants (PARI resultants; three positive controls
  of the routine); `R` irreducible over ℚ and ℚ(i), 36 of 36; no singular point on `ℙ¹ × ℙ¹` for 34 of 34 models with
  `I = (2A−1)(2B−1)` (the 2 others, `m = (1,19,24)`, are singular there, as expected).
- Genus of `C_Λ`: 35, 39, 45, 55, 63 (three `m`), 77, 99 (three `m`, four classes). Singular (time limit 100 s per curve): 7 of 12 class
  models finished, all equal to the expected genus (5 not finished: bidegrees (8,12), (10,12)); quotient models:
  6 of 7 `C/ι` and 3 of 3 `C/⟨ι,σ₀⟩` finished, all equal to the expected genus.
- Quotients: 12 classes; smallest visible quotient genus 10, 14, 16, 17, 22 (three classes: (7,25,27) and both of
  (15,48,55)), 25, 27, 31, 38, 49. Max Noether count `ρ = 3γ − 3` in 33 of 33 cases computed (all 30 quotient curves and 3 of the curves
  themselves); 9 cases skipped for size.
- Traces: 36 pieces × 33 primes, all integral and within the Weil bound.
- Points: on the 12 curves, every rational point with a parameter of height ≤ 10⁴ is torsion (4, 6, 8 or 10
  points); on the 88 block-level curves, every rational point with `τ` or `ρ` of height ≤ 3000 is one of the 16
  trivial points. Controls: 20 of 20 planted points returned.
- Symmetric family (orientation only): 12 of 12 Laurent polynomials divisible by `Y ∓ 1`; residual component a
  double cover of the `Y`-line of genus 6, 8, 10.

## What failed or was cut

- Singular over finite fields (`Curve(...).genus()` over GF(3), GF(5), GF(7), GF(10007)) did not finish in 5
  minutes on the loaded machine; abandoned. Singular over ℚ did not finish in 100 s for the models of bidegree
  (8,12) and (10,12); for those the genus rests on the two exact singular-point computations (toric and `ℙ¹ × ℙ¹`).
- Sage function fields (`FunctionField(...).L_polynomial()`) are not usable in this installation (import error);
  no L-polynomial of any Jacobian piece was computed.
- A first version of the singular-point routine returned "resultant identically zero" for the symmetric family
  (the coset component `Y = ±1` is a common factor of `F` and `X∂F/∂X`); for that family only the factorisation
  and the genus of the residual double cover were computed.
- The search bound at block level is 3000 (cost grows with the square). A run with bound 6000 was started and
  stopped after 3 of the 28 supports for lack of time (no non-trivial point in that part; not saved).

## Not done

- The six separable supports (sibling agents), beyond the remarks in CONE_CURVES.md §2.
- Full automorphism groups; whether curves of different `m` are isomorphic; primes of bad reduction.
- Any rank bound, 2-descent or Chabauty; L-polynomials; elliptic or genus-2 factors are neither found nor
  excluded.
- The smoothness on `ℙ¹ × ℙ¹` of the `(Z, W)`-level curves of the 8 supports with index 2 was not checked directly
  (it follows from the toric argument).
- Pages of several prior-art sources could not be opened or were not found by the searches (list in §9 of
  CONE_CURVES.md).
- Nothing was read by a person or by a reviewer.
