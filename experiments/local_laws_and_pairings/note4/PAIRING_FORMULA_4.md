Written by an AI model, not read by a person.

# The Cassels–Tate pairing of the classes `(1, δ, δ)` on the Frey curve of a Pythagorean triple: a closed formula (revision 4)

27 November 2026 (UTC). Revision 4 of the note
`../note2/PAIRING_FORMULA_3_2026-11-27.md`, rewritten as a self-contained write-up. The note has been reviewed by
two AI reviewers: the first note by z12 (`reviews/review_z12.md`), revisions 2 and 3 by z13
(`reviews/review_z13.md`). The text of this revision 4 itself has not yet been reviewed by anyone. Not read by a
person. Tier C for sections 1 to 4 (a proof written out step by step, depending on the four inputs T1 to T4 of
section 1.3), tier D for sections 6 and 7. No census count changes. The list of changes against revision 3 is in
`CHANGES.md` of this folder.

## 0. Summary

For a primitive Pythagorean triple `(A, B, C)` and the curve `E: y² = x(x − A²)(x − C²)`, the Cassels–Tate pairing
of a class `a = (1, δ, δ)` of the 2-Selmer group with an arbitrary class `b` of the 2-Selmer group is given by
formula (2) below: a finite product of Hilbert symbols whose entries are `δ`, a square root of `±δ` in `ℚ_v`, the
integers `A`, `C`, and the components of `b`. No conic has to be solved and no local point has to be found. The
proof evaluates Cassels' formula place by place. The subgroup of classes with first component 1 and the pairing
on it are then described from the factorisations of `A`, `B`, `C` alone (section 4). The curves `E_08` and `E_LU`
of this repository are the two instances `(A, C) = (m² − n², m² + n²)` and `(2mn, m² + n²)`.

What is new here, as far as the searches of section 8 show, is only the closed evaluation of the local terms for
this family; the pairing, its formula and the algorithms to compute it in general are known (section 8).

## 1. Setting, hypotheses, inputs

### 1.1 The curve and the classes

- `(A, B, C)` are positive integers, pairwise coprime, with `A² + B² = C²`. So `C` is odd, exactly one of `A`, `B` is
  even, and `C > A`. If `A` is even then `4 | A` (`A² = C² − B² ≡ 0 mod 8`). An odd prime divides at most one of
  `A`, `B`, `C`; an odd prime `p | B` divides exactly one of `C − A`, `C + A` (their product is `B²`, their gcd
  divides 2). If `A` is odd, one of `C − A`, `C + A` is `≡ 2 (mod 4)`.
- `E: y² = x(x − A²)(x − C²)`, with the points of order 2 `T_r = (0, 0)`, `T_m = (A², 0)`, `T_* = (C², 0)`.
- A class is a triple `(c_r, c_m, c_*)` of non-zero rationals modulo squares with `c_r c_m c_*` a square; the
  descent map sends a point with `y ≠ 0` to `(x, x − A², x − C²)`. **Every component, and `δ`, is written as a
  squarefree integer.** This matters: formula (2) contains `√δ`, and with `δk²` in place of `δ` the term
  `(2√δ, b_r)_v` changes by `(k, b_r)_v` (reviewer z13's example: at `(m, n) = (535, 23)` on `E_08`, `δ = 1` written
  as `7²` and `b = (41, 1, 41)` gives −1 instead of 1).
- `Sel²` is the 2-Selmer group of `E` over `ℚ`, as a group of such triples. Its classes are supported on `−1`, 2
  and the primes of `ABC`.
- `a = (1, δ, δ)` and `b = (b_r, b_m, b_*)` are in `Sel²`. `(·,·)_v` is the Hilbert symbol of `ℚ_v`.

**The two curves of the repository.** For coprime integers `m > n > 0`, not both odd:
`E_08` is the curve of `(A, B, C) = (m² − n², 2mn, m² + n²)` and `E_LU` that of `(2mn, m² − n², m² + n²)`.
If `m, n` are both odd, the triple is divided by 2 (the curve does not change up to isomorphism over `ℚ`).
Both hypotheses are needed: without `gcd(m, n) = 1` the local terms are wrong (reviewer z12: the case
"`p | C − A` gives 1" fails on 34 of 156 tests with `p | gcd(m, n)`), and `m > n` gives `A > 0`, which the real place
needs (z12: with the conic point `(−A, 0)` the formula is wrong on 323 of 3,912 triples). In the notation of the
project a tuple `(d0, d8, dL, dU)` has the class `(1, δ, δ)` with `δ = sqf(mn·d0·d8)` on `E_08` and, after
multiplication by the class of a point of order 4, `δ = sqf((m² − n²)·dL·dU)` on `E_LU` (reviewer z12 confirmed
both class formulas on 2,064 + 1,904 (tuple, sign) instances; reviewer z15 derived the second).

### 1.2 Hypothesis H2

**H2.** If `A` is odd, then 32 divides `C − A` or `C + A`. (If `A` is even, H2 says nothing.)

- For `E_08` and `E_LU`, H2 holds exactly when `4 | mn` or `m ≡ ±n (mod 8)`, that is, when the ratio has a 2-adic
  point. (`E_08`, opposite parity: `C ∓ A = 2n², 2m²`, and `32 | 2n²` iff `4 | n`. `E_08`, both odd: `A` is even.
  `E_LU`, opposite parity: `A = 2mn` is even. `E_LU`, both odd: `A = mn`, `C ∓ A = (m ∓ n)²/2`, and 32 divides it iff
  `8 | m ∓ n`.)
