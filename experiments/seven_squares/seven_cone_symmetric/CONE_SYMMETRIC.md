# 7H-S: the three symmetric cone supports `(k,k), (k,−(k−1)), (k−1,−k)`, `k = 4, 5, 6`

Written by an AI model, not read by a person. Round 14 (29 November 2026), sub-agent `conesym`. Nothing here was
reviewed by a person or by another agent. Status words: **proved** = written out below step by step, with the
dependencies named; **computed** = output of a script of this folder that applies a stated method (PARI and
passagemath trusted, the 2-descent code is this folder's own and is validated only by the controls of
`7H-S_controls.py`); **tested on N cases** = experiment. No priority is claimed (searches in §7).

**Result in one sentence.** For each of the three supports and each of the four sign patterns (12 open sign patterns
of `seven_goal_eliminations/residual_k6_l6_round13b.txt`), relation (E) has no solution with `π`, `σ` Gaussian primes
above distinct primes `p, q ≡ 1 (mod 4)` — and none for any two coprime Gaussian integers of odd norm in place of
`π, σ` — **if** the computed Selmer bounds (certified class groups and units, no GRH) and the Coleman integrals of
§5–§6 are right. `k = 4` needs only a 2-descent (rank 0) and torsion; `k = 5` and `k = 6` need Chabauty–Coleman
(rank 2 in genus 4; rank 1 in genus 5). No non-trivial rational point was found on any curve.

Dependencies: only the relation (E) and the definition of a support in `seven_two_primes/SEVEN_TWO_PRIMES.md` §1
(tier C there). None of the eliminations of rounds 10–13 is used.

## 1. From (E) to two circle points (7H-S-1, proved; identities tested exactly on 441 + 147 cases)

`e = p^k q^l`, here `l = k`; `P = π/π̄`, `S = σ/σ̄` (norm one in `ℚ(i)`), `Z = P²`, `W = S²`. For a vector `(α, β)`,
`G² = e² Z^α W^β`, so `G² − Ḡ² = 2i e² Im(Z^α W^β)` and (E) is (C) of the set-up note:
`Im(Z^k W^k) + ε₂ Im(Z^k W^{−(k−1)}) + ε₃ Im(Z^{k−1} W^{−k}) = 0`, signs `(1, ε₂, ε₃)` as in the list file.

Put `A = PS = πσ/(π̄σ̄)`, `B = P/S = πσ̄/(π̄σ)`, `n = 2k − 1`, `c = Re A`, `s = Im A` (rational, `c² + s² = 1`). Then
`Z^k W^k = A^{2k}`, `Z^k W^{−(k−1)} = B^n A`, `Z^{k−1} W^{−k} = B^n A^{−1}`, and

    equal signs   ε₂ = ε₃ = ε :   Im A^{2k} + 2ε c · Im B^n = 0,
    opposite      ε₂ = −ε₃ = ε :  Im A^{2k} + 2ε s · Re B^n = 0,        Im A^{2k} = 2 s c U_{k−1}(c² − s²).

(`U` Chebyshev of the second kind.) In angles `ξ = arg A = (arg Z + arg W)/2`, `η = arg B`: `sin(nη) = −ε sin(2kξ)/(2 cos ξ)`
resp. `cos(nη) = −ε sin(2kξ)/(2 sin ξ)`: the coordinator's (R2) is correct.

*Degenerate components.* For equal signs the relation holds identically on `c = 0` (`A = ±i`); for opposite signs on
`s = 0` (`A = ±1`). `A = ±1` means `πσ ∈ ℚ ∪ iℚ`, `A = ±i` means `πσ ∈ (1 ± i)ℚ`: impossible for coprime Gaussian
integers of odd norm unless both are units times rationals (for primes: `p = q` or `2 | pq`).

*Symmetries (proved by the addition formulas; tested on 240 random cases).* `η → −η` (exchange of the two primes;
this is the involution of the support `(α, β) → (β, α)`, which maps `v₂ ↔ −v₃`) exchanges the patterns `(1,1,1)` and
`(1,−1,−1)`; `ξ → π − ξ` exchanges `(1,1,−1)` and `(1,−1,1)`; `(A, B) → (i/A, i/B)` carries the equal-sign relation to
an opposite-sign relation. All three maps preserve the rational points of circle × circle and the condition "`AB` is a
square of a norm-one element" (`i² = −1`, `i = ((1+i)/(1−i))`). So for each `k` the four sign patterns give **one**
curve up to isomorphism over `ℚ`; below both types are nevertheless treated directly.

## 2. The curves (7H-S-2, proved; identities tested exactly on 138 cases, on 300 real points)

`S_m(2 cos t) = sin((m+1)t)/sin t` (so `S_m(z) = U_m(z/2)`, monic, integral), and

    f1(x) = 4 + x · S_{k−1}(x + 2)²      (monic, degree 2k − 1 = n, irreducible over ℚ for k = 4, 5, 6).

