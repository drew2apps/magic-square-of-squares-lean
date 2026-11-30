> Integrator's note (I16a, run 16): X7's note, copied from the conductor's folder with review z49's replacement texts applied (the 20 mod-8 closures are round 13's 7G-M-1a; the all-`l` extension qualified). The caches `cache_R512_Q0.txt`, `cache_R512_Q1.txt` (24 MB, read by `x7_chabauty65.py`) are not committed; `x7_chabauty65.py` rebuilds them (slower). Paths `/home/claude/conductor/x7/` are this folder; scripts' `ROOT` lines now point into the tree. Written by an AI model, not read by a person.

Written by an AI model (X7), not read by a person.

# Side supports with twist ±3: a 2-adic congruence closes `e₃ = −1`; 2-descent and Chabauty close the families `(5, 4)` and `(6, 5)`

Run 16, agent X7, 29 November 2026. Status: Lemma X7-M8 has a written proof (below) whose computational steps are
checked by `x7_mod8.py`; Theorems X7-C54 (§4a) and X7-C65 (§4b) rest on 2-descents and 3-adic Chabauty computations
written and run here (controls in §§4a–4b). Reviewed by a separate hostile AI agent (z49, run 16: holds, tier D; X7-C54/C65 reproduced with independent code, a 2-descent and Chabauty–Coleman at other primes with Sage's Coleman integrals). No census count changes; no claim of
priority (§6). The research session's round 13 (`seven_goal_modular/`, statement 7G-M-1) found the mod-8 congruence
independently; §1 and 7G-M-1 agree.
**Closed by a 2-adic congruence (Lemma X7-M8 = round 13's 7G-M-1a, which closed the same 20 patterns earlier; X7-M8 is a second proof), tier D, not read by a person:** the 20 open side sign patterns with
`e₃ = −1` of the round-12 list (`k, l ≤ 6`). **Closed by 2-descent and Chabauty (Theorem X7-C54), tier D, not read by
a person:** the 8 patterns of the family `(K, m) = (5, 4)` (Theorem X7-C54) and the 12 of the family `(6, 5)` (Theorem
X7-C65) with `e₃ = +1`. Together, **all 20 side supports with twist ±3 of the round-12 list (`k, l ≤ 6`) are closed, for
all primes and all exponents of the other prime**: among them `p⁵q`, `pq⁵`, `p⁶q`, `pq⁶`, `p⁵q²`, `p²q⁵`. Given rounds
10–12 and the sweep (C2), no residual support is left with `k + l ≤ 6`, and for `k + l = 7` only the two 2b supports
`(3,4),(3,−3),(2,−4)` and `(4,3),(4,−2),(3,−3)`. Open: the 66 non-side supports (27 interior, 39 of shape 2b).

## 0. Setting (inputs, not re-proved here)

Round 10 (`/home/claude/conductor/int16/experiments/research-pairing/seven_two_primes/SEVEN_TWO_PRIMES.md` §4,
Lemma X; Theorem HgSide is tier C after review z38, `reviews/review_z38.md` l. 115): for a side support the relation `T₆ = 0` is equivalent to

    U(X) := e₁X^{4K} + X̄^{4K} + e₃X^{2(K+m)}X̄^{2(K−m)} = μ·Y^{4L},     μ ∈ ℤ ∖ {0},            (X)

with `X`, `Y` Gaussian primes above the two (distinct, `≡ 1 mod 4`) primes (`X` above the prime carrying three
different exponents: `p` on the σ-side, `q` on the π-side), `K` its exponent, `0 < m < K`, `L ≥ 1`, `e₁, e₃ = ±1`.
`lslib.side_normal_form` (round 11) derives `(K, m, e₁, e₃)` for each sign pattern and checks the formal identity
`T₆ = cs·(Ȳ^{4L}U(X′) − Y^{4L}·conj U(X′))`. Theorem HgSide(d) (round 10): for `e₁ = +1` and `gcd(P, P*) = 1`
(`P(z) = e₁z^{2K} + e₃z^{K+m} + 1`) one has `μ = ±3^j`, `j` odd; Lemma HgT (round 11, reviewed z38): `v₃(μ) ≤ 1`.
The residual side patterns of round 12 are exactly the families `(K, m) = (5, 4), (6, 5)`, `e₁ = +1`, both `e₃`,
`μ ∈ {3, −3}` ("OPEN-side(mu in +-[3])").

## 1. Lemma X7-M8 (proved; written proof, checked by script)

**Lemma X7-M8.** Let `X = x + iy`, `Y` be Gaussian integers of odd norm, `μ ∈ ℤ`, `K ≥ 1`, `0 < m < K`, `L ≥ 1`,
`e₁, e₃ ∈ {±1}`, and suppose (X). Then **`μ ≡ 1 + e₁ + e₃ (mod 8)`**.

*Proof.* Write `λ = 1 + i`, so `(8) = (λ⁶)`.
(A) If `u ∈ ℤ[i]` has odd norm then `u⁴ ≡ 1 (mod λ⁷)`, in particular `u⁴ ≡ 1 (mod 8)`. (Units of `ℤ[i]/(2)` are `1, i`;
write `u = iᵃ(1 + λ²b)`; `2 = −iλ²` gives `(1 + λ²b)² = 1 + λ⁴b(b − i)` and `b(b − i) ≡ 0 (mod λ)`, so
`(1 + λ²b)² = 1 + λ⁵c` and `(1 + λ⁵c)² = 1 + λ⁷(−ic) + λ¹⁰c²`.) Hence `Y^{4L} ≡ 1` and `X̄^{4K} ≡ 1 (mod 8)`.
(B) With `a = X`, `b = X̄`: `U − (1 + e₁ + e₃)b^{4K} = e₁((a²)^{2K} − (b²)^{2K}) + e₃b^{2(K−m)}((a²)^{K+m} − (b²)^{K+m})`,
so `a² − b²` divides `U − (1 + e₁ + e₃)X̄^{4K}` in `ℤ[i]`.
(C) `X² − X̄² = 4ixy`, and `xy` is even because `x² + y²` is odd; so `8 | X² − X̄²`.
By (B), (C), (A): `U ≡ (1 + e₁ + e₃)X̄^{4K} ≡ 1 + e₁ + e₃ (mod 8)`. By (A): `U = μY^{4L} ≡ μ (mod 8)`. So
`8 | μ − (1 + e₁ + e₃)` in `ℤ[i] ∩ ℚ = ℤ`. ∎

(If one prefers not to use `μ ∈ ℤ`: `T₆ = 0` gives `r := Ȳ^{4L}U ∈ ℤ`, `q^{4L}U = rY^{4L}`, `q^{4L} ≡ 1 (mod 8)`, and the same
argument gives `r ≡ 1 + e₁ + e₃ (mod 8)`; `r = μq^{4L} ≡ μ`.)

**Corollary X7-M8a.** In the cos–sin type (`e₁ = +1`) with `gcd(P, P*) = 1`: `μ = ±3^j` (`j` odd) is `≡ 3` or `5 (mod 8)`, and
`1 + e₁ + e₃ ∈ {3, 1}`. So **`e₃ = −1` is impossible**, and for `e₃ = +1`, **`μ = +3^j`**, hence (Lemma HgT) **`μ = +3`**.
For all `K`, all `m` with `gcd(P, P*) = 1`, all primes `p ≠ q` and all exponents `L` of the other prime.

**Corollary X7-M8b.** If moreover `e₁ = e₃ = +1`, `μ = 3` and `K + m` is odd (true for `(5,4)`, `(6,5)`), then
`N(X) ≡ 1 (mod 8)`; with Theorem HgSide (`p ≡ 1 mod 12`) the prime under `X` is `≡ 1 (mod 24)`. *Proof.* By (A)
`U ≡ 3 (mod λ⁷)`; `U − 3 = 3(X̄^{4K} − 1) + X̄^{4K}(P(z) − 3)`, `z = (X/X̄)²`, the first term `≡ 0 (mod λ⁷)`, and
`P(z) − 3 = P′(1)(z − 1) + O((z − 1)²)` with `P′(1) = 3K + m` odd and `v_λ(z − 1) = v_λ(4xy) = 4 + 2v₂(xy) ≥ 6`; so
`U ≡ 3 (mod λ⁷)` iff `v₂(xy) ≥ 2`, iff `x² + y² ≡ 1 (mod 8)`. ∎ (Checked exhaustively over `X mod 64`, `x7_mod8.py` (F).)

The input `μ = ±3^j` for the families used: a prime `ℓ | μ` and a prime `𝔩 | ℓ` of `ℤ[i]` cannot divide `X` (else
`0 ≡ μY^{4L} = U ≡ X̄^{4K} (mod 𝔩)` gives `𝔩 | X̄`, impossible for a prime `X` of odd norm; likewise `U ≡ e₁X^{4K} (mod X̄)` excludes `𝔩 | X̄`), so `U = X̄^{4K}P(z) ≡ 0` and `Ū = X̄^{4K}P*(z) ≡ 0 (mod 𝔩)` give a common root of
`P, P*` in characteristic `ℓ`, so `ℓ | Res(P, P*)`; for `(K, m) = (5, 4), (6, 5)` and both `e₃`, `Res(P, P*) = 3`
(`x7_mod8.py` (D) asserts that the resultant is a power of 3 for every pattern it closes). This is Theorem HgSide(c)
made explicit. `j` odd is Theorem HgSide(b) (`|μ|` not a square; it excludes `μ = +1`, which X7-M8 alone would allow
for `e₃ = −1`); `j = 1` is Lemma HgT.

What must be trusted: the written proof; for the closures also Lemma X (round 9/10), Theorem HgSide(b) (round 10,
tier C after z38) and, for `μ = +3` rather than `+3^j`, Lemma HgT (round 11, tier C after z38); and
`lslib.side_normal_form` for the assignment of `e₃` to sign patterns (re-checked independently
by `x7_mod8.py` (E) against the relation `T₆ = Σ ε_x(G_x² − conj G_x²)` on 176 exact numerical cases).

## 2. What it closes (computed, `x7_mod8.py` (D), `x7_update_residual.py`)

| list | open side sign patterns | closed by X7-M8 (`e₃ = −1`) | left (`e₃ = +1`, `μ = +3`) |
|---|---|---|---|
| round 12, `k, l ≤ 6` (`residual_k6_l6_round12.txt`) | 40 (20 supports × 2) | **20** | 20 (one per support) |
| round 10 strip `l = 1`, `k ≤ 16` (`input_residual_k16_l1.txt`) | 54 | 12 (all with `gcd(P, P*) = 1`) | 42 (incl. cyclotomic families, not covered) |
| round 10 strip `l ≤ 2`, `k ≤ 10` (`input_residual_k10_l2.txt`) | 40 | 8 | 32 |

The strips are round-10 lists; Theorem HgCyc (round 11) closed patterns with `gcd ≠ 1` only, so it does not overlap
with these closures. For every support the two open patterns are `e₃ = ±1`; so each of the 20 side supports of
round 12 keeps exactly one open pattern. In particular **`p⁵q`** (support `(5,1), (5,−1), (4,±1)`): the pattern
`(1, −1, −1)` is closed for all primes; `(1, −1, 1)` is open with `μ = +3`, `p ≡ 1 (mod 24)`, `3` a fourth power mod `p`
(Lemma HgQ4). Updated list: `residual_k6_l6_x7.txt` (86 supports, unchanged in number).

## 3. Local solubility of the remaining curves (computed, `x7_local.py`)

Exact local solubility of `U(x, y) = μW⁴`, `(x : y) ∈ ℙ¹(ℚ_ℓ)`, `W ∈ ℚ_ℓ ⊗ ℚ(i)`, for all primes `ℓ < 200`, both
families, both `e₃`, both `μ`: `μ = +3` is soluble everywhere (it has the trivial points `X = 1, i` for `e₃ = +1` and
`X = 1 ± i` for `e₃ = −1`); `μ = −3` is insoluble at `ℓ = 2, 5, 13, 29, …`. (On the full `ℙ¹(ℚ₂)`, `e₃ = −1`, `μ = 3` is
soluble only through even-norm `X`; X7-M8 uses that `X` has odd norm.) So for the 20 remaining patterns no
congruence on `X` (at any set of primes) can decide: the trivial point passes. This agrees with SEVEN_CYCLO §6.

## 4. Quotients of the curve: no elliptic or genus-2 quotient (computed); the route that worked is §4a

The curve. Points of (X) with `μ = 3` are the `ℚ`-points of `C′ = {(τ, W, W′) : U(1, τ) = 3W⁴, Ū(1, τ) = 3W′⁴}`
(`τ = y/x`; complex conjugation acts by `(τ, W, W′) ↦ (τ̄, W̄′, W̄)`), genus 225 for `(5,4)` and 273 for `(6,5)`
(Riemann–Hurwitz, 16 sheets, `8K` branch points with `e = 4`). It is an unramified μ₄-cover of the genus-57
curve `Im(U(x,y)·W̄⁴) = 0` in `ℙ¹ × ℙ¹` (Theorem HgFin's curve), and it maps to the norm curve `D(c) = 9s⁴` of route 2.

Visible automorphisms: `G` of order 64, generated by `W ↦ iᵃW, W′ ↦ iᵇW′`, `s₁: τ ↦ −1/τ, W ↦ W/τ^K` (from
`U(x, y) = U(−y, x)`) and `s₂: τ ↦ −τ, W ↔ W′` (from `U(1, −τ) = Ū(1, τ)`); conjugation acts on `G` by
`(a, b) ↦ (−b, −a)`. `x7_quotients.py`: for all 137 subgroups `H ≤ G`, `g(C′/H)` from the Lefschetz count
(fixed points derived on the fibres over the fixed points of `τ ↦ −τ, −1/τ, 1/τ` and over the roots of `U, Ū`,
evaluated numerically there; consistency: every `g(C′/H)` is an integer, `g(C′/G) = 0`):

| family | genera of `C′/H` that occur |
|---|---|
| `(5,4)` | 0 (5 subgroups), then **4** (3; one defined over `ℚ`), 5 (5; three over `ℚ`), 8, 9, 10, 13, … |
| `(6,5)` | 0 (5), then **5** (3; one over `ℚ`), 6 (5; three over `ℚ`), 10, 11, 12, 15, … |

**No quotient by `G` has genus 1, 2 or 3.** The four smallest over `ℚ` are route 2's curves `y² = D(c)`,
`2(1 ∓ c)D(c)`, `(1 − c²)D(c)` (round 11: Jacobians simple, Frobenius irreducible mod 7 and 13). The ones over `ℚ(i)`
are `H₁: y² = h(w)/3`, `H₂: y² = (w² + 4)h(w)/3` with `U(1, τ) = τ^{2K}h(τ − 1/τ)` (`x7_simple.py`; for `(5,4)`:
`h = 3w¹⁰ − 16iw⁹ − 468w⁸ + 384iw⁷ + 7392w⁶ − 24192w⁴ − 6144iw³ + 16128w² + 4096iw − 1024`): at 12–13 split primes
`ℓ ≤ 113` their Frobenius polynomials (PARI `hyperellcharpoly`, reduction at a prime of `ℤ[i]` over `ℓ`) are
irreducible, so `J(H₁)`, `J(H₂)` are simple over `ℚ(i)` (computed (PARI)). PARI's `ellrank` works over `ℚ` only, and
there is no elliptic curve to give it, so the brief's route (an elliptic quotient with rank 0) does not exist here
and nothing can go through `RankZeroGen`. What worked instead (§4a) is a 2-descent written for this run on the
genus-5 quotient `y² = 2(1+c)D(c)` (rank 1) and Chabauty at 3. Rank lower bounds from known points
(`x7_rank_lower.txt`): `y² = D(c)` (genus 4) has rank ≥ 3 (the relation `θ² − 1 ∈ L^{×2}ℚ^×` from
`D = (2T₅ + T₄)² − (T₄² − 1)` costs one dimension), `2(1 − c)D` rank ≥ 2 (≤ 3 by descent), `2(1 + c)D` rank ≥ 0 (= 1).

Dead ends tried on the way (no closure): the factorisation `3σ⁴ − X̄^{20} = X^{18}(X² + X̄²)` over `ℚ(i, 3^{1/4})`
(each of the four conjugate factors takes one prime `𝔓^{18}` above `X`; the cofactor `X² + X̄² = 2(x² − y²)` is not
bounded, so no Thue equation results); Step B at the other prime (`p² | a, b, a ± b` for `σ' = a + bi`) adds only the
cone `p⁴ ≤ q ≤ p⁵` and no equation (its cofactor `≤ √p` is unbounded, so the pinch method 7C-P does not apply);
quartic reciprocity for Lemma HgQ4 turns `(3/X)₄ = 1` into a congruence at 2 and 3 that the trivial point satisfies.

## 4a. Theorem X7-C54: the family `(5, 4)`, `e₁ = e₃ = +1` is empty (2-descent + Chabauty at 3; tier D)

**The curve.** With `X = x + iy`, `p = x² + y²`, `A = x² − y²`, `U = X²⁰ + X̄²⁰ + X¹⁸X̄²` and `x_C = 2Re(X⁴)/p²`:

    (I1)  p²²·(x_C + 2)·D̃(x_C) = 4A²·UŪ,     D̃(x) = x¹⁰ + x⁹ − 10x⁸ − 9x⁷ + 35x⁶ + 27x⁵ − 50x⁴ − 30x³ + 25x² + 10x + 1,
    (I2)  x_C − 2 = −16x²y²/p²,   x_C + 2 = 4A²/p²

(`x7_closure_54.py`, exact; `D̃(x) = D(x/2) = V₅² + V₅V₄ + 1`, `V_n(x) = 2T_n(x/2)`, so `C₊` is route 2's `y² = 2(1+c)D(c)`,
`c = x/2`). A configuration (X) of the family (any `μ ∈ ℤ`, any `L`) has `UŪ = μ²q^{4L}`, so `(x_C, 2A|μ|q^{2L}/p¹¹)` is a
rational point of **`C₊: y² = (x + 2)D̃(x)`** (genus 5), with `x_C ≠ ±2` by (I2) because `p` is an odd prime.

**Theorem X7-C54.** `C₊(ℚ) = {∞, (−2, 0), (2, 6), (2, −6)}`. Hence the family has no configuration, for all primes,
all `μ` and all exponents `L` of the other prime; with Lemma X7-M8 (for `e₃ = −1`) and round 10 (for `e₁ = −1`) every
σ-side support `(5, l), (5, −l), (4, ±l)` and every π-side support `(k, 5), (k, −5), (k, ±4)` is empty (for the supports of `residual_k6_l6_round12.txt`; for larger `l` subject to the round-10 sign-pattern assignment, not checked by review z49).

*Proof (each step a script run here).*
1. **Rank ≤ 1** (`x7_descent.py`, `x7_descent_run.txt`). 2-descent for odd degree (Schaefer; Stoll, Acta Arith. 98,
   2001): `A = ℚ[T]/F = ℚ × L`, `L = ℚ[T]/D̃ ≅ ℚ(α)`, `α¹⁰ − α + 1 = 0` (`polredbest`), `disc F = −29·4127·80317`,
   `S = {2, 29, 4127, 80317}`; `L` has class number 1, `bnfcertify` returns 1 (class group and units proved, no
   GRH); `dim A(S,2) = 21`; local images generated by sampled points, divisors of degree ≤ 6 and the images of the
   2-torsion, reaching the theoretical dimensions `dim J(ℚ_ℓ)[2] + g·[ℓ = 2]` = 7, 3, 4, 2 at `ℓ = 2, 29, 4127, 80317` and
   0 at the real place, with 43–473 further samples per prime staying inside; `dim Sel⁽²⁾ = 2`, `J(ℚ)[2] = ℤ/2`.
2. **Rank ≥ 1** (`x7_cantor.py`, `x7_torsion.txt`): `gcd #J(𝔽_ℓ)` over 58 odd good primes is 4, and `4·[(2,6) − ∞] ≠ 0`
   (Cantor's algorithm over `ℚ`, exact), so `[(2,6) − ∞]` has infinite order. So `rank J(ℚ) = 1 < 5 = g`.
3. **Chabauty–Coleman at 3** (`x7_chabauty.py`, `x7_chabauty.txt`; 3 is good: `3 ∤ disc F`). `C(𝔽₃) = {∞, (1,0), (2,0)}`.
   The disk of `(2,0)` contains the 3-adic Weierstrass point `(ρ,0)` (`ρ ≡ 2 mod 3`) and `(2, ±6)`; since
   `2[(ρ,0) − ∞] = div(x − ρ)`, `∫_∞^{(2,6)} ω_i = ∫_{(ρ,0)}^{(2,6)} ω_i` is a tiny integral in the parameter `y`
   (`ω_i = x^i dx/2y`); likewise from `(−2,0)` and from `∞` (parameter `t = x⁵/y`). `Ann = {ω : ∫_{(2,6)−∞} ω = 0}`
   (dimension 4) kills `J(ℚ)` because the rank is 1. For a suitable integral `ω ∈ Ann` per disk, Strassmann's theorem
   on `λ_ω/param` as a series in `σ` (`param² = 9σ`, `σ ∈ ℤ₃`) gives at most **0** further zeros in the disks of `∞`
   and `(−2,0)` (constant coefficient a unit) and at most **1** value `y² = 36` in the disk of `(ρ,0)`; the
   coefficients are known to absolute precision ≥ `3¹¹⁷`, the tail is bounded by integrality (`9^k/(2k+1)`).
   So the rational points are the four listed. ∎

*Checks.* Descent controls (`/tmp` scripts, outputs quoted in the report `reports/x7.md`): 13 elliptic curves agree with
PARI's `ellrank` (Selmer bound = R each time); 571a1 gives `dim Sel = 2` (Sha of order 4); three curves built with many
points (genus 2, 2, 3) give bounds 4, 4, 7 against lower bounds 4, 4, 6 from their points (no undercount); the
target repeated with seeds 2, 3 and the shifted models `F(x+1)`, `F(x+3)`, `F(x−4)`: same Selmer dimension
(`x7_descent_check.txt`). Integration (`x7_chabauty_check.txt`): the integrals over the Mumford representatives of
`2P, 3P, 4P, 5P, 7P, 3P+T, −6P+T` (exact Cantor; points spread over the disks and over extensions of `ℚ₃`) equal
`n·∫_P` to `3⁵⁵`–`3¹¹⁸`.

*What must be trusted.* PARI 2.17.4 (`bnfinit`, `bnfcertify`, `bnfsunit`, `idealstar`, `ideallog`, `nfislocalpower`,
`nfmodpr`, `factorpadic`, `polrootspadic`, `serreverse`, `hyperellcharpoly`, `t_PADIC` arithmetic); my
implementations (`x7_descent.py`, `x7_cantor.py`, `x7_chabauty.py`), tested as above but not reviewed; the theory used
(descent map and local images, Coleman integration vanishing on torsion and additive, Strassmann). Tier D.

## 4b. Theorem X7-C65: the family `(6, 5)`, `e₁ = e₃ = +1` is empty (2-descent + Chabauty at 3, rank 2; tier D)

Same construction (`x7_closure_54.py` checks (I1) for both families: `p²⁶(x_C + 2)D̃₆(x_C) = 4A²UŪ` with
`U = X²⁴ + X̄²⁴ + X²²X̄²`): **`C₊: y² = (x + 2)D̃₆(x)`**, `D̃₆ = x¹² + x¹¹ − 12x¹⁰ − 11x⁹ + 54x⁸ + 44x⁷ − 112x⁶ − 77x⁵ +
105x⁴ + 55x³ − 36x² − 10x + 5`, genus 6; `ℚ[x]/D̃₆ ≅ ℚ(α)`, `α¹² − α + 1`, `disc F = 5·89·19395030961`.

**Theorem X7-C65.** `C₊(ℚ) = {∞, (−2, 0), (2, 6), (2, −6)}`; hence the family has no configuration (all primes, all
`μ`, all `L`), and with X7-M8 and round 10 every support `(6, l), (6, −l), (5, ±l)` and `(k, 6), (k, −6), (k, ±5)` is empty.

*Proof (scripts run here).*
1. **Rank ≤ 2**: `dim Sel⁽²⁾ = 3`, `J(ℚ)[2] = ℤ/2` (`x7_descent_run.txt`; `S = {2, 5, 89, 19395030961}`; `bnfcertify` 1;
   local images of dimensions 9, 3, 4, 3 reached; repeated with seeds and shifts, `x7_descent_check.txt`).
2. **Rank ≥ 2** (`x7_rank65.txt`): `P = [(2,6) − ∞]` and `D₂ = [(x² + x − 1, x + 2) − 2∞]` (the point `c = cos 72°`;
   `F ≡ (x + 2)² mod x² + x − 1`) have independent 3-adic logarithms: `log P` is a tiny integral from `(ρ, 0)`;
   `E = 128D₂ + P + T` reduces to 0 mod 3, `log D₂ = (log E − log P)/128`; the 2×2 minors of `(log P; log D₂)` have
   valuations 2–4 at precision about `3²³³` (cross-checks: `2P`, `3P + T` to `3²³⁷`; `256D₂`, `128D₂ + 3P + T` to `3⁴⁶`,
   the latter limited by close roots, improving from `3²⁸` at half the precision). So `rank J(ℚ) = 2 < 6`, and
   `Ann = {ω : ∫_P ω = ∫_{D₂} ω = 0}` (dimension 4) kills `J(ℚ)`.
3. **Chabauty–Coleman at 3** (`x7_chabauty65.txt`). `C(𝔽₃) = {∞, (1,0), (2,0), (0,1), (0,2)}`. Disks of `∞`, `(−2,0)`,
   `(ρ,0)`: as for `(5,4)` (Strassmann `N = 0, 0, 1`). Disk of `(0,1)`: base point `Q₀ = (0, √10)` (`√10 ≡ 1 mod 3`);
   `I₀ = ∫_∞^{Q₀}` from `512[Q₀ − ∞]`, computed exactly over `ℚ(√10)` (512 is the order of `[(0,1) − ∞]` in
   `J(𝔽₃)`, `#J(𝔽₃) = 1024`); its support consists of involution pairs over `𝔽₂₇`, integrated from Teichmüller
   centres `(τ(x), Y₀)` whose constants cancel in pairs (pairing checked: residues of `x` doubled, `Σ y_j x_j^m ≡ 0`).
   Checks: `512[Q₀ − ∞] + T` gives the same integral to `3³⁷`; a second base point `Q₀′ = (−3, √−64079)` gives
   `I₀′ − I₀ = ∫_{Q₀}^{Q₀′}` (tiny) to `3⁹¹`. With `c ∈ Ann` vanishing at `(0,1)` mod 3 and `c·I₀` of valuation 1,
   Strassmann gives `N = 0`: no rational point. Disk of `(0,2)`: its rational points are the images under the
   involution of those of `(0,1)`. ∎

*What must be trusted*: as for X7-C54, plus the pair integration (`integral2`); an earlier version of it was wrong (it
mixed a PARI series variable with POLMODs in `x`, whose priority is higher) and was caught by the two checks above,
which it failed (valuations 1–2) before the fix and passes after. Tier D.

## 5. Lean plan (for X7-M8; no toolchain or Mathlib in this sandbox, nothing compiled)

No curve and no rank enter: X7-M8 is congruences and ring identities only. Proposed statements (`GaussianInt` =
`ℤ√−1`, `star` = conjugation):

1. `odd_norm_pow_four : Odd (Zsqrtd.norm u) → (8 : GaussianInt) ∣ u ^ 4 - 1`. Proof: write `u = ⟨a, b⟩`; the real and
   imaginary parts of `u⁴ − 1` are `a⁴ − 6a²b² + b⁴ − 1` and `4ab(a² − b²)`; reduce `a, b` mod 8 (`Int.emod_emod_of_dvd`)
   and `decide` over the 32 residue pairs with `a + b` odd (pure `ℤ` arithmetic, no `native_decide`).
2. `pow_four_mul : 8 ∣ u ^ 4 - 1 → 8 ∣ u ^ (4 * n) - 1` from `sub_one_dvd_pow_sub_one`-type lemma
   (`(u⁴ − 1) ∣ (u⁴)ⁿ − 1`, Mathlib `sub_dvd_pow_sub_pow`).
3. `sq_sub_sq_conj : X ^ 2 - star X ^ 2 = ⟨0, 4 * X.re * X.im⟩` (`ext; simp; ring`) and `Odd (norm X) → 2 ∣ X.re * X.im`
   (parity), so `8 ∣ X ^ 2 - star X ^ 2`.
4. `U_sub : U X - (1 + e₁ + e₃) * star X ^ (4K) = e₁ * ((X^2)^(2K) - (star X^2)^(2K)) + e₃ * star X^(2(K-m)) * ((X^2)^(K+m) - (star X^2)^(K+m))`
   (`ring` after `pow_mul`; for symbolic `K, m` needs `Nat.sub` care: state with `n = K + m`, `g = K − m`, `4K = n + n + g + g`... or prove for the two
   fixed families `(5,4)`, `(6,5)` by `ring`), and `sub_dvd_pow_sub_pow` for the divisibility by `X² − X̄²`.
5. `side_mu_mod8 : U X = μ * Y ^ (4L) → Odd (norm X) → Odd (norm Y) → μ ≡ 1 + e₁ + e₃ [ZMOD 8]` (combine 1–4; take real parts).
6. `side_sign : e₁ = 1 → (μ = 3 ∨ μ = -3) → U X = μ * Y^(4L) → … → e₃ = 1 ∧ μ = 3` (from 5 by `omega`/`decide`).

Map from the configuration: Lemma X's identity `T₆ = cs·(Ȳ^{4L}U(X′) − Y^{4L}conj U(X′))` is a polynomial identity
for each fixed support (`ring`), and `T₆ = 0` then says `Ȳ^{4L}U` is real; the remark after the proof of X7-M8 lets
the Lean statement take `r = Ȳ^{4L}U ∈ ℤ` as hypothesis instead of `μ`. The hypothesis `μ ∈ {±3}` (or `r = ±3q^{4L}`)
comes from Theorem HgSide(d) and Lemma HgT, which are tier C and not in Lean; formalising them (valuations in `ℤ[i]`,
common roots of `P, P*` modulo primes dividing `μ`, the mod-9 computation of HgT) is the larger part of the work.
The existing Lean files `GaussValuation`, `GaussDescent`, `SevenSquares` have Gaussian-integer infrastructure that
may be reused (not checked by me). No rank certificate (`RankZeroGen.Cert`) is involved, because no elliptic
quotient exists (§4).

### Lean plan for Theorems X7-C54 and X7-C65

- Ring identities, `ring`/`field_simp`-provable: (I1) `p²²(x_C + 2)D̃(x_C) = 4A²UŪ` (for `(6,5)`: `p²⁶`, `D̃₆`) (as polynomials in `x, y` after
  multiplying by `p²²`; or in the form `(2Re X⁴ + 2p²)·p²⁰·D̃(2Re X⁴/p²) = …` with `Re X⁴ = x⁴ − 6x²y² + y⁴`), and (I2)
  `p²(x_C − 2) = −16x²y²`, `p²(x_C + 2) = 4A²`. With them, the hypothesis
  `CPlusPoints : ∀ u v : ℚ, v² = (u + 2)·D̃(u) → u = −2 ∨ u = 2` implies, in Lean, that no configuration of the family
  exists (`U·Ū = μ²q^{4L}` gives `v = 2A|μ|q^{2L}/p¹¹`; then `xy = 0` or `x² = y²`, so `p` is a square or even).
- `CPlusPoints` itself is not within reach of the existing Lean files: it needs the 2-Selmer group of a genus-5
  (genus-6) Jacobian (number field `ℚ(α)`, `α¹⁰ − α + 1` (`α¹² − α + 1`), S-units, local square classes at 2, 29,
  4127, 80317 (2, 5, 89, 19395030961)), for `(6,5)` a rank-2 lower bound by 3-adic logarithms, and 3-adic
  Coleman integrals with Strassmann's theorem. A certificate route would need (a) a checker for the descent map and
  the local images of a hyperelliptic Jacobian (not just `y² = x(x − e₂)(x − e₃)` as in `RankZeroGen.Cert`), (b) a
  non-torsion certificate (`4P ≠ 0` and the torsion bound from two point counts — finite, decidable), (c) p-adic power
  series with error bounds. (b) is Lean-friendly; (a) and (c) are large projects. Recommended: state X7-C54 in Lean
  with `CPlusPoints` as a named hypothesis, as was done for `LemmaD` in `lean_rank`.

## 6. Prior art (bounded search, 29 November 2026)

github.com/uwe-schwarz/magic-squares-of-squares at commit d35c18f (cloned into `/home/claude/untrusted/x7/uwe`,
nothing run): text search of all `.md` files for `mod 8`, `2-adic`, `hourglass`, `seven`: `hourglass-sunit.md`
treats the hourglass relation (orientation obstruction, prime-power blocks, balanced/extreme indices via
`y² = x⁴ − 3x² + 1`), with no congruence of this kind; their two-prime theorem (`two-block-exponent-one.md`) is for
nine squares. One web search (magic hourglass, Gaussian integers, mod 8): nothing relevant (Cain, arXiv:1908.03236,
is a general set-up). Not opened: Voronsbekher's Zenodo PDF, MagicNumbers, MathPages kmath417. Round 10's S2 §4.3
has a different 2-adic condition (logarithmic, "closes a support only when one coordinate is absent"). No claim
of novelty: the lemma is an elementary congruence that an expert would check first.

## 7. Files (all in `/home/claude/conductor/x7/`; `python3 -I <script> > <output>`, outputs `cmp`-able)

| script | output | time | what |
|---|---|---|---|
| `x7lib.py` | — | — | exact Gaussian-integer helpers, the form `U(x, y)` |
| `x7_mod8.py` | `x7_mod8.txt` | 1 s | Lemma X7-M8 steps (A)–(C), corollary (F), application (D), independent `e₃` check (E) |
| `x7_local.py` | `x7_local.txt` | 2 s | exact local solubility at all `ℓ < 200` (§3) |
| `x7_quotients.py` | `x7_quotients.txt` | 1 s | genera of `C′/H` for all subgroups of `G` (§4) |
| `x7_simple.py` | `x7_simple.txt` | 7 s | Frobenius polynomials of `H₁`, `H₂` (PARI) |
| `x7_rank_lower.py` | `x7_rank_lower.txt` | 1 s | rank lower bounds from known points (route-2 quotients) |
| `x7_descent.py` | — | — | the 2-descent (odd degree), library |
| `x7_descent_run.py` | `x7_descent_run.txt` | 10 s | descent on `C₊`, `C₋` for `(5,4)`, `(6,5)`, with `bnfcertify` |
| `x7_descent_check.py` | `x7_descent_check.txt` | 1 min | other seeds, shifted models |
| `x7_descent_controls.py` | `x7_descent_controls.txt` | 25 s | controls (ellrank, Sha, many-point curves) |
| `x7_cantor.py` | — | — | Cantor's algorithm, torsion bound, library |
| `x7_torsion.py` | `x7_torsion.txt` | 2 min | torsion bound 4, `(2,6)` of infinite order |
| `x7_chabauty.py` | `x7_chabauty.txt` | 20 s | Chabauty–Coleman at 3 for `(5,4)` |
| `x7_chabauty_check.py` | `x7_chabauty_check.txt` | 1 min | integrals of `nP (+T)` against `n·∫_P` |
| `x7_closure_54.py` | `x7_closure_54.txt` | 2 min | identities (I1), (I2), both families |
| `x7_rank65.py` | `x7_rank65.txt` | 5 min | `(6,5)`: `log P`, `log D₂` independent (rank 2) |
| `x7_chabauty65.py` | `x7_chabauty65.txt` (caches `cache_R512_Q0.txt`, `cache_R512_Q1.txt`) | 5 min (20 without caches) | Chabauty–Coleman at 3 for `(6,5)` |
| `x7_update_residual.py` | `x7_update_residual.txt`, `residual_k6_l6_x7.txt` | 1 s | the list with X7-M8, X7-C54, X7-C65 |

`x7_mod8.py` and `x7_update_residual.py` import `lslib.py` from int16 read-only (`sys.dont_write_bytecode`).

## 8. Not done

No reviewer; no Lean (no toolchain here); the closures rest on round-10/11 inputs that are tier C (Lemma X,
Theorem HgSide, Lemma HgT); the descent, Cantor and Chabauty codes were written in this run and are checked only by the controls listed
(one bug, in the pair integration, was found by those checks and fixed); the cyclotomic side families
(`gcd(P, P*) ≠ 1`, `K ≥ 7`) get only the congruence `μ ≡ 1 + e₁ + e₃ (mod 8)`; nothing for interior or 2b supports;
the side families with `K > 6` were not run through §§4a–4b (the same method may apply: in both cases computed,
`ℚ[x]/(V_K² + V_KV_m + 1) ≅ ℚ[z]/(z^{2K} − z + 1)`, a pattern not proved, and `(2, ±6)`, `(−2, 0)` are points).
