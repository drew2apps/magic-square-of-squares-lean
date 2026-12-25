Written with Claude (an AI model)

# PROOF_G (bm_r3): a Hilbert-reciprocity proof of the sign −1 theorem through beta_d and Gamma_d — what is proved, and the three remaining lemmas

Agent PROOF_G, research session bm_r3, 24 December 2026 (UTC). Tier D: AI-written arguments and AI-run computations,
not reviewed, not read by a person. Nothing was posted, pushed or sent; no network. Python 3.9 standard library,
`python3 -I`, one core at `nice -n 10`. Everything I wrote is in this folder; `bm_r3/code/surf.py` and `loc.py` were
imported read-only. No novelty is claimed. Labels: **proved** = a complete hand argument written here (unreviewed);
**argued** = hand argument with a step not written out in full; **computed** = a run in this folder or on record;
**gap** = not proved, with the exact lemma stated.

Notation (bm_r3/code/surf.py, REPORT 1.1): `T = pi tau0^2 = s1 + i s2`, `S = pi sigma0^2 = t1 + i t2`, `A = t1 + t2`,
`B = t1 - t2`, `Z3 = A s1 + i B s2 = t1 T + t2 Tbar`, `Z4 = B s1 + i A s2 = t1 T - t2 Tbar`, `X_j + i Y_j = Z_j`,
`F_j = y_j^2`, `M = k N(tau0) N(sigma0)`, `y34 = y3 y4`, `Z34 = Z3 Z4 = X34 + i Y34`, and on X^(d):
`w34^2 = 2d(y34 + X34)`. `[c]` is the additive Hilbert symbol (0 = +1, 1 = −1). k squarefree, every prime of k is
1 mod 8; `pi = a0 + b0 i`, `a0` odd, `4 | b0`, `N(pi) = k`. `flag(pi) = [a0 = ±3 mod 8] + [b0 = 4 mod 8] (mod 2)`.

## 0. Status table

| # | step | status |
|---|---|---|
| S1 | Reduction: if every place-wise invariant of Gamma'_d and of beta_d is constant on `U^(d)(Q_v)` (the open set where every symbol entry is non-zero), with totals [(2d/k)_4 = −1] and [(d/k)_4 = −1], then sign −1 gives W_k(Q) = ∅. No smooth compactification and no Cassels–Tate input are needed. | **proved** (§1) |
| S2 | Identities I0–I7 (incl. `d(y3 + X3)(y4 + X4) = eta^2`, `eta` in Q(X^(d))) | **proved** by hand; **computed** exactly mod a 31-digit prime, 9,000 points (`ident.out`) |
| S3 | `Gamma_d = Gamma'_d + (d, −1)` with `Gamma'_d = (2k, y3) + (d s1, y3(y3 + X3)) + (s2, y3(y3 + Y3)) + (k, w34)`. The constant `(d, −1)` is exactly WILD_C's d-rule at 2 and at q \| d | **proved** (§3); pointwise check on every sampled point, 0 failures |
| S4 | (i), codimension 1: Gamma'_d has trivial residue along every prime divisor of X^(d) where an entry has odd valuation (base, corner `y3 = 0`, `y3 + X3 = 0`, `y3 + Y3 = 0`, `w34 = 0`, `N(sigma0) = 0`) | **proved** (§5); the corner identity also **computed** over F_P (40 (k, d, P), all points, with a working control) |
| S5 | (i), exceptional divisors over the singular points of X^(d) on the support | **gap** (lemma L_sing, §5.3); REV_G1 did this for Gamma1 on X^(1) only |
| S6 | `c_inf = 0` on every real point of U | **proved** (§4.1) |
| S7 | `p \| k`: `inv_p Gamma'_d = [p = 9 mod 16] + [(d/p)_4 = −1]` at **every** point of `U^(d)(Q_p)` (incl. p \| N(tau0) N(sigma0)); also `p ∤ d`, `d ∈ Q_p*^2` | **proved** (§4.2) |
| S8 | `p = 2`: `inv_2 Gamma'_d(P) = inv_2 Gamma1(P')` with P' a point of X^(1)(Q_2); so `c_2(Gamma'_d) = c_2(Gamma1 on X^(1))` | **proved** (§4.3) given lawq's lemma (a) (argued there; re-derived in outline here) |
| S9 | `c_2(Gamma1 on X^(1))` constant and `= flag(pi)` | **gap** (lemma L_2); WILD_C: depends only on [pi] (argued); computed on 12 k (WILD_C), 271 + 8 k (REV_G1, full grid mod 2^6 at 977, 617) |
| S10 | good `p ∤ 2kd`: `inv_p Gamma'_d = 0` at every point whose reduction is not one of the 25 corner points (tau-form root) x (sigma-form root) | **proved** (§4.4) |
| S11 | good `p`, points reducing to a corner point | **gap** (lemma L_good, §4.4); computed (deep corner runs, §6) |
| S12 | `q \| d`: `inv_q Gamma'_d = 0` | **gap** (lemma L_d, §4.5); computed on 8 (WILD_C) + 4 blind (k, d) (q = 7, 23, 41, 47) |
| S13 | Total of Gamma'_d (= of Gamma_d) is [(2d/k)_4 = −1] for every admissible k, prime or composite | **proved** from S6–S12 (§4.6) (so: proved modulo L_2, L_good, L_d) |
| S14 | beta_d: constancy and total [(d/k)_4 = −1] | **argued** in lawq 2.1–2.3 / wildE §2 (tier D, cited, not re-proved here) |
| S15 | Conclusion: sign −1 ⇒ `X^(d)(A)^{<beta_d, Gamma_d>} = ∅` for every d ⇒ W_k(Q) = ∅, by Hilbert reciprocity only | **proved modulo L_2, L_good, L_d and S14** |

