# The diagonal cone supports (k,−k), (k,k), (k−1,−(k−1)), k = 4, 5, 6

> Integrator's note (run 16): reviewed by a separate hostile AI agent: z50 (`reviews/review_z50.md`: the six cone closures hold, re-derived with its own 2-descent and Frobenius-free logarithms; gaps: the agents' `k = 6` symmetric runs at 11 and 13 not reproduced (re-derived at 3); no Magma; the residual 34 → 28 one-to-one); sentences below that say "not reviewed" or "nothing is reviewed" describe the delivery. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Sub-agent "conediag", round 14, 29 November 2026. Nothing here is
reviewed. Status words: "proved" = argument written out below, with its dependencies named; "computed" = output of
a script of this folder (PARI through cypari2, Sage pieces through passagemath), a theorem only as far as those
programs and my code are right; "tested on N cases" = experiment. No priority is claimed (searches: §8).

**Summary.** For each of the three supports and all four sign patterns (12 patterns), the relation (E) has no
solution except the trivial ones `π/π̄, σ/σ̄ ∈ {±1, ±i}` — for all Gaussian integers `π, σ`, primes or not —
**provided** the computed 2-Selmer ranks of §3 and the Coleman integrals of §4–§5 are right. Method: one hyperelliptic
quotient curve `D1` of genus `k − 1` per `k` (the four sign patterns give isomorphic curves), 2-descent on its
Jacobian (rank bound `k − 2 = g − 1`, attained by explicit classes), Chabauty–Coleman at one prime together with
the congruence conditions of the problem (two suitable primes were found for each `k`; each suffices). For `k = 4`
the rational points of `D1` are determined completely (11 points); for `k = 5, 6` only the points that can come
from a solution are excluded.

## 1. Statement 7H-D-0: the curves (proved, elementary; identities tested on 300 and 292 cases)

Notation of `seven_two_primes/SEVEN_TWO_PRIMES.md` §1: `e = p^k q^l`, `G_x² = π^{2(k+α)} π̄^{2(k−α)} σ^{2(l+β)} σ̄^{2(l−β)}`,
relation (E): `Σ_x ε_x (G_x² − Ḡ_x²) = 0`. Put `ζ = π/π̄`, `η = σ/σ̄` (norm one), `Z = ζ²`, `W = η²`. Then
`G_x²/e² = Z^α W^β`, so (E) is `2i e²` times

    (C)   ε_1 Im(Z^{α_1} W^{β_1}) + ε_2 Im(Z^{α_2} W^{β_2}) + ε_3 Im(Z^{α_3} W^{β_3}) = 0.

(Checked exactly for the three supports in the order of `residual_k6_l6_round13b.txt`, four sign patterns, 25
random pairs of Gaussian integers each: 300 cases, `7H-D-curves.py` (1).) Nothing in (C) knows that `π, σ` are
primes; the statements below are about all norm-one `ζ, η ∈ ℚ(i)`.

For the support `(k,−k), (k,k), (k−1,−(k−1))` put `u = ζ/η`, `w = ζη`, `U = u² = Z/W`, `V = w^{2k} = (ZW)^k`:

    (C)   ε_1 Im U^k + ε_2 Im V + ε_3 Im U^{k−1} = 0.

Let `t = Im U/(1 + Re U)` (`U = (1+it)/(1−it)`; `t = ∞` for `U = −1`), `N(t) = ε_1 Im(1+it)^{2k} + ε_3 (1+t²) Im(1+it)^{2k−2}`
(an odd polynomial of degree `2k − 1`). Then `ε_1 Im U^k + ε_3 Im U^{k−1} = N(t)/(1+t²)^k`, and a solution of (C)
with `U ≠ −1` gives:

1. `y = (1+t²)^k Re V` satisfies `y² = (1+t²)^{2k} − N(t)²` (curve **D**, genus `2k − 1`); with `x = t²`:
   `y² = H(x)`, `H(t²) = (1+t²)^{2k} − N(t)²` (curve **D1**, genus `k − 1`).
2. `V = V_1²` with `V_1 = w^k`: `(1+t²)^k (Re V_1 ± Im V_1)² = (1+t²)^k ∓ ε_2 N(t)`.
3. `U = u²`: if `s` is the circle parameter of `u`, then `t = 2s/(1−s²)` and `1 + t² = ((1+s²)/(1−s²))²`.

