Written by an AI model, not read by a person.

# A local law at 5 for the τ-system (statement LL-5)

Written by an AI model, not read by a person. Sub-agent `ll5`, 29 November 2026 (UTC). A note for a reader who has
not seen the repository. Tier C (a written proof, read by no person) with an exact script (`ll5_check.py`,
`ll5_check.txt`); the same statement is in Lean for the two tuples (`MagicSquareOfSquares/LocalLawFive.lean`, by a
different proof; I did not run Lean). No novelty is claimed (§6). No census count changes; no existing file was
edited. Status words: **proved** = written out step by step in this note (what it depends on is named);
**checked by script** = an exact computation of `ll5_check.py`, with its count; **quoted** = taken from a named file.

## 0. The statement in one sentence

For coprime integers `m, n`, the two tuples `τ⁺ = (2, 1, 1, 7)` and `τ⁻ = (2, 1, 14, 2)` pass the local test at 5
(defined in §1) **if and only if `25 | m² + n²`**. Proved here (§3); the proof was first written in
`local_law_2_5/LOCAL_LAW.md` §4 (agent `loc`, round 12), one case of it was completed by review z42
(`reviews/review_z42.md`), and this note re-derives every step and reorganises it.

## 1. Setting

**The four forms.** Fix integers `m, n` (the "ratio" `m : n`). For `(u, v)` put, in `ℤ[i]`,

    γ0 = m·v + i·n·u,                      γ8 = n·v − i·m·u,
    γL = (m+n)(u−v) + i·(m−n)(u+v),        γU = (m−n)(u−v) + i·(m+n)(u+v).

Their norms `F0, F8, L, U` are, up to square factors, the four corner cells of the 3×3 square with edge ratio
`m : n` and parameter `t = u/v` (`G1Full.lean`; the reduction from a square to these forms is step 1 of
`GUIDE_195_28.md`); a magic square of squares needs them, and a fifth form for the centre, which plays no part in
this note, to be squares. If the norm of `γ_j(u, v)` is a rational square, then `γ_j(u, v) = d_j·β²`
with `β ∈ ℚ(i)` and `d_j` a squarefree integer, and the class of `d_j` in `ℚ(i)*/squares` is determined.

**A tuple** is a quadruple `(d0, d8, dL, dU)` of non-zero integers, read as such a list of classes. So a rational
solution `(u : v)` of the four-form problem has a tuple, and one may ask which tuples can occur. `τ⁺` and `τ⁻` are
the tuples of the two trivial solutions `(u, v) = (1, 1)` and `(−1, 1)` at the ratio `4 : 3`: there
`2γ0 = (3+i)²`, `γ8 = (2−i)²`, `γL = (1+i)²`, `7γU = (7+7i)²` (checked by script, section I). The repository's
interest in them: for ratios near `4 : 3` in every `p`-adic sense, no finite set of primes excludes them
(`good_prime_mechanism/GOOD_PRIME.md`, Proposition N; quoted).

**Passing at `p`.** A tuple *passes at the prime `p`* for the ratio `m : n` when there is a primitive
`(u, v) ∈ ℤ_p²` (not both in `pℤ_p`) such that each `d_j·γ_j(u, v)` is a square of the unit group of
`ℚ_p ⊗ ℚ(i) = ℚ_p[i]/(i² + 1)`. Passing at every `p` is necessary for the tuple to occur at a rational point.
The definition in Lean (`LocalLaw.lean`), which this note uses verbatim:

- `GSqF d x y` (for `d, x, y` in a field `K`): `(d·x)² + (d·y)² ≠ 0`, and there are `a, b ∈ K` with
  `d·x = a² − b²` and `d·y = 2ab`. (That is `d(x + iy) = (a + ib)²` with `d(x + iy)` a unit of `K[i]`.)
- `Passes p d0 d8 dL dU m n`: there are `u, v ∈ ℤ_p` with `u` a unit or `v` a unit, and `GSqF` holds over `ℚ_p` for
  `(d0, γ0)`, `(d8, γ8)`, `(dL, γL)`, `(dU, γU)`, each `γ_j` given by its real and imaginary part as above
  (`g0, g8, gL, gU`). Here `m, n, d_j` are integers; `a, b` range over `ℚ_p`, not `ℤ_p`. The definition contains no
  coprimality, no depth, no modulus and no table.

