# The exceptional (square-type) locus: the Selmer group of the Frey curve, the next level, the class step, and why no unconditional infinite family was found

> Integrator's note (run 16): reviewed by a separate hostile AI agent: z51 (`reviews/review_z51.md`: XF-3/XF-4 equal X8's Theorem P; L1–L3 and XF-8 hold, step (C) is X8's R3; XF-7 holds with gaps); sentences below that say "not reviewed" describe the delivery; z51's replacement texts are applied. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Sub-agent `exc`, 29 November 2026. Tier D (experiment) with written
proofs (tier C at best: read by no person and by no reviewer). No census count changes; no existing file was edited;
nothing was sent or published. No novelty or priority is claimed (§9). Status words: **proved** = written out here
step by step, with the dependencies named; **proved by enumeration** = a finite check whose completeness is argued;
**tested on N** = experiment on N distinct cases; **quoted** = taken from a named source, not re-derived;
**obstacle** = a reason why a method cannot work, with its status. Everything here is my own derivation; the results
of the conductor's agent X8 (Theorems B, P, U, U′) were available only as a five-line summary and are compared in §8.

## 0. Result in short

1. **No unconditional infinite family was found (goal (a): negative).** Every idea (i)–(v) fails for a reason that is
   written down in §7. The core is XF-1/XF-7: a 2-descent on `E_b` or its twist sees the number of prime factors of
   two of the three forms `a, b, k` and of the primes `≡ 1 (mod 8)` of the third, and its parity is the root number;
   an unconditional family needs at least **two binary quadratic forms prime at the same lattice points**
   (`|r² − 2rs − s²|` and `r² + s²`), which no theorem known to me gives (parity problem of sieve theory).
   What is new relative to "three forms prime at once": **the primes `≡ 7 (mod 8)` of `b` never enter** (XF-1), so
   the hypothesis drops from three prime forms to two prime forms and two sieve conditions (XF-6).
2. **XF-1 (proved; tested on 1,116 curves, 0 differences with PARI).** `Sel²` of `E(α,β): y² = x(x+β²)(x−α²)` is
   `E[2]` plus the kernel of a symmetric Legendre matrix on `A ∪ B₁ ∪ K`.