So with `P(t) = (1+t²)^k + N_+(t)`, `N_+` the polynomial for `ε_1 = ε_3 = 1`: for `ε_1ε_3 = +1` a solution gives
`t ∈ ℚ` with **`1 + t²`, `P(t)`, `P(−t)` all rational squares**, and `(t², y) ∈ D1(ℚ)`. The identities 1–3 are
checked in the form "with the left side `R` of (C) kept" (they hold for all `ζ, η`, and reduce to the above at
`R = 0`) on the 292 of these cases with `U ≠ −1`; random Gaussian integers do not satisfy (C), so this tests the algebra, not solutions.

**Symmetries (proved; checked symbolically for k = 4, 5, 6).** `ε_2 → −ε_2` is `t → −t` (it exchanges `P(t)` and
`P(−t)`; it is the exchange of the two primes). `ε_3 → −ε_3` is `U → −Ū`, `t → 1/t`: `(1+t²)^k ± N_−(t) = t^{2k} P(∓1/t)`
and `H_−(x) = x^{2k} H_+(1/x)`. So for `ε_1ε_3 = −1` the number `t' = 1/t` has `1 + t'²`, `P(t')`, `P(−t')` squares.
**The 12 sign patterns give three curves**, one per `k`; all work below is for `ε_1 = ε_3 = 1`.
(`U → −Ū` is not a symmetry of the problem — it would multiply `u` by `i`, which is not a square of a norm-one
element — but it is an isomorphism of the curves in `(U, V)`.)

**Trivial solutions.** `t ∈ {0, ∞}` ⟺ `U = ±1`; then (C) gives `Im V = 0`, `V = ±1`, `w ∈ {±1, ±i}`, `u ∈ {±1, ±i}`,
so `ζ² = uw` and `η² = w/u` are units and `ζ, η ∈ {±1, ±i}`. For a Gaussian prime `π` above `p ≡ 1 (mod 4)`,
`π/π̄` is not a unit. `t = ±1` is `U = ±i`, not the square of a norm-one element of `ℚ(i)` (`1 + t² = 2`).

## 2. The polynomials and the quotient curves (computed: `7H-D-curves.txt`)

| k | `P(t)` | `H(x)` | field `L` of the big factor |
|---|---|---|---|
| 4 | `(t−1)·(t⁷ − t⁶ + 3t⁵ + 45t⁴ + 51t³ − 19t² − 15t − 1)` | `(x−1)·(x⁷ + 5x⁶ + 201x⁵ − 1787x⁴ + 4219x³ − 1801x² + 187x − 1)` | degree 7, signature (3,2), disc `2⁶·151·1297` |
| 5 | `(t+1)·(t⁹ + t⁸ + 4t⁷ − 76t⁶ + 86t⁵ + 166t⁴ − 156t³ − 12t² + 17t + 1)` | `(x−1)·(x⁹ + 7x⁸ + 340x⁷ − 5732x⁶ + 31438x⁵ − 56078x⁴ + 31396x³ − 5780x² + 313x − 1)` | degree 9, (5,2), `2⁸·14593·20441` |
| 6 | `(t+1)·(t¹¹ − 3t¹⁰ + 9t⁹ + 101t⁸ − 86t⁷ − 574t⁶ + 594t⁵ + 330t⁴ − 315t³ − 15t² + 21t + 1)` | `(x−1)·(degree 11)` | degree 11, (7,2), `2¹⁰·1667·2909·13933` |

All three fields have class number 1, certified by `bnfcertify` (no GRH). `P` and `H` define the same field
(`ℚ(θ) = ℚ(θ²)`, odd degree). Curves and genera (all polynomials squarefree; every curve has a rational Weierstrass
point, hence an odd-degree model):