Blind test of S3/S7/S8 (predictions in `predictions.txt`, written before the runs) and deep corner runs: §6.

## 1. The reduction (S1, proved)

Let `U^(d) ⊂ X^(d)` be the open subset where `s1 s2 y3 (y3 + X3)(y3 + Y3)(y4 + X4) w34 N(tau0) ≠ 0`. All entries are
homogeneous of even degree in `(r, s)` and in `(u, v)`, so each symbol is a well-defined element of `Br Q(X^(d))`
evaluated at points of U, independent of the homogeneous coordinates.

**Rational points lie in U** (proved). For `P ∈ W_k(Q)`: `s1 s2 t1 t2 ≠ 0` (else `k` is a square, lawq §1); `A, B ≠ 0`
(`t1 = ±t2` gives `N(S) = 2 t1^2 = k N(sigma0)^2`, impossible); `F3 = (A s1)^2 + (B s2)^2 > 0`, so `y3 ≠ 0`;
`(y3 + X3)(y3 − X3) = Y3^2 = (B s2)^2 ≠ 0`, `(y3 + Y3)(y3 − Y3) = (A s1)^2 ≠ 0`, `(y4 + X4)(y4 − X4) = (A s2)^2 ≠ 0`;
`(y34 + X34)(y34 − X34) = Y34^2 = (2 N(S) s1 s2)^2 ≠ 0` (I5), so `w34 ≠ 0`; `N(tau0) > 0`.

**W_k(Q) is the union of the images of X^(d)(Q)** over squarefree `d > 0` (proved): for a rational point,
`z = Z3 Z4 ∈ K*` has `N(z) = (y3 y4)^2`; Hilbert 90 gives `z / (y3 y4) = w / wbar`, so `z = (y3 y4 / N(w)) w^2`,
i.e. `z ∈ d K*^2` for a rational `d`, defined up to `Q* ∩ K*^2 = ±Q*^2`; then `w34 = ±sqrt(2d(y34 + X34))` is rational
for one choice of sign of `y4` (I3/I7 below; on X^(d) one of `2d(±y34 + X34)` is a square, `X^(d) ≅ X^(−d)` by
`y4 -> −y4`).

**Reciprocity.** If `b ∈ Br Q(X^(d))` is a sum of quaternion symbols with entries regular and non-zero on U, then for
`P ∈ U(Q)` each symbol is a quaternion algebra over Q and `Σ_v inv_v b(P) = 0` (Hilbert reciprocity). So if
`inv_v b` is constant, `= c_v(b)`, on `U(Q_v)` for every `v` (with `c_v = 0` for almost all `v`) and `Σ c_v(b) = 1`,
then `U(Q) = X^(d)(Q) = ∅`. Apply this to `b = Gamma'_d` and `b = beta_d`: with totals `[(2d/k)_4 = −1]` and
`[(d/k)_4 = −1]` (S13, S14), and `(2d/k)_4 (d/k)_4 = (2/k)_4 (d/k)_4^2 = (2/k)_4`, sign −1 forces one total to be 1. If
`X^(d)(Q_v) = ∅` for some `v` there is nothing to prove. Equivalently, the single class `Gamma'_d + beta_d` has total
`[(2/k)_4 = −1]` for every d. Note `(d/k)_4` is defined whenever `X^(d)(Q_p) ≠ ∅` for `p | k` (S7 gives `d ∈ Q_p*^2`).

Nothing here uses a smooth compactification: constancy on `U(Q_v)` is all that is needed. Unramifiedness (i) is what
makes the constancy expected, and by Harari's formal lemma a class ramified along a divisor would take both values at
infinitely many places; so (i) and (ii) stand or fall together, but only (ii) enters the proof.

## 2. Identities (S2; proved by hand, checked exactly in `ident.py` -> `ident.out`)

