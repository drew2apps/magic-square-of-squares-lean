# The 2-Selmer group of E_08: local images at every place and the matrix rule

**Written by an AI model (Claude), not read by a person; proposed tier C.** Reviewed by review r2 (a separate AI
agent, `tier-promotions/reviews/r2/REVIEW.md`): "holds, with gaps G1.1–G1.3 (all wording; no mathematical change)";
those gaps are addressed in this revision (5 December 2026; see `../FIXES.md`).
4 December 2026. Writer: session "w2". Python 3.13 standard library only; every decision exact.

This is a second, independent write-up of `experiments/selmer_e08/e08_selmer/NOTE_4DEC_PART2.md` §3 and
`E08_SELMER_NOTE.md` §2–3, with a second exact implementation written from this text (not from `selm.py`).

## 0. Setting and notation

Throughout, `m, n` are integers with `gcd(m, n) = 1`, `m − n` odd and `mn ≠ 0`. Put

    a = m² − n²,  b = m² + n²,  c = 2mn,  A = a²,  B = b²,   so  B − A = c²  (identity S0).

Then `a, b` are odd, `a ≠ 0`, `b > 0`, `0 < A < B`, and the four integers `mn, a, b` and `2` are pairwise
coprime away from 2 (an odd prime dividing two of `m, n, m − n, m + n, m² + n²` divides `m` and `n`). In
particular every odd prime dividing `abc` divides **exactly one** of `mn`, `a`, `b`. Every odd prime `q | b` satisfies
`q ≡ 1 (mod 4)` (`−1 ≡ (m/n)² mod q`). `γ := v₂(c) = 1 + v₂(mn) ≥ 2`.

    L = L(m, n) :  y² = f(x) = x (x − A)(x − B).

`E_08` is the Jacobian of `y² = F₀(t)F₈(t)`, `F₀ = m² + n²t²`, `F₈ = n² + m²t²` (the repository's definition,
`E08_SELMER_NOTE.md` §1, `parity_barrier/models.gp`). **E_08 ≅ L over ℚ**: the quartic `F₀F₈` has invariants
`I, J` and the curve `y² = x³ − 27Ix − 27J` has `c₄ = 3⁴c₄(L)`, `c₆ = 3⁶c₆(L)` as polynomials in `m, n`
(`identities.py`, S1b, S1c), so it is isomorphic to `L` (scale `u = 3`). This uses (T5) below. Everything below is
about `L`; the 2-Selmer group is an invariant of the ℚ-isomorphism class.

**Descent map.** For a field `K ⊇ ℚ` and `P = (x, y) ∈ L(K)`:
`δ_K(P) = (x, x − A) ∈ (K*/K*²)²` if `x ≠ 0, A`; `δ(0,0) = (AB, −A)`; `δ(A,0) = (A, A(A − B))`; `δ(O) = (1, 1)`.
We write `d₁ = x`, `d₂ = x − A` (mod squares). Since `f(x) = y²`, the third factor `x − B ≡ d₁d₂`.

**Images of the 2-torsion.** `δ(0,0) = ((ab)², −a²) ≡ (1, −1)`; `δ(A,0) = (a², −a²c²) ≡ (1, −1)`;
`δ(B,0) = (b², c²) ≡ (1, 1)` (as `(B,0) = (0,0) + (A,0)`). (♠)

## 1. Standard inputs (tier E)

These are quoted, not proved here. I state them from memory of the standard texts; **they were not re-read in this
session**.

- **(T1)** For `y² = (x − e₁)(x − e₂)(x − e₃)` over a field `K` of characteristic ≠ 2 with `eᵢ ∈ K` distinct, the
  map `δ_K` (with the conventions above) is an injective group homomorphism `E(K)/2E(K) → (K*/K*²)²`.
  [Silverman, *The Arithmetic of Elliptic Curves*, Prop. X.1.4.]
- **(T2)** `Sel₂(E/ℚ) = {d ∈ (ℚ*/ℚ*²)² : res_v(d) ∈ δ_{ℚ_v}(E(ℚ_v)) for every place v}`, and
  `dim_{F₂} Sel₂ = rank E(ℚ) + dim E(ℚ)[2] + dim Ш(E/ℚ)[2]`. [Silverman X.4.] With full 2-torsion,
  `dim Sel₂ = rank + 2 + dim Ш[2]`.
