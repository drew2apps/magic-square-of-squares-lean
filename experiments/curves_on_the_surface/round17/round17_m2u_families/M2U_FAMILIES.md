Written by an AI model, not read by a person.

# Theorem M2-U in families: the index of the degenerate section, (H2) for every ratio, uniform saturation

Sub-agent "g2" of research round 17 (goal 2, "Route A"), 30 November 2026. Tier D (experiment) with written
arguments (tier C at best: read by no person; reviewed once, by an AI reviewer). The census and its counts are not changed; no
existing file was edited; nothing was sent or published. No novelty or priority is claimed (section 9: the method
of sections 4 to 6 is the method of Cremona and Siksek 2006 applied to a family). Status words on every statement:
**proved** (written out here, dependencies named), **proved given X**, **computed** (exact, or floating point at
the precision stated, by a script of this folder), **tested on N**, **heuristic**, **obstacle**.
**Revised after the hostile review `REVIEW_G2_by_g2check.md`** (11 corrections, none affecting a theorem; the
list is in `NOTES.md`, "Review and corrections"). Passages taken from the review are credited "review, item n".
*Precision:* PARI functions called from Python (`ellheight`, real roots, logarithms: every `ĥ`, `λ`, `N`, `K`
below) run at 64 bits, about 19 digits, and are then doubles; only the grid of G2-5 and the σ-function formula
of G2-4 are evaluated at 50 digits (review, item 2). The smallest margin that matters is `1.2·10⁻³`.

**Kill-test verdict (first paragraph, as asked): NOT KILLED; the lane passes its kill test, and by a wide margin.**
The index of the degenerate section in `E_a(ℚ)` modulo torsion was computed with a certificate at every
exceptional ratio with `r ≤ 120`, both types (5,860 curves; `G2_index.py`): **the section is saturated at every
one of them (indivisible modulo torsion; index 1 wherever the rank is 1): 5,860 of 5,860, among them the 849 + 986 = 1,835 curves with rank
bound 1, at one of the two ratios for 1,559 of 2,930 pairs** (the counts of round 16). No ratio was found where
the section is divisible by any prime. The certified bound `N` for the index (from a lower bound for
canonical heights proved given two quoted lemmas, G2-7) is at most 13 (square type) and 15 (twice-square type; 8 on the curves of rank bound 1);
the largest prime that had to be tested is **13**; and `N` does not grow with `max(r, s)`: `N ≤ 0.77·e` for
`r ≥ 11`, where `e ∈ {4, 8, 12, 16, 20, 24, 40}` is the least common multiple of the exponents of the component
groups, a function of the valuations of `m`, `n`, `k` only (`e = 4` at 87 % of the curves, and then `N ≤ 3`
for `r ≥ 3`).
A sharper, reduction-free criterion (G2-8) excludes every odd prime at **101,528 of the 101,530 curves with
`r ≤ 500`** with no auxiliary prime at all (the two exceptions are the two curves of `(r, s) = (2, 1)`, settled
by `G2_index.py`). So the index is bounded, and what bounds it is explicit.