The centre form is not in the test. "Admissible" tuples in the repository's sense have `7 | m² − n²`; the local
statement does not need that.

## 2. Statement, with every hypothesis

`χ` is the Legendre symbol modulo 5 (`χ(±1) = 1`, `χ(±2) = −1`), `v_5` the 5-adic valuation.

**Theorem LL-5 (proved, §3; checked by script).** Let `m, n` be integers that are not both divisible by 5 (in
particular: coprime integers; no sign, order or non-vanishing condition; the roles of `m` and `n` are those of the
displayed forms, and the conclusion is symmetric in them). Let `(d0, d8, dL, dU)` be integers prime to 5 with

    (χ(d0), χ(d8), χ(dL), χ(dU)) = (−1, +1, +1, −1)   or   (+1, −1, −1, +1).

Then the tuple passes at 5 for `m : n` if and only if `25 | m² + n²`. In detail, exactly one of the following holds:

| case | condition on `m : n` | result |
|---|---|---|
| A | `5 | m` | fails |
| B | `5 | n` | fails |
| C | `5 | m² − n²` | fails |
| D, `c = 1` | `5 | m² + n²`, `c = v_5(m² + n²) = 1` | fails |
| D, `c ≥ 2` | `25 | m² + n²` (any `c ≥ 2`, odd or even) | passes, with the explicit point of §3.4 |

Both tuples qualify: `χ(2) = χ(7) = −1`, `χ(1) = χ(14) = +1`, so `τ⁺` and `τ⁻` have the label `(−, +, +, −)`.
The proof works verbatim for `m, n ∈ ℤ_5` not both in `5ℤ_5` (then `c = ∞`, i.e. `m² + n² = 0`, is allowed and
passes). In Lean the theorem is stated for coprime integers and for the two tuples only:

    theorem passes_five_iff {m n : ℤ} (hc : IsCoprime m n) : Passes 5 2 1 1 7 m n ↔ (25 : ℤ) ∣ m ^ 2 + n ^ 2
    theorem passes_five_iff_minus {m n : ℤ} (hc : IsCoprime m n) : Passes 5 2 1 14 2 m n ↔ (25 : ℤ) ∣ m ^ 2 + n ^ 2

Two remarks to prevent misreading. (i) The condition is on `v_5(m² + n²) ≥ 2`, not on its parity: `c = 3` passes
(for instance `57 : 1`, `57² + 1 = 2·5³·13`). (ii) Nothing is said about the centre form, about other tuples, or
about a global solution: "passes at 5" is one necessary local condition.

## 3. Proof

### 3.1 Three reformulations

Fix `ι ∈ ℤ_5` with `ι² = −1` (two choices, `ι ≡ 2` or `3 mod 5`; it is fixed in case D below). For a pair
`x + iy` write its two **components** `x + ιy` and `x − ιy`; for the four forms: `γ_j⁺`, `γ_j⁻`.

**Lemma 1 (components; proved).** For `d, x, y ∈ ℚ_5`: `GSqF d x y` holds iff `d(x + ιy)` and `d(x − ιy)` are both
non-zero squares of `ℚ_5`.
*Proof.* If `dx = a² − b²`, `dy = 2ab`, then `d(x ± ιy) = (a ± ιb)²`, and their product is `(dx)² + (dy)² ≠ 0`.
Conversely, if `d(x ± ιy) = r_±²` with `r_± ≠ 0`, put `a = (r₊ + r₋)/2`, `b = (r₊ − r₋)/(2ι)`; then
`a² − b² = (r₊² + r₋²)/2 = dx`, `2ab = (r₊² − r₋²)/(2ι) = dy`, and `(dx)² + (dy)² = r₊²r₋² ≠ 0`. ∎

**Lemma 2 (squares of `ℚ_5`; standard, Hensel).** `a ∈ ℚ_5*` is a square iff `v_5(a)` is even and the unit
`a/5^{v_5(a)}` is `≡ ±1 (mod 5)`. Write `χ*(a) = χ(a/5^{v_5(a)})`. So if `a ∈ ℤ_5` is known modulo `5^k` and
`v_5(a) < k`, then `v_5(a)` and `χ*(a)` are known.

**Lemma 3 (scaling; proved).** The eight components are linear in `(u, v)` and in `(m, n)`:
`γ_j^±(m, n; cu, cv) = c·γ_j^±(m, n; u, v) = γ_j^±(cm, cn; u, v)`. (Checked by script, section I.)