- **(T3)** For `E` with full 2-torsion over `ℚ_v`: `|E(ℚ_p)/2E(ℚ_p)| = 4` for odd `p`, `= 8` for `p = 2`;
  `|E(ℝ)/2E(ℝ)| = 2` when the three roots are real. [From `E(ℚ_p) ⊇` a finite-index subgroup `≅ ℤ_p`
  (formal group, Silverman VII.6.3 and IV.6.4), and `E(ℝ) ≅ S¹ × ℤ/2` when `Δ > 0`.]
- **(T4)** Hensel: a `p`-adic unit is a square in `ℚ_p` iff it is a square mod `p` (`p` odd), iff it is `≡ 1 mod 8`
  (`p = 2`). [Serre, *A Course in Arithmetic*, II.3.3.] So `ℚ_p*/ℚ_p*²` has order 4 (`p` odd, classes
  `1, u, p, pu`) or 8 (`p = 2`, classes `±1, ±5, ±2, ±10`).
- **(T5)** (only for `E_08 ≅ L`) The Jacobian of `y² = q(t)`, `q` a quartic with invariants `I, J`, is
  `y² = x³ − 27Ix − 27J`. [Cremona, "Classical invariants and 2-descent on elliptic curves", J. Symb. Comp. 2001;
  An–Kim–Marshall–Marshall–McCallum–Perlis, "Jacobians of genus one curves", J. Number Theory 2001.] Together with:
  two Weierstrass curves with `c₄′ = u⁴c₄`, `c₆′ = u⁶c₆`, `u ∈ ℚ*`, are ℚ-isomorphic [Silverman III.1].

From (T1) and (T3): **to identify `W_v := δ_{ℚ_v}(L(ℚ_v))` it suffices to show `W_v ⊆ X_v` for a set `X_v` with
exactly `|E(ℚ_v)/2E(ℚ_v)|` elements**; then `W_v = X_v`. Each lemma below does exactly that. By (♠) the 2-torsion
images must lie in `X_v`; each lemma checks this, and in the proofs it suffices to treat points with `y ≠ 0`.

## 2. The local images

**Lemma 1 (isolated root, odd p).** Let `p` be odd, `e₁, e₂, e₃ ∈ ℤ_p` distinct, and suppose `eᵢ ≢ eⱼ, e_k (mod p)`
(`{i, j, k} = {1, 2, 3}`; `eⱼ ≡ e_k` is allowed). Let `(x, y) ∈ E(ℚ_p)`, `y ≠ 0`. Then `v(x − eᵢ)` is even and:
(a) if `v(x) < 0`, `x − eᵢ ∈ ℚ_p*²`; (b) if `x ≡ eᵢ (mod p)`, `x − eᵢ ≡ (eᵢ − eⱼ)(eᵢ − e_k)` mod squares;
(c) otherwise `x` is integral, `x ≢ eᵢ`, and `x − eᵢ` is a unit.

*Proof.* (a) All three factors have valuation `v(x)`, so `v(y²) = 3v(x)` forces `v(x)` even; each factor is
`x·(1 − e_l/x)` with `1 − e_l/x ≡ 1 (mod p)`, a square by (T4); so `y² = x³·(square)` gives `x ∈ ℚ_p*²` and then
`x − eᵢ ∈ ℚ_p*²`. (b) `(x − eⱼ)(x − e_k) ≡ (eᵢ − eⱼ)(eᵢ − e_k) ≢ 0 (mod p)` is a unit in the class of that product
(T4), and `x − eᵢ = y²/((x − eⱼ)(x − e_k))`. (c) is clear. ∎

**Lemma 2 (real place).** `W_∞ = {(1, 1), (1, −1)}` (i.e. `d₁ > 0`).
*Proof.* `f(x) ≥ 0` exactly on `[0, A] ∪ [B, ∞)`, so `x ≥ 0`; `x = 0` is the torsion point with `d₁ = AB > 0`.
So `d₁ > 0`; the set has 2 elements (T3). ∎

