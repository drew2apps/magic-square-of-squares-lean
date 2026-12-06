Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# Seven squares, centre root p^k q^l: what Baker's method gives, and what it cannot give

Research session, 28 November 2026 (round 13), sub-agent "baker". Tier D: nothing here has been read by a person
or by a reviewer. No priority is claimed for anything; §8 says what was searched. Names carry the prefix "7G-B".
Depends on: Theorem HC (called FC in the brief; `../hourglass_fixed_cofactor/FIXED_COFACTOR.md`, tier C), the
shape classification 2a/2b (round 8/10), 7C-T of `../seven_cyclotomic/`, Theorem HgSide of `../seven_two_primes/`,
and on two cited theorems (Yu; Yamada) whose statements were read through a summarising fetch tool, see §7.

**The two-prime problem for seven squares is not proved here.** Short answer to the conductor's question:

- **Yes, for fixed primes.** For a fixed pair `(p, q)` the exponents are bounded effectively:
  `max(k, l) ≤ K₀(p, q)`, an explicit number (Theorem 7G-B5; `K₀(5, 13) ≈ 1.4·10²¹`). The linear form is `𝔭`-adic,
  in three logarithms, and comes from the *second* step of Theorem HC, not from the first.
- **No, in terms of `p` alone**, and no for fixed exponents and varying primes (§6): the reasons are structural.
- **Archimedean: nothing is forced small.** For the side families with twist `±3` the quantity `|T(z)|` is bounded
  *below* by `1/(8k − 2j)` for every point of the circle, by an elementary argument (7G-B4); this gives a sharp
  size window, and no linear form in logarithms.
- **After HC2** nothing more is excluded in practice: the bound `K₀` is about `10²¹` or more, the sweeps reach
  `p^k ≤ 10⁹`. A direct exact run added here covers the 55 pairs of primes below 100 up to `min(k, l) ≤ 100` (§5).

## 0. Notation

`p = ππ̄`, `q = σσ̄` distinct primes `≡ 1 (mod 4)`; `z = π/π̄`, `w = σ/σ̄` (absolute value 1, not roots of unity;
`h(z) = ½ log p`, `h(w) = ½ log q`, `h(π) = ½ log p`). A line `(m, n)`, `|m| ≤ k`, `|n| ≤ l`, is the same line as
`(−m, −n)` with the opposite deviation. Put

    W(m) = p^{2(k−|m|)}·π^{4m}  (π̄^{4|m|} for m < 0),      V(n) = q^{2(l−|n|)}·σ^{4n}  (σ̄^{4|n|} for n < 0),

so `N(W) = p^{4k}`, `N(V) = q^{4l}`, `V(n) = q^{2l} w^{2n}`, and the deviation is `x(m, n) = Im(W(m)V(n))`. A
configuration is three distinct lines with `ε₁x₁ + ε₂x₂ + ε₃x₃ = 0`; *primitive* means not all deviations divisible
by `p²`, nor by `q²`. By Lemma 1 of Theorem HC a primitive configuration has two lines with `|n| = l` and two with
`|m| = k`. Put `h = max(l − |nᵢ|)`, `j = max(k − |mᵢ|)` (the defect of the third line at each prime); `h = 0` exactly
for σ-side supports, `j = 0` for π-side supports, and `(j, h) ≠ (0, 0)` (7C-T).

## 1. 7G-B1: the half-sum identity (Step A and Step B (iii) of Theorem HC in one line)

Orient each line so that `n ≥ 0` (a line with `n = 0` so that `m ≥ 0`), changing the sign `εᵢ` when the line is
turned. Put

    S_q = Σᵢ εᵢ·W(mᵢ)·V(nᵢ)        (lines oriented with n ≥ 0),
    S_p = Σᵢ εᵢ·W(mᵢ)·V(nᵢ)        (lines oriented with m ≥ 0).

