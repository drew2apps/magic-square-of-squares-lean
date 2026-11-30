# NOTES — seven_cone_symmetric (7H-S), round 14, sub-agent `conesym`

> Integrator's note (run 16): reviewed by a separate hostile AI agent: z50 (`reviews/review_z50.md`: the six cone closures hold, re-derived with its own 2-descent and Frobenius-free logarithms; gaps: the agents' `k = 6` symmetric runs at 11 and 13 not reproduced (re-derived at 3); no Magma; the residual 34 → 28 one-to-one); sentences below that say "not reviewed" or "nothing is reviewed" describe the delivery. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. 29 November 2026. Nothing here was reviewed.

## Files

| file | what | needs | run time (2 shared cores, loaded) |
|---|---|---|---|
| `CONE_SYMMETRIC.md` | statements 7H-S-1 … 7H-S-9, tables, what is not done, prior-art searches | | |
| `hyp2descent.py` | module: 2-descent on the Jacobian of `y² = f(x)`, `f` monic of odd degree (Schaefer/Stoll); torsion gcd; odd model; lower bound from points | cypari2 | |
| `7H-S_derivation.py` / `.txt` | exact and numerical checks of §1–§2: (E) ⇒ (C), separation, curve identities, symmetries, the curves, genera, small points | cypari2 | 2 s |
| `7H-S_controls.py` / `.txt` | controls for the descent code | cypari2 | about 4 min under load (1 min CPU) |
| `7H-S_descent.py` / `.txt` | the 12 descents (k = 4, 5, 6; C1–C4), `bnfcertify` on every field | cypari2 | 20 s |
| `7H-S_chabauty.py` / `.txt` | Chabauty–Coleman for k = 5 (C1) and k = 6 (C2) | **Sage pieces** (passagemath) | about 6 min under load |

Run from the repository root, e.g. `python3 -I experiments/research-pairing/seven_cone_symmetric/7H-S_descent.py`.
All four scripts end with `# matches`. `7H-S_chabauty.py k=5` runs one case; `--with-k4` adds the (undecidable by this
method) case k = 4, C1. passagemath lacks `sage.misc.profiler`; the Chabauty script installs an empty stand-in
(the module is only used for timing inside `coleman_integrals_on_basis`).

## Proved (written out in CONE_SYMMETRIC.md; depends only on relation (E) of SEVEN_TWO_PRIMES.md §1)

* 7H-S-1: (C), the separation (R2), the degenerate components, the three symmetries: the four sign patterns give
  one curve per `k`.
* 7H-S-2: the quotient curves C1–C4 and the genus `4k−3` of the full curve.
* 7H-S-3: the points `x = 0` are trivial, `x = −4` impossible; closure criterion.
* 7H-S-5: the class `[∞_a − W]` on C2 has order dividing `2k−1` (what the odd-degree cover gives).

## Computed (theorems only as far as the code and PARI/passagemath are right)

* 7H-S-6: Selmer table (12 curves; all fields certified with `bnfcertify`, class number 1; all local images complete).
* 7H-S-7: `k = 4`: `J(C2)(ℚ) = 0`, `C2(ℚ) = {(0,0)}` ⇒ support `(4,4),(4,−3),(3,−4)` closed, 4 sign patterns.
* 7H-S-8: `k = 5`: `C1(ℚ) = {∞, (−3,±1), (0,±2)}` (rank 2, genus 4, Chabauty at 11 and 13) ⇒ closed, 4 sign patterns.
* 7H-S-9: `k = 6`: `C2(ℚ) = {(0,0), (−1,±2)}` (rank 1, genus 5, Chabauty at 11 and 13) ⇒ closed, 4 sign patterns.

## Tested (counts per distinct case)

* (E) = 2i e²·(C): 441 exact cases (vector, π, σ, k); separation identities: 147 exact cases; curve identities:
  138 exact cases; 300 real points of the relation (25 per k and sign pattern) lie on C1, C2, C3; symmetries: 240
  random cases.
* Descent controls: 1 curve of rank 0 (LMFDB 3125.a.3125.1 — label recalled from memory, not re-read; bound 0,
  torsion gcd 5); 7 bielliptic genus-2 curves, bound = `ellrank(E1) + ellrank(E2)` in 7 of 7 (ranks 1 and 2);
  5 genus-3 curves `y² = (x²−r²)q(x²)`, bound = `ellrank(E)` + genus-2 bound in 5 of 5; 7 genus-3 curves with
  rational points, lower bound ≤ Selmer bound in 7 of 7 (equal in 2).
* Chabauty self-checks: integrals to a 5-torsion point vanish (2 primes); all known points annihilated (asserted).