On X^(d) (all valid over the function field; `N` = norm from K = Q(i)):

- **I0** `N(T) = k N(tau0)^2`, `N(S) = k N(sigma0)^2`.
- **I1** `F3 + F4 = (A^2 + B^2)(s1^2 + s2^2) = 2 N(S) N(T) = 2 M^2`.
- **I2** `2(y + X)(y + Y) = (X + Y + y)^2` whenever `y^2 = X^2 + Y^2`.
- **I4** `N(y3 + Z3) = 2 y3 (y3 + X3)`, `N(y3 − i Z3) = 2 y3 (y3 + Y3)`, `N(y34 + Z34) = 2 y34 (y34 + X34)`; and
  `(y + Z)^2 = 2 Z (y + X)` for `y^2 = N(Z)`. So `y3(y3 + X3)`, `y3(y3 + Y3)` are norms from K(X).
- **I5** `X34 = AB (s1^2 − s2^2)`, `Y34 = 2 N(S) s1 s2`; `Z4 Zbar3 = AB N(T) + 4 i t1 t2 s1 s2`.
- **I3** `zeta = (y34 + Z34)/w34` has `zeta^2 = Z34/d` and `N(zeta) = y34/d`. Put
  `eta = (y3 + Z3)(y4 + Z4) w34 / (2 (y34 + Z34))`. Then `eta^2 = d (y3 + X3)(y4 + X4)` (from I4 for j = 3, 4 and
  `zeta^2 = Z34/d`) and **`eta` is real**: `eta / etabar = (Z3/y3)(Z4/y4)(y34/Z34) = 1`, using
  `(y + Z)/(y + Zbar) = Z/y`. Hence **`d (y3 + X3)(y4 + X4) ∈ Q(X^(d))*^2`**.
- **I6** `w' := 2 d Y34 / w34` satisfies `w'^2 = 2d(y34 − X34)`.
- **I7** `xi = zeta Zbar3 / y3` has `xi^2 = Z4 Zbar3 / d`, `N(xi) = y34/d`, hence
  `2d(y34 + k N(tau0)^2 AB) = (2 d Re xi)^2`: on X^(d), `2d(y3 y4 + k N(tau0)^2 AB)` is a square (the sign is forced,
  by `N(xi) = N(zeta)`; observed `+` at 9,000/9,000 points).

`ident.out`: 6 (k, d) (incl. composite 1513 and d = 119), 1,500 F_P-points each, `P = 10^30 + 57`: 0 failures.

## 3. The reduced class (S3, proved)

By I3, `(d, y4 + X4) = (d, d (y3 + X3)) = (d, −1) + (d, y3 + X3)` in `Br Q(X^(d))`. Hence

`Gamma_d = Gamma1 + (d, y3) + (d, y4 + X4) + (k, w34) = Gamma'_d + (d, −1)`,

`Gamma'_d := Gamma1 + (d, y3 (y3 + X3)) + (k, w34) = (2k, y3) + (d s1, y3 (y3 + X3)) + (s2, y3 (y3 + Y3)) + (k, w34)`.

`(d, −1)` is a constant algebra with total 0. For `d` whose primes are all `±1 mod 8`: `(d, −1)_2 = [d = 7 mod 8]`,
`(d, −1)_q = [q = 3 mod 4] = [q = 7 mod 8]`, all other places 0. **This is exactly WILD_C's empirical d-rule at 2 and
at q | d** ("c_2 flips iff d = 7 mod 8, c_q = [q = 7 mod 8]"): it comes from a constant, and it is invisible in the
total. Everything below is about Gamma'_d, whose per-place rule is predicted to be `c_2 = flag(pi)`,
`c_p = [p = 9 mod 16] + [(d/p)_4 = −1]` (p | k), and 0 elsewhere. By I4, `(d, y3(y3 + X3)) = cor_{K/Q}(d, (y3 + Z3)/(1 + i))`.

## 4. Local invariants (ii)

### 4.1 Infinity (S6, proved)
`d, k > 0`. `|X3|, |Y3| <= |y3|`, so `y3 (y3 + X3) >= 0` and `y3 (y3 + Y3) >= 0`. Each of the four symbols of Gamma'_d is
0 at every real point of U; `(d, −1)_inf = 0`. So `c_inf(Gamma'_d) = c_inf(Gamma_d) = 0`.

### 4.2 p | k (S7, proved)

Let `p | k` (so `p = 1 mod 8`; 2, −1, `iota = sqrt(−1)` and `zeta8 = sqrt(iota)` lie in Q_p). Write `x_± ∈ Q_p` for
the images of `x ∈ K ⊗ Q_p` under `i -> ±iota`; `pi_+ pi_- = k`, say `v(pi_+) = 1`, `pi_-` a unit.