| curve | equation | genus for k = 4, 5, 6 | comes from |
|---|---|---|---|
| D | `y² = P(t)P(−t)` | 7, 9, 11 | (C) in `(U, V)` |
| A0 | `y² = P(t)` | 3, 4, 5 | `V = V_1²` (k even; for k odd with item 3) |
| B0 | `y² = (1+t²)P(t)` | 4, 5, 6 | `V = V_1²` and `U = u²` |
| D1 | `y² = H(x)`, `x = t²` | 3, 4, 5 | quotient of D by `(t, y) → (−t, y)` |
| D2 | `y² = xH(x)` | 4, 5, 6 | quotient of D by `(t, y) → (−t, −y)` |
| D3, D4 | `y² = (1+x)H(x)`, `y² = x(1+x)H(x)` | 4, 5, 6 | with item 3 |

**Cheap closures: none available.** No quotient of genus 1 or 2 was found (the only factorisation over ℚ is the
linear factor). No local obstruction can exist: every curve contains the trivial points. Two-cover descent is what
the 2-Selmer computation of §3 does.

**Rational points found (height ≤ 5000, `hyperellratpoints`).** D1: `x ∈ {0, 1, ∞}` (trivial: `t = 0, ±1, ∞`) and
`x = −1, 3` (k = 4, 5, 6), `x = 1/3` (k = 4, 6). These extra points are **not solutions**: `−1, 3, 1/3` are not
rational squares (`t = ±i`, i.e. `U = 0, ∞`; `t² = 3, 1/3`, i.e. `U` a primitive 3rd or 6th root of unity).
Points of D1 over quadratic fields (search over `c_2x² + c_1x + c_0`, `|c_i| ≤ 30`; for k = 5 up to 150):
`x² − 6x + 1` (k = 4, 5; `U` a primitive 8th root of unity), `x² − 10x + 5` and `5x² − 10x + 1` (k = 5, 6; 5th and
10th roots), `x² − 14x + 1` (k = 6; 12th roots). A0 for k = 5 has the rational points `t = 1, −1/2, −1/3`
(`y = ±8, ±89/32, ±232/243`), where `1 + t²` is not a square: not solutions either.
No non-trivial solution of (C) was found (`7H-D-search.py`: 48 679 values of `s` per `k`, height ≤ 400, and 5184
pairs `(ζ, η)` per `k`; only `ζ, η ∈ {±1, ±i}`).

## 3. Statement 7H-D-1: 2-Selmer ranks (computed; `7H-D-descent.txt`)

`h2descent.py` implements the 2-descent for odd-degree `y² = f(x)` (Schaefer; Stoll, Acta Arith. 98 (2001), odd
case): `L = ℚ[T]/(f)`, Selmer group = classes in `L(S,2)` of square norm whose image at each `p ∈ S ∪ {∞}` lies in
the image of `J(ℚ_p)/2J(ℚ_p)` under `x − T`. Local images are generated by `ℚ_p`-points, by the `ℚ_p`-rational
2-torsion, and by points over all quadratic and two cubic extensions of `ℚ_p`, and are accepted only when their
dimension equals `dim J(ℚ_p)[2] + g·[p = 2]` (resp. `dim J(ℝ)[2] − g`), so they are never too large or too small.

| k | curve | genus | S | dim of local images (2; ∞) | dim Sel² | dim J(ℚ)[2] | bound | F₂-rank of known classes |
|---|---|---|---|---|---|---|---|---|
| 4 | A0 | 3 | {2} | 4; 1 | 3 | 0 | 3 | 2 |
| 4 | B0 | 4 | {2} | 6; 1 | 4 | 1 | 3 | 3 |
| 4 | **D1** | 3 | {2} | 4; 1 | 2 | 0 | **2** | **2** (rational points) |
| 5 | A0 | 4 | {2} | 6; 2 | 5 | 0 | 5 | 4 |
| 5 | **D1** | 4 | {2} | 6; 2 | 3 | 0 | **3** | **3** (rational points: 2; with `x² − 6x + 1`: 3) |
| 6 | B0 | 6 | {2, 3} | 8 (at 3: 3); 3 | 6 | 1 | 5 | 3 |
| 6 | **D1** | 5 | {2, 3} | 6 (at 3: 2); 3 | 4 | 0 | **4** | **4** (rational points: 3; with `x² − 14x + 1`: 4) |