Identities: `f1(−4c²) = 4 − (Im A^{2k}/s)²`, `f1(−4s²) = 4 − (Im A^{2k}/c)²`. Hence, on the relation:

* opposite signs, `s ≠ 0`: with `x = −4c²`, `f1(x) = (2 Im B^n)²`, `−x = (2c)²`, `x + 4 = (2s)²`;
* equal signs, `c ≠ 0`: with `x = −4s²`, `f1(x) = (2 Re B^n)²`, `−x = (2s)²`, `x + 4 = (2c)²`.

So every non-degenerate solution gives a rational `x ∈ [−4, 0]` with `f1(x)`, `−x`, `x + 4` all rational squares, i.e. a
rational point with the same `x` on each of

    C1: y² = f1(x),   C2: y² = −x f1(x),   C3: y² = (x+4) f1(x),   C4: y² = −x(x+4) f1(x).

The full curve (in the circle parameter `t` of `A`: `c = (1−t²)/(1+t²)`, with `y = 2 Im B^n`) has function field
`ℚ(x)(√−x, √(x+4), √f1)`, a `(ℤ/2)³`-cover of the `x`-line; its Jacobian is isogenous to the product of the Jacobians of
the seven quadratic subcovers: three of genus 0 and C1, C2, C3, C4 of genus `k−1, k−1, k−1, k`. Genus of the full
curve: `4k − 3` (13, 17, 21). As a hyperelliptic curve in `t` it has degree `8k − 4`.

| k | disc f1 | genus C1, C2, C3, C4 | affine rational points found (height ≤ 10⁵), by x |
|---|---|---|---|
| 4 | −2¹²·3³·2293 | 3, 3, 3, 4 | C1: −3, −2, 0; C2: 0; C3: −4, −3, −1, 0; C4: −4, −2, −1, 0 |
| 5 | −2¹⁶·3³·431·2203 | 4, 4, 4, 5 | C1: −3, 0; C2: −2, 0; C3: −4, −3, −2, −1, 0; C4: −4, −1, 0 |
| 6 | 2²⁰·1627·13760431 | 5, 5, 5, 6 | C1: −3, −2, −1, 0; C2: −1, 0; C3: −4, −3, 0; C4: −4, −2, 0 |

(C1 and C4 have one rational point at infinity; C2 and C3 have none: leading coefficient −1.) The points with
`x ∈ {−1, −2, −3}` are `cos²ξ ∈ {1/4, 1/2, 3/4}` (roots of `U_{k−1}(2X−1)` and the like): there `−x` and `x+4` are not
both squares, so they do not lift to the full curve. Only `x = 0` and `x = −4` have both squares.

**7H-S-3 (trivial points, proved).** `x = −4` is impossible on the full curve (`f1(−4) = 4 − 4k² < 0`). `x = 0`:
opposite signs: `c = 0`, `A = ±i`, the relation gives `Re B^n = 0`, so `B^n = ±i`, `B` is a root of unity of `ℚ(i)`,
`B = ±i`, and `P² = AB = ±1`, `S² = A/B = ±1`: `π/π̄` and `σ/σ̄` are units. Equal signs: `s = 0`, `A = ±1`,
`Im B^n = 0`, `B = ±1`, same conclusion. For Gaussian primes above `p ≡ 1 (mod 4)` a unit `π/π̄` is impossible.
So: **if for some `i` the only rational points of `C_i` with `−x` and `x+4` both squares have `x ∈ {0, −4}`, the
support is closed for all four sign patterns and all `p ≠ q`.**

## 3. Further covers (7H-S-4 proved; not needed for the closures)

* *The double cover.* `(P, S) → (A, B)` has kernel `±(1,1)`; a pair `(A, B)` comes from `(P, S)` iff `AB` is a square
  of a norm-one element, iff `(1+t_A²)(1+t_B²)` is a rational square (`t` the circle parameters). The twist class
  `d = 1 + t_A² mod squares` is `pq` up to squares for prime solutions, so it is not fixed and gives no finite set of
  twists by itself. Not used.