**7G-B1 (proved; depends only on Lemmas 1 and 2 of Theorem HC).** For a primitive configuration:
(a) the relation is `Im S_q = 0`, and also `Im S_p = 0`;
(b) `S_q = ± c_q·q^{4l−2h}` and `S_p = ± c_p·p^{4k−2j}` with integers `c_q, c_p ≥ 1`;
(c) `c_q ≤ 3p^{2k}/q^{2l−2h}`, `c_p ≤ 3q^{2l}/p^{2k−2j}`, hence `c_q·c_p ≤ 9·p^{2j}·q^{2h}`, and
    `q^{2l−2h} ≤ 3p^{2k}`, `p^{2k−2j} ≤ 3q^{2l}` (the size windows 7C-B).

*Proof.* (a) `Im S_q = Σ εᵢ xᵢ` by the definition of the deviation. (b) Each term of `S_q` is divisible by
`σ^{4l−2hᵢ}` (`V(n) = σ^{2l+2n}σ̄^{2l−2n}` for `n ≥ 0`), hence by `σ^{4l−2h}`; a rational integer divisible by `σ^{4l−2h}` is
divisible by `q^{4l−2h}`. `S_q ≠ 0`: its three terms are elements of `ℚ(i)` of the same absolute value `p^{2k}q^{2l}`
(Lemma 2 of HC). (c) `|S_q| ≤ 3p^{2k}q^{2l}`. The same at `p`. ∎

Remarks. For a σ-side support (`h = 0`) this is Step A: `S_q = σ^{4l}H`, `c_q = |μ|`. For `h ≥ 1` it is Step B (iii):
`S_q = σ^{4l−2h}σ̄^{2h}H′`, `c_q` the content of `H′`. The point for what follows: **`c_q` and `c_p` are unknown integers
of small height**, at most `log 9 + 2j log p + 2h log q`. (`two_term.py` part B: 4000 weighted relations, `Im S = 0`,
the divisibility and the size bound for both half-sums.)

## 2. 7G-B2: the first step is one 𝔭-adic logarithm, and it is exact

Let `D` be the order of `w` modulo `π` (so `D | p − 1`) and `ν_p(q) = v_π(w^D − 1) ≥ 1`; it is the same for `π̄` and for
`σ̄` in place of `σ`.

**7G-B2 (proved).** (a) `v_π(wⁿ − 1) = ν_p(q) + v_p(n)` if `D | n`, and `0` otherwise; `v_π(wⁿ − ζ) ≤ ν_p(q) + v_p(n)` for
`ζ ∈ {±1, ±i}`. (b) `p^{ν_p(q)} ≤ |Im σ^D| < q^{D/2}`. (c) In a primitive configuration with `j ≥ 1`:

    2j ≤ ν_p(q) + log(4l)/log p,        and likewise      2h ≤ ν_q(p) + log(4k)/log q.

*Proof.* (a) is the lifting-the-exponent lemma in the completion `ℤ_p` of `ℤ[i]` at `π` (`p` odd, unramified), and
`wⁿ − ζ` divides `w^{4n} − 1`. (b) `w^D − 1 = 2i·Im(σ^D)/σ̄^D`, a non-zero integer divisible by `π^ν` is divisible by `p^ν`.
(c) Orient the lines with `m ≥ 0`; the two lines with `m = k` contribute `π^{4k}(ε₁V₁ + ε₂V₂)` to `S_p`, the third term
is divisible by `p^{2j}`, and `S_p = ±c_p p^{4k−2j}` with `4k − 2j ≥ 2j`. So `π̄^{2j}` divides `ε₁V₁ + ε₂V₂ = V₁(ε₁ + ε₂wᵗ)`,
`t = 2(n₂ − n₁)`, `0 < |t| ≤ 4l`. Apply (a) at `π̄`. ∎

This answers (b) of the brief: `v_𝔭(wᵗ ∓ 1) ≥ 2j` **bounds `j` only**, by a quantity depending on `(p, q)` and
`log l`. Yu's or Bugeaud–Laurent's theorems are not needed and are much weaker here: for `p = 5`, `q = 13`, `l ≤ 10`
Yu's bound (two numbers) is about `1.4·10¹¹`, 7G-B2 gives `5.5` (`lte_first_step.txt`). Tested: 809 368 cases
`(p, q, σ, n, ζ)`, primes below 200, `n ≤ 240` and `n = Dp, 2Dp`; the exact formula in 202 342 of them; `ν = 1` for
828 of 840 triples, `ν = 2` for 12 (e.g. `(p, q) = (13, 73)`, `(41, 37)`), never larger.

