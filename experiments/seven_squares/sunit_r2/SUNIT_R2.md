# Theorem S2: centre roots with two prime factors — what is proved, the table of shapes, what is open

Written by an AI model, not read by a person. Tier C: written proofs, reviewed by separate AI agents (z27 and z28,
run 14: they hold; rule E rests on PARI's `ellrank`; text fixes applied). Sub-agent `s2`, 27 November 2026.
"Proved" in this note means a written proof (not kernel-checked): written out below step by step; each proof says what it depends on (unique factorisation in `ℤ[i]`,
two theorems of Fermat, and in one rule a rank computed by PARI). "Tested" means an experiment, with its count.

**The two-prime theorem is not proved.** What is proved is Theorem S2 below: the case `e = pq`, a classification
of every possible solution into two shapes with explicit divisibilities and inequalities, and seven rules that
close families of shapes. The first open case is `e = p²q`, where exactly one support survives (for seven-square
configurations; for magic squares of nine distinct squares `e = p^k q^l` with `k, l ≤ 124` is excluded by Theorem 124
of run 14, `../../centre_primes/nine_two_primes/`, tier C).

## 0. Set-up (checked)

Notation of `SUNIT_THEOREM.md` and `SUNIT_R1.md`. `e = p^k q^l`, `p ≠ q` primes `≡ 1 (mod 4)`, `k, l ≥ 1`, `π | p`,
`σ | q` Gaussian primes, `z = (π/π̄)²`, `w = (σ/σ̄)²`, `z = e^{iθ}`, `w = e^{iφ}`. Since `N(g_x) = 2e²`,
`g_x = unit·(1+i)·π^j π̄^{2k−j} σ^h σ̄^{2l−h}` and `y_x = g_x²/(2e²) = ±i·z^{α_x} w^{β_x}` with `α_x = j − k ∈ [−k, k]`,
`β_x = h − l ∈ [−l, l]`. So `x/e² = Re y_x = ∓ Im(z^{α_x} w^{β_x}) = ∓ sin(α_x θ + β_x φ)` and the relation is

    ε_a sin t_a + ε_b sin t_b + ε_c sin t_c = 0,     t_x = α_x θ + β_x φ,   ε_x = ±1.                    (E)

Write `v_x = (α_x, β_x) ∈ ℤ²`. Replacing `(v_x, ε_x)` by `(−v_x, −ε_x)` changes nothing, so vectors are taken
modulo sign, normalised to `α_x ≥ 0`. `v_x ≠ 0` because `x ≠ 0`. `z^α w^β = ±1` only for `(α, β) = 0` (unique
factorisation). The three `x` play symmetric roles in (E). Exchanging `σ` and `σ̄` changes the sign of all `β`.

Integral form: `G_x = π^{k+α_x} π̄^{k−α_x} σ^{l+β_x} σ̄^{l−β_x}` has norm `e²`, `z^{α_x} w^{β_x} = G_x²/e²`, so
`e²·sin t_x = Im(G_x²)` and (E) is `Σ ε_x Im(G_x²) = 0` with `|G_x²| = e²` for all three `x`.

Primitive means `max α_x = k` and `max |β_x| = l`: `v_p(x) = 2(k − |α_x|)` if `α_x ≠ 0` and `v_p(x) ≥ 2k` if `α_x = 0`,
so if all `|α_x| < k` then `p²` divides the seven numbers. (Tested: `s2_setup_check.py` part 1, 12 centre roots,
89 values `x`: the list of all `x` with `e² ± x` squares equals the list `|e² Im(z^α w^β)|`, with these valuations.)

The whole of §1–§3 holds with `π, σ` replaced by Gaussian integers `ξ, η` of coprime norms, each prime to its
conjugate (then "`p^n`" reads `N(ξ)^n`); the inequalities are stated for primes.

## 1. Theorem S2

**Theorem S2.** Suppose a seven-square configuration has centre root `e = p^k q^l` as above (primitive scaling).

(a) *Shape.* After relabelling the three lines and possibly exchanging `σ` and `σ̄`, the support is one of
- **(2a) four corners:** `v_a = (k, l)`, `v_b = (k, −l)`, `v_c = (α, β)` with `0 ≤ α ≤ k`, `|β| ≤ l`, `v_c` not a
  corner and not on the list of (c) below;
- **(2b) one corner and two sides:** `v_a = (k, l)`, `v_b = (k, β_b)` with `|β_b| < l`, `v_c = (α_c, ±l)` with
  `0 ≤ α_c < k`.

(b) *Divisibilities and sizes.*
- In (2a), with `g = k − α`, `h = l − |β|`: (E) reads `2 sin(kθ) cos(lφ) = ± sin t_c` ("sin–cos type", `ε_a = ε_b`) or
  `2 cos(kθ) sin(lφ) = ± sin t_c` ("cos–sin type", `ε_a = −ε_b`), that is

      2·Im(π^{4k})·Re(σ^{4l}) = ± p^{2g} q^{2h}·Im(π^{4α} σ'^{4|β|})      (or with Re and Im exchanged on the left),

  `σ' = σ` or `σ̄`. Hence `p^{2g}` divides `Re(σ^{4l})` (resp. `Im`), `q^{2h}` divides `Im(π^{4k})` (resp. `Re`), and with
  `Re(σ^{4l}) = p^{2g} r`, `Im(π^{4k}) = q^{2h} s`: `2rs = ± Im(π^{4α} σ'^{4|β|})`. So `p^{2g} < q^{2l}` and `q^{2h} < p^{2k}`.
- In (2b), with `g = k − α_c`, `u = l − β_b`, `h = l − |β_b|`, and `u' = g` if `v_c = (α_c, l)`, `u' = 2k − g` if
  `v_c = (α_c, −l)`: `p^{2g}` divides `Re(σ^{2u})` or `Im(σ^{2u})`, `q^{2h}` divides `Re(π^{2u'})` or `Im(π^{2u'})`, so
  `p^{2g} < q^{u}`, `q^{2h} < p^{u'}`, and therefore `4gh < u·u'`. In particular `v_c = (α_c, −l)` or `β_b < 0`.
- In every case `p < 2q^l` and `q < 2p^k`; if `l = 1` then `p < q`.

(c) *Closed sub-shapes.* No solution has a support of one of these kinds (letters as in `s2_patterns.py`):
- **C** two equal vectors;
- **L** `±v_a ± v_b ± v_c = 0` for some signs;
- **F** `v_i ± v_j = ±2v_k` for some labelling (e.g. (2a) with `v_c = (k, 0)` or `(0, l)`);
- **I** (2b) with `4gh ≥ u·u'`;
- **P** (2a), `v_c = (α, 0)`, sin–cos type, unless `2k/α = N/D` in lowest terms with `N, D` odd and `N ≡ ±D (mod 32)`
  (this needs `k ≥ 23`); mirrored: `v_c = (0, β)`, cos–sin type, unless the same holds for `2l/β`;
- **Q** (2a), `v_c = (α, 0)`, cos–sin type, with `α/gcd(k, α)` odd; mirrored: `v_c = (0, β)`, sin–cos type, `β/gcd(l, β)` odd;
- **E** (2a), `k = 3`, `v_c = (2, 0)`, cos–sin type (depends on PARI: a curve of conductor 34 has rank 0);
  mirrored: `l = 3`, `v_c = (0, 2)`, sin–cos type.

(d) *Corollaries.*
- **`e = pq` is impossible** (`p ≠ q` primes `≡ 1 (mod 4)`): no seven-square configuration, hence no 3×3 magic
  square of nine distinct squares, has centre root `pq`; with Theorem S1 of round 8 (`sunit_r1/SUNIT_R1.md`; only one
  prime `≡ 1 (mod 4)` in `e`, which is also Lemma R1, kernel-checked) this holds for every product of two distinct
  primes. More generally there is none with
  `y_x ∈ ±i·z^{{0,±1}} w^{{0,±1}}` for Gaussian integers `ξ, η` of coprime norms, each prime to its conjugate.
- **`e = p^k q`** (`l = 1`): the support is `(k, 1), (k, −1), (α, ±1)` with `0 < α < k`; or `(k, 1), (k, −1), (α, 0)` with
  `0 < α < k` not closed by P, Q, E; or `(k, 1), (k, 0), (α_c, −1)` with `3k/5 < α_c < k`. Moreover `p < q < 2p^k`.
- **`e = p²q`**: up to `σ ↔ σ̄` the only possible support is `(2, 1), (2, −1), (1, 1)`. With `π⁴ = x_1 + ix_2` and `E = ±1`
  the sign of the equation: `σ⁴ = ±(Eπ⁸ + π²π̄⁶ − Eπ̄⁸) = ±(p²x_1 + i x_2(4Ex_1 − p²))` (sin–cos type), or
  `σ⁴ = ±(π⁸ + π̄⁸ − Eπ²π̄⁶)/δ = ±((2(x_1² − x_2²) − Ex_1p²) + i·Ex_2p²)/δ` with `δ = 3` if `x_1 ≡ −E (mod 3)` and
  `δ = 1` otherwise (cos–sin type; review z27). **Open** (§4).

## 2. Proofs

**Step U (four sides).** Multiply (E) by `2i·e²`: `Σ ε_x (G_x² − Ḡ_x²) = 0`, six Gaussian integers. With `A = max α_x`,
the `π`-adic valuations are `v_π(G_x²) = 2(k + α_x)`, `v_π(Ḡ_x²) = 2(k − α_x)`; the smallest value `2(k − A)` occurs only
among the `Ḡ_x²` with `α_x = A` (if `A > 0`). A sum that is zero cannot have a single term of smallest valuation, so
at least two `x` have `α_x = A`. At `σ`, with `B = max|β_x| > 0`: the terms of smallest valuation `2(l − B)` are the
`Ḡ_x²` with `β_x = B` and the `G_x²` with `β_x = −B`; one `x` gives at most one of them, so at least two `x` have
`|β_x| = B`. (`A = 0` or `B = 0` is the rank-one case,
excluded by Theorem S1.) Primitive: `A = k`, `B = l`. Depends on: unique factorisation.
In the primitive scaling this is the statement "at most one of `x_1, x_2, x_3` is divisible by `p`" (`v_p(x) = 0` iff
`|α_x| = k`), which Lemma 3 of `experiments/seven_squares/few_centre_primes_search/NOTES_L4.md` proves directly: if `p` divides two of them it
divides the third and all seven numbers, which are squares, so `p²` divides all seven.

**Shape.** Two of three vectors have `α = k`, two have `|β| = l`, so one has both: a corner; exchange `σ, σ̄` to make
it `v_a = (k, l)`. If a second vector is a corner it is `(k, l)` (two equal vectors, rule C) or `(k, −l)` (shape 2a).
Otherwise exactly one other vector has `α = k` and exactly one other has `|β| = l`, and they are different vectors
(shape 2b). `s2_patterns.py` asserts this for all 102 228 supports with `k, l ≤ 6`.

**First step, quantitative.** Let `α_a = α_b = k > α_c ≥ 0`, `g = k − α_c`. Modulo `π^{2g}` all terms vanish except
`ε_a Ḡ_a² + ε_b Ḡ_b²`, which is a `π`-unit times `ε_a σ̄^{2u} + ε_b σ^{2u}`, `u = |β_a − β_b|`. So `π^{2g}` divides
`2Re(σ^{2u})` (if `ε_a = ε_b`) or `2i·Im(σ^{2u})`; these are a rational integer and `i` times one; a rational integer
divisible by `π^{2g}` is divisible by `π̄^{2g}` (conjugate) and so by `p^{2g}`, and `p` is odd, so `p^{2g}` divides `Re(σ^{2u})` resp.
`Im(σ^{2u})`. Both are non-zero (`u = 0` is rule C) and smaller than `q^u` in absolute value. Tested as an
equivalence that needs no solution (`s2_setup_check.py` part 2: `p^{2g} | Σ ε_x Im(G_x²)` if and only if `p^{2g} | R`,
28 512 cases of primes, exponents, support and signs; the divisibility holds in 224 of them, so the first
step alone does not exclude everything).
In (2b) the pair at `π` is `{a, b}` (`u = l − β_b`) and the pair at `σ` is `{a, c}`; for the latter flip `v_c` to have
`β = +l`, which gives `u' = k − α_c` or `k + α_c`.

**(b), shape (2a).** `sin(kθ + lφ) ± sin(kθ − lφ)` is `2 sin(kθ)cos(lφ)` or `2 cos(kθ) sin(lφ)`. Write
`π^{4k} = X_1 + iX_2`, `σ^{4l} = Y_1 + iY_2`, so `sin kθ = X_2/p^{2k}`, `cos lφ = Y_1/q^{2l}`, and
`sin t_c = Im(π^{4α}σ'^{4|β|})/(p^{2α}q^{2|β|})`. Clearing denominators gives the displayed identity. `X_2` is prime to `p`
(`π^{4k}` is not divisible by `π̄`) and `Y_1` is prime to `q`, so `p^{2g}` divides `Y_1` and `q^{2h}` divides `X_2`.

**Sizes.** (2b): `g ≥ 1` and `u ≤ 2l − 1`, so `p² ≤ p^{2g} < q^u < q^{2l}`, `p < q^l`. (2a) with `g ≥ 1`:
`p² ≤ p^{2g} ≤ |Re or Im σ^{4l}| < q^{2l}`. (2a) with `g = 0`, `v_c = (k, β)`, `0 < |β| < l` (`β = 0` is rule F), sin–cos type:
with `σ'^{4|β|} = b_1 + ib_2` the identity is `2X_2Y_1 = ± q^{2h}(X_1 b_2 + X_2 b_1)`, so `X_2(2Y_1 ∓ q^{2h} b_1) = ± q^{2h} X_1 b_2`;
`gcd(X_1, X_2) = 1`, so `X_1` divides `2Y_1 ∓ q^{2h}b_1` (non-zero, since `q ∤ Y_1`) and `X_2` divides `q^{2h}b_2`; hence
`|X_1| < 3q^{2l}`, `|X_2| ≤ q^{2l}`, `p^{4k} < 10·q^{4l}`, `p ≤ p^k < 1.78·q^l`. The cos–sin type is the same with `X_1, X_2` and
`Y_1, Y_2` exchanged. The same with the primes exchanged gives `q < 2p^k`. For `l = 1` the case `g = 0` does not
occur (`v_c = (k, 0)` is rule F, `(k, ±1)` rule C) and `u = 1`, so `p² ≤ p^{2g} < q²`.

**Rule C.** If `v_a = v_b` and `ε_a = −ε_b` the two terms cancel and `sin t_c = 0`, impossible. If `ε_a = ε_b`,
`2 sin t_a = ∓ sin t_c`: with `x = e² sin t_a`, the four numbers `e² − x, e², e² + x, e² + 2x` are squares
(`e² ± Im(G²) = (u ± v)²` for every `G = u + iv` of norm `e²`, so every lattice point of the box gives squares
`e² ± e² sin t`), in arithmetic progression with difference `x ≠ 0`. Four distinct squares in arithmetic progression
do not exist (stated by Fermat, proved by Euler). Depends on: that theorem.

**Rule L.** Flip vectors so that `t_c = t_a + t_b`. Then, according to the signs,
`sin s + sin t + sin(s+t) = 4cos(s/2)cos(t/2)sin((s+t)/2)`, `sin s + sin t − sin(s+t) = 4 sin(s/2) sin(t/2) sin((s+t)/2)`,
`sin s − sin t + sin(s+t) = 4 sin(s/2)cos(t/2)cos((s+t)/2)`, `−sin s + sin t + sin(s+t) = 4cos(s/2)sin(t/2)cos((s+t)/2)`
(tested at 2000 random points, `s2_rule_checks.py` 1). A factor vanishes only if `e^{is}`, `e^{it}` or `e^{i(s+t)}` is `±1`,
i.e. some `v_x = 0`. Depends on: unique factorisation.

**Rule F.** Flip vectors so that `t_i + t_j = 2t_k`; put `d = (t_i − t_j)/2`, the angle of the vector `v_i − v_k ∈ ℤ²`
(non-zero by rule C). (E) is `ε_i sin(t_k + d) + ε_j sin(t_k − d) + ε_k sin t_k = 0`. If `ε_i = ε_j`: `cos d = ±1/2`, impossible
because `cos d` is a fraction with odd denominator. If `ε_i = −ε_j`: `2 cos t_k sin d = ± sin t_k`. Write
`e^{it_k} = (x_1 + ix_2)/n_1²`, `e^{id} = (d_1 + id_2)/n_2²` in lowest terms (the denominators are `p^{2|α|}q^{2|β|}`, squares;
`x_1 + ix_2` and `d_1 + id_2` are prime to their conjugates; `x_1x_2d_2 ≠ 0`). Then `2x_1d_2 = ± x_2n_2²`. As
`gcd(n_2, 2d_2) = 1`, `n_2²` divides `x_1`; as `gcd(x_1, x_2) = 1`, `x_1` divides `n_2²`. So `x_1 = ± n_2²` and
`n_2⁴ + x_2² = n_1⁴` with `x_2 ≠ 0`, contradicting Fermat's theorem that `X⁴ − Y⁴ = Z²` has no solution in non-zero
integers. Depends on: that theorem.

**Rule I.** `p^{2g} < q^u` and `q^{2h} < p^{u'}` give `p^{4gh} < q^{2hu} < p^{uu'}`.

**Rule P.** Let `π⁴ = x_1 + ix_2`; `π` is odd, so `π⁴ ≡ 1 (mod 8)`: `λ = v_2(x_2) ≥ 3`, and `x_1 ≡ p² (mod 32)` (from
`(x_1 − p²)(x_1 + p²) = −x_2²` and `x_1 + p² ≡ 2 (mod 8)`). Binomial expansion:
`Im(π^{4n}) = n x_1^{n−1} x_2 (1 + 2^{2λ}·ρ)` with `ρ` a 2-adic integer (the term with `x_2^j`, `j` odd, divided by the first is
`(1/j)·C(n−1, j−1)·(−1)^{(j−1)/2}(x_2/x_1)^{j−1}`). In the same way `Re(σ^{4l}) ≡ q^{2l} (mod 32)`. The equation
`2·Im(π^{4k})·Re(σ^{4l})·p^{2α} = ± Im(π^{4α})·p^{2k} q^{2l}` becomes `2k·(x_1/p²)^{k−α}·(1 + 32ρ') = ± α`, so `2k/α ∈ ±1 + 32ℤ_2`.
Then `2k/α = N/D` with `N, D` odd, `N ≡ ±D (mod 32)`, `N > 2D`; the smallest `k` is 23 (`N/D = 23/9`, `α = 18`).
Tested: the two 2-adic statements, 21 primes, 1344 triples (`s2_rule_checks.py` 3). Depends on: nothing else.

**Rule Q.** The equation is `2·Re(π^{4k})·Im(σ^{4l}) = ± p^{2g} q^{2l}·Im(π^{4α})`. `Im(σ^{4l})` is prime to `q`, so
`Re(π^{4k}) = q^{2l}s`; `Re(π^{4k})` is prime to `p`, so `Im(σ^{4l}) = p^{2g}r`; `2rs = ± Im(π^{4α})`. So `s` divides
`gcd(Re π^{4k}, Im π^{4α})`. Claim: this gcd is 1 if `m = α/d` is odd, `d = gcd(k, α)`, `n = k/d`. A prime `ℓ` dividing
both is odd and not `p`; with `ρ = π^{4d}/π̄^{4d}` in `(ℤ[i]/ℓ)^×`: `ρ^m = 1` and `ρ^n = −1`, so the order of `ρ` divides
`gcd(m, 2n) = 1`, `ρ = 1`, contradiction. Hence `Re(π^{4k}) = ± q^{2l}` and `(q^l)⁴ + (Im π^{4k})² = (p^k)⁴`, contradicting
Fermat as in rule F. Tested: the gcd claim in 441 cases; it fails in 147 cases with `m` even, so the
hypothesis is needed (`s2_rule_checks.py` 2).

**Rule E.** `k = 3`, `v_c = (2, 0)`, cos–sin type: `2cos 3θ·sin lφ = ± sin 2θ`, so with `c = cos θ`:
`sin lφ = ± sin θ/(4c² − 3)`, and `cos lφ` rational forces `(4c² − 3)² − (1 − c²) = 16c⁴ − 23c² + 8` to be a rational square.
The curve `v² = 16c⁴ − 23c² + 8` has the rational point `(1, 1)`; PARI (`ellrank`, `elltors`): its Jacobian has
conductor 34, rank 0 and 6 rational points, which are the four points `c = ±1`, `v = ±1` and the two points at
infinity. `c = ±1` means `sin θ = 0`, excluded. Depends on: PARI's 2-descent for this curve (`s2_rule_checks.py` 4): `ellrank`
returns `0 ≤ rank ≤ 0`; the upper bound is the 2-Selmer rank, an exact computation whose only number field, `ℚ(√2)`,
has a certified trivial class group (`bnfcertify`, review z27); so the rank is 0 unconditionally, given PARI's
implementation. (Review z28 adds: the analytic rank is 0, `L(E, 1) ≈ 0.749` numerically, and every elliptic curve
over ℚ of conductor below 37 has rank 0, a classical fact that could replace PARI here; not used.)

**Corollary `e = pq`.** `k = l = 1`. (2a): `v_c ∈ {(1, 0), (0, 1)}`: rule F. (2b): `v_b = (1, 0)`, `v_c = (0, 1)`:
`v_a − v_b − v_c = 0`, rule L. Depends on: unique factorisation, Fermat's `X⁴ − Y⁴ = Z²` (rule F) and Fermat–Euler's
four squares (rule C, for two equal vectors, which the hypotheses `a, b, a + b ≠ 0` allow); and Theorem S1 of round 8
(or Lemma R1) if a prime is 2 or `≡ 3 (mod 4)`.

**Corollary `l = 1`.** (2a): `v_c = (α, ±1)` or `(α, 0)`; `(0, 1)` and `(k, 0)` are rule F, `(k, ±1)` rule C. (2b):
`v_b = (k, 0)`, `h = 1`, `u = 1`; `v_c = (α_c, 1)` gives `u' = g`, closed by I; `v_c = (α_c, −1)` gives `u' = 2k − g`, open iff
`5g < 2k`; `(0, −1) = −(0,1)` gives rule L.

**Corollary `e = p²q`.** By the previous corollary: (2a) with `v_c = (1, 0)` (P for the sin–cos type, since `2k/α = 4`;
Q for the cos–sin type, since `α/gcd = 1`), (2a) with `v_c = (1, ±1)` (open; the two signs are exchanged by `σ ↔ σ̄`),
(2b) needs `6/5 < α_c < 2`: none. For `v_c = (1, 1)`, sin–cos type: `p² | Y_1 = Re σ⁴`, `Y_1 = p² r`, and with
`Im π⁸ = 2x_1x_2`: `4x_1x_2 r = ±(x_1Y_2 + x_2 p² r)`. So `x_1 | r`, `x_2 | Y_2`; with `r = x_1r'`, `Y_2 = x_2y'`: `y' = r'(±4x_1 − p²)`,
and `r'` divides `Y_1` and `Y_2`, so `r' = ±1`. The cos–sin type: `tan φ = ± x_2p²/(2(x_1² − x_2²) ∓ x_1p²)`.
So `σ⁴ ∈ ℚ·T`, `T = (2(x_1² − x_2²) − Ex_1p²) + iEx_2p² = π⁸ + π̄⁸ − Eπ²π̄⁶`. `gcd(Re T, Im T)` is prime to `p` and
equals `gcd(2x_1 − Ep², x_2)`, which divides 3 because `(2x_1 − Ep²)(2x_1 + Ep²) = 3x_1² − x_2²` and
`v_3(3x_1² − x_2²) = 1` when `3 | x_2`; as `3 | x_2` always, it is 3 exactly when `x_1 ≡ −E (mod 3)`. Hence
`σ⁴ = ±T/δ` (review z27, `reviews/checks/z27/p2q_reduction.py`). In the sin–cos type the same argument is
shorter than the one above: `S = p²x_1 + ix_2(4Ex_1 − p²)` is primitive, so `σ⁴ = ±S`.

## 3. Table of shapes

`s2_patterns.py` enumerates every support with `k, l ≤ 6` (102 228) and applies the rules.

| shape | sub-shape | status |
|---|---|---|
| fewer than two vectors on a side of the box | any | impossible (step U); 96 306 of the 102 228 supports |
| 2c | two equal vectors | impossible (C); 2268 supports |
| 2a | `v_c = (k, 0)` or `(0, l)` | impossible (F) |
| 2a | `v_c = (α, 0)`, `0 < α < k`, sin–cos type | impossible for `k ≤ 22` (P); else reduced to `2k/α ≡ ±1 (mod 32)` |
| 2a | `v_c = (α, 0)`, cos–sin type | impossible if `α/gcd(k, α)` odd (Q) or `(k, α) = (3, 2)` (E); else **open** |
| 2a | `v_c = (0, β)` | the mirror of the two lines above |
| 2a | `v_c = (k, β)` or `(α, ±l)`, on a side | **open**; identity and divisibilities of (b); `p^k < 1.78 q^l` resp. `q^l < 1.78 p^k` |
| 2a | `v_c` inside the box, off the axes | **open**; `p^{2g} | Re/Im σ^{4l}`, `q^{2h} | Im/Re π^{4k}`, `2rs = ± Im(π^{4α}σ'^{4|β|})` |
| 2b | `4gh ≥ uu'` | impossible (I) |
| 2b | `4gh < uu'` | **open**; `p^{2g} | Re/Im σ^{2u}`, `q^{2h} | Re/Im π^{2u'}` |

Counts for `k, l ≤ 6`. A support is a multiset of three non-zero vectors modulo sign with `max α = k`, `max |β| = l`
(primitive; repetition allowed, for rule C); images under `σ ↔ σ̄` and under `p ↔ q` are counted separately
(102 228 supports, 25 927 up to these symmetries; review z28). Step U excludes 96 306, rule C 2268; of the remaining
3654, rule L closes 72 (all of shape 2b), F 72 (shape 2a, `v_c = (k, 0)` or `(0, l)`), I 1712, and P, Q, E together
144 (both types closed). Within this range L and F are redundant: every support they close is also closed by I,
resp. by P and Q; so the table does not test rules L and F, the exception of rule P (it needs `k ≥ 23`) or the
mirror's assignment of the two types, and their correctness rests on the written proofs (review z28). 1654 supports
are not closed (per `(k, l)` in `s2_patterns.txt`): 846 of shape 2a (36 with one type closed) and 808 of shape 2b;
845 up to `σ ↔ σ̄` (on vectors modulo sign this is also `π ↔ π̄`; review z27), 435 up to `σ ↔ σ̄` and `p ↔ q`
(review z28). Per `(k, l)`: 0 for `(1, 1)`; 2 for each of `(2, 1)` and `(1, 2)` (one each up to `σ ↔ σ̄`; one support
up to both symmetries); 6 for `(3, 1)` (3 up to `σ ↔ σ̄`); 8 for `(2, 2)` (4 up to `σ ↔ σ̄`); 162 for `(6, 6)`.

## 4. What is open, and why

1. **`e = p²q` (and `pq²`).** One support, `(2, 1), (2, −1), (1, 1)`, two types. Necessary condition: with
   `c = cos θ = Re(π⁴)/p²`, `1 − 8c(2c − 1)(c² − 1)` (sin–cos type, `E21a`; or `c → −c`) or `16c⁴ ∓ 8c³ − 16c² ± 4c + 5`
   (cos–sin type, `E21b`) is a rational square. Both genus-one curves have **rank 2** (PARI), so this quotient
   does not decide it. A solution needs more: `c = cos 4ψ` with `(cos 2ψ, sin 2ψ)` a rational point of the circle
   (`cos 2ψ = (m² − n²)/p`), which puts the point on the genus-3 curve `v² = F(2d² − 1)`, and `v` itself must be the
   square `(q/p²)²`. Tested: for all 456 137 primitive `ξ = m + ni`, `m ≤ 1500` (not only primes), none of the four
   vectors has a square norm (`s2_p2q.py`). Not done: the Jacobians of the genus-2 and genus-3 quotients (no
   Magma here; PARI has no descent in genus 2).
2. **A third vector strictly inside a side or inside the box** (shape 2a) and **shape 2b with `4gh < uu'`.** Here the
   primes are unknown and all three places (`π`, `σ`, real) are consistent to first order; each fixed support is
   a curve in `ℙ¹ × ℙ¹` (coordinates `arg π`, `arg σ`) whose genus grows with the exponents, with the trivial rational
   points `θ = 0` or `φ = 0`, so there is no local obstruction. For a fixed support Faltings gives finiteness, not
   a list. Baker-type bounds do not apply directly: the divisibilities give lower bounds for `|Re σ^{2u}|`, not
   upper bounds.
3. **2-adic condition, not used as a rule in general.** With `ℓ_z = −i·log z`, `ℓ_w = −i·log w ∈ 8ℤ_2`:
   `v_2(Σ ε_x(α_x ℓ_z + β_x ℓ_w)) ≥ 3·min_x v_2(α_x ℓ_z + β_x ℓ_w) − 1`. It restricts `(p, q)` to a 2-adic neighbourhood for
   each support; it closes a support only when one coordinate is absent (rule P).
4. The general rank-2 case (three points in a rank-2 group whose basis is not of the form `ξ/ξ̄, η/η̄` with coprime
   norms) is not covered by the proofs; it is only sampled by the search (tier 4: 275 pairs with non-coprime norms).

## 5. Experiments (all exact integer arithmetic)

- `s2_search.py`: solutions of (E) with exponents in a box, i.e. `x_1 + x_2 = x_3` among the numbers
  `N²·|Im(z^α w^β)|`. Four tiers: 10 731 prime pairs `p < q < 2000` with exponents up to 6 (so every `e = p^k q^l` with
  `k, l ≤ 6`); 406 pairs below 300 with exponents up to 14; 55 pairs below 100 with exponents up to 30; and 1948 of
  the 1953 pairs of arbitrary primitive Gaussian integers of norm up to 400 (1673 with coprime norms, 275 without; 5
  pairs with coincident values, i.e. multiplicatively dependent `z, w`, are skipped, review z28),
  exponents up to 6. **0 solutions** in every tier. Nearest misses `|x_1 + x_2 − x_3|/N²`: `4.0·10⁻¹⁴`, `5.7·10⁻¹⁷`,
  `2.0·10⁻¹⁶`, `5.5·10⁻¹⁴` (`s2_search.txt`).
- `seven_search.txt` of the repository lists no configuration with three full lines through the centre up to centre
  root `10⁹`; its only hits are the multiples of Bremner's square, centre root `425 = 5²·17` (two primes). Its two
  full lines are `x = 97104, 138600` with exponents `(α, β) = (2, 0)` and `(1, −1)`: rank 2, but the third line
  (`41496` or `180096`) is not full, and among the 7 full lines of `e = 425` the smallest `|x_1 + x_2 − x_3|` is 1704
  (`s2_setup_check.py` part 3). Its two full lines have exponents `(2, 0)` and `(1, −1)`, one on each side of the box.
  By step U a third full line completing them would have to be a corner `(2, ±1)`; both supports `(2, 1), (2, 0),
  (1, ±1)` (after `σ ↔ σ̄`) are shape 2b and closed by rule I (`4gh = 4 ≥ uu' = 1`, resp. 3). For `e = 425` the corner
  deviations are 72384 and 180576, not the needed 41496 (review z28).

## 6. Not done

- The two-prime theorem. The strongest proved statement is Theorem S2; the first open centre root shape is `p²q` (seven
  squares; for nine squares see Theorem 124, `../../centre_primes/nine_two_primes/`).
- No linear forms in logarithms, no Skolem/Chabauty computation, no descent beyond PARI's `ellrank` on three curves.
- The proofs were checked by two further AI agents (reviews z27 and z28, run 14), not in Lean. Rule E depends on PARI.
- Rules P, Q, E were only worked out for a third vector on a coordinate axis.
