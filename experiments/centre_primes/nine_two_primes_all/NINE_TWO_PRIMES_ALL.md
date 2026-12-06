# Nine squares, two primes, all exponents: the second ingredient

Written by an AI model, not read by a person. Tier C (written proof; reviewed by a separate AI agent, z34: holds). Derived by the research session on 28 November 2026.
Checked the same day by a hostile sub-agent (another instance of the same AI model; `nine_two_primes_check/CHECK_T2.md`):
every step re-derived, no error affecting a conclusion, eleven wording fixes, applied (revision 2). Reviewed in run 15
by a separate hostile AI agent (review z34, `reviews/review_z34.md`: holds; its statement and wording fixes R1 to R10 applied below,
revision 3); not read by a person. "Proved" means: written out below step by step; the only computations are the exact checks of
`lemma_h_check.py`. It builds on agent N9's `nine_two_primes/NINE_TWO_PRIMES.md` (set-up and support, §1.1 to §1.4 there; reviewed by z33: holds); everything else used from N9 (Proposition A, Lemma S, Proposition FS2) is re-proved here in the form needed, so that the dependence is on N9's §1 only.

## 0. Result

**Theorem T2 (all exponents).** For all `k, l ≥ 1` and all primes `p ≠ q`, `p ≡ q ≡ 1 (mod 4)`, there is no 3×3 magic
square of nine distinct squares with coprime entries and centre root `e = p^k q^l`.

With Lemma R1 (Lean: the centre root has at least two distinct primes `≡ 1 (mod 4)`) and the reduction of N9 §1.1
(every prime of the centre root is `≡ 1 (mod 4)`): **the centre root of a 3×3 magic square of nine distinct squares
with coprime entries has at least three distinct prime factors, all `≡ 1 (mod 4)`; hence for every 3×3 magic square of nine distinct squares, with or without a common factor, at least three distinct primes ≡ 1 (mod 4) divide the centre root.**

What this note adds to N9's: Lemma X (the two relations are *exact* identities `T = λ·π̄^{4k}`, `U = μ·σ^{4l}` with integers `λ, μ`; the same identity, with the same size bound, is in uwe-schwarz/magic-squares-of-squares, `research/prime-support/block-balance.md` §7, 20 Aug 2026) and Lemma H (the relation at `π` holds to precision `π^{4k−2g}`, not only `π^{2g}`, which gives `p^{2k−2g} ≤ 7q^h`; the true constant is 5). With N9's first step (`p^{2g} | 2^n ± 1`) this bounds the exponents by 13 in the one pattern
that was open and kills the mixed patterns outright. No factor table beyond `n ≤ 26` is used, and no enumeration.
Neither the theorem nor the exact-identity form of Lemma X is new: see §7.

Status: a written proof; reviewed by a separate AI agent (z34: holds; statement and wording fixes applied); not read by a person. It depends on (i) N9 §1.1 to §1.4 (parametrisation, Step U for the four
triples, the support), (ii) unique factorisation in `ℤ[i]`, (iii) the checks of `lemma_h_check.py`.

## 1. Set-up (from N9 §1; restated)

Deviations `a, b, c = a + b, d = a − b` (four distinct positive absolute values). `π | p`, `σ | q` Gaussian primes,
`z0 = (π/π̄)²`, `w0 = (σ/σ̄)²`. Each deviation is `x = s_x·Im(G_x²)`, `s_x = ±1`,
`G_x² = π^{2(k+α_x)} π̄^{2(k−α_x)} σ^{2(l+β_x)} σ̄^{2(l−β_x)} = e²·z0^{α_x} w0^{β_x}`, with a vector `v_x = (α_x, β_x)`,
`0 ≤ α_x ≤ k`, `|β_x| ≤ l`. `z0^a w0^b` is not a root of unity unless `a = b = 0`.

Support (N9 §1.4): the four vectors are `X1 = (k, l)`, `X2 = (k, −l)`, `S1 = (k, β)` with `|β| < l`, `S2 = (α, εl)` with
`0 ≤ α < k`, `ε = ±1` (for `α = 0` the vector `(0, −l)` is the same as `(0, l)` up to sign, so `ε = 1`). Put `g = k − α ≥ 1`,
`h = l − |β| ≥ 1`. As `p, q ≡ 1 (mod 4)`: `p, q ≥ 5`.

Relations: (R1) `c − a − b = 0`, (R2) `d − a + b = 0`, (R3) `c + d − 2a = 0`, (R4) `c − d − 2b = 0`.