- **H2 is necessary for formula (2).** Example of reviewer z13: `E_LU` at `(m, n) = (725, 497)`, where
  `(A, B, C) = (360325, 139308, 386317)` and `v₂(C − A) = 3`: with `a = (1, 1, 1)` and `b = (5365, 435, ·)` the pairing
  is 1 and formula (2) gives −1; over all pairs `(a, b)` of that curve formula (2) is wrong on 32 of 64
  (`h2_check.py` of this folder). On 16 control curves outside H2, z13 found (2) wrong on exactly half of the pairs
  of every curve (3,188 of 6,376).

### 1.3 What is taken from the literature (not proved here)

- **T1 (Cassels' formula).** The 2-covering of `a = (1, δ, δ)` is the curve

      D_a:   u² = x,    δ·u_m² = u² − A²,    δ·u_*² = u² − C² .

  It lies on three conics, each omitting one of `u, u_m, u_*`:
  `u² − δu_m² = A²` (omits `u_*`), `u² − δu_*² = C²` (omits `u_m`), `δu_m² − δu_*² = B²` (omits `u`). They have the
  rational points `(u, u_m) = (A, 0)`, `(u, u_*) = (C, 0)` and, after scaling, the point at infinity `u_m = u_*`;
  the tangent lines there are `l_* = u − A`, `l_m = u − C`, `l_r = u_m − u_*` (each named after the variable its conic
  omits). Cassels' pairing is

      ⟨a, b⟩ = ∏_v t_v ,      t_v = (u − A, b_*)_v · (u − C, b_m)_v · (u_m − u_*, b_r)_v ,                    (1)

  evaluated at any point of `D_a(ℚ_v)` at which the three forms do not vanish. So the tangent form of the conic
  that omits `u_j` is paired with the component `b_j`.

  *How (1) follows from the published statement.* Fisher–Schaefer–Stoll (LMS J. Comput. Math. 13 (2010) 451–460,
  arXiv:0710.2079), §3, define the pairing as `∏_v (f(P_v), M)` over the cubic algebra, where `f` has the components
  `f_j` with `div f_j = 2𝔇_j` and `[𝔇_j]` the class of the point `T_j`. Under that normalisation `f_j` is **not** the
  tangent form `l_j` of the conic that omits `u_j`: the quotient `l_u/l_w` has divisor class `T_2`, not `T_1`, and
  FSS's triple is `(l_v l_w, l_u l_w, l_u l_v)` modulo squares (reviewer z13, follow-up review, item (5); this
  corrects a false sentence of revision 3). The conclusion is unchanged: that triple is `(l_u, l_v, l_w)` times
  the common factor `g = l_u l_v l_w`, and a common factor changes the product by `(g, b_1 b_2 b_3)_v = 1`, because
  `b_1 b_2 b_3` is a square. So `∏_v ∏_j (l_j(P_v), b_j)_v` is FSS's pairing, which is (1). The intrinsic reason
  why `l_j` belongs to the conic omitting `u_j` is that this conic is the quotient of the covering by the
  involution `R ↦ T_j − R` (the fibre of "forget `u_j`" is `{R, T_j − R}`); the argument of revision 3 through fields
  of definition is dropped, since it fails for a cyclic cubic and is only a heuristic in the split case.
  The same assignment was derived by reviewer z12 from the Kummer map, is the one the repository's `rank_second`
  uses, and is the only one of the six that is locally constant in the tests (z12: the other candidate is not
  locally constant on 795 of 1,367 and 765 of 992 triples with `b_r ≠ 1`).
  **Not done:** nobody in this project has opened Cassels, *Second descents for elliptic curves*, J. reine angew.
  Math. 494 (1998) 101–127; FSS was read by reviewer z13 through its arXiv version, not by me.
- **T2 (local constancy).** For `a, b ∈ Sel²` each `t_v` in (1) does not depend on the point of `D_a(ℚ_v)` (Cassels
  1998, as used in FSS §3).
- **T3.** Cassels' pairing equals the Cassels–Tate pairing on `Sel²` (FSS 2010, Theorem 5.2).
- **T4 (standard).** `E(ℚ_p)/2E(ℚ_p)` has 4 elements for odd `p`, 8 for `p = 2`, 2 over `ℝ`; at an odd prime of good
  reduction its image under the descent map is the group of classes with unit components; a Hilbert symbol of
  two units at an odd prime is 1; a smooth projective curve of genus 1 over `𝔽_p` has at least `p + 1 − 2√p > 0`
  points (Hasse–Weil), and a smooth point lifts to `ℤ_p` (Hensel).

## 2. The formula

**Theorem (given T1 to T4).** Let `(A, B, C)` be as in 1.1, assume H2, and let `a = (1, δ, δ)` and
`b = (b_r, b_m, b_*)` be in `Sel²`, with squarefree integer representatives. Then

    ⟨a, b⟩ = ∏_{p | B,  C ≡ −A (mod p)} (δ, b_*)_p   ·   ∏_{v | AC, and v = 2 if A is even} T_v ,                 (2)

    T_v = (2√δ, b_r)_v                                          if δ is a square in ℚ_v,
    T_v = (−A, b_*)_v · (−C, b_m)_v · ((A − C)·√(−δ), b_r)_v     otherwise; then −δ is a square in ℚ_v.

In the first product `p` runs over the primes of `B`; for `p = 2` (which divides `B` exactly when `A` is odd) the
condition "`C ≡ −A (mod p)`" is read as `C ≡ −A (mod 8)`. `√` is either square root in `ℚ_v`. Every other place,
the real one included, contributes 1.