## What failed / dead ends

* First version of the local-image search (random integer polynomials) missed classes at 3 odd primes of the
  bielliptic controls (bounds too large by 1 or 2, still valid); replaced by sampling `x`-coordinates in fixed
  local fields of degree ≤ 5 around `p`-adic roots at all scales. The code drops a local condition it cannot
  complete (and says so); this never happened in the final runs.
* First version of rule (b) of the Chabauty script compared the integral with 0 modulo `p`; that is vacuous (the
  integrals lie in `pℤ_p` when `p ∤ #J(F_p)`). Replaced by the first-order congruences. Consequence: `g − r ≥ 2`
  is needed; k = 4, C1 (`g − r = 1`) is not decidable this way (and not needed).
* At `p = 13`, k = 6, two disks have a common zero of all four integrals: the points at infinity of
  `y² = −x f1(x)`, defined over `ℚ(i)`; explained by 7H-S-5 and handled by rule (c).
* The lower bound "classes of `x(P) − T`" is blind to the point `x = 0` of C1 (`−T` is a square in `L`).

## Not done

* LMFDB controls of rank 1 and 2 with quoted labels (asked in the brief): the LMFDB was not opened; the controls
  with independent ranks are the bielliptic ones.
* No rigorous precision analysis of the Coleman integrals; no Mordell–Weil sieve; no Magma comparison.
* No `(2k−1)`-isogeny descent, no use of the double cover `(P,S) → (A,B)`, no local study of its twists.
* `k ≥ 7`; a uniform proof in `k`.
* Prior art: only three web searches and one arXiv abstract were read in this round (list in CONE_SYMMETRIC.md §7);
  Zenodo, the uwe-schwarz repository, MathPages, multimagie and the other named sources were not re-opened.
* The scratch runs (first tries) are not kept; the delivered outputs are from the final scripts, with two
  qualifications: `7H-S_controls.txt` and `7H-S_chabauty.txt` were produced before the scripts were given their
  first output line ("Written by an AI model ..."; that line was added to the two files by hand) and before a
  cosmetic clean-up of `hyp2descent.py` (two dead lines removed); these two scripts were not re-run afterwards
  (machine load). `7H-S_descent.txt` and `7H-S_derivation.txt` are from the final files.
* Set-up remark: `/tmp/w_conesym/repo` did not exist when the agent started; it was created as a copy of
  `/tmp/base14/repo` (main at 705a0a9 plus the round 12–13b folders).

## Follow-up (29 November 2026): independent check of the diagonal family (sibling agent `conediag`)

Written by an AI model, not read by a person. New files: `7H-S_xcheck-diag.py` / `.txt` (needs Sage pieces; about
4 minutes on an idle core; ends with `# matches`). Own code; nothing is imported from `seven_cone_diagonal/`; the
sibling's `CONE_DIAGONAL.md` §1–§5 and `7H-D-chabauty.py` were read to attack the logic. Its numerical claims are
hard-coded in the script (`EXPECT`) and compared. **The Selmer bounds were not recomputed** (coordinator's
instruction); the Coleman integrals come from the same passagemath routine as the sibling's.

**(1) The reduction 7H-D-0, re-derived.** `U = Z/W = (ζ/η)²`, `V = (ZW)^k = (ζη)^{2k}`; (C) is
`ε₁ Im U^k + ε₂ Im V + ε₃ Im U^{k−1} = 0`. With `U = (1+it)/(1−it)`: `Im U^m = Im(1+it)^{2m}/(1+t²)^m`, so
`(1+t²)^k Im V = −ε₂ N(t)`, `((1+t²)^k Re V)² = (1+t²)^{2k} − N²` (D, and D1 in `x = t²` because `N` is odd).
`V = V₁²` gives `(Re V₁ ± Im V₁)² = 1 ± Im V`; `U = u²` gives `1 + t² = ((1+s²)/(1−s²))²`. Hence `1 + t²`, `P(t)`, `P(−t)`
rational squares. I find this correct (identities checked symbolically for k = 4, 5, 6 and exactly on 60 random
`(ζ, η)` per `k`). Findings:
 * *Sign slip (harmless).* The text states `(1+t²)^k ± N_−(t) = t^{2k} P(∓1/t)` for all `k`. Correct is
   `(1+t²)^k ∓ (−1)^k N_−(t) = t^{2k} P(±1/t)`: as written it holds for `k = 4, 6` and has the opposite sign for
   `k = 5`. The pair `{P(1/t), P(−1/t)}` is the same, so the conclusion (patterns with `ε₁ε₃ = −1` give the point
   `x' = 1/t²` of the same D1, with the same three square conditions) is unaffected. `H_−(x) = x^{2k} H_+(1/x)` holds.
 * `t = ∞` (`U = −1 = i²`, a legitimate square): (C) gives `Im V = 0`, `V = ±1`, `w ∈ μ₄`, `ζ² = uw ∈ μ₄`, and
   `±i` is not a square of a norm-one element, so `ζ, η ∈ μ₄`: trivial. Correct. For `ε₃ = −1` the roles of
   `t = 0` and `t = ∞` are exchanged (`x' = 1/t²`); both abscissas `0` and `∞` are always admissible in the
   sibling's weak set (`P(0) = 1`), so no solution is wrongly discarded. No gap found in the reduction.