## 3. 7G-B3: the second step is a two-term congruence modulo 𝔭^{4k−2j}

**7G-B3 (proved).** In a primitive configuration there are a prime `𝔭 ∈ {π, π̄}`, a number `e ∈ {0, 2j}` with
`v_p(c_q) = e`, and `k′ = k` (if `e = 0`) or `k − j` (if `e = 2j`), such that with `c₀ = c_q/p^e`

    c₀·q^{4l−2h} ≡ ± 𝔭̄^{4k′}·V   (mod 𝔭^{4k−2j}),      V ∈ {σ^{4l}, q^{2h}σ^{4(l−h)}},

i.e. `v_𝔭(Λ) ≥ 4k − 2j` for `Λ = ± c₀·σ̄^{a}σ^{−b}·𝔭̄^{−4k′} − 1`, `(a, b) = (4l − 2h, 2h)` or `(4l − 4h, 0)`, and `Λ ≠ 0`.
The mirror statement holds at a prime above `q`, modulo its power `4l − 2h`, with `c_p`.

*Proof.* The three terms of `S_q` are `±WᵢVᵢ`, the `Vᵢ` are units at `𝔭`, and
`Wᵢ ∈ {π^{4k}, π̄^{4k}}` for the two lines with `|m| = k`, `W₃ = p^{2j}π^{4(k−j)}` or `p^{2j}π̄^{4(k−j)}` for the third; their
valuations at `(π, π̄)` are `(4k, 0)`, `(0, 4k)`, `(4k − 2j, 2j)`, `(2j, 4k − 2j)`.
(i) The two full `W` differ: choose `𝔭` with `v_𝔭(W₃) = 4k − 2j`; the valuations are `0, 4k − 2j, 4k`, so `S_q` is
congruent to the term with `𝔭̄^{4k}` modulo `𝔭^{4k−2j}`, and `p ∤ c_q`.
(ii) The two full `W` are equal, say `𝔭^{4k}` (this happens for shape 2b with `n₂ ≥ 0`). If `W₃ = p^{2j}𝔭̄^{4(k−j)}` the
valuations are `4k, 4k, 2j`: `v_p(c_q) = 2j`, and after division by `p^{2j}` the congruence holds modulo `𝔭^{4k−2j}`
with `k′ = k − j`. If `W₃ = p^{2j}𝔭^{4(k−j)}` and `j < k`, all three valuations are `≥ 4k − 2j`, so
`p^{4k−2j} ≤ c_q ≤ 3p^{2k}/q^{2l−2h}`, `p^{2(k−j)} ≤ 3`: impossible. (For `j = 0` the three `W` are not all equal for the
same reason, and the prime where the single one is a unit gives the modulus `𝔭^{4k}`.)
`Λ ≠ 0`: the other two terms have the same absolute value and belong to different lines, so their sum is not 0. ∎

`two_term.py` part A lists the patterns for all 7136 supports with `k, l ≤ 8`: every one is of type (i), (ii) or
the impossible type (1008 supports of shape 2b at each prime); part C checks the valuations by exact division on
11 640 (weighted relation, side) pairs.

**So the sub-equations are (answer to (c) of the brief):**

| sub-equation | terms that matter | status |
|---|---|---|
| first step at `p` (and at `q`): `v_𝔭(wᵗ ∓ 1) ≥ 2j` | two (one logarithm) | effective and exact (7G-B2); bounds `j`, `h` only |
| second step, 7G-B3: `v_𝔭(c₀ σ̄^a σ^{−b} 𝔭̄^{−4k′} ∓ 1) ≥ 4k − 2j` | two, with the coefficient `c₀` of height `≤ log 9 + 2j log p + 2h log q` | effective (Yu), §5 |
| the relation itself (six terms of equal absolute value); `S_q = ±c_q q^{4l−2h}` at the complex place (three terms of absolute value `e²` and one of at most `3e²`) | six, resp. four | no dominant pair at the complex place: not accessible to Baker's method |
| the relation modulo `𝔭^{4k−2j}` *without* 7G-B1 | three (`π̄^{4k}(ε₁σ̄^{4l} + ε₂σ^{4l})` and the third line) | three-term: not effective; this is why the first step alone gave nothing (remark in `../sunit_r2/SUNIT_R2.md`, §"open") |

