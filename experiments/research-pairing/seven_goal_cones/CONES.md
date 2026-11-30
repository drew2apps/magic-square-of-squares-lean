Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# Seven squares, centre root p^k q^l: the genuine cones (round 13)

Research session, 28 November 2026. Tier D: nothing here has been read by a person or by a reviewer. No priority
is claimed; §8 says what was searched. Names carry the prefix "7G-". Depends on Theorem FC
(`../hourglass_fixed_cofactor/`, Lemmas 1–3 and Step B), on 7C-A / 7C-B / 7C-P and the residual list of
`../seven_cyclotomic/` (round 12, under review), and on the round-10 classification into shapes 2a and 2b.

**The goal (a theorem for every near-corner support, all exponents, all primes) is not reached. No support of the
residual list is closed here.** What is in this folder: the three product forms verified (7G-F); an exact
"four-integer" structure behind them (7G-W) with a new arithmetic restriction on the contents of Step B; a
classification of the 196 open sign patterns into genuine cones, strips and bounded cases, with a reduction of
two new kinds of strip to zero-dimensional systems (7G-S, reduction proved, eliminations not run); and a negative
result with its reasons (7G-N): no argument that works by bounding cofactors, and none of the divisibilities of
the web, can close the interior of a genuine cone.

## 0. Notation

`p = ππ̄`, `q = σσ̄`, `e = p^k q^l`. For a line `(m, n)` put `G(m, n) = π^{k+m} π̄^{k−m} σ^{l+n} σ̄^{l−n}` (norm `e²`), so
`G² = p^{2(k−|m|)} q^{2(l−|n|)} Π_m Σ_n`, `x = Im G²` (the deviation), `y = Re G²`, `x² + y² = e⁴`. For three lines and signs
`(e₁, e₂, e₃)`: `X_a = e_a x_a`, `Y_a = e_a y_a`,

    I = X₁ + X₂ + X₃ (the relation is I = 0),   T₀ = Y₁ + Y₂ + Y₃,   T_a = T₀ − 2Y_a  (a = 1, 2, 3).

`z = π/π̄`, `w = σ/σ̄`. The two families of the residual list that are full at neither prime:

- (α) shape 2a: lines `(k, l), (k, −l), (k−j, l−h)`, `1 ≤ j < k`, `1 ≤ h < l`;
- (β) shape 2b: lines `(k, l), (k, −(l−h)), (−(k−j), l)`, `1 ≤ j < k`, `1 ≤ h < l`

(the other representatives are obtained by `σ ↔ σ̄`). "Near-corner" means `j = h = 1`.

## 1. 7G-F: the three product forms (proved; checked on 3240 exact cases)

**Statement.** If `G_a = PQ` and `G_b = PQ̄` for Gaussian integers `P, Q`, then
`x_a + x_b = 2 Im(P²) Re(Q²)` and `x_a − x_b = 2 Re(P²) Im(Q²)`. For the support `(k, l), (k, −l), (k−1, s(l−1))`, `s = ±1`:

| pair | `P`, `Q` for `s = +1` | `P`, `Q` for `s = −1` | relation `x₁ + e₂x₂ + e₃x₃ = 0` reads |
|---|---|---|---|
| (12) | `π^{2k}`, `σ^{2l}` | same | `e₂ = +1`: `2 Im(P²) Re(Q²) = −e₃x₃`; `e₂ = −1`: `2 Re(P²) Im(Q²) = −e₃x₃` |
| (13) | `π^{2k−1}σ^{2l−1}`, `πσ` | `π^{2k−1}σ`, `πσ^{2l−1}` | `e₃ = +1`: `2 Im(P²) Re(Q²) = −e₂x₂`; `e₃ = −1`: `2 Re(P²) Im(Q²) = −e₂x₂` |
| (23) | `π^{2k−1}σ̄`, `πσ̄^{2l−1}` | `π^{2k−1}σ̄^{2l−1}`, `πσ̄` | `e₂e₃ = +1`: `2 Im(P²) Re(Q²) = −e₂x₁`; `e₂e₃ = −1`: `2 Re(P²) Im(Q²) = −e₂x₁` |

*Proof.* `G_a² ± G_b² = P²(Q² ± Q̄²)`, and `Q² + Q̄² = 2 Re Q²`, `Q² − Q̄² = 2i Im Q²`. The monomials are read off
`G(m, n)`. ∎ (`web_identities.py` part (A): `G_a = PQ`, `G_b = PQ̄` and both identities, 3240 cases.)