Patterns, by the roles of `S1` and `S2`:
- **AA**: `{S1, S2} = {a, b}`.
- **BB**: `{S1, S2} = {c, d}` (so `{X1, X2} = {a, b}`).
- **mixed-π**: `S2 ∈ {a, b}`, `S1 ∈ {c, d}`. **mixed-σ**: `S1 ∈ {a, b}`, `S2 ∈ {c, d}` (the mirror: exchange `(π, k, α, g)` and `(σ, l, β, h)`).

## 2. Lemma X: exact relations

**Lemma X.** Let `Σ_x c_x·x = 0` be one of (R1) to (R4), over three deviations.

(i) If the three vectors have `α_x = k`, then `T := Σ_x c_x s_x σ^{2(l+β_x)} σ̄^{2(l−β_x)}` satisfies `T = λ·π̄^{4k}` with
`λ` a non-zero rational integer.

(ii) If the three vectors have `|β_x| = l`, then
`U := Σ_{β_x = −l} c_x s_x π^{2(k+α_x)} π̄^{2(k−α_x)} − Σ_{β_x = +l} c_x s_x π^{2(k−α_x)} π̄^{2(k+α_x)}` satisfies `U = μ·σ^{4l}` with
`μ` a non-zero rational integer.

*Proof.* (i) `2i·x = s_x(G_x² − Ḡ_x²)` and `G_x² = e² Z ζ_x` with `Z = z0^k`, `ζ_x = w0^{β_x}`. The relation reads
`Z·D = Z⁻¹·D̄` with `D = Σ c_x s_x ζ_x`, and `q^{2l}·D = T`. `D ≠ 0`: otherwise `w0` is a root of a non-zero integer
polynomial with three terms whose extreme coefficients are in `{±1, ±2}`; `σ̄²·W − σ²` is primitive in `ℤ[i][W]`, so by
Gauss's lemma `σ²` divides a non-zero integer of absolute value at most 2 (the argument of Lemma R1). So
`z0^{2k} = D̄/D = T̄/T`, that is `π^{4k}·T = π̄^{4k}·T̄`. As `π`, `π̄` are coprime, `π̄^{4k} | T`; write `T = λ π̄^{4k}`. Then
`λ = λ̄`, so `λ ∈ ℤ`. (ii) is the same at `σ`: the terms that are units at `σ` are `G_x²` for `β_x = −l` and `Ḡ_x²` for
`β_x = +l`; they sum to `e² w0^{−l}·Y` with `p^{2k}·Y = U`, the relation reads `w0^{−l}Y = w0^{l}Ȳ`, so `σ^{4l}Ū = σ̄^{4l}U`. ∎

Sizes: `|T| ≤ (Σ|c_x|)·q^{2l}` and `|U| ≤ (Σ|c_x|)·p^{2k}`. For a relation with unit coefficients ((R1), (R2)) this gives
`p^{2k} ≤ 3q^{2l}`, resp. `q^{2l} ≤ 3p^{2k}`; for (R3), (R4) the constant is 4.

## 3. Lemma H: the relation at π to precision π^{4k−2g}

**Lemma H.** Suppose
- a relation with coefficients `±1` on `X1, X2, S2` (so Lemma X(ii) applies: `U = μσ^{4l}`), and
- a relation on `X1, X2, S1` with coefficient `±1` on `S1`, coefficients in `{±1, ±2}` on `X1, X2`, at most one of them `±2` (as for R1 to R4) (so Lemma X(i) applies: `T = λπ̄^{4k}`).

Then: (a) the congruences (1), (2) below hold; when `|κ0| = 2` (pattern BB) they give `p^{2g} | 2^n ± 1` with `1 ≤ n ≤ 2l`;
(b) **`p^{2k−2g} ≤ 7·q^h`.**

*Proof.* `U` has three monomials: `±π^{4k}`, `±π̄^{4k}` and `±π^{2(k±α)} π̄^{2(k∓α)}`. Replacing `U = μσ^{4l}` by `Ū = μσ̄^{4l}` if necessary (equivalently: exchanging `π` and `π̄` while keeping `σ`, which replaces `ε, β` by `−ε, −β` and exchanges the names `X1, X2`; conjugating all the data would change nothing), the third is `e2·π^{2(k+α)} π̄^{2(k−α)}`, of `π`-valuation `4k − 2g`; normalise the sign of `U`
so that `U = e1·π^{4k} + π̄^{4k} + e2·π^{2(k+α)} π̄^{2(k−α)}`, `e1, e2 = ±1`. Put `t = (π/π̄)^{2g}`, of `π`-valuation `2g`.
Then `U ≡ π̄^{4k}` and `Ū ≡ π̄^{4k}(e1 + e2·t)` modulo `π^{4k−2g}` (`lemma_h_check.py` (1)). Let `σ1 ∈ {σ, σ̄}` be such that
`Ū/U = (σ1/σ̄1)^{4l}`, and `ω = (σ1/σ̄1)²`, a unit at `π`, not a root of unity. So

    ω^{2l} ≡ e1·(1 + e1e2·t)        (mod π^{4k−2g}).                                         (1)