By Lemmas 1 and 2 a witness for the tuple is a primitive `(u, v)` with all eight `v_5(γ_j^±)` finite and even and
`χ*(γ_j^±) = χ(d_j)`. If instead `χ*(γ_j^±) = −χ(d_j)` for all eight, then `(2u, 2v)` is a witness (Lemma 3,
`χ(2) = −1`). Hence, for a tuple with label `±(−, +, +, −)`:

> **(W)** the tuple passes at 5 iff there are a primitive `(u, v) ∈ ℤ_5²` and a sign `s = ±1` with all eight
> valuations `v_5(γ_j^±(u, v))` finite and even and
> `χ*(γ0^±) = −s`, `χ*(γ8^±) = s`, `χ*(γL^±) = s`, `χ*(γU^±) = −s`.

Call such a `(u, v)` a *witness with sign `s`*. By Lemma 3 again, (W) depends only on `(m : n)` and on `(u : v)`.

The eight components:

    γ0^± = m·v ± ι·n·u                         γ8^± = n·v ∓ ι·m·u
    γL^± = (m+n)(u−v) ± ι(m−n)(u+v)            γU^± = (m−n)(u−v) ± ι(m+n)(u+v)

**Lemma 4 (the swap; proved by expanding, checked by script, section I).**
`γ0^±(v, u) = ±ι·γ8^±(u, v)`, `γ8^±(v, u) = ∓ι·γ0^±(u, v)`, `γL^±(v, u) = −γL^∓(u, v)`, `γU^±(v, u) = −γU^∓(u, v)`.
As `χ(±ι) = −1` and `χ(−1) = 1`: **`(v, u)` is a witness with sign `s` iff `(u, v)` is.**

Since `m, n` are not both divisible by 5, exactly one of A, B, C, D holds: if `5 ∤ mn` then `(m/n)⁴ ≡ 1`, so
`m/n ≡ ±1` (C) or `±2` (D) modulo 5.

### 3.2 Necessity, cases A, B, C: a proportional pair with the wrong characters (proved)

In each case two of the eight components are congruent modulo 5 up to a sign, while (W) asks for opposite
characters; and they cannot both vanish modulo 5.

- **A, `5 | m`.** Modulo 5: `γL^± ≡ n[(u−v) ∓ ι(u+v)]` and `γU^± ≡ −n[(u−v) ∓ ι(u+v)] ≡ −γL^±`. If `γL⁺ ≡ γL⁻ ≡ 0`
  then `u − v ≡ u + v ≡ 0`, so `u ≡ v ≡ 0`: excluded. So for some sign `γL^σ` is a unit, `γU^σ ≡ −γL^σ` is a unit
  with the same character, and (W) needs `s` and `−s`. No witness.
- **B, `5 | n`.** `γL^± ≡ γU^± ≡ m[(u−v) ± ι(u+v)]`: the same argument.
- **C, `m ≡ e·n (mod 5)`, `e = ±1`.** `γ0^± ≡ n(e·v ± ιu)` and `γ8^± ≡ n(v ∓ ι·e·u) = e·n(e·v ∓ ιu) ≡ e·γ0^∓`.
  `e·v + ιu` and `e·v − ιu` are not both `≡ 0`. So some `γ0^σ` is a unit and `γ8^{−σ} ≡ e·γ0^σ` has the same
  character; (W) needs `−s` and `s`. No witness.

(Checked by script: the three congruences and "not both zero" at all 192 + 192 + 384 points modulo 5, section I;
and, independently of the argument, every one of the 768 points `(m, n; u, v; ι)` modulo 5 with `5 ∤ m² + n²` is
dead, section N1.)

### 3.3 Case D: the expansion at `m ≡ ιn`

Now `5 | m² + n²`, so `5 ∤ n`. Choose `ι ≡ m/n (mod 5)` and put

    ε = m − ι·n,    c = v_5(ε) ≥ 1.

