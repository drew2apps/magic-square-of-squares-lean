# Law (b) in all cases, the shape laws at odd primes, and a family theorem (27 November 2026)

Written by an AI model, not read by a person. Tier D until reviewed. No census count changes. "Proved" below means:
written out step by step here, on the dependencies named in each statement, and checked by nobody else.

Notation: coprime `m > n > 0`; `A = m² − n²`, `B = 2mn`, `C = m² + n²`; `E_08: y² = x(x − A²)(x − C²)`, classes
`(b_r, b_m, b_*)` at the roots `0, A², C²`. Tuples `(d0, d8, dL, dU)` of squarefree positive integers, with
`γ0 = mv + inu`, `γ8 = nv − imu`, `γL = (m+n)(u−v) + i(m−n)(u+v)`, `γU = (m−n)(u−v) + i(m+n)(u+v)`.
"Locally soluble at p": there is a primitive `(u, v) ∈ ℤ_p²` with every `d_j·γ_j(u, v)` a square in `ℚ_p ⊗ ℚ(i)`
(the definition of `tuple_descent.py`; review z16, Task 2 (3)). `δ08 = sqf(mn·d0·d8)`, `δLU = sqf((m² − n²)·dL·dU)`.
Shapes: S1 `(δ08, δLU) = (sqf(2mn), 1)`, S2 `(1, sqf(2(m² − n²)))`, and `(1, 1)`.
H2 (for the ratio): `4 | mn` or `m ≡ ±n (mod 8)`.

## 1. Law (b)

**Lemma 3 (the 2-adic image when H2 fails).** Let `mn ≡ 2 (mod 4)`, so `A` is odd and `C² − A² = B² = 16w²` with
`w = mn/2` odd. The image of `E_08(ℚ_2)` in `(ℚ_2^×/□)³` is exactly

    { (a, b, ab) : a ∈ {1, 5}, b ∈ {1, 3, 5, 7} }      (8 classes; all components are units).

In particular the classes with `b_r = 1` in the image are `(1, γ, γ)` with `γ` an odd unit, and no `(1, 2γ, 2γ)`.

*Proof.* Three points. (i) `x = 0`: class `(A²C², −A², −C²) = (1, −1, −1)`. (ii) `x = A² + 16c` with
`c ≡ 20 + w² (mod 32)`: `x ≡ 1 (mod 8)` is a square; `c ≡ 5 (mod 8)` (as `w² ≡ 1 mod 8`), so `x − A² = 16c ∈ 5·□`;
`x − C² = 16(c − w²)` with `c − w² ≡ 20 (mod 32)`, i.e. `4·(5 mod 8)`, so `x − C² ∈ 5·□`. The product is a square, so
this is a point, of class `(1, 5, 5)`. (iii) `x = A² + 4`: `x ≡ 5 (mod 8)`; `x − A² = 4`; `x − C² = 4(1 − 4w²)` with
`1 − 4w² ≡ 5 (mod 8)`. Class `(5, 1, 5)`. The three classes are independent and generate the 8 classes displayed;
`|E(ℚ_2)/2E(ℚ_2)| = 2·|E(ℚ_2)[2]| = 8`, so the image is that group. ∎
(Direct check that no `(1, 2γ, 2γ)` occurs, without the count: let `x = u²`. If `v₂(u) ≠ 0`, `u² − A²` has even
valuation. If `u` is odd, `u² − A² = 8s` and `u² − C² = 8(s − 2w²)`: `s` odd is impossible because
`s(s − 2w²) ≡ 1 − 2s ≡ 3, 7 (mod 8)`; so `s = 2c`, `u² − A² = 16c`, `u² − C² = 16(c − w²)`, and either `c` is odd or
`c − w²` is a unit and then `v₂(c)` is even. So `x − A²` always has even valuation.)

**Theorem 1 (law (b), all cases).** Let `C` be a non-square.
(a) If `m, n` have opposite parity: `(1, 2mn, 2mn) ∈ Sel²(E_08)` if and only if no prime `≡ 5 (mod 8)` divides
`m² − n²`. (b) If `m, n` are both odd, `(1, 2mn, 2mn) ∉ Sel²(E_08)`.