So **rank Jac(D1)(ℚ) = 2, 3, 4 = g − 1 for k = 4, 5, 6** (computed upper bound = lower bound from explicit classes,
which are independent in `∏_{v ∈ S ∪ ∞} L_v^*/L_v^{*2}`), and the known classes span the computed Selmer group.
`J(ℚ)` has no torsion (gcd of `#J(𝔽_p)` over good `p ≤ 31` is 1), so the known classes generate a subgroup of
finite (odd) index. Class groups and units are certified; `S = {2} ∪ {p : p² | disc f}` uses a lemma of Stoll's
paper quoted from memory, so **D1 was run again with S = all primes dividing the discriminant**
(`{2,151,1297}`, `{2,14593,20441}`, `{2,3,1667,2909,13933}`): same dimensions 2, 3, 4.
A0 has bound ≥ genus for k = 4, 5 (useless for Chabauty; under finiteness of Ш the rank of Jac(A0), k = 4, is 3).
No bound was obtained for D2, D3, D4 and for B0 (k = 5), A0 (k = 6): the sampling of 2-adic points did not reach
the required dimension (a limit of my code for genus ≥ 4, not a property of the curves).

**Controls (`7H-D-controls.txt`).** 15 genus-2 curves of the LMFDB with one rational Weierstrass point, labels
quoted in the script: for 7 of them the LMFDB 2-Selmer rank was read and agrees exactly (among them 5 curves of
rank 0 with 2-Selmer rank 2, i.e. Ш[2] ≠ 0: 26362.a.26362.1, 57986.a.57986.1, 86986.a.86986.1, 93749.a.93749.1,
114517.a.114517.1; and 971.a.971.1, 6443.a.6443.1); for the other 8 (ranks 0, 0, 1, 1, 1, 2, 2, 2) the bound equals
the rank. 7 genus-3 curves `y² = (x²−1)g(x²)` (sextic field): the bound equals `ellrank` of the genus-1 quotient
plus the bound of the genus-2 quotient in all 7. No control disagrees. No control of genus 4 or 5 was run.

## 4. Statement 7H-D-2 (k = 4): D1(ℚ) has exactly 11 points (proved, given 7H-D-1 for k = 4 and Sage's Coleman integrals)

`D1(ℚ) = {x = 1} ∪ {x ∈ {0, ∞, −1, 3, 1/3}, two points each}` for `D1: y² = H(x)`, k = 4.

*Proof.* Monic odd model `Y² = f_1(X)`, `X = 16/(x − 1)`, good reduction at 5. rank `J(ℚ) = 2 < 3`, so there is a
regular differential `ω` whose Coleman integral vanishes on `J(ℚ)`; it is the kernel of the 2×3 matrix of the
integrals `∫_∞^P ω_j` of two independent classes. Computed at `p = 5` (`7H-D-chabauty.txt`): the kernel is one line,
it kills all five known classes modulo `5⁸`, and `ω̄ = (X² + 3X + 4) dX/2Y` is irreducible over `𝔽_5` of exact
degree `g − 1`, so `ω̄` vanishes at no point of `D1(𝔽_5)` (not at infinity either). In a residue disk where `ω̄` does
not vanish, `∫ω = Σ a_m p^{m+1} s^{m+1}/(m+1)` with `a_0` a unit has at most one zero (`p ≥ 3`). `#D1(𝔽_5) = 11` and
the 11 known points lie in 11 different residue disks. ∎

**Corollary (k = 4, all four sign patterns).** Every pair of rational points `(U, V)` of the circle with
`ε_1 Im U⁴ + ε_2 Im V + ε_3 Im U³ = 0` has `U ∈ {±1, ±i}` (`t² ∈ {0, 1, ∞}`; `−1, 3, 1/3` are not squares; the pattern
`ε_1ε_3 = −1` by `x → 1/x`). Hence relation (E) with support `(4,−4), (4,4), (3,−3)` has only the solutions
`ζ, η ∈ {±1, ±i}`; no seven-square configuration with two Gaussian blocks has this support. This uses neither
"U is a square" nor "V is an 8th power". A second prime, `p = 7`, closes all four patterns again (with the side
conditions of §5).

## 5. Statements 7H-D-3 (k = 5) and 7H-D-4 (k = 6) (proved, given 7H-D-1 and Sage's Coleman integrals)