`m + ιn ≡ 2ιn` is a unit, so `c = v_5(m² + n²)`. Put `η = χ(1 + ι)`; then `χ(ι − 1) = −η` because
`(1 + ι)(ι − 1) = −2`. Explicitly `η = +1` iff `m/n ≡ 3`, `η = −1` iff `m/n ≡ 2 (mod 5)`. Also `χ(ι) = χ(2) = −1`.
Substituting `m = ιn + ε` (exact identities; checked by script on 2,000 random residue quadruples modulo `5⁴⁰`):

    γ0⁺ = ιn(u+v) + εv                         γ0⁻ = ιn(v−u) + εv
    γ8⁺ = n(u+v) − ιεu                         γ8⁻ = n(v−u) + ιεu
    γL⁺ = −2n(1+ι)v + ε[(1+ι)u − (1−ι)v]       γL⁻ = 2n(1+ι)u + ε[(1−ι)u − (1+ι)v]
    γU⁺ = 2n(ι−1)u + ε[(1+ι)u − (1−ι)v]        γU⁻ = −2n(ι−1)v + ε[(1−ι)u − (1+ι)v]

Three kinds of primitive point: D1 (`u, v` units), D2 (`5 | v`), D3 (`5 | u`). By Lemma 4, D3 has a witness iff D2
has one. Reading the eight lines modulo 5 (where `ε ≡ 0`):

**D1, `u, v` units.** `γL⁺ ≡ −2n(1+ι)v` and `γL⁻ ≡ 2n(1+ι)u` are units with characters `−η·χ(nv)` and `−η·χ(nu)`;
(W) wants both `= s`, so `χ(u) = χ(v)`, i.e. `u ≡ ρv (mod 5)` with `ρ = ±1`, and `s = −η·χ(nv)`; `γU^±` then have
character `η·χ(nv) = −s`, as wanted. Next `γ0^ρ ≡ ιn(v + ρu) ≡ 2ιn·v` is a unit of character `χ(nv)`, and (W)
wants `−s = η·χ(nv)`: so **`η = +1`** and `s = −χ(nv)`; then `γ8^ρ ≡ 2nv` has character `−χ(nv) = s`, as wanted.
What remains are the two components that vanish modulo 5. With `δ = v − ρu` (`5 | δ`), for either `ρ`:

    γ0^{−ρ} = X + Y,      ι·γ8^{−ρ} = X − Y(1 − δ/v),      X = ι·n·δ,   Y = ε·v,

and (W) asks: **both have even valuation and `χ* = χ(nv)`** (for `γ8`: `χ*(ι·γ8) = −χ*(γ8) = −s`).

**D2, `5 | v`, `u` a unit.** `γ0^± ≡ ±ιnu` and `γ8^± ≡ ±nu` give `s = χ(nu)`. `γL⁻ ≡ 2n(1+ι)u` has character
`−η·χ(nu)`, wanted `s`: so **`η = −1`**; `γU⁺ ≡ 2n(ι−1)u` then has `η·χ(nu) = −s`, as wanted. What remains:
`γL⁺ = (1+ι)·P` and `γU⁻ = (1−ι)·Q` with (using `(1−ι)/(1+ι) = −ι`)

    P = −2nv + εu + ιεv,       Q = 2nv + εu − ιεv,

and, as `χ(1+ι) = −1` and `χ(1−ι) = +1` here, (W) asks: **both have even valuation and `χ* = −χ(nu)`**.

So a witness with `u, v` units exists only when `m/n ≡ 3 (mod 5)`, and then `u ≡ ±v`; a witness with `5 | uv` only
when `m/n ≡ 2 (mod 5)`. (The 250 points of the Lean table have exactly this shape: script, section L.)

### 3.4 Case D, `c = 1`: no witness (proved)

*D1.* `v_5(Y) = 1`. If `v_5(δ) ≥ 2` (including `δ = 0`), `v_5(X + Y) = 1`: odd. If `v_5(δ) = 1`, write `X = 5A`,
`Y = 5B` with units `A, B`: `X + Y = 5(A + B)` and `X − Y(1 − δ/v) = 5(A − B + 5(…))`. `A + B` and `A − B` are not
both `≡ 0 (mod 5)` (their sum is `2A`), so one of the two numbers has valuation exactly 1. No witness.
*D2.* If `v_5(v) ≥ 2`, `P ≡ εu (mod 25)` has valuation 1. If `v_5(v) = 1`, `P = 5(−A + B + 5(…))`,
`Q = 5(A + B + 5(…))` with units `A = 2nv/5`, `B = εu/5`, and one of `B ∓ A` is a unit. No witness.
*D3.* By Lemma 4.