The passage from the six-term relation to the four-term identity `S_q = ±c_q q^{4l−2h}` costs one new unknown, but an
integer of small height, and makes two of the remaining terms divisible by `𝔭^{4k−2j}`.

## 4. 7G-B4: the archimedean side. `|T(z)|` is not small

σ-side support `(k, l), (k, −l), (k − j, ±l)`: `S_q/(π̄^{4k}σ^{4l}) = ±T(z)` up to the choice of `π` and a unit, with
`T(z) = z^{4k} + a z^{4k−2j} + b`, `a, b = ±1`, and so `|μ|·q^{2l} = |T(z)|·p^{2k}`, `|μ| = c_q` (Step A; `7C` §6).

**7G-B4 (proved; elementary).** Let `|z| = 1`, `1 ≤ j < k`, `g′ = gcd(j, 2k)`.
(a) `|T(z)| ≥ |z^{12k} − b|/(2π)`.
(b) `T` has a root on the unit circle if and only if `3 | (4k − j)/g′` and `(j/g′)·[b = −1] + (2k/g′)·[a = −1]` is even;
    then `gcd(T, T*)` has degree `4g′`.
(c) If `T` has no root on the unit circle, then `|T(z)| ≥ 1/(8k − 2j)` for **every** `z` on the circle.

*Proof.* Write `bT(z) = 1 + X + Y`, `X = b z^{4k}`, `Y = ab z^{4k−2j}`, `ψ = arg X`. `|1 + X + Y| ≥ |2|cos(ψ/2)| − 1|`, and
`f(ψ) = 2cos(ψ/2) − 1` is concave on `[0, π]` with `f(2π/3) = 0`: `f ≥` the chord on `[0, 2π/3]` and `−f ≥` the tangent on
`[2π/3, π]`, so `|1 + X + Y| ≥ (3/2π)·δ_X`, `δ_X` the distance from `ψ` to `±2π/3`. As `|X³ − 1| ≤ 3δ_X`, (a) follows.
For (c) let `ε = |T(z)| < 1/3`. Then `arg X = s_X·2π/3 + η_X`, `arg Y = s_Y·2π/3 + η_Y` with `|η| ≤ 2πε/3`. If `s_X = s_Y`
then `ε ≥ √3 − 4πε/3`, i.e. `ε > 0.333`; so `s_Y = −s_X = −s`. With `θ = arg z`, `α = arg a`, `β = arg b ∈ {0, π}`:
`4kθ + β ≡ s·2π/3 + η_X`, `(4k − 2j)θ + α + β ≡ −s·2π/3 + η_Y (mod 2π)`. Multiply by `(4k − 2j)/2g′` and `−4k/2g′` and add:
`Q_s := −(j/g′)β − (2k/g′)α − s(2π/3)(4k − j)/g′ ≡ ((4k − 2j)η_X − 4kη_Y)/2g′ (mod 2π)`. `Q_s` is a multiple of `π/3`. If
`Q_s ∉ 2πℤ` for both `s`, then `(8k − 2j)(2πε/3)/2g′ ≥ π/3`, `ε ≥ g′/(8k − 2j)`. If `Q_s ∈ 2πℤ`, the two congruences with
`η = 0` have a common solution `θ` (two characters of the circle, the image is the kernel of the combination),
which is a root of `T`. `Q_s ∈ 2πℤ` is the condition in (b); the roots are `2g′` values of `θ` for each `s`. ∎

Tested (`trinomial_lower.txt`): all 264 families `k ≤ 12`; the criterion (b) agrees with the exact gcd in all of
them (26 with a root); (c) on a grid of `32000k` points for the 238 others (smallest quotient to the bound: 3.16)
and exactly at `z = π/π̄` for 211 primes (50 218 cases); (a) on the grids. Criterion (b) is the condition
"`v₃(α) > v₃(g)` and a parity condition" of Theorem HgSide (d), found there by another route.

