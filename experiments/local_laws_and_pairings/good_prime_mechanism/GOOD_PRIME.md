# Why a good prime kills every surviving tuple: mechanism, model, and a proof that no uniform one exists

Written by an AI model, not read by a person. Tier D, experiment, with written proofs (tier C) as marked; no count of
the census changes; nothing was sent or published. Sub-agent `good`, 27 November 2026. Reviewed by a separate AI agent
(z29, run 14, `reviews/review_z29.md`): Proposition N holds (part (c) given Hasse–Weil), the conclusion drawn from it
holds with the gap named in §3.2, every number reproduces; its text fixes are applied. Scripts and outputs are in this folder; run commands and times in
`NOTES.md`. Status words: **proved** = written out step by step here (dependencies named; a written proof, not kernel-checked); **quoted** = taken from a
named source and not re-proved; **computed** = by a script here, with counts; **heuristic** = a model.

Notation of the project: ratio `m:n`, forms `γ0, γ8, γL, γU` as in `scripts/census/cover_descent/tuple_descent.py`
(`γ0 = mv + i·nu`, `γ8 = nv − i·mu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`, `γU = (m−n)(u−v) + i(m+n)(u+v)`), tuple
`τ = (d0, d8, dL, dU)` of squarefree positive integers, bad primes = primes of
`2mn(m² − n²)(m² + n²)(m⁸ + 14m⁴n⁴ + n⁸)`.

## Answer in short

There is **no mechanism at the good primes alone, and there cannot be one** (Proposition N): at infinitely many
ratios without a trivial point a tuple is killed by no good prime, so wherever such a tuple is excluded, it is
excluded by a bad prime above any given bound or by a global argument.

- A good prime can kill only in a bounded window: `p ≡ 1 (mod 4)`, `17 ≤ p < 67,583` (tuple by tuple), or
  `p ≡ 7 (mod 8)`, `p < 1154` (the whole ratio). (Quoted from review z8; the genus is re-derived in §1.)
- Inside the window a kill is the statement "a curve of genus 129 with a Klein four-group of symmetries has no
  point over a small field". It happens with high frequency at each small prime (§2), and that frequency is all the
  computed evidence shows.
- Proposition N (§3, proved up to the quoted Hasse–Weil step): for every bound `P` there are infinitely many
  non-degenerate ratios at which an explicit tuple is killed by **no** prime below `P`, good or bad; with
  `P = 67,583` by no good prime at all. At such ratios only the large bad primes or a global obstruction can
  exclude that tuple. So a proof that a good prime kills every tuple left by the bad primes cannot use congruence
  conditions at good primes alone: on this family it would have to show that a bad prime above `P` kills the tuple.
- The model (§4) puts the first non-degenerate ratio with a tuple that is locally soluble everywhere at `m` between
  about `3·10⁵` and `4·10⁶` in a complete enumeration. All computed ranges are far below that, and their emptiness is
  what the model predicts whether or not such tuples exist. No such tuple was constructed here (§3.3).

## 1. The curve behind a good-prime kill (genus re-derived: proved by Riemann–Hurwitz; the consequence: quoted)

- **Four forms.** `C: F_j(u, v) = s_j²` (`j = 0, 8, L, U`) is a `(ℤ/2)⁴`-cover of `ℙ¹` branched over the 8 roots of
  the four quadratics; over a branch point there are 8 points of index 2. `2g − 2 = 16·(−2) + 8·8 = 32`: **g = 17**.
- **The tuple cover.** `D_τ: γ_j(u, v) = d_j z_j²`, `z_j ∈ ℚ(i)` (weights 2, 2, 1; two rational equations per
  form). Over `ℚ̄` these are 8 equations `ℓ_k(u, v) = c_k w_k²`, one for each of the 8 linear forms `γ_j, γ̄_j`; the
  sign changes of the `w_k` modulo the common sign give the group `(ℤ/2)⁷` over `ℙ¹`. So `D_τ → ℙ¹` has degree 128,
  `D_τ → C` (`s_j = d_j z_j z̄_j`) has degree `8 = 2³` (**k = 3**) and is unramified:
  `2G − 2 = 128·(−2) + 8·64 = 256 = 8·32`, **G = 129**. The twist depends on `τ` modulo a common rational factor
  (`(u, v) ↦ (cu, cv)`), three classes, as it must for `k = 3`. This is the curve of `experiments/census_extended/phantoms_and_survivor_hunt/h3/NOTES.md`
  (review z8); the coordinator's brief left `k` and `G` open.