So the brief's (12), (13), (23) are correct, with the sign table above.

**Corollary (the divisibility of the brief; proved).** Let `s = +1`, `e₃ = +1`, `D = Re(π²σ²)` (odd, prime to `pq`). On a
configuration, for every prime power `r^t ‖ D`: `(zw)² ≡ −1` and `z^{4k} ≡ w^{4l} (mod r^t)`, hence
`z^{4(k+l)} ≡ w^{4(k+l)} ≡ 1`, i.e. `D` divides `Im π^{4(k+l)}` and `Im σ^{4(k+l)}`, each prime power of `D` dividing the
value of one cyclotomic factor. (`D | x₂` by (13); `r^t | Re(π²σ²)` is `π²σ² ≡ −π̄²σ̄²`; `r^t | Im(π^{4k}σ̄^{4l})` is
`π^{4k}σ̄^{4l} ≡ π̄^{4k}σ^{4l}`.) For `e₃ = −1` the same with `D = Im(π²σ²)`, `(zw)² ≡ +1`, for the odd part of `D`.
This `D` is the `D` of 7G-W (c) below. It gives no inequality: `D` is not a prime power (7G-N (ii)).

## 2. 7G-W: four integers

**Statement 7G-W.**

(a) *(identities, no relation assumed; checked on 11 232 exact cases, all supports of shapes 2a interior and 2b
with `k, l ≤ 3`)* For any three lines and signs, with `{a, b, c} = {1, 2, 3}`:

    T₀ = T₁ + T₂ + T₃,
    T₀·T_a  = 4t² − e⁴ + I·(I − 2X_b − 2X_c),   t = Re(G_b Ḡ_c) if e_b e_c = +1, Im(G_b Ḡ_c) if e_b e_c = −1,
    T_b·T_c = e⁴ − 4s² − I·(I − 2X_b − 2X_c),   s = Im(G_b G_c) if e_b e_c = +1, Re(G_b G_c) if e_b e_c = −1.

So on a configuration (`I = 0`) the four integers `T₀, T₁, T₂, T₃` satisfy: `T₀T_a + e⁴` and `e⁴ − T_bT_c` are squares of
even integers, for all six pairs, and `T₀ = T₁ + T₂ + T₃`. (This holds for every seven-square configuration, not
only for two-prime centres: `y_a = ±√((e² − x_a)(e² + x_a))` is the product of the two roots on line `a`.)

(b) *(valuations; proved from FC Step B; tested on 63 168 planted weighted solutions)* For a configuration of
family (α) put `S_p = T₀`, `S_q = T₂`; of family (β), `S_p = T₃`, `S_q = T₂`. Then

    S_p = c_p · p^{4k−2j},    S_q = c_q · q^{4l−2h},

with non-zero integers `c_p, c_q` prime to `pq`, and `|c_p| < 3q^{2l}/p^{2(k−j)}`, `|c_q| < 3p^{2k}/q^{2(l−h)}`.
(`c_q` is, up to sign, the content of `H′` in FC Step B (iii); the inequalities are 7C-B.)

(c) *(product; proved)* With `N = p^j q^h`:

    family (α):  c_p c_q = 4D² − N²,   D = Re(π^{2j}σ^{2h}) if e₃ = +1,  Im(π^{2j}σ^{2h}) if e₃ = −1;
    family (β):  c_p c_q = N² − 4D²,   D = Im(π^{2j}σ^{2h}) if e₂e₃ = +1, Re(π^{2j}σ^{2h}) if e₂e₃ = −1.

So `c_p c_q = ±(2D − N)(2D + N)` with `0 < |D| < N`, the two factors coprime, and `0 < |c_p c_q| < 3N²`.

(d) *(arithmetic of the contents; proved)* `c_p` and `c_q` are odd, `9 ∤ c_p c_q`, and every prime factor of `c_p c_q`
other than 3 is `≡ ±1 (mod 12)`.

*Proofs.* (a) `T₀T₁ = (Y₂+Y₃)² − Y₁² = e⁴ + 2Y₂Y₃ + x₁² − x₂² − x₃²` (use `y² = e⁴ − x²`); substitute `X₁ = I − X₂ − X₃`:
`T₀T₁ = e⁴ + 2(Y₂Y₃ + X₂X₃) + I(I − 2X₂ − 2X₃)`, and `Y₂Y₃ + X₂X₃ = e₂e₃ Re(G₂² Ḡ₃²)`, `Re(u²) = 2(Re u)² − |u|² = |u|² − 2(Im u)²`
with `u = G₂Ḡ₃`, `|u|² = e⁴`. `T₂T₃ = Y₁² − (Y₂ − Y₃)²` likewise, with `Y₂Y₃ − X₂X₃ = e₂e₃ Re(G₂²G₃²)`.

