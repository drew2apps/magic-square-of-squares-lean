# Nine squares, three primes: supports, exact relations, the curves, two partial theorems

Written by an AI model, not read by a person. Agent `three`, 28 November 2026. Reviewed in run 15 by a separate hostile AI agent
(review z36, part A, `reviews/review_z36.md`: holds, tier C; its texts applied below; Theorems P and Q renamed N3-P and
N3-Q, to avoid clashes with other theorems of the repository); nothing in Lean.
"Proved" = written out below step by step; each computational step is an exact script in this folder (named with
its output). It rests on the set-up of `NINE_TWO_PRIMES.md` §1.1–1.3 (agent N9; reviewed by z33: holds) carried over to three
primes (§1 below), and on rank 0 for five elliptic curves of conductor 32, 48 (two), 56 and 80, all with full
rational 2-torsion: PARI's `ellrank` (a 2-descent over Q, bounds (0, 0); `ell2cover` gives no cover beyond
E(Q)[2]) and, independently, L(E,1) != 0 (`ellanalyticrank`, numerical) with Kolyvagin (review z36).

## 0. Results

Setting: 3×3 magic square of nine distinct squares, coprime entries, centre `e²`, `e = p1^k1 p2^k2 p3^k3`,
`p_i ≡ 1 (mod 4)`; deviations `a, b, c = a + b, d = a − b`; `x = s_x e² sin(v_x·θ)`, `v_x ∈ ℤ³`, `|α_i| ≤ k_i`,
`(v, s) ~ (−v, −s)`, `z_i = (π_i/π̄_i)² = e^{iθ_i}`.

1. **Classification (proved, all exponents).** Step U at the three primes for the four triples, with primitivity,
   holds iff *in each coordinate at most one of the four vectors has `|α_i| < k_i`*. Hence 7 coarse shapes (V vertex,
   E edge point, F face point, I interior point of the box): VVVV, EVVV, FVVV, IVVV, EEVV, EFVV, EEEV. Counts for all
   `k ≤ 3` in `classify_3.txt` (e.g. `k = (1,1,1)`: 177 supports, 15 orbits; `(2,2,2)`: 2717, 144; `(3,3,3)`: 10969,
   525). Unlike two primes, all four vectors can be vertices.
2. **Theorem N3-P (Theorem P in revision 1 and in the scripts; proved; any number of primes, any exponents).** There is no solution whose four vectors satisfy
   `±v_a ± v_b ± v_c ± v_d = 0` for some choice of signs. In particular the all-vertex support VVVV is impossible
   for every `(k1, k2, k3)`: *if the centre root has exactly three prime factors, some prime of the centre root
   divides one of the four deviations* (i.e. divides two further entries of the square). Rests on: the quartic
   `y² = T⁴ − 3T² + 1` has only the rational points `T = 0, ∞` (Jacobian of conductor 80, rank 0, torsion 4).
   Its all-vertex case for exactly three primes is §1 of `research/prime-support/three-block-squarefree.md` of
   github.com/uwe-schwarz/magic-squares-of-squares (20 August 2026, AI-generated, unrefereed), by the same curve.
3. **Theorem N3-Q (Theorem Q in revision 1 and in the scripts; proved; any number of primes, any exponents).** In a solution no three of the four vectors satisfy
   `±v_x ± v_y ± v_z = 0` or `2v_x ± v_y ± v_z = 0`. For the unit relations (R1), (R2) this is rules L and F of
   Theorem S2 (`sunit_r2/SUNIT_R2.md`, seven squares), re-derived here independently; for (R3), (R4)
   (`c ± d = 2a, 2b`; the {2,1,1} subproblem of MathPages kmath511) no earlier statement was found in the sources of
   review z35 (no claim that it is new). Rests on rank 0 for curves of conductor 32, 48, 56, 80.
   **Squarefree centre root `e = p1p2p3`:** every support that contains a dependent triple contains one of these
   two kinds, so in a solution every three of the four vectors are linearly independent. Theorems N3-P and N3-Q exclude 101 of the 177 supports
   (9 of 15 orbits), 19,392 of the 33,984 (support, roles, signs) cases; **76 supports in 6 orbits (14,592 cases)
   remain open**, so "the centre root is not a product of three distinct primes" is **not proved here**; the uwe-schwarz archive
   (`three-block-squarefree.md`, 20 August 2026) and MagicNumbers claim it (unrefereed; not checked here). For larger
   exponents N3-P and N3-Q exclude little: 221 of 2717 supports for `k = (2,2,2)`, 389 of 10969 for `(3,3,3)`.