*Scaling.* Each entry of Gamma'_d is homogeneous of degree 1 in T (and in S) once `y3, y4, w34` are scaled with them.
For `lambda, mu ∈ Q_p*` the formula satisfies `Gamma'_d(lambda T, mu S, ...) = Gamma'_d(T, S, ...) + (2, mu)`
(term by term: T -> lambda T changes it by `(2k, lambda) + (k, lambda) + (lambda, y3^2 (y3 + X3)(y3 + Y3)) =
(2, lambda) + (lambda, 2) = 0` (I2); S -> mu S by `(2k, mu) + (k, mu) = (2, mu)`, as `s1, s2` do not move), and
`(2, ·)_p = 0`. So the value at a point may be computed with any rescaled
`(T, S)`. Since `(r, s)` is primitive, `min(v(tau_+), v(tau_-)) = 0`; `T_± = pi_± tau_±^2`. If `v(tau_-) = 0` then
`v(T_+) >= 1`, `T_-` a unit (type I); if `v(tau_-) = m >= 1` then `v(T_+) = 1`, `v(T_-) = 2m`, and `T/p` has
`(T/p)_+` a unit, `(T/p)_- ≡ 0` (type II). The same for S. So we may assume: one of `T_±` is a unit `T_u`, the other
`≡ 0 mod p`; one of `S_±` is a unit `S_u`, the other `≡ 0`; and `T_u S_u` is `pi_±^2 (tau_± sigma_±)^2` times `1` or
`k/p`, so `c := S_u T_u / 2` has a fixed square class `(c/p) = ε` (ε = 1 or `(k/p / p)`).

*Reductions mod p* (with `t1 = (S_+ + S_-)/2`, `t2 = (S_+ − S_-)/(2 iota)`, `Z3_+ = t1 T_+ + t2 T_-`,
`Z3_- = t1 T_- + t2 T_+`, `Z4_+ = t1 T_+ − t2 T_-`, `Z4_- = t1 T_- − t2 T_+`): in all four cases
`s1 s2 ≡ ±iota (T_u/2)^2` and `t1 t2 ≡ ±iota (S_u/2)^2` (units, squares), `F3 ≡ t1 t2 T_u^2`, `F4 ≡ −t1 t2 T_u^2`,
`Z34_+ ≡ Z34_- ≡ c^2`. So `y3 ≡ zeta c` with `zeta` a primitive 8th root of unity, `X34 ≡ c^2`, `y34 ≡ ±c^2`.

*Local solubility.* `Z34 ∈ d K_p*^2` means `Z34_± ∈ d Q_p*^2`; `Z34_± ≡ c^2` units, so **`p ∤ d` and `d ∈ Q_p*^2`**
(lawq lemma (b) for X^(d)). Hence `(d s1, ·)_p = (s1, ·)_p`, and `(2k, ·)_p = (k, ·)_p`.

*The terms.* `s1 s2 ∈ Q_p*^2`, so `(s2, x) = (s1, x)` and
`(s1, y3(y3 + X3)) + (s2, y3(y3 + Y3)) = (s1, y3^2 (y3 + X3)(y3 + Y3)) = (s1, 2) = 0` (I2). `y3` is a unit:
`(k, y3)_p = (y3/p) = (zeta/p) ε = (−1)^((p−1)/8) ε` (`zeta^((p−1)/2) = (zeta^4)^((p−1)/8)`).
Branch `y34 ≡ +c^2`: `w34^2 ≡ 4 d c^2`, `(k, w34)_p = (w34/p) = (d/p)_4 ε`.
Branch `y34 ≡ −c^2`: by I6, `w34 = 2 d Y34 / w'`, `w'^2 ≡ −4 d c^2`, `(w'/p) = (d/p)_4 ε` (`(iota/p) = 1`); and
`Y34 = 2 N(S) s1 s2` has odd valuation `v = v(N(S))` and unit part `u_Y = u_k · (square)` (`N(S) = k N(sigma0)^2`,
rescaled by `p^(−2j)`; `u_k = k/p`), so `(k, Y34)_p = (u_k/p)^v (u_Y/p) = (u_k/p)^(v + 1) = 1`. So again `(k, w34)_p = (d/p)_4 ε`.

**Result:** `inv_p Gamma'_d = (−1)^((p−1)/8) ε · (d/p)_4 ε = (−1)^((p−1)/8) (d/p)_4`, i.e.
`c_p(Gamma'_d) = [p = 9 mod 16] + [(d/p)_4 = −1]`, at every point of `U^(d)(Q_p)`. `(d, −1)_p = 0`. (For d = 1 this
is WILD_C's 2.2 computation, now without the restriction `p ∤ N(tau0) N(sigma0)`; it also covers composite k prime by
prime.)

### 4.3 p = 2 (S8 proved given lemma (a); S9 = gap L_2)