(b) Family (α), prime `p`. `Σ := e₁G₁² + e₂G₂² + e₃G₃² = π^{4k−4j}[π^{4j}κ + e₃p^{2j}V]`, `κ = σ^{4l} + e₂σ̄^{4l}`, `V = q^{2h}σ^{4l−4h}`;
`Im Σ = I = 0`, `Re Σ = T₀`. The third deviation is divisible by `p^{2j}`, so `π^{4k}κ ≡ π̄^{4k}κ̄ (mod p^{2j})`, hence
`π^{2j} | κ̄`; `κ` is `2 Re σ^{4l}` or `2i Im σ^{4l}`, so `p^{2j} | κ`. Then `Σ = p^{2j} π^{4k−4j} H″` with
`H″ = π^{4j}κ/p^{2j} + e₃V` a Gaussian integer and `π^{4k−4j}H″` real; `π^{4k−4j}` is primitive (`k > j`), so by FC Lemma 3
`H″ = c_p π̄^{4k−4j}` with `c_p ∈ ℤ`, and `T₀ = Σ = c_p p^{4k−2j}`. `Σ ≠ 0` by FC Lemma 2 (three numbers of absolute value
`e²`). `p ∤ c_p`: otherwise `π | H″`, so `π | V`. `q ∤ c_p`: modulo `σ`, `2T₀ ≡ σ̄^{4l}(π̄^{4k} + e₂π^{4k})` (the third term is
divisible by `q^{2h}`), and the first step at `q` gives `σ | π̄^{4k} − e₂π^{4k}`, so `2T₀ ≡ 2e₂π^{4k}σ̄^{4l} ≢ 0`. Size: `|T₀| < 3e²`
(three reals of absolute value at most `e²`, not all equal to it). At `q` replace line 2 by its conjugate and change its sign (`X₂` unchanged, so `I` is
unchanged, and `Y₂ → −Y₂`, which turns `T₀` into `T₂`), and repeat with the roles of `π` and `σ` exchanged. (The
divisibility also follows from 7G-B1 (b) of `../seven_goal_baker/`: each term of the oriented sum is divisible by
`σ^{4l−2h}`, and the sum is a rational integer.) Family (β): at `p` conjugate line 3, at `q`
line 2; the same computation. The argument only uses that the weights of the three lines are integers, which
is what `web_planted.py` tests (weights `(den, den, num)`); the coprimality to `pq` is not tested there.

(c) By (a) with `I = 0`: (α) `T₀T₂ = e⁴ + 2e₃ Re(G₁²Ḡ₃²)` and `G₁Ḡ₃ = p^{2k−j}q^{2l−h}π^{2j}σ^{2h}`; (β) `T₂T₃ = −e⁴ + 2e₂e₃ Re(G₂²G₃²)`
and `G₂G₃ = p^{2k−j}q^{2l−h}π^{2j}σ^{2h}`. Divide by `p^{4k−2j}q^{4l−2h}`. (`web_identities.py` part (C), 1728 cases.)
`D` is prime to `pq`, `N` is odd, so `gcd(2D − N, 2D + N) = 1`; `|D| < N` and `D ≠ 0` since `π^{2j}σ^{2h}` is primitive and
not a unit.

(d) Let `D′` be the other part (`D² + D′² = N²`), so `±c_p c_q = 3D² − D′²`. Exactly one of `D`, `D′` is even (`π^{2j}σ^{2h}` has odd real and even
imaginary part), so `3D² − D′²` is odd. A prime `r | c_pc_q` does not divide `D` (else `r | N`, but `gcd(c_pc_q, pq) = 1`), so `3 ≡ (D′/D)² (mod r)`:
`r = 3` or `r ≡ ±1 (mod 12)`. If `3 | c_pc_q` then `3 | D′`, and `9 | c_pc_q` would give `3 | D`, `3 | N`. ∎