For k = 5 and k = 6 there is no `t ∈ ℚ^*` with `1 + t²`, `P(t)`, `P(−t)` all rational squares. Hence (§1) relation (E)
with support `(5,−5), (5,5), (4,−4)` resp. `(6,−6), (6,6), (5,−5)` has only the solutions `ζ, η ∈ {±1, ±i}`, for all
four sign patterns.

*Proof.* Such a `t` gives the point `(t², ·)` of `D1(ℚ)`. As in §4 there is an annihilating differential `ω`
(rank `g − 1`). Fix a good prime `p`. A residue disk of `D1(𝔽_p)` is *closed* if (a) `ω̄` does not vanish on it and
it contains a known rational point (then that is its only rational point), or (b) it is a Weierstrass disk
without known point where `ω̄` does not vanish (its only zero is a `ℚ_p`-Weierstrass point, irrational because the
big factor of `f_1` is irreducible), or (c) its abscissa `x̄` is not admissible: not all of `x̄`, `1 + x̄`, `P(t̄)`, `P(−t̄)`
(`t̄² = x̄`) are squares or 0 in `𝔽_p`. If every disk is closed, the point `(t², ·)` is a known rational point, so
`t² ∈ {0, 1, ∞, −1, 3, 1/3} ∩ ℚ² = {0, 1}`, and `t = ±1` has `1 + t² = 2`. Computed (`7H-D-chabauty.txt`):

| k | p | classes integrated | `ω̄` (monic) | `#D1(𝔽_p)` / known | disks with `ω̄ = 0` | result |
|---|---|---|---|---|---|---|
| 5 | 23 | 4 rational, `{x² − 6x + 1}` (√2 ∈ ℚ_23) | `(X+13)(X²+21X+14)` | 25 / 9 | 2 | all disks closed |
| 5 | 19 | 4 rational, `{x² − 10x + 5}`, `{5x² − 10x + 1}` (√5 ∈ ℚ_19) | `X³+16X²+15X+2` (irreducible) | 33 / 9 | 0 | closed with the strong conditions (admissible: only `x̄ = 0, ∞`) |
| 6 | 13 | 5 rational, `{x² − 14x + 1}` (√3 ∈ ℚ_13) | `(X+2)(X+9)(X²+6X+2)` | 17 / 11 | 0 | all disks closed |
| 6 | 11 | 5 rational, three quadratic pairs | `(X+3)(X+8)(X²+3X+3)` | 23 / 11 | 4 | closed with the strong conditions |
| 5 | 7 | 4 rational, `{x² − 6x + 1}` | `X(X+3)(X+5)` | 13 / 9 | 6 | **not closed** (`ω̄` vanishes on the disks of `x = 0, ∞`) |

In every row the matrix of integrals has `p`-adic rank `g − 1` and its kernel kills all integrated classes modulo
`p⁸` (one or more classes beyond the `g − 1` needed, which tests the integrals; for `k = 5` every extra class is an
exact integer combination of the others (review z50), so there it tests additivity only). Since rank `J(ℚ) ≤ g − 1`,
classes
of `p`-adic rank `g − 1` span the image of `J(ℚ)` under the logarithm, so the kernel is the annihilator of `J(ℚ)`
whichever classes are used (at `p = 19` the point over `ℚ(√2)` does not split and is not needed).
Further primes tried for k = 5 (`7H-D-chabauty_k5_extra.txt`): 11 (`ω̄` vanishes on the disk of `x = 0`), 17, 31, 47
(two admissible abscissas without known point each): not closed there. So each `k` is closed at two primes
(k = 4: 5, 7; k = 5: 23, 19; k = 6: 13, 11), independently. "Strong conditions" (`p ≡ 3 mod 4`): `x̄` must be the abscissa of an
`𝔽_p`-point of (C) itself on the product of the two norm-one groups of `𝔽_p(i)` (enumerated, four sign patterns);
this uses `U = u²`, `V = w^{2k}` and `uw = ζ²` in full. ∎

For k = 5, 6 the set `D1(ℚ)` itself is **not** determined (disks without known point are only shown to contain no
solution).

## 6. What is proved, for which patterns, on what it depends