**Consequences.**
1. *Sharp window for the side families without cyclotomic factor* (the "twist ±3" families):

       p^{2k}/(8k − 2j) ≤ |μ|·q^{2l} < 3p^{2k}.

   If `|μ| = 3`, as rounds 10–11 state for these families (not re-derived here):
   `p^{2k}/(24k − 6j) ≤ q^{2l} < p^{2k}`. For `(k, m) = (5, 4)`: `p⁵/10.7 ≤ q^l < p⁵`. The earlier window was
   `p^{2k−2j}/3 ≤ q^{2l}` (7C-B). This is a size statement; it excludes nothing by itself.
2. *Answer to (a) of the brief.* A lower bound of Baker type exists for every family: by (a) and Yamada's theorem
   (§7) with `Λ₁ = 12k·log z − b₁πi/2`, `|b₁| ≤ 24k + 2`:

       log|T(z)| > −(2.76701·(9π + log p) + 0.12945)·H² − 2 log π,   H = max{17, log((24k+2)/(9π + log p) + 12k/(9π)) + 2.97},

   i.e. `|T(z)| > p^{−800}·e^{−22652}` for all `k ≤ 10⁵`. With `|T(z)|p^{2k} = |μ|q^{2l}` it gives a *lower* bound for
   `q^{2l}`, weaker than the known `|T(z)| ≥ p^{−2j}/3` unless `j > 400 + 11326/log p` (`yu_numbers.txt`), and in the
   families without a root on the circle it is superseded by (c) for all `k`. It can never contradict anything:
   **no inequality in the problem forces `|T(z)|` to be small.** In the cyclotomic exceptions `T = G·T′`, the
   factor `G(z)` can be small only like `p^{−2g′}` (7C-A (a)), and `μ` contains the same factor (as in Theorem Hg41).
3. *The equality of arguments* `4k·arg π̄ + arg T(z) ≡ 4l·arg σ̄ (mod π)` is exact; it is not a small linear form.
   *The windows* bound `|k log p − l log q|` by `j log p + h log q + log 3`; for fixed `(p, q)` infinitely many `(k, l)`
   satisfy any such bound (every `l` has a `k` with `|k log p − l log q| ≤ ½ log p`). Nothing archimedean bounds `(k, l)`.

## 5. 7G-B5: fixed primes, an explicit bound

Put `C_Y(p) = (32e)⁸·3^{5/2}·log 12·log 4·p/(log p)²` (`≈ 3.40·10¹⁷` for `p = 5`), the constant of Yu's theorem (§7) for
three numbers of `ℚ(i)` and a prime of degree 1.

**7G-B5 (conditional on a quoted input: Yu's theorem in the form of Gherga–Siksek, arXiv:2207.14492, Thm 5.4, read through a
summarising tool, Yu's paper not opened, the exponent `n^{5/2}` and the division by `f log p` not checked; the
derivation from that inequality was checked by review z47; depends on 7G-B1–B3, Theorem HC Lemmas 1–2, and Theorems Hg5,
Hgl1 for the trivial cases `B < 3`).** For a primitive configuration with centre root `p^k q^l`:

    (Y_p)   4k − 2j < C_Y(p)·(log 9 + 2j log p + 3h log q)·¼·log p·log q·log(4·max(k, l)),
    (Y_q)   4l − 2h < C_Y(q)·(log 9 + 3j log p + 2h log q)·¼·log p·log q·log(4·max(k, l)).

Consequently, with `N(p, q) = ν_p(q) log p + ν_q(p) log q` and `C* = max(C_Y(p), C_Y(q))·¼ log p log q`,

    max(k, l) ≤ K₀(p, q) := the largest K with  2K < C*·(log 9 + 1.5·N(p, q) + 3 log 4K)·log 4K.