Everything used is visible modulo 25. (Checked by script, N2: for all 160 primitive `(m, n)` modulo 25 with
`5 ‖ m² + n²`, each of the 600 primitive `(u, v)` modulo 25 is dead, 96,000 of 96,000; and N3: the cruder test of
the Lean proof, "both components of `d_j·γ_j` are squares modulo 25, zero allowed", for the literal tuples
`(2,1,1,7)` and `(2,1,14,2)` over all 600 × 600 primitive pairs, is passed by 800 points, all with
`25 | m² + n²`. N3 uses no characters and no normalisation by `s`.)

### 3.5 Case D, `c ≥ 2`: an explicit witness (proved)

Write `ε = 25w` when `c = 2` (`w` a unit). The witness, with its sign:

| `m/n mod 5` | `c` | further condition | witness `(u, v)` | sign `s` | valuations of the two critical components |
|---|---|---|---|---|---|
| 3 (`η = +1`) | `≥ 3` | — | `(−49, 1)` | `−χ(n)` | 2, 2 |
| 3 | 2 | `χ(w) = χ(n)` | `(−124, 1)` (also `(1, 1)`) | `−χ(n)` | 2, 2 |
| 3 | 2 | `χ(w) = −χ(n)` | `(1 − 25δ′, 1)`, `δ′ ≡ ιw/n + 50 (mod 125)` | `−χ(n)` | 4, 2 |
| 2 (`η = −1`) | `≥ 3` | — | `(1, 25)` | `χ(n)` | 2, 2 |
| 2 | 2 | `χ(w) = −χ(n)` | `(1, 125)` (also `(1, 0)`) | `χ(n)` | 2, 2 |
| 2 | 2 | `χ(w) = χ(n)` | `(1, 25v′)`, `v′ ≡ w/(2n) + 50 (mod 125)` | `χ(n)` | 4, 2 |

The six other components are units with the right characters by §3.3. The two critical ones:

*Row 1* (`v = 1`, `ρ = 1`, `δ = 50`): `X = 50ιn`, `v_5(Y) ≥ 3`: `X + Y` and `X − Y(1 − δ)` are `25(2ιn + 5(…))`,
`χ* = χ(2ιn) = χ(n)`. (`δ = 25` would give `χ(ιn) = −χ(n)`: wrong.)
*Row 2* (`δ = 125`): `X + Y = 25(w + 5ιn)`, `X − Y(1 − δ) = 25(−w + 5(…))`: `χ* = χ(w) = χ(n)`.
*Row 3* (`δ = 25δ′`): `X + Y = 25(ιnδ′ + w)`. With both `ιnδ′ ± w` units no choice works (the two characters
`χ(x ± 1)`, `x = ιnδ′/w`, are never both `−1`), so one of them must vanish modulo 5; the table takes
`ιnδ′ ≡ −w` (the other choice was not examined). With `δ′ = ιw/n + 50 + 125k`:
`ιnδ′ + w = 50ιn + 125ιnk`, so `X + Y = 5⁴(2ιn + 5(…))`, `χ* = χ(n)`; and
`X − Y(1 − δ) = 25(ιnδ′ − w + 25wδ′) = 25(−2w + 5(…))`, `χ* = χ(−2w) = −χ(w) = χ(n)`.
*Row 4* (`u = 1`, `v = 25`): `P = −50n + ε(1 + 25ι) = 25(−2n + 5(…))`, `Q = 25(2n + 5(…))`: `χ* = −χ(n)`.
*Row 5* (`v = 125` or `0`): `P, Q = 25(w + 5(…))`: `χ* = χ(w) = −χ(n)`.

*Row 6, the case review z42 completed* (`u = 1`, `v = 25v′`, `ε = 25w`, `χ(w) = χ(n)`):

    P = 25·(w − 2nv′ + 25ιwv′),        Q = 25·(w + 2nv′ − 25ιwv′).

If `w ± 2nv′` were both units, their characters would have to be `−χ(n)`; writing `w ≡ e·n` (`e = ±1`) one needs
`χ(e − 2v′) = χ(e + 2v′) = −1`, which has no solution modulo 5. So one of `w ± 2nv′` must vanish modulo 5; the table takes
`v′ ≡ w/(2n) (mod 5)` (the other choice was not examined). Then
`Q/25 ≡ 2w`, `χ*(Q) = −χ(w) = −χ(n)`: right. For `P`, `v_5(w − 2nv′) = 1` would give `v_5(P) = 3`: odd. So
`v′ ≡ w/(2n) (mod 25)`: write `v′ = w/(2n) + 25j` (`j ∈ ℤ_5`). Then `w − 2nv′ = −50nj` and

    P = 5⁴·( −2nj + ι·w·v′ ),      ι·w·v′ ≡ ι·w²/(2n) ≡ ι·n/2 ≡ n (mod 5),