**Lemma 3 (odd p | mn).** `W_p = {(1, d) : d ∈ ℚ_p*/ℚ_p*²}`: `d₁` is a `p`-adic square.
*Proof.* `p | c`, so `A ≡ B ≢ 0` and `0` is isolated; apply Lemma 1 to `eᵢ = 0`, i.e. to `d₁ = x`. (a) square.
(b) class of `(0 − A)(0 − B) = (ab)²`: square. (c) `x` a unit, `x ≢ 0`. If `x ≢ A`: `(x − A)(x − B) =
(x − A)²(1 − c²/(x − A))` with `c²/(x − A) ≡ 0`, a square, so `x = y²/((x−A)(x−B))` is a square. If `x ≡ A = a²`:
`x` is a unit congruent to a nonzero square, a square (T4). Torsion: `d₁ = 1` in (♠). 4 elements. ∎

**Lemma 4 (q | b).** `W_q = {(d, 1)}`: `d₂` is a `q`-adic square.
*Proof.* `B ≡ 0`, `A ≡ −c² ≢ 0`: `A` is isolated; apply Lemma 1 to `d₂ = x − A`. (a) square. (b) class of
`(A − 0)(A − B) = −a²c²`, a square as `q ≡ 1 (mod 4)`. (c) `x − A` a unit. If `x ≢ 0`: `x(x − B) =
x²(1 − B/x)`, `B/x ≡ 0`, a square, so `x − A = y²/(x(x − B))` is a square. If `x ≡ 0`: `x − A ≡ −a²`, a square.
Torsion: `d₂ = ±1`, a square. 4 elements. ∎

**Lemma 5 (odd p | a, p ≡ 1 mod 4).** `W_p = {(d, d)}`: `d₁d₂` is a square.
**Lemma 6 (odd p | a, p ≡ 3 mod 4).** `W_p = {(d, d′) : d, d′ units}` (both valuations even).
*Proof of 5 and 6.* `A ≡ 0`, `B ≢ 0` and `B − A = c²` a unit: `B` is isolated. Apply Lemma 1 to `x − B ≡ d₁d₂`.
(a) square. (b) class of `(B − 0)(B − A) = b²c²`: square. (c) `x − B` a unit; if `x ≢ 0`: `x(x − A) =
x²(1 − A/x)` is a square so `x − B` is a square; if `x ≡ 0`: `x − B ≡ −b²`, class of `−1`. So `d₁d₂ ∈ {1, −1}`
(unit classes). For `p ≡ 1 (4)`, `−1` is a square: `d₁d₂ = 1`; torsion `(1, −1)` has `d₁d₂ = −1 = 1`. 4 elements.
For `p ≡ 3 (4)` show `v(x)` even. `v(x) < 0`: Lemma 1(a) shows `x` is a square. `v(x) = 0`: fine. `v(x) > 0`: let
`α = v(A) ≥ 2`. If `0 < v(x) < α`, then `x − A = x(1 − A/x)` with `1 − A/x ≡ 1`, and `x − B ≡ −b²`, so
`y² = x²·(1 − A/x)(x − B)` is `x²` times a unit in the non-square class `−1` — impossible. If `v(x) > α`,
`x − A = −A(1 − x/A)` and `y² = x·(−A)(1 − x/A)(x − B) ≡ x·a²b²` mod squares, so `x` is a square, `v(x)` even.
If `v(x) = α`, it is even. So `v(d₁)` is even, and `v(d₂) ≡ v(d₁d₂) ≡ 0` since `d₁d₂` is a unit class. Torsion
`(1, −1)`: units. 4 elements. ∎

**Lemma 7 (p = 2).** (i) If `v₂(mn) = 1` (`γ = 2`): `W₂ = {1, 5} × {1, −1, 5, −5}` (`d₁ ≡ 1 mod 4` unit,
`d₂` of even valuation). (ii) If `4 | mn` (`γ ≥ 3`): `W₂ = {1} × (ℚ₂*/ℚ₂*²)` (`d₁` a 2-adic square).

*Proof.* `a, b` odd so `A ≡ B ≡ 1 (mod 8)`; `v(B − A) = 2γ`. Let `(x, y) ∈ L(ℚ₂)`, `y ≠ 0`.
- `v(x) < 0`: `v(y²) = 3v(x)` so `v(x) = −2k`, `k ≥ 1`. `1 − A/x` and `1 − B/x` are `≡ 5 (mod 8)` if `k = 1`
  (`A/x = 4·odd`) and `≡ 1 (mod 16)` if `k ≥ 2`; their product is `≡ 1 (mod 8)`, a square, so `x ∈ ℚ₂*²`:
  `d₁ = 1`, `d₂ = x(1 − A/x) ∈ {5, 1}`.