*Proof.* In 7G-B3 take `α₁ = ±c₀σ^{−b}`, `α₂ = σ̄`, `α₃ = 𝔭̄` (units at `𝔭`), exponents `1, a, −4k′`, so `B ≤ 4max(k, l)`.
`h(α₁) ≤ log c₀ + h log q ≤ log 9 + 2j log p + 3h log q` by 7G-B1 (c); `h(α₂) = ½ log q`, `h(α₃) = ½ log p`. Yu's theorem
gives `v_𝔭(Λ) < C_Y(p)·h(α₁)h(α₂)h(α₃) log B`, and `v_𝔭(Λ) ≥ 4k − 2j`. The mirror gives (Y_q). If `k ≥ l` use (Y_p),
`4k − 2j ≥ 2k`, and 7G-B2 (c): `2j log p ≤ ν_p(q) log p + log 4K`, `3h log q ≤ 1.5(ν_q(p) log q + log 4K)`; if `l > k` use (Y_q). ∎

Numbers (`yu_numbers.txt`):

| `(p, q)` | `ν_p(q), ν_q(p)` | `K₀(p, q)` | exponents left by HC2 |
|---|---|---|---|
| (5, 13) | 1, 1 | `1.43·10²¹` | `k ≥ 13` and `l ≥ 9` |
| (5, 17) | 1, 1 | `1.71·10²¹` | `k ≥ 13`, `l ≥ 8` |
| (13, 73) | 2, 2 | `8.9·10²¹` | `k ≥ 9`, `l ≥ 5` |
| (89, 97) | 1, 1 | `1.92·10²²` | `k, l ≥ 5` |
| (5, 1000033) | 1, 1 | `3.2·10²⁵` | `k ≥ 13`, `l ≥ 2` |

**What this is.** An effective version of Theorem S (`../../centre_primes/sunit_theorem/`) for two primes: there finiteness for
fixed primes came from Evertse–Schlickewei–Schmidt (ineffective); here every configuration with centre root
`p^k q^l` has `max(k, l) ≤ K₀(p, q)`. **What it is not:** useful with HC2. The range between `10⁹` and `p^{K₀}` is
not reachable by any sweep, and the usual reduction step (`p`-adic LLL) does not apply as it stands, because
`α₁` is not fixed: `c₀` ranges over the integers up to `9p^{2j}q^{2h}`. Not done: a reduction adapted to this.

**Computed in addition (`fixed_pair_sweep_100.txt`).** For the 11 primes `≡ 1 (mod 4)` below 100 and every
`k ≤ 100`, `hgfix.solve_fixed(p, k)` with the other ten primes supplied as `q` (and `H(q)` read off the
valuations): 1100 calls, 5 010 984 exact relation evaluations, **no configuration**. So for these 55 pairs there
is no configuration with `min(k, l) ≤ 100` (HC2 gives `5^k ≤ 10⁹`, `k ≤ 12`, for `p = 5`). Step A of the same runs
does not depend on `q`: for these 11 primes `p` and `k ≤ 100` no σ-side configuration exists for any `q`, `l`
(no norm was a fourth power). Depends on Theorem HC and on `hgfix.py` with a supplied list (control: 3 planted
solutions with `k ≥ 20` found).

## 6. 7G-B6: only `p` fixed, or only the exponents fixed. The negative results