because `w² ≡ n²` (as `χ(w) = χ(n)`), and `ι ≡ 2` (as `η = −1`). So **`P/5⁴ ≡ n(1 − 2j) (mod 5)`**: the wanted
character `−χ(n)` holds iff `1 − 2j ≡ ±2`, i.e. `j ≡ 2` or `4 (mod 5)`; `j = 2` is the table's `+50`. The summand
`ι·w·v′` comes from the term `25²·ι·w·v′` of `P`, of order `5^{c+2}`. **It is not absorbed**: without it the leading
digit would be `−2nj = −4n ≡ n`, of character `χ(n)`, the wrong one; with it the digit is `2n`. (`j = 0, 1`: the
digit is `n`, `−n`: dead. `j = 3`: the digit vanishes, `v_5(P) ≥ 5`: not decided by this computation.)
(Checked by script, section S: on the 200 cases `(t·n, n)`, `t` modulo `5⁵`, `n = 1..4`, `P/5⁴ ≡ 2n`,
`Q/25 ≡ 2w`; with the term dropped, `P/5⁴ ≡ −4n` in 200 of 200; shifts `0, 25, 50, 75, 100` give dead, dead,
witness, undecided modulo `5⁵`, witness, in 200 of 200.)

This proves the table, hence the theorem: A, B, C and D with `c = 1` fail; D with `c ≥ 2` passes. ∎

(Checked by script, section S: for all 625,000 primitive `(m, n)` modulo `5⁵` with `25 | m² + n²` the table's point
is a witness with the stated sign, all eight components having valuation at most 4, so decided modulo `5⁵`; for
the 250 classes `(t, 1)` and both literal tuples, explicit `a, b` with `d·x = a² − b²`, `d·y = 2ab` modulo `5⁴⁰` at the
point rescaled by 2 when `s = −1`: 500 of 500; random integer ratios with `c` up to 12 and random residues modulo
`5⁴⁰` with `c` up to 30 or `ε = 0`: sections R2, R3.)

### 3.6 Which modulus decides

Failure is decided by `(m : n)` modulo 25 (§3.2, §3.4). The witness of §3.5 depends on `(m : n)` modulo `5⁵` (through
`w mod 125`) and no further: in the script's independent decision by refinement of discs (section T), every class
of `ℙ¹(ℤ/5⁵)` is decided (3,750 classes: 250 pass, 3,500 fail), while at levels 1 to 4 there remain 2, 2, 4, 20
undecided classes: the same counts as `LOCAL_LAW.md` §5 and review z42. That decision procedure is a second proof
of the theorem, independent of §3.2–3.5, resting only on Lemmas 1–3 and on the script being right.

## 4. Each step and its Lean declaration

Files: `MagicSquareOfSquares/LocalLaw.lean` (LL), `LocalLawFive.lean` (L5), `LocalLawFiveTable.lean` (T5),
`ClassHensel.lean`, `ClassLocal.lean`, `ClassPadic.lean`. Every name below was found in its file by
`lean_names_check.py` (a text search; I did not compile anything). **The Lean proof is not a formalisation of §3**:
it replaces the case analysis by two kernel computations.