- **Five forms.** `C₅` has `2g − 2 = 32·(−2) + 10·16 = 96`, g = 49. The tuple cover is a `(ℤ/2)⁹`-cover of `ℙ¹`
  branched at 10 points: degree 512, degree 16 over `C₅` (k = 4), `2G − 2 = −1024 + 10·256 = 1536`, **G = 769**.
  (Not checked against any code; no five-form local tables exist.)
- **The window (quoted; the smooth model by review z29).** At a good `p ≡ 1 (mod 4)`, `τ` is locally soluble iff
  `D_τ` or its twist by a non-square unit of `ℤ_p` has an `F_p`-point; points over the branch points count (near a
  zero of one component that component can be given any class, as `good_model.py` does). `D_τ` is the complete
  intersection of six diagonal quadrics `c_k w_k² = a_k c_1 w_1² + b_k c_2 w_2²` in `ℙ⁷`, smooth when `p` is odd, the
  `d_j` are units and the eight branch points are distinct modulo `p` (that is, `p` good). Hasse–Weil gives an
  `F_p`-point off the `8·64` points over the branch points when `(p − 511)² > 66,564·p`, i.e. for every integer
  `p ≥ 67,583` (and an `F_p`-point at all for `p ≥ 66,562`). At a good `p ≡ 3 (mod 4)` every tuple has the same label and the test is "`C` has a point with
  all `F_j ≠ 0`": genus 17, always true for `p ≥ 1154` and for `p ≡ 3 (mod 8)`. For five forms the analogous
  threshold is 2,370,560 (from `4G² = 2,365,444`; computed exactly by review z29).
- The primes 5 and 13 are never good (no good residue). The coordinator's "no good prime above `4G²` can kill" is
  right with `G = 129`.

## 2. The model against the data (computed; the symmetry: proved and machine-checked)

**2.1 Count per point (correction to the brief).** At a good `p ≡ 1 (mod 4)` a point `t ∈ ℙ¹(F_p)` gives a label
vector `e ∈ F₂⁴` when the two components of each `γ_j(t)` have the same class (4 conditions), and `e` is defined
modulo `1111` (the common unit of `ℤ_p`). So a given label class is hit with probability `2/256 = 1/128` per point
(not `1/256`): `#D_τ(F_p) ≈ p + 1` and the fibres have 128 points.

**2.2 A Klein four-group (proved; checked on 1,416 of 1,416 distinct allowed sets, all good residues, `p < 1300`).**
`(u, v) ↦ (v, u)` and `(u, v) ↦ (−u, v)` preserve the fibre:

    γ0(v, u) = i·γ8(u, v),   γ8(v, u) = −i·γ0(u, v),   γL(v, u) = −conj γL(u, v),   γU(v, u) = −conj γU(u, v),
    γ0(−u, v) = conj γ0(u, v),   γ8(−u, v) = conj γ8(u, v),   γL(−u, v) = −i·conj γU(u, v),   γU(−u, v) = −i·conj γL(u, v)

(expand; conjugation swaps the two components, which have equal classes at an allowed point; `−1` is a square;
the class of `i` is trivial iff `p ≡ 1 (mod 8)`). With `c = 1` if `p ≡ 5 (mod 8)` and `0` otherwise, the labels move by

    σ₁: (e0, e8, eL, eU) ↦ (e8 + c, e0 + c, eL, eU),      σ₂: (e0, e8, eL, eU) ↦ (e0, e8, eU + c, eL + c).

Modulo `1111`, **every** label class is fixed by a non-trivial element: with `a = e0 + e8 + c`, `b = eL + eU + c`,
the stabiliser is the whole group for `(a, b) = (0, 0)` (4 of the 16 vectors) and has order 2 otherwise. So points
with a given label come in orbits of 2 or 4, and the expected number of independent chances is `(p+1)/256` for 12
vectors and `(p+1)/512` for 4. On average the rate is `0.75/256 + 0.25/512 = 1/293` (review z29), close to the coordinator's `1/256`.