*Proof.* Review z16 proved (a) for `4 | mn`, and (b). Its argument at the odd primes and at ∞ does not use `4 | mn`
(odd `p | B`: note2 Lemma 1, all four `(1, γ, γ)` are in the image; odd `p | A`: Lemma 2, needs `β = sqf(2mn) ≡ ±2n²`
to be `±□`, i.e. `p ≢ 5 (mod 8)`, and then the class is a torsion image; `p | C`: `2mn ≡ ((1 + ι)n)²`; good primes:
`β` is a unit; ∞: `β > 0`). For `mn ≡ 2 (mod 4)`: `2mn = 4·(mn/2)`, so `β` is odd, and by Lemma 3 `(1, β, β)` is in the
2-adic image for every odd `β`. So the 2-adic condition is empty and (a) follows.
(b), from the review, in one line: for `m, n` odd the curve is that of the halved triple with `A′ = (m² − n²)/2 ≡ 0
(mod 4)`, and Lemma 2 at 2 needs `±β ∈ □_2`, impossible because `v₂(sqf(2mn)) = 1`. ∎
Depends on: note2 Lemmas 1, 2; the sizes of the local images; nothing else (no pairing).

**Two remarks.** (1) `mn ≡ 2 (mod 4)` gives `C ≡ 5 (mod 8)`, so some prime `≡ 5 (mod 8)` divides `C` to an odd power:
these ratios are excluded for the five-form problem by `G1Primes.lean` and have no 2-adic point of the four-form
problem. So this case of law (b) is a statement about the curve only. (2) Review z13 found that note2's description
`S′` of `{b ∈ Sel² : b_r = 1}` "still agreed, unexplained" outside H2. Reason: outside H2 the curve is `E_08` of a
ratio with `mn ≡ 2 (mod 4)` (for `m, n` odd, `m ≢ ±n mod 8`, `E_LU` is `E_08` of the partner `((m+n)/2, (m−n)/2)`).
By Lemma 3 a class `(1, β, β)` is in the 2-adic image iff `β` is odd. And `S′` has no even element: if
`β = ±2β′`, `β′ | mn/2` odd, were `±□` at every `p | C` (all `≡ 1 mod 4`, so a square there), the Jacobi symbol
`(β/C)` would be 1; but `(−1/C) = 1`, `(2/C) = −1` (`C ≡ 5 mod 8`), `(q/C) = (C/q) = 1` for odd `q | mn` (`C` is a
square modulo `q`). So `S′ = {b ∈ Sel² : b_r = 1}` holds outside H2 as well (proved; given Lemmas 1 to 3).
Formula (2)/(3) for the pairing is not claimed there.

## 2. Theorem A: shape laws at odd primes (elementary, no curve, no pairing)

**Theorem A.** Let the tuple be locally soluble at an odd prime `p`.
- (a1) If `v_p(mn)` is odd and `v_p(d0·d8)` is odd, then `p ≡ ±1 (mod 8)`.
- (a2) If `v_p(m² − n²)` is odd and `v_p(dL·dU)` is odd, then `p ≡ ±1 (mod 8)`.
- (b1) If `p | m² − n²`, then `d0·d8` is `±` a square in `ℚ_p`.
- (b2) If `p | mn`, then `dL·dU` is `±` a square in `ℚ_p`.