**7G-B6 (a) (proved, given Yu's theorem).** For a σ-side support (`h = 0`), from (Y_p) and `|μ|q^{2l} < 3p^{2k}`:

    l < C_Y(p)·(log 9 + 2j log p)·(log p)·(k log p + 0.55)·log(4·max(k, l)) / (4(4k − 2j)) ≤ c(p)·(1 + j)·log(4k log p).

So for fixed `p`, Baker's method bounds **the exponent `l` of the other prime**, not `k`. Numerically the bound is
about `10¹⁸–10¹⁹` for `p = 5` and exceeds the trivial `l < k log p/log 5` until `k ≈ 10¹⁹` (`yu_numbers.txt`); for the
example of the brief, `(k, m) = (5, 4)`, `p ≥ 73`: Yu gives `l < 3.9·10¹⁹`, the trivial bound is `l ≤ 13`.

**7G-B6 (b) (negative; reasons, not a theorem).** No bound for `k` in terms of `p` alone can come from these
linear forms:
1. every form contains `σ̄`, of height `½ log q`, and the coefficient `c₀`, of height up to `2j log p + 2h log q`; the
   only relation between `log q` and the rest is the window `l log q ≈ k log p`. Inserting it, (Y_p) reads
   `l ≲ c(p)(1 + j)(…)log k` (sides) or `l² ≲ c(p)·h·k·log k` (interior, `h ≥ 1`): a condition on `l`, satisfied by all
   large `q`. (Y_q) has the constant `C_Y(q) ∝ q/(log q)²`, which is not bounded when `q` is free.
2. `j` and `h` are bounded only through `ν_p(q) ≤ (p − 1) log q/(2 log p)` and `ν_q(p) ≤ (q − 1) log p/(2 log q)`
   (7G-B2 (b)); neither is bounded when `q` is free.
3. For fixed `(p, k)` Theorem HC already lists all `(q, l)` exactly. The real question is uniformity in `k`: for
   fixed `p` the numbers `S_q` form, in `k`, a family of values `A·π^{4k} ± π̄^{4k}` (side supports, fixed `j`:
   a binary recurrence over `ℤ[i]` with `A = ε₁ + ε₃z^{−2j}`), and one asks that such a value be `μ` times the fourth
   power of a prime power. For fixed `(p, j)` this is a Thue–Mahler equation `μπ^{4j}Z⁴ − ε₂π^{4j}Y⁴ = A′π^{4k}` over
   `ℚ(i)` in `(Z, Y) = (σ̄^l, π̄^k)`, with finitely many `μ` (`|μ| ≤ 9p^{2j}`), so `k` is bounded effectively in terms of
   `(p, j)` by the effective Thue–Mahler theorems (Győry; Bugeaud–Győry 1996: **from memory, not opened; no
   constant computed, not written out**). With `j` free (`j ≤ k/4`), or for interior and 2b supports (where `σ^{2h}`
   enters the coefficients of the form), this reduction is not available.

**7G-B6 (c) (negative): fixed exponents, varying primes** (the situation of Theorem HgFin and of the residual
list). (Y_p) has the fixed left side `4k − 2j` and a right side growing like `p·log q/log p`: no information for
large `p`. This is the expected state of the art: for fixed `(k, l)` and support, solutions are rational points
`(z, w)` of a fixed curve of genus `≥ 3`, with `z = π/π̄` of unbounded denominator, not `S`-integral points for a
fixed `S`; Baker's method reaches integral points and unit equations, not rational points (Faltings: finite,
ineffective). **So after HC2, for every residual support, all prime pairs with `p^k, q^l > 10⁹` remain**; for the
side family `(5, 1), (5, −1), (4, ±1)`: all `p ≥ 73` with `p⁵/10.7 ≤ q^l < p⁵` (7G-B4, if `|μ| = 3`), `l ≤ 13`.

## 7. Cited theorems, and how each statement was checked