`k = 1 mod 8`, so `k ∈ Q_2*^2` and `(2k, y3)_2 = (2, y3)_2`, `(k, w34)_2 = 0`. **Lemma (a)** (lawq 2.2(a), argued
there): at every 2-adic point `Z34 ∈ K_2*^2`; hence `X^(d)(Q_2) ≠ ∅` forces `d ∈ ±Q_2*^2`. (lawq assumes `N(tau0)`
odd; if `N(tau0)` is even, `tau0 = (1 + i) tau'` with `N(tau')` odd, `T = 2i T'`, and `(Z3, Z4) = 2i (Z4', Z3')`, so
`Z34 = −4 Z3' Z4'`: same class. If `N(sigma0)` is even, `S = 2i S'` and `Z34 = −4 conj(Z3' Z4')`: same rational class.)
If `d ∈ Q_2*^2`, `(d s1, ·)_2 = (s1, ·)_2`. If `d ∈ −Q_2*^2`, `(d s1, y3(y3 + X3))_2 = (s1, ·)_2 + (−1, y3(y3 + X3))_2`,
and `y3(y3 + X3)` is a norm from `Q_2(i)` (I4), so the extra term is 0. In both cases
`inv_2 Gamma'_d(P) = inv_2 Gamma1(P)`, and Gamma1 involves only `(tau0, sigma0, y3)`. The set of such triples coming from
`X^(d)(Q_2)` is the set coming from `X^(1)(Q_2)`: both are `{Z34 ∈ K_2*^2}` (up to the sign of `y4`, which Gamma1 does
not see). **So `c_2(Gamma'_d) = c_2(Gamma1 on X^(1))`, if the latter is constant.**

**Lemma L_2 (gap).** For admissible pi, `inv_2 Gamma1` is constant, equal to `flag(pi)`, on the points of
`X^(1)(Q_2)` where `s1 s2 y3 (y3 + X3)(y3 + Y3) ≠ 0` (the entries of Gamma1; the points of `U^(d)(Q_2)` map there).
What is known: WILD_C 2.2 (argued): the 2-adic surface and Gamma1 depend only on the class of pi in `O_2*/O_2*^2` up to
sign, and admissible pi fall into exactly two such orbits, distinguished by the flag; so L_2 is two finite statements
(one surface per orbit), e.g. pi = 31 + 4i (flag 1) and pi = 3 + 52i (flag 0). Computed: REV_G1 complete grid of
P^1(Z/2^6)^2 for 977 and 617 (9,216 cells each, all value 1), 12 k in WILD_C, 279 k in REV_G1; my runs below. What a
proof needs: either an explicit level `n` such that `inv_2` is constant on residue classes mod `2^n` in each of the
finitely many valuation strata near the boundary curves, plus a self-similarity (scaling) argument for the deep
strata, or a smooth proper model over Z_2.

### 4.4 Good primes p ∤ 2kd (S10 proved, S11 = gap L_good)

At such p, 2, k, d are units and `(c, x)_p = (c/p)^{v(x)}` for each constant c. The forms `s1, s2, a, b, N(tau0)` have
discriminants `4k, 4k, 8k, 8k, −4`, so each has distinct roots mod p, and no two share a root (a common root of
`s1, s2` gives `T_+ ≡ T_- ≡ 0`, i.e. `tau ≡ 0`; `s1` and `N(tau0)` would give `pi_± ≡ 0`). The same for the sigma
forms. The special loci of the reduction are therefore: 5 + 5 lines and the corner curves `C3^±: Z3_± = 0`,
`C4^±: Z4_± = 0` (`p = 1 mod 4`; for `p = 3 mod 4`, `Z3 ≡ 0` needs `X3 ≡ Y3 ≡ 0`). **The corner curves meet the lines
and each other only at the 25 corner points** (tau-form root, sigma-form root): `C3 ∩ {s1 = 0} = {s1 = B = 0}`,
`C3 ∩ {s2 = 0} = {s2 = A = 0}`, `C3 ∩ {a = 0} = {a = 0, S = 0}`, `C3 ∩ {N(tau0) = 0} = {T = 0, t2 = 0} ∪ {Tbar = 0,
t1 = 0}`, the sigma-lines likewise, `C3 ∩ C4` and `C3 ∩ Cbar4` at `{T = 0, t2 = 0}, {a = 0, S = 0}, ...`,
`C3 ∩ Cbar3 = {s1 = B = 0} ∪ {s2 = A = 0}` (all by the formulas of I5 and `Z3 ± Z4 = 2 t1 T, 2 t2 Tbar`; argued: I did
not prove that `C3` mod p has no other singular point, REV_G1 states `Z3` is smooth over Qbar).