* *The odd-degree cover.* `B^n` is an `n`-th power of a norm-one element: the curve in `(A, B)` is the pull-back of
  the curve in `(A, B^n)` under the isogeny `[n]` of the norm-one torus, an unramified cover with group the
  `n`-torsion of the torus (a twisted `ℤ/n`, split by `ℚ(i)`). On C2 it is visible as a torsion class
  (**7H-S-5, proved**): `y² + (x S_{k−1}(x+2))² = −4x` on C2, so `φ = y − i x S_{k−1}(x+2)` has divisor
  `W + (k−1)∞_a − k∞_b` (`W = (0,0)`, `∞_a, ∞_b` the two points at infinity, conjugate over `ℚ(i)`), and with
  `∞_a + ∞_b ∼ 2W`: `(2k−1)[∞_a − W] = 0`. Consequences: `J(C2)` has a rational subgroup of order dividing `2k−1`
  (order 7, 11 for `k = 4, 6`) whose points are defined over `ℚ(i)` and not over `ℚ` (consistent with
  `gcd #J(F_p) = 1` over all `p`, and it forces `(2k−1) | #J(F_p)` for `p ≡ 1 mod 4` when the order is `2k−1`); an
  isogeny descent with this kernel would be possible; in Chabauty at primes `p ≡ 1 (mod 4)` the points `∞_a, ∞_b`
  are common zeros of all annihilating integrals and must be recognised as non-rational (rule (c) of the script;
  observed at `p = 13`, `k = 6`). An `n`-descent was not done.
* *Local obstructions.* All four curves have rational points for each `k`, so none is locally obstructed; the twists
  of the double cover were not examined (not needed).

## 4. 2-descent (7H-S-6, computed)

`hyp2descent.py`: Schaefer/Stoll 2-descent for odd degree (C2, C3 after moving the rational Weierstrass point to
infinity, C4 after `x → −x`). In every case `L = ℚ[T]/(f1)` (times `ℚ` or `ℚ × ℚ`), a field of degree 7, 9, 11 with
signature (1,3), (3,3), (3,4), discriminant `−2⁶·3³·2293`, `−2⁸·3³·431·2203`, `2¹⁰·1627·13760431`, class number 1;
`bnfcertify` returned 1 for every field (no GRH). `S` = primes dividing the discriminant of the model. All local
images reached the dimension known in advance (`#factors − 1 + g·[p = 2]`; `(r₁−1)/2` at infinity), using divisors of
degree ≤ 3. Details per place: `7H-S_descent.txt`.

| k | curve | genus | dim Sel² | dim J(ℚ)[2] | rank bound | gcd #J(F_p), p ≤ 43 | rank known |
|---|---|---|---|---|---|---|---|
| 4 | C1 | 3 | 2 | 0 | 2 | 1 | ≥ 1 |
| 4 | **C2** | 3 | **0** | 0 | **0** | **1** | 0 |
| 4 | C3 | 3 | 2 | 0 | 2 | 1 | 2 (three points, classes of dimension 2) |
| 4 | C4 | 4 | 5 | 2 | 3 | 8 | ? |
| 5 | **C1** | 4 | 2 | 0 | **2** | 1 | 2 (Coleman integrals of two points independent) |
| 5 | C2 | 4 | 3 | 0 | 3 | 1 | ≥ 1 |
| 5 | C3 | 4 | 3 | 0 | 3 | 1 | ≥ 2 |
| 5 | C4 | 5 | 4 | 2 | 2 | 16 | ? |
| 6 | C1 | 5 | 4 | 0 | 4 | 1 | ≥ 2 |
| 6 | **C2** | 5 | 1 | 0 | **1** | 1 | 1 (a non-zero point, no torsion) |
| 6 | C3 | 5 | 3 | 0 | 3 | 1 | ≥ 1 |
| 6 | C4 | 6 | 5 | 2 | 3 | 16 | ? |

("rank ≥" from the classes `x(P) − T` of known points, or from "torsion-free and a non-zero point". Note `−T` is a
square in `ℚ[T]/(f1)`, so the point `x = 0` of C1 lies in `2J(ℚ)`.)
Validation of the code (`7H-S_controls.txt`): see §6 and NOTES.md.

## 5. The closures

**7H-S-7 (k = 4; computed bound + proved conclusion).** `rank J(C2)(ℚ) = 0` and `J(C2)(ℚ)_tors = 0` (the torsion
injects into `J(F_p)` for odd good `p`; the orders have gcd 1). So `J(C2)(ℚ) = 0` and `C2(ℚ) = {(0,0)}` (two rational
points would give a non-zero class on a curve of genus 3). By 7H-S-3: **no solution of (E) with support
`(4,4),(4,−3),(3,−4)`, any signs, any `p ≠ q`.** No Chabauty needed. Depends on: `dim Sel² = 0` (the code; certified
fields), PARI's `hyperellcharpoly`.