`T̄ = λπ^{4k} ≡ 0 (mod π^{4k})`; dividing `T̄` by `σ̄1^{4l}` (in both orientations) gives a trinomial
`c1·ω^{2l} + c2 + c3·ω^{m} ≡ 0 (mod π^{4k})`, where `c3 = ±1` is the coefficient of `S1`, `c1, c2 ∈ {±1, ±2}` those of the
corners, and `m ∈ {l + β, l − β}`, so `min(m, 2l − m) = h`. With (1):

    c3·ω^{m} ≡ −(κ0 + κ1·t)        (mod π^{4k−2g}),      κ0 = c1e1 + c2,   κ1 = c1e2.                (2)

`κ0 ≠ 0`, because `ω` is a unit and `t` is not (in fact `κ0 = ±2` in pattern BB and `±1` in the mixed patterns,
identically, because (R3) = (R1) + (R2) and (R4) = (R1) − (R2); checker, §3). Modulo `π^{2g}`: `ω^{2l} ≡ ±1` and `ω^m ≡ ∓κ0`; raising to the powers
`m/d` and `2l/d`, `d = gcd(m, 2l)`: `κ0^{n} ≡ ±1 (mod p^{2g})`, `n = 2l/d ≤ 2l`. This is (a) (N9's Proposition FS2 when
`κ0 = ±2`, its Lemma S when `κ0 = ±1`).