4. **Exact relations (proved).** Lemma X3: a relation extreme at prime `i` gives `T = λ·π̄_i^{4k_i}` with `λ` still a
   non-zero *rational* integer, and `λ` is divisible by an explicit product of powers of the other primes; Lemma H3
   and the first step are in §3. The first step no longer yields `2^n ± 1`: it yields `p_i^{2g_i} | X`, `Y`,
   `X² + 9Y²` or `9X² + Y²` with `X + iY` a monomial in the other Gaussian primes — two congruences on two
   independent unknowns, no elimination.
5. **Search (exact).** No nine-square, eight-square or three-full-line configuration for: 1,543,465 prime triples
   `p < q < r ≤ 3000`, exponents (1,1,1) (843,274 of them with centre root `> 10⁹`); 194,472 triples with
   exponents (2,1,1), primes `≤ 900`; 417,008 triples of pairwise coprime Gaussian integers of norm `≤ 1000`.
   Controls agree with `sunit_theorem/seven.c` (Bremner's 425 and its multiples found, nothing else).

## 1. Set-up with three primes (carried over from N9 §1)

`G_x = ∏ π_i^{k_i+α_i} π̄_i^{k_i−α_i}`, `x = s_x Im(G_x²)`, `G_x² = e² z^{v_x}`. `v_{π_i}(G_x²) = 2(k_i + α_i)`,
`v_{π_i}(Ḡ_x²) = 2(k_i − α_i)`; `v_{p_i}(x) = 2(k_i − |α_i|)` if `α_i ≠ 0`, `≥ 2k_i` if `α_i = 0`.
**Torsion lemma:** `z^v` (also for `v ∈ ½ℤ³`) is a root of unity only for `v = 0` (valuation `2v_i` at `π_i`).
**Rationality:** `e^{iθ_i/2} = ±π_i/π̄_i ∈ ℚ(i)`, so for every `v ∈ ½ℤ³` the point `e^{i v·θ}` is a rational point of
the circle, and for `v ∈ ℤ³` both `tan(v·θ/2)` and `tan(v·θ/4)` are rational or ∞.
Relations: (R1) `c − a − b`, (R2) `d − a + b`, (R3) `c + d − 2a`, (R4) `c − d − 2b`; one for each triple.

## 2. Step U and the supports (Task 1)

*Step U.* In a relation the terms `c_x s_x G_x²`, `c_x s_x Ḡ_x²` have `π_i`-valuations `2(k_i ± α_i)` (coefficients
1, 2 are units). If the largest `|α_i|` of the triple, `A > 0`, were attained once, one term would have strictly
least valuation. So in every triple the largest `|α_i|` is attained at least twice.
*Primitivity.* If all four `|α_i| < k_i` then `p_i² | x` for all `x`; so `max |α_i| = k_i`.
*Consequence.* If two or more vectors had `|α_i| < k_i`, a triple containing both and one extreme vector attains its
maximum once. Conversely, if at most one vector is non-extreme at `i`, every triple contains two extreme ones. So:

**Step U + primitivity ⟺ for each `i`, at least three of the four vectors have `|α_i| = k_i`.**
(`classify.py` part (1): literal Step U on all 4-subsets for `k = (1,1,1), (1,1,2), (1,2,2), (2,2,2)` —
632,920 subsets — agrees with this in every case.)

Call `E(v) = {i : |α_i| < k_i}`. The sets `E(v_x)` of the four vectors are pairwise disjoint subsets of `{1,2,3}`.
There are 4 vertex classes `(k1, ±k2, ±k3)` modulo sign. The partitions give exactly seven shapes:

| shape | description | faces |
|---|---|---|
| VVVV | the four vertices | every pair of opposite faces carries all four |
| EVVV | three vertices, one point inside an edge | one direction with three, two with four |
| FVVV | three vertices, one point inside a face | two directions with three |
| IVVV | three vertices, one interior point (no extreme coordinate, non-zero) | every direction three |
| EEVV | two vertices, two edge points on edges of different directions | two directions with three |
| EFVV | two vertices, a face point and an edge point (edge direction = normal of the face) | every direction three |
| EEEV | one vertex, three edge points in the three directions | every direction three |

("Inside" allows the coordinate 0. For `k = (1,1,1)` IVVV does not occur since the only interior point is 0.)
Fine counts (`classify_3.txt`): supports / orbits under coordinate signs and exponent-preserving permutations /
orbits of role-assigned supports under these and the role symmetries `{id, (ab), (cd), (ab)(cd)}` (the symmetries of
the square preserve `{a, b}` = diagonals and `{c, d}` = middle lines):
(1,1,1): 177 / 15 / 59; (1,1,2): 445 / 68 / 362; (1,2,2): 1105 / 156 / 870; (2,2,2): 2717 / 144 / 747;
(1,2,3): 1765 / 445 / 2655; (3,3,3): 10969 / 525 / 2899. The four vectors have rank 3 except for a few supports of
rank 2 (6 of 177 for (1,1,1)); the only support with a relation `±v_a ± v_b ± v_c ± v_d = 0` is VVVV.

## 3. Exact relations and precision (Task 2)

Fix a prime `i` and a relation on three deviations. Normalise every vector with `|α_i| = k_i` to `α_i = +k_i`
(change `(v, s)` to `(−v, −s)`). For such `x` put `μ_x = ∏_{j≠i} π_j^{2(k_j+α_{x,j})} π̄_j^{2(k_j−α_{x,j})}`,
`|μ_x| = ∏_{j≠i} p_j^{2k_j}`, and over the vectors concerned `m_j = min α_{x,j}`, `M_j = max α_{x,j}`.

**Lemma X3 (proved).** If the three vectors of the relation are extreme at `i`, then
`T := Σ c_x s_x μ_x = λ·π̄_i^{4k_i}` with `λ` a non-zero rational integer, and
`∏_{j≠i} p_j^{2k_j + 2max(m_j, −M_j)}` divides `λ`. Consequently
  `p_i^{2k_i} ≤ C·∏_{j≠i} p_j^{2 min(M_j, −m_j)}`,  `C = Σ|c_x| ∈ {3, 4}`.
*Proof.* `G_x² = π_i^{4k_i} μ_x`; the relation is `π_i^{4k_i} T = π̄_i^{4k_i} T̄`. `T ≠ 0`: `T = 0` is `Σ c_x s_x ζ_x = 0` with
`|ζ_x| = 1`, `ζ_x = μ_x/|μ_x|`; for coefficients `±1` the three `ζ` differ by primitive cube roots of unity, not in
`ℚ(i)`; for `(±1, ±1, ±2)` two of them are equal up to sign, a non-trivial monomial `z^v = ±1`. As `π_i, π̄_i` are
coprime, `π̄_i^{4k_i} | T`, and `λ = T/π̄_i^{4k_i}` satisfies `λ = λ̄`. Every `μ_x` is divisible by
`π_j^{2(k_j+m_j)} π̄_j^{2(k_j−M_j)}`, prime to `π̄_i`; so this divides `λ ∈ ℤ`, hence so does its conjugate, hence
`p_j^{max(2k_j+2m_j, 2k_j−2M_j)} | λ`. Then `|λ| p_i^{2k_i} = |T| ≤ C ∏ p_j^{2k_j}`. ∎
So the answer to "is the cofactor still a rational integer": yes, by the same proof; what is new is (a) *which*
relations are exact at `i` — all four if no vector is exceptional at `i`, exactly one otherwise — and (b) the
content of `T`, which in two primes was always 1. With both signs `±k_j` present for each `j` the inequality is
`P_i ≤ √C·P_j P_l` (`P_i = p_i^{k_i}`): a multiplicative triangle inequality, which does not force any prime power
to be close to another (two primes: `P_1 ≤ √3 P_2` and `P_2 ≤ √3 P_1`). When the triple lies on one side at `j`
(`m_j > 0`) it is strong: e.g. for `(k1,k2,k3), (k1,k2,−k3), (k1,β,k3)`, `β > 0`: `P_1² p_2^{2β} ≤ C·P_3²`.

**Lemma H3 (proved; precision).** Let `E` be exceptional at `i`, `α_i(E) = k_i − g`, `1 ≤ g ≤ k_i` (after a sign
change), and let `x, y` be two other vectors; `w_j` = width of `{α_{x,j}, α_{y,j}}`, `W_j` = width with `α_{E,j}` added,
`A_• = ∏_{j≠i} π_j^{2(M_j−α_{•,j})} π̄_j^{2(α_{•,j}−m_j)}`. The relation on `{x, y, E}`, divided by the unit parts, reads
  `c_x s_x A_x + c_y s_y A_y + c_E s_E (π_i/π̄_i)^{2g} A_E ≡ 0 (mod π_i^{4k_i−2g})`.
(i) *First step:* `π_i^{2g}` divides the non-zero Gaussian integer `N = c_x s_x A'_x + c_y s_y A'_y` (`A'` formed with
`x, y` only, `A'_y = Ā'_x`, `|A'| = ∏ p_j^{w_j}`). For coefficients `±1`: `p_i^{2g}` divides `X` or `Y`, where
`X + iY = A'_x`, `X² + Y² = ∏_{j≠i} p_j^{2w_j}`; for `{±1, ±2}`: `p_i^{2g}` divides `X² + 9Y²` or `9X² + Y²`. Sizes:
`p_i^{2g} < ∏ p_j^{w_j}` resp. `p_i^{g} ≤ 3 ∏ p_j^{w_j}`.
(ii) *Precision:* `M = π̄_i^{2g}(c_x s_x A_x + c_y s_y A_y) + c_E s_E π_i^{2g} A_E` is a non-zero Gaussian integer
divisible by `π_i^{4k_i−2g}`, `|M| ≤ C p_i^g ∏ p_j^{W_j}`; so `p_i^{2k_i−2g} ≤ C·∏_{j≠i} p_j^{W_j}`.
*Proof.* Multiply the relation by `(π_i/π̄_i)^{2k_i}/e²`: the terms are `ζ_x^{-1}` (unit), `z_i^{2k_i}ζ_x` (valuation `4k_i`)
for `x, y`, and for `E` valuations `2g` and `4k_i − 2g`. Clear denominators. `M ≠ 0`, `N ≠ 0` by the three-term
argument of Lemma X3. ∎ (N9's Lemma H gets the exponent `h` by *multiplying* two such congruences; that uses that
all monomials are powers of one unit `ω`.)

(Bookkeeping of X3 and H3 checked on actual Gaussian primes, not solutions: `lemma_x3h3_check.py`, 4000 random
configurations with `k_i ≤ 3`: the identity and content of X3 on 17,460 (relation, prime) pairs, the congruences of
H3 (i) and (ii) on 30,540 pairs.)

**Where `2^n ± 1` went.** Modulo `π_i^{2g}` the three extreme vectors `x, y, z` satisfy `ζ_x : ζ_y : ζ_z ≡` fixed
ratios in `{±1, ±2, ±½}` (as N9: mod `p_i^{2g}` the deviations are `≡ a, ±a, ±2a`). In two primes `ζ = ω^{β}`, two
congruences on one unit, and elimination gives `2^n ≡ ±1`. In three primes `ζ_x/ζ_y`, `ζ_x/ζ_z` are monomials in two
independent units `z_j, z_l`: two congruences, two unknowns; they define a residue class of `(z_j, z_l)` mod
`π_i^{2g}`, not a condition on `p_i`. `2^n ± 1` survives only when the projections of `x, y, z` to the other two
coordinates are collinear (then the exponent lattice has rank 1). The three sets of congruences (one per prime)
couple `(z_2, z_3)`, `(z_1, z_3)`, `(z_1, z_2)` cyclically; I found no way to close the cycle.

## 4. The curves (Task 3)

**4.1 One surface, many curves.** Let `u_x = e^{i t_x} = z^{v_x}`. The nine-square equations
`s_c sin t_c = sin t_a + s_b sin t_b`, `s_d sin t_d = sin t_a − s_b sin t_b` define a surface `W ⊂ 𝔾_m⁴` (free
`u_a, u_b`; two choices each for `u_c, u_d`) not depending on the primes. A square with `m` centre primes is a point
of `W` whose coordinates generate a group of rank `≤ m`. Three primes, rank-3 support: the point lies on the curve
`C_n = W ∩ {u_a^{n_a} u_b^{n_b} u_c^{n_c} u_d^{n_d} = 1}`, `n` the primitive relation `Σ n_x v_x = 0`.
Up to a finite isogeny in the angles the curve depends only on `n` and the signs. Two primes: two relations, a finite
set. `n` is unbounded as the exponents grow (`max |n_x|` = 4, 8, 16, 30, 105 for `k` = (1,1,1), (1,1,2), (1,2,2),
(2,2,2), (3,3,3); `classify_3.txt`).

**4.2 Degrees.** With the required form `z_i = ((1 + iτ_i)/(1 − iτ_i))²`, `τ_i = tan(θ_i/4) ∈ ℚ`, each of the two
real equations has multidegree `(4k1, 4k2, 4k3)` in `(τ1, τ2, τ3)` over ℚ (total degree 12 for `k = (1,1,1)`); in
`t_i = tan(θ_i/2)` it is `(2k1, 2k2, 2k3)`. First estimate (adjunction for a *generic* complete intersection of two
hypersurfaces of multidegree `(d1,d2,d3)` in `(ℙ¹)³`): `2g − 2 = 12 d1d2d3 − 4(d1d2 + d1d3 + d2d3)`, i.e. `g = 25`
for `(2,2,2)` and `g = 289` for `(4,4,4)`. The actual curves are far from generic (below). The Newton-polytope /
mixed-volume count in the `z`-coordinates was not computed.

**4.3 Theorem N3-P.** Suppose `ε_a v_a + ε_b v_b + ε_c v_c + ε_d v_d = 0`. Replace `v_a, v_b` by `ε_a v_a, ε_b v_b` and
`v_c, v_d` by `−ε_c v_c, −ε_d v_d` (adjusting the `s_x`): `v_a + v_b = v_c + v_d =: 2Φ`. With `φ = Φ·θ`,
`ψ = (v_a − v_b)·θ/2`, `χ = (v_c − v_d)·θ/2`: `a = sin(φ+ψ)`, `b = s_b sin(φ−ψ)`, `c = s_c sin(φ+χ)`,
`d = s_d sin(φ−χ)` (times `e²`, `s_a = 1`). `e^{iφ}, e^{iψ} ∈ ℚ(i)` (§1), and `Φ ≠ 0`, `v_a ≠ v_b`, so
`T = tan φ ∉ {0, ∞}` (torsion lemma). The two relations are linear in `(cos χ, sin χ)` with determinant `∓2 sin φ cos φ ≠ 0`;
for `s_b = 1`: `cos χ = s_c cos ψ + s_d sin ψ/T`, `sin χ = s_c T cos ψ − s_d sin ψ` (for `s_b = −1` exchange the two
right sides). `cos² χ + sin² χ = 1` gives `sin²ψ/T² + T² cos²ψ ± 2 sin ψ cos ψ (1/T − T) = 0`; `cos ψ = 0` is
impossible, so with `S = tan ψ ∈ ℚ`: `S² ± 2T(1 − T²)S + T⁴ = 0`, discriminant `4T²(T⁴ − 3T² + 1)`. Hence
`T⁴ − 3T² + 1` is a rational square. The curve `y² = T⁴ − 3T² + 1` has Jacobian `Y² = X(X+1)(X+5)`, conductor 80,
`ellrank` = (0, 0) (and L(E,1) ≠ 0; review z36), torsion of order 4, so exactly four rational points: `T = 0` (two) and `T = ∞` (two). Both are
excluded. ∎ (`curves111.py` part (1) re-derives the quadratic for all 16 sign patterns.) Only `tan φ, tan ψ ∈ ℚ`
was used. The quotient curve `(tan φ, tan ψ)` has genus 1; the full curve covers it.

**4.4 Theorem N3-Q.** Let three of the vectors have rank 2 and satisfy `v_z = v_x + v_y` (angles `A, B, A + B`) or
`2v_x = v_y + v_z` (angles `A, A + B, A − B`), after sign changes. (Rank 1 cannot occur: two parallel vectors that are
extreme at the same prime are equal up to sign.) `A = b_1·θ`, `B = b_2·θ` with `b_1, b_2 ∈ ℤ³` independent, so
`t1 = tan(A/2)`, `t2 = tan(B/2)` and also `tan(A/4)`, `tan(B/4)` are rational (§1), and `e^{i(m1A + m2B)}` is a root
of unity only for `m = 0`. The relation of the triple — coefficients `(1,1,1)` or `2` on any one of the three, all
signs: `2·4·8 = 64` patterns, 32 distinct curves — is `F(t1, t2) = 0` of bidegree `≤ (2,2)`. `curves111.py` part (3)
factors every `F` over ℚ; each irreducible factor is of one of these kinds:
- it forces `e^{i(m1A + m2B)} ∈ {±1, ±i}`, `(m1, m2) ≠ 0` (torsion lemma), or it is `t² − 3`, `3t² − 1` (no rational root);
- genus 1 (bidegree (2,2), discriminant squarefree of degree ≥ 3), Jacobian of conductor 32, 56 or 80 and rank 0;
  the rational points found equal the torsion order (4), so the list is complete; all are degenerate (some
  `e^{i(m1A+m2B)} ∈ {±1, ±i}`);
- genus 0, linear in one variable `u` (e.g. `t1 t2² + 3t1 ± 2t2`): *stage 2*: `tan(A/4) ∈ ℚ` makes `1 + u²` a
  rational square, a genus-1 curve `y² = t⁴ + 10t² + 9`, `9t⁴ + 10t² + 1` or `9t⁴ − 14t² + 9` (conductor 48, rank 0,
  torsion 4, 4, 8; points found = torsion order; all degenerate);
- genus 0 of bidegree (1,1) (`t1t2 = 3`, `3t1t2 = 1`, `t2 = −3t1`, `t1 = −3t2`): *stage 3*: `1 + t1²` and `1 + t2²` both
  squares, the same two quartics, rank 0, all points degenerate.
So no pattern has a solution. ∎ Independent check without factorisation or ranks (part (4)): on the 32 curves, all
rational points with `t1` of height ≤ 40: 66,852 points, 23,632 not degenerate, none with `1 + t1²` and `1 + t2²` both
squares. For the unit patterns the statement is S2's rules L and F (proved there by Fermat-type descents).

*Application to `k = (1,1,1)`* (`curves111.py` part (2), all `177·24·8 = 33,984` cases, each planar triple written
in a lattice basis in which the three vectors have coordinates in `{−1,0,1}`): every case whose support contains a
dependent triple is excluded by one of its triples: 192 cases by Theorem N3-P, 19,200 by a planar triple,
14,592 without a dependent triple. The planar relations are "three full lines through the centre" of
multiplicative rank 2; Theorem N3-Q does not use the fourth line.

**4.5 The six open orbits for `e = p1p2p3`** (`nonplanar111.py`, all 1152 cases of the six representatives):
`Res_{t3}(P1, P2) ≠ 0` always (the zero set is a curve); after removing torsion factors and `t_i² + 1` there is
exactly one further irreducible factor over ℚ (irreducibility over ℚ̄ not tested):

| support | `n` | bidegree in `(t1, t2)` : Baker bound (interior points) |
|---|---|---|
| `(0,1,−1), (1,−1,−1), (1,−1,1), (1,1,1)` EVVV | (−2,1,−2,1) | (3,2): 2; (4,2): 3; (4,4): 9 — resultant is a square |
| `(0,1,−1), (1,−1,−1), (1,−1,0), (1,1,−1)` EEVV | (−2,1,−2,1) | (6,6): 25; (6,8): 21 or 31 |
| `(0,1,−1), (1,−1,−1), (1,−1,0), (1,1,1)` EEVV | (−2,3,−4,1) | (8,6): 29, 35; (8,8): 35, 45 |
| `(0,1,−1), (1,−1,0), (1,−1,1), (1,1,1)` EEVV | (−2,2,−3,1) | (6,6): 25; (6,8): 21 or 31 |
| `(0,1,−1), (1,−1,−1), (1,−1,0), (1,0,1)` EEEV | (−1,2,−3,1) | (7,7): 35; (7,8): 37, 40; (8,8): 40 |
| `(0,1,−1), (1,−1,0), (1,−1,1), (1,0,1)` EEEV | (−1,1,−2,1) | (5,5): 15; (5,6): 13, 18; (6,6): 16 |

The Baker numbers are upper bounds for the geometric genus of the plane projection, not genera. Exact genus only
for the first orbit: in 48 cases the projection is `y² =` a squarefree sextic (genus 2), in 48 cases a squarefree
octic (genus 3); the 96 cases with bidegree (4,4) were not computed. No translate of a subtorus other than torsion
ones was met.

*First orbit, attempt by elliptic quotients (fails; `o1_quotients.py`).* In the 96 cases with bidegree `(d, 2)` the
curve says that `cot θ_2` and `cot θ_3` are rational functions of `t1` (e.g. `cot θ_3 = (t1³ − 3t1)/(t1² + 1)`): the
quotient by "`tan θ_j` instead of `tan(θ_j/2)`" has genus 0, and the conditions are that `D_j(t1)` (a sextic or octic,
even in `t1`) and `t1² + 1` are squares. With `u = t1²` the 18 genus-1 quotients `y² = D`, `uD`, `(u+1)D`, `D/(u+1)`,
`uD/(u+1)` of degree 3 or 4 have conductors 88, 92, 184, 352, 664, 1840, 2656, 13280 and **rank 1 or 2, none 0**.
So the first orbit is not closed by a rank-0 quotient of this kind.
**Not done:** genus of the other five orbits and of the (4,4) cases; rational points on the genus-2 and genus-3
curves (the Jacobians have rank ≥ genus on the quotients found, so plain Chabauty is not available; elliptic
Chabauty or further covers from `tan(θ_j/4) ∈ ℚ` would be the next step).

**4.6 Finiteness: what known theorems give.**
- *Per (support, roles, signs), exponents fixed.* "Finiteness" means: finitely many triples `(π1, π2, π3)` of Gaussian
  primes (or pairwise coprime Gaussian integers) up to units and conjugation. By Faltings it holds whenever every
  component of the curve that is not a torsion coset has geometric genus ≥ 2 (a cover of a curve of genus ≥ 2
  suffices). Established here: the 96 cases of §4.5 whose projection has genus 2 or 3 (finitely many
  `(t1, t_j)`, hence finitely many solutions), and trivially (no solution at all) the cases of Theorems N3-P and N3-Q. For the other cases the hypothesis is expected but was **not verified**. Faltings is ineffective
  and says nothing uniform in the exponents (infinitely many `n`).
- *Fixed primes, all exponents.* Laurent's theorem (Mordell–Lang for `𝔾_m⁴`) applied to `W` and the group generated
  by `z1, z2, z3`: finitely many solutions outside torus cosets contained in `W` (equivalently the S-unit theorem
  for the six-term relations). Not uniform in the primes; this is the fixed-`S` statement, not what is wanted.
- *Rank ≤ 2 (two "blocks"), uniform.* Habegger's bounded height theorem for tori (the Bounded Height Conjecture of
  Bombieri–Masser–Zannier; statement as recalled in arXiv:1703.03891, introduction): the height is bounded on
  `W^{oa} ∩` (union of subgroups of codimension ≥ dim W = 2). With Northcott over `ℚ(i)` this gives finiteness of
  solutions of multiplicative rank ≤ 2 outside the anomalous locus of `W` (not computed here). It does **not** reach
  three primes: rank 3 means subgroups of codimension 1, where the intersections with a surface are curves.