**2.3 The numbers** (`good_model.txt`; my own enumeration of `ℙ¹(F_p)`, no shared code with `exact_local.py`).
`s_p` = mean fraction of the 16 vectors allowed, over all good residues `m/n mod p`.

| p | 17 | 29 | 37 | 41 | 53 | 61 | 97 | 137 | 193 | 313 | 509 | 809 | 1153 | 2017 (sample) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| loss `1 − s_p`, computed | .833 | .708 | .625 | .736 | .625 | .521 | .446 | .451 | .356 | .248 | .097 | .037 | .024 | .003 |
| model A `exp(−(p+1)/256)` | .932 | .889 | .862 | .849 | .810 | .785 | .682 | .583 | .469 | .293 | .136 | .042 | .011 | .0004 |
| model B `exp(−(p+1)/128)` | .869 | .791 | .743 | .720 | .656 | .616 | .465 | .340 | .220 | .086 | .019 | .002 | .0001 | 0 |
| model C (orbits of 2 and 4) | .940 | .903 | .879 | .867 | .832 | .810 | .718 | .628 | .523 | .355 | .195 | .083 | .035 | .005 |

- Agreement with the repository: for `17 ≤ p ≤ 1153` my tables have 49,764 good residues, 17,224 that lose a vector,
  36 empty sets, the last at 137: exactly the counts of `phantoms_and_survivor_hunt/h3`. On 120 ratios and 1,076 residual tuples the
  repository's `exact_local.allowed_at` and my enumeration agree on 27,266 of 27,266 (tuple, prime) decisions
  (`good_direct.txt`).
- The 4 vectors fixed by the whole Klein group are lost five times as often as the others for `400 < p < 1300`
  (mean loss .124 against .022, .024, .024): the symmetry is what keeps kills alive up to a few thousand (an interpretation consistent with the 5:1 loss ratio,
  not a computation; review z29).
- No Poisson model fits the small primes: C overestimates the loss at every listed prime and A at most primes below
  800 (A underestimates it at 617, 1069, 1153 and 2017); B overestimates it at 17, 29, 37, 53, 61 and 97 and
  underestimates it at 41, 73, 89 and from 101 on. Product of `s_p` over
  `p ≡ 1 (4)`, `17 ≤ p < 6100`: computed `10^−10.3`; A `10^−14.8`, B `10^−7.1`, C `10^−18.0`. The brief's `10^−17`
  is seven orders too small. Only 120 residues were sampled for `1300 < p < 6100`; above 1000 the product
  contributes `10^−0.25`, above 6100 nothing visible (model C: `< 10^−4` in the exponent).
- **Residual tuples are killed less often than random labels**: 9,672 of 27,266 cases, where `s_p` predicts 12,250
  (ratio 0.79; cause not investigated). Of the 1,076 tuples, 436 survive the good primes to 29, 164 to 41, 48 to 61,
  0 to 101; the product model predicts 253, 46, 9.7, 0.6.
- G2 kill sets (`g2_dist.txt`; irredundant sets, so these are the primes needed, not all primes that kill): 836 of
  8,739 ratios need a good prime; smallest good prime needed: 17 (74), 29 (420), 37 (135), 41 (87), then 53 to 173
  (120); largest: at most 41 for 651, at most 101 for 821, at most 181 for all. No good prime `≡ 3 (mod 4)` occurs.
- `p ≡ 3 (mod 4)`: the model `(15/16)^(p+1)` has the wrong shape. No kill at `p ≡ 3 (mod 8)`; `p = 7` kills every
  good residue (4 of 4); kills at 23 (8 of 20), 31 (16 of 28), 47, 79, 103, 127, 151 and none from 167 to 1199
  (as review z8). These kills are of the ratio, not of a tuple.

## 3. No finite covering

### 3.1 Proposition N (proved, except part (c), which quotes Hasse–Weil and Hensel as in §1)

Let `τ⁺ = (2, 1, 1, 7)` and `τ⁻ = (2, 1, 14, 2)` (the tuples of `t = 1` and `t = −1` at the ratio `4:3`, as
`tuple_descent.magic(4, 3)` computes them). Let `P ≥ 7` and `M_P = 2³·5³·7²·∏_{p ≤ P, p ∤ 70} p`.

