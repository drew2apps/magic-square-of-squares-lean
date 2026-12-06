Written by an AI model, not read by a person.

# The hourglass with two lines fixed up to an angle: the curve D_P, its trivial points, and a Mordell-Weil sieve

Tier D: sub-agent `dp`, 28 November 2026; reviewed in run 15 by a separate hostile AI agent (z39, `reviews/review_z39.md`:
the identities, the trivial points, genus 5 and the splitting hold; Proposition S is a correct conditional reduction; the
sieve's height bounds are conditional, not theorems; its texts applied below). A dead end for the two-prime problem. Status words: **proved** = written out below, the
computational steps are the exact scripts named; **computed (PARI)** = depends on PARI's `ellrank`, `ellsaturation`,
`ellheight`; **tested** = experiment, with its count. No priority is claimed (prior-art search: section 7).

## 0. Summary

Seven-square configuration (magic hourglass): `e²`, `e² ± a`, `e² ± b`, `e² ± c` squares with `c = a + b`, `abc ≠ 0`.
A line `x` is `Im(G_x²)` for a Gaussian integer `G_x` of norm `e²`. The brief proposed: write `G_a = PQ`,
`G_b = P·conj(Q)`, fix `P`, get a genus-5 curve `D_P`, and show `D_P(ℚ) = ∅` from a prescribed 2-descent class on one
of five elliptic quotients.

1. **The identities of Claims 1–2 are correct** (proved; `a_identities.py`, symbolic). Every pair of full lines is
   `(PQ, P conj Q)` with `P, Q ∈ ℚ(i)` (proved, section 1). `D_P` has genus 5 (proved, section 2).
2. **Error in the brief: `D_P(ℚ)` is never empty** (proved, section 3). The degenerate configurations `a = 0`
   (`Q = unit·conj(P)`) and `b = 0` (`Q = unit·P`) are 32 rational points of `D_P`, for every `P` with
   `P₁P₂(P₁² − P₂²) ≠ 0`; 16 more (`c = 0`, `ξ = 1`) when `2N(P)` is a square, in particular on every companion
   curve of a `P = π^{2k}`. So the prescribed classes are always classes of rational points, `D_P` is everywhere
   locally soluble for every `P` (not only for squares), and no verdict "empty" is possible: **0 empty, 126 of 126
   undecided** for `p ≤ 200`, `k ≤ 3`, both variants.
3. **Only three elliptic curves, with multiplicities** (proved, section 2): `E2 ≅ E1`, `E5 ≅ E4` over `ℚ`, and
   `Jac(D_P) ~ E1² × E3 × E4²` (the point counts agree in 327 tested `(P, ℓ)` cases).
4. **All ranks are positive** (computed (PARI), section 4): the trivial points generate rank 2 on `E1`, 1 on `E3`,
   2 on `E4` (3 when `d = 1` or `d = 2`), in all 246 curves `D_P` examined (126 prime-power type, 120 random `P`).
   Hence rank `Jac(D_P)(ℚ) ≥ 9 > 5`: Chabauty does not apply to `D_P` or to any quotient, and
   Demjanenko–Manin does not apply to `E1²` or `E4²` (it needs rank < 2). This is a structural negative result
   for the "fix `P`" route.
5. **What the fibre does give: a Mordell–Weil sieve** (section 5; proved reduction + computed (PARI)). For one
   elliptic quotient `E` of certified rank, every rational point of `D_P` maps to `M ≡ M_triv mod L·E(ℚ)` for a
   trivial point `M_triv`, with `L` a product of primes ≤ 47 (median 30 digits); so a non-trivial point has canonical height at least about
   `L²·ĥ_min`. Clean in 95 of 114 cases; bounds `log N(Q) > 1.6·10¹⁷ … 7.4·10⁷⁰` that are not theorems: they assume that PARI's points generate
   `E(ℚ)` (saturated at primes ≤ 100 only), take the rank from PARI's `ellrank`, and use Silverman's `μ(E)` with
   coefficients quoted from memory (sections 5.3–5.4).
6. Controls with real squares (section 3.3): 390 partial configurations (two full lines plus one more square,
   Bremner's square among them) give non-trivial rational points of the genus-1 partial covers, in the prescribed
   class, on 70 distinct curves.
7. Exact search (section 4.3): no non-trivial rational point of `D_P` with `e = N(w) ≤ 9·10⁶` in any of the 246 fibres.

## 1. The parametrisation (Claim 1)

Proved identities (`a_identities.py` part 1, sympy, all `ok`): with `P = P₁ + iP₂`, `Q = Q₁ + iQ₂`, `G_a = PQ`,
`G_b = P·conj(Q)`, `a = Im(G_a²)`, `b = Im(G_b²)`:

    N(G_a) = N(G_b) = N(P)N(Q),     a + b = 2 Im(P²) Re(Q²) = 4P₁P₂(Q₁² − Q₂²),     a − b = 2 Re(P²) Im(Q²),
    N(P)N(Q) + (a+b) = A Q₁² + B Q₂²,   N(P)N(Q) − (a+b) = B Q₁² + A Q₂²,   A = N(P) + 4P₁P₂,  B = N(P) − 4P₁P₂.

**Every pair of lines has this form** (proved). Let `G_a, G_b` be Gaussian integers of norm `e²`, `G_aG_b ≠ −e²`. Then
`u = G_aG_b/e²` has norm 1, and with `P = 1 + u` one has `P/conj(P) = u` (Hilbert 90: `(1+u)/(1+ū) = u` because
`uū = 1`). Put `Q = G_a/P`. Then `PQ = G_a` and `P·conj(Q) = P·conj(G_a)/conj(P) = u·conj(G_a) = G_b` (because
`G_a conj(G_a) = e²`). So `P, Q ∈ ℚ(i)` exist with exact equalities; scaling `P` by a rational number and `Q` by its
inverse changes nothing, so `P` can be taken primitive in `ℤ[i]`. (`G_aG_b = −e²` means `G_b = −conj(G_a)`, `b = −a`,
`c = 0`: take `P = i`.) Tested exactly on 2919 random pairs (0 failures; 81 further pairs had `G_aG_b = −e²`).
In words: **fixing `P` is fixing `G_b/conj(G_a) = P/conj(P)`, the sum of the two angles.**

**Useful normal form.** `N(P)N(Q)` is a square iff `PQ` is a rational multiple of a square `w²` (same argument), i.e.
`Q ∼ conj(P)·w²`, `G_a ∼ w²`, `G_b ∼ P²·conj(w)²`. This is the parametrisation of the conic `d(ξ + 1) = □` and is what
`b_search.py` enumerates.

**Companion (c = a − b).** With `u = Q₁ + Q₂`, `v = Q₁ − Q₂`: `2(e² ± (a−b)) = A'u² + B'v²` resp. `B'u² + A'v²`,
`A' = N(P) + 2Re(P²)`, `B' = N(P) − 2Re(P²)`, `2N(Q) = u² + v²` (proved, same script). Moreover
`A((1+i)P) = 2A'(P)`, `B((1+i)P) = 2B'(P)`: **the companion `D'_P` is `D_{(1+i)P}`** (replace `Q` by `Q/(1+i)`; the
line `b` changes sign). So there is one family `D_P`, `P ∈ ℤ[i]` primitive, and the brief's `D'_{π^{2k}}` is the member
`P = (1+i)π^{2k}`, `d = 2`.

**Duality** (proved, same script): `2(e² ± (a+b)) = A'(Q)U² + B'(Q)V²` resp. `B'(Q)U² + A'(Q)V²`, `U, V = P₁ ± P₂`. So
fixing `Q` instead of `P` gives the companion-type curve of `Q`, as the brief expected. (Reason: `(G_a, conj G_b) =
(QP, Q·conj P)` and conjugating `G_b` changes the sign of `b`.)

**Conjugate choice.** `P → conj(P)` and `P → iP` exchange `A` and `B`: same curve `D_P`, same three elliptic curves.

## 2. The curve D_P (Claim 2)

`ξ = (Q₁/Q₂)²`, `d` = squarefree part of `N(P)`, and `f₁ = ξ`, `f₂ = d(ξ+1)`, `f₃ = Aξ + B`, `f₄ = Bξ + A` must be squares.

**Genus 5** (proved). Projective model: `w₁² = d(Q₁² + Q₂²)`, `w₂² = AQ₁² + BQ₂²`, `w₃² = BQ₁² + AQ₂²` in `ℙ⁴`, a
`(ℤ/2)³`-cover of the `(Q₁:Q₂)`-line branched at the 6 roots of the three forms (distinct iff
`AB(A−B)(A+B) ≠ 0`, i.e. `P₁P₂(P₁²−P₂²) ≠ 0` and `AB ≠ 0`; `A = 0` or `B = 0` is impossible for rational `P` since 3 is
not a square). Riemann–Hurwitz: `2g − 2 = 8·(−2) + 6·4 = 8`. Equivalently a `(ℤ/2)⁴`-cover of the `ξ`-line branched at
`0, ∞, −1, −B/A, −A/B` with inertia groups of order 2: `2g − 2 = 16·(−2) + 5·8 = 8`. The seven quotients of the
`(ℤ/2)³`-cover: 3 conics, the genus-1 curves `w² = g_ig_j` (2-isogenous to `E1`, `E2`, `E3`), and the genus-2 curve
`w² = d(t²+1)(At²+B)(Bt²+A)`, which maps to `E4` (`ξ = t²`) and `E5` (`y = tw`). As the brief said.

**The elliptic quotients, integer roots, and the prescribed classes** (proved; `a_identities.py` part 3):

| quotient | subset | Weierstrass form | `X` | class of a point of `D_P` |
|---|---|---|---|---|
| `E1` | `f₁f₂f₃` | `Y² = X(X + dA)(X + dB)` | `dA·ξ` | `(X, X+dA, X+dB) ≡ (dA, A, d)` |
| `E2` | `f₁f₂f₄` | the same equation | `dB·ξ` | `(X, X+dB, X+dA) ≡ (dB, B, d)` |
| `E3` | `f₁f₃f₄` | `Y² = X(X + A²)(X + B²)` | `AB·ξ` | `(X, X+B², X+A²) ≡ (AB, B, A)` |
| `E4` | `f₂f₃f₄` | `Y² = (X + dAB)(X + dA²)(X + dB²)` | `dAB·ξ` | `(X+dAB, X+dB², X+dA²) ≡ (AB, dB, dA)` |
| `E5` | `f₁f₂f₃f₄` | the same equation as `E4` | `dAB/ξ` | the same class `(AB, dB, dA)` |

(classes modulo squares; for `d = 1` the first row is the brief's `(A, A, 1)`). **Correction to the brief:** the five
curves are three: `E2 = E1` and `E5 = E4` as Weierstrass equations (the symmetry `ξ → 1/ξ`, i.e. `Q → i·conj(Q)`,
exchanges them). `E1` is Euler's concordant-forms curve for `(dA, dB)`, `E3` the one for `(A², B²)` (torsion
`⊇ ℤ/2 × ℤ/4`, the point `X = AB`), `E4` after a shift the one for `(dB(B−A), dA(A−B))`. So
`Jac(D_P) ~ E1² × E3 × E4²` (the Jacobian of a `(ℤ/2)³`-cover of the line
is isogenous to the product of the Jacobians of its seven quotients by subgroups of order 4: Kani–Rosen, Math.
Ann. 284 (1989); citation from memory, not opened). Check by point counts: `#D_P(𝔽_ℓ) = ℓ + 1 − 2a_ℓ(E1) − a_ℓ(E3) − 2a_ℓ(E4)` in all 327 tested
cases (8 values of `P`, good `ℓ < 200`; `a_identities.py` part 6, pure Python).

## 3. The trivial points (the error in the brief)

**Proposition T (proved).** For every `P` with `P₁P₂ ≠ 0`, `ξ = (P₁/P₂)²` and `ξ = (P₂/P₁)²` satisfy all four conditions:

    d(ξ+1) = d·N(P)/P₂²,    A P₁² + B P₂² = (Re P² + Im P²)²,    B P₁² + A P₂² = (Re P² − Im P²)².

They are `Q = conj(P)` (`G_a = N(P)`, `a = 0`, `c = b`) and `Q = i·conj(P)` (equivalently `Q ∼ P`, `b = 0`, `c = a`). Over
each of these `ξ` all 16 points of `D_P` are rational: **32 rational points** if `P₁² ≠ P₂²`. If `2d` is a square
(`d = 2`), `ξ = 1` (`c = 0`) gives 16 more. (`a_identities.py` parts 2 and 5: identities symbolic; 892 `(P, ξ)` cases
over 413 Gaussian `P` checked exactly, including that the images on `E1,…,E5` are rational points in the prescribed
classes.)

Consequences (all proved, given Proposition T):
- `D_P(ℚ) ≠ ∅` for every `P`; "the class is not in the image of `E_j(ℚ)`" never happens; the prescribed class is always
  in the 2-Selmer group and is never killed by the Cassels–Tate pairing. The engine confirms this in all
  `3 × 246` curve cases (`b_table.txt`, `c_generic.txt`: column `in` = Y, `kill` = N everywhere): a control of the
  engine, not a result.
- Claim 3's local solubility holds for all `P`, not only squares; in particular `2d` is a square modulo every odd
  prime dividing `A` or `B` exactly once, for every `P` (read `A P₁² + B P₂² = □` modulo the prime).
- A statement "no hourglass with lines `(PQ, P conj Q)`" has to be "`D_P(ℚ)` consists of the trivial points".

Points over `ξ ∈ {0, ∞}` (`Q` real or imaginary) are rational only if `d = 1` and `A`, `B` are both squares; this
happens for none of the 246 `P` used here (`c_generic.txt`, first line). The other branch points are never rational
points of `D_P` (`ξ = −1` is not a square; `Aξ + B = 0` would give `e² + c = 0` and `2e²` a square).

**3.3 Controls with real squares** (`a_controls.py`, 4 s). All centres `e ≤ 12000` were searched for two full lines
`a, b` and one more square `e² ± (a ± b)`: 390 configurations `(e, a, b, sign, sign)` including Bremner's
(`e = 425`, `a = 97104`, `b = 138600`, `373² = e² + a − b`), multiples and mirror images, on 70 distinct curves `E1`.
Each gives a non-trivial rational point of the partial cover `{f₁, f₂, f₃}` or `{f₁, f₂, f₄}` (genus 1), its image
on `Y² = X(X+dA)(X+dB)` is a rational point in the prescribed class, and the engine reports the class in `Sel²` and
not killed: 0 failures. None has both `e² ± c` square (no hourglass with `e ≤ 12000`, as known).

## 4. Ranks: why no Jacobian argument decides D_P(ℚ)

**4.1 Table** (`b_table.py` → `b_table.txt`, 2 min 44 s): `P = π^{2k}` (D) and `(1+i)π^{2k}` (D'), the 21 primes
`p ≡ 1 (4)`, `p ≤ 200`, `k = 1, 2, 3`: 126 curves `D_P`. Per elliptic factor: Selmer dimension and Cassels–Tate rank
(engine), rank of the group generated by the trivial points (and `ξ = 3` on `E4` when `d = 1`) from the height
pairing, `ellrank` bounds, torsion, root number (computed (PARI)).
- Known points: rank 2 on `E1`, 1 on `E3`, 3 on `E4`, in all 126 cases.
- Ranks where the bounds (PARI and engine together) agree (119, 100, 118 of 126): `E1`: 2 (39), 3 (64), 4 (14), 5 (2); `E3`: 1 (31), 2 (62),
  3 (7); `E4`: 3 (49), 4 (59), 5 (7), 6 (3). In every determined case the parity agrees with the root number, and
  the engine's bound `dim Sel² − 2 − rank(CT)` is compatible with PARI's.
- Lower bound for rank `Jac(D_P)(ℚ) = 2r₁ + r₃ + 2r₄`: between 11 and 21. Verdicts: **empty 0; undecided 126.**

**4.2 General `P`** (`c_generic.py` → `c_generic.txt`, 38 s): 120 random primitive `P` (`|P_i| ≤ 60`, fixed seed).
Known points: rank 2, 1, 2 on `E1, E3, E4` (3 on `E4` in the one case with `d ≤ 2`); ranks where determined: `E1`
2–4, `E3` 1–3, `E4` 2–5; lower bound for rank `Jac` between 9 and 18. The explicit points reported by the research
session are confirmed exactly for all 246 `P`: `X = ±dN(P)` on `E1`, `X = −N(P)²` on `E3`, and for `d = 1` the identity
`(A, A, 1) = class((−A,0)) · class(G_N) · class(G_{−N})` (64 cases).

**4.3 What this rules out (follows from the ranks computed (PARI) in 4.1–4.2, for the listed `P`; the general statement is a conjecture).**
- Chabauty–Coleman needs rank < genus for `D_P` or for a quotient curve. Every quotient's Jacobian is a product
  of copies of `E1, E3, E4`; with ranks ≥ 2, 1, 2 no quotient qualifies (a genus-1 quotient needs rank 0, a
  genus-2 quotient rank ≤ 1).
- Demjanenko–Manin on `E1²` or `E4²` needs rank `E1 ≤ 1` or rank `E4 ≤ 1`.
- Conjecture (exact on the data: 246 of 246 curves `D_P`): for every primitive `P` with `P₁P₂(P₁²−P₂²) ≠ 0` the
  trivial points generate subgroups of rank 2, 1, 2 of `E1(ℚ)`, `E3(ℚ)`, `E4(ℚ)` (over `ℚ(τ)`, `τ = P₁/P₂`: the three
  curves have generic rank at least 2, 1, 2; the independence of the sections is "computed" at 246
  specialisations, not proved). The ranks of the fibres exceed these bounds in about two thirds of the cases
  (root number), so there is no uniform rank pattern to exploit.
- The brief's Claim 3 point `ξ = 3` (`d = 1`) is one more independent point on `E4`; it makes things worse for a
  rank argument, not better.

**4.4 Exact search** (`b_search.py` → `b_search.txt`, about 17 min on a shared machine): all `w = m + in`, `0 ≤ m ≤ 3000`, `1 ≤ n ≤ 3000`,
`Q = conj(P)w²`, in each of the 246 fibres (exact integer tests after a sieve that only discards non-squares).
Found: 973 trivial points (the controls `w = i`, `w = 1+i` in every fibre, and `w ∼ P`, `(1+i)P` when in range);
**non-trivial points: 0**. Covers every primitive configuration in these fibres with `e = N(w) ≤ 9·10⁶`.

## 5. The Mordell–Weil sieve (task B')

**5.1 Setting.** `E` one of `E1, E3, E4`, `φ: D_P → E` the map of section 2 (`ξ = X/const`), `T = E(ℚ)_tors`,
`G_1..G_r` points with `r = rank E(ℚ)`, `Λ = ⟨G_i⟩`, `M₀ = φ(`trivial point over `ξ = (P₁/P₂)²)`.

**5.2 Proposition S (proved, given the computed inputs (i)–(iii)).** Assume
(i) `rank E(ℚ) = r` (PARI `ellrank`, bounds equal);
(ii) the index `m` of `Λ + T` in `E(ℚ)` is prime to all primes ≤ 47 (PARI `ellsaturation` to 100);
(iii) the sieve of `b_mwsieve.py` ends "clean" with modulus `L` (even, divisible by the exponent of `T`): every class
`(b mod L, s)`, `s ∈ 2T`, for which `M₀ + s + Σ 2b_iG_i` passes the local test at all sieve primes satisfies
`b ≡ b⁰ (mod L/2)`, `s = s⁰` for a trivial point `M_triv = M₀ + s⁰ + Σ 2b⁰_iG_i`.
Then for every rational point `x` of `D_P` with `ξ(x) ∉ {0, ∞}` there is a trivial point with
`φ(x) − M_triv ∈ L·E(ℚ)`; and if `x` is not trivial, `φ(x) − M_triv = L·Z` with `Z` of infinite order, so

    √ĥ(φ(x)) ≥ L·√ĥ_min − √ĥ_max,     ĥ_min = min ĥ on non-torsion points of E(ℚ),  ĥ_max = max ĥ(M_triv).

*Proof.* (a) `M = φ(x)` has the prescribed 2-descent class, which is the class of `M₀`; the descent map
`E(ℚ)/2E(ℚ) → (ℚ*/ℚ*²)³` is injective (full 2-torsion), so `M = M₀ + 2R`, `R ∈ E(ℚ)`. (b) Sieve primes `ℓ` have good
reduction, do not divide `6dAB(A−B)(A+B)` or a denominator of `M₀`, `2G_i`, `2T`, have `#E(𝔽_ℓ)` 47-smooth, and the
orders of `2G_i mod ℓ` divide `L`. Let `e*` be the least common multiple of `L` and the exponents of `E(𝔽_ℓ)` over the
finitely many sieve primes; `e*` is 47-smooth, so prime to `m`; choose `m'` with `mm' ≡ 1 (mod e*)`. `mR = λ + t`
(`λ ∈ Λ`, `t ∈ T`); put `R' = m'(λ + t) ∈ Λ + T`. Then `R − R' = (1 − mm')R ∈ e*·E(ℚ)`: it reduces to `O` at every sieve
prime and lies in `L·E(ℚ)`. So `M' = M₀ + 2R' = M₀ + s + Σ 2b_iG_i` (`s = 2m't`) reduces to `M mod ℓ` at every sieve
prime. (c) Local test at `ℓ`: if `M mod ℓ ≠ O` then `X(M)` is `ℓ`-integral and `ξ(x) ≡ X(M mod ℓ)/const`; each `f_j(ξ(x))`
is a rational square, so whenever it is a unit at `ℓ` it is a square mod `ℓ`. The script rejects a class only when
some `f_j` is a non-zero non-residue; so the class of `M'` passes at every sieve prime (it depends only on
`b mod L` because the orders of `2G_i mod ℓ` divide `L`). (d) By (iii), `M' − M_triv = Σ 2(b_i − b⁰_i)G_i ∈ L·Λ`. Hence
`M − M_triv = 2(R − R') + (M' − M_triv) ∈ L·E(ℚ)`. (e) If `M − M_triv = L·Z` with `Z` torsion, `L·Z = O` and
`φ(x) = M_triv`, so `ξ(x)` is a trivial value and `x` is trivial. Otherwise `ĥ(M − M_triv) = L²ĥ(Z) ≥ L²ĥ_min`, and `√ĥ` is
a seminorm. ∎

Remarks. The classes `b ≡ b⁰ + L/2` do survive in some cases (the companion curves, where a trivial point is the
4-torsion point `X = AB` and `M_triv + L·G_i` reduces to `M_triv` plus a 2-torsion point); the statement modulo `L/2`
accounts for them. Soundness controls: the trivial classes survive in every run; and with the one condition not
implied by the class switched off, no class at all is removed (`b_mwsieve_control.txt`: 8 curves, 1 441 440 or
12 700 800 classes each, all survive).

**5.3 From `ĥ` to `N(Q)`.** PARI's `ellheight` is normalised so that `ĥ(M) ∼ h(X(M))` (logarithmic Weil height of the
`x`-coordinate; checked numerically, e.g. `ĥ = 86.6` against `h(X) = 87.8` for a 7-fold point). Silverman (Math. Comp.
55 (1990), Theorem 1.1), for an integral Weierstrass equation and the height `ĥ_S = ĥ/2`:
`ĥ_S(M) − ½h(X(M)) < μ(E) + 1.07`, `μ(E) = h(Δ)/12 + h_∞(j)/12 + h_∞(b₂/12)/2 + (log 2)/2` (for `b₂ ≠ 0`). **The shape of
the theorem and the constant 1.07 were confirmed from the paper through a page reader in this session; the
coefficients inside `μ(E)` are quoted from memory and were not legible there.** With `ξ = X/const` and
`ξ = (Q₁/Q₂)²`, `Q` primitive: `log N(Q) ≥ h(ξ) ≥ ĥ(M) − c(P)`, `c(P) = 2μ(E) + 2.14 + log|const|` (at most 132 in
the table; negligible against `ĥ ≥ 10¹⁷`). For a primitive configuration `e² ≥ N(Q)/N(P)`.
The canonical-height statement of Proposition S does not use this subsection.

**5.4 Results** (`b_mwsieve.py` → `b_mwsieve.txt`, about 11 min; PARI's random state is reset for every case). 114
cases: `P = π^{2k}` and `(1+i)π^{2k}` for the 21 primes `p ≤ 200`, `k = 1, 2` (84), and 30 random `P`. The quotient of
smallest certified rank is used (`E3` in 60 cases, `E1` in 42, `E4` in 4; rank 1 in 31, rank 2 in 41, rank 3 in 34).

| | cases | clean | not clean | skipped |
|---|---|---|---|---|
| D (`π^{2k}`) | 42 | 31 | 9 | 2 |
| D' (`(1+i)π^{2k}`) | 42 | 34 | 2 | 6 |
| random `P` | 30 | 30 | 0 | 0 |
| total | 114 | 95 | 11 | 8 |

- Clean: `L` has between 8.3 and 34.9 digits (median 29.7); it is built from the primes ≤ 47. In every clean case
  the surviving classes are the trivial points, or these and their shifts by `L/2` (see the remark in 5.2).
- Not clean (11): all on `E1` with rank 3; many classes survive modulo 120 and no lifting step fits under the cap
  of 20000 candidates. Skipped (8): no quotient for which `ellrank` has equal bounds and returns that many points.
- No non-trivial rational point of `D_P` among the points `M₀ + s + Σ 2b_iG_i`, `|b_i| ≤ 4` (exact test).
- Example `P = (2+i)² = 3 + 4i`: quotient `E3` (rank 1, torsion of order 8), 2174 sieve primes, `L` with 32.4 digits,
  4 surviving classes = the 4 trivial points; `ĥ(M) ≥ 2.5·10⁶⁵` if PARI's generator generates
  `E3(ℚ)` modulo torsion (saturated at primes ≤ 100 only); not a theorem. (The research session's run on `E1` with
  `L = 5040` is consistent with this; `E1` was not used here because `E3` has smaller rank.)

Each clean row reads: *computed (PARI), under (i)–(ii) and, for the numerical value, the assumption that the
listed points generate `E(ℚ)` modulo torsion (so that `ĥ_min = λ₁`; saturation is certified by PARI at primes ≤ 100
only; `λ₁` is the minimum over `|b_i| ≤ 12`), and, for `N(Q)`, Silverman's bound of §5.3 with `μ(E)` as quoted from memory: every hourglass whose two lines are `(PQ, P conj Q)` has `log N(Q) >` the last number of the row*, whatever the
number of prime factors of `Q`. Over the 95 clean cases this number lies between `1.6·10¹⁷` and `7.4·10⁷⁰` (median
`1.8·10⁶⁰`; above `10⁴⁰` in 72 cases); `c(P) ≤ 132`.

What the sieve does not give: finiteness, or emptiness. It cannot: the trivial points are there, and a point
congruent to a trivial one modulo `L·E(ℚ)` is not excluded for any `L`.

## 6. Elliptic-curve Chabauty for `P = (2+i)²` (task C', assessment only; nothing was run)

`A = 73`, `B = −23`, `−AB = 1679 = 23·73`, `K = ℚ(√1679)` is real quadratic with class group `ℤ/4` and fundamental unit
`41√1679 − 1680` (computed (PARI) `bnfinit`, certified flag). The two quartics split over `K` as in the research
session's message, and a rational point of `D_P` gives a `K`-point with rational `r` on one of finitely many genus-1
curves `δw² = (A(r²−1) + 2θr)(B(r²−1) ± 2θr)`, `δ` in a finite subgroup of `K*/K*²` supported on the primes above
`2·23·73·(A−B)(A+B)` and on the class group and units (the 2-torsion of the class group is not trivial, so `δ` is
not just a product of units and bad primes). Needed, per `δ`: (1) a `K`-point (to have an elliptic curve; these
curves are not defined over `ℚ`, so the rank over `K` is not a sum of two ranks over `ℚ`); (2) the rank of
`E_δ(K)`, which must be ≤ 1 = `[K:ℚ] − 1`; (3) generators of a subgroup of finite index, saturated at the
Chabauty prime; (4) the formal-group computation. PARI 2.17 has `ellrank`, `ell2cover`, `ellsaturation` over `ℚ`
only; over `K` it offers `ellinit`, `ellap`, `elltors`, heights, `bnfsunit`, so step (2) would have to be a
hand-written 2-isogeny or full 2-descent over `K` (the curves have one obvious `K`-rational 2-isogeny), step (3) a
hand-written point search over `K`, step (4) hand-written. Each is feasible but none exists in this repository;
Magma has all of them. Risk: the trivial points of `D_P` (32 of them) give `K`-points on the `E_δ`, and section 4
suggests that ranks over `K` will not be small either (over `ℚ` every quotient has rank at least its
multiplicity + 0 or 1); if rank `E_δ(K) ≥ 2` for the `δ` of the trivial points, the method fails for that `P`. I
would test step (2) on the single `δ` of the trivial points before building anything else.

## 7. Prior art (searched in this session; read-only; nothing run)

Searched: web search for "magic hourglass" with Voronsbekher / Zenodo doi 10.5281/zenodo.21910218; "magic hourglass
of squares" with genus 5, concordant forms; Boyer multimagie / Brunori; Ono "Euler's concordant forms"; Silverman's
height-difference paper. Opened: github.com/uwe-schwarz/magic-squares-of-squares (front page only: the `research/`
tree is closed to the page reader; the front page lists `research/prime-support`, `independent-2026-audit`,
`coupled-p2qr-scan`, `prime-power-rigidity`); arXiv:2609.09351 abstract (Auel and Singer, "The algebraic geometry of
3-by-3 magic squares of squares", 8 Sept 2026: the surface of all nine squares as an intersection of six quadrics
in `ℙ⁸`, its Picard lattice, K3/Enriques/del Pezzo projections); the AMS page of Silverman's paper.
- Not found in anything opened: the reduction "fix the angle sum `P/conj(P)`, get a genus-5 intersection of three
  quadrics with Jacobian `E1² × E3 × E4²`", the trivial points, or a Mordell–Weil sieve for hourglasses. I did not
  read the body of arXiv:2609.09351; a paper on coordinate projections of that surface may well contain the
  seven-square surface and its genus-5 fibrations, so **that paper's body must be checked before anything here is
  called new.**
- Voronsbekher's Zenodo record and the uwe-schwarz files `hourglass-sunit.md` etc. were not re-opened here (the
  search engine did not return the record; the repository tree was not readable); see `PRIOR_ART_7.md` of round 10
  for what they contain (prime-power and `pq` centres by valuations and a rank-0 curve; no fixed-`P` fibration is
  reported there).
- Euler's concordant forms and Ono's paper (Acta Arith. 78 (1996)) concern `y² = x(x+M)(x+N)`; `E1`, `E3`, `E4` are of
  this type. Nothing specific to `(dA, dB)` with `A, B = N(P) ± 2Im(P²)` was found (search only; paper not opened).
- MathPages kmath417 and Boyer's pages were returned by the searches but not opened in this session.

## 8. Not done

- No proof that `D_P(ℚ)` is the set of trivial points for any `P`.
- Generators are saturated only at primes ≤ 100; `ĥ_min` is not certified (needs a certified lower bound for the
  canonical height or a point search with a proven height-difference bound).
- Silverman's `μ(E)` coefficients not re-read (section 5.3).
- The independence of the trivial sections over `ℚ(τ)` is not proved (heights at 246 specialisations only).
- Task (B) beyond `p ≤ 200`, `k ≤ 3`; elliptic-curve Chabauty (assessment only); `ellrank` was not pushed where its
  bounds differ; no root-number study; arXiv:2609.09351 not read beyond the abstract.