*Proof.* Write `w` for the valuation of `ℚ_p(i)` when `p ≡ 3 (mod 4)`; when `p ≡ 1 (mod 4)` fix `ι² = −1` in `ℤ_p`
and use the two components `i ↦ ±ι`. `d·γ` a square gives: `v_p(d) ≡ w(γ)` (inert), resp. `d ≡` each component of
`γ` modulo squares of `ℚ_p` (split). Each `F_j = N(γ_j)` is a square in `ℚ_p`.
(a1) Say `p | m`. If `u, v` are both units, `γ0 = mv + inu` and `γ8 = nv − imu` are units (inert: the part `nu`,
resp. `nv`, is a unit; split: both components are `≡ ±ιnu`, resp. `≡ nv`), so `v_p(d0)`, `v_p(d8)` are even. Hence
`p | u` or `p | v`, and then `L = (m+n)²(u−v)² + (m−n)²(u+v)² ≡ 2n²v²` or `2n²u² (mod p)`, a unit square: 2 is a
square modulo `p`. The same with `m, n` exchanged if `p | n`.
(a2) Say `p | m − n` (the case `p | m + n` exchanges `γL, γU`). If `u ≢ v`, `γL` is a unit (its part `(m+n)(u−v)`);
if `u ≢ −v`, `γU` is a unit. So `u ≡ ±v (mod p)`, both units, and `F0 = m²v² + n²u² ≡ 2n²v²`: 2 is a square mod `p`.
(b1) Inert: `m, n` are units and `(u, v)` is primitive, so `w(γ0) = w(γ8) = 0` and `v_p(d0 d8)` is even; every unit
is `±□`. Split, `p | m − n`: components `γ0 ≡ (n(v + ιu), n(v − ιu))`, `γ8 ≡ (n(v − ιu), n(v + ιu))`; one of `v ± ιu`
is a unit, and that component gives `d0 ≡ d8`. Split, `p | m + n`: `γ0 ≡ (ιn(u + ιv), −ιn(u − ιv))`,
`γ8 ≡ (ιn(u − ιv), −ιn(u + ιv))`; a unit one gives `d0·d8 ≡ −1 ≡ □`.
(b2) `p | m`: `γL ≡ n(1 − i)(u − iv)`, `γU ≡ −n(1 − i)(u − iv) (mod p)`; `p | n`: `γL ≡ γU ≡ m(1 + i)(u + iv)`.
Inert: `u ± iv ≢ 0`, valuations 0. Split: a unit component gives `dL·dU ≡ ∓1·□ = □`. ∎
Depends on: the definition of local solubility only.

**Corollaries (law (a) of EXPLORATION_5, now proved at the odd primes).** A tuple locally soluble at every odd prime has
- shape S1 only if every odd prime of `m² − n²` is `±1 (mod 8)`, or `3 (mod 8)` to an even power
  ((b1): `d0·d8 ∈ 2·□`, so no prime `≡ 5 mod 8`; (a2) with `δLU = 1`);
- shape S2 only if the same holds for `mn` ((b2), (a1));
- shape `(1, 1)` only if every odd prime of odd exponent in `mn(m² − n²)` is `±1 (mod 8)` ((a1), (a2)).
With Theorem 1 and the class map (tuple ↦ `(1, δ08, δ08)` on `E_08`; partner symmetry for `E_LU`): S1 needs opposite
parity, S2 needs `m, n` both odd. **So no tuple of ghost shape is everywhere locally soluble when `m, n` have opposite
parity and a prime `≡ ±3 (mod 8)` divides `m² − n²` to an odd power or a prime `≡ 5 (mod 8)` divides it at all; nor when
`m, n` are odd and the same holds for `mn`.** The set of ratios allowed for a ghost shape has density 0 (the usual count of integers whose prime factors lie in
prescribed residue classes; not written out here).

## 3. Theorem F: a family where no tuple survives `E_08` (or `E_LU`)

`S′` and `Θ` as in note2 §3, formula (3), on `E_08` and on `E_LU` (halved triple when `m, n` are odd).

**Theorem F.** Let the ratio satisfy H2 and one of
- F08: the radical of `Θ` on `S′(E_08)` is `{±1}`, and some odd prime `p ≡ ±3 (mod 8)` has `v_p(mn)` odd;
- FLU: the radical of `Θ` on `S′(E_LU)` is `{±1}`, and some odd prime `p ≡ ±3 (mod 8)` has `v_p(m² − n²)` odd.

Then every tuple that is locally soluble at `p` and whose class lies in `Sel²` of the curve is killed on that curve
by a class with first component 1. In particular `F0, F8, L, U` are not simultaneously nonzero rational squares: no
solution of the four-form problem, hence none of the five-form problem, has this ratio.