**The same for the remaining pairs (near-corner (α), `e₂ = +1`; from (a), for the record).** `T₁ = c₁q²`,
`T₃ = c₃p²` (`c₁, c₃` integers), `c_p p^{4k−2} = c_q q^{4l−2} + c₁q² + c₃p²`, and with `Im π^{4k} = q²A`, `Re σ^{4l} = p²B`:
`c_q c₁ = (p^{2k} − 2q²A)(p^{2k} + 2q²A)`, `c_p c₃ = (2p²B − q^{2l})(2p²B + q^{2l})`. Each right side is a value of `Φ₃` or `Φ₆`,
so the "3 is a square" restriction of (d) holds for the prime factors of all four integers that do not divide `3pq`. Not machine-checked beyond part (B)
of `web_identities.py`.

## 3. Cones, strips, bounded cases (computed, exact certificates as in round 12)

For a support of family (α) or (β) and a pair of first-step factors of degrees `(d₁, d₂)` there are four integer
cofactors, each with one inequality, linear in `(log p, log q)`; with `θ = log p / log q`:

| cofactor | definition | inequality | half-line |
|---|---|---|---|
| `r₁` | `|F₁(π)| = r₁q^{2h}` | `r₁q^{2h} ≤ L₁p^{d₁/2}` | `θ ≥ 4h/d₁` |
| `r₂` | `|F₂(σ)| = r₂p^{2j}` | `r₂p^{2j} ≤ L₂q^{d₂/2}` | `θ ≤ d₂/(4j)` |
| `c_q` | `S_q = c_q q^{4l−2h}` | `|c_q| q^{2(l−h)} < 3p^{2k}` | `θ ≥ (l−h)/k` |
| `c_p` | `S_p = c_p p^{4k−2j}` | `|c_p| p^{2(k−j)} < 3q^{2l}` | `θ ≤ l/(k−j)` |

`θ_lo = max(4h/d₁, (l−h)/k)`, `θ_hi = min(d₂/(4j), l/(k−j))`. An alternative not closed by the inequalities is

- **bounded** if `θ_lo > θ_hi` (only the constants leave room: finitely many `(p, q)`);
- a **strip** if `θ_lo = θ_hi`: type I `4h/d₁ = d₂/(4j)` (this is 7C-P), type II `4h/d₁ = l/(k−j)`, type III `(l−h)/k = d₂/(4j)`;
- a **genuine cone** if `θ_lo < θ_hi`.

`cone_classify.py` on the round-12 residual list (`k, l ≤ 6`, the 66 supports that are not side supports, 196 open
sign patterns, 905 alternatives): 693 alternatives closed by proof, 4 with (C2), 8 bounded, 88 strips (36 of type I
only, 12 I/II, 12 I/III, 14 II only, 14 III only), **112 genuine cones**. Per sign pattern (worst alternative):
112 with a genuine cone, 76 with strips only, 8 bounded only. **34 supports have a genuine cone in some open
pattern; 32 supports have none** (listed at the end of `cone_classify.txt`).
`cone_landscape.py` (`2 ≤ k, l ≤ 12`, near-corner only, no pinch step): 2a: 312 of 484 sign patterns have a genuine
cone, 48 strips, 12 bounded, 112 closed; 2b: 380 of 484 cone, 44 strips, 16 bounded, 44 closed. For every
`k = l` with `4 ≤ k ≤ 12` the 2a near-corner support has a genuine cone containing `θ = 1`.

**Statement 7G-S (strips of types II and III; the reduction is proved, no elimination was run).** Write
`π = λ(1 + τi)`, `σ = μ(1 + ρi)`, `f₁(τ) = F₁(1, τ)`, `f₂(ρ) = F₂(1, ρ)`, `S_p = λ^{4k}μ^{4l}s_p(τ, ρ)`, `S_q = λ^{4k}μ^{4l}s_q(τ, ρ)`.

- Type II (`d₁·l = 4h(k−j)`): `f₁(τ)^l · s_p(τ, ρ)^h = ± r₁^l c_p^h (1+ρ²)^{2hl} (1+τ²)^{h(4k−2j)}`, and `r₁^l |c_p|^h < L₁^l 3^h`.
- Type III (`d₂·k = 4j(l−h)`): `f₂(ρ)^k · s_q(τ, ρ)^j = ± r₂^k c_q^j (1+τ²)^{2jk} (1+ρ²)^{j(4l−2h)}`, and `r₂^k |c_q|^j < L₂^k 3^j`.