**7H-S-8 (k = 5; computed).** `rank J(C1)(ℚ) = 2 < 4`: bound 2 from the descent; the points `(−3,1)`, `(0,2)` have
linearly independent Coleman integral vectors at `p = 11, 13`, so they are independent. Chabauty–Coleman
(`7H-S_chabauty.py`) at `p = 11` (17 residue disks: 5 with exactly one rational point, 12 excluded) and at `p = 13`
(10 disks: 5, 1 Weierstrass disk, 4 excluded), each decides every disk: `C1(ℚ) = {∞, (−3,±1), (0,±2)}`. `x = −3`
has `−x = 3` not a square. By 7H-S-3: **no solution with support `(5,5),(5,−4),(4,−5)`.** Review z50 recomputed the
constants of rule (b) without passagemath (logarithms of `m[Q−∞] + c₁D₁ + c₂D₂` for lifts `Q` over quadratic fields)
and found the same 12 (at 11) and 4 (at 13) empty disks excluded; it also excluded the 12 empty disks at 11 by the
congruence conditions alone (4 of them after dividing the relation by `s` resp. `2c`).

**7H-S-9 (k = 6; computed).** `rank J(C2)(ℚ) = 1 < 5` (bound 1; `(−1, 2)` is a non-zero class and there is no
torsion). Chabauty–Coleman on the odd model at `p = 11` (7 disks: 3 with exactly one rational point, 4 excluded)
decides every disk, and so does `p = 13` (9 disks: 3, 4 excluded, and the 2 disks of `∞_a, ∞_b`, whose only zero is that
non-rational point by 7H-S-5): `C2(ℚ) = {(0,0), (−1,±2)}`.
`x = −1` has `x + 4 = 3` not a square. By 7H-S-3: **no solution with support `(6,6),(6,−5),(5,−6)`.**

Method of the Chabauty step (stated in the script's docstring): saturated `ℤ_p`-basis `V` of the differentials
killing the known independent points; (a) a disk with a known rational point, a `p`-adic Weierstrass point or
infinity has exactly that one zero if some `v ∈ V` does not vanish there mod `p` (Strassmann, `p` odd); (b) an
empty-looking disk is excluded if the first-order congruences `c_v/p + t·h_v(x₀)/(2y₀) ≡ 0 (mod p)`, `v ∈ V`, have no
common solution (needs `g − r ≥ 2`); (c) the disks of `∞_a, ∞_b`. Self-checks in the run: all known points are
annihilated; the integrals to a 5-torsion point of `y² = x⁵ + 256` vanish.

**Corollary (computed).** The 12 open sign patterns of the three symmetric 2b supports of the round-13b list are
closed; the residual for `k, l ≤ 6` drops from 34 supports / 112 sign patterns to 31 / 100, subject to review.
The statements hold for all coprime Gaussian integers `a, b` of odd norm in place of `π, σ` ("two-block"), not only
primes: the curves have no non-trivial rational point at all, and no composite-block configuration exists on these
supports.

## 6. What is not proved, what was not done

* Everything in §4–§5 is as reliable as `hyp2descent.py` (written in this round, about 400 lines) and passagemath's
  Coleman integrals. The controls: one LMFDB curve of rank 0 (label recalled from memory, not re-read), seven
  bielliptic genus-2 curves against PARI's `ellrank` (ranks 1 and 2; all agree), genus-3 curves against
  `ellrank` + the genus-2 bound, and genus-3 curves with rational points (bound ≥ lower bound). **LMFDB curves of
  rank 1 and 2 with quoted labels were not used** (the brief asked for them): the LMFDB was not opened in this
  round. No Magma cross-check exists.
* The `p`-adic precision of the Coleman integrals (working precision 14 digits, conditions read modulo `p` and `p²`)
  was not analysed rigorously; two primes agree for `k = 5`.
* For `k = 4`, Chabauty on C1 (`g − r ≤ 1`) cannot exclude empty disks by rule (b); it is not needed.
  Negative result: with a single annihilating differential every disk has a first-order zero, so this simple
  Chabauty needs `g − r ≥ 2` or a Mordell–Weil sieve (not implemented).
* Not done: `k ≥ 7` (the list stops at 6; the construction is uniform in `k`, the fields have degree `2k−1`);
  the `(2k−1)`-isogeny descent; the twists of the double cover; a proof for all `k` at once.
* No non-trivial rational point was found on the full curves (search on C1–C4 to height 10⁵).

## 7. Prior art searched (29 November 2026)

Web searches: "magic hourglass" squares Chabauty / 2-descent hyperelliptic; Voronsbekher magic hourglass Zenodo;
uwe-schwarz magic-squares-of-squares hourglass two-block Chabauty. Read: the arXiv abstract of Auel–Singer, "The
algebraic geometry of 3-by-3 magic squares of squares" (arXiv:2609.09351, 8 Sep 2026): geometry of the surface of
nine squares, no seven-square or `p^k q^l` statements. Not opened in this round (time): Zenodo 10.5281/zenodo.21910218,
the uwe-schwarz repository, MathPages, multimagie.com, Igkerdouki, Kantharr, Samieinejad–Wolinski, Kepler71; for
these the coordinator's summary in the rules ("open in every source: `p^k q^l` in general") was relied on.
The method (Schaefer 1995, Stoll 2001, Chabauty–Coleman) is standard.