- *All three-prime solutions at once.* No theorem. It would follow from Bombieri–Lang for `W` if `W` is of general
  type (I believe the literature says so; not checked) — conjectural.

## 5. Search (Task 4) — `search3.py`, output `search3_3000_900_250_1000.txt`

For a centre root built from blocks the script forms all deviations (13 for (1,1,1), 22 for (2,1,1)) exactly and
looks for `x + y = z` or `x + y = 2z` among signed deviations (three full lines through the centre: necessary for
eight or nine squares), then tests the fourth line. All supports and signs are covered at once.
- (1,1,1), primes `≤ 3000`: 1,543,465 triples, 0 three-full-line configurations (so no 7 of this kind, no 8, no 9).
- (2,1,1) (squared prime in each position), primes `≤ 900`: 194,472 triples, 0.
- pairwise coprime primitive Gaussian integers of norm `≤ 1000` (158 of them): 417,008 triples, 0.
- Controls (two full lines plus halves, `isqrt`): two primes, 15,862 roots `p^k q^l ≤ 2·10⁶`: seven squares exactly
  for the 12 roots `425·5^i·17^j`, never eight; (2,1,1), primes `≤ 110`, 858 roots: seven squares exactly for the 11
  roots `425 r`; (1,1,1), primes `≤ 250`, 2024 roots: at most six squares. All as `seven.c` predicts below `10⁹`.