Together with `R(τ, ρ) = 0` this is a system in `(τ, ρ)` alone, one for each admissible constant; `c_p`, `c_q` are
restricted by 7G-W (d). If none of the systems has an admissible rational point (in the sense of 7C-P), the
alternative has no solution for any primes.
*Proof.* Type II: `λ^{d₁}f₁ = ±r₁μ^{4h}(1+ρ²)^{2h}` and `μ^{4l}s_p = c_pλ^{4(k−j)}(1+τ²)^{4k−2j}`; raise to the powers `l` and `h`, multiply,
cancel `λ^{4h(k−j)}μ^{4hl}`. Bound: `r₁^l q^{2hl} ≤ L₁^l p^{2h(k−j)}` and `|c_p|^h p^{2h(k−j)} < 3^h q^{2lh}`. Type III is the mirror. ∎
**Not computed**: with the present constants a strip of type II or III needs between 102 and 277 values of
`|κ|` (times two signs) per alternative (`cone_classify.txt`), each a resultant of bidegree up to `(24, 24)`; this did
not fit the time box. So 7G-S closes nothing yet. (Round 12 also left 44 type-I alternatives uncomputed.)

## 4. 7G-N: why the available structure does not close a genuine cone (negative result)

(i) **No pinch inside a cone.** The four cofactor equations have the form `λ^{u}μ^{v}·g(τ, ρ) = cofactor`, with exponent
vectors `(u, v)`: `r₁: (d₁, −4h)`, `r₂: (−4j, d₂)`, `c_p: (−4(k−j), 4l)`, `c_q: (4k, −4(l−h))`. Two of them eliminate `λ, μ`
(and so give an equation in `(τ, ρ)` alone, cutting the curve `R = 0` to finitely many points) exactly when their
vectors are proportional; opposite proportional vectors are the three strip types. If the vectors are
independent, then for *every* point of the curve `R = 0` (where the two functions `g` do not vanish) and *every*
prescribed pair of cofactor values the two equations have a solution `(λ, μ)` in positive reals, unique, and
rational exactly when certain numbers are perfect powers: no condition on `(τ, ρ)`. In a genuine cone no two of
the four vectors are opposite, and the inequalities bound none of the four cofactors: each upper bound is a
monomial `p^a q^b` with `a·log p + b·log q → ∞` along every ray strictly inside the cone (the cofactor itself is that
monomial times a bounded trigonometric factor of the angles). So a
method that needs bounded cofactors (7C-P, 7G-S) cannot reach the interior of a cone; `c_p, c_q` extend the
method to the two other boundary types and no further. What remains is the curve `R_{k,l}(τ, ρ) = 0` itself
(bidegree `(4k, 4l)`): the configurations are its rational points for which `π, σ` are primes.

(ii) **The web gives no new inequality.** Every integer of §§1–2 is a monomial in `p, q` times a bounded
trigonometric factor of the angles, and each identity (7G-F, 7G-W (a), (c)) is an identity between these
factors: e.g. `c_p c_q = N²·Λ_pΛ_q` with `Λ_pΛ_q = 1 ± 2cos(·)`, `|Λ_pΛ_q| < 3`. The only gain in size is a constant: one of the
two second-step inequalities holds with `√3` in place of `3`. A divisibility "`r^t` divides one cyclotomic factor
value" bounds `r^t`, and gives a bound in `p, q` only when `r^t` is itself a power of `p` or `q`; the other integers
(`D`, `A`, `B`, `c_p`, `c_q`, `c₁`, `c₃`) are products of unknown primes. 7G-W (d) restricts those primes modulo 12, which
thins the cofactor lists of 7G-S but excludes no region of a cone.

(iii) **No induction through (13) or (23).** In the presentation `P = π^{2k−1}σ^{2l−1}`, `Q = πσ` the third Gaussian
integer `G₂ = π^{2k}σ̄^{2l}` is not a monomial in `P, Q, P̄, Q̄` (the exponents of `π̄` force no `P̄, Q̄`, then the exponents of `σ`
and `σ̄` cannot both be matched), and Step B needs a prime: "`σ̄^{2h}` divides one of two coprime factors" has no
analogue for the composite `Q`. The three presentations use three different pairs `(P, Q)`; nothing is lowered.

(iv) **No elimination of one prime.** Modulo `q^{2h}` the relation is a condition on `z` alone (the first step). To
all higher orders the `q`-adic content of the relation appears to be exactly 7G-W (b) (not proved), `S_q = c_q q^{4l−2h}` (in `ℚ_q` with `σ̄` as
uniformiser this is `H′ = c·σ̄^{4(l−h)}`); a "second-order Step B" (`z = ζ(1 + q²t)`) is the reduction of this identity
modulo `σ̄⁴` and determines `c_q` modulo `q⁴`, nothing else. The identity contains `σ` through the unit `w`, so `σ` is not
eliminated; its archimedean form is the size of `c_q`.