**Proved: `inv_p Gamma'_d(P) = 0` if the reduction of P is not a corner point.** Cases (v = valuation):
- reduction off every special locus: all entries are units (each of `y3 ± X3`, `y3 ± Y3`, `y34 ± X34` is integral with
  unit product `Y3^2`, `X3^2`, `Y34^2`); 0.
- generic point of `s1 = 0`, `v(s1) = m`: `y3 ≡ ε B s2`, `y4 ≡ ε' A s2 (mod p^m)`; `y3(y3 + X3) ≡ (B s2)^2` unit
  square, so `(d s1, ·) = 0`; `v(y3(y3 + Y3)) ∈ {0, 2m}`, `s2` a unit: 0; `w34` has `v ∈ {0, m}` (branch
  `y34 ≡ −X34`: `v(y34 + X34) = 2 v(Y34) = 2m`); `(k/p) = 1` since `s2^2 ≡ k N(tau0)^2 (mod p)`: 0. Total 0.
  `s2 = 0`, `A = 0`, `B = 0` alike (the vanishing `y3 ± X3`, `y3 ± Y3` have even valuation `2m`; on the s-lines k is a
  square mod p).
- generic point of `N(sigma0) = 0` (`p = 1 mod 4`, `sigma_+ ≡ 0`, `v = m`): `v(Y34) = 2m`, so `v(w34) ∈ {0, 2m}`;
  other entries units: 0. `a, b, N(tau0), t1, t2` lines: all entries units: 0.
- generic point of `C3^+` (`p = 1 mod 4`, `v(Z3_+) = 2n` even since `F3 = Z3_+ Z3_-` is a square and `Z3_-` a unit):
  `F4 = 2M^2 − F3 ≡ 2M^2` is a square and M a unit, so **(2/p) = 1**; `Z34_+ = y3^2 Z4_+/Z3_- ∈ d Q_p*^2` gives
  `(Z4_+ Z3_- / p) = (d/p)`, and `Z4_+ Z3_- ≡ 2k N(tau0)^2 AB` (I5 with `A s1 ≡ −iota B s2`); `s1 s2 ≡ −iota AB (s2/A)^2`.
  Entries other than `y3` are units (`w34^2 ≡ d Z3_- Z4_-`), so
  `inv = n [2 k d s1 s2] = n [(2/p)(iota/p)(k/p)(d/p)(AB/p)] = n [(2/p)^2 (iota/p)] = 0` (`(iota/p) = 1` as
  `p = 1 mod 8`). This is the p-adic form of the residue identity of §5.2.
- `C3^- `, `C4^±`: the same, resp. trivial (`y4` enters only through `y34` in `w34`, which stays a unit there).

**Lemma L_good (gap).** For good p, `inv_p Gamma'_d = 0` at points of `U^(d)(Q_p)` reducing to one of the 25 corner
points. These are the images of the exceptional curves of §5.3; the naive class `Gamma1 + (d, y3)` fails exactly here
(WILD_C item 4: good `p = 5 mod 8` with `(d/p) = (k/p) = −1`; my deep runs reproduce it, §6). A proof is a finite case
analysis (25 corner types x valuation patterns `(v(tau-form), v(sigma-form))`, with the corner curves through some of
them); I did not complete it. Computed: §6.

### 4.5 q | d (S12 = gap L_d)