Near-misses: none beyond Bremner's multiples. Beyond `10⁹` only three-full-line configurations were looked for
(not "two lines plus two halves").

## 6. What a new idea must do (Task 5)

- *Where the two-prime proof stops.* (i) Counting: at each prime the valuations give two congruences; in two primes
  they constrain one unit (overdetermined → `p^{2g} | 2^n ± 1`, and sizes `p^{2g} < q^h`); in three primes they
  constrain two units (determined, no condition on `p_i`). (ii) Sizes: Lemma X3 gives `P_i ≤ 2 P_j P_l`, a triangle
  inequality that is satisfied by balanced prime powers; no prime power is forced to dominate, except in the
  one-sided configurations of Lemma X3. (iii) Geometry: two primes is a finite set per support, three primes a curve.
- *What survives.* Step U and the support classification; exactness (Lemma X3) and precision (Lemma H3); the first
  step in the collinear case; and the curve arguments (Theorems N3-P and N3-Q; the all-vertex case of N3-P for three primes is §1 of the uwe-schwarz archive's `three-block-squarefree.md`, same curve), which do not use valuations.
- *What a new idea has to supply.* Either a uniform handle on the rational points of the curves `C_n` on `W` for
  the infinitely many `n` that Step U allows (for instance a common quotient of small genus, as `(tan φ, tan ψ)`
  is for Theorem N3-P), or an arithmetic input coupling the three places (a reciprocity-type relation between the
  residue classes of `(z_j, z_l)` mod `π_i^{2g_i}`).
- *Squarefree case.* Reduced to six orbits (§4.5); in all of them every three vectors are independent, so the
  seven-square theory (one relation, two blocks) no longer applies and both relations must be used together. MathPages kmath417's outline (at most four representations) does
  not cover `pqr` (13 representations), and this note does not prove the squarefree statement either. The uwe-schwarz
  archive (`three-block-squarefree.md`, 20 August 2026) and MagicNumbers claim it; not checked here.

## 7. Not done

Review by a person (review by a second AI agent: z36, run 15); Lean; genus and components over ℚ̄ of the open curves;
mixed volumes; exponents beyond (1,1,1) for the curve analysis (only Theorem N3-P applies there); a full prior-art
comparison with the uwe-schwarz archive (`three-block-squarefree.md`, `hourglass-sunit.md`; review z35); arXiv
2609.09351 and Weisenberg 2023 not read; no claim of novelty for Theorems N3-P and N3-Q; dependent triples
with relations other than `(1,1,1)`, `(2,1,1)` (they occur from `k_i = 2` on: 868 of 2717 supports for `(2,2,2)` have a
dependent triple, 221 are excluded); exponent `k_i = 4` in the classification.