**What this does to Theorem M2-U.** Its hypothesis (H1) ("rank 1, torsion `E_a[2]`, section saturated at every
prime") **is reduced to "rank exactly 1" for every `r ≤ 500` (computed), and for `r > 500` under the explicit
conditions of G2-F** (a sieve condition on `mnk`; on the twice-square type one more inequality for `p = 3`, and
for `p = 3` a condition on the reduction at 2 that is proved only on the square type with `4 | rs`). Uniform for
every ratio: (H2) (G2-K), torsion (G2-3), the prime 2 (G2-1, G2-2). The odd primes (G2-8): proved, given the
quoted theorems and **without** the computed range G2-5, for `r ≥ 31` (square type) and `r ≥ 172` (twice-square
type) by G2-9′; with the sharper thresholds `r ≥ 24`, `r ≥ 142` only **given the computed range G2-5** (G2-9);
computed for every `r ≤ 500`. What remains per ratio is the rank certificate, and that is a parity condition
which no congruence class controls (round 16, M2-10). Section 8 states the family theorems.

Contents: 1 notation; 2 torsion and the prime 2; 3 the kill test; 4 the height of the section; 5 (H2); 6 a lower
bound for all points and the saturation criterion; 7 division curves and the general theorems; 8 families and
counts; 9 prior art; 10 not done.

## 1. Notation

As in round 16 (`MOONSHOT_M2.md` §11). `(r, s)` coprime, opposite parity, `r > s > 0`; `k = r² + s²`;
`M = max(r, s) = r`. Square type: `(m, n) = (r² − s², 2rs)`, `S = m² + n² = k²`. Twice-square type:
`(m, n) = (r² + 2rs − s², r² − 2rs − s²)`, `S = 2k²` (`n` may be negative; `m > k`). `D₀ = m² − n² = d·w²` with
`d` squarefree (with the sign of `D₀`) and `w > 0`. `c = 2Sm²n²`,

    E_a:  Y² = (X + c)(X + 2Sm⁴)(X + 2Sn⁴),   e = (e₁, e₂, e₃) = (−c, −2Sm⁴, −2Sn⁴).

Sections: `G = (c, 2ck³)` (square type, `t = 1`); `G_d = (0, 2cmnk)` (twice-square type, `t = 0`), `G_d = 2R`
with `R = (s₁s₂ + s₁s₃ + s₂s₃, (s₁+s₂)(s₁+s₃)(s₂+s₃))`, `(s₁, s₂, s₃) = (2kmn, 2km², 2kn²)`. "The section" of a
ratio is `σ = G`, resp. `σ = R`. `ĥ` is PARI's canonical height (`ĥ = lim h(x(2ⁿP))/4ⁿ`, `h(a/b) = log max(|a|, |b|)`),
twice Silverman's. `K = (B + U + 2 log c)/ĥ(G)`, resp. `/ĥ(G_d)`, with `B, U` the repository's height-difference
bounds on the model `E_a` (`exact_last_pair.height_bounds`). (H2): `K < 48`; (H2′): `K < 24`.

**The twisted Frey model.** `E_a` is isomorphic over `ℚ` to

    E^(D):  y² = x (x + D m²)(x − D n²),   D = 2d (square type),   D = d (twice-square type)

(the root `e₁` goes to `0`; `x = (X − e₁)·D/(2S·D₀)`), with `Δ(E^(D)) = 16·D⁶·m⁴n⁴(m² + n²)²`. On it
(sympy identities, `G2_heights.py` part A):

| | `x(σ')` | `x(2σ')` | `x(4σ')` |
|---|---|---|---|
| sq, `σ' = G` | `4m²n²/w²` | `k⁴/(4w²)` | `(k⁸ + 64D₀²m²n²)² / (4wk²(3m² − n²)(m² − 3n²))²` |
| tw, `σ' = G_d` | `m²n²/w²` | `(m⁴ − m²n² + n⁴)²/(2mnw)²` | `N₁₆²/(4mnw·(m⁴−m²n²−n⁴)(m⁴−m²n²+n⁴)(m⁴+m²n²−n⁴))²` |

`N₁₆ = m¹⁶ − 4m¹⁴n² + 10m¹²n⁴ − 13m⁸n⁸ + 10m⁴n¹² − 4m²n¹⁴ + n¹⁶`; `y(G) = 4m²n²k²/w³`, `y(G_d) = m³n³/w³`.
`E^(D)` is minimal at every odd prime (at `p | d`: `v_p(Δ) = 6`; at `p | mnk`: `v_p(c₄) = 0`).

**G2-0 (the prime 2; proved; the argument is the reviewer's, review item 4(i)).** At every exceptional ratio,
both types, `E^(D)` is minimal at 2 and its reduction at 2 is additive; so the Tamagawa number at 2 is at most
4, and the reduced minimal model is a translate `x = x′ + ρ` (`u = 1`) of `E^(D)` up to `y → y + sx + t`.
*Proof.* An equation integral at 2 has `c₄` odd or `8 | c₄` (`a₁` even gives `4 | b₂`, so `16 | b₂²` and
`8 | 24b₄`). `E^(D)` has `c₄ = 16D²(m⁴ + m²n² + n⁴)`, so `v₂(c₄) = 6` (square type), `4 + 2v₂(d)` (twice-square
type), and `v₂(Δ) = 10 + 4v₂(n)`, resp. `6 + 6v₂(d)`. A model smaller by `u = 2` would have `v₂(c₄) = 2`
(impossible) or `v₂(c₄) = 0` with `v₂(Δ) = −6` (impossible). So `E^(D)` is minimal at 2, and `v₂(c₄) > 0`:
additive. ∎ Computed before the review: `u = 1` at all 101,530 curves with `r ≤ 500` (`G2_criterion.txt`, the
line "e3 / (2|d|k²/3)"); types `I_8^*` (`rs ≡ 2 mod 4`), `I_{4v}^*` (`4 | rs`, `v = v₂(n)`), resp. `III`, `I_2^*`,
at the 8,252 curves of the two tables; the reviewer: the same at 64,990 curves (`r ≤ 400`).

## 2. Torsion and the prime 2 (task 3a, `p = 2`; task 4, "G is never torsion")

**G2-1 (square type; proved in round 16, `REVIEW_M2U.md` CK2-3; restated).** `G ∉ 2E_a(ℚ) + E_a[2]` at every
square-type ratio.

**G2-2 (twice-square type; proved given that three elliptic curves, two of conductor 32 and one of conductor
128, have rank 0, which is PARI's `ellrank` bound `[0, 0]` here: a 2-descent bound; review, item 9).** `R ∉ 2E_a(ℚ) + E_a[2]` at every twice-square ratio.
*Proof.* The 2-descent map `P ↦ (x(P) − e_i)_i ∈ (ℚ*/ℚ*²)³` is injective on `E_a(ℚ)/2E_a(ℚ)`. With
`A = r² − s²` (so `m + n = 2A`, `m − n = 4rs`, `D₀ = 8rsA`): `x(R) − e₁ = (s₁+s₂)(s₁+s₃) = 4k²mn(m+n)²`,
`x(R) − e₂ = 8k⁴m(m+n)`, `x(R) − e₃ = 8k⁴n(m+n)`, so the class of `R` is `(mn, mA, nA)`. The classes of the
points of order 2 are `(−1, D₀, −D₀)`, `(−D₀, 2, −2D₀)`, `(D₀, 2D₀, 2)`, i.e. `(−1, 2rsA, −2rsA)`,
`(−2rsA, 2, −rsA)`, `(2rsA, rsA, 2)`. If the class of `R` were one of the four:
(i), (ii) `mn = ±□`: `x = r/s` is a point of `y² = ±(x⁴ − 6x² + 1)`. Both quotients `Y² = X(X² − 6X + 1)` and
`Y² = W(W² + 6W + 1)` (`X = x²`, `W = −x²`) have rank 0; their torsion points give `x ∈ {0, ∞}`, resp.
`x = ±1`: `rs = 0` or `r = ±s`, not an exceptional pair.
(iii) third coordinate: `−rs·n = □`: `y² = −x(x² − 2x − 1)`; (iv) second coordinate: `rs·m = □`:
`y² = x(x² + 2x − 1)`. Both are `Y² = X³ + 2X² − X` (conductor 128, rank 0, torsion `{O, (0, 0)}`): `x ∈ {0, ∞}`. ∎
Computed check: 4,582 of 4,582 twice-square ratios with `r ≤ 150` (`G2_heights.txt`, part D) and 2,930 of 2,930
with `r ≤ 120` (`G2_index.txt`).

**G2-3 (torsion; proved given Mazur's theorem and that `Y² = X(X − 1)(X − 4)`, conductor 48, has rank 0: PARI's
bound `[0, 0]`).** `E_a(ℚ)_tors = E_a[2]` at every exceptional ratio (indeed for all coprime `m, n` with
`mn(m² − n²) ≠ 0` for which there is no point of order 4). Hence `G`, `G_d`, `R` have infinite order at every
ratio, and **`rank E_a(ℚ) ≥ 1` always**: "rank exactly 1" is certified by an upper bound 1 alone.
*Proof.* No point of order 4: round 16, CK2-2 (proved). By Mazur the torsion is `ℤ/2 × ℤ/2N`, `N ≤ 4`; it
remains to exclude a point of order 3. *Lemma.* `y² = x(x + M)(x + N)` has a rational point of order 3 iff
`{M, N} = {c²t(t + 2), c²(2t + 1)/t²}` for rational `c, t ≠ 0`. (A point `(x₀, y₀)` has order 3 iff its tangent
`y = λx + ν` meets the curve three times there: `x(x+M)(x+N) − (λx+ν)² = (x − x₀)³`. The constant term gives
`x₀³ = ν²`, so `x₀ = c²`, `ν = ±c³`; with `M = c²M′`, `N = c²N′`, `λ = ±cλ′` the other two coefficients give
`M′ + N′ = λ′² − 3`, `M′N′ = 3 + 2λ′`, whose discriminant `(λ′ + 1)³(λ′ − 3)` must be a square, i.e.
`λ′ = t + 1 + 1/t`, and then `{M′, N′} = {t(t+2), (2t+1)/t²}`; the converse is the identity checked in
`G2_heights.py` part F.) Here, with `e₁` moved to 0, `M/N = (e₁ − e₂)/(e₁ − e₃) = −m²/n²`, so
`−t(t + 2)(2t + 1)` is a non-zero rational square: a point with `y ≠ 0` of `y² = −t(t+2)(2t+1)`, i.e. of
`Y² = X(X − 1)(X − 4)` (`X = −2t`). That curve has rank 0 and torsion `(ℤ/2)²`: no such point. ∎
Computed check: PARI's `elltors` is `(ℤ/2)²` at 9,164 of 9,164 curves with `r ≤ 150`.
(The Lemma is a re-derivation of a statement I remember from Ono's "Euler's concordant forms"; not opened.)

## 3. The kill test: the index at every ratio with `r ≤ 120` (task 1)

`G2_index.py` (table `G2_index.jsonl`, one line per curve; summary `G2_index.txt`; 25 minutes). Per curve:
PARI's `ellrank` bounds; `ĥ(σ)`; the lower bound `λ` of G2-7 (closed form, no point search; the single curve
where it gives nothing, `(2, 1)` twice-square, uses a search of all `x = a/d²` up to naive height `B_∞ + 2`);
`N = ⌊(ĥ(σ)/λ)^½⌋`; saturation at every prime `ℓ ≤ N` (`ℓ = 2` by the exact descent classes, `ℓ` odd by an
auxiliary prime `q` with `ℓ | #E(F_q)` and `(#E(F_q)/ℓ)·σ ≠ O` mod `q`); as a redundancy, saturation at every
prime `≤ 47` as well.

**G2-K1 (computed; a certificate given the quoted theorems of G2-7; floating point (64-bit PARI values,
doubles) only in `ĥ`, `λ`, `N`, smallest margin `N + 1 − (ĥ/λ)^½ = 0.0012`; and every prime `≤ 47` was tested
as well, so the margin cannot matter).** "Certified" means: `σ = jP + T` with `P` rational and `T` torsion
forces `j = ±1`. Where the rank is 1 this is "index 1"; at the 4,025 curves whose rank bound is `≥ 2` the word
"index" has no meaning and the statement is only that the section is indivisible (review, item 6).

| | curves | section indivisible modulo torsion (index 1 if rank 1) | divisible by a prime | `N` max | largest prime needed | `e` values (counts) |
|---|---|---|---|---|---|---|
| sq, all | 2,930 | 2,930 | 0 | 13 | 13 | 4 (2,475), 8 (410), 12 (32), 16 (7), 20 (1), 24 (5) |
| tw, all | 2,930 | 2,930 | 0 | 15 | 13 | 4 (2,602), 8 (292), 12 (31), 16 (3), 20 (1), 40 (1) |
| sq, rank bound 1 | 849 | 849 | 0 | 13 | 13 | 4 (703), 8 (132), 12 (9), 16, 20 (1 each), 24 (3) |
| tw, rank bound 1 | 986 | 986 | 0 | 8 | 7 | 4 (865), 8 (101), 12 (18), 16, 20 (1 each) |

Pairs with rank bound 1 at one of the two ratios: **1,559; section certified a generator modulo torsion (given
rank 1) at such a ratio: 1,559.** Torsion
`E_a[2]` (gcd of 40 point counts): 5,860 of 5,860. Largest auxiliary prime used: 233. Histogram of the largest
prime that had to be tested: square type 2 (2,469 curves), 3 (395), 5 (48), 7 (12), 11 (1), 13 (5);
twice-square type none (2,557), 2 (44), 3 (308), 5 (19), 7 (1), 13 (1).
*Growth with `M`* (the maximum of the unrounded `(ĥ/λ)^½/e` over the curves with `M` in the range; review, item 10): square type 1.84 (`M ≤ 10`), 0.77
(11 to 30), 0.75, 0.68, 0.72 (91 to 120); twice-square type 1.00, 0.61, 0.54, 0.55, 0.53. The mean of `N` is flat
(2.4, resp. 1.25). So the prime bound does not grow with `M`; it grows only with `e`, i.e. with the largest
valuation `v_ℓ(mnk)`: `N ≈ 0.55·e` to `0.75·e`, in agreement with G2-7 (`ĥ(σ)/λ → e²·(log k)/(log e₃ − B_∞)`).
*Sample to `r ≤ 500`* (every 40th pair with `120 < r ≤ 500`: 1,196 pairs, 2,392 curves, with `ellrank`;
`G2_index_sample500.txt`): the section indivisible at 2,392 of 2,392; `N ≤ 13`; largest prime needed 13;
`max (ĥ/λ)^½/e` = 0.68 (square type), 0.50 (twice-square type): no growth.

The kill conditions ("an unbounded index, or divisibility at primes not explained by a finite set") are not met:
there is no divisibility at all, and G2-8, G2-9 say which primes could ever divide.

## 4. The canonical height of the section, exactly (task 2)

Néron's local heights `λ̃_v` in the normalisation independent of the model (`ĥ = 2·Σ_v λ̃_v`). Quoted
(Silverman, *Advanced Topics*, VI.1.1 and VI.4.1; **from memory, not opened**; consistent under scaling and
checked numerically below): (a) `λ̃_v(2P) = 4λ̃_v(P) − log|2y(P)|_v + ¼·log|Δ|_v`; (b) for non-archimedean `v`
and a `v`-integral equation, if `|x(P)|_v > 1` then `λ̃_v(P) = ½·log|x(P)|_v − (1/12)·log|Δ|_v`; if the
equation is `v`-minimal, `x(P)` is `v`-integral and `P` reduces to a non-singular point, then
`λ̃_v(P) = −(1/12)·log|Δ|_v`.

**G2-4′ (proved; no local-height formula is used; the statement and its proof are the reviewer's, review
item 8).** `2G`, resp. `2G_d = 4R`, reduces to a non-singular point of the minimal model at every prime; hence
`2σ′`, `4σ′ ∈ E⁰(ℚ_p)` for every `p`.
*Proof.* On `E^(D)` (minimal at every prime, G2-0): at odd `p | mn` the node is `x ≡ 0` and `x(2G) = k⁴/(4w²)` is
a unit, resp. `x(2G_d) = q²/(2mnw)²`, `q = m⁴ − m²n² + n⁴`, has a pole; at `p | k` the node is `x ≡ −Dm²` (a unit)
and `x(2G) ≡ 0`, resp. `x(2G_d) ≡ −9m⁴/(4w²)`, which equals `−Dm²` only if `p | m`; at odd `p | d` the cusp is
`(0, 0)` and `x(2σ′)` is a unit or has a pole; at 2, `x(2σ′)` has a pole (`w` odd on the square type; `2mnw`
even), and a pole remains a pole on the reduced minimal model. ∎
G2-6, G2-K, G2-8 and G2-9′ use G2-4′ only; G2-4 itself (and so G2-5, G2-9) keeps the two formulas from memory.

**G2-4 (the structure of the height; proved given (a), (b); the identity tested on 1,474 curves to `10⁻¹⁴`, and
by the reviewer on 364 curves with `2λ̃_∞` from the series instead of the σ-function).**

    square type:        ĥ(G)   = 2λ̃_∞(G)   + log|m² − n²| − ⅓·log(|m|·n·k) + ⅔·log 2  =  log k + α(μ*),
    twice-square type:  ĥ(G_d) = 2λ̃_∞(G_d) + log|m² − n²| − ⅓·log|mn| + ⅔·log k + log 2 = 2·log k + α′(μ),

where `μ* = max(m², n²)/k²` (square type), `μ = m²/(2k²)` (twice-square type), both in `(½, 1)`, and `α`, `α′`
are functions of one real variable: on the real curve `C_μ: y² = x(x + μ)(x − ν)`, `ν = 1 − μ`,

    α(μ)  = 2λ̃_∞(C_μ; x = 2μν/(μ − ν)) + log(2μ − 1) − (1/6)·log(μν) + ⅔·log 2,
    α′(μ) = 2λ̃_∞(C_μ; x =  μν/(μ − ν)) + log(2μ − 1) − (1/6)·log(μν) + (5/3)·log 2,

`λ̃_∞(z) = −log|σ(z)| + η₁z²/(2ω₁) − (1/12)·log|Δ|` (`z` the elliptic logarithm; the formula the script uses).
`ĥ(R) = ĥ(G_d)/4`.
*Proof.* On `E^(D)` apply (a) to `P = σ'` and (b) to `2σ'`, prime by prime, with the table of section 1.
Square type, `p` odd, `p^a ∥ m` (or `n`, or `k`): `x(2G) = k⁴/(4w²)` is a `p`-unit (resp. `≡ 0`) and the node
is at `x ≡ 0` (resp. at the unit `−2dm² ≡ 2dn²`), so `2G` reduces to a non-singular point:
`λ̃_p(2G) = (a/3)·log p`; `v_p(2y(G)) = 2a`, `v_p(Δ) = 4a`; (a) gives `λ̃_p(G) = ¼(a/3 − 2a + a) = −a/6`.
`p | D₀` odd, `b = v_p(w)`, `δ = v_p(d)`: `2G` has a pole of order `2b` or (if `b = 0`) reduces to a
non-singular point of `y² = x³`: `λ̃_p(2G) = b + δ/2`; `v_p(2y) = −3b`, `v_p(Δ) = 6δ`:
`λ̃_p(G) = b + δ/2 = ½·v_p(D₀)`. `p = 2`, `v = v₂(n) ≥ 2`: `x(2G)` has the pole `4`:
`λ̃₂(2G) = 1 + (10 + 4v)/12`; `v₂(2y) = 3 + 2v`, `v₂(Δ) = 10 + 4v`: `λ̃₂(G) = ⅓ − v/6`. Sum:
`½·log|D₀| − (1/6)·log(|m|nk) + ⅓·log 2`. Twice-square type the same way with `x(2G_d) = q²/(2mnw)²`,
`q = m⁴ − m²n² + n⁴` (odd, prime to `mnw`, and to `k` since `3 ∤ k`): `−a/6` at `p^a ∥ mn` (pole of order `2a`),
`+a/3` at `p^a ∥ k`, `½·v_p(D₀)` at odd `p | D₀`, `½·v₂(D₀) + ½` at 2. The archimedean term is invariant under
`(x, y) → (u²x, u³y)`; dividing `x` by `2|d|k²` gives `C_μ` and the stated points (for `m < n` on the square
type the roles of `μ, ν` are exchanged). ∎
*Tests* (`G2_heights.txt`, part B): the two displayed identities with PARI's `ellheight` and the σ-function
formula on 737 + 737 curves (`r ≤ 60`): largest difference `7·10⁻¹⁵`; `ĥ − log k = α(μ*)`, resp.
`ĥ − 2 log k = α′(μ)` with `α, α′` evaluated on the real curve `C_μ`: 262 curves, largest difference `2·10⁻¹⁵`.
The proof also shows that **`2G` (resp. `2G_d = 4R`) lies in `E⁰(ℚ_p)` for every prime `p`**, 2 included
(used in G2-8).

**G2-5 (the range of `α`, `α′`; computed on 1,999 grid points of `(½, 1)` and at `½ + 10⁻ʲ`, `1 − 10⁻ʲ`,
`j ≤ 30`, 50 digits; not interval arithmetic, not proved).** `0 ≤ α(μ) ≤ 0.23105` (maximum at `μ ≈ 0.933`;
`α → 0` at both ends, like `0.9·(μ − ½)` at `½` and slowly at 1); `0 ≤ α′(μ) ≤ log 2` (increasing, `α′(1⁻) = log 2`).
So, **given G2-5**: `log k ≤ ĥ(G) ≤ log k + 0.2311` and `2 log k ≤ ĥ(G_d) ≤ 2 log k + log 2`; in particular
`ĥ(G) > 2 log M` and `ĥ(G_d) > 4 log M` at every exceptional ratio: the non-explicit `O(1)` of Tate's theorem in
`MOONSHOT_M2.md` §11 is `log(1 + s²/r²) + α ∈ (0, 0.93)`, resp. `2·log(1 + s²/r²) + α′ ∈ (0, 2.08)`
(round 16's fitted ranges were `[0.13, 0.82]` and `[0.02, 1.38]`).

**G2-6 (lower bounds with every constant proved; proved given the two quoted lemmas (CS1), (CS2) of section 6
and G2-4′; no formula from memory).**
With `j = 256(m⁴ + m²n² + n⁴)³/(m⁴n⁴S²)`:

    ĥ(G)   ≥ log k   − (2.640 + ¼·log j)/16  ≥ (31/32)·log k − 0.295,
    ĥ(G_d) ≥ 2·log k − (2.640 + ¼·log j)/16  ≥ (31/16)·log k − 0.295.

*Proof.* `Q = 4G` lies in `E⁰(ℚ_p)` for every `p` (G2-4′) and in the identity component of `E(ℝ)`. On the
reduced minimal model (`x = u²x′ + ρ`; `u = 1` by G2-0, and the argument below also covers `u = 2`; `ρ ≤ 0`
because `a₂(E^(D)) = D·D₀ ≥ 14`), by (CS1), (CS2):
`ĥ(Q) ≥ h(x′(Q)) − B_∞`, `B_∞ = ¼·log j + log 2 + 1.946` (`|b₂| ≤ 5` on a reduced model; `j ≥ 1728`).
`x(4G) = N²/Den` with `N = k⁸ + 64D₀²m²n²` odd and prime to `Den = (4wk²(3m² − n²)(m² − 3n²))²` (the resultants of
`N` with `k²`, `3m² − n²`, `m² − 3n²`, `m² − n²` are powers of 2 times powers of `n`, and by the symmetry
`m ↔ n` of `m`; `gcd(m, n) = 1`), so
`x′(4G) = (N² − ρ·Den)/(u²Den)` is in lowest terms and `h(x′(4G)) ≥ log N² ≥ 16·log k`. Hence
`16·ĥ(G) ≥ 16 log k − B_∞`. Finally `¼ log j ≤ 2 log 2 + log(k²/(|m|n))` and `|m|n = 2rs(r² − s²) ≥ 2r(r² − 1) ≥ 0.53·k^{3/2}`.
Twice-square type: `x(4G_d) = N₁₆²/(…)²` in lowest terms (`N₁₆` odd; resultants powers of 2 times powers of `n`;
`N₁₆ ≡ n¹⁶` modulo `m² − n²`), `N₁₆ = (2k²)⁸·P(μ)` with `P(μ) − 1/256 = (2μ − 1)²·(a sextic without real root)/256 ≥ 0`,
so `h(x′(4G_d)) ≥ 32·log k`; and `¼ log j ≤ 2 log 2 + log(2k²/|mn|) ≤ 3 log 2 + log k` (`|mn| ≥ m > k`). ∎
Tested: no violation at 4,582 + 4,582 curves (`r ≤ 150`); least slack 0.28, resp. 0.29.

## 5. (H2) at every exceptional ratio (task 2)

**G2-K (Theorem; proved given (CS1), (CS2), G2-4′ and the formula of `B`, `U` as the repository defines them,
for `k ≥ 11`, resp. `k ≥ 19`; computed for the four curves below that).** (H2) holds at every square-type
exceptional ratio and (H2′) at every twice-square exceptional ratio: `K < 48`, resp. `K < 24`, for **all**
`(r, s)`. There is no `H₀`.
*Proof.* (1) *Numerator (proved by hand, from `Δ(E_a) = 2¹⁰S⁸m⁴n⁴(m² − n²)⁶`, `b₂/12 = (2S/3)(m⁴ + m²n² + n⁴)`,
the `j` above and `jsize ≤ 256(m⁴ + m²n² + n⁴)³`).* Write `m² = μ·S`, `n² = ν·S`, `Q = 1 − μν ≤ 1`. In
`common = log|Δ|/6 + log⁺|j|/6 + log⁺|b₂/12| + log 2` the terms `log(μν)` of `Δ` and of `j` cancel:
square type `common = 12 log k + log(32/3) + (3/2)·log Q + log|μ − ν|`; so

    B + U + 2 log c = 2·common + (1/12)·log(jsize) + 4.086 + 2 log c ≤ 37·log k + 7.896      (square type),
                                                                    ≤ 37·log k + 20.72      (twice-square type)

(square type: `2 log(32/3) + ⅔ log 2 + 4.086 + 2 log(2μν)`, `2μν ≤ ½`; twice-square type:
`2·(6 log 2 + log(32/3)) + (7/6)·log 2 + 4.086 + 2 log(16μν)`, `16μν ≤ 4`). Round 16 had `82·log M + 32.08` (resp. `47.3`);
`37·log k ≤ 74·log M + 25.7`. (2) With G2-6: `K < 48` as soon as `37L + 7.896 < 48·((31/32)L − 0.295)`,
`L = log k`, i.e. `L > 2.33`, `k ≥ 11`: every pair but `(2, 1)`. `K < 24` as soon as
`37L + 20.72 < 24·((31/16)L − 0.295)`, i.e. `L > 2.93`, `k ≥ 19`: every pair but `(2, 1), (3, 2), (4, 1)`.
(3) Directly (PARI at 64 bits, about 19 digits): `K = 36.90` at `(2, 1)` square type; `K = 19.27, 20.00, 19.57` at the three
twice-square ratios. ∎
*Computed, independently of the proof* (`G2_heights.txt`, part C): at all 4,582 pairs with `r ≤ 150`:
`K ∈ [35.68, 37.08]` (square type), `K ∈ [17.09, 20.02]` (twice-square type); the numerator bound has slack
`≥ 2.93`, resp. `≥ 2.58`. Given G2-5, `limsup K = 37`, resp. `18.5` (round 16: `limsup ≤ 41`, `20.5`). It is
not a limit (review, item 1; my first version said `K → 37`, which is false): the numerator is
`37 log k + C(μ)` and `C(μ)` contains `2 log(2μν) + 2 log|μ − ν|`, resp. `2 log(16μν) + …`, not bounded below.
Along `s = 1` (square type, `2μν ≈ 8/k`) `K → 35`; along the convergents of `1 + √2` (twice-square type,
`n = ±1`, `16μν ≈ 8/k²`) `K → 16.5`; the reviewer observed `K = 35.29` and `16.71` at `r ≈ 10⁶`. Nothing
depends on it.
What is *not* certified: (H2) is evaluated in floating point at the four small curves (margins 11 and 4).

## 6. A lower bound for every point, and saturation without auxiliary primes (task 3)

Quoted from Cremona–Prickett–Siksek 2006 (eq. (1), Theorem 2, Table 1, Theorem 15), as the repository quotes
them in `exact_last_pair.lam_exact` (reviews z26, z43 checked the constants against Sage) and as the reviewer
read them in the paper through the fetch tool (review, item 7; I did not open the paper): on a reduced minimal
model
(CS1) `ĥ(Q) = h(x(Q)) − Ψ_∞(Q) − Σ_p Ψ_p(Q)`; `Ψ_p(Q) = 0` if `Q ∈ E⁰(ℚ_p)` (the model is minimal at `p`), and
`0 ≤ Ψ_p(Q) ≤ (n/4)·log p` at a prime of type `I_n` (Table 1: `n/4` for `n` even, `(n² − 1)/(4n)` for `n` odd);
(CS2), for an integral equation: `Ψ_∞(Q) ≤ B_∞ := ¼·log⁺|j| + log⁺|b₂/12| + log 2* + 1.946` (Theorem 15, which is
Silverman's bound; it has one more term, `(1/6)·log⁺|Δ⁻¹|`, which is zero for an integral equation).
(CS2) is used here only for points of the identity component of `E(ℝ)`. Cremona–Siksek's Lemma 1 is the first
half of (CS1); their Lemma 3 bounds `Ψ_∞` by their own constant, not by `B_∞`: (CS2) is Theorem 15 of the
three-author paper only. The reviewer also tested (CS2) directly on 116,800 real points of 292 curves (largest
`Ψ_∞ − B_∞ = −3.81`). G2-4 agrees with (CS1) on the component `n/2`, where it gives the term `−a/6`.

**G2-7 (lower bound; proved given (CS1), (CS2) and the Kodaira–Néron table of component groups).** Let `e` be
the least common multiple of 2 and of the exponents of the groups `E(ℚ_p)/E⁰(ℚ_p)`, and `e₃` the largest real
root of the 2-division polynomial of the reduced minimal model. For every point `P` of infinite order
`ĥ(P) ≥ λ := (log e₃ − B_∞)/e²`. Hence, if `σ = jP + T` with `T` torsion, `j ≤ (ĥ(σ)/λ)^½`.
*Proof.* `Q = eP` lies in every `E⁰(ℚ_p)` and in the identity component of `E(ℝ)`, where `x ≥ e₃`;
`ĥ(Q) ≥ log x(Q) − B_∞`. ∎ Here `e₃ ≥ |d|k²/6 − 5/12` (the roots of `E^(D)` span `2|d|k²`; `u ≤ 2`), so `λ > 0`
except for very small `k`; by G2-0 in fact `u = 1` and `e₃ ≥ (2|d|k² − 5/4)/3`; computed:
`e₃ ∈ [1, 1.5]·(2|d|k²/3)` at all 101,530 curves with `r ≤ 500`. At odd
primes the types are `I_{4a}` (`p^a ∥ mnk`; group cyclic of order `4a` or of order ≤ 2) and `I_0^*` (`p | d`);
at 2 the reduction is additive (G2-0), with computed types `I_{4v}^*`, `v = v₂(n)` (square type), `III` and
`I_2^*` (twice-square type), exponent 2.
So `e = lcm(2, 4·v_ℓ(mnk) : ℓ odd, split)` (`e ≥ 4` at every curve computed): **the index bound depends on the
valuations of `m`, `n`, `k` and on nothing else**. *Attempt to falsify* (`G2_lowerbound_test.txt`): 831 curves with `r ≤ 45`, 672 of them with
points other than the section, 40,860 combinations of PARI's points: no height below `λ` (smallest ratio 2.6);
planted multiples `pσ` (`p = 3, 5, 7`, 2,493 cases): the bound never declares one saturated.

**G2-8 (the criterion for an odd prime; proved given (CS1), (CS2), G2-4′; no formula from memory, no use of
G2-5 or of saturation).** Let `p` be an odd prime, `q₀ = 2`
(square type), `q₀ = 4` (twice-square type), and

    W_p = Σ (n_ℓ/4)·log ℓ   over the primes ℓ of type I_{n_ℓ} whose Tamagawa number is divisible by p
        ≤ log P_p,   P_p := ∏ { ℓ^{v_ℓ(mnk)} : ℓ odd, p | v_ℓ(mnk) }.

If no additive prime has a Tamagawa number divisible by `p` (automatic for `p ≥ 5`: additive Tamagawa numbers
are at most 4, and the prime 2 is additive by G2-0, so no `I_n` at 2 enters `W_p`; for `p = 3` it is a
condition at the prime 2 only, since the odd additive primes are of type `I_0^*`; computed: the additive
Tamagawa numbers are 2 and 4 at all 5,860 curves of `G2_index.jsonl`) and

    p²·(log e₃ − B_∞ − W_p) > q₀²·ĥ(σ),

then `σ ∉ pE_a(ℚ) + E_a[2]`.
*Proof.* Let `σ = pP + T`. By G2-4′, `q₀σ ∈ E⁰(ℚ_ℓ)` for every `ℓ`, and `2T = O`; so the class of `σ − T` in
each component group is killed by `q₀`. Where `p ∤ c_ℓ` the class of `P` is killed by `q₀` too; `q₀P` is in
the identity component of `E(ℝ)`. By (CS1), (CS2): `ĥ(q₀P) ≥ log e₃ − B_∞ − W_p`, and `ĥ(σ) = p²·ĥ(q₀P)/q₀²`. ∎
*Computed* (`G2_criterion.txt`; no auxiliary prime, no point search, 3 minutes for 101,530 curves): the
criterion excludes **every** odd prime at 2,929 + 2,929 of the 5,860 curves with `r ≤ 120` (all but the two
curves of `(2, 1)`) and at **47,835 + 47,835 of 95,670 curves with `120 < r ≤ 500`**. There
`q₀²·ĥ(σ)/(log e₃ − B_∞) ≤ 2.13` (square type), `≤ 4.87` (twice-square type), far below `9 = 3²`, and
`(log e₃ − B_∞)/log k ≥ 1.92`, resp. `1.70`. *A test that could fail:* the bound applied to the section itself,
`q₀²·ĥ(σ) ≥ log e₃ − B_∞`, holds at all 101,529 curves where the right side is positive (smallest quotient 1.14).

**G2-9 (uniform corollaries, sharper thresholds; proved given G2-8 AND THE COMPUTED RANGE G2-5 (the upper
bound `ĥ(G) ≤ log k + 0.2311`, `ĥ(G_d) ≤ 2 log k + log 2`, which rests on a grid and, through G2-4, on two
formulas quoted from memory). G2-9′ below is the version without G2-5.)**
(sq) For `r ≥ 24`: if `p` is odd and divides no `v_ℓ(mnk)` (`ℓ` odd), then `G ∉ pE_a(ℚ) + E_a[2]`. More
generally `G` is not divisible by `p` unless `P_p ≥ |d|·|m|·n·k^{−4/p²}/420`. *Caveat for `p = 3` only:* G2-8
needs the Tamagawa number at 2 prime to 3. For `p ≥ 5` this is automatic (G2-0: additive at 2, Tamagawa number ≤ 4).
For `p = 3` it is proved when `4 | rs` (then `v₂(j) < 0`, and the reduction is additive by G2-0, hence of type
`I_n^*`: Kodaira–Néron, quoted), and computed otherwise (`rs ≡ 2 mod 4`: type `I_8^*` at all 1,459 such curves with `r ≤ 120`; no
blocked prime at any curve with `r ≤ 500`). So for `p = 3` and `rs ≡ 2 mod 4` the statement is: provided the
Tamagawa number at 2 is prime to 3 (computed for `r ≤ 500`). The reviewer sketches a proof (review, item
4(ii): type `IV` or `IV^*` would need a conductor exponent `v₂(Δ_min) − 2` or `− 6 ≥ 12 > 8`, by Ogg's formula
and `f₂ ≤ 8`, both from his memory): **a sketch, not written out here, not used.**
(From `log e₃ − B_∞ ≥ log(|d|·|m|·n) − 5.93` and `|m|n ≥ 0.53·k^{3/2}`: `9·(1.5·log k − 6.57) > 4·log k + 0.93`
for `log k > 6.32`.) In particular no prime `p > max_ℓ v_ℓ(mnk)` (so no `p > 2·log M + 1`) divides `G`.
(tw) For `r ≥ 142`: the same for `R` and every `p ≥ 5` (from `log e₃ − B_∞ ≥ log(|d|·|mn|) − 6.62`,
`|mn| > k`); for `p = 3` under the extra condition `|d|·|n|·k^{1/9} > 1025` and under the hypothesis that the Tamagawa
number at 2 is prime to 3 (computed: types `III`, `I_2^*` only; not derived: `v₂(Δ_min) ∈ {6, 12}` leaves the
types `IV`, `IV^*` open, review item 4(iii)). (Here `16·ĥ(R) = 4·ĥ(G_d) ≤ 8 log k + 4 log 2 ≤ 8 log k + 2.78`:
`25·(log k − 6.62) > 8 log k + 2.78` for `log k > 9.90`.)
For `r ≤ 500` both are replaced by the computation of G2-8.

**G2-9′ (the same without G2-5; proved given (CS1), (CS2), G2-4′, G2-0 and Silverman's upper side
`ĥ(P) − h(x(P)) ≤ U := log|Δ|/6 + log⁺|j|/6 + log⁺|b₂/12| + log 2* + 2.14` for an integral equation, as the
repository quotes it in `exact_last_pair.height_bounds`, the `U` of Theorem M2-U. The idea is the reviewer's
sketch, review item 3; the constants are proved here and are not his measured ones.)**
(a) `16·ĥ(G) ≤ 18·log k + log|d| + 9.89` and `16·ĥ(G_d) ≤ 34·log k + log|d| + 17.31`, at every exceptional ratio.
(b) (sq) For `r ≥ 31`: if `p` is odd and divides no `v_ℓ(mnk)` (`ℓ` odd), then `G ∉ pE_a(ℚ) + E_a[2]`; for
`p = 3` with the same condition at 2 as in G2-9 (proved if `4 | rs`, a hypothesis otherwise). More generally,
for any `r`, `G` is not divisible by `p` unless `P_p ≥ |d|^{1 − 1/(4p²)}·|m|·n·k^{−4.5/p²}/500`.
(c) (tw) For `r ≥ 172`: if `p ≥ 5` divides no `v_ℓ(mnk)`, then `R ∉ pE_a(ℚ) + E_a[2]`. For `p = 3`: the same
if `½·log k + 8.75·log|d| + 9·log|n| > 63.91` and the Tamagawa number at 2 is prime to 3 (hypothesis).
*Proof.* (a) Let `E″` be `E^(D)` translated by the integer `ρ ≤ 0` with `a₂(E″) ∈ {−1, 0, 1}`: an integral
equation with `Δ = Δ(E^(D)) = 16D⁶m⁴n⁴(m² + n²)²` and `|b₂| ≤ 4`, so `U = (log|Δ| + log j)/6 + log 2 + 2.14`.
On both types `Δ·j = 2¹⁸·d⁶·k¹²·(1 − μν)³`, so `U ≤ log|d| + 2·log k + 3 log 2 + log 2 + 2.14 = log|d| + 2 log k + 4.913`.
`x″(4σ′) = (N² − ρ·Den)/Den` (table of section 1), so `h(x″(4σ′)) ≤ log(N² + |ρ|·Den)` with
`1 ≤ |ρ| ≤ (a₂(E^(D)) + 1)/3`. Square type, `a₂ = 2D₀²/w²`, `w² ≤ D₀²`, `t = μν ∈ (0, ¼]`:
`N² + |ρ|·Den ≤ k¹⁶·[(1 + 64(1 − 4t)t)² + 16(1 − 4t)(3 − 16t)²] ≤ 145·k¹⁶` (the bracket is 145 at `t = 0`
and `145 −` bracket `= t·(a cubic without root in [0, ¼], positive)`; sympy, `G2_heights.py` part C). Twice-square
type, `a₂ = D₀²/w²`: `N₁₆ ≤ 256·k¹⁶` (the coefficients of `P(μ)` are bounded termwise by those of `(μ + ν)⁸`),
`D₀² ≤ 4k⁴`, `m²n² ≤ k⁴`, `|m⁴ − m²n² ± n⁴|, |m⁴ + m²n² − n⁴| ≤ 4k⁴`, so
`N₁₆² + |ρ|·Den ≤ (65,536 + (32/3)·4·4096)·k³² ≤ 240,299·k³²`. Hence
`16·ĥ(σ′) = ĥ(4σ′) ≤ 16 log k + log 145 + U`, resp. `32 log k + log 240,299 + U`.
(b) By G2-8 with `q₀ = 2` and `log e₃ − B_∞ ≥ log(|d|·|m|·n) − 5.93` (as in G2-9; it does not use G2-5):
it suffices that `p²·(log(|d|·|m|·n/P_p) − 5.93) > (18 log k + log|d| + 9.89)/4`. For `p = 3`, `P_p = 1`,
`|m|n ≥ 0.53·k^{3/2}`: `9 log k + 8.75 log|d| > 61.56`, true for `log k > 6.84`, i.e. `k ≥ 935`, i.e. `r ≥ 31`;
larger `p` need less. The general form: `e^{−5.93 − 2.48/9} > 1/500`.
(c) By G2-8 with `q₀ = 4`, `16·ĥ(R) = 4·ĥ(G_d)` and `log e₃ − B_∞ ≥ log(|d|·|mn|) − 6.62`: it suffices that
`p²·(log(|d|·|mn|/P_p) − 6.62) > (34 log k + log|d| + 17.31)/4`. For `p ≥ 5`, `P_p = 1`, `|mn| > k`:
`16.5 log k > 169.83`, true for `log k > 10.293`, i.e. `k ≥ 29,515`, i.e. `r ≥ 172` (then `k ≥ 29,585`). For `p = 3`, with `m > k`:
`½ log k + 8.75 log|d| + 9 log|n| > 63.91`. ∎
*Tested* (`G2_heights.txt`, part C; 64-bit values): (a) at 4,582 + 4,582 curves (`r ≤ 150`), no violation,
least slack 13.3, resp. 10.9 (the bound is crude: the reviewer measured about `1.28·log k + 0.40` and
`2.30·log k + 0.52` for `ĥ(G)`, `ĥ(G_d)`; with such constants the thresholds would be near 40 and 205 by his
count, and the proved ones here are 31 and 172 because `log|d|` is kept on both sides).
Both thresholds are below 500, where G2-8 is computed at every curve, so **G2-F does not need G2-5**.

**So the only primes that can ever divide the section are the odd primes dividing a valuation `v_ℓ(mnk)`,
and then only if the part `P_p` of `mnk` with exponents divisible by `p` is about as large as `|d|·|m|·n`**
(square type: proved for `r ≥ 31` by G2-9′, for `p = 3` and `rs ≡ 2 mod 4` under the hypothesis at 2;
twice-square type: `r ≥ 172`, `p ≥ 5`, and `p = 3` under the two conditions stated; every `r ≤ 500` by
computation). A prime dividing the index is "explained" in this sense, or it does not exist.

**(b) The practical statement (task 3b).** Cheapest certified saturation per ratio: factor `r, s, r ± s,
r² + s²` (numbers below `2M²`; resp. `m, n, k` of the twice-square type), one real root, one canonical height,
the inequality of G2-8 for `p = 3` (it implies the others when `W_p = 0`), and the classes of G2-1, G2-2 for
`p = 2` (proved once). Cost: `O(log M)` digits of arithmetic plus the factorisation; about 1.5 ms per curve here.
An auxiliary prime (`q ≈ p²`, at most 233 at `r ≤ 120`) is needed only where G2-8 leaves a prime: 2 of 101,530
curves. This replaces steps (5), (6) of `ea_dm.py` (a point search and saturation at every prime `≤ 97`).

## 7. Division curves, and what the general theorems give (task 3a)

`D_p = {P : pP = σ}` over the `T`-line: the plane curve `φ_p(x) − x(σ)(T)·ψ_p(x)² = 0` (`x(pP) = φ_p/ψ_p²`, the
division polynomials of `E_a` over `ℚ(T)`), of degree `p²` over `P¹`; `y(P)` is then determined.

**G2-10 (computed, and proved given the standard description of local monodromy, Serre's classification of
the subgroups of `GL₂(F_p)` of order divisible by `p`, and Faltings's theorem).**
(i) *Irreducible over `ℚ(T)`:* `D_3` and `D_5`, both types (the specialisations at `(r, s) = (3, 2)` and `(7, 4)`
are irreducible of degree 9 and 25; `G2_heights.txt` part E).
(ii) *Fibres:* both surfaces have `χ = 4` and the bad fibres `6·I_4 + 4·I_0^*` (Euler number 48; part G: square
type `I_4` at `T = 0, ±1, ∞, ±i`, `I_0^*` at the roots of `m² − n²`; twice-square type `I_0^*` at
`T = 0, ±1, ∞`, `I_4` at the roots of `mnk`).
(iii) *Geometrically irreducible for `p = 3, 5, 7, 11, 13`, both types.* The Galois group of `D_p → P¹` is a
group of affine maps of `F_p²`. At `T₀ = 3/2` the mod-`p` image contains `SL₂(F_p)` (part E2: one Frobenius
element that is a non-trivial unipotent, one with irreducible characteristic polynomial), so the group at `T₀`
meets the translations `V = F_p²` in `0` or `V`; if in `0`, the torsor is trivial (`H¹` vanishes because `−1`
is in the image) and `σ_{T₀} ∈ pE(ℚ)`, which G2-K1 excludes. So the arithmetic group contains `V ⋊ SL₂(F_p)`.
The geometric group is normal in it and contains the local monodromy `g₀` at an `I_4` fibre, whose linear part
`u ≠ 1` is unipotent (`p ∤ 4`); the commutators of `g₀` with translations are the translations by
`(1 − u)v`, and their conjugates under `SL₂(F_p)` span `V`. So the geometric group contains `V`: transitive.
(iv) *Genus.* For such `p`, Riemann–Hurwitz gives `2g − 2 = −2p² + 6(p − 1)² + 4·(p² − 1)/2`:
**`g(D_p) = 3(p − 1)²`: 12 for `p = 3`, 48 for `p = 5`.** (At `I_4` the monodromy on the `p²` solutions is a
unipotent affine map with `p` fixed points, because `σ` is locally divisible by `p` there, and `p − 1` orbits of
length `p`; at `I_0^*` its linear part is `−1`: one fixed point, `(p² − 1)/2` orbits of length 2.) By Faltings
`D_p(ℚ)` is finite: **for each such `p` the section is divisible by `p` at only finitely many ratios**
(ineffective; G2-8, G2-9 are the effective form).
(v) `p = 2`: no rational point off the bad fibres (G2-1, G2-2).
(vi) *What is proved about `D_3(ℚ)`, `D_5(ℚ)`:* by G2-8 no rational point above any exceptional `T = r/s` with
`r ≤ 500` (computed), and by G2-9 none above any `T` with `P_p < |d|·|m|·n·k^{−4/p²}/420` (square type).
**Not proved:** `D_3(ℚ) = ∅`, `D_5(ℚ) = ∅` off the bad fibres; the thin set of `T` with a huge `p`-th-power part
of `mnk` is left. No local obstruction and no point search on `D_p` itself was tried (genus 12 and 48).

**G2-11 (the general theorems, and what exactly they give here; assessment, sources in section 9).**
- *Silverman's specialisation theorem; Gusić–Tadić.* They concern injectivity of the specialisation map. Here
  injectivity on `⟨σ⟩ ⊕ E_a[2]` holds at **every** exceptional ratio by G2-3 (`σ` never torsion), with no
  exceptional set. Gusić–Tadić's criterion says nothing about the image being saturated; round 16 used it for
  the generic rank only.
- *Tate 1983.* `ĥ(σ_T) = ⟨σ, σ⟩·h(T) + O(1)`: G2-4, G2-5, G2-6 make the `O(1)` explicit for these two sections.
- *Hindry–Silverman 1988, Petsche 2006.* `ĥ(P) ≥ c(σ_Sz)·log|Δ_min|` with `σ_Sz` the Szpiro ratio. Computed:
  `σ_Sz = log|Δ_min|/log(conductor) ∈ [2.71, 4.23]` on all 101,530 curves with `r ≤ 500` (mean 3.5 and 3.4). It
  is bounded on the family iff the part of `mnk` with large exponents is controlled:
  `σ_Sz ≤ max(3, 4·log(mnk)/log rad(mnk)) + o(1)`; bounded under the abc conjecture (`m² + n² = S`), not known
  unconditionally. With `log|Δ_min| ≤ 48·log M + O(1)` and Petsche's constant (of the order `10⁻¹⁵·σ⁻⁶` up to
  a squared logarithm, **from memory; only the abstract was opened**, which says the dependence is polynomial)
  the resulting prime bound is of the order `10⁸` to `10¹⁰`: **a finiteness statement, not a usable bound**. G2-7 is the same idea with the family's
  own constants: `ĥ(P) ≥ (1.7 to 3.5)·(log k)/e²`, and `e` plays the role of the Szpiro ratio.
- *Kummer theory in families, Serre uniformity.* A uniform statement "`σ_T` is not divisible by any `p > C`"
  is not available from these in general. Here G2-9 gives it directly: no `p > max v_ℓ(mnk)`.

## 8. Families (task 4)

Let `F` be the set of exceptional pairs for which no odd prime divides a Tamagawa number of `E_a`
(equivalently: every `v_ℓ(mnk)`, `ℓ` odd of split reduction, is a power of 2; it contains every pair with
`mnk` cube-free). `F` is not a congruence class; it is a sieve condition of positive density, and its
complement is thin: 38 + 33 of 5,860 curves with `r ≤ 120`, 1,085 + 505 of 95,670 with `120 < r ≤ 500`.

`F` contains a condition at the prime 2 only for `p = 3`: the Tamagawa number at 2 is at most 4 (G2-0), and it
is prime to 3 on the square type when `4 | rs` (proved); for `rs ≡ 2 mod 4` (square type) and on the
twice-square type, "prime to 3 at 2" is part of the hypothesis "in `F`" (it holds at every curve computed).

**Theorem G2-F (proved given: Theorem M2-U of round 16 with its dependencies, among them Silverman's bounds
`B`, `U`; (CS1), (CS2); Mazur; the rank-0 curves of conductor 32, 32, 48, 128. It uses G2-0, G2-1, G2-2, G2-3,
G2-4′, G2-K, G2-8, G2-9′; it does NOT use the computed range G2-5 nor the formulas quoted from memory in G2-4.
CONDITIONAL ON "rank exactly 1", which is in the statement).**
(sq) Let `(r, s)` be an exceptional pair with `r ≥ 31` whose square-type curve is in `F`; or, more generally,
any exceptional pair such that `P_p < |d|^{1 − 1/(4p²)}·|m|·n·k^{−4.5/p²}/500` for every odd `p` and the Tamagawa
number at 2 is prime to 3. **If `rank E_a(ℚ) = 1`** at the square-type ratio, then `E_a(ℚ) = ⟨G⟩ ⊕ E_a[2]`,
`K < 48`, and every solution at the ratio is degenerate (`t = ±1`); the partner ratio is closed as well.
(tw) Let `(r, s)` be an exceptional pair with `r ≥ 172`, twice-square curve in `F`, and
`½·log k + 8.75·log|d| + 9·log|n| > 63.91`. **If `rank E_a(ℚ) = 1`** at the twice-square ratio, then
`E_a(ℚ) = ⟨R⟩ ⊕ E_a[2]`, `K < 24`, and every solution at the ratio is degenerate (`t = 0, ∞`); the partner
ratio is closed as well.
(all ratios with `r ≤ 500`; computed) For **every** exceptional pair with `r ≤ 500` and either type: if
`rank E_a(ℚ) = 1` then the section generates modulo torsion (G2-8 evaluated per curve, 64-bit floating
point; `G2_index.py` at `(2, 1)`), (H2) holds, and M2-U applies.
*The sharper version, GIVEN THE COMPUTED RANGE G2-5 (not proved):* the same with `r ≥ 24`,
`P_p < |d|·|m|·n·k^{−4/p²}/420` (square type) and `r ≥ 142`, `|d|·|n|·k^{1/9} > 1025` (twice-square type).

Which hypotheses of M2-U are uniform, and which are per ratio:

| hypothesis | status | where |
|---|---|---|
| (H2), (H2′) | proved for all ratios (given the quotes; no G2-5); 4 small curves computed | G2-K |
| torsion `= E_a[2]` | proved for all ratios (given Mazur, a rank-0 curve) | G2-3 |
| section of infinite order (rank ≥ 1) | proved for all ratios | G2-3 |
| 2-saturation | proved for all ratios (sq: round 16; tw: given two rank-0 curves) | G2-1, G2-2 |
| `p`-saturation, `p ≥ 5`, `p ∤ ∏c_ℓ` | proved (given the quotes, without G2-5) for `r ≥ 31` (sq), `r ≥ 172` (tw); for `r ≥ 24`, `r ≥ 142` only given the computed range G2-5; computed `r ≤ 500` | G2-8, G2-9′, G2-9 |
| 3-saturation, `3 ∤ ∏c_ℓ` | sq: as the line above if `4 | rs`; if `rs ≡ 2 mod 4` under the hypothesis `3 ∤ c₂` (computed `r ≤ 500`; the reviewer's proof is a sketch). tw: under `3 ∤ c₂` (hypothesis) and one more inequality. Computed `r ≤ 500` | G2-8, G2-9′ |
| `p`-saturation, `p | v_ℓ(mnk)` | criterion with `P_p`; per ratio (one inequality) only on a thin set | G2-8 |
| rank `≤ 1` | **per ratio** (2-descent, with the Cassels–Tate pairing where needed) | not uniform |

*How "rank exactly 1" is certified per ratio.* Lower bound: the section, of infinite order at every ratio
(G2-3). Upper bound: a 2-descent bound 1; in this folder PARI's `ellrank` (its second output), in `ea_dm.py`
the repository's exact descent and pairing (`rank_second.py`). Nothing here makes the rank uniform: by round
16 (M2-10) no congruence class of `(r, s)` fixes the root number, and rank 1 needs `w(E_a) = −1` and a small
Selmer group. That is the whole remaining content of (H1).

**Counts (computed).**
- `r ≤ 120` (2,930 pairs): rank bound 1 (PARI) at 849 square-type and 986 twice-square ratios; at **all
  1,835** the section is certified saturated and `K` is below the threshold; at one of the two ratios for
  **1,559 pairs (53.2 %)**. For these, M2-U's hypotheses hold in full, given PARI's rank bound. (Round 16 had
  saturation at the primes `≤ 13`, the review at `≤ 19`, full saturation at 24 ratios.) With the 17 rank-0
  routes of round 16 (which need the class step, not run): 2,919 of 2,930, the 11 pairs of M2-20 left; this
  folder does not change that count.
- `r ≤ 500` (50,765 pairs, 101,530 curves): torsion, (H2), 2-saturation and saturation at every odd prime
  hold at all of them (G2-8 at 101,528, `G2_index.py` at the two curves of `(2, 1)`; `K` computed only for
  `r ≤ 150`, proved beyond). So at **every** pair with `r ≤ 500`, "rank 1 at one of the two ratios" implies
  "closed". The rank bound itself was computed on a sample only (every 40th pair with `120 < r ≤ 500`,
  `G2_index_sample500.txt`, 1,196 pairs): rank bound 1 at 352 square-type and 406 twice-square ratios, at one
  of the two ratios for **632 of 1,196 pairs (52.8 %)**, the section certified saturated at all of them. The
  proportion is the one of `r ≤ 120`; it is the proportion of pairs with a rank bound 1, not a gain.

## 9. Prior art searched; no novelty claimed

Searched (web search and fetch tool, 30 November 2026): Cremona–Prickett–Siksek; Cremona–Siksek; Müller–Stoll;
Gusić–Tadić; Hindry–Silverman; Petsche; Tate 1983; Siksek's "Infinite descent".
- J. Cremona, S. Siksek, *Computing a lower bound for the canonical height on elliptic curves over ℚ* (ANTS VII,
  2006): **opened** (author's PDF through the fetch tool). The subgroup of points with good reduction
  everywhere and in the identity component of `E(ℝ)`, a bound `μ` there, and `ĥ ≥ μ/c²` with `c` the lcm of
  the Tamagawa numbers; Lemma 1 (`λ_p = log max(1, |x|_p)` on `E⁰(ℚ_p)`), Lemma 3 (archimedean bound on the
  identity component, with their own constant, not Silverman's). **G2-7 and G2-8 are this method**, with the crude estimate `x ≥ e₃` and applied to a
  family; the refinement by the known components of the section (G2-8) is the natural variant.
- J. Cremona, M. Prickett, S. Siksek, *Height difference bounds for elliptic curves over number fields*
  (J. Number Theory 116, 2006): **not opened by me**; used as the repository quotes it. The reviewer read
  eq. (1), Theorem 2, Table 1 and Theorem 15 through the fetch tool (author's PDF) and found (CS1), (CS2)
  correct up to one omitted term that is zero here (review, item 7).
- J. S. Müller, M. Stoll, arXiv:1807.04153: **opened in part** (ar5iv, Sections 3 to 5): the decomposition
  `h − ĥ = Σ_v Ψ_v`, `Ψ_v = −Σ 4^{−n−1} log Φ_v(2ⁿP)`.
- I. Gusić, P. Tadić, arXiv:1409.7189: **abstract only**: injectivity of specialisation for curves over `ℚ(t)`
  with a rational point of order 2.
- C. Petsche, arXiv:math/0508160 (New York J. Math. 12 (2006) 257–268): **abstract only**. M. Hindry,
  J. Silverman, Invent. Math. 93 (1988): **not opened**. J. Tate, Amer. J. Math. 105 (1983): **not opened**.
  J. Silverman, *Advanced Topics*, VI; Math. Comp. 55 (1990): **not opened** (from memory; the two local
  formulas were checked numerically, G2-4). S. Siksek, *Infinite descent on elliptic curves* (saturation by
  reduction modulo auxiliary primes; the method of `G2_lib.saturate_odd`): **not opened**. K. Ono, *Euler's
  concordant forms* (Acta Arith. 78, 1996): **not opened**; the lemma of G2-3 is re-derived. Mazur, Faltings,
  Demjanenko, Manin: quoted.
- Not searched in this time box: Zenodo, GitHub, MathPages, multimagie.com for this particular statement
  (round 16 searched them for M2 and found nothing on `E_a`).

## 10. Not done, and what a referee should look at first

1. **G2-5 is computed, not proved**: the range of `α`, `α′` on a grid, no interval arithmetic, no analysis at
   the two ends. After the review nothing in G2-K, G2-8, G2-9′ or G2-F needs it; only G2-9 (the sharper
   thresholds) does. The reviewer notes `max α = 0.231049 = (log 2)/3` to the digits shown: not proved.
2. The quoted statements: (a), (b) (Silverman's book) were opened by nobody and are used only in G2-4, G2-5,
   G2-9. (CS1), (CS2) were not opened by me (Cremona–Siksek's Lemma 1 through the fetch tool only); the reviewer
   read them in Cremona–Prickett–Siksek through the fetch tool's answers, not as full text. Silverman 1990
   (the `B`, `U` of M2-U and of G2-9′) was opened by neither. Tests: G2-4 to `10⁻¹⁴`, G2-6 with slack 0.28,
   G2-7 with ratio `≥ 2.6`, G2-9′(a) with slack `≥ 10.9`.
2b. Not checked by the reviewer either (his section D): G2-10 and G2-11 beyond the Riemann–Hurwitz arithmetic
   and the commutator argument (the specialisation data of parts E, E2, G were not recomputed); the sympy
   identities of part A symbolically; G2-8 on all 101,530 curves and the three long scripts (read, not rerun);
   Theorem M2-U itself and round 16's `B`, `U`. G2-9′ was written after the review and has been read by no
   reviewer.
3. Rank bounds are PARI's `ellrank`, not the repository's exact descent; ranks of the five auxiliary curves
   (conductors 32, 32, 128, 48 and the quotients) also PARI's. `ĥ`, `λ`, `N`, `K` are floating point (64-bit
   PARI values, about 19 digits, then doubles; my first version said "38 digits", which was wrong: review,
   item 2) with the margins stated; no enclosure.
4. At 2 the reduction is additive (G2-0, proved, the reviewer's argument); the Kodaira type itself is computed,
   not derived, except `I_n^*` on the square type with `4 | rs`. It enters `e` (G2-7) and, for `p = 3` only, the
   hypothesis of G2-8 that no additive Tamagawa number is divisible by 3. The reviewer's sketch for the square
   type with `rs ≡ 2 mod 4` (Ogg's formula) is not written out; on the twice-square type it is open.
5. `D_3(ℚ)`, `D_5(ℚ)` are not determined; geometric irreducibility of `D_p` is checked for `p ≤ 13` only
   (and rests on quoted group theory); the monodromy description behind the genus formula is quoted.
6. Rank bounds for `120 < r ≤ 500`: a sample only. The class step for the rank-0 routes: not run (as in
   round 16). The 11 pairs left at `r ≤ 120` and the 4 left at `r ≤ 500` (M2-20) are untouched: there the rank
   bound is not 1.
7. The same method (explicit `x(2σ)`, `x(4σ)`, the duplication formula) should give the height of the section
   of `LAST_PAIR.md` Theorem C on `E₁` (slope 3 there) and so the uniform constant that its section "Why the
   bound is always near 14,000" asks for: not done.
8. Nothing in Lean. A second, independent implementation of `G2_lib.lower_bound` was not written
   (`G2_lowerbound_test.py` is an attack, not a second implementation).