(a) If `(m, n) ≡ (4, 3) (mod M_P)`, `m > n > 0` coprime, then `τ⁺` and `τ⁻` are admissible tuples of the ratio `m:n`
(supports) and are locally soluble at **every** prime `p ≤ P`, good or bad.

(b) There are infinitely many such ratios with `m² + n²` neither a square nor twice a square.

(c) If `P ≥ 67,583`, then at such a ratio no good prime kills `τ⁺` or `τ⁻`: they can be excluded only at the bad
primes above `P` (primes of `mn(m² − n²)(m² + n²)(m⁸ + 14m⁴n⁴ + n⁸)`), or by a global obstruction.

*Proof.* (a) Supports: `2` is always allowed and `7 | m + n`. Take `(u, v) = (1, 1)`, a primitive point of `ℤ_p²`:

    γ0 = m + in,    γ8 = −i(m + in),    γL = 2i(m − n),    γU = 2i(m + n).

For each `j` put `ρ_j = γ_j(m, n; 1, 1)/γ_j(4, 3; 1, 1)`: `ρ_L = m − n`, `ρ_U = (m + n)/7`,
`ρ_0 = ρ_8 = (m + in)/(4 + 3i) = 1 + ((m − 4) + i(n − 3))(4 − 3i)/25`. Under the congruence: for `p ∤ 70`, every
`ρ_j ∈ 1 + p·(ℤ_p ⊗ ℤ[i])`; for `p = 5`, `ρ_0 ∈ 1 + 5·ℤ_5[i]` (the `5³` absorbs the 25) and `ρ_L, ρ_U ≡ 1 (mod 5)`;
for `p = 7`, `ρ_U = (m + n)/7 ≡ 1 (mod 7)`; for `p = 2`, every `ρ_j ∈ 1 + 8ℤ_2[i]` (`7 ≡ −1`: `(m + n)/7 ≡ 1 mod 8`).
An element of `1 + p·ℤ_p ⊗ ℤ[i]` (`p` odd) or of `1 + 8ℤ_2[i]` is a square (Hensel; for 2: `|8x| < |2|²`). As
`d_j·γ_j(4, 3; 1, 1)` is a square in `ℚ(i)`, `d_j·γ_j(m, n; 1, 1)` is a square in `ℚ_p ⊗ ℚ(i)`. For `τ⁻` take
`(u, v) = (−1, 1)`: `γ0 = m − in`, `γ8 = i(m − in)`, `γL = −2(m + n)`, `γU = −2(m − n)`, the same quotients up to
conjugation.
(b) `m` is even and `n` odd, so `2(m² + n²) ≡ 2 (mod 4)` is not a square. Fix a prime `ℓ ≡ 3 (mod 4)`, `ℓ > P`, and a
class of `(m, n)` modulo `ℓ` with `m² + n²` a non-residue (the form `x² + y²` takes every value modulo such `ℓ`).
The classes modulo `ℓ·M_P` so defined contain infinitely many coprime pairs `m > n > 0` (the class is not
`≡ (0, 0)` at any prime of `ℓM_P`, so it has a positive density of coprime pairs; review z29). (`7²` is used only to
make `7 ‖ m + n`; at `7 ≡ 3 (mod 4)` every rational unit is a square in `ℚ_7(i)`.)
(c) By (a) no prime up to `P` excludes; a good prime above `P ≥ 67,583` does not exclude any tuple of `p`-adic units
(§1, quoted); and the entries of `τ^±` are units at every prime above 7. ∎

*Checked* (`crt_check.txt`): with `P = 61` (`M` has 26 digits) and 20 non-degenerate ratios `(4, 3) + M(a, b)`, the
repository's local code allows both tuples at all 18 primes up to 61: 720 of 720 cases. The good primes
`p ≡ 1 (4)` in `(61, 3000)` then kill each tuple at 8 to 21 primes (mean 16.4), first at 73 (20 cases), 89 (16),
101 (2), 173 (2): above `P` the ratio behaves as a random one.

The same proof works for any degenerate base ratio and for the five-form problem (`γ4(1, 1) = 2i(m + in)`, the
quotient is `ρ_0`); the threshold in (c) is then that of `G = 769`. Not written out.

