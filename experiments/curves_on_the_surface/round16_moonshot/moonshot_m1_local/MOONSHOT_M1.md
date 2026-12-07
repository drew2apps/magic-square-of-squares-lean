# MOONSHOT M1: "Theorem LG-all" fails its kill test; what is true instead

Written by an AI model, not read by a person. Sub-agent `m1`, round 16, 29 November 2026. Tier D (experiment) with
written proofs (tier C; read by no person and by no reviewer). No census count changes; no existing file was edited;
nothing was sent or published; no novelty or priority is claimed (section 9).

**Kill-test verdict (the lane is killed in the form given, and is restated in section 8).**
The kill test was: a non-exceptional ratio with a non-empty descent set. "Descent set" can mean three objects (section 1).

- **(a) the single class `d` (the set `S(m, n)` of `COMPLETE.md` section 7): killed outright, unconditionally.**
  `S(m, n)` is non-empty at 997 off-locus ratios with `m ≤ 5000` (the repository's count). Ten of them are re-verified
  here four ways, with an explicit local point of class `d` at every relevant prime (M1-A; the first is `(291, 224)`,
  `d = 1442`).
- **(b) the four-class tuple set: killed conditionally on Schinzel's Hypothesis H** (Theorem LG-H of round 13, reviewed
  by z48; generalised here to every degenerate base ratio, Theorem M1-H). No explicit ratio is known. The lattice sieve
  for `τ^±` was extended here from `3·10⁸` to `4·10⁸`: one more survivor of the 187 table primes, `(376037264, 192464677)`,
  which fails at exactly one bad prime (`125221 | n`) and one good prime (1949). So still no explicit kill.
- **(c) the five-form, five-class tuple set: killed conditionally on Hypothesis H** (Theorem M1-H, proved here in full
  for five forms; the fifth form changes two of the bad-prime conditions, M1-C5, but not the conclusion). An explicit
  instance is beyond any search: the model puts the first one near `m ≈ 10¹⁹` (M1-D2).

So "LG-all" cannot be proved by any local argument unless Hypothesis H fails for six explicit polynomials; it is false for
(a). What survives is in section 7: the ratio-level laws (99.08 per cent of the ratios with `m ≤ 5000`, every one a
congruence), one exact consequence of them (M1-7: a non-empty set forces `7 | mn(m² − n²)`), density-zero
statements, and the need for a global (second-descent) argument at the sparse set of everywhere locally soluble tuples.

Status words: **proved** = written out here step by step (dependencies named); **proved given X**; **computed** = by a
script here, exact, with counts; **tested on N** = experiment; **quoted**; **heuristic**; **conjecture**; **obstacle**.

| statement | content | status |
|---|---|---|
| M1-1 | the three meanings of "descent set"; `T5 → T4 → S` | proved (bookkeeping) |
| M1-X | unit points for `r` linear forms, `r = 4, 6, 8, 10`: genus 1, 17, 129, 769; bounds 29, 1340, 67,583, 2,370,560 | proved given Weil's bound |
| M1-N | lifting near any degenerate ratio, all five forms, every prime | proved |
| M1-B | at a bad prime `q ≡ 1 (mod 8)`, `q ≥ 1361`, a tuple of squares mod `q` is locally soluble (five forms) | proved given M1-X and the PARI computation of LG-6 (octic primes) |
| M1-H | infinitely many off-locus ratios with a five-class tuple (hence a four-class tuple, hence a class) passing every prime | proved given Schinzel's Hypothesis H (and the two items above) |
| M1-C5 | closed forms for `τ5^±` at bad primes | sufficiency proved for `q ≥ 1361`; necessity proved at the pair conditions listed; tested on 4,120 cases |
| M1-U | no finite set of primes, no congruence on `(m, n)`, no reciprocity product can prove LG-all | proved (U1, U2); U3 is an implication |
| M1-Z | for a fixed tuple the set of ratios where it passes everywhere has density 0 | proved given Theorem C's row at 2 |
| M1-A | (a) is false: 10 explicit ratios, four ways | computed |
| M1-D1, D2 | expected counts: four classes `5.7·10⁻²⁰·H²`, five classes `≈ 5·10⁻³⁹·H²` (tuples of (4,3)) | heuristic, inputs computed |
| M1-S1 | no non-degenerate ratio with `m ≤ 4·10⁸` has `τ^±` passing every prime | computed, conditional on LL-2, LL-5, LL-7 as in LG.md 11 |
| M1-7 | a ratio with a 7-adic point of the four forms has `7 | mn(m² − n²)` | proved (finite check; = rows E at 7 of Theorem C′) |
| M1-E′ | an odd prime `q ≡ ±3 (mod 8)` of `mn(m² − n²)` divides no entry of a tuple that is locally soluble at `q` | proved for `q | m`; other positions by the symmetries of `COMPLETE.md` §4; tested on 240 |
| M1-P | the partial case of the task: all odd primes of `mn(m² − n²)` `≡ ±3 (mod 8)` ⟹ every set is empty | proved (by M1-7: no 7-adic point) |
| M1-R | first obstruction of the ratio, all 7,600,457 coprime ratios `m ≤ 5000` | computed |
| M1-Q | does a second descent kill the tuples of M1-H uniformly? | open; obstacle named |

Notation: `m > n > 0` coprime, `S = m² + n²`, `Q1 = m⁴ − 2m³n + 2m²n² + 2mn³ + n⁴`, `Q2 = Q1 + 4mn(m² − n²)`,
`Q1Q2 = m⁸ + 14m⁴n⁴ + n⁸ = W`. The five Gaussian linear forms (conventions of `tuple_descent.py`, `z16_five.py`):

    γ0 = mv + i·nu,   γ8 = nv − i·mu,   γL = (m+n)(u−v) + i(m−n)(u+v),   γU = (m−n)(u−v) + i(m+n)(u+v),
    γ4 = (1+i)(m+in)(u+iv),      norms F0, F8, GL, GU, F4 = 2S(u² + v²).

With `α = (1+i)(u+iv)`: `γL = mα + nᾱ`, `γU = mα − nᾱ`, `γ4 = (m+in)α`. The exceptional locus: `S` a square (degenerate
points `(u, v) = (1, ±1)`) or twice a square (`(0, 1), (1, 0)`). The six factors `m, n, m − n, m + n, S, Q1Q2` are
pairwise coprime away from 2, and `gcd(Q1, Q2)` is a power of 2 (`Q2 − Q1 = 4mn(m² − n²)`); a prime is *bad* if it
divides `2mn(m² − n²)S·Q1Q2`.

## 1. What "class" and "descent set" can mean (M1-1)

A tuple `τ = (d_j)` of squarefree positive integers, one for each form used, is **locally soluble at `p`** (for the
ratio `m : n`) if some primitive `(u, v) ∈ ℤ_p²` makes every `d_j·γ_j(u, v)` a non-zero square in `ℚ_p ⊗ ℚ(i)`.