| step of this note | Lean declaration (file) | remark |
|---|---|---|
| the forms, the definition (§1) | `g0`, `g8`, `gL`, `gU`, `GSqF`, `GSqPair`, `Passes` (LL) | identical to §1 |
| Lemma 1, "⇒", in the form used | `gsq_integral`, `gsq_int_of_gsqF` (LL): the roots `a, b` are in `ℤ_5`; `ok25_sq`, `ok25_of_gsqZ` (L5): modulo 25 both `x ± 7y` are squares (`7² = −1`) | the equivalence over `ℚ_5` as stated here is not in Lean |
| Lemma 1, "⇐", in the form used | `gsq_of_two_roots` (ClassHensel), `gsq5_lift`, `gsqF_of_comps` (L5), `padic_gsq_of_forall` (ClassPadic) | modulo every `5^k`, then a compactness step to `ℤ_5` |
| Lemma 2 (Hensel) | `sq_lift` (ClassHensel), `exists_sq_modEq_pow` (ClassLocal) | roots modulo `5⁵` not divisible by `5³` lift |
| Lemma 3 and the sign `s` | `g0_smul`, `g8_smul`, `gL_smul`, `gU_smul`, `gsqZ_scale`, `sqclass25`, `chart25`, `ok5_of_scaled` (L5) | only modulo 25; the unit class `e ∈ {1, 2}` plays the part of `s` |
| reduction of a witness modulo 25 | `passes_reduce` (LL), `coprime_mod25` (L5) | |
| necessity: A, B, C, D with `c = 1` (§3.2, §3.4) | `cert25_A1 … cert25_D2`, `cert25`, `sum_sq_zero_of_ok`, `dvd_of_passes_five` (L5) | **by `decide +kernel` over `ZMod 25`** on four charts, not by the argument of §3; the script's N3 recomputes the statement of `sum_sq_zero_of_ok` in Python, without the charts |
| sufficiency: the witness (§3.5) | `W5`, `table5` (T5), `EntryOk`, `table5_ok`, `table5_complete`, `res25`, `table5_length`, `form_gsq5`, `passes_five_of_dvd` (L5) | **a generated table of 250 points with eight square roots each**, checked by the kernel; not the six families |
| the theorem | `passes_five_iff` (L5) | for `(2,1,1,7)`, coprime integers |
| the theorem for `τ⁻` | `passes_five_iff_minus` (L5), through `passes_swap`, `passes_of_sq_mul`, `passes_tau_iff` (LL: `(u, v) ↦ (−u, v)`, statement LL-S) | here `τ⁻` needs no symmetry: it has the same label |
| controls | `passes_five_four_three`, `not_passes_five_controls`, `passes_two_five_iff` (L5); `scripts/checks/LocalLawForge.lean` | pass at `4 : 3`; fail at `2 : 1`, `3 : 1` |

**In this note and not in Lean:** (a) the case analysis A–D, the expansion in `ε`, the conditions `η = ±1`, the
role of `c` and of `χ(w)`; (b) the six witness families, in particular Row 6 and its `5^{c+2}` term (the Lean file
says so itself: "The hand proof of LOCAL_LAW.md §4 is not used (in particular not its case D2)"); (c) the theorem
for every tuple with label `±(−,+,+,−)` and for `m, n ∈ ℤ_5`; (d) Lemma 4; (e) §3.6. **In Lean and not in this
note:** the integrality of the square roots, the compactness step, the table.
**Axioms.** `LocalLawFive.lean` ends with `#print axioms MagicSquareOfSquares.LocalLaw.passes_five_iff` (and 16
similar lines). The repository does not store Lean's answer to these lines. What it records is prose, in
`LEDGER.md` (tier A row "LL-2, LL-5 and LL-S in Lean"): "built and audited by the Lean integrator I16b: main
`lib audit` exit 0 with 0 warnings and AUDIT OK, full `rank` build of 18452 jobs with every `#print axioms` line
answered by the standard axioms"; the same row says the Lean was not reviewed by a separate agent. I did not run
Lean and did not determine which of the two builds answers the lines of this file.

## 5. What a reader should check first

1. **The dictionary of §3.1** (Lemma 1, the label, the sign `s`). Everything after it is about characters of eight
   5-adic numbers; if the dictionary is off (the sign of `γ8 = nv − i·mu`, `χ(2) = χ(ι) = −1`, the label
   `(−,+,+,−)` of `(2,1,1,7)`, "one global sign `s` for all eight"), the theorem changes. The cheapest independent
   test is the script's N3 and its "true square roots" check, which use the literal definition and the literal
   tuples, no characters.
2. **Row 6 of §3.5** (`η = −1`, `c = 2`, `χ(w) = χ(n)`): the only place where a term two orders below the leading
   one decides a character. Re-derive `P = 25(w − 2nv′ + 25ιwv′)` from `γL⁺`, then the digit `n(1 − 2j)`. Row 3 is
   its mirror and has an exact cancellation instead; the asymmetry is real (in D1 the two critical numbers are
   `X + Y` and `X − Y(1 − δ/v)`; in D2 they are `P`, `Q`, where `ε` multiplies both `u` and `v`).