The dichotomy in `T_v` is part of the statement: for `a ∈ Sel²`, at each `v | AC` (and at 2 if `A` is even) one of
`δ`, `−δ` is a square in `ℚ_v` (Lemma 2). If both are, either line may be used (they agree by T2; z13 checked this
on 388,216 evaluations).

## 3. Proof

### Lemma 1 (local images at the primes of `B`)

Let `p | B` be odd, or `p = 2` with `A` odd and H2. Every class in the image of `E(ℚ_p)` has `b_r` a square in
`ℚ_p` and `b_m = b_*` in `ℚ_p^×/□`.

*Proof.* Let `x` be the abscissa of a point with `y ≠ 0`, so `x(x − A²)(x − C²)` is a non-zero square, and write
`(x − C²)/(x − A²) = 1 − B²/(x − A²)`.
First case: `v(x − A²) ≤ v(B²) − 1` (odd `p`), resp. `≤ v(B²) − 3` (`p = 2`). Then the ratio is `≡ 1` modulo `p`,
resp. modulo 8, so it is a square: `b_m = b_*`, and then `b_r` is a square because the product of the three is.
Second case: otherwise. For odd `p`, `v(x − A²) ≥ v(B²) ≥ 2`, so `x ≡ A² (mod p)` is a unit square. For `p = 2`, H2
gives `v₂(B²) = v₂(C − A) + v₂(C + A) ≥ 6`, so `v(x − A²) ≥ v(B²) − 2 ≥ 4` and `x ≡ A² ≡ 1 (mod 8)` is a square. In
both, `b_r` is a square and then `b_m b_*` is one.
The points of order 2 have the images `T_r ↦ (A²C², −A², −C²) = (1, −1, −1)`, `T_m ↦ (A², −A²B², −B²) = (1, −1, −1)`,
`T_* ↦ (C², B², C²B²) = (1, 1, 1)`, all of the stated form. ∎

### Lemma 2 (local images at the primes of `A` and `C`, and at 2 when `A` is even)

(a) At an odd `p | A`, every class in the image of `E(ℚ_p)` has `b_*` equal to 1 or −1 in `ℚ_p^×/□`. At an odd
`p | C` the same holds for `b_m`.
(b) If `A` is even and `D_a(ℚ_2)` is not empty for `a = (1, δ, δ)`, then `δ` or `−δ` is a square in `ℚ_2`.