- `v(x) = j > 0`: `y² = x·AB·(1 − x/A)(1 − x/B)`, `AB = (ab)²`. `j` odd is impossible (odd valuation). `j = 2`:
  each factor `≡ 5 (mod 8)`, product `≡ 1`: `d₁ = 1`, `d₂ = −A(1 − x/A) ≡ −5`. `j ≥ 4`: factors `≡ 1 (mod 16)`:
  `d₁ = 1`, `d₂ = −1`.
- `v(x) = 0`: `x` odd, `x − A = 2ˢw` with `s ≥ 1`, `w` odd, and `x ≡ 1 + 2ˢw (mod 8)`: `x ≡ 3 (mod 4)` if `s = 1`,
  `x ≡ 5 (mod 8)` if `s = 2`, `x ≡ 1 (mod 8)` if `s ≥ 3`.
  * `s < 2γ`: put `h = 2γ − s ≥ 1`, `c² = 2^{2γ}u′` (`u′` an odd square). Then `x − B = 2ˢ(w − 2ʰu′)` and
    `y² = x·2^{2s}·w(w − 2ʰu′)`; so `L(ℚ₂)` has such a point iff `x·w(w − 2ʰu′) ≡ 1 (mod 8)`. Here
    `w(w − 2ʰu′) ≡ 1` (h ≥ 3), `≡ 5` (h = 2), `≡ 3 or 7` (h = 1).
    `s = 1` (h ≥ 3): needs `x ≡ 1 (mod 8)`, but `x ≡ 3 (mod 4)`: none.
    `s = 2`: if `γ = 2` (h = 2): `x·5 ≡ 25 ≡ 1`, allowed: `d₁ = x ≡ 5`, `d₂ = 4w ≡ w` (odd). If `γ ≥ 3` (h ≥ 4):
    needs `x ≡ 1`, but `x ≡ 5`: none.
    `s ≥ 3`: `x ≡ 1 (mod 8)`, so `d₁ = 1`; needs `h ≥ 3`. If `γ = 2` then `s = 3`, `h = 1`: none.
  * `s = 2γ` (≥ 4): `x ≡ 1 (mod 8)`: `d₁ = 1`; `d₂ = 2^{2γ}w` has even valuation.
  * `s > 2γ`: `x ≡ 1 (mod 8)`: `d₁ = 1`; `v(x − B) = 2γ`, so `v(y²) = s + 2γ` forces `s` even: `v(d₂)` even.

  Collecting: for `γ = 2`, `d₁ ∈ {1, 5}` and `v(d₂)` is even in every case; for `γ ≥ 3`, `d₁ = 1` in every case.
  Torsion `(1, ±1)` lies in both sets. Each set has `2·4 = 8` resp. `1·8 = 8` elements = `|E(ℚ₂)/2E(ℚ₂)|`. ∎

**Lemma 8 (good primes).** For odd `p ∤ abc`, `W_p` = the 4 unit classes.
*Proof.* The roots `0, A, B` are distinct mod `p`, so Lemma 1 applies to each; all three factors have even
valuation; `W_p ⊆` units, which has 4 elements. ∎

## 3. Theorem 1 (the matrix rule)

Let `P` = odd primes of `mn`, `Q` = primes of `b`, `S₁` = primes of `a` that are `≡ 1 (mod 4)`; primes of `a`
that are `≡ 3 (mod 4)` play no role. Put `ε = 1` if `4 | mn`, else `ε = 0`. Unknowns in `F₂`:
`β`; `γ′` (only if `ε = 1`); `x_q (q ∈ Q)`; `z_p (p ∈ P)`; `y_s (s ∈ S₁)`; `N = 1 + ε + |Q| + |P| + |S₁|` in all.
Write `[r | ℓ] ∈ F₂` for the additive Legendre symbol (`0` iff `(r/ℓ) = 1`). Equations:

- for each `p ∈ P`: `Σ_q [q|p] x_q + Σ_s [s|p] y_s = 0`;
- for each `q ∈ Q`: `ε[2|q] γ′ + Σ_p [p|q] z_p + Σ_s [s|q] y_s = 0`;
- for each `s ∈ S₁`: `Σ_q [q|s] x_q + ε[2|s] γ′ + Σ_p [p|s] z_p = 0`;
- if `ε = 1`: `Σ_{q ≡ 5 (8)} x_q + Σ_{s ≡ 5 (8)} y_s = 0`.

**Theorem 1.** `Sel₂(L/ℚ)` consists exactly of the classes
`(d₁, d₂) = (∏ q^{x_q} ∏ s^{y_s}, (−1)^β 2^{εγ′} ∏ p^{z_p} ∏ s^{y_s})` with the unknowns solving these equations.
Hence `dim_{F₂} Sel₂(E_08/ℚ) = N − rank_{F₂}(M)`, `M` the coefficient matrix. (`β` occurs in no equation.)

*Proof.* By (T2) and Lemma 8, every `d ∈ Sel₂` has even valuation at every prime outside `{2} ∪ P ∪ Q ∪ primes(a)`,
so it is represented by a pair of squarefree integers built from `−1, 2` and those primes; conversely such a pair is
automatically in `W_ℓ` at good `ℓ` (Lemma 8). The remaining local conditions are, by Lemmas 2–7:

1. *valuations* — `v_ℓ(d₁)` even for `ℓ ∈ P` (Lemma 3), for `ℓ ≡ 3 (4)` dividing `a` (Lemma 6) and for `ℓ = 2`
   (Lemma 7); `v_ℓ(d₂)` even for `ℓ ∈ Q` (Lemma 4), `ℓ ≡ 3 (4)` dividing `a` (Lemma 6) and, if `ε = 0`, `ℓ = 2`
   (Lemma 7(i)); `v_s(d₁) ≡ v_s(d₂)` for `s ∈ S₁` (Lemma 5); `d₁ > 0` (Lemma 2). For squarefree representatives this
   says exactly that `d₁, d₂` have the displayed shape (one shared exponent `y_s`).
2. *unit parts* — at `p ∈ P`: `d₁` is a unit, square iff `(d₁/p) = 1` (T4): the first equation. At `q ∈ Q`:
   `(d₂/q) = 1` with `(−1/q) = 1`: the second. At `s ∈ S₁`: `d₁d₂ = (−1)^β 2^{εγ′} ∏q^{x_q} ∏p^{z_p} ∏_{s′} s′^{2y_{s′}}`
   is a square in `ℚ_s` iff its unit part times `s^{−2y_s}` is a residue, i.e. `(−1/s)^β (2/s)^{εγ′} ∏(q/s)^{x_q}
   ∏(p/s)^{z_p} = 1` with `(−1/s) = 1`: the third. At `ℓ ≡ 3 (4)`, `ℓ | a`: no further condition (Lemma 6). At 2: for
   `ε = 0`, `d₁` is a product of primes `≡ 1 (4)` hence `≡ 1 (mod 4)`, in `{1, 5}`, and `d₂` is odd: no condition;
   for `ε = 1`, `d₁` (odd, `≡ 1 mod 4`) must be `≡ 1 (mod 8)`: the parity of the number of its prime factors
   `≡ 5 (mod 8)`, the fourth equation; `d₂` is free. At ∞: `d₁ > 0` by construction.

The map from unknowns to classes is injective (distinct squarefree representatives), so `Sel₂` is the solution space
of `M`, of dimension `N − rank M`. ∎

**Remarks.** (1) The rule is the one stated in `E08_SELMER_NOTE.md` §3 ("`dim Sel₂ = 1 + #(x, z, y, γ) − rank`"); the
proofs above follow a different organisation from NOTE §3 (one isolated-root lemma; at 2 the cases `v(x) ≠ 0` are
done independently of `v₂(mn)`), and agree with it in every case. No error was found in NOTE §3's arguments. (2) For
comparison with PARI: by (T2), `dim Sel₂ = 2 + R + s` where PARI's `ellrank` returns `[r, R, s, L]` and `R + s`
is the 2-Selmer bound before the Cassels pairing (K. Belabas/B. Allombert, pari-dev, Nov. 2021, message
`pari-dev-2111/msg00012`: "old_R = new_R + s", read through a web page summary; tier E for the comparison only).

## 4. A second, generic algorithm (Algorithm G) and why it is correct