3. **The failure at `c = 1` when both terms have valuation 1** (§3.4, `v_5(δ) = 1` resp. `v_5(v) = 1`): that one of
   `A ± B` is a unit, that the neglected `5(…)` cannot repair a valuation equal to 1, and that D3 really follows
   from Lemma 4 (the swap must preserve the sign pattern, not only the forms). An error here would make the law
   read "`5 | m² + n²`".

## 6. Prior art (as found by the repository's reviews; no novelty is claimed)

What the sources say, quoted from `docs/NOVELTY.md` (row LOC-10, section C4) and `LOCAL_LAW.md` §9; **I did not open
the Kepler71 repository myself**:

- *Kepler71* (github.com/Kepler71/magic-square-of-squares; unrefereed notes, described there as AI-written;
  September 2026; read by agent z44 in a clone at d18639c): for a **different system** (the trivial classes of
  `F0, F4, F8`, with the centre form), a 2-adic criterion (solubility over `ℚ_2` exactly when the even parameter is
  divisible by 4, or both are odd with a condition modulo 16), the witnesses `t ≡ ±1 (mod 8)` and a decision
  procedure refining classes of `(u : v)`; and the statement that a prime `p ≡ 5 (mod 8)` dividing `m² + n²` to an
  **odd** power leaves no `ℚ_p`-point (through the centre form). The repository's Lean file `G1Primes.lean` has that
  last statement for the five-form system (`docs/NOVELTY.md` TOOL-02 credits it to Kepler71).
- How LL-5 differs: it concerns the Gaussian classes of the four corner forms for `τ^±`, without the centre, and
  its condition is `v_5(m² + n²) ≥ 2`, not "even": at `c = 3` the tuples pass at 5, while the system with the
  centre has no `ℚ_5`-point for odd `c` (two lines, proved here, not checked by script: `F4 = 2(m² + n²)(u² + v²)` a
  square forces `v_5(u² + v²)` odd, so `u ≡ ±ιv`, and then `F0 = m²v² + n²u² ≡ −2n²v²` is a unit non-residue). For
  `c = 1` both find an obstruction at 5; neither statement implies the other. `docs/NOVELTY.md`: LL-2 and LL-5 for `τ^±` as stated were "not found in the sources searched (z44)"; the
  method is Kepler71's for another system; uwe-schwarz's repository has no statement of these laws (review z42,
  a text search). `LOCAL_LAW.md` §9 itself presents the laws as routine local bookkeeping (Hensel, square classes).
- Inside this repository, earlier and nearby: Theorem E's condition at 5 on the product `d0·d8`
  (`THEOREM_E_LEAN_READY.md`), `COMPLETE.md` §4, the sampled "2/5 class rule" of the L6 sieve (LOC-15), and the
  table of all labels at 5 (`LOCAL_LAW.md` §6, Theorem LL-T, by enumeration), of which LL-5 is one row.

**What was and was not searched.** The searches behind these sentences are z44's (Kepler71 clone, uwe-schwarz
clone, six web queries, 29 November 2026; z44 is itself unreviewed) and `LOCAL_LAW.md` §9 (two web searches, no
paper opened). For this note I made two web searches on 29 November 2026 (queries on local solubility / a 5-adic
obstruction for the 3×3 magic square of squares, and on Kepler71's local tests); the hits were general pages
(arXiv 2510.08286, 1809.03067, 2609.09351, 1506.06621, 2406.09364, 1908.03236, 2311.06326, 2504.16260; MathPages
kmath417; Wikipedia), of which I opened only the abstract page of arXiv:1809.03067 (C. Woll, 2018: residues of a
magic square of squares at primes dividing the central entry; no ratio `m : n`, no condition modulo 25; the page
marks version 2 as withdrawn). Not searched by me: Zenodo, GitHub, multimagie.com, MathSciNet; no paper was read
in full. A statement equivalent to LL-5 may exist in a source nobody here has read.

## 7. Not done

- No person has read this note. No Lean was run; the Lean column of §4 is a reading of the sources plus a text
  search for the names.
- The laws at 2, 3, 7 (LL-2, LL-3, LL-7) and the tables for all labels (LL-T) are not treated.
- The proof is for the four corner forms; nothing is proved here about the five-form test.
- `ll5_check.py` is my own code, not reviewed; its sections N, S, T are exhaustive at the stated moduli, its
  sections I (random part) and R are samples (counts in `ll5_check.txt` and `NOTES.md`).