(b) Multiply (2) by `σ̄1^{2m} π̄^{2g}`: the Gaussian integer
`M = c3·σ1^{2m} π̄^{2g} + σ̄1^{2m}(κ0·π̄^{2g} + κ1·π^{2g})` is divisible by `π^{4k−2g}`, and `|M| ≤ (1 + |κ0| + |κ1|)·q^m p^g`.
Multiply (2) by the inverse of (1) and then by `σ1^{2(2l−m)} π̄^{2g}`: the Gaussian integer
`M2 = c3e1·σ̄1^{2(2l−m)}(π̄^{2g} + e1e2·π^{2g}) + σ1^{2(2l−m)}(κ0·π̄^{2g} + κ1·π^{2g})` is divisible by `π^{4k−2g}`, and
`|M2| ≤ (2 + |κ0| + |κ1|)·q^{2l−m} p^g`. In the two situations of §4 and §5, `|κ0| + |κ1| ≤ 5` (the checker's enumeration of all cases gives at most 3).
Neither vanishes: `M = 0` would give `|κ0 + κ1 t| = 1`, and `M2 = 0` would give `|κ0 + κ1 t| = |1 + e1e2 t|`, with `|t| = 1`;
for the coefficient pairs that occur this forces `Re t ∈ {0, ±1/2, ±3/4, ±1, …}`, never a point of `ℚ(i)` on the
circle other than a root of unity (`lemma_h_check.py` (2): 60 cases), except when `κ0 + κ1t = ±(1 + e1e2 t)`
identically, where `M2 = (π̄^{2g} + e1e2π^{2g})(c3e1σ̄1^{2j} ± σ1^{2j})`, a product of two non-zero numbers; `t` is not a
root of unity. Take the one of `M`, `M2` with exponent `h`: a non-zero Gaussian integer of absolute value at most
`7·q^h p^g` divisible by `π^{4k−2g}`, so `p^{2k−g} ≤ 7q^h p^g`. ∎

The mirror statement (exchange the two primes) gives `q^{2l−2h} ≤ 7·p^g` under the mirrored hypotheses.

## 4. Pattern BB

`{X1, X2} = {a, b}`, `{S1, S2} = {c, d}`. The relation among `X1, X2, S1` is (R1) or (R2): all coefficients `±1`; the
same for `X1, X2, S2`. So Lemma H and its mirror apply, with `c1, c2 = ±1`; `κ0 = c1e1 + c2 ∈ {0, ±2}`, hence `κ0 = ±2`.

- (a): `p^{2g} | 2^n ± 1` with `n ≤ 2l`; mirror: `q^{2h} | 2^{n'} ± 1` with `n' ≤ 2k`.
- (b): `p^{2k−2g} ≤ 7q^h`; mirror: `q^{2l−2h} ≤ 7p^g`.
- Sizes (Lemma X): `q^{2l} ≤ 3p^{2k}`, `p^{2k} ≤ 3q^{2l}`.

So `q^{2l} ≤ 3p^{2k} ≤ 21·p^{2g} q^h ≤ 21·(4^l + 1)·q^h`. As `h ≤ l`: `q^l ≤ q^{2l−h} ≤ 21(4^l + 1)`, and with `q ≥ 5`
this gives `l ≤ 13`. In the same way `k ≤ 13`. Then `n, n' ≤ 26`. The only prime `≡ 1 (mod 4)` whose square divides
some `2^n ± 1` with `n ≤ 26` is 5 (`n = 10, 20`; `lemma_h_check.py` (3): by `ord_{p²}(2) | 2n ≤ 52` and directly).
So `p = q = 5`, contradicting `p ≠ q`. **No solution in pattern BB, for any `k, l`.**

Remark (review z34). (2) modulo `π` gives `c3ω^m ≡ −κ0 = ∓2`, and `ω = (σ1/σ̄1)²` is a square modulo `π`; so `±2` is a square modulo `p`, i.e. `p ≡ 1 (mod 8)`. No prime `≡ 1 (mod 8)` has `p² | 2^n ± 1` with `n ≤ 26`, so pattern BB is already closed at `π` once `l ≤ 13`; the mirror is not needed.

## 5. The mixed patterns

mixed-π: `S2 ∈ {a, b}`, `S1 ∈ {c, d}`; let `X_ab`, `X_cd` be the corners with roles in `{a, b}`, `{c, d}`.
- The relation among `X1, X2, S2` is (R2) if `S1 = c`, (R1) if `S1 = d`: coefficients `±1`. Lemma X(ii) applies.
- The relation among `X1, X2, S1` is (R3) if `S2 = b`, (R4) if `S2 = a`: coefficient `±1` on `S1` and on `X_cd`, `±2` on `X_ab`.
So Lemma H applies at `π`, with `{|c1|, |c2|} = {1, 2}` and `κ0 ∈ {±1, ±3}`.

Claim `κ0 = ±1` (it also follows identically from the coefficients; checker, §3). Modulo `π^{2g}` the relations (R1) and
(R2), which involve `S2`, are binomials in the other two vectors
(the terms of `S2` have `π`-valuation at least `2g`): `ω^{e(S1)} ≡ ±ω^{e(X_ab)}` and `ω^{e(X_cd)} ≡ ±ω^{e(X_ab)}`, the exponents
being `0, m, 2l` in some order. So `ω^m ≡ ±1`, and by (2) `κ0 ≡ ±1 (mod π)`, so `κ0 = ±1` (`p ≥ 5`).

Then `ω^m ≡ ±1` and `ω^{2l} ≡ ±1 (mod π^{2g})` give `ω^d ≡ ±1`, `d = gcd(m, 2l) ≤ h`: `π^{2g}` divides
`σ1^{2d} ∓ σ̄1^{2d}`, which is `2·Re(σ^{2d})` or `2i·Im(σ^{2d})`, a non-zero integer part of absolute value less than `q^d`.
So **`p^{2g} < q^h`** (N9's Lemma S). With Lemma H(b): `p^{2k} = p^{2k−2g}·p^{2g} < 7·q^{2h}`.

At `σ` (only congruences modulo `σ^{2h}` are needed; `ζ` denotes `z0` or `z0⁻¹`, a unit at `σ`). The vectors with
`|β| = l` are `X1, X2, S2`, with `ζ`-exponents `0`, `2k` (the corners) and `m' ∈ {g, 2k − g}` (`S2`); the terms of `S1` have
`σ`-valuation at least `2h`.
- The unit-coefficient relation that involves `S1` ((R1) if `S1 = c`, (R2) if `S1 = d`) contains `S1`, `X_ab` and `S2`.
  Modulo `σ^{2h}` it is a binomial in `X_ab` and `S2`: `ζ^{j} ≡ ±1` with `j = m'` or `2k − m'`, `1 ≤ j ≤ 2k − 1`.
- The relation that does not involve `S1` gives `U ≡ 0 (mod σ^{4l})`: `±ζ^{2k} ± 1 ± ζ^{m'} ≡ 0`. With the binomial, two of
  the three terms are equal up to sign, so `ζ^{2k} ≡ ±2` or `±1/2 (mod σ^{2h})` (the value 0 is excluded: `ζ` is a unit).
- Raise to powers: with `d' = gcd(j, 2k)`, `(ζ^{2k})^{j/d'} = (ζ^{j})^{2k/d'}` gives `2^{n'} ≡ ±1 (mod σ^{2h})`, `n' = j/d' ≤ 2k − 1`.
  The integer `2^{n'} ∓ 1` is then divisible by `q^{2h}` (N9's Proposition FS2 at `σ`). So `q^{2h} ≤ 2^{n'} + 1 ≤ 4^k + 1`.

Together: `25^k ≤ p^{2k} < 7(4^k + 1)`, which holds only for `k = 1` (`lemma_h_check.py` (3)). For `k = 1`, `n' = 1` and
`2^{n'} ± 1 ≤ 3 < 25 ≤ q^{2h}`. **No solution in pattern mixed-π, for any `k, l`.** Pattern mixed-σ is its mirror.

## 6. Pattern AA (N9's Proposition A, for completeness)

`{S1, S2} = {a, b}`. Modulo `π^{2g}`, (R1) and (R2) are binomials in the three vectors with `α = k`, as in §5, so
`ω^d ≡ ±1 (mod π^{2g})` with `d ≤ h`, and `p^{2g} < q^h`. At `σ` likewise `q^{2h} < p^g`. Then `p^{4g} < q^{2h} < p^g`,
impossible.

## 7. What is proved, what it rests on, what is not done

- Proved here for all `k, l`: Lemma X, Lemma H, §4, §5, §6, given the support of §1.
- Rests on N9 §1.1 to §1.4 (reviewed by z33: holds; re-derived by review z34). If that classification of the support changes,
  §4 to §6 must be redone.
- Exact computations: `lemma_h_check.py` (identity (a) on 400 random cases; the 60 coefficient cases for
  non-vanishing; the primes with `p² | 2^n ± 1`, `n ≤ 26`; the two numerical end games). A few seconds, `# matches`.
- Second derivation: `nine_two_primes_check/` (hostile sub-agent): Lemma X and the divisibility of `M`, `M2` tested as
  identities on non-solutions; all role assignments and signs enumerated for `k, l ≤ 6`; N9's resultants cross-checked.
- Review z34 (run 15; `reviews/review_z34.md`, scripts and outputs in `reviews/checks/z34/`): its own enumeration of
  every configuration for `k, l ≤ 13`, the identities on random data, Lemma H on constructed data where its hypotheses
  hold, and the end game by complete factorisations of `2^n ± 1`, `n ≤ 26`: no failure.
- Kernel-checked since run 15 (`MagicSquareOfSquares/NineTwoPrimes*.lean`, build agent L3, review z40), by a partly
  different route (pattern BB without a factor table, Lemma H with cruder constants, a descent in place of
  primitivity). Not done: a reader who is not an AI model. A brute-force confirmation is impossible in the usual sense
  (there are no solutions to test on), but the statement agrees with N9's Theorem 124 (`k, l ≤ 124`).
- Seven squares: Lemma H needs two relations, so it says nothing about the seven-square configuration, where the
  two-prime case stays open (845 supports up to `σ ↔ σ̄` for `k, l ≤ 6`; 131 after rounds 10 and 11, `../../seven_squares/seven_two_primes/`,
  `../../seven_squares/hourglass_long_shots/`).
- Prior art (reviews z34, z35): github.com/uwe-schwarz/magic-squares-of-squares (AI-generated, unrefereed; `research/prime-support/`, first committed 20 Aug 2026; not checked here) claims this theorem, all exponents, nine squares, with a written proof (`two-block-exponent-one.md`: the two edge relations coupled as norm equations, with exact identities with an integer cofactor, its (34); a genus-one curve; 2-isogeny descents by hand; a different method) and contains Lemma X (`block-balance.md` §7); MagicNumbers (labs.ofertiber.com, 9 September 2026) restates it; V. Voronsbekher (Zenodo, doi:10.5281/zenodo.21910218, 13 Aug 2026) excludes centres `p^k` and `pq` for magic hourglasses; MathPages kmath417 states "more than two primes" with an outline that covers at most four representations of the centre. Lemma H and the end game through `2^n ± 1` are not in the uwe-schwarz proof. No claim of priority is made.