(v) **Experiments cannot show how the relation fails inside a cone** (heuristic, not proved). For `(k, l) = (4, 4)`,
`e₂ = +1`: the first step at `q` inside the cone needs `q² | Re π⁴ ± Im π⁴` with `q ≳ p^{3/4}`; the expected number of such
pairs with `p ≤ P` is about `(8/3)·P^{1/4}/log²P` (0.6 for `P = 2·10⁷`; found: 1, `cone_experiment.txt`), and each then
needs `p² | Re σ⁸ ± Im σ⁸` (chance about `2/p²`). The expected number of pairs passing both first steps with `p⁴ > 10⁹`
is below `10⁻⁴` by the same rough count. So in any feasible range there is no pair at which the later conditions could be
observed to fail; the first two steps already leave nothing.

**Conclusion.** For a genuine cone the question is a question about rational points on the curves `R_{k,l} = 0`
(for all `k, l` at once), and the structure found so far (first and second steps at both primes, the three
product forms, the four integers) consists of consequences of that single equation plus integrality; it yields
exact equations in `(τ, ρ)` only on the boundary rays of the cone. I did not find a contradiction, a smaller cone,
or a descent.

## 5. Experiment (`cone_experiment.py`, exact; tested, not a proof)

`(k, l) = (4, 4)`, lines `(4,4), (4,−4), (3,3)`, `e₂ = +1`, all 635 170 primes `p ≡ 1 (mod 4)` below `2·10⁷`:
20 192 pairs `(p, q)` with `q² | Re π⁴ ± Im π⁴` (66 with `q⁴`); **1 pair inside the cone** (`p = 13 732 153`, `q = 466 897`);
0 pairs with `p | Re σ⁸ ± Im σ⁸`; on the 80 768 tests `(p, q, σ, e₃)`: relation never zero; `v_q(S_q)` is 2 (76 307 times),
3 (4194), 4 (250), 5 (16), 6 (1), where a configuration needs 14; `v_p(S_p) = 0` always (needs 14).

## 6. Supports closed here

None. The residual list of round 12 is unchanged. `cone_classify.txt` adds, for each open sign pattern, the
status of every alternative (cone with its `θ`-interval / strip with type and cofactor bounds / bounded).

## 7. Not done

- No elimination for 7G-S was run (and none of the 44 type-I alternatives left by round 12); the 8 bounded
  alternatives were not enumerated.
- The genus of `R_{k,l} = 0` and its Jacobian were not computed; no Chabauty-type attempt (no tool here).
- 7G-W (b) coprimality and (d) are proved on paper only (there is no solution to test them on); (b)'s
  divisibility is tested on weighted plants; the reduction formula of 7G-S is not machine-checked.
- The cofactors `r₁, r₂` in the counts of §3 are not restricted by the congruence of their primes modulo the
  order of the cyclotomic factor; doing so would shorten the lists.
- 7C-A (b) for primes dividing the index is inherited from round 12 as is.
- No reviewer, no Lean.

## 8. Prior art (bounded search, 28 November 2026)

- Web search (two queries: magic hourglass + prime power + Gaussian integers; three Pythagorean triangles with a
  common hypotenuse and the product identity): returned Cain arXiv:1908.03236, Woll arXiv:1809.03067,
  arXiv:2310.12164, arXiv:2406.09364, arXiv:1811.04923, MathPages kmath417 and kmath511, mathpuzzle.com
  (Hess); none was opened in this round, and nothing in the titles or snippets concerns two-prime centres or the
  four integers `±y₁ ± y₂ ± y₃`.
- github.com/uwe-schwarz/magic-squares-of-squares: the directory `research/prime-support` was listed through the
  GitHub API (31 entries; the file names are those known from rounds 10–12, no new file on `p^k q^l` hourglasses);
  three code searches ("mod 12", "quadruple"/"cone", "real part") returned no result, flagged incomplete by the
  API, so they prove nothing. The web page of the repository could not be fetched (robots). Their files were not
  re-read in this round; `block-balance.md` §9 and `hourglass-sunit.md` are known (round 11) to contain Step B (i)–(ii).
- multimagie.com: the page could not be fetched (robots file unreachable). Zenodo (Voronsbekher) not opened.
- 7G-W (a) is elementary (it is Heron-type algebra on `y_a² = e⁴ − x_a²`) and may well be in the literature on
  squares in arithmetic progression with a common middle term; I did not find it stated, and claim nothing.