- **(c) `T5(m, n)`**: the 5-tuples `(d0, d8, dL, dU, d4)` locally soluble at every prime. This is the five-form set of
  `z16_five.py` and (in another normalisation: the class of `u + iv` in `ℚ(i)^×/□`, which is that of `2S·d4·(1 − i)(m − in)`) the set of `scripts/census/gauss_descent/` ("five classes in `ℚ(i)`"). `d4` is supported on 2 and the
  primes of odd exponent in `S`; at such a prime `q` the two values `q ∤ d4`, `q | d4` are the two choices `π, π̄` of
  `GAUSS_DESCENT.md` §1 and force `u/v ≡ m/n` resp. `−m/n (mod q)` (proof of M1-B, case S).
- **(b) `T4(m, n)`**: the 4-tuples `(d0, d8, dL, dU)` locally soluble at every prime (`tuple_descent.py`; it tests
  the bad primes of `mn(m² − n²)` and the primes to a bound, so its output contains `T4`).
- **(a) `S(m, n)`**: the squarefree `d > 0` that are the class of a point of `X_p` at every prime (`COMPLETE.md` §1, §7;
  class `Γ_p = ℚ_p^×/⟨−1, □⟩`; the criterion computes it by linear algebra over `𝔽₂`).

**M1-1 (proved).** Dropping `d4` maps `T5 → T4`; `(d0, d8, dL, dU) ↦ sqf(d0·d8·dL·dU)` maps `T4 → S(m, n)`. A rational
solution of the five forms gives an element of `T5`; of the four forms, of `T4`.
*Proof.* The first map is clear. For the second: if `d_jγ_j(u, v)` are squares, the norms `N(γ_j) = F_j` are squares in
`ℚ_p` (norm of a square, divided by `d_j²`), so `(u, v) ∈ X_p`; the eight products of `COMPLETE.md` are
`Q_f = γ0·γ8^{(±)}·γL^{(±)}·γU^{(±)}` up to conjugation (`α8 = γ̄8`), and `d·Q_f = ∏ (d_jγ_j^{(±)})` times a rational
square; the conjugate of a square is a square. So `d` is the class of `(u, v)` (Lemma 1 of `COMPLETE.md`). The last
sentence is Lemma S1 of `LAST_PAIR.md` §11 for each form. ∎

**The 484 classes** are a fourth, coarser object: residue classes `m/n mod p` at 34 primes (7 to 607) at which the five
*norms* are never all squares modulo `p`: an obstruction of the ratio in which no class appears (`G1_FULL_SYSTEM.md`
Result 1; re-derived here at nine primes, `m1_density.txt` part 1: 4, 8, 8, 16, 8, 24, 8, 24, 28 as in Result 1b).

**What is known empirically (quoted, with the file).**

| object | off the locus | source |
|---|---|---|
| ratio level, four forms | `m ≤ 5000`: 7,530,318 of 7,600,457 coprime ratios have no point at some prime; 68,616 off-locus ratios have points everywhere (recomputed here, M1-R) | `COMPLETE.md` §7 test 3, 5 |
| (a) `S(m, n)` | non-empty at 997 of those 68,616 (1.45 %); 3,216 and 5,523 more to 10,000 and 15,000 (1.53, 1.57 %); 30,434 in `15000 < m ≤ 30000`: **no decline** | `COMPLETE.md` §7; `LEDGER.md` |
| (b) `T4` | empty for every off-locus ratio with `m ≤ 30,000` (bad primes and good primes `≤ 229`), for 2,131 hunted ratios to `2³⁷`, 1,548 designed ratios, 339,997 random ratios to `10⁹` (as quoted in the task); for `τ^±` alone to `3·10⁸` (LG.md 11), here to `4·10⁸` | `COMPLETE.md` §7 tests 4, 7; `LEDGER.md`; `designed_survivor_hunt/i1` |
| (c) `T5` | empty wherever `T4` is; the five-form descent was run to `m ≤ 5000` on the ratios avoiding the 484 classes | `GAUSS_DESCENT.md` §3 |

## 2. Three lemmas