- **Yu** (K. Yu, *p-adic logarithmic forms and group varieties III*, Forum Math. 19 (2007)). Used in the form
  quoted by Gherga and Siksek, arXiv:2207.14492, Theorem 5.4 (cited there as "page 190" of Yu's paper; opened
  28 Nov 2026 through a summarising fetch tool, formula asked for twice): for non-zero `α₁, …, α_n` in a number
  field of degree `D`, a prime `𝔓` above `p`, `Λ = ∏αⱼ^{bⱼ} − 1 ≠ 0`, `B = max|bⱼ| ≥ 3`:
  `ord_𝔓(Λ) < (16eD)^{2n+2} n^{5/2} log(2nD) log(2D)·e_𝔓ⁿ·p^{f}/(f log p)²·∏ max(h(αⱼ), 1/(16e²D²))·log B`
  (their statement is for the normalised absolute value, `‖α‖ = N(𝔓)^{−ord}`; divided here by `f log p`). My memory
  of Yu's own statement has `n^{3/2}`; the larger exponent is used. Yu's paper itself was **not opened**. Another
  rendering (arXiv:1703.04950, Theorem 3.2, after Hambrook's thesis) has a different shape of constant; not used.
- **Yamada** (arXiv:1906.00419v5, Theorem 1.2; opened the same way): for `|α| = 1` not a root of unity, `b₁, b₂ ≠ 0`,
  `Λ₁ = b₂ log α − b₁πi/2`, `D = [ℚ(α):ℚ]/2`, `a = 9π + 2D·h(α)`, `b′ = |b₁|/a + |b₂|/(9π)`,
  `H = max{17, D, D(log b′ + 2.96) + 0.01}`: `log|Λ₁| > −(2.76701a + 0.12945)H²`. It recalls
  Laurent–Mignotte–Nesterenko 1995, Théorème 3 (constant 8.87, `a = max{20, 10.98|log α| + 2D h(α)}`). Used only in
  §4, consequence 2. (Here `α = z`, `D = 1`. The case `b₁ = 0` is `|z − 1| ≥ 2/√p`.)
- **Matveev** in the form of Bugeaud–Mignotte–Siksek (arXiv:math/0403046, Theorem 9.4; opened):
  `log|Λ| > −3·30^{n+4}(n+1)^{5.5}D²(1 + log D)(1 + log nB)A₁⋯A_n`, `A_j ≥ max{D h(αⱼ), |log αⱼ|, 0.16}`. **Not used:**
  no archimedean linear form in this problem is forced small (§4).
- **Laurent 2008** (Acta Arith. 133): **not opened**; its corollaries need multiplicatively independent numbers,
  and the pair `(z, −1)` is not; the relevant statement is LMN Théorème 3 / Yamada. From memory, not checked.
- **Bugeaud–Laurent 1996** (J. Number Theory 61): **not opened**. A corollary for rational integers (Bugeaud,
  Math. Proc. Cambridge 127 (1999), as quoted in arXiv:2002.11366, Proposition 2.2, opened) has the shape
  `v_p(δ₁^{b₁} − δ₂^{b₂}) ≤ 36.1·g/(F³(log p)⁴)·(max{log b′ + log(F log p) + 0.4, 6F log p, 5})²·log B₁ log B₂`. **Not used:**
  the one-logarithm statement is exact (7G-B2) and the second step has three numbers.
- **Bugeaud–Győry 1996** (Thue–Mahler): not opened; only mentioned in 7G-B6 (b) 3.

## 8. Prior art (bounded search), and what is not claimed

Searched 28 November 2026: one web search (magic square of squares / magic hourglass with "linear forms in
logarithms" or "Baker's method": results Cain arXiv:1908.03236, Rome–Yamagishi arXiv:2406.09364, nothing on this
problem); a local read-only copy of github.com/uwe-schwarz/magic-squares-of-squares at commit d35c18f (22 `.md`
files): text search for "Baker", "linear forms in log", "Matveev", "p-adic log": no occurrence (GitHub's own
code search needs a sign-in and was not used); this repository: `../sunit_r2/SUNIT_R2.md` says that Baker-type
bounds do not apply directly to the first-step divisibilities (consistent with §3: they apply to the second
step). Not searched: MathSciNet, zbMATH, Zenodo (Voronsbekher's PDF not opened), MathPages, multimagie.com.
Not claimed as new: 7G-B1 is Steps A and B (iii) of Theorem HC rewritten (and `block-balance.md` §§5–9 of that
archive has the Step-A identity and the first-step divisibility); 7G-B2 is the lifting-the-exponent lemma; the
criterion 7G-B4 (b) is in Theorem HgSide (d). 7G-B3, 7G-B4 (c) and 7G-B5 were not found in the sources read; that
is a bounded negative search.

## 9. Not done

- No reviewer, no Lean. Yu's paper not opened; the constant rests on a secondary source read through a
  summarising tool. The trivial cases `B < 3` of Yu's theorem are referred to Theorems Hg5/Hgl1, not re-derived.
- No reduction step for fixed `(p, q)`; the gap between `min(k, l) ≤ 100` (55 pairs) and `K₀ ≈ 10²¹` is open.
- 7G-B6 (b) 3 (Thue–Mahler for fixed `(p, j)`) is a sketch.
- `|μ| = 3` for the twist-±3 families is taken from rounds 10–11, not re-derived; the window is stated with `|μ|`.
- The cyclotomic exceptions (`T` with a root on the circle) have no analogue of 7G-B4 (c) here.