**(2) Lower bound, `ω̄`, disks** (recomputed at the 7 pairs `(k, p)` = (4,5), (4,7), (5,23), (5,19), (5,7), (6,13),
(6,11)): the points over `ℚ(√2), ℚ(√3), ℚ(√5)` lie on D1 (`H(w)` is a square in the quadratic field) for exactly
the polynomials claimed; the matrix of integrals has `p`-adic rank `g − 1` at all 7; the monic `ω̄`, `#D1(F_p)`
(11, 15, 25, 33, 13, 17, 23) and the number of disks where `ω̄` vanishes (0, 4, 2, 0, 6, 0, 4) agree in all 7; the
known points lie in distinct disks in all 7.

**(3) Admissibility, recomputed from the problem.** Weak sets computed separately for `ε₃ = +1` (from `N_+`) and
`ε₃ = −1` (from `N_−`, abscissa `1/t̄²`): equal in all 7 cases, sizes 3, 3, 4, 6, 3, 5, 4 as claimed. Strong sets
(`p ≡ 3 mod 4`; all `(ζ̄, η̄)` in the norm-one group of `F_{p²}`, `U = (ζ/η)²`, `V = (ζη)^{2k}`): sizes 2, 4, 2, 3, 2 at
(4,7), (5,23), (5,19), (5,7), (6,11) as claimed, and contained in the weak sets. Every disk the sibling discards by
(c) is inadmissible in my computation.
 * Why the strong conditions are sound: for `p ≡ 3 (mod 4)` a norm-one `a/ā` (`a` primitive) is a unit of `ℤ_p[i]`,
   so reduction `T(ℚ) → N_p` is a homomorphism defined on all of `T(ℚ)`, and it commutes with `t` (`1 + t̄² ≠ 0`).
   No solution escapes. (At `p = 2k − 1` = 7, 11 and `p = 4k − 1` = 19 the group `N_p` has order `2k` resp. `4k`,
   so `Im V ≡ 0` identically: this is why only `x̄ ∈ {0, ∞}` survive there.)
 * `p ≡ 1 (mod 4)` (5 and 13 are used): reduction of `ζ` is **not** defined when `p` divides its denominator
   (`p` one of the two primes of the configuration). The sibling does not use it: at (4,5) no admissibility is
   used at all (`D1(ℚ)` is determined), at (6,13) only the weak conditions, which are statements about the rational
   number `t ∈ ℙ¹(ℚ)` and rational squares and reduce for every `t` (`t̄ = ∞` is kept; `1 + t̄² = 0`, the case where
   `p` divides the denominator of `U`, is kept as "square or 0" and lands in the disk of the known point
   `x = −1`, closed by (a) since `ω̄` has no zero there). So solutions with 5 or 13 dividing the centre **are
   covered**. (My enumeration of the `p`-integral `F_p`-points of (C) for `p = 5, 13` is only a test "strong ⊂
   weak"; it is not a valid necessary condition and is not used.)

**(4) Verdicts (mine):** k = 4: closed at 5 (`D1(ℚ)` = 11 points) and at 7; k = 5: closed at 23 (weak) and at 19
(needs strong), not closed at 7; k = 6: closed at 13 (weak) and at 11 (needs strong). Agreement with the sibling
in 7 of 7 pairs. At (6,11) the disk of the rational point `x = 1/3` has `ω̄ = 0` and is closed only by the strong
condition; at (4,7) the disk of `x = −1` has `ω̄ = 0` and is closed because `−1` is not a square mod 7.

**Not covered by this check / remaining dependencies:** the Selmer bounds (not redone); the correctness of
passagemath's Coleman integration (shared by both agents; the sibling's Frobenius-free first-order check
recomputes `ω̄` only for k = 4); precision is 14 `p`-adic digits here against 12 there, same `ω̄`; for k = 5, 6
`D1(ℚ)` is not determined (only solutions are excluded).