**Lemma M1-X (unit points; proved given Weil's bound for smooth projective curves).** Let `q` be an odd prime,
`r ∈ {4, 6, 8, 10}`, `ℓ_1, …, ℓ_r` linear forms over `𝔽_q` with `r` distinct roots in `ℙ¹(𝔽_q)`, `c_k ∈ 𝔽_q^×`. If
`q ≥ B_r`, where `B_4 = 29, B_6 = 1340, B_8 = 67,583, B_10 = 2,370,560`, there is `(u, v) ∈ 𝔽_q²` with every
`c_kℓ_k(u, v)` a non-zero square.
*Proof.* `ℓ_1, ℓ_2` are independent, so `ℓ_k = a_kℓ_1 + b_kℓ_2` with `a_kb_k ≠ 0` and the `(a_k : b_k)` distinct
(`k ≥ 3`). Let `X ⊂ ℙ^{r−1}` be `w_k² = a_k'w_1² + b_k'w_2²` (`k = 3..r`, `a_k' = a_kc_k/c_1`, `b_k' = b_kc_k/c_2`):
the curve `c_kℓ_k(u, v) = w_k²` (`k = 1..r`). At a point of `X` at most one `w_k` vanishes (two would give two roots at one `(u : v)`,
or `u = v = 0` and then all `w_k = 0`). The Jacobian matrix has rows `(2a_k'w_1, 2b_k'w_2, 0, …, −2w_k, …)`; if no
`w_k` (`k ≥ 3`) vanishes the columns `3..r` give a non-zero minor, and if `w_{k₀} = 0` (`k₀ ≥ 3`) then `w_1 ≠ 0` and
column 1 replaces column `k₀`. So the `r − 2` quadrics meet transversally at every point: `X` is a smooth complete
intersection of dimension 1, hence connected, hence geometrically irreducible. `X → ℙ¹`, `w ↦ (u : v)` has degree `2^{r−1}` and over each of the `r` roots `2^{r−2}` points
of index 2: `2g − 2 = −2^r + r·2^{r−2}`, `g = 1 + 2^{r−3}(r − 4)`: **1, 17, 129, 769**. Weil: `#X(𝔽_q) ≥ q + 1 − 2g√q`;
at most `r·2^{r−2}` points have some `w_k = 0`; `q + 1 − 2g√q > r·2^{r−2}` for `q ≥ B_r` (`m1_family.txt` part 1). A
point with all `w_k ≠ 0` gives `(u, v) ≠ (0, 0)` from `w_1², w_2²`. ∎
(`r = 4` is Lemma LG-X; `r = 8` is the window 67,583 of `GOOD_PRIME.md` §1; `r = 10` is the threshold 2,370,560 that
review z29 computed for the five-form cover `D_τ` of genus 769, here with its proof. For the five *norms* at a prime
`p ≡ 3 (mod 4)` the curve `s_j² = F_j(u, v)` has genus 49 and a point for `p ≥ 9613`, quoted from `G1_FULL_SYSTEM.md`
Result 1; its `𝔽_p`-points have all `s_j ≠ 0` because a norm form has no root over `𝔽_p`.)

**Lemma M1-N (lifting near a degenerate ratio; proved).** Let `(m0, n0)` be a degenerate ratio, `(u0, v0)` one of its
degenerate points, `N_j = N(γ_j(m0, n0; u0, v0))` (`j = 0, 8, L, U, 4`), `Φ = ∏ N_j`, and `τ0 = (d_j)` the classes of the
five values `γ_j(m0, n0; u0, v0)`. Then `Φ ≠ 0`, and for every prime `p`: if
`(m, n) ≡ (m0, n0) (mod p^{v_p(Φ)+1})` (for `p = 2`: `mod 2^{v_2(Φ)+3}`), then `τ0` is locally soluble at `p` for the
ratio `m : n`, with the point `(u0, v0)`.
*Proof.* At `(1, ±1)` the norms are `S0, S0, 4(m0 ∓ n0)², 4(m0 ± n0)², 4S0`; at `(0, 1)`, `(1, 0)` they are
`m0², n0², 2S0, 2S0, 2S0` (in some order): non-zero squares, so the classes exist (Lemma S1 of `LAST_PAIR.md`). Each
`γ_j` is linear in `(m, n)`, so with `Δ = (m − m0, n − n0)`

    ρ_j := γ_j(m, n; u0, v0) / γ_j(m0, n0; u0, v0) = 1 + γ_j(Δ; u0, v0)·conj(γ_j(m0, n0; u0, v0)) / N_j.

If `p^e | Δ` with `e > v_p(N_j)`, then `ρ_j ∈ 1 + p·(ℤ_p ⊗ ℤ[i])`; for `p = 2` and `e ≥ v_2(N_j) + 3`,
`ρ_j ∈ 1 + 8ℤ_2[i]`. Such an element is a square: for odd `p` by Hensel in `ℤ_p[i]` (unramified) or in each factor of
`ℤ_p × ℤ_p`; for `p = 2`, `ℤ_2[i]` has uniformiser `π = 1 + i`, `8 = π⁶` up to a unit and `|x − 1| < |2|²` suffices.
So `d_jγ_j(m, n; u0, v0) = (d_jγ_j(m0, n0; u0, v0))·ρ_j` is a non-zero square in `ℚ_p ⊗ ℚ(i)`. ∎
For `(4, 3)`: `τ0 = (2, 1, 1, 7; 2)` at `(1, 1)` and `(2, 1, 14, 2; 1)` at `(−1, 1)`: the tuples `τ^±` of Proposition N with
the fifth class added (`γ4(4, 3; 1, 1) = −6 + 8i = 2(1 + 2i)²`). This is Proposition N (a) for every base and for five
forms, with cruder exponents. *Computed* (`m1_five_check.txt` part A): 7 base ratios, 14 degenerate points, 6 ratios
each with `P = 47`: 6,300 of 6,300 values are local squares (own exact test), and the tuple is in the allowed set of
the repository's `exact_local` (five forms) in 180 of 180 (ratio, prime) cases.

**Lemma M1-B (bad primes `≡ 1 mod 8`; proved given M1-X and, for the octic primes, the PARI computation of LG-6).**
Let `q ≡ 1 (mod 8)` be a prime, `q ≥ 1361`, dividing one of `m, n, m − n, m + n, S, Q1Q2`; if `q | S` assume `v_q(S)` odd.
Let `τ = (d0, d8, dL, dU, d4)` have all entries prime to `q` and squares modulo `q`. Then `τ` is locally soluble at `q`.
(For four classes the same holds with `q ≥ 29`, without the assumption on `v_q(S)`.)
*Proof.* Fix `ι ∈ ℤ_q`, `ι² = −1`; the two components are `i ↦ sι`, `s = ±1`; `χ` is the Legendre symbol;
`χ(−1) = χ(2) = χ(ι) = 1`. Put `a_s = (1 + sι)(u + sιv)` (the components of `α`; those of `ᾱ` are `a_{−s}`). Then

    γ0^s = mv + sι·nu,   γ8^s = nv − sι·mu,   γL^s = m·a_s + n·a_{−s},   γU^s = m·a_s − n·a_{−s},   γ4^s = (m + sιn)·a_s.

Modulo `q` the ten components are constant multiples of few linear forms:

| `q` divides | the forms and the constants of the ten components | distinct forms |
|---|---|---|
| `n` | `γ0^±: m·v`; `γ8^±: ∓ιm·u`; `γL^s, γU^s, γ4^s: m·a_s` | `v, u, a_+, a_−` |
| `m` | `γ0^±: ±ιn·u`; `γ8^±: n·v`; `γL^s: n·a_{−s}`; `γU^s: −n·a_{−s}`; `γ4^s: sιn·a_s` | `u, v, a_+, a_−` |
| `m − n` | `γ0^s: sιn/(1 − sι)·a_{−s}`; `γ8^s: −sιn/(1 + sι)·a_s`; `γ4^s: n(1 + sι)·a_s`; `γL^±: n(a_+ + a_−)`; `γU^s: sn(a_+ − a_−)` | `a_+, a_−, u − v, u + v` |
| `m + n` | `γ0^s: sιn/(1 + sι)·a_s`; `γ8^s: sιn/(1 − sι)·a_{−s}`; `γ4^s: −n(1 − sι)·a_s`; `γL^s: −sn(a_+ − a_−)`; `γU^±: −n(a_+ + a_−)` | the same |

(`a_+ + a_− = 2(u − v)`, `a_+ − a_− = 2ι(u + v)`.) Inside each group the constants differ by factors `±1, ±ι, −2,
−2/ι` times squares (for instance at `q | m − n`: `n(1 + sι)·(1 + sι)/(−sιn) = −2`), all of `χ = 1`. The four forms have
four distinct roots (`0, ∞, ±ι`, resp. `±ι, ±1`). By M1-X (`r = 4`) there is `(u, v)` at which one component of each
group, times its `d_j`, is a non-zero square; then all ten `d_jγ_j^s` are non-zero squares modulo `q`, hence squares
in `ℤ_q` (Hensel), and `(u, v)` lifts to a primitive point.
*`q | Q1Q2`.* By LG-6 (LG.md §3, `lg_octic.py`: exact computation in `ℚ(ζ12)`, quoted) the eight components of
`γ0, γ8, γL, γU` are proportional modulo `q` in four pairs `ℓ_b ≡ λℓ_a` with `λ` or `2λ` the reduction of a square of
`ℚ(ζ12)`, so `χ(λ) = 1`. The two components of `γ4` have the roots `∓ι`, which differ from the four roots `±t0, ±1/t0`
of the pairs because `q ∤ 2mn(m⁴ − n⁴)` (the resultants of `F4` with the other forms are `4(m² − n²)²S²` and
`256m²n²S²`, `m1_family.txt` part 2). Six forms with six distinct roots: M1-X with `r = 6`, `q ≥ 1340`.
*`q | S`, `v_q(S) = e` odd.* Choose `ι` with `m ≡ ιn`; then `m + ιn ≡ 2ιn` is a unit and `v_q(m − ιn) = e`. Take `v` a
unit and `u = ιv + q·w`, `w` a unit to be chosen. Then `a_+ ≡ 2ι(1 + ι)v` and `a_− = (1 − ι)·q·w`, and modulo `q`

    γ0^± ≡ ιn(1 ± ι)v,   γ8^± ≡ n(1 ± ι)v,   γL^+ ≡ γU^+ ≡ −2n(1 + ι)v,   γL^- ≡ −γU^- ≡ 2ιn(1 + ι)v,   γ4^+ ≡ −4n(1 + ι)v,

nine units of class `χ(nv)·χ(1 ± ι)`; as `χ(1 + ι)χ(1 − ι) = χ(2) = 1` the two classes agree, and `v` with
`χ(v) = χ(n(1 + ι))` makes all nine `d_jγ_j^s` squares. The tenth is `d4γ4^- = d4·(m − ιn)(1 − ι)·q·w`, of even valuation
`e + 1`, and its unit part is a square for a suitable class of `w`. ∎
*Computed* (`m1_five_check.txt` part B): for all 129 primes `q ≡ 1 (mod 8)` below 4000 a witness exists modulo `q` in
each of the five kinds `m, n, m ± n, S` (the point `u = ιv` for `S`), and for the 61 of them `≡ 1 (mod 24)` at a root of
`Q1` and of `Q2`: no prime without a witness, also below the proved bound. Part D: at five primes from `4·10⁷` to
`10¹⁵`, `≡ 1` modulo `8·3·5·7·17·23·41`, the 14 degenerate tuples of seven base ratios are allowed by the repository's
`exact_local` (five forms) in all seven kinds: 490 of 490 cases.

## 3. Theorem M1-H

**Hypothesis H (Schinzel).** If `f_1, …, f_s ∈ ℤ[k]` are irreducible with positive leading coefficients and no prime
divides `∏ f_i(k)` for every `k`, then all `f_i(k)` are prime for infinitely many positive integers `k`.

**Setting.** `(m0, n0)` a degenerate ratio, `(u0, v0)` a degenerate point, `τ0` its five-class tuple, `Φ` as in M1-N,
`D0 = m0·n0·(m0² − n0²)·S0·Q1(m0, n0)·Q2(m0, n0)`, `P ≥ 2,370,560` a bound not smaller than any prime of `D0Φ`,
`N = 8·Φ·D0·∏_{p ≤ P} p`, `m = m0 + Nk`, `n = n0`, and

    f1 = m/m0,  f2 = (m − n0)/(m0 − n0),  f3 = (m + n0)/(m0 + n0),  f4 = (m² + n0²)/S0,
    f5 = Q1(m, n0)/Q1(m0, n0),  f6 = Q2(m, n0)/Q2(m0, n0).

**Theorem M1-H.**
(i) (**proved**) `f_1, …, f_6 ∈ ℤ[k]` are irreducible with positive leading coefficients and `f_i(0) = 1`; for every
`k`, `f_i(k) ≡ 1` modulo 8 and modulo every prime `≤ P`.
(ii) (**proved given** Weil's bound through M1-X and the genus-49 bound, and the PARI computation behind LG-6) If
`k ≥ 1` and `f_1(k), …, f_6(k)` are all prime, then `m : n0` is a coprime ratio off the exceptional locus and `τ0` is
locally soluble at **every** prime. So `T5(m, n0) ≠ ∅`, `T4(m, n0) ≠ ∅` and `S(m, n0) ≠ ∅`.
(iii) (**proved given Hypothesis H**) There are infinitely many such `k`, for each of the infinitely many degenerate
base ratios and each of its degenerate points.

*Proof.* (i) Each constant `c_i ∈ {m0, m0 − n0, m0 + n0, S0, Q1(m0, n0), Q2(m0, n0)}` divides `D0`, and the numerator
of `f_i` is `c_i + N·(…)`, so `f_i = 1 + (N/c_i)·k·(…)` has integer coefficients, `f_i(0) = 1`, and `N/c_i` is divisible
by 8 and by every prime `≤ P`. `f_1, f_2, f_3` are linear; `f_4` has no real root; `Q1(x, 1), Q2(x, 1)` are irreducible
(`m1_family.txt` part 2), and `x ↦ (m0 + Nk)/n0` preserves irreducibility. The product is 1 at `k = 0`: no fixed prime.
(ii) *Coprime, off the locus.* A prime of `n0` is `≤ P` and `m ≡ m0`; `S = S0·f4` with `f4` a prime `> P`, prime to
`2S0`, so `v_{f4}(S) = 1`: `S` is neither a square nor twice a square.
*Primes `p ≤ P`.* `v_p(N) ≥ v_p(Φ) + 1` (and `≥ v_2(Φ) + 3` for 2): M1-N.
*Good primes `p > P`.* The entries of `τ0` divide `2Φ`, so they are units at `p`. If `p ≡ 1 (mod 4)` the ten components
are linear forms over `𝔽_p` with ten distinct roots (the discriminant of `F0F8GLGUF4` has only the factors
`2, m, n, m ± n, S, Q1, Q2`: `m1_family.txt` part 2); M1-X with `r = 10` and `p ≥ 2,370,560` gives a point at which all
`d_jγ_j^±` are non-zero squares modulo `p`; Hensel. If `p ≡ 3 (mod 4)`: `ℚ_p(i)` is unramified, rational units are
squares in it, and a unit of `ℤ_p[i]` is a square iff its norm is a square modulo `p`; so it suffices that the five
norms be non-zero squares at some `(u, v)` modulo `p`: the genus-49 curve has an `𝔽_p`-point for `p ≥ 9613`.
*Bad primes `p > P`.* `mn(m² − n²)S·Q1Q2 = m0f1 · n0 · (m0 − n0)f2 · (m0 + n0)f3 · S0f4 · Q1(m0, n0)f5 · Q2(m0, n0)f6`
and every prime of `D0` is `≤ P`: the bad primes above `P` are `f_1, …, f_6`. Each is `≡ 1 (mod 8)` and `≡ 1` modulo
every odd prime `ℓ ≤ P`, so `(2/f_i) = 1` and `(ℓ/f_i) = (f_i/ℓ) = 1` by quadratic reciprocity: every entry of `τ0` is
a square modulo `f_i`. Also `f_i > P ≥ 1361` and `v_{f4}(S) = 1`. M1-B applies.
(iii) Hypothesis H for `f_1, …, f_6`. ∎

Depends on: M1-X (Weil's bound), M1-N, M1-B (LG-6's exact computation in `ℚ(ζ12)`, reviewed by z48), the genus-49
bound of `G1_FULL_SYSTEM.md` (quoted), Hypothesis H (open). For `(m0, n0) = (4, 3)` and four classes this is Theorem
LG-H (there with `P = 67,583` and the closed forms LG-1 to LG-6); the proof here does not use the closed forms: it uses
only that everything is a square modulo `f_i`. *Computed* (`m1_family.txt` part 3): the identities of (i) for seven
bases, `k ≤ 12`, with `P = 47`.

**Where the fifth form matters (M1-C5).** For `τ5⁺ = (2, 1, 1, 7; 2)`, `τ5⁻ = (2, 1, 14, 2; 1)` at an odd bad prime
`q ≥ 11`, with the four-class rule of LG-C for comparison:

| `q` divides | `q ≡ 3 (mod 4)` | `q ≡ 1 (mod 4)`, five classes | four classes (LG-C) |
|---|---|---|---|
| `m` | pass | `(7/q) = 1` | the same |
| `n` | pass | `(7/q) = 1` **and `q ≡ 1 (mod 8)`** | `(7/q) = 1` |
| `m² − n²` | pass | `q ≡ 1 (mod 8)` | the same |
| `S`, odd valuation | — | **`q ≡ 1 (mod 8)` and `(7/q) = 1`** | `(14/q) = 1` |
| `Q1` | — | `(2/q) = (7/q) = 1` | the same |
| `Q2` | — | `(14/q) = 1` | the same |

Sufficiency: the pair conditions and M1-X as in M1-B (proved for `q ≥ 1361`; `q ≥ 29` when four forms remain). For
`q ≡ 3 (mod 4)` the conics of LG-2 and LG-3 serve the fifth norm as well (`F4 ≡ 2n²(u² + v²)` at `q | m`,
`F4 ≡ 4n²(u² + v²)` at `q | m − n`).
Necessity of the two new conditions (proved): at `q | n` take `s` with `a_s` a unit; `γL^s ≡ γ4^s ≡ m·a_s` are units with
quotient 1, so `dL·d4` is a square modulo `q`: `(2/q) = 1`. At `q | S` with odd valuation, `d4γ4^-` has even valuation
only if `u ≡ ιv`, i.e. **`u/v ≡ m/n (mod q)` is forced**; there all other components are units,
`γ0^+/γ0^- ≡ (1 + ι)/(1 − ι) = ι` forces `χ(ι) = 1`, i.e. `q ≡ 1 (mod 8)`, and `γL^+ ≡ γU^+` forces
`(dL·dU / q) = (7/q) = 1`. Tested against
`exact_local` with five forms: 4,120 (prime, ratio, tuple) cases, primes 11 to 199, no disagreement
(`m1_five_check.txt` part C). At 5 the five-class tuple needs more than `25 | S`: `v_5(S) = 2` passes at 163 of 315
sampled ratios, `v_5(S) = 3, 5` never (`m1_density.txt` part 3; no closed form derived).

## 4. Unconditional corollaries (M1-U) and density zero (M1-Z)

**M1-U1 (proved; no finite set of primes).** For every finite set `Σ` of primes there is a modulus `M_Σ` such that
every coprime off-locus ratio `(m, n) ≡ (m0, n0) (mod M_Σ)` has `τ0` locally soluble at every prime of `Σ` (M1-N); these
ratios have positive density among all coprime ratios. So no statement of the form "`T4` (or `T5`) is emptied by the
primes of a fixed finite set" holds, and none of the form "by the bad primes below a bound and the good primes below a
bound" either. In "LG-all" the words *bounded explicit set of good primes* are harmless (the windows 67,583 and
2,370,560 are such sets); what cannot be bounded is the bad primes.

**M1-U2 (proved; no reciprocity obstruction).** On the family of M1-H the symbol conditions at the large bad primes
hold identically whenever the cofactors are prime, for every base ratio and for five forms. For `(4, 3)` this is LG.md
§5 (each Jacobi product forced by the closed forms is `+1`); the proof of M1-H shows why it must be so in general: all
conditions are Legendre symbols of numbers supported on primes `≤ P`, and the cofactors are `≡ 1` modulo `8·∏_{p ≤ P} p`.

**M1-U3 (an implication, proved).** "LG-all" for (b) or (c) implies: for every degenerate ratio `(m0, n0)` the six
polynomials `f_1, …, f_6` are simultaneously prime for only finitely many `k`. The Bateman–Horn heuristic predicts
`≍ K/(log K)⁶` such `k ≤ K`. So a proof of LG-all would be a proof that Hypothesis H fails for these sextuples, and it
cannot be a congruence argument (U1) or a product-of-symbols argument (U2): it would have to tell a prime value of
`f_i` from a composite value in the same residue classes, which no local method in sight does.

**M1-Z (density zero for a fixed tuple; proved given the row `p = 2` of Theorem C, i.e. Theorem F′ for 2-adic points).**
Fix a 4-tuple `τ`. The set of coprime ratios at which `τ` is locally soluble at every prime has density 0.
*Proof.* Let `q ≡ 1 (mod 4)` be a prime not dividing the entries of `τ`. If `q | n`: for the sign `s` with `a_s` a unit
(not both `a_±` vanish at a primitive point), `γL^s ≡ γU^s ≡ m·a_s` are units, so `χ_q(dL·dU) = 1` (the argument of
LG-1). If `q | m − n`: for the sign `s` with `a_{−s}` a unit, `γ0^s` and `γ8^{−s}` are the same unit multiple of
`a_{−s}` (table of M1-B), so `χ_q(d0·d8) = 1` (the argument of LG-4). If `dL·dU` is not a square, the primes
`q ≡ 1 (mod 4)` with `χ_q(dL·dU) = −1` have density 1/4 among the primes; none of them may divide `n`, and the integers
without a prime factor in a set of primes of positive density have density 0. If `d0·d8` is not a square, the same
with `m − n`. If both are squares, `sqf(d0d8dLdU) = 1`, which is not the class of a 2-adic point (Theorem C: the class
at 2 is `2`), so `τ` is not locally soluble at 2 for any ratio (M1-1). ∎ The union over all tuples is not covered by this argument (the tuple space grows with the ratio); for the
union only the heuristic count of section 5 is available.

## 5. (a): the single class (M1-A)

**M1-A (computed).** For the single class "LG-all" is false. `S(m, n) ≠ ∅` at 997 off-locus ratios with `m ≤ 5000`,
1.45 per cent of the 68,616 off-locus ratios with points everywhere, with no decline to 30,000 (quoted). Re-verified
here for ten of them (lines 1–5, 200, 400, 600, 799, 997 of `class_selmer_997.txt`; eleven classes, line 799 has two), four ways each
(`m1_single_class.txt`): the criterion; the `lean_cert` local test at every prime below 620 on all candidates; the disc
program of `LAST_PAIR.md` §11; and, with code written here from Lemma 1 of `COMPLETE.md`, an explicit primitive integer
point `(u, v)` at every prime that is 2, below 620 or bad, at which the four norms are squares in `ℚ_p` and `d` times
each of the eight products is a square in `ℚ_p ⊗ ℚ(i)`. Example: `(291, 224)`, `S = {1442}`, `1442 = 2·7·103`; points
`2:(1,−9)`, `3:(1,−11)`, `5:(0,−1)`, `7:(0,−1)`, `13:(0,−1)`, `61:(1,−2)`, `67:(0,−1)`, `97:(1,−10)`, `103:(1,−1)`,
`134857:(1,−12)`, `17261113:(1,−5)`, `22684758289:(0,−1)` and the 105 other primes below 620. Above 617 a good prime
imposes nothing (Theorem C′ (3), quoted). So **only the tuple versions (b), (c) are in question**, and for them the
answer is M1-H. The reason (a) is weaker is visible in M1-1: `T4 → S(m, n)` forgets how `d` is distributed over the four
forms, and the good primes `p ≡ 1 (mod 4)` see that distribution (genus 129) and not only `d` (genus 33).

## 6. The density model (M1-D) and the search

All counts are for the tuples of `(4, 3)`; inputs are computed in `m1_density.txt`, the model (independence of the
primes) is heuristic. It was matched by the sieve at every stage where it could be tested (LG.md 10–11; here: 1
survivor of the 187 table primes in the block `3·10⁸ < m ≤ 4·10⁸`, expected `1.22·7/9 = 0.95`).

| factor | four classes `τ^±` | five classes `τ5^±` |
|---|---|---|
| wheel `4 | m`, `25 | S`, `7 | m² − n²` | 1/362.6 | the same, times 0.43 at the prime 5 (sample of 400) |
| product of the local densities, 187 primes `11 ≤ p ≤ 1153` | `1.5515·10⁻¹⁴` (LG.md: `1.552·10⁻¹⁴`) | **`1.14·10⁻²⁷`** |
| large bad primes (sample of 3,000 ratios, `10⁸ ≤ m < 3·10⁸`) | 0.0073 (22; LG.md: 0.0062) | 0.0013 (4) |
| good primes above 1153 (sample: 249 primes to 40,000, 16 residues each) | 0.60 (1 failure, at 1181) | `≈ 10⁻⁵` (21 failures, the last at 7393; coarse) |
| **expected number with `m ≤ H`** | **`5.7·10⁻²⁰·H²`: one at `H ≈ 4·10⁹`** | **`≈ 5·10⁻³⁹·H²`: one at `H ≈ 10¹⁹`** |

- **M1-D1 (heuristic).** Four classes: the same model as LG.md 11.4 (`4·10⁻²⁰·H²`), with a re-measured tail. The
  searched range `m ≤ 4·10⁸` has expectation 0.009.
- **M1-D2 (heuristic).** Five classes: the fifth form costs thirteen orders of magnitude at the table primes alone
  (each point of `ℙ¹(𝔽_p)` hits a given label with probability `2/1024` instead of `2/256`, and the window is 35
  times longer). An explicit element of `T5` off the locus will not be found by search; M1-H (under H) is the only
  access. The five-class table is contained in the four-class table at all 187 primes, and the residue of `4 : 3`
  passes it at all 187 (controls, `m1_density.txt` part 2).
- **All tuples together (quoted, `GOOD_PRIME.md` §4):** `7·10⁻¹⁴·H²` to `1.1·10⁻¹¹·H²` (ratio, tuple) pairs, one at
  `H ≈ 3·10⁵` to `4·10⁶` in a complete enumeration. A second estimate made here agrees in order of magnitude: about
  `2²⁵` candidate tuples per ratio, each passing with a probability of the order of that of `τ⁺` over all ratios
  (`1.9·10⁻¹⁹`), gives `6·10⁻¹²` per ratio (`GOOD_PRIME.md`: `2·10⁻¹³` to `4·10⁻¹¹`). With the laws of `designed_survivor_hunt/i1` (each prime of `S` leaves 4 of 16 unit
  vectors, of `Q1Q2` 2 of 16, a prime `≡ 5 (mod 8)` of `mn(m² − n²)` halves) the number of (ratio, tuple) pairs
  surviving the bad primes with `m ≤ X` should grow like `X²/(log X)^c` with `c ≈ 3/4 + 7/4 + 1/2 = 3` (a
  Bateman–Horn-type count: mean of a multiplicative weight over the values of `S`, `Q1Q2` and four linear forms):
  **density zero, infinitely many**. The exponent is a model, not a measurement.

**Where to look, and what it costs.**
1. The cheapest expected hit is the fixed-tuple lattice sieve of `weak_form_tau/lg_sieve.c` for `τ^±`: classes
   `4 | m`, `n` odd, `25 | S`, `7 | m² − n²`, and the passing residues at 13, 17, 29, 37, 41, 61 (the wheel), then 91 test
   primes. Yield `≈ 5.7·10⁻²⁰` per unit of `H²`, cost 6.8 ns per lattice point (LG.md 11.4, not re-timed): the block
   `3·10⁸ < m ≤ 4·10⁸` (`1.06·10¹¹` points, about 12 CPU-minutes at that rate; 35 minutes of wall time here on shared
   cores) has expectation 0.004. Expectation 1 needs `H ≈ 4·10⁹` to `5·10⁹`: about **50 to 100 core-hours**, after
   changing the program to 64-bit residues (it refuses `X1 ≥ 2·10⁹`). Yield per
   core-hour does not depend on `H`, so blocks can be run in any order.
2. Forcing congruences to `(4, 3)` (Proposition N with small `P`) is strictly worse than the sieve: fixing the class
   modulo `p` keeps 1 of `p²` classes where the sieve keeps `f_p·p²`.
3. Other base ratios (`(12, 5)`: tuple `(2, 1, 7, 17)`; `(15, 8)`: `(1, 2, 7, 23)`; `(21, 20)`: `(1, 2, 1, 41)`;
   `(7, 1)`: `(7, 1, 1, 2)`; …) give further sieves of the same kind; each needs its own tables and its laws at 2, 5
   and the primes of the tuple. Not built here; their yields were not computed (the wheel density falls with the
   primes of the tuple, so `(4, 3)` should be the best single one).
4. A complete enumeration of all tuples to `3·10⁵` (`2.7·10¹⁰` ratios; of the order of 10³ core-hours at the speed of
   `phantoms_and_survivor_hunt/h2`) has expectation 1 only in the calibrated model, 0.006 in the uncalibrated one. Not recommended first.
5. For five classes: no search.

**M1-S1 (computed; conditional on LL-2, LL-5, LL-7 as LG.md 11.3).** Block `3·10⁸ < m ≤ 4·10⁸`, both configurations,
complete (`sieve_out/`: A 2,419,200 lattices, 102,012,884,526 points; B 1,209,600 lattices, 3,922,427,037 points; the
program and configurations of `weak_form_tau`, unchanged, SHA-256 of `lg_sieve.c` `9379410f…`). Coprime survivors of the
187 table primes: one, `(376037264, 192464677)`, not degenerate. Exact stage (`m1_sieve_exact.txt`):
`m = 2⁴·23502329`, `n = 29·53·125221`, `m − n = 11·401·41617`, `m + n = 3·7·41·660281`, `S = 5²·7137867032372801`,
`Q1` prime (35 digits), `Q2 = 13·93398872496689·38667319971592789861`. It **fails at exactly one bad prime**,
`125221 | n` (`≡ 5 mod 8`, `(7/125221) = −1`: LG-1, necessity proved), **and at exactly one good prime, 1949**. With
LG.md 11.3: **no non-degenerate coprime ratio with `m ≤ 4·10⁸` has `τ^±` locally soluble at every prime.** (For five
classes it fails also at `29, 53 | n`, which are `≡ 5 mod 8`.) A near miss is what the model predicts about once per
block of this size; it is not evidence for or against a law.

## 7. What survives

### 7.1 The partial case of the task, and the prime 7 (M1-7, M1-E′, M1-P)

**M1-7 (proved by a finite check; it is the row E at 7 of Theorem C′).** If `7 ∤ mn(m² − n²)` the four forms have no
7-adic point. (`m/n ≡ 2, 3, 4, 5 (mod 7)`; at none of the 8 points of `ℙ¹(𝔽₇)` are the four norms non-zero squares, and
a norm form has no zero modulo 7 there: `m1_laws.txt` part 1; 0 points for four norms, hence for five.) So
**`S(m, n) ≠ ∅`, `T4 ≠ ∅` or `T5 ≠ ∅` each force `7 | mn(m² − n²)`**, and a 3×3 magic square with eight square entries
other than the centre has `7 | mn(m² − n²)` for its ratio.

**M1-E′ (proved for `q | m`; the positions `n, m ± n` follow by the two symmetries of `COMPLETE.md` §4, quoted).** Let
`q ≡ ±3 (mod 8)` be an odd prime dividing `mn(m² − n²)` and `τ` a 4-tuple locally soluble at `q`. Then `q` divides no
entry of `τ`. (Theorem E says this for the product `d`.)
*Proof, `q | m`.* `v_q(d_j)` is odd iff both components of `γ_j` have odd valuation (split case) or `v_q(γ_j)` is odd
(inert case); in particular then `γ_j ≡ 0 (mod q)` in both components. `γL^s ≡ n·a_{−s}` and `γU^s ≡ −n·a_{−s}`: both
components vanish only if `a_+ ≡ a_− ≡ 0`, i.e. `u ≡ v ≡ 0`: impossible. `γ0^± ≡ ±ιnu` (inert: `γ0 ≡ i·nu`): then `q | u`,
`v` is a unit, and `N(γL) ≡ 2n²(u² + v²) ≡ 2n²v²` is a unit that must be a square: `(2/q) = 1`. `γ8 ≡ nv`: then `q | v`
and `N(γL) ≡ 2n²u²`: the same. Both contradict `q ≡ ±3 (mod 8)`. ∎
Tested (`m1_laws.txt` part 4): 60 (ratio, prime) cases in each class of `q` modulo 8; no class of odd valuation in the
allowed sets for `q ≡ 3, 5`; some in all 60 for `q ≡ 1` and for `q ≡ 7`.
So `T4(m, n)` lies in the finite group of tuples with `d0, d8 | 2·∏{p | mn, p ≡ ±1 (8)}`,
`dL, dU | 2·∏{p | m² − n², p ≡ ±1 (8)}`: of order at most `2^{4 + 2k}`, `k` the number of primes `≡ ±1 (mod 8)` of
`mn(m² − n²)`.

**M1-P (proved; the "exact law" of the proposed partial case).** If every odd prime of `mn(m² − n²)` is `≡ ±3 (mod 8)`,
then `S(m, n) = T4 = T5 = ∅`: by M1-7 the ratio has no 7-adic point, since `7 ≡ 7 (mod 8)`. The case is empty for a
reason of the ratio, not of the tuples; the finite decision is one residue of `m/n` modulo 7.
*The first non-trivial case* is "7 and primes `≡ ±3 (mod 8)`": then by M1-E′ the entries lie in `{1, 2}` for the pair
on the side without 7 and in `{1, 2, 7, 14}` for the other (at most 64 tuples, among them `τ^±` when `7 | m² − n²`).
Here the set is **not** always empty if a two-variable form of Hypothesis H holds: in the family of M1-H for `(4, 3)`
take `m ≡ 4 (mod M_P)` with `m/4` a prime `≡ 3 (mod 8)` and `m − 3`, `(m + 3)/7` each a product of two primes
`≡ 3 (mod 8)` (primes `≡ 3 (mod 4)` of `mn(m² − n²)` never obstruct `τ^±`: LG-2, LG-3). This variant needs prime values
of polynomials in several variables and is **not proved here** (a sketch, status: heuristic).
For tuples with all entries in `{1, 2}` the good primes give explicit necessary congruences (computed, `m1_laws.txt`
part 3; also in `designed_survivor_hunt/i1`): at a good residue of `p = 17, 41, 73` the label `0000` (all four entries squares, or
all non-squares) never occurs, so such a tuple forces `17·41 | mn(m⁴ − n⁴)` and `73 | mn(m⁴ − n⁴)Q1Q2`; 17, 41, 73 are
the only such primes below 200.

### 7.2 Which prime obstructs, as a function of `(m, n)` (M1-R; computed)

Every coprime ratio with `m ≤ 5000` (7,600,457), first obstruction of the *ratio* in the order shown
(`m1_laws.txt` part 2; the totals 70,139 with points everywhere and 1,523 degenerate reproduce `COMPLETE.md` §7):

| prime | law (a congruence on `(m, n)`) | first obstruction | share |
|---|---|---|---|
| 2 | not (`4 | mn` or `m ≡ ±n (mod 8)`) | 3,799,445 | 49.99 % |
| 5 | `5 ‖ S` (Proposition A) | 1,013,390 | 13.33 % |
| 13 | `13 ‖ S` (Proposition A) | 367,740 | 4.84 % |
| 7 | `7 ∤ mn(m² − n²)` (M1-7) | 1,210,344 | 15.92 % |
| 17 | 8 good residues (row E) | 537,976 | 7.08 % |
| 23, 31 | 8, 16 good residues | 224,392; 223,903 | 2.95 %; 2.95 % |
| 41, 47, 79, 89 | rows E | 42,686; 30,157; 45,412; 14,064 | 1.74 % together |
| 103, 127, 137, 151 | rows E | 6,974; 5,262; 4,690; 3,883 | 0.27 % together |
| none | points everywhere | 70,139 (1,523 degenerate) | 0.92 % |

(7,115 ratios with `25 | S` or `169 | S` that pass the rest were decided by the repository's `class_selmer.empty`: all
have a point at 5 and 13.) So at the level of the ratio there *is* a law: 15 primes, every obstruction a congruence, and
it removes 99.08 per cent. After it:

- **Class level** (`m ≤ 5000`, quoted): 67,619 of the 68,616 off-locus survivors have `S(m, n) = ∅`. This is not a
  prime-by-prime law but the inconsistency of a linear system over `𝔽₂` (Theorem E: primes `≡ ±1 mod 8` only; F: `d`
  even; G, O: `d` a square modulo the primes of `S·Q1Q2`; the law at 5; rows R, N at 40 good primes to 617). No single
  prime "obstructs".
- **Tuple level** (quoted): of the 997, 896 are emptied by the bad primes alone and 101 need a good prime
  (`COMPLETE.md` §7 test 6); of the 8,739 to 15,000, 836 need one; the smallest good prime needed is 17 (74), 29 (420),
  37 (135), 41 (87), 53 to 173 (120) (`GOOD_PRIME.md` §2.3); to 30,000 the largest needed is 229 (`l3-killing-prime`).
  The laws that exist are per prime and per label (the table of `designed_survivor_hunt/i1`; M1-E′; the closed forms LG-C and M1-C5 for
  fixed tuples); which prime kills a given ratio is not a function of congruence classes of bounded modulus (M1-U1).

### 7.3 The strongest statements that Hypothesis H does not contradict

- **M1-S-thin (conjecture; this is the restated lane).** The set `B4` of off-locus coprime ratios with `T4 ≠ ∅` has
  density 0; more precisely `#{(m, n) ∈ B4 : m ≤ X} ≪ X²/(log X)^c` for some `c > 0` (model: `c ≈ 3` for pairs), and
  likewise `B5 ⊂ B4`. Support: M1-Z for each fixed tuple (proved); the model of section 6; the empty ranges. Not
  contradicted by M1-H, which makes `B5` infinite. A proof needs an upper-bound sieve over tuples that grow with the
  ratio; not attempted.
- **M1-S-nec (proved pieces).** `T4(m, n) ≠ ∅` forces: the 15 congruence laws of 7.2 (in particular `7 | mn(m² − n²)`);
  `S(m, n) ≠ ∅` (a linear system); every entry supported on 2 and the primes `≡ ±1 (mod 8)` of `mn(m² − n²)` (M1-E′).
- **What "reduction to the locus" needs instead (obstacle).** Since `B4` is (conjecturally) infinite, the reduction
  requires a *global* argument at each ratio of `B4`: a second descent. The repository's evidence is that it exists
  ratio by ratio: all 136 residual four-form tuples of the 25 uncovered ratios are killed by the Cassels–Tate pairing on
  `E_mix`, and all 56 five-form tuples on a centre curve (`GOOD_PRIME.md` §5, quoted), in line with the expectation of
  Stoll and Poonen that finite descent decides (section 9). Those tuples are also killed by a good prime; no element
  of `T4` off the locus is available to test the pairing on.
- **M1-Q (open; the concrete next question).** On the family of M1-H, is the image of `τ0` in `Sel²` of `E_08`, `E_LU`,
  `E_mix` at the ratio `(m0 + Nk : n0)` orthogonal to the Selmer group under the Cassels–Tate pairing? At the base ratio
  it is (it comes from a rational point); for `p ≤ P` the local data are those of the base ratio; the new information
  is at the six primes `f_i`, where every symbol in sight is `+1` by the reciprocity argument of M1-H. If the closed
  formula for the isogeny part of the pairing (`PAIRING_FORMULA.md`, Theorems E, G) evaluates to `+1` on the family for
  the same reason, then no uniform second-descent obstruction of that kind exists either, and the off-locus ratios of
  M1-H would have to be excluded by Mordell–Weil information (ranks, Chabauty) one at a time. This evaluation was
  **not done** here (it needs the pairing formula on a family with Selmer generators supported at the `f_i`); it is the
  step that decides whether any uniform statement about `B4` is in sight. At present none is.

## 8. The lane restated

1. Drop "LG-all" for the single class (false) and for tuples (false under Hypothesis H; unprovable by local means).
2. Keep, as theorems: the ratio-level laws (7.2), M1-7, M1-E′, the bounded tuple group, the windows of M1-X.
3. Replace the goal by M1-S-thin (density zero) and by M1-Q (a closed-form second descent on the family of M1-H).
4. Computation: extend the `τ^±` sieve to `5·10⁹` (50 to 100 core-hours) to obtain one explicit element of `T4` off
   the locus, then run the ten pairings on it. That single object would turn (b) into an unconditional kill and give
   the first test of M1-Q.

## 9. Prior art searched; no novelty claimed

- Repository (read): `LG.md` (LG-H, LG-C, the sieve), `GOOD_PRIME.md` (Proposition N, its remark that the proof works
  for any base and for five forms, "not written out"; the thresholds 67,583 and 2,370,560), `COMPLETE.md` (Theorems C,
  C′, rows E), `designed_survivor_hunt/i1` (label laws; 17, 41, 73), `l9-failure-atlas`, `l3-killing-prime`, `GAUSS_DESCENT.md`,
  `LAST_PAIR.md` §11–12, `LEDGER.md`. M1-N, M1-B and M1-H write out what Proposition N's remark announces; M1-7 is a row
  of an existing table; M1-R recounts existing totals by prime. `docs/NOVELTY.md` LOC-22 records that the principle of
  Proposition N (a) is in the Kepler71 notes for another system.
- Web (29 November 2026; abstract pages only, nothing quoted):
  Bruin and Stoll, *Two-cover descent on hyperelliptic curves*, arXiv:0803.2052 (the method of which the tuple descent
  is an instance: a finite set of covers such that a rational point lifts to one; an empty set proves there is none);
  Stoll, *Finite descent obstructions and rational points on curves*, arXiv:math/0606465 (conjecture that finite abelian
  descent decides rational points on curves of genus at least 2; equality with the Brauer set on curves);
  Poonen, *Heuristics for the Brauer–Manin obstruction for curves*, arXiv:math/0507329 (a random model supporting that
  the obstruction explains every pointless curve of genus above 1): both bear on 7.3, not on LG-all, which is a
  statement about *one* covering level;
  Skorobogatov and Sofos, *Schinzel Hypothesis on average and rational points*, arXiv:2005.02998 (Hypothesis H holds
  for almost all polynomials; applications to families): their result is on average over polynomials and does not give
  H for the six fixed polynomials here;
  de la Bretèche and Browning, *Density of Châtelet surfaces failing the Hasse principle*, arXiv:1210.4010, and
  Loughran, *The number of varieties in a family which contain a rational point*, arXiv:1310.6219 (counting members of
  a family with local-global properties; the abstracts were read, the theorems and exponents were not, so no number is
  taken from them): the kind of `X²/(log X)^c` count conjectured in M1-S-thin.
  Searches listed: "Two-cover descent fake 2-Selmer set"; "Schinzel Hypothesis on average rational points"; "Heuristics
  Brauer–Manin curves / finite descent obstructions"; "failures of weak approximation in families / everywhere locally
  soluble density"; "3x3 magic square of squares local solubility Schinzel Hasse principle descent" (hits: Auel–Singer
  arXiv:2609.09351, arXiv:2510.08286, arXiv:2406.09364, Wikipedia; none opened, nothing asserted about their content).
  Not searched in this run: Zenodo, GitHub (uwe-schwarz, Kepler71, Igkerdouki), MathPages, multimagie.com.