`descent2.py` computes `dim Sel₂` for **any** `y² = (x − e₁)(x − e₂)(x − e₃)`, `eᵢ ∈ ℤ` distinct, without the lemmas
above:

1. `S = {2} ∪ {odd p | (e₁ − e₂)(e₁ − e₃)(e₂ − e₃)}`; unknowns: the exponents of `−1` and of `p ∈ S` in `d₁` and
   `d₂` (`2(|S| + 1)` bits).
2. For each `v ∈ {∞} ∪ S`, **certified local image**: try abscissas `x` (the roots, then random `x` near each root at
   all depths `p^j`, `j < 2·max v(eᵢ − eⱼ) + 8`, random `x` of negative valuation, random integers); keep `x` iff
   `f(x)` is a nonzero square in `ℚ_v` (exact test: (T4), or the sign at ∞), so `x` is the abscissa of a point of
   `E(ℚ_v)`; add its image to an `F₂`-span. Stop when the span has `2^{1,2,3}` elements (∞, odd `p`, 2). By (T1)
   and (T3) the span is then `W_v`. If the bound is not reached, the place is reported *undetermined* (it never
   happened).
3. The condition `res_v(d) ∈ W_v` is written as `φ(res_v(d)) = 0` for a basis of the annihilator of `W_v`; `res_v`
   is linear in the exponent bits (class of `−1` and of each prime in `ℚ_v`, exactly by (T4)).
4. Places outside `S`: no condition, by the argument of Lemma 8, which holds for any integral model with distinct
   roots mod `p` (odd `p`).
5. `dim Sel₂` = number of unknowns − rank of all conditions.

Correctness is (T1)–(T4) plus the argument of Lemma 8; nothing in it refers to `m, n`. `selftest_descent.py` runs it
on congruent-number curves `y² = x³ − N²x` and recovers the classical values (`N = 1, 2, 3`: 2; `N = 5, 6, 7`: 3;
`N = 34`: 4 — classical values stated from memory).

## 5. Computational checks (exact; outputs next to the programs)

`compare_selmer.py` (run on the repository at `tierwork` = 081e699 + docs patches):

| data set | ratios | G = rule | local images `W_v` (G) = Lemmas 2–7 | vs committed external output |
|---|---|---|---|---|
| `val2_pari.out` (PARI `ellrank`, m ≤ 20000) | 500 | 500/500 | 5,904/5,904 places | `2 + R + s` = G on 500/500 |
| `fam_pari.out` (PARI, family `p : 2`) | 60 | 60/60 | 508/508 | 60/60 |
| `xchk/all560.txt` minus the 500 | 60 | 60/60 | 559/559 | `selm.py`'s committed `r560.out`: 58/58 (2 skipped there) |
| all `1 ≤ n < m ≤ 300`, gcd 1, `m − n` odd | 18,281 | 18,281/18,281 | 174,229/174,229 | — |

No undetermined place, no mismatch. So the 560 ratios with committed PARI output are `500 + 60`; see §6 for a
documentation point.

### 5a. Review r2's PARI comparison (the reviewer's data, not this writer's)

This writer ran no PARI. Review r2 (`reviews/r2/REVIEW.md`, Item 1, "Independent computation"; scripts and outputs in
`reviews/r2/scripts/`, `reviews/r2/outputs/`) reports, **as the reviewer states it**: PARI/GP 2.19.1 (through cypari2)
`ellrank` (`dim Sel₂ = 2 + R + s`) on the Jacobian built by PARI's `ellfromeqn` from the quartic (as
`parity_barrier/models.gp`), then `ellminimalmodel` — not on this folder's models — against the reviewer's own
transcription of Theorem 1:

| set (reviewer's) | ratios | mismatches |
|---|---|---|
| all `n < m ≤ 150`, gcd 1, `m − n` odd | 4,582 | 0 |
| 1,500 random, `m < 10⁵` (seed 1) | 1,500 | 0 |
| 800 targeted, `m < 10⁵` (seed 2) | 800 | 0 |
| `val2_pari.out` rerun | 500 | 0 vs rule, 0 vs the committed `R, s` |
| the 60 ratios of `xchk/all560.txt` without committed PARI output | 60 | 0 |

Total, as stated there: **7,442 ratios, 0 mismatches** (dimensions 2 to 9 occur); a negative control (one unknown
too few when `4 ∣ mn`) caught on 168/331 ratios; local images re-sampled exactly (no PARI) at **5,656** places, 0
failures; `ellfromeqn`'s Jacobian ℚ-isomorphic to `L` on 631/631 ratios. I have not rerun the reviewer's programs.

## 6. What this does not do, and a documentation point found

- It does not re-derive the rank consequences of `E08_SELMER_NOTE.md` §4 (the `p : 2` family; already excluded by
  Result 1b, per NOTE_4DEC_PART3 §1).
- `E_08 ≅ L` rests on (T5) (the Jacobian of a quartic), stated from memory.
- **Documentation point (not a mathematical error).** `E08_SELMER_NOTE.md` §3 and the folder README say `selm.py`
  "agrees with PARI's `ellrank` on all 560 ratios tried (`val2_pari.out`, m ≤ 20000)". `val2_pari.out` holds **500**
  ratios; the other 60 with committed PARI output are the family members in `fam_pari.out`. The file
  `xchk/all560.txt` (560 ratios) is a different set: its 500 + 60 small ratios, and those 60 have **no** committed
  PARI output (only `selm.py`'s, in `xchk/r560.out`). Review r2 confirmed this (its §0) and pointed out (G1.2) that
  my first suggested wording ("on 560 ratios: the 500 of `val2_pari.out` and the 60 family members of
  `fam_pari.out`") blurs two kinds of agreement: `fam_pari.out` is PARI against the family's **predicted**
  `dim Sel₂ = 2` (`E08_SELMER_NOTE.md` line 74), and `selm.py`'s own output on those 60 is not committed.
  **Replacement wording (review r2's, adopted, with one clause of mine in brackets)**, for `E08_SELMER_NOTE.md` §3
  (line 54), replace "all 560 ratios tried (`val2_pari.out`, m ≤ 20000)" by
  "the 500 ratios of `val2_pari.out` (m ≤ 20000) and on the 60 family members of `fam_pari.out` [where PARI's
  `dim Sel₂ = 2` is the family's prediction; `selm.py`'s own output on them is not committed]; the other 60 ratios of
  `xchk/all560.txt` have no committed PARI output (PARI 2.19.1 agrees on them, review r2)".
  For `experiments/selmer_e08/README.md` (line 57, table cell), "agreeing with PARI's `ellrank` on 560 ratios"
  becomes "agreeing with PARI's `ellrank` on the 500 ratios of `val2_pari.out` and with PARI on the 60 family members
  of `fam_pari.out` (see `E08_SELMER_NOTE.md` §3)". The repository is read-only for this writer; these are proposed
  edits for the commit that adds the tier C row.

## 7. Step → how checked

| step | content | how checked |
|---|---|---|
| E_08 ≅ L | Jacobian invariants vs `c₄, c₆` of L | `identities.py` S1a–S1c (exact polynomial identities); given (T5) |
| (♠) | torsion images | by hand; contained in every computed `W_v` (`compare_selmer.py`) |
| Lemma 1 | isolated root | by hand (written proof) |
| Lemma 2 (∞) | `d₁ > 0` | by hand; `W_∞` certified by G on 18,901 ratios |
| Lemma 3 (p∣mn) | `d₁` square | by hand; G = lemma at every such place met (part of 181,200 places) |
| Lemma 4 (q∣b) | `d₂` square | by hand; same |
| Lemmas 5, 6 (p∣a) | `d₁d₂` square / units | by hand; same |
| Lemma 7 (2) | both cases | by hand; G = lemma at 2 on 18,901 ratios (both cases occur) |
| Lemma 8 | good primes | by hand (from Lemma 1, T3) |
| Theorem 1 | matrix rule | by hand; `rule.py` (rule) = `descent2.py` (G) on 18,901 ratios |
| comparison | PARI, `selm.py` outputs | `compare_selmer.py`: 560/560 PARI (committed), 58/58 `selm.py`; review r2 (§5a): PARI 2.19.1 `ellrank` on 7,442 ratios, 0 mismatches |
| all lemmas, Theorem 1 | written proof | review r2: every lemma checked by hand, "holds" |
| Algorithm G | generic descent | proof in §4 given (T1)–(T4); `selftest_descent.py` |

(18,901 = 500 + 60 + 60 + 18,281 ratio runs; the sets overlap.)