- **Closed (conditionally on the computations): all 12 sign patterns** of the three diagonal supports, for all
  Gaussian integers (so for all primes `p, q`, and for composite blocks): 7H-D-2 (k = 4), 7H-D-3 (k = 5),
  7H-D-4 (k = 6). The supports are those of lines `4 4 | (4,−4) (4,4) (3,−3)`, `5 5 | …`, `6 6 | …` of
  `seven_goal_eliminations/residual_k6_l6_round13b.txt`.
- Dependencies: (i) only the form (E) of the relation from `SEVEN_TWO_PRIMES.md` §1 (re-derived in §1); no
  statement of rounds 10–13 is used; (ii) PARI: `bnfinit`, `bnfcertify`, `bnfsunit`, `idealstar/ideallog`,
  `factorpadic`, `nfroots`, `hyperellcharpoly`; (iii) my `h2descent.py` (22 controls, §3; written and checked in one
  session, not reviewed); (iv) Sage's Coleman integration through passagemath, with `sage.misc.profiler` stubbed;
  two checks: the kernel kills more classes than needed (this would not detect one fixed wrong linear change of
  all integration vectors), and the characteristic polynomial of Sage's Frobenius matrix agrees with PARI's
  `hyperellcharpoly` modulo `p^11` or `p^12` at each of the six pairs `(k, p)` used (this tests the matrix from
  which such a change would come, up to conjugation); and `7H-D-firstorder.py`: for integer combinations of the
  known classes that vanish in `J(𝔽_p)`, the logarithm modulo `p²` is computed without Frobenius (exact Cantor
  arithmetic over ℚ and a first-order formula) and compared with Sage's integrals: 103 combinations with
  non-zero first-order logarithm (2, 10, 25, 0, 65, 1 at `(k, p)` = (4,5), (4,7), (5,23), (5,19), (6,13), (6,11)),
  no disagreement; for k = 4 (p = 5 and p = 7) `ω̄` is recomputed in this way and is the same; for k = 5, 6 the
  first-order logarithms found span a space of dimension 1, 0, 3, 1 < g − 1, so `ω̄` is **not** recomputed there
  (box too small, or the logarithms of the known classes are dependent modulo `p`; not decided); (v) theorems used as black boxes: the odd-degree 2-descent
  (injectivity of `x − T`, the local dimension formula), Chabauty–Coleman, torsion injects into `J(𝔽_p)`.
- Not GRH-dependent (all class groups certified). The lemma on leaving odd primes with `p² ∤ disc` out of `S` is
  not needed (second run).

## 7. What was not done, what resists

- No independent implementation (Magma `TwoSelmerGroup`, `Chabauty`) was available: the Selmer ranks of the actual
  curves rest on one implementation plus controls of genus ≤ 3. This is the weakest link; a Magma run on the
  three models `f_1` of `7H-D-chabauty.txt` would settle it.
- `D1(ℚ)` for k = 5, 6; the ranks of A0, B0, D2, D3, D4 where the code gave no bound; an even-degree descent; a
  Mordell–Weil sieve (not needed); the covers "V is a 2k-th power" as curves (used only modulo `p`).
- The reduction (R1) of the set-up note was not used. The other 31 cone supports are not touched here.
- The Chabauty step needs a prime where the quadratic point splits and no admissible disk is open; this was found
  by trying `p ≤ 47` (k = 5: 7, 11, 17, 31, 47 fail, 19 and 23 work; k = 6: 13 and 11 work). Larger `k` on the same diagonal
  would need the same luck, and bnfinit for degree `2k − 1`.

## 8. Prior art searched

Web searches (29 Nov 2026; titles and snippets only, pages not opened): "magic hourglass" squares centre
`p^k q^l` Chabauty hyperelliptic; magic square of squares hourglass Gaussian primes norm-one curve Chabauty
2-descent; uwe-schwarz magic-squares-of-squares two-block Jacobian rank Chabauty; Voronsbekher Zenodo magic
hourglass. Hits were general (arXiv 1908.03236, 2609.09351, 2510.08286, MathPages kmath417, Wikipedia); none
showed these curves or a Chabauty argument for hourglass supports. Not searched in this session: multimagie.com,
the GitHub repositories named in the rules (not opened), Zenodo's own search. The LMFDB was used for the controls.