- The methods are standard: Hensel, Weil's bound for diagonal complete intersections, quadratic reciprocity,
  Hypothesis H as in conditional Hasse-principle arguments (the Colliot-Thélène–Sansuc line of work; named from
  general knowledge, no paper of it was opened in this run), Bateman–Horn counts.

## 10. Not done

- No person and no reviewer read any proof here. M1-B at octic primes rests on a quoted PARI computation; M1-H on
  Weil's bound (smoothness and irreducibility are proved in M1-X; the genus-49 statement is quoted).
- No explicit off-locus ratio with a non-empty `T4` or `T5`. The sieve was extended by one block only; the 64-bit
  version of the sieve was not written; no sieve for another base ratio.
- M1-C5: necessity is proved only for the conditions listed; the cases `q = 5, 13`, even valuations of `S`, and
  `q < 1361` on the octic are tested or not treated. No closed form for the five-class law at 5.
- The factors "good primes above 1153" are sample estimates (five classes: 21 failures in 3,984 residues, scaled by 8).
  The exponent `c ≈ 3` is a model. The model for all tuples was not re-measured.
- M1-E′ is written out for `q | m` only. The several-variable variant in 7.1 is a sketch.
- M1-Q (the pairing on the family) was not evaluated; no Cassels–Tate computation was run.
- Nothing is in Lean.