*Proof (F08).* The tuple's class on `E_08` is `(1, δ, δ)`, `δ = δ08 > 0`, in `S′` (note2 §3). If no `β ∈ S′` kills
it, `Θ(δ, β) = 1` for all `β`, so `δ` is in the radical, `δ = 1`, `d0·d8 ∈ mn·□`, `v_p(d0 d8)` is odd, and (a1) gives
`p ≡ ±1 (mod 8)`. A rational solution gives a tuple (Lemma S1) soluble everywhere, whose class is that of a
rational point and pairs trivially with all of `Sel²`. FLU: the class on `E_LU` is a torsion class times
`(1, δLU, δLU)`; same argument with (a2). ∎
Depends on: note2 formula (3) and `S′` (tier C: Cassels' theorem, FSS 2010, H2), the class map of the pairing notes,
Theorem A. **Pairing-free case:** if `S′ = {±1}` (the matrix over `𝔽_2` of the Legendre symbols `(q/p)`, columns the primes `q | B`,
rows the primes `p | AC` with `p ≡ 1 mod 4`, plus the two 2-adic rows "`v₂(β)`" and "`β ≡ ±3 mod 8`" when `A` is
even, has full column rank), then the radical is `{±1}`
with nothing to compute, and the statement needs only Lemmas 1 to 3, Theorem A and the class map: no Cassels, no H2.

**What it covers, counts** (`shapes_family.py`; "tier A" = the 484 classes or a prime `≡ 5 mod 8` to an odd power in `C`):

| population | ratios | F08 | FLU | either | either, not tier A |
|---|---|---|---|---|---|
| 3,000 random non-degenerate, `m ≤ 5000` (1,592 with H2) | 3,000 | 406 | 463 | 725 | 0 (only 2 of the 3,000 pass tier A) |
| all non-degenerate `m ≤ 2000` passing both tier-A tests | 548 | 56 | 38 | 89 | 89 |
| class-keeping four-form ratios `m ≤ 15000` | 9,736 | 1,544 | 1,401 | 2,625 | 121 (of 680) |
| the 937 with residual tuples | 937 | 117 | 66 | 177 | 19 (of 71) |
| degenerate ratios `m ≤ 3000` (must be 0) | 910 | 0 | 0 | 0 | |

`S′ = {±1}` (pairing-free case): 247 + 347 hits in the sample, 9 + 12 among the 548, 495 + 707 among the 9,736, none
among the 937. Conclusion checked: at the 177 family ratios of the 937, all 1,204 residual tuples are killed on the
named curve in EXPLORATION_4's tables (876 on `E_08` under F08, 348 on `E_LU` under FLU; none has `δ = 1` there);
a live run of the repository's residual code and pairing engine on 10 of the 19 (38 tuples) agrees. No full count
for `m ≤ 5000` or `15000` was made (the radical was not computed for all 7.6 million ratios).

## 4. What is not proved, and the obstruction

- Theorem F is not a congruence family: its radical hypothesis is a rank condition on a symbol matrix. No explicit
  infinite subfamily was derived (a Chebotarev argument for, say, `n = 4`, `m` prime is missing); "infinite" and
  "positive density" are not proved, only the sample frequency (about 24% of ratios, 46% of those with H2).
- For the magic square the gain over tier A is small: 89 of the 548 ratios `m ≤ 2000` that pass tier A.
- Where the radical is larger than `±1` (about two thirds of ratios per curve) nothing is decided. Tuples of shape
  `(1, 1)` are residual at (11431,800) and its partner (12231,10631) (32 each); they are torsion classes on both
  curves and die only on the mixed curves, for which there is no closed formula. Missing lemma: the pairing on the
  mixed curves for classes `(2, κ·d_j·d_k)`, or a description of the radical of `Θ` (which of `±1`, ghost class, others).
- The `3 (mod 8)`, even exponent, case in the corollaries is allowed by Theorem A and occurs in the data.
- The 2-adic and real conditions on tuples were not analysed by hand; (a1) to (b2) are statements at odd primes.
- Sharpest conjecture left open: every tuple that survives all six pair curves has ghost shape (18 of 18 known);
  with Theorem A this would confine survivors to a set of ratios of density 0.