3. **XF-2 (proved).** Jacobi symbol `(k/|α|) = +1` iff `|α| ≡ ±1 (mod 16)`.
4. **XF-3, XF-4 (proved given the quoted T1–T4 and one enumeration at 2; tested on 1,630 curves against PARI, 250
   against the repository's engine, 0 differences).** The next level for `|α| = p`, `k` prime and every prime of `β`
   `≡ 7 (mod 8)`: rank 0 iff-type law modulo 16 and 32, with one Legendre symbol `(p/q)` when `k ≡ 5 (mod 8)` (a
   congruence in X8's `(r, s)`; equal to X8's Theorem P on every prime triple tested, review z51).
5. **XF-5 (proved).** Weak class step: if no prime `≡ ±1 (mod 8)` divides `mn`, every five-form solution has
   `d0·d8 = 2`, which is all that the curve `E_b` needs from step (A). Tested on 404 ratios.
6. **XF-6 (proved given step (C); infinitude conditional).** An explicit closed family; 194 of the 5,356 square-type
   ratios with `m ≤ 30000` (33 under the prime hypothesis of XF-4).

## 1. Notation and normalisation

Square-type ratio: coprime `m > n > 0`, `m² + n² = k²`; `a = m − n`, `b = m + n`, `a² + b² = 2k²`.
`E(α, β): y² = x(x + β²)(x − α²)` for coprime odd `α, β` with `α² + β² = 2k²`. Then `E_b = E(a, b)` and its twist
by `−1` is `E(b, a)` (`x ↦ −x`). So one statement about `E(α, β)` covers both curves of step (C).

**Normalised parameters.** `m + in = ±(r + is)²` or `n + im = ±(r + is)²`. Take `r` odd `> 0` and `s` even of
either sign, coprime, and put

    a(r,s) = r² − 2rs − s² = (r − s)² − 2s²,   b(r,s) = r² + 2rs − s² = (r + s)² − 2s²,   k = r² + s²,
    a + ib = (1 + i)(r + is)².

Then `a ≡ b ≡ 1 (mod 8)` as signed integers (write `s = 2σ`: `a = r² − 4σ(r + σ)` and `σ(r + σ)` is even), more
precisely `a ≡ (r + s)²`, `b ≡ (r − s)² (mod 16)` (`a − (r + s)² = −8σ(r + σ)`); so `a ≡ b (mod 16)` if `4 | s`
and `b ≡ a + 8 (mod 16)` if `s ≡ 2 (mod 4)`; `a, b, k` are pairwise coprime; `b(r, s) = a(r, −s)`. Each
square-type ratio comes from exactly two normalised pairs, `(r, s)` and `(r, −s)`, which give `E(a, b)` and
`E(b, a)`: the ratio is `m = (|a| + |b|)/2`, `n = ||b| − |a||/2` (checked for the 5,356 ratios, `XF_family.txt`).
Every odd prime of `a, b` is `≡ ±1 (mod 8)` (2 is a square modulo it), every prime of `k` is `≡ 1 (mod 4)`.

`A` = primes of `α`, `B₁` = primes `≡ 1 (mod 8)` of `β`, `B₇` = primes `≡ 7 (mod 8)` of `β`, `K` = primes of `k`.

## 2. XF-1: the 2-Selmer group (proved)

Descent map `δ(x, y) = (x, x + β², x − α²)` into triples of classes `(d1, d2, d3)` of `ℚ*/ℚ*²` with square product
(standard complete 2-descent, e.g. Silverman, *AEC*, X.1.4; roots `e = (0, −β², α²)`). Torsion images:
`(0,0) ↦ (−1, 1, −1)`, `(α², 0) ↦ (1, 2, 2)`, `(−β², 0) ↦ (−1, 2, −2)`.

**Local images** (each has 4 elements at odd `p`, 8 at 2, 2 at ∞; standard):

- `∞`: `d2 > 0`. (Roots `−β² < 0 < α²`; on the bounded component the signs are `(−, +, −)`.)
- `2`: `{d1 ∈ ±ℚ₂*²} × {d2 ∈ ⟨2, 5⟩ℚ₂*²}`, i.e. generated by `(−1,1,−1)`, `(1,2,2)`, `(1,5,5)`. *Proof.* The first
  two are torsion images. `x = 1/4` is the abscissa of a point of `E(ℚ₂)`: `x + β² = (1 + 4β²)/4`,
  `x − α² = (1 − 4α²)/4`, and `1 + 4β² ≡ 1 − 4α² ≡ 5 (mod 8)` for odd `α, β`; its image is `(1, 5, 5)`. The three
  are independent and the image has 8 elements. ∎ (`XF_selmer.txt`, part A; found first with the repository's
  `sel.local_image` on 1,260 curves.)
- `p | α` (odd): `{(d, 1, d)}`. The roots `0, α²` collide; the reduction is `y² = x²(x + β²)`, a node with tangent
  slopes `±β`: split. With `t = y/x`, `x + β² = t²`, so `d2 = 1` on the points of non-singular reduction, and
  `x + β² ≡ β²` at the points reducing to the node. So `d2` is a square for every point, and
  `{(d, 1, d)}` has the right size 4.
- `p | k`: `{(1, d, d)}`. The roots `−β², α²` collide (`α² + β² ≡ 0`); the third root is `0` and the tangent slopes
  are `±α`: split; the same argument with `x = t²`.
- `p | β`, `p ≡ 1 (mod 8)`: `{(d, d, 1)}`. The roots `0, −β²` collide; `x − α² = t²`; slopes `±√(−α²)`, split.
- `p | β`, `p ≡ 7 (mod 8)`: **the unramified classes** `{(u1, u2, u1u2) : u_i units}`. Here the node is
  non-split. The points of non-singular reduction have image in `{(u, u, 1)}` (again `x − α² = t²`, and
  `x ≡ x + β²`); `(0,0)` reduces to the node and has image `(−1, 1, −1)`, with `−1` a non-square. The image has 4
  elements, is generated by the image of `(0,0)` and of the index-2 subgroup of points of non-singular reduction,
  hence contains a non-trivial `(u, u, 1)`: it is the full group of 4 unramified classes. This is the condition of
  a prime of good reduction: **such a prime imposes nothing and contributes no class.**

**Theorem XF-1.** Modulo the torsion classes `(−1,1,−1)`, `(1,2,2)`, every element of `Sel²(E(α, β))` has a unique
representative `(D_A·D_B, D_B·D_K, D_A·D_K)` with `D_A | ∏A`, `D_B | ∏B₁`, `D_K | ∏K` positive and squarefree, and
such a triple is in `Sel²` iff

    (D_B·D_K / p) = 1  for p ∈ A,     (D_A·D_K / q) = 1  for q ∈ B₁,     (D_A·D_B / ℓ) = 1  for ℓ ∈ K.

So `dim Sel²(E(α, β)) = 2 + corank M`, where `M` is the square matrix over `𝔽₂` indexed by `A ∪ B₁ ∪ K` with entry
`[(j/i)]` (additive Legendre symbol) when `i, j` lie in different blocks and `0` inside a block. `M` is symmetric
with zero diagonal (reciprocity: every `ℓ ∈ K` is `≡ 1 (mod 4)`, every `q ∈ B₁` is `≡ 1 (mod 8)`).

*Proof.* By the local images: `d1` is a unit at `K ∪ B₇`, `d2` at `A ∪ B₇`, `d3` at `B₁ ∪ B₇`; at 2, `d1` is odd and
`≡ ±1 (mod 8)`, `d2` has unit part `≡ 1 (mod 4)`; `d2 > 0`. Multiplying by torsion makes `d1 > 0` and `d2` odd.
Then `d1 = D_A·D_B`, `d2 = D_{B}'·D_K`, and `d3 = d1d2` a unit at `q ∈ B₁` forces `D_B' = D_B`. The conditions at 2
and ∞ now hold by themselves (all primes of `A ∪ B₁` are `≡ ±1 (mod 8)`, all of `B₁ ∪ K` are `≡ 1 (mod 4)`). What is
left is: `d2` a square at `p ∈ A`, `d1` at `ℓ ∈ K`, and the unit part of `d3` at `q ∈ B₁`, which is `D_A·D_K` times a
square. ∎

**Corollaries (proved).** (1) `corank M ≡ |A| + |B₁| + |K| (mod 2)` (an alternating matrix has even rank).
(2) `corank M ≥ max(|A| − |B₁| − |K|, |K| − |A| − |B₁|, |B₁| − |A| − |K|)` (the columns of one block meet only the
rows of the other two). (3) `Sel² = E[2]`, hence rank 0, iff `M` is invertible; the smallest cases are
`A = {p}, B₁ = ∅, K = {ℓ}` with `(ℓ/p) = −1`, and `A = ∅, B₁ = {q}, K = {ℓ}` with `(ℓ/q) = −1`.
(4) By the 2-parity theorem (Monsky 1996; T. and V. Dokchitser 2010; **quoted from memory, not opened**) the root
number is `w(E(α, β)) = (−1)^{|A| + |B₁| + |K|}`.

**Test.** `XF_selmer.py`: all 558 square-type ratios with `r < 53` (`m ≤ 2703`), both curves, 1,116 curves:
`corank M = R + s` of PARI's `ellrank` on 1,116 of 1,116; the parity and the lower bound hold on all.
Distribution of `corank M`: 0: 288, 1: 499, 2: 262, 3: 64, 4: 3.

## 3. XF-2: the symbols forced by `a² + b² = 2k²` (proved)

**Theorem XF-2.** For normalised `(r, s)`, as Jacobi symbols: `(k/|a|) = (2/|r + s|)` and `(k/|b|) = (2/|r − s|)`.
So **`(k/|a|) = +1` iff `a ≡ 1 (mod 16)` iff `|a| ≡ ±1 (mod 16)`**, and the same for `b`. Also, for `|b| > 1`,
`(|a| / |b|) = (−1/r)·sgn(a)^{[s<0]}`.

*Proof.* For a signed integer `c ≡ 1 (mod 4)` and odd `n > 0`: `(n/|c|) = (c/n)`, `(2/|c|) = (2/c)`,
`(−1/|c|) = sgn c` (quadratic reciprocity; `c` is its own `c*`). So `(k/|a|) = (a/k)`. Modulo `k`: `r² ≡ −s²`,
hence `a ≡ −2s(r + s)`. `(−1/k) = 1`. `(s/k) = (2/k)^{v₂(s)}`, since for the odd part `s₀` of `|s|`,
`(s₀/k) = (k/s₀) = (r²/s₀) = 1`. `(|r + s|/k) = (k/|r + s|) = (2s²/|r + s|) = (2/|r + s|)`. So
`(k/|a|) = (2/k)^{1 + v₂(s)}·(2/|r + s|)`; `(2/k) = −1` exactly when `v₂(s) = 1` (`k ≡ 1 + s² mod 8`), so the first
factor is 1. `(2/|r + s|) = 1` iff `r + s ≡ ±1 (mod 8)` iff `(r + s)² ≡ 1 (mod 16)` iff `a ≡ 1 (mod 16)` (§1). For
`b` replace `s` by `−s`. Last formula: `(|a|/|b|) = (b/|a|)` (as `b ≡ 1 mod 4`); modulo `a`, `b ≡ 4rs`;
`(r/|a|) = (a/r) = (−s²/r) = (−1/r)`; `(s/|a|) = sgn(a)^{[s<0]}·(a/s₀) = sgn(a)^{[s<0]}·(r²/s₀)`. ∎

Tests: `(k/|α|)`: 1,112 curves, 0 failures (`XF_selmer.txt`, part C; Jacobi symbols, composite `|α|` included);
`(|a|/|b|)`: 1,628 pairs, 0 failures (`XF_pairing.txt`, part D).

**Where the symbol comes from (remark, for prime `p = |a|`).** Modulo `p`: `(1 + i)z² ≡ ib` for `z = r + is`, so
`z⁴ ≡ ib²/2 ≡ ik²` in `𝔽_p[i] = 𝔽_p[x]/(x² + 1)`. If `k` is a square modulo `p`, then `ζ = z/√k` satisfies `ζ⁴ = i`
and `ζ·ζ̄ = 1`: in each field component it is a primitive 16th root of unity with `ζ + ζ⁻¹ = 2r/√k ∈ 𝔽_p`, so
Frobenius sends `ζ` to `ζ^{±1}` and `p ≡ ±1 (mod 16)`: the "only if" half of XF-2 again. The same `ζ` gives the
factor at `p` of the pairing (§4).

## 4. XF-3 and XF-4: the next level (proved given T1–T4 and one enumeration; tested)

**Hypothesis P.** `(r, s)` normalised, `p = |a|` prime, `k` prime, every prime of `b` is `≡ 7 (mod 8)` (`|b| = 1`
allowed). Curve `E = E(a, b)`. (For a prime triple `(|a|, |b|, k)` this is the case `|b| ≡ 7 (mod 8)`.)

By XF-1, `Sel²/E[2]` is trivial if `(k/p) = −1` and is generated by `u = (p, 1, p)`, `v = (1, k, k)` if `(k/p) = +1`;
by XF-2 the first case is `a ≡ 9 (mod 16)`, the second `a ≡ 1 (mod 16)`. In the second case the Cassels–Tate
pairing on `Sel²/E[2]` is alternating, so it is non-degenerate iff `⟨v, u⟩ = −1`, and then
`Sel²` gives rank 0 with `Ш[2] ⊇ (ℤ/2)²`.

**Formula used (quoted; same hypotheses and sources as `note4/PAIRING_FORMULA_4.md` §1.3, T1–T4).** For
`Λ = (λ1,λ2,λ3)`, `μ ∈ Sel²`, the 2-covering `D_Λ: λ_i u_i² = x − e_i·u_0²` lies on three conics
`H_i: λ_j u_j² − λ_k u_k² = (e_k − e_j) u_0²`; let `L_i` be the tangent form of `H_i` at a rational point. Then
`⟨Λ, μ⟩ = ∏_v ∏_i (L_i(P_v), μ_i)_v`, `P_v ∈ D_Λ(ℚ_v)` arbitrary (Cassels, J. reine angew. Math. 494 (1998);
Fisher–Schaefer–Stoll 2010, §3 and Theorem 5.2 for the identification with the Cassels–Tate pairing). Hypotheses:
`Λ, μ ∈ Sel²`; the `L_i` do not vanish at `P_v`; each local factor is independent of `P_v` (T2); at an odd prime
where `D_Λ` and the conics have good reduction and `μ` is a unit the factor is 1 (T4; argued in note4 by
Hasse–Weil for `p ≥ 13`; for 3, 5, 7, 11 I rely on the numerical agreement below, **not proved here**).
Cassels' paper was not opened by me either.

**The points.** `Λ = v = (1, k, k)`, `μ = u = (p, 1, p)`, `e = (0, −b², a²)`, so `⟨v,u⟩ = ∏_w (L_1(P_w), p)_w·(L_3(P_w), p)_w`:

    H_1: u_2² − u_3² = 2k·u_0²          point (u_2,u_3,u_0) = (2k+1, 2k−1, 2)      L_1 = (2k+1)u_2 − (2k−1)u_3 − 4k·u_0
    H_3: u_1² − k·u_2² = −b²·u_0²       point (u_1,u_2,u_0) = (rb, b, s)           L_3 = r·u_1 − k·u_2 + bs·u_0
    D_v: u_1² = x,  k·u_2² = x + b²,  k·u_3² = x − a²   (u_0 = 1).

(`H_3` holds because `r² + s² = k`.) Bad places: `∞, 2, p, k` and the primes `q | b`.

- **`∞`**: `p > 0`, factor 1.
- **`k`**: `(p/k) = (k/p) = 1`, so `p` is a square in `ℚ_k`: factor 1.
- **`p`**: `k` is a square in `ℚ_p`, so `D_v` has the point at infinity `(u_0,u_1,u_2,u_3) = (0, √k, 1, 1)`;
  there `L_1 = 2` (`(2/p) = 1`) and `L_3 = r√k − k`, a unit (`(r√k − k)(−r√k − k) = ks²`). So
  `t_p = ((r√k − k)/p)`. With `ζ = z/√k` as in §3, `r√k − k = k(ζ + ζ⁻¹ − 2)/2 = k(ξ − ξ⁻¹)²/2` for `ξ² = ζ`, a
  primitive 32nd root of unity in an extension of `𝔽_p`. So `t_p = +1` iff `ξ − ξ⁻¹ ∈ 𝔽_p` iff
  `ξ^p − ξ^{−p} = ξ − ξ⁻¹` iff `ξ^p ∈ {ξ, −ξ⁻¹ = ξ¹⁵}`: **`t_p = +1` iff `p ≡ 1, 15 (mod 32)`** (and `−1` for
  `p ≡ 17, 31`; recall `p ≡ ±1 (mod 16)`). Proved.
- **`q | b`** (`q ≡ 7 mod 8`; `p` is a unit): the factor is `(p/q)^{v_q(L_1) + v_q(L_3)}`. If `(k/q) = 1` use the
  point at infinity as at `p`: both forms are units (`r² − k = −s²`, `q ∤ s`), factor 1. If `(k/q) = −1`: `v` is
  `(1, −1, −1)` at `q`; take `x = q^{2β}c²` with `β = v_q(b)`, `b₀ = b/q^β`, `c² + b₀²` a non-residue and
  `c ≢ rb₀/s` (at least `(q+1)/2 − 1 ≥ 3` such `c`). Then `u_1 = q^β c`, `u_2 = q^β u_2'`,
  `u_2'² = (c² + b₀²)/k`, `u_3` a unit with `u_3² ≡ −a²/k`. `L_3 = q^β(rc − k u_2' + b₀ s)` and
  `(rc + b₀s)² − k(c² + b₀²) = −(rb₀ − sc)² ≢ 0`, so `v_q(L_3) = β`. `L_1 ≡ −(2k−1)u_3 − 4k`, a unit unless
  `q | 2k + 1`, and then the sign of `u_3` can be chosen so that it is. So
  **`t_q = −1` iff `v_q(b)` is odd, `(k/q) = −1` and `(p/q) = −1`.** Proved.
- **`2`**: if `a > 0`, `p ≡ 1 (mod 8)` is a 2-adic square: factor 1. If `a < 0`, `p ≡ 7 (mod 8)` and
  `(·, p)_2 = (·, −1)_2`, which is `+1` iff the odd part is `≡ 1 (mod 4)`.
  *`4 | s`* (`k ≡ 1 mod 8`): point at infinity, `L_1 = 2`, and with `√k ≡ r (mod 8)`:
  `L_3 = √k(r − √k) = −(s²/2)(1 + 4(…))`, odd part `≡ −1 (mod 4)`: **factor `−1`** (proved by hand).
  *`s ≡ 2 (mod 4)`* (`k ≡ 5 mod 8`, class `(1,5,5)`): the point `x = 1/4` of §2, `(u_0,u_1,u_2,u_3) = (2, 1, U_2, U_3)`,
  `U_2² = (1 + 4b²)/k`, `U_3² = (1 − 4a²)/k`: **factor `+1`**, proved by enumeration: all 4,096 classes of `(r, s)`
  modulo `2⁸` with `a ≡ 1 (mod 16)`, in 2-adic arithmetic with tracked precision, each decided (`XF_pairing.txt`,
  part A; it relies on PARI's precision model for `t_PADIC`).

**Theorem XF-3.** Under Hypothesis P with `a ≡ 1 (mod 16)`:

    ⟨(1,k,k), (p,1,p)⟩ = t_2 · t_p · ∏_{q | b} t_q,
    t_2 = −1 iff (4 | s and a < 0);   t_p = +1 iff p ≡ 1, 15 (mod 32);
    t_q = −1 iff v_q(b) odd, (k/q) = −1, (p/q) = −1.

**Theorem XF-4 (the law; to be compared with X8's Theorem P).** Under Hypothesis P:

1. `a ≡ 9 (mod 16)` (i.e. `p ≡ ±7 mod 16`): `Sel² = E[2]`, **rank 0**, `Ш[2] = 0`.
2. `a ≡ 1 (mod 16)` (`p ≡ ±1 mod 16`): `dim Sel² = 4`, and rank 0 iff-by-this-method the product of XF-3 is `−1`.
   When `|b| = q` is prime (a prime triple `p, q, k`; then `(k/q) = +1` iff `4 | s` iff `k ≡ 1 mod 8`, by XF-2):
   - `k ≡ 1 (mod 8)`: **rank 0 iff `a ≡ 17 (mod 32)`**, i.e. `p ≡ 15` or `17 (mod 32)`;
   - `k ≡ 5 (mod 8)`: the pairing is `t_p·(p/q)`: **rank 0 iff (`p ≡ 1, 15 (mod 32)` and `(p/q) = −1`) or
     (`p ≡ 17, 31 (mod 32)` and `(p/q) = +1`)**. By XF-2, `(p/q) = (−1/r)·sgn(a)^{[s<0]}`:
     it depends on `r` modulo 4 and on signs, **not** on
     `p, q, k` modulo a power of 2 (the class `(p, q, k) ≡ (15, 7, 5) (mod 16)` contained both values, 8 and 13
     curves, in an exploratory table that was not kept). In the variables `(r, s)` the whole law is a function of `(r, s)` modulo 16 and
     of the signs of `a` and `s` (96 of 96 classes uniform in an exploratory run with prime `|b|`, not kept; the kept test is the closed form itself, below).
   If the product is `+1` this method gives no conclusion (`rank ≤ 2`; PARI found two independent points on 9 of
   410 such curves with `r, |s| < 300`).
3. If `|b|` is a prime `≡ 1 (mod 8)`: `|A| = |B₁| = |K| = 1`, `corank M` is odd, no 2-descent gives rank 0
   (root number `−1`). So for a prime triple the usable curve of the pair `E(a,b)`, `E(b,a)` is the one whose `β`
   is `≡ 7 (mod 8)`; if `|a| ≡ |b| ≡ 1 (mod 8)` neither is.

**Tests** (`XF_pairing.txt`). All 1,630 normalised `(r, s)` with `r, |s| < 300` under Hypothesis P (`b` with 0, 1,
2, 3 distinct primes: 2, 715, 780, 133 cases; 699 prime triples): case 1, 793 curves, PARI gives `(R, s) = (0, 0)`
on all; case 2, 837 curves, PARI gives `R + s = 2` and (`s = 2` iff the product is `−1`) on all: 427 with rank 0,
410 without conclusion. The repository's engine `explore3/cassels.py` (Cassels' formula with points found by
`qfsolve`, so its local factors are not mine; only the product is comparable) agrees on 250 of 250. The prime-triple
form of the law: 0 failures. The signs were not fitted: each factor above was derived before the comparison, with
two exceptions that I state: the constancy of the factor at 2 for `s ≡ 2 (mod 4)` was first seen numerically and
then proved by the enumeration; and the first version of the comparison script contained no adjustable sign.

## 5. XF-5: the class step that `E_b` needs (proved), and the prime 7

Step (A) asks that the first descent leave only the two degenerate tuples. **`E_b` needs less.** By
`SECOND_DESCENT_CHAIN.md` steps 3–4 (Lean `quartic_b`; `indep_fourclass.py`) the class of `Q_b(s0)` in `K*/K*²`
is `2S·d0·d8 = 2k²·d0·d8`; so the point of a solution lies on `Y² = Q_b(s)` (class `d = 1`) as soon as
**`d0·d8 = 2` modulo squares**, whatever `dL, dU` are.

**Theorem XF-5 (weak class step).** Let `m:n` be of square type and suppose no prime `≡ ±1 (mod 8)` divides `mn`
(`= 2rs(r² − s²)` up to sign). Then every five-form solution `(u, v)` has `{d0, d8} = {1, 2}`, hence `Q_b(s0)` is a
square in `ℚ(i)`.

*Proof.* (1) An odd prime `q` dividing the class `d_j` of one form divides both coordinates of that form, and then
a form that is a square is twice a non-zero square modulo `q`, so `q ≡ ±1 (mod 8)`: this is the proof of Theorem E
of `LAST_PAIR.md` §17, which treats each of the four forms separately (Lean `mod_eight_of_dv`). The odd primes of
`d0, d8` divide `mn`. So under the hypothesis `d0, d8 ∈ {1, 2}`. (2) At 2: exactly one of `m, n` is divisible by 4
(`2rs` with `rs` even). Say `4 | m`, `n` odd. By the proof of LL-2 (`local_law_2_5/LOCAL_LAW.md` §3, with LL-A2):
`u, v` are odd, `γ0 = mv + i·nu` has even real part divisible by 4 and odd imaginary part, so its class in
`ℚ₂(i)*/squares` is `2·[…]`: `d0` is even; `γ8 = nv − i·mu` has odd real part: `d8` is odd. So `(d0, d8) = (2, 1)`;
for `4 | n`, `(1, 2)`. ∎ Depends on: Theorem E (per form), LL-A2, the class formula of the chain.

**Test** (`XF_class_step.txt`, the repository's `tuple_descent.descend`, all 404 square-type ratios with `r < 45`,
`m ≤ 2952`): the hypothesis S1 holds for 73 ratios; `d0·d8 = 2` for every surviving tuple at **all 404**; only the
two degenerate tuples survive at 403 (the exception is (2664,73), `r, s = 37, 36`, where 4 tuples survive the good
primes up to 600, all with `(d0, d8) = (2, 1)`); no surviving tuple violates Theorem E per form.

**The exact law (goal (c)): what is and is not established.**
- *Per form and per prime class (proved, from the sources named):* `p = 2`: LL-T, the rows `4 | m` and `4 | n`
  only: `(d0, d8) ~ (2,1)` resp. `(1,2)` and `(dL, dU) ~ (1,1)` or `(2,2)`. `p ≡ ±3 (mod 8)`: `p` divides no class
  (Theorem E). `p = 7` (LL-T): if `7 | mn` the allowed labels are `(1,1,1,1), (7,1,1,1), (1,7,1,1)`; if
  `7 | m² − n²`: `(1,1,1,1), (1,1,7,1), (1,1,1,7)`. So **at 7 itself a class `d0` or `d8` divisible by 7 is locally
  possible exactly when `7 | mn`**, and on the square type 7 always divides `mn(m² − n²)`: when `7 | ab` the weak
  step loses nothing at 7; when `7 | mn` (201 of the 404 ratios) the local test at 7 does not exclude `7 | d0·d8`,
  and what excludes it in the computation is the other primes (in 201 of 201 no surviving tuple has `7 | d0·d8`).
- *A closed criterion for "only the degenerate tuples survive": not obtained.* The components `(dL, dU)` are
  supported on the primes of `ab`, all `≡ ±1 (mod 8)`; nothing in E/LL/LG-C forces them, and the one exception
  above shows that the bad primes and the good primes to 600 do not always suffice. The closed forms LG-C concern
  the two tuples of (4,3) and were not extended here to a general tuple. For `(d0, d8)` beyond S1 the law is a
  Selmer-type condition on the pair curve `E_08` (Theorems E/G of `pairing_conjecture/`), which I did not rework.
  **Not done.**

## 6. XF-6: an explicit family (closed given step (C); infinite only conditionally)

**Theorem XF-6.** Let `(r, s)` be normalised with (R) `M(a, b)` of XF-1 invertible, or Hypothesis P with
`a ≡ 9 (mod 16)`, or Hypothesis P with `a ≡ 1 (mod 16)` and the product of XF-3 equal to `−1`; and (S1) no prime
`≡ ±1 (mod 8)` divides `rs(r² − s²)`. Then `E(a, b)(ℚ)` has rank 0 and every five-form solution of the ratio
`m = (|a|+|b|)/2`, `n = ||b|−|a||/2` gives a `ℚ(i)`-point of `Y² = Q_b(s)`; so, **given step (C)** (rank 0 of `E_b`
or its twist forces `t ∈ {0, ±1, ∞}`; uniform according to the summary of X8, done ratio by ratio in
`SECOND_DESCENT.md`; **not re-derived here**), the ratio and its twice-square partner are closed.
(S1 forces `7 | ab`.)

Counts for `m ≤ 30000` (`XF_family.txt`; the criteria only are evaluated, no curve is computed): 5,356 square-type
ratios; rank 0 for one of the two curves by XF-1 (trivial kernel) at 2,030, by XF-1 or XF-4 at 2,153 (XF-4 alone:
435, of which 289 with minimal Selmer group and 146 only through the pairing; 173 with a prime triple); S1 at 465;
**rank 0 and S1: 194** (33 under Hypothesis P, 3 with a prime triple). Largest: (29829, 3460).
The summary of X8 reports 1,162 (1,695) closed ratios in the same range with a stronger class step (Theorems E/G);
my 194 use only the hypothesis S1, which is proved for every ratio but is restrictive. Replacing S1 by the
computed first descent would give the 2,153, as far as the descent has been run (404 ratios here).

**Infinitude.** Under the hypothesis "there are infinitely many normalised `(r, s)` with `|a|` and `k` prime,
`a ≡ 9 (mod 16)`, every prime of `b` `≡ 7 (mod 8)` and S1" the family is infinite. This asks for **two** prime
values (of `r² − 2rs − s²` and `r² + s²`) plus sieve conditions of dimension `1/2` (on `b`) and `2` (on the four
linear forms `r, s, r ± s`); a Bateman–Horn count would be `≍ N²/(log N)^{9/2}` pairs with `r, |s| ≤ N`
(heuristic, not proved). It is non-empty (33 ratios above). It is not unconditional.

## 7. Goal (a): the five ideas, one by one (obstacles)

- **(i) Only one form prime.** *Fails; proved part:* by XF-1 the primes that do not enter are exactly `B₇`; all
  primes of `α` and of `k` enter, and `K ≠ ∅`. By Corollary (2), `Sel² = E[2]` needs `||A| − |K|| ≤ |B₁|`, and by
  (1) `|A| + |B₁| + |K|` even: the factorisation type of two of the forms (and `B₁` of the third) must be known.
  `α = ±1` is the Pell family (iv). `α` or `β` a square or of "controlled shape" does not remove its primes
  (a square `α = x²` has `A = primes of x`). The relations forced by `a² + b² = 2k²` are worked out in XF-2 and §4:
  they fix the Jacobi symbols and the pairing by congruences, but only once `ω(a)`, `ω(k)` are known.
  Dirichlet/Hecke give `k = r² + s²` prime with `r + is` in a residue class and a sector; then `a = Re((1+i)z²)`
  must also be prime: two binary quadratic forms at once. I know no theorem for that (Iwaniec's theorem is for one
  quadratic polynomial in two variables; Fouvry–Iwaniec and Friedlander–Iwaniec put a condition on a coordinate
  of `z`, not on a second quadratic form; Green–Tao–Ziegler is for linear forms). **Obstacle (stated from memory
  of these theorems, none opened in this session).**
- **(ii) Composite `a, b, k`, congruence-only criterion.** *The positive half exists and is XF-1*: `M` invertible
  for any number of prime factors (2,030 ratios to 30000). *A congruence-only version cannot be proved by sieve
  methods:* rank 0 forces `w = +1`, i.e. `ω(a) + ω₁(b) + ω(k)` even (Corollary 4), a Liouville-type condition on
  the sextic form `abk`. On a set cut out by congruences and sieve weights the two parities are indistinguishable
  (Selberg's parity problem; Bombieri's asymptotic sieve), so any proof must exhibit prime factorisations, which
  brings back (i). In the data both parities occur in every class of `(r, s)` modulo 16 that I looked at
  (`corank M` takes even and odd values; not printed per class: **not a theorem**).
- **(iii) A 2-isogeny descent.** Not computed. The full 2-descent already shows which primes are free (`B₇`), and
  the parity argument of (ii) applies to any descent: a bound 0 from any isogeny descent proves `w = +1`.
  **Not done:** the three 2-isogeny Selmer groups in closed form.
- **(iv) Thin families.** `m − n = 1`: `a = 1`, `A = ∅`, `(b, k)` runs through `b² − 2k² = −1`
  (`(7,5), (41,29), (239,169), (1393,985), …`). `E(b, 1)`: `A = primes(b)`, `B₁ = ∅`: rank 0 by XF-1 if `b = q`,
  `k = ℓ` are prime and `q ≡ ±7 (mod 16)` ((4,3): `(5/7) = −1`; (21,20): `(29/41) = −1`). `E(1, b)`: `B₁ = {q}`,
  `K = {ℓ}` if `q ≡ 1 (mod 8)`. Both need `b_j` and `k_j` (NSW and Pell numbers) prime or of known factorisation
  for infinitely many `j`: unknown. Thin families make the parity problem worse, not better. **Obstacle.**
- **(v) Another source of rank 0.** The `j`-invariant of `E(a, b)` is not constant, so the family is not a family
  of quadratic twists (where Wang–Zhang, arXiv:2303.05058, 1703.05909, work, with a base curve of minimal Selmer
  group); `L(E,1) ≠ 0` can be certified curve by curve only. I know no unconditional non-vanishing theorem for a
  non-isotrivial one-parameter family. **Obstacle (no theorem found; not a proof that none exists).**

**XF-7 (summary of the obstacle).** Any proof that `E(a, b)` has a finite `2^∞`-Selmer group for all `(r, s)` in an
infinite set `Σ` (every proof by 2-descent, by the Cassels–Tate pairing or by `L(E, 1) ≠ 0` gives this; rank 0 alone
gives it only if `Ш(E)[2^∞]` is finite) proves `(−1)^{|A| + |B₁| + |K|} = +1` on `Σ` (XF-1 Corollary 4, given the
2-parity theorem; Corollary 4 agrees with PARI's root number on 1,442 curves, review z51). So no family cut out by
congruences and sieve conditions can be certified member by member without controlling that parity. Status: the
implication is proved given the quoted parity theorem. That no current technique produces such a `Σ` is an assessment,
not a theorem: statistical methods (Heath-Brown; Swinnerton-Dyer; Kane, for quadratic-twist families with full
2-torsion; named from memory) prove that a positive proportion of a family has rank 0 without sieve control of the
parity; nothing of the kind is known for this non-isotrivial family, and it was not tried.

## 8. Comparison with the summary of X8

- "Theorem B: `Sel²` is the kernel of a Legendre matrix": agrees in kind with XF-1. XF-1 adds, or makes explicit,
  that primes `≡ 7 (mod 8)` of `β` are absent and that the conditions at 2 and ∞ are empty. I cannot compare the
  matrices.
- "Theorem P: a mod-16 law when `a, b, k` are prime": XF-4 is my version. At the 2-Selmer level it is modulo 16
  (`p ≡ ±7`). At the next level it is modulo 32 in `p` when `k ≡ 1 (mod 8)` and involves `(p/q)` when
  `k ≡ 5 (mod 8)`; in `(r, s)` it is modulo 16 with signs. Theorem P is stated in X8's `(r, s)` modulo 16, and it is
  the same law: review z51 compared the two on all 1,189 prime-triple curves with `r < 700` in the pairing case (605
  with `k ≡ 5 (mod 8)`), with PARI and, on 497, with the exact pairing: no difference. XF-4 also covers composite `b`.
- "Bottleneck: step (A)": XF-5 says that `E_b` needs only `d0·d8 = 2`, which is proved under S1; the full step
  (A) was not obtained in closed form.
- "Infinite only under Hypothesis H (three primes)": XF-6 needs two primes and sieve conditions; still conditional.

## 9. Prior art searched (29 November 2026); no novelty claimed

Searches (web search tool; arXiv abstract pages opened through a summarising fetch tool): "Wang Zhang 2303.05058
2-Selmer `y² = x(x−a²)(x+b²)` Monsky matrix"; "three squares in arithmetic progression Frey curve Selmer Cassels
pairing rank zero"; "magic square of squares Selmer `x(x−a²)(x+b²)` rank zero family Cassels–Tate mod 32".
Opened: arXiv:2303.05058 (Z. Wang, S. Zhang: quadratic twists of `y² = x(x − a²)(x + b²)` with `2(a² + b²)` a
square, **assuming the 2-Selmer group of the base curve has rank two**; characterises twists of rank 0 with
`Ш[2^∞] ≅ (ℤ/2)²`) and arXiv:1703.05909 (Z. Wang: the same curve, twists with non-trivial Ш). These are exactly
the curves `E(α, β)`; their subject is the twists of one base curve, mine the base curves along the conic. The
complete 2-descent, Monsky/Rédei matrices and Cassels' formula are standard; XF-1 to XF-4 are routine
specialisations and I do not claim they are new. Seen in result lists, not opened: arXiv:2604.26183 (Monsky matrix
and 2-Selmer rank), 2303.05059, 2609.03238, 2609.09351, K. Conrad's notes on three squares in arithmetic
progression. **Not searched** (time): Zenodo, GitHub (uwe-schwarz, Igkerdouki, Kantharr, Kepler71,
Samieinejad–Wolinski), MathPages, multimagie.com for this specific family.

## 10. Not done

A reading by a person. Cassels 1998, FSS 2010, Monsky, Dokchitser–Dokchitser, and the sieve papers named in §7 were
not opened. T4 at the good primes 3, 5, 7, 11. The factor at 2 for `s ≡ 2 (mod 4)` by hand. Step (C) in general.
The full step (A) in closed form; the law for `(d0, d8)` when a prime `≡ ±1 (mod 8)` divides `mn`; LG-C for general
tuples. Hypothesis P with `k` or `|a|` a prime power. The 2-isogeny Selmer groups. Ratios beyond the stated
bounds. Nothing in Lean.

## 11. Follow-up (same day): XF-8, the class law without S1

Written by an AI model, not read by a person. Added after the coordinator's follow-up; sections 0–10 are unchanged
(their count "194" is superseded by the count of this section). Scripts: `XF_class_law.py`, `XF_class_step2.py`.

**Setting.** A five-form solution `(u, v)` (coprime integers) of a square-type ratio. `γ0 = mv + i·nu = d0·z²`,
`γ8 = nv − i·mu = d8·z²`, centre `γ4′ = (1 + i)(u + iv) = d4·z²` (its norm is `2(u² + v²) = F4/k²`, a square), with
squarefree positive integers `d0, d8, d4`. By XF-5's proof (Theorem E per form, and the law at 2):
`{d0, d8} = {2^e·D0, 2^{1−e}·D8}` with `D0, D8` products of primes of **`P₁` = the primes `≡ ±1 (mod 8)` of `mn`**.
`d4 ∈ {1, 2}` (an odd prime of `d4` would divide both `u − v` and `u + v`). `E_b` needs `D0·D8 = 1`.
For `p ≡ 1 (mod 4)`: `ι ∈ ℤ_p`, `ι² = −1`, `γ^±` the images under `i ↦ ±ι`, `χ_p` the Legendre symbol; if `d·γ` is a
square in `ℚ(i)` and `γ^±` is a unit at `p`, then `χ_p(d) = χ_p(γ^±)`.

**Local laws (all proved by hand; no valuation hypothesis).**

- **L1** (`ℓ | mn` odd): not both `ℓ | d0` and `ℓ | d8`. *Proof.* `ℓ | d0` gives `ℓ | mv, nu`; `ℓ | d8` gives
  `ℓ | nv, mu`; both give `ℓ | m` and `ℓ | n`. ∎ So `D0, D8` are coprime and `D0·D8 = 1` iff `D0 = D8 = 1`.
- **L2k** (`p | k`): `χ_p(d0·d8) = χ_p(2)`. *Proof.* Take `ι ≡ m/n`. Then `γ0^± ≡ ιn(v ± u)·(±1)` and
  `γ8^± ≡ n(v ± u)·(±1)`; `p` does not divide both `u + v` and `u − v`; for the unit one,
  `χ_p(d0) = χ_p(ι)χ_p(n(u ± v))`, `χ_p(d8) = χ_p(n(u ± v))`, and `χ_p(ι) = χ_p(2)`. ∎ (This is Theorem G of
  `LAST_PAIR.md` §17 for the pair `(d0, d8)`, with the centre not needed.)
- **L2a** (`p | m² − n²`, `p ≡ 1 mod 8`): `χ_p(d0·d8) = 1`. *Proof.* If `m ≡ n`: `γ0^± ≡ n(v ± ιu)` and
  `γ8^∓ ≡ n(v ± ιu)`; one of `v ± ιu` is a unit. If `m ≡ −n`: `γ8^∓ ≡ −γ0^±`, and `χ_p(−1) = 1`. ∎
  (Primes `≡ 7 (mod 8)` of `m² − n²` are inert in `ℚ(i)`: every unit is a square there, no condition.)
- **L3** (`ℓ | mn`, `ℓ ≡ 1 mod 8`; uses the centre): put `ε_ℓ = χ_ℓ(1 + ι)` (well defined: `(1+ι)(1−ι) = 2`), and
  `c = n` if `ℓ | m`, `c = m` if `ℓ | n`. If `ℓ | d0` then `χ_ℓ(d8·d4) = ε_ℓ·χ_ℓ(c)`; if `ℓ | d8` then
  `χ_ℓ(d0·d4) = ε_ℓ·χ_ℓ(c)`. *Proof.* `ℓ | d0`, `ℓ | m`: then `ℓ | u`, `ℓ ∤ nv`; `γ8^± ≡ nv`, `γ4′^+ ≡ (1 + ι)ιv`,
  `χ_ℓ(ι) = 1`: `χ(d8) = χ(nv)`, `χ(d4) = ε_ℓχ(v)`. `ℓ | d0`, `ℓ | n`: `ℓ | v`; `γ8^± ≡ ∓ιmu`, `γ4′^+ ≡ (1 + ι)u`.
  `ℓ | d8`, `ℓ | n`: `ℓ | u`; `γ0^± ≡ mv`, `γ4′^+ ≡ (1+ι)ιv`. `ℓ | d8`, `ℓ | m`: `ℓ | v`; `γ0^± ≡ ±ιnu`,
  `γ4′^+ ≡ (1 + ι)u`. ∎ On the square type `χ_ℓ(c) = +1` (`ℓ | r ∓ s`: `n = 2rs ≡ ±2s²`; `ℓ | r`: `m ≡ −s²`;
  `ℓ | s`: `m ≡ r²`), and `χ_ℓ(d4) = χ_ℓ(2) = 1`. So: **`ℓ | D0` forces `χ_ℓ(D8) = ε_ℓ`, `ℓ | D8` forces
  `χ_ℓ(D0) = ε_ℓ`.** (`ε_ℓ = +1` iff `1 + i` is a square modulo a prime above `ℓ`.)

**Criterion S3(m, n).** No pair `(D0, D8) ≠ (1, 1)` of coprime products of primes of `P₁` satisfies:
`(D0·D8 / p) = 1` for every `p | k` and every `p ≡ 1 (mod 8)` dividing `m² − n²`; and for every `ℓ ≡ 1 (mod 8)`
dividing `D0` (resp. `D8`): `(D8/ℓ) = ε_ℓ` (resp. `(D0/ℓ) = ε_ℓ`). A finite decision (`3^{|P₁|}` cases). S1 is the
case `P₁ = ∅`.

**Theorem XF-8 (proved; depends on Theorem E per form, LL-A2/LL-2, the class formula of the chain, and L1–L3
above).** If S3(m, n) holds, every five-form solution of the square-type ratio `m:n` has `d0·d8 = 2`, so `Q_b(s0)`
is a square in `ℚ(i)` and the solution gives a `ℚ(i)`-point of `Y² = Q_b(s)`. Hence, with XF-1/XF-4 (rank 0 of
`E_b` or its twist) **and with step (C) = X8's R3** (`x8_exceptional_rank/X8_REPORT.md`: rank 0 of `E(a, b)` or `E(b,
a)` forces `t ∈ {0, ±1, ∞}` at every `ℚ(i)`-point of `Y² = Q_b(s)`, uniformly in `(r, s)`; review z45: holds), the
ratio and its partner are closed (review z51).
What is a finite decision: S3 for each ratio, and the kernel of `M` (XF-1). What is proved by hand: L1–L3.
What is tested: below.

**Counts** (`XF_class_law.txt`, part C; criteria only). Of the 5,356 square-type ratios with `m ≤ 30000`: S1 at
465, **S3 at 3,436**. Of the 2,153 with rank 0 by XF-1 or XF-4: S1 at 194, **S3 at 1,331**: closed by XF-8 with X8's
R3; they contain all 1,162 ratios of X8's Theorem U ((A) implies S3 at all 5,356 ratios); 79 are not in U′; U′ ∪ XF-8
has 1,774 ratios, 1,838 with the pairing laws on both class sides (review z51).

**Where the wrong tuples die (task 1; `XF_class_law.txt`, parts A, B; 255 ratios with `r < 36`, `m ≤ 2380`; the
repository's `Local(...).allowed()` on five forms, candidates restricted by Theorem E, stages cumulative).**
Of the 207 ratios without S1, the first stage after which no tuple with `d0·d8 ≠ 2` is left: the primes `≡ ±3 (8)`
of `mn`: 67; the primes `≡ ±1 (8)` of `mn`: 11; the primes of `m² − n²`: 70; the primes of `k`: 31;
**only the good primes (all ≤ 150): 28**. Never at 2 alone. So the answer to "do they always die at bad primes"
is **no**: 28 counter-examples, the smallest (224,207), (288,175), (308,75), (340,189), (440,279) (full list in
the output). The bad primes suffice at 227 of 255 (48 with S1 and 179 without); S3 holds at 201 of these 227 and
at no other ratio (S3 ⟹ clean after the primes of `k`: 201 of 201). The 26 ratios where the bad primes suffice but
S3 fails use what S3 does not contain: the classes `dL, dU` at the bad primes (for instance at `p ≡ 5 (mod 8)`
dividing `mn`, where `χ_p(dL) = χ_p(dU) = χ_p(c·d4)`), i.e. the joint tuple. **Not derived:** the law with
`dL, dU` included, and any law for the 28 that need good primes (for those no bad-prime law can exist with the
repository's exact local test; a theorem there would have to go through the finite table of good primes or
through another method).
Independent check of the laws: every label tuple of the allowed sets at every bad prime satisfies them
(L1: 4,079 label tuples, L2k: 2,366, L2a: 4,076, L3: 632; 0 violations). This compares my hand-derived laws
with the repository's local test; it is not an independent implementation of the local test (**not done**: the
Hensel-lifted search of my own that the follow-up asked for).

**Step (C), what it is and whether I checked it.** `SECOND_DESCENT.md` §3: a solution gives `P ∈ E_b(ℚ(i))` with
`x(P)` a function of `s0 = −i·t0`; conjugation `σ` sends `s0` to `−s0`, so `x(σP) = g(x(P))` with
`g(x) = −Ax/(2rx + A)`. If `E_b(ℚ)` has rank 0 then `P + σP` is torsion, if the twist has rank 0 then `P − σP` is;
in both cases `x(P ± T) = g(x(P))` for some `T ∈ E_b(ℚ(i))_tors`, a polynomial equation for `x(P)` for each `T`
(provided it is not identically zero), whose roots give finitely many `t0`, to be tested in the five forms. The
repository does this ratio by ratio (`second_exact.py`: torsion over `ℚ(i)`, roots, special points). A uniform
version needs `E_b(ℚ(i))_tors` for every square-type ratio, the non-vanishing of the equation for each `T`, and
that the roots give only `t ∈ {0, ±1, ∞}`. **I did not derive or check any of this**; I read the section and
rely on the conductor's summary ("step C is uniform"). Every "closed" count here is conditional on it. Review z51:
X8's R3 is this uniform version and applies to XF-8 unchanged (same curve, same two summands).

**Task 4: the test extended, and the exception** (`XF_class_step2.txt`; the repository's four-class descent, bad
primes and good primes to 150, then to 600). The 260 square-type ratios with `45 ≤ r < 58` (`m` from 1755 to 6384):
`d0·d8 = 2` at every surviving tuple at 260 of 260; only the two degenerate tuples at 259 (exception (5936,327),
4 tuples). With `XF_class_step.txt`: **664 of 664 ratios with `r < 58` have `d0·d8 = 2` at every surviving tuple**;
662 of 664 keep only the degenerate tuples. (2664,73) (`a = 2591`, `b = 7·17·23`, `k = 5·13·41`): the four tuples
are the degenerate `(2,1,2591,2737)`, `(2,1,5474,5182)` and `(2,1,17,417151)`, `(2,1,834302,34)`; the extra two
differ from the degenerate ones only in `(dL, dU)` (by `(322, 322)`, `322 = 2·7·23`, resp. `(17·2591, 17·2591)`)
and have `(d0, d8) = (2, 1)`. **They do not affect `E_b`'s step.** Not done: `r ≥ 58`; good primes above 600 for
the two exceptions.

**Not done in this follow-up.** An independent local test of my own; the law including `dL, dU`; a law for the 28
ratios (of 255) that need good primes; step (C); a reading by a person.