*Proof.* (a) Let `p | A` be odd and `x` the abscissa of a point with `y ≠ 0`.
If `v(x) < 0`: the three components are `x` times elements `≡ 1 (mod p)`, so all three have the class of `x`, and
their product being a square, `x` is a square; `b_* = 1`.
If `v(x) ≥ 1`: `x − C² ≡ −C² (mod p)`, so `b_* = −1`.
If `x` is a unit and `x ≡ C² (mod p)`: `x` and `x − A²` are unit squares, so `x − C²` is a square; `b_* = 1`.
If `x` is a unit and `x ≢ C² (mod p)`: `x − A² ≡ x`, so `b_r = b_m` and `b_*` is a square.
The points of order 2 give `−1, −1, 1` (Lemma 1's list). For `p | C` exchange the roles of `A, C` and of `m, *`.
(b) `A ≡ 0 (mod 4)`, `B`, `C` odd. Let `(u, u_m, u_*)` be a point of `D_a(ℚ_2)`; then `u² − A²` and `u² − C²` both
have the class of `δ` (or one of them vanishes; see the last line).
`v(u) ≤ −2`: `1 − A²/u²` and `1 − C²/u²` are `≡ 1 (mod 8)`, so both have the class of `u²`: `δ` is a square.
`v(u) = −1`, `u = w/2`: `u² − A² = (w² − 4A²)/4` has class 1 and `u² − C² = (w² − 4C²)/4` has class 5; they differ,
so there is no such point.
`u` a unit: `u² − A² ≡ 1 (mod 8)`: `δ` is a square.
`v(u) = 1`, `u = 2w`: `u² − C² ≡ 3 (mod 8)`, and `u² − A² = 4(w² − (A/2)²)` with `w² − (A/2)² ≡ 1` or `5 (mod 8)`;
the classes differ, no such point.
`v(u) ≥ 2`: `u² − C² ≡ −1 (mod 8)`: `−δ` is a square.
If `u = ±A`: `δu_*² = −B²`, so `−δ` is a square. If `u = ±C`: `δu_m² = B²`, so `δ` is a square. ∎

**Consequence.** For `a = (1, δ, δ) ∈ Sel²`: at an odd `p | A` the component `b_* = δ`, and at an odd `p | C` the
component `b_m = δ`, is `±1` modulo squares; at 2 (if `A` is even) by (b). So `δ` or `−δ` is a square in `ℚ_v` at
every place `v` of the second product of (2).

### The local terms

Throughout, `t_v` is the term of (1) at a point of `D_a(ℚ_v)` where the three forms do not vanish.

**(i) Any place `v` at which `δ` is a square.** Let `s = √δ` and take `u` with `|u|_v` large (for `v = 2`:
`|A/u|_2, |C/u|_2 ≤ 2⁻³`). Then `u_m = (u/s)(1 − A²/u²)^{1/2}` and `u_* = (u/s)(1 − C²/u²)^{1/2}` exist in `ℚ_v`,
`u − A` and `u − C` are `u` times squares, and `u_m − u_* = (B²/(2su))(1 + ε)` with `1 + ε` a square. So
`t_v = (u, b_* b_m)_v (2su, b_r)_v = (u, b_r)_v (2su, b_r)_v = (2s, b_r)_v`.

**(ii) Any place `v` at which `−δ` is a square.** Let `r = √(−δ)`. The point `u = 0`, `u_m = A/r`, `u_* = C/r` lies on
`D_a` (over `T_r`), and there `u − A = −A`, `u − C = −C`, `u_m − u_* = (A − C)/r`, which is `(A − C)·r` modulo
squares. So `t_v = (−A, b_*)_v (−C, b_m)_v ((A − C)r, b_r)_v`.

**The real place.** If `δ > 0`, (i) gives `(2s, b_r)_∞ = 1` since `s > 0`. If `δ < 0`, (ii) has the three first
entries `−A`, `−C`, `(A − C)r` all negative (`A > 0`, `C > A`, `r > 0`), so `t_∞ = (−1, b_r b_m b_*)_∞ = 1`.

**(iii) `p | B` with `C ≡ A`** (odd `p`: modulo `p`; `p = 2`: then `C + A ≡ 2 (mod 4)` and H2 gives `32 | C − A`).
By Lemma 1 for `b`: `b_r` is a square and `b_m = b_* = β` in `ℚ_p^×/□`, so `t_p = ((u − A)(u − C), β)_p`.
If `v(u − A) ≤ v(C − A) − 1` (odd `p`), resp. `≤ v(C − A) − 3` (`p = 2`): `(u − C)/(u − A) = 1 − (C − A)/(u − A)` is
`≡ 1` modulo `p`, resp. 8, a square; so `(u − A)(u − C)` is a square.
Otherwise `v(u − A) ≥ v(C − A) ≥ 1`, resp. `≥ v(C − A) − 2 ≥ 3`; so `u + A ≡ 2A` has valuation 0, resp. 1, and
`(u + C)/(u + A) = 1 + (C − A)/(u + A)` is `≡ 1` modulo `p`, resp. modulo 16, a square. So `(u + A)(u + C)` is a
square; since `(u² − A²)(u² − C²) = δ²u_m²u_*²` is a square, `(u − A)(u − C)` is one. In both cases `t_p = 1`.

**(iv) `p | B` with `C ≡ −A`** (odd `p`: modulo `p`; `p = 2`: modulo 8, and then H2 gives `32 | C + A`, because
`C − A ≡ 2 (mod 4)`). Again `t_p = ((u − A)(u − C), β)_p`.
Case 1: `v(u + A) ≤ v(C + A) − 1` (odd `p`), resp. `≤ v(C + A) − 3` (`p = 2`). Then
`(u − C)/(u + A) = 1 − (C + A)/(u + A)` is `≡ 1` modulo `p`, resp. 8, a square, so
`(u − A)(u − C) ∈ (u − A)(u + A)·□ = δu_m²·□ = δ·□`.
Case 2: otherwise, `v(u + A) ≥ v(C + A) ≥ 1`, resp. `≥ v(C + A) − 2 ≥ 3`. Then `u − A ≡ −2A` has valuation 0, resp. 1,
and `(u + C)/(u − A) = 1 + (A + C)/(u − A)` is `≡ 1` modulo `p`, resp. 16, a square. So `(u − A)(u + C)` is a square
and `(u − A)(u − C) ∈ (u + C)(u − C)·□ = δu_*²·□ = δ·□`.
In both cases `t_p = (δ, β)_p = (δ, b_*)_p`.

(iii) and (iv) hold at every point of `D_a(ℚ_p)` where the forms do not vanish and do not use T2; they use H2 at
`p = 2`. (i) and (ii) evaluate one point each and use T2.

**(v) Odd primes `p ∤ ABC`.** The components of `b` and `δ` are units at `p`: classes of `Sel²` are unramified at
`p` (T4), and the representatives are squarefree.
If `δ` is a square in `ℚ_p`: (i) gives `(2s, b_r)_p`, a symbol of two units, so 1.
If `−δ` is a square: (ii) gives three symbols of units (`A − C` is a unit because `(A − C)(A + C) = −B²`), so 1.
Otherwise `p ≡ 1 (mod 4)` and `δ` is a non-square unit. The projective curve
`u² − A²T² = δu_m²`, `u² − C²T² = δu_*²` is smooth of genus 1 over `𝔽_p`: the pencil of the two quadrics has its
four singular members at distinct parameters because `A², C², A² − C²` and `δ` are units. By T4 it has a point over
`𝔽_p`, which lifts to `ℤ_p`. At **every** `𝔽_p`-point: `T ≠ 0` (else `u² = δu_m²` with `u, u_m` not both 0 would make
`δ` a square); with `T = 1`: `u ≢ ±A` (it would give `u_m ≡ 0` and `δu_*² ≡ −B²`, so `−δ` a square); `u ≢ ±C` (it
would give `δu_m² ≡ B²`, so `δ` a square); `u_m ≢ u_*` (since `δ(u_m² − u_*²) = B²` is a unit). So at the lifted
point `u − A`, `u − C`, `u_m − u_*` are units and `t_p = 1`. No lower bound on `p` is needed.

**Assembly.** The places are: `∞` (contributes 1); odd `p ∤ ABC` (1, by (v)); `p | B`, including 2 when `A` is odd
((iii): 1; (iv): `(δ, b_*)_p`); `v | AC`, including 2 when `A` is even (`T_v` by (i) or (ii), which applies by the
Consequence of Lemma 2). This is (2). ∎

## 4. The classes with first component 1, from factorisations alone

    S′ = { β squarefree, a product of −1 and primes of B :
           β or −β is a square in ℚ_p for every prime p | AC, and in ℚ_2 if A is even }.

**Proposition (given T4; H2 is used at 2 when `A` is odd).** `{b ∈ Sel² : b_r = 1} = {(1, β, β) : β ∈ S′}`, and for
`δ, β ∈ S′` formula (2) becomes

    Θ(δ, β) = ∏_{p | B,  C ≡ −A (p)} (δ, β)_p  ·  ∏_{v | AC or v = 2 | A :  δ not a square, −δ a square in ℚ_v} (AC, β)_v .        (3)

*Proof.* "⊂": if `b_r = 1` then `b_m = b_* = β`, supported on −1, 2 and the primes of `ABC`. By Lemma 2(a), `β` is a
unit and `±1` modulo squares at every odd `p | AC`; by Lemma 2(b) the same at 2 if `A` is even. So `β` is supported
on −1 and the primes of `B`, and `β ∈ S′`.
"⊃": let `β ∈ S′`; `(1, β, β)` has to be in the local image at every place. At `p | B` (and at 2 when `A` is odd)
the local image has 4 (resp. 8) elements (T4), all of the form `(1, γ, γ)` by Lemma 1, and there are exactly 4
(resp. 8) such classes; so every `(1, γ, γ)` is in the image. At `v | AC` (and at 2 when `A` is even) `β = ±1`
modulo squares, and `(1, 1, 1)`, `(1, −1, −1)` are the images of `O` and `T_r`. At an odd `p ∤ ABC`, `β` is a unit
(T4). Over `ℝ` the image is `{(1, 1, 1), (1, −1, −1)}`.
(3): with `b_r = 1` the term `T_v` is `(2√δ, 1)_v = 1` if `δ` is a square, and `(−A, β)_v(−C, β)_v = (AC, β)_v`
otherwise. ∎

Remarks.
- `S′` is the image in `Sel²` of the Selmer group of the 2-isogeny `φ: E → E/⟨T_r⟩` under `β ↦ (1, β, β)` (checked
  by reviewer z13, not written out here), and `Θ` is then the pairing `Θ_1` on that Selmer group whose kernel is
  the next step of a descent by 2-isogenies (T. Fisher, *Higher descents on an elliptic curve with a rational
  2-torsion point*, Math. Comp. 86 (2017) 2493–2518, arXiv:1509.03234, Theorem 2.1).
- `Θ` is bilinear on `S′ × S′` (at `p ≡ 3 mod 4` the second factor is included iff `(δ/p) = −1`, a character of `δ`;
  at `p ≡ 1 mod 4` it never is; at 2 the condition is a character on `{±1}`).
- `S′` and `Θ` are computed from Legendre symbols at the odd primes of `ABC` **and from 2-adic data** (the class
  of `β` modulo 8 when `A` is even; the 2-adic Hilbert symbol `(δ, β)_2` when `A` is odd and `C ≡ −A mod 8`). In
  that sense they resemble Monsky's matrix for the congruent number curve, but they describe a 2-isogeny Selmer
  group and its pairing, not all of `Sel²`.
- Outside H2, z13 found `S′ = {b_r = 1}` and `Θ` = the pairing on all 16 control curves. This is not proved here
  (Lemma 1 at 2 is not available) and not explained.

## 5. Tests (counts per distinct case; what each test compares)

Reference implementations: `rank_second` (`full_selmer2`, `DFull.pairing`, the repository's complete 2-descent and
Cassels pairing, through `experiments/local_laws_and_pairings/good_prime_removals_and_pairing/t10_pairct.py`); `ct08.py` (the first note's numerical
evaluation of (1) with searched local points); `cassels.py` (the general engine of `../explore3/`).

1. **Independent test outside the pilot** (reviewer z13, own implementation of (2), `S′`, `Θ` written from the text;
   `reviews/checks/z13/`). 362 curves of 181 ratios within H2, none in the pilot; 336 distinct curves
   (`(m, n) → (m + n, m − n)` exchanges `E_08` and `E_LU`). `dim Sel²` 2 to 8; `A` odd on 168 distinct curves, of them
   `v₂(C ∓ A) = 5` exactly on 86; square-type and twice-square-type ratios included.
   - Formula (2) = `rank_second` on **194,504 of 194,504** pairs `(a, b)`, `a` over all `(1, δ, δ) ∈ Sel²`, `b` over all
     of `Sel²` (193,576 on distinct curves). Of these, 16,296 have `b` in the basis (`rank_second`'s own values);
     the others are `rank_second`'s values extended by multiplicativity in `b`.
   - `S′ = {b ∈ Sel² : b_r = 1}` on 362 of 362 curves.
   - `Θ` = the pairing on `S′ × S′` on 96,632 of 96,632 pairs (96,216 on distinct curves).
   - Outside H2: 16 control curves, formula (2) wrong on 3,188 of 6,376 pairs (half on every curve).
2. **`h2_check.py` of this folder** (rewritten; revision 3's could not run): five curves, every `(1, δ, δ) ∈ Sel²`
   against all of `Sel²`, formula (2) against `cassels.py`. `E_LU` (725,497), H2 fails: 32 agree, 32 disagree.
   `E_08` (725,497): 64 of 64. `E_08` (535,23): 64 of 64. `E_LU` (465,416): 256 of 256. `E_08` (465,416): 512 of 512.
   `S′ = {b_r = 1}` on 5 of 5; `Θ` agrees on 16, 16, 16, 16, 256 pairs. The same counts as z13's recomputation with
   `rank_second` (`reviews/checks/z13/h2_rerun_z13.txt`). So within H2: 896 of 896 pairs on 4 curves of 3
   ratios.
3. **The pilot's tables** (`../note2/closed_formula.py`, `isogeny_part.py`, rerun today: outputs identical to the
   committed ones). The comparison is with **`ct08`'s numerical values stored by reviewer z12** in
   `reviews/checks/z12/full0.jsonl`, `full1.jsonl` (field `ct_all`); z12 found those equal to the linear
   extension of `rank_second` (117,016 checks), so the comparison with `rank_second` is indirect.
   - Formula (2), no local point: 69,304 of 69,304 pairs on `E_08` (146 ratios) and 35,096 of 35,096 on `E_LU`
     (133 ratios); never undefined. 1,780 + 784 rows have no stored table and are not tested. **On `E_LU` all 316
     rows of tuple classes were skipped** (they are stored with `c_r ≠ 1`, before the shift by the class of the
     point of order 4), so on `E_LU` this test covers only the other `(1, δ, δ)` rows. Partner ratios give
     isomorphic curves; these counts are not reduced to distinct curves.
   - `S′` from factorisations = `{b_r = 1}` on 146 + 133 curves (dimension 1 to 7 on `E_08`, 1 to 6 on `E_LU`);
     `Θ` = the stored pairing on 29,484 + 11,928 pairs.
4. **The 2-adic cases on the pilot's kill lines** (`../note2/two.py`, `two2.py`; not rerun today: they need the
   pilot's `t10_*` files in the current folder). The lines are repetitions; in distinct cases
   (ratio, curve, class, `b`), as counted by reviewer z13 (`reviews/checks/z13/claims_z13.txt`):
   - `A` even, (i)/(ii) at 2 against the numerical term: 720 lines = **90 distinct** (24 on `E_08`, 66 on `E_LU`);
   - `A` odd, `b_r` a square and `b_m = b_*` at 2, and (iii)/(iv) against the numerical term: 1,434 lines =
     **154 distinct** (109 on `E_08`, 45 on `E_LU`); `v₂(C ∓ A)` is 5 or at least 7 there (it is always odd).
5. **Which killed tuple classes are killed inside `S′`** (`../note2/shape.py`, rerun today: identical to the
   committed `shape.txt`, which has the fourth example line that reviewer z13 found missing from the session's
   copy). Among the rows of tuple classes in z12's tables, counting a class and its negative as two rows: on
   `E_08` 172 are killed by some `b` with `b_r = 1`, 30 only by `b` with `b_r ≠ 1`, 132 are not killed; on `E_LU`
   86, 48, 182. (Revision 3 wrote "`b_r = ±1`"; `b_r = −1` does not occur in `Sel²`, since the real image has
   `b_r > 0`.)
6. **Earlier tests of (1) itself** (reviewer z12): `ct08` = `rank_second` on 28,918 distinct (ratio, curve, `a`, `b`),
   `b` over a basis, 146 + 133 of the pilot's 201 ratios; the odd-prime table against local points on 8,476 pairs
   in the committed output (the review's text says 9,412).

Not tested: curves that are Frey curves of a Pythagorean triple but not of the form `E_08`, `E_LU` are the same
family, so there is nothing further; no test beyond `m ≤ 20000`; no run of any of this in CI.

## 6. Observations on tuples and on the radical of `Θ` (tier D; counts on samples)

- On `E_08` a tuple enters through `δ = sqf(mn·d0·d8)` only, on `E_LU` through `δ = sqf((m² − n²)·dL·dU)` only. By
  section 4 (a corollary, not a new statement): a tuple passes the `Θ`-test on a curve exactly when its `δ` lies in
  the radical of `Θ` on `S′`. The radical always contains `±1`. If it is exactly `±1`, a tuple that passes has the
  class `(1, ±1, ±1)` of a point of order 2 there. No descent on that curve removes such a class. (The tuple itself
  can still be removed when `E(ℚ)` is known, for example of rank 0, through the finitely many points of the
  covering over `E(ℚ)`; reviewer z13's note.) Where the radical is larger this decides nothing.
- `../note2/radical.py` (rerun today: identical output), dimension of the radical of `Θ` on `S′`, for 1,500 random
  coprime non-degenerate ratios with `m ≤ 20000` and a 2-adic point, and the first 400 ratios of square type in a
  fixed enumeration (not a random sample):

  | | 1 | 2 | 3 | 4 | 5+ |
  |---|---|---|---|---|---|
  | `E_08`, non-degenerate | 482 | 636 | 323 | 57 | 2 |
  | `E_LU`, non-degenerate | 494 | 686 | 270 | 46 | 4 |
  | `E_08`, square type | 0 | 94 | 207 | 82 | 17 |
  | `E_LU`, square type | 194 | 179 | 26 | 1 | 0 |

- At a ratio of square type (`S = m² + n²` a square) the radical on `E_08` is never `±1`: the point of order 4 with
  `x = C² + BC` has the class `(S, 2mn, 2mnS)` (here `C = S`), which is `(1, 2mn, 2mn)` when `S` is a square; it is a
  class of `S′`, it pairs trivially with everything (it is the class of a rational point), and it is not
  `(1, ±1, ±1)`: `2mn > 0`, and `2mn` a square with coprime `m, n` would force `{m, n} = {2a², b²}` and
  `4a⁴ + b⁴` a square, which has no solution with `ab ≠ 0` (Fermat).
- At a ratio where `S` is not a square, the class `(1, 2mn, 2mn)` differs from a torsion class by `(S, 1, S)`.
  **Before formula (2) or `Θ` can be applied to it, it has to lie in `S′`**: `2mn` must be `±` a square in `ℚ_p` at
  every prime `p` of `(m² − n²)(m² + n²)` (a Legendre condition; when `m, n` are both odd it never holds, since
  then 2 does not divide `B`). In reviewer z13's sample this holds on 32 of 93 opposite-parity `E_08` curves; z16
  proves for `4 | mn` that it holds exactly when no prime `≡ 5 (mod 8)` divides `m² − n²`. Only when it holds is
  "killed or not" a question about `Θ`: by (2) its pairing with `β ∈ S′` contains, at each prime `p` of odd exponent
  in `S`, the factor `(2√β, S)_p`, which is `(2/p)` times the quartic residue symbol of `β` at `p`. In z13's sample
  the class is in the radical on 16 of those 32. This is an explanation with counts on a sample, not a law.

## 7. The mixed curves (a direction only)

The four mixed pair curves of a ratio are one curve, `y² = (x + 2C²)(x − 2AB)(x + 2AB)` (reviewer z14), and the
classes of tuples on it have first component 2, so nothing above applies to them. For classes with first
component 1 on any curve with full 2-torsion, `../explore5/` (Theorem B, corrected in `../explore_rev/`) rewrites
Cassels' formula as a product of Hilbert symbols over `ℚ(√d)`; the local factors are not yet explicit, so there is
no closed formula of the kind of (2) for the mixed curve, and no proof that none exists.

## 8. Prior art and what formula (2) adds

What I read myself for this revision: the arXiv abstract pages of 2303.05058, 2303.05059, 2208.14977, 2101.08163,
2405.12989, 1703.05909, 2604.26183, 2609.03238; the HTML full text of 2405.12989 and the PDF of 2101.08163 (both
through a summarising fetch tool, not line by line). Not opened by me: Cassels 1998; FSS 2010 (read by z13);
Fisher 2017 and 2022 beyond the abstract (read by z13).

- **Cassels 1998** (*Second descents for elliptic curves*, J. reine angew. Math. 494) defines the pairing on `Sel²`
  and gives the formula (1): for each pair it needs rational points on conics attached to `a` and a point of the
  covering over each `ℚ_v` at the bad places. Formula (2) adds nothing to the theory. It is Cassels' formula
  evaluated in one situation: on the Frey curve of a Pythagorean triple and for `a = (1, δ, δ)` the three conics
  have points that do not depend on `δ`, and then each local term has the closed value of section 3. It says
  nothing for `a` with first component not 1.
- **Fisher–Schaefer–Stoll 2010** prove that Cassels' pairing is the Cassels–Tate pairing (Theorem 5.2) and
  generalise the construction. (2) uses this as input T3 and adds no statement of that kind.
- **Fisher 2022** (*On binary quartics and the Cassels–Tate pairing*, Res. Number Theory 8 (2022) 74,
  arXiv:2208.14977) gives a formula for the pairing on `Sel²` of any elliptic curve from the invariant theory of
  binary quartics that solves no conic (abstract). According to the brief of this task it is what PARI's `ellrank`
  uses; I did not check PARI's source. It is more general than (2) in every respect and is already an algorithm.
  What (2) adds is only explicitness for one family: the value as symbols of `δ` against the components of `b` at
  the primes of `A`, `B`, `C`, with no local point, which makes `S′` and `Θ` functions of factorisations.
- **Fisher 2017** defines the pairing `Θ_1` on the Selmer group of a 2-isogeny; (3) is that pairing written out
  for this family (the identification was checked by z13).
- **Halbeisen–Hungerbühler** (*Pairing pythagorean pairs*, J. Number Theory 233 (2022) 467–480, arXiv:2101.08163)
  study `Γ_{a,b}: y² = x³ + (a² + b²)x² + a²b²x = x(x + a²)(x + b²)` for a Pythagorean pair `(a, b)` (torsion
  `ℤ/2 × ℤ/4`; positive rank iff `(a, b)` is "double-pythapotent", their Theorem 8) and `Γ_{a²,b²}` (torsion
  `ℤ/2 × ℤ/8`; their Theorem 2). **Halbeisen–Hungerbühler–Shamsi Zargar** (*Pairing powers of pythagorean pairs*,
  arXiv:2405.12989; the brief gives Indag. Math. 36 (2025), the arXiv page lists no journal) study
  `Γ_{a^h,b^h}: y² = x³ + (a^{2h} + b^{2h})x² + a^{2h}b^{2h}x`. Their tool is the duplication formula; neither paper
  uses Selmer groups or the Cassels–Tate pairing. Relations to the repository's curves
  (`prior_art_curves.py`):
  - `E_08` and `E_LU` have the two **legs replaced by a leg and the hypotenuse**: after a translation,
    `E_08: y² = x(x + A²)(x − B²)` and `E_LU: y² = x(x − A²)(x + B²)`, against `Γ_{A,B}: y² = x(x + A²)(x + B²)`.
    `Γ_{A,B}`, `Γ_{A²,B²}`, `Γ_{A³,B³}` are **not isogenous over `ℚ` to `E_08`, `E_LU`, `E⁺` or `E⁻`, nor to any
    quadratic twist of them**, at each of 10 ratios tested (a good prime `p < 3000` with different `a_p²` in every
    case). `E⁺`, `E⁻` have one rational point of order 2, the `Γ` three.
  - **One exact relation:** the quotient of `E_08` by `(0, 0)` is `y² = x(x + (C − A)²)(x + (C + A)²)`, which is
    `Y² = X(X + m⁴)(X + n⁴)` (the repository's "census curve"; algebra by hand, and PARI's isogeny class at 12 of
    12 ratios). When the ratio `m:n` is of square type, `(m, n)` is itself a Pythagorean pair and this curve is,
    by definition, their `Γ_{a²,b²}` with `(a, b) = (m, n)`. So **at the square-type degenerate ratios `E_08` is
    2-isogenous to the curve `Γ_{m²,n²}` of Halbeisen–Hungerbühler** (torsion `ℤ/2 × ℤ/8` at the 5 such ratios
    tested). By the same algebra (not run) the quotient of `E_LU` by `(0, 0)` is `y² = x(x + (m − n)⁴)(x + (m + n)⁴)`,
    which is their `Γ_{a²,b²}` with `(a, b) = (m − n, m + n)` exactly at the twice-square-type ratios. At
    non-degenerate ratios `(m, n)` is not a Pythagorean pair and their papers do not
    cover the curve. `Γ_{m,n}` and `Γ_{m³,n³}` at the 5 square-type ratios are again not isogenous to any of the
    four, also not up to twist.
  - **"Part II" (November 2026)** mentioned by an outside review: **not found.** Searches (WebSearch, 27 November
    2026): `Halbeisen Hungerbühler "Pythagorean pairs" "II" elliptic curves arXiv 2026`; `"pythagorean pairs"
    Halbeisen Hungerbühler Shamsi Zargar arXiv November 2026 "part II"`; `arXiv 2026 "pythapotent" OR "pythagorean
    pairs" elliptic curve "x(x+a^2)(x+b^2)" Cassels-Tate OR Selmer`; `Halbeisen Hungerbühler 2026 arXiv
    "pythagorean" pairs elliptic curve torsion "Z/2Z x Z/4Z" new paper November 2026`. All returned only the two
    papers above. The full text of 2405.12989 mentions no sequel. The arXiv author listing for L. Halbeisen could
    not be opened (rate limit, two attempts). So I can neither confirm nor exclude that such a paper exists.
- **Z. Wang, arXiv:1703.05909** (*Non-trivial Shafarevich–Tate groups of elliptic curves*): quadratic twists of
  `y² = x(x − a²)(x + b²)` with Mordell–Weil group and 2-primary Ш both `(ℤ/2)²`, "under certain conditions" not
  stated in the abstract. **Z. Wang and S. Zhang, arXiv:2303.05058** (*On the quadratic twist of elliptic curves
  with full 2-torsion*): the same shape with `2(a² + b²)` a square and `Sel²` of rank two, results on twists. `E_08`
  and `E_LU` are curves of exactly this shape, with `(a, b) = (B, A)` and `(A, B)`, but with `a² + b²` a square in
  place of `2(a² + b²)`; so these papers treat the sibling family and its twists, under a minimality hypothesis
  on `Sel²` that our curves do not satisfy in general. **S. Zhang, arXiv:2303.05059** (*On a comparison of Cassels
  pairings of different elliptic curves*) is a different paper: `e_1 + e_2 + e_3 = 0`, curves `y² = x(x − e_1)(x + e_2)`
  and `y² = x(x − e_1a²)(x + e_2b²)` with minimal `Sel²`, and a comparison of the pairings of their twists; by
  reviewer z12 its hypotheses do not fit the Frey curve here. **The first note's number 2303.05059 for this paper
  was right; the "correction" in revision 3 was wrong and is withdrawn.**
- **Mokrani** (M.Sc. thesis, Montréal 2020, reported to give Monsky matrices for curves in Legendre form): not
  found (two searches: `Mokrani mémoire Université de Montréal 2020 matrices de Monsky courbes elliptiques forme de
  Legendre 2-Selmer`; `Mokrani papyrus umontreal mémoire 2020 "Selmer" courbes elliptiques "forme de Legendre"
  matrice Monsky`). Not opened by anyone in this project; the first name is given as S. in revision 3 and as Y. in
  `../note2/NOTES.md`, and I could not settle it. If the thesis does what is reported, the description of `S′`
  (section 4) may be a special case of it.
- Found by those searches and not used: S. Das and S. Mondal, arXiv:2604.26183 (Monsky matrices, congruent number
  curves); S. Xu, arXiv:2609.03238 (Cassels pairing matrices of congruent number curves `E_n`, `E_{2n}` with
  entries given by quartic and Rédei symbols). Both are about congruent number curves, not this family; they show
  that closed forms of this kind are an active subject, which is a reason not to claim novelty.

**Statement on novelty.** No source for formula (2), for `S′` or for (3) on this family was found in the searches
listed above and in the reviewers' searches (z12: one search; z13: Fisher and Monsky only). That is a short list
and not a literature survey; the formula is a direct specialisation of Cassels' formula, and I do not claim it is
new.

## 9. What is not proved, not checked, not done

- T1 to T4 are quoted. The assignment in T1 rests on z13's reading of FSS §3 and Theorem 5.2 and on z12's
  derivation; Cassels 1998 was not opened by anyone.
- "`S′` is the image of the isogeny Selmer group" and "`Θ` is Fisher's `Θ_1`" are z13's checks, not written out.
- Outside H2 nothing is proved; `S′` and `Θ` held there on 16 of 16 curves, unexplained.
- Nothing is said about classes `a` with first component not 1, or about the mixed curve.
- Sections 6 and 7 are observations on samples.
- This revision was checked by its author only (every step of section 3 and 4 was redone while rewriting; the
  2-torsion images, the five 2-adic cases of Lemma 2(b), the thresholds of (iii), (iv) and the four exclusions of
  (v) were recomputed by hand). It has not been read by a reviewer or by a person.