*Prior art (run 16, review z44; docs/NOVELTY.md C4):* the principle behind Proposition N (a) — near a rational point with all
forms non-zero squares every finite set of local conditions leaves infinite progressions — is stated, with an argument, in the Kepler71
notes (unrefereed; described as AI-written), `bridge/qc40/MIXED_GENUS2_BRIDGE_2026-09-12.md` §1 (public by 26 September 2026), for another system.

### 3.2 What it does and does not show

- It shows: no finite set of local conditions, at good or bad primes, kills `τ^±` at every ratio of the family;
  above 67,583 no good prime kills them at all. So "at every non-degenerate ratio every tuple left by the bad primes
  is killed at a good prime", if true, implies that on this family `τ^±` is killed at a bad prime above `P`, and a
  proof of it must show that. For each `P` the ratios of (b) are a set of positive density in which the first
  `π(P)` primes are useless against `τ^±`.
- It does not show that a tuple survives *all* primes. At a ratio of (c) the tuple must still pass the large bad
  primes. Each one imposes conditions of Legendre type (for a prime `q ≡ 1 (4)`, `q ‖ m`, at unit points:
  `γU ≡ −γL (mod q)`, so `(dL·dU / q) = 1`, here `(7/q) = 1` for both tuples; checked by review z29 at
  `q = 13, 17, 29, 37, 41`; for `q ≡ 1 (4)`, `(7/q) = (q/7)`, and the congruence fixes `m mod 49`, so these symbols
  are linked by reciprocity over the primes of `m`, which was not examined; the first draft's `(14/q)` was wrong at
  `q ≡ 5 (mod 8)`), so `τ⁺` passes all of them with a
  probability of the order `2^−k`, `k` the number of large bad primes: small and, in the model, positive. Whether
  a reciprocity law links these conditions was not examined.

### 3.3 Search for an actual everywhere locally soluble tuple at a non-degenerate ratio: not found, not feasible this way

- Proposition N with `P = 67,583` needs `m, n` of about 29,000 digits; certifying the bad primes needs the
  factorisation of an octic of about 234,000 digits. Not feasible.
- With small `P` the good primes above `P` must be passed by chance: probability `10^−6.2` for `P = 100`, `10^−3.6`
  for `P = 200`, `10^−1.6` for `P = 400` (computed products of `s_p`), while `M_P` then has 40, 85 and 164 digits and
  the octic eight times as many: not factorable.
- A feasible design, **not run**: fix a tuple with entries in `{1, 2, 7, 14}`; for each good prime
  `p ≡ 1 (4)` keep only the residues `m/n mod p` whose allowed set contains the tuple's label (a table from
  `good_model.allowed_masks`), sieve the ratios `m ≤ 10⁷` through the primes 17 to about 400 (a fraction `10^−8.7`
  to `10^−10` survives: thousands of ratios), then run the repository's exact local test at every bad prime
  (octics of at most 56 digits). This replaces the factor `Π s_p` of §4 by enumeration; what remains is the
  bad-prime probability of the fixed tuple, which was not measured.
- So the question "is there a non-degenerate ratio with an everywhere locally soluble tuple" is **open here**. At
  degenerate ratios such tuples beyond the trivial ones are known (the phantoms of `phantoms_and_survivor_hunt/h1`, 7 ratios in
  20,009). The ten pairings were therefore applied to no new object.

## 4. Heuristic count (heuristic; inputs computed)

- Density of residual tuples (tuples left by all bad primes): 2,807 of 205,172,879 ratios with
  `15000 < m ≤ 30000` need a good prime (LEDGER), the same fraction as for `m ≤ 15000` (937 ratios); 7.5 tuples per
  such ratio (G2). So `ρ ≈ 1.0·10^−4` residual tuples per ratio, with no visible trend in height in the fraction of ratios (tuples per ratio: 5.9 for `m ≤ 5000`, 7.5 for
  `5000 < m ≤ 15000`; review z29).
- Probability `Π` that a residual tuple passes every good prime: product over `p ≡ 1 (4)` of
  `1 − g_p(1 − s_p)`, `g_p` the fraction of residues at which `p` is good: `2.2·10^−9`; with the observed factor 0.79
  on the kill rates: `3.6·10^−7`.
- Expected number of everywhere locally soluble (ratio, tuple) pairs with `m ≤ H`: `(3/π²)·H²·ρ·Π`, that is
  `7·10^−14·H²` to `1.1·10^−11·H²`. Expectation 1 at `H ≈ 3.8·10⁶` (uncalibrated) or `3·10⁵` (calibrated).