Here `inv_q Gamma'_d = 0` is predicted (WILD_C's `c_q = [q = 7 mod 8]` is the constant `(d, −1)`, §3). If
`(2/q) = (k/q) = 1` (forced by local solubility for the d in Theorem R's range: lawq (d) and wildE "(k, d) = 0"), then
`(2k, ·)_q = (k, ·)_q = 0` and `inv_q Gamma'_d = (d s1, y3(y3 + X3))_q + (s2, y3(y3 + Y3))_q`, both second entries norms
from K (I4). For `q = 7 mod 8` (inert), the cover forces exactly one of `Z3, Z4` to have odd valuation and the other to
be a unit (both divisible by q would give `q | t1 T, t2 Tbar`, so `q | S` or `q | T`), so `Z3 ≡ 0` happens only over
`{s1 ≡ B ≡ 0}` or `{s2 ≡ A ≡ 0}`: every q-adic point with `v(Z3)` odd sits over a corner point. **Lemma L_d (gap):**
`(d s1, N z3)_q + (s2, N z3')_q = 0` at every point of `U^(d)(Q_q)`, for `q | d`, where `z3 = (y3 + Z3)/(1 + i)`,
`z3' = (y3 − i Z3)/(1 + i)`. Not proved; computed on 8 (k, d) of WILD_C (through `Gamma_d = Gamma'_d + (d, −1)`) and
the blind pairs of §6.

### 4.6 Total (S13)

With S6–S12: `Σ_v c_v(Gamma'_d) = flag(pi) + Σ_{p|k} [p = 9 mod 16] + Σ_{p|k} [(d/p)_4 = −1]`. On admissible pi, `pi mod 8`
lies in `{1, 3, 5, 7} x {0, 4 i}`, multiplication is componentwise (`b b' ≡ 0 mod 16`), so `flag` is a homomorphism and
`[p_j = 9 mod 16] = [a_j = ±3 mod 8]` (`p_j = a_j^2 + b_j^2 ≡ a_j^2 mod 16`). Hence
`flag(pi) + Σ_j [p_j = 9 mod 16] = Σ_j [b_j = 4 mod 8] = Σ_j [(2/p_j)_4 = −1]` (Gauss: `(2/p)_4 = 1` iff `8 | b`), and
**total(Gamma'_d) = total(Gamma_d) = [(2d/k)_4 = −1]** for every admissible k, prime or composite (proved modulo L_2,
L_good, L_d).

## 5. Unramifiedness (i)

### 5.1 Base divisors (proved)
Residue of `(f, g)` along a divisor: `(−1)^{v(f) v(g)} f^{v(g)} / g^{v(f)}` restricted. Entries of Gamma'_d with odd
valuation along a base divisor, on X^(d) (unramified over the base along these lines, all `F_j`, `Z34` non-zero there):
- `s1 = 0`: `X3 = 0`, so `y3(y3 + X3) = y3^2`: the second term has square residue. `y3 = ε B s2`; on the branch
  `ε = −1`, `v(y3 + Y3) = 2`: even. `w34`: `v = 1` on the branch `y34 = −X34` (`v(Y34) = 1`), residue `k`, and
  `k = (s2 / N(tau0))^2` on `s1 = 0`: a square. Trivial.
- `s2 = 0`: `(s2, y3^2) = 0`; `v(y3 + X3) ∈ {0, 2}`; `w34` as for `s1` with `k = (s1/N(tau0))^2`. Trivial.
- `A = 0`: `(d s1, y3^2) = 0`, `v(y3 + Y3) ∈ {0, 2}`; `B = 0`: `(s2, y3^2) = 0`, `v(y3 + X3) ∈ {0, 2}`. Trivial.
- `N(sigma0) = 0`: `v(N(S)) = 2`, `v(Y34) = 2`, `v(w34) ∈ {0, 2}`; `F3 = −2i t2^2 ab ≠ 0` on `S = 0`. Trivial.
- `a, b, N(tau0), t1, t2 = 0`: every entry is a unit. Trivial.

### 5.2 Corner and other divisors (proved; computed check)
- `y3 = 0` (over `F3 = 0`; over K the components `D3 = {Z3 = 0}` and its conjugate): `v(y3) = 1`, all other entries
  units (`y3 + X3 -> X3`, `y3 + Y3 -> Y3`, `w34^2 -> 2d X34`, `X34 ≠ 0` on D3), residue `2k · d s1 · s2`. On D3:
  `A s1 = −i B s2`, so `s1 s2 ≡ i AB`; I7 at `y3 = 0` gives `2 d k AB ∈ κ*^2` (`N(tau0)` is a unit on D3);
  `F4 = 2M^2` (I1) gives `sqrt 2 = y4/M ∈ κ`, hence `i = ((1 + i)/sqrt 2)^2 ∈ κ*^2`. So `2kd s1 s2 ≡ i · 2dkAB ≡ 1`.
  (Gamma1 alone has residue `2k s1 s2 ≡ d`: WILD_C 2.1.) **Computed** (`resid_corner.out`): 5 (k, d) x 8 primes
  `P ≡ 1 mod 8`, 811–1255 F_P-points of D3+ on X^(d) each: `F4 = 2M^2`, `X34 ≠ 0`, `2kd s1 s2` a square at every point;
  control `(2k s1 s2 / P) = (d/P)` at every point (so it is a non-square at all points when `(d/P) = −1`).
- `y4 = 0`: no entry vanishes (`w34^2 -> 2d X34 ≠ 0`). Trivial.
- `y3 + X3 = 0`, `y3 + Y3 = 0`, `w34 = 0`: they lie over `Y3 = 0`, `X3 = 0`, `Y34 = 0`, treated in 5.1 (even
  valuations, or residue `k` on the s-lines where k is a square).
- `y1 = 0`, `y2 = 0`: no entry vanishes.

So Gamma'_d has trivial residue along every prime divisor of the normal surface X^(d) (no pole: entries are forms).

### 5.3 Singular points (gap L_sing)
X^(d) is geometrically the (Z/2)^5-cover of REV_G1 §7 (over Qbar, X^(d) ≅ X^(1) by `w34 -> sqrt d w34`), singular at
A1 points over the corner points of 4.4. On each exceptional curve E (over its field of definition L) the residue of
Gamma'_d is a constant in `L*/L*^2`, the value at the singular point of a product of entries. **Lemma L_sing (gap):**
these constants are squares in L for all singular points on the support of Gamma'_d. REV_G1 did this for Gamma1 on X^(1)
(residues `k`, `2k`, with `sqrt k`, `sqrt 2k ∈ L`). For Gamma'_d the extra terms `(d, y3(y3 + X3))`, `(k, w34)` must be
added, and the residue fields change with d. Not done. L_sing implies L_good at primes of good reduction of a regular
model; it is the geometric form of L_good.

## 6. Computations

All in this folder; run from `bm_r3/code` (`queue.sh`). `pg_eval.py`: own evaluator on bm_r3's sampler (`surf.py`:
random, near every base form, near corner pairs 'ts' at depth up to 7, near the corner curves 'Z' at split p) and
reviewed symbols (`loc.py`). Classes: `G9` (WILD_C's 9-term Gamma_d), `Gp` (Gamma'_d), `dm1` ((d, −1)), `beta`,
`G1`, `naive`. Every point also checks `G9 = Gp + dm1` (identity I3) exactly.

**Blind test** (`predictions.txt` written first; `queue2.sh` -> `blind2.jsonl`; 24 points per mode group per place,
places infinity, all p <= 13, q | d, and the small primes 17, 89 of the composite k = 1513; the large primes of
3593, 4561, 5233 were dropped from the run (too slow in the sampler) because S7 settles them by hand). Values found
(c_p = 1 at the listed places; every class constant at every tested place unless stated):

| (k, d) | Gp (predicted on tested places) | Gp found | G9 found (pred.) | beta found (pred.) |
|---|---|---|---|---|
| (3593, 7) | {} (+ 3593 by S7) | {} | {2, 7} ({2, 7}) | {} ({}) |
| (4561, 41) | {2} (+ 4561 by S7) | {2} | {2} ({2}) | {41} ({41}) |
| (1513 = 17 · 89, 47) | {} (c_17 = 0, c_89 = 1 + 1 = 0) | {} | {2, 47} ({2, 47}) | {47} ({47}) |
| (5233, 23) | {} (+ nothing at 5233) | {} | {2, 23} ({2, 23}) | {} ({}) |

**All predicted values match (computed).** Gamma1 alone takes both values at q | d (it is ramified on X^(d), as it
must be: its corner residue is d), and the naive class takes both values at 2, 5, 13 and q, as WILD_C found. The
pointwise identity `G9 = Gp + dm1` held at all 2,940 evaluations (`id_fail = 0`). With S7 the predicted totals are:
Gp 1, 0, 0, 0 and beta 0, 1, 1, 0, i.e. [(2d/k)_4 = −1] and [(d/k)_4 = −1] (3593: (2/k)_4 = −1, (7/k)_4 = +1;
4561: (2/k)_4 = −1, (41/k)_4 = −1; 1513: (2/k)_4 = −1, (47/k)_4 = −1; 5233: +1, +1).
(The first queue, `queue.sh` -> `blind.jsonl`, was stopped while sampling at p = 3593; its completed lines for
(3593, 7) at infinity and p <= 13 agree with `blind2.jsonl`; `deep.jsonl` stayed empty.)

**Deep corner runs** (`deep2.jsonl`; only the corner modes 'ts' (tau near a tau-form root and sigma near a sigma-form
root, depths 1–7) and 'Z'; X^(7) of W_977; good p = 5, 13 with (7/p) = (977/p) = −1, and p = 37): Gp and G9 constant 0
at all three; the naive class takes both values at 5 and 13. So the sampler does reach the corner points where the
naive class is ramified, and Gamma'_d is constant there (evidence for L_good and L_sing at these p; 50, 50, 34 points).

**On record** (not re-run): WILD_C `tot_d.jsonl` (8 (k, d), Gamma_d and beta_d constant, totals as predicted;
through S3 these are 8 more checks of the Gamma'_d rule, incl. c_q = 0 at q = 7, 17, 31, 47), `r1_977_d31.out`
(p <= 40, corner sweep to 300); REV_G1 for Gamma1 on X^(1) (about 2 million points, full grids at 2 and k).

**What the computations do not cover.** Primes > 41 for the new pairs; 2-adic points beyond the sampler's depth;
no exhaustive grid. Sampling can miss a non-constancy, never create one.

## 7. Files
`ident.py` -> `ident.out` (identities, exact mod P); `resid_corner.py` -> `resid_corner.out` (corner residue over F_P);
`pg_eval.py` (per-place evaluator), `queue.sh` (first queue, stopped), `queue2.sh` (the runs reported),
`predictions.txt` (blind predictions, written before the runs), `blind2.jsonl`, `deep2.jsonl` (outputs; first line a
header), `blind.jsonl`, `deep.jsonl` (stopped first queue), `queue*.log`, `*.err` (empty).