- Against the computed ranges: all ratios `m ≤ 30000`: expected `6·10^−5` to `10^−2`; the 340,000 random ratios to
  `10⁹` and the 2,131 hunted ratios: below `10^−3`. Finding none is what the model predicts (expected number below
  `10^−2`), so under the model it carries little evidence for or against a law.
- Caveats: independence of primes is assumed; the 0.79 is measured on 120 ratios only; the degenerate ratios show
  that special residues change everything (Proposition N); a locally soluble tuple is not a solution (it would be
  a candidate failure of the Hasse principle on `D_τ`, to be tested with the ten pairings). `ρ` is measured after the class criterion of
  `COMPLETE.md` §7, which already uses good primes, and `Π` then charges the full good-prime kill rate again, so the
  uncalibrated figure is too small and the calibrated one the more relevant (review z29). The model says nothing
  about the weak form itself.

## 5. The 25 uncovered ratios, 8 of them with five-form tuples (computed; `uncovered25.txt`)

The 25 tier-A passers `m ≤ 5000` not covered by E or G that keep a residual four-form tuple (136 tuples), 8 of them
with five-form tuples (56). The list has one line per ratio and one per tuple. Per distinct case: 16 partner
classes (9 pairs and 7 single ratios); the 136 four-form tuples are 80 up to the partner map; the 8 ratios with
five-form tuples are 4 partner pairs (56 tuples, 28 up to the map).

- **What kills.** Bad primes: none, by definition. Good primes: every one of the 136 tuples is killed by a good
  prime below 200, the first being 17 (78 tuples), 29 (38) or 37 (20); each tuple is killed by 5 to 15 of the good
  primes `p ≡ 1 (4)` below 200. Pairings (stored run of another sub-agent's `five_form_pairing/run5.py`): all 136
  are killed on `E_mix` under at least one of its four class maps (94 under all four and on no other curve); 36 are
  also killed on `E_08` or `E_LU` by the full Cassels–Tate pairing; all 56 five-form tuples are killed on a centre
  curve (40 on all four maps).
- **Which criterion nearly applies.** Column "Cand, in radical" for the ratio and the partner. E nearly applies
  (`|Cand| = 1` on a side) at 13 of the 25, on both sides at (3887,3512); that candidate lies in the radical of `Θ`.
  G nearly applies (exactly one candidate in the radical on some side) at 21 of the 25. The other four,
  (2632,727), (3359,1905), (4424,115), (4539,4309) (two partner pairs), have 2 or 4 candidates in the radical on both sides; the first
  two are a partner pair and carry 32 four-form and 16 five-form tuples each.
- **A further law.** The data point at one: since every one of the 136 tuples dies on `E_mix`, the analogue of
  Theorem G on the mixed curve (candidate set for `κ·d_j·d_k` from the local laws, radical of the isogeny part of
  the pairing on `E_mix`) might cover all 25 if it can be stated; that is not assured, since on `E_08`, `E_LU` the isogeny part captures fewer
  kills than the full pairing (13 of the 25 ratios); round 7 (C7) stopped at the closed formula on the
  mixed curve, and nothing was added here. The elementary alternative is a good-prime law: "for `p = 17, 29, 37`
  the residue `m/n mod p` and the Legendre symbols of `τ` decide", which is a table (`h3_tables.json`), not a theorem.
- The 36 kills on `E_08`/`E_LU` show that G (isogeny part of the pairing only) is weaker than the full pairing on the
  same curve at 13 of the 25 ratios.

## 6. Not done

- No everywhere locally soluble tuple at a non-degenerate ratio was constructed, and the sieve of §3.3 was not run.
- The bad-prime conditions of a fixed tuple (the `2^−k` of §3.2) were not measured.
- The cause of the factor 0.79 was not investigated; `s_p` above 1300 is sampled (120 residues per prime).
- The five-form cover (G = 769) has no tables; its window was not computed.
- Hasse–Weil and Hensel on `D_τ` are quoted; the smooth model at good primes is sketched by review z29 (§1 above),
  not written out in full.
- The pairing data of §5 were produced by running another sub-agent's script; only the residual tuples were
  recomputed here.
