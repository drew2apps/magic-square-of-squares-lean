Written with Claude (an AI model)

# PROOF_G Part 2 (bm_r3): closing L_2, L_d and L_good

Agent PROOF_G, research session bm_r3, 24 December 2026 (UTC), continuation at the coordinator's request. Tier D:
AI-written arguments and AI-run computations, not reviewed, not read by a person. proof_g.md (Part 1) is left
unchanged for the referee REV_PG; this file adds to it. Nothing was posted, pushed or sent; no network; Python 3.9
standard library, `python3 -I`, one core, `nice -n 10`. No novelty claimed. Notation and labels as in Part 1.
Throughout, `Gamma'_d = (2k, y3) + (d s1, alpha) + (s2, beta) + (k, w34)` with `alpha = y3 (y3 + X3)`,
`beta = y3 (y3 + Y3)` (Part 1 §3), and `Gamma_d = Gamma'_d + (d, −1)`.

## 0. Updated status table (replaces rows S5, S8, S9, S11, S12, S13, S15 of Part 1; other rows unchanged)

| # | step | status now |
|---|---|---|
| S8' | lemma (a) at 2 (every 2-adic point has `Z3 Z4 ∈ K_2*^2`; also `F1..F4 ∈ Q_2*^2`) | **proved by exhaustive computation** (§A: no cell of P^1(Q_2)^2 violates it, for all 4 classes of pi) |
| S9 | L_2: `inv_2 Gamma1 = flag(pi)` at every point of `X^(1)(Q_2)` in U, for every admissible pi | **proved by exhaustive computation** with a written precision argument (§A) |
| S12 | L_d: `inv_q Gamma'_d = 0` at every point of `U^(d)(Q_q)`, `q \| d` (inert and split q) | **proved** by hand (§B); targeted test 0 failures at q = 7, 17, 31, 41, 47, 73, 89 (9,780 points) |
| S11 | L_good: `inv_p Gamma'_d = 0` at points of `U^(d)(Q_p)` reducing to one of the 25 corner points, `p ∤ 2kd` | **proved** by hand (§C): 15 corners trivial, 10 by explicit case analysis; targeted test 0 failures at 8 good primes (3, 5, 11, 13, 17, 29, 37, 53), 24,880 points |
| S10' | the "argued" step of Part 1 §4.4 (the corner curve `C3` mod p has no singular point) | **proved** (§C.1: `C3` is the pull-back of a smooth (1,1)-curve, determinant `iota/2`) |
| S5 | (i) at the exceptional divisors over the singular points (L_sing) | **argued**: follows from S7, S9, S10, S11, S12 by the standard formal-lemma argument (§C.5); not needed for the theorem |
| S13 | total of Gamma_d is `[(2d/k)_4 = −1]` for every admissible k (prime or composite) and every d with `X^(d)(A) ≠ ∅` | **proved** (Part 1 §4.6 with S9, S11, S12) |
| S14 | beta_d: constant local invariants, total `[(d/k)_4 = −1]` | unchanged: **argued** in lawq 2.1–2.3 / wildE §2 (tier D), cited, not re-proved |
| S15 | sign −1 ⇒ `X^(d)(A)^{<beta_d, Gamma_d>} = ∅` for every d ⇒ `W_k(Q) = ∅`, by Hilbert reciprocity only | **proved modulo S14** (and modulo review of every step and of the code of §A) |

**What remains.** (1) S14, the constancy of beta_d. This is Theorem R's local lemmas, written in lawq and wildE but
not proved here. (2) No step has been reviewed; REV_PG is reviewing Part 1. (3) §A depends on the correctness of
`l2_exhaust.py` and of `loc.py`'s `cls_K2` / `hilb_Qp` (REV_LOC reviewed `loc.py`; `l2_exhaust.py` has not been
reviewed).

## A. L_2 as an exhaustive 2-adic computation (`l2_exhaust.py` -> `l2.out`)

**A.1 Reduction to four surfaces.** At 2 all entries of Gamma1 and all defining conditions of X^(1) (`F1..F4`
squares, `Z3 Z4 ∈ K_2*^2`) are functions of `(T, S) = (pi tau0^2, pi sigma0^2)`, and `(k, y3)_2 = 0` because
`k ≡ 1 mod 8`. For `u ∈ K_2*`, `(tau0, sigma0) -> (u tau0, u sigma0)` is a Q_2-linear automorphism of
`P^1(Q_2)^2` carrying the data for `pi u^2` to the data for pi. Units of `Z_2[i]` congruent to 1 mod `lambda^5 = 4(1 + i)`
are squares (`v_lambda(x) > 4 = 2 v_lambda(2)`). So the set of values of `inv_2 Gamma1` depends only on pi mod `4(1 + i)`.
Admissible pi (a0 odd, `4 | b0`) lie in exactly 4 classes mod `4(1 + i)`. The lattice `4(1 + i) Z[i]` contains `(4, 4)` and
`(8, 0)`, so the classes are `[1, 0] = {(1,0), (5,4)}`, `[3, 0] = {(3,0), (7,4)}`, `[5, 0] = {(5,0), (1,4)}` and
`[7, 0] = {(7,0), (3,4)}` (coordinates `(a0 mod 8, b0 mod 8)`). `flag` is constant on each class: it is 0 on `[1,0]` and `[7,0]`, and 1 on `[3,0]` and `[5,0]`.
So L_2 for every admissible pi, prime or composite k, is the statement for one representative of each class.

**A.2 Cells.** `P^1(Q_2) = {(x : 1): x ∈ Z_2} ⊔ {(1 : y): y ∈ 2Z_2}`; a cell is `x ≡ t mod 2^n` (or `y ≡ t`), a pair of cells
is a cell of `P^1(Q_2)^2`. Starting from all cells at level 2, a pair is split (in tau, in sigma or both) until it is
**decided**: either a defining condition provably fails on the whole cell (no point of X^(1) there), or every point of
X^(1) over the cell, with either sign of `y3`, has the same invariant. The leaves partition `P^1(Q_2)^2`.

**A.3 Precision rules (each one a two-line 2-adic fact; implemented in class `PA`).**
- (P1) Every quantity is a polynomial with integer coefficients in the cell coordinate. It is evaluated with absolute
  precision tracked exactly: `prec(a ± b) = min`, and `prec(ab) = min(prec a + vlb(b), prec b + vlb(a))`, where vlb is the
  exact valuation when it is known and the precision otherwise. Then the true value at every point of the cell agrees
  with the representative to that precision.
- (P2) If `a ≡ a0 mod 2^p` and `v(a0) + 3 <= p`, then `a ∈ a0 Q_2*^2`, because `1 + 8Z_2 ⊂ Q_2*^2`. Square classes,
  squareness of `F1..F4`, and Hilbert symbols are read only under this condition.
- (P3) If `F ≡ F0 mod 2^P`, `v = v(F0)` is even, `P − v >= 3` and `F0/2^v ≡ 1 mod 8`, then F is a square. Every root of F
  is `≡ ±y0 mod 2^(P − v/2 − 1)`, where `y0 = 2^(v/2) w` and `w^2 ≡ F0/2^v mod 2^(P − v)`. Proof: for odd w' with
  `w'^2 ≡ w^2`, one of `w' ∓ w` has valuation exactly 1, so the other has valuation `>= P − v − 1`. So both branches of
  `y3` are followed on the whole cell.
- (P4) `(y3 + X3)(y3 − X3) = Y3^2` and `(y3 + Y3)(y3 − Y3) = X3^2` are non-zero squares on U, so `class(y3 + X3)` may be read
  from `y3 − X3`, whichever is determined. This removes the cancellation on the branch where `y3 + Y3 -> 0` near `s1 = 0`.
- (P5) `(s, alpha) = 0` whenever alpha is a square, whatever the class of s. With (P4), this decides the cells around the two
  Q_2-roots of `s1` (and of `s2`), where `v(s1)` is unbounded: there `alpha ∈ Q_2*^2` (resp. `beta ∈ Q_2*^2`), as in
  Part 1 §5.1. These are the 1,152 "root leaves" of each run.
- `Z3 Z4 ∈ K_2*^2` is decided by `loc.cls_K2` (REV_LOC-reviewed; it returns None unless `v_lambda/2 + 4 <= prec`, which
  is conservative: the class of a unit needs it mod `lambda^5`).
No other quantity can have unbounded valuation at 2: `a, b, A, B` take only valuations 0 or 1 at 2 (their
discriminants are `8k`), `N(tau0), N(sigma0)` have no Q_2-root, and `F3, F4` are sums of two squares that do not both vanish.
So the refinement terminates. In the event every pair was decided by level 6.

**A.4 Result (computed, `l2.out`).** 12 representatives:
- class [3,0]: 31 + 4i, 3 + 8i, 19 + 16i;
- class [1,0]: 5 + 4i, 53 + 28i, 1, −27 + 28i (k = 1513);
- class [5,0]: 5 + 8i, 1 + 4i;
- class [7,0]: 7 + 8i, 3 + 52i, 7 + 72i.

For each one: 4,096 leaves, 0 undecided, maximum level 6, **0 leaves where a defining condition fails** (so lemma (a),
and the squareness of `F1..F4`, hold at every 2-adic point), and **a single value of `inv_2 Gamma1` equal to
`flag(pi)` on every leaf**, on the set with `F3, F4, Z3Z4` conditions and on the full W_k-set alike.
Control: dropping the term `(2, y3)` makes the program report both values (2,176 / 1,920 leaves) for 31 + 4i and 3 + 52i.

**What this proves (given the code).** For every admissible pi and every point of `X^(1)(Q_2)` where
`s1 s2 y3 (y3 + X3)(y3 + Y3) ≠ 0`, `inv_2 Gamma1 = flag(pi)`. With Part 1 §4.3 (now unconditional, since lemma (a) is
part of the output): `c_2(Gamma'_d) = flag(pi)` on `U^(d)(Q_2)` for every d, and `c_2(Gamma_d) = flag(pi) + [d ≡ 7 mod 8]`.

## B. L_d: the invariant at q | d (proved by hand)

Let q be an odd prime with `q | d`; Part 1 §4.2 gives `q ∤ k`. Take `P ∈ U^(d)(Q_q)`.

**B.1 Where P can lie.** `v_q(d) = 1` and `Z3 Z4 ∈ d K_q*^2` force odd valuation of `Z3 Z4` in every component of
`K ⊗ Q_q`. `F3 = N(Z3)` and `F4 = N(Z4)` are squares, so the two components of `Z3` (split q) have valuations of the same parity, and the same holds for `Z4`.
Hence either Z3 vanishes mod q in every component, with Z4 a unit, or the reverse. (Both cannot vanish:
`Z3 ± Z4 = 2 t1 T, 2 t2 Tbar` would force `q | T` or `q | S` componentwise, i.e. `q | tau0` or `q | sigma0`.) `Z3 ≡ 0` means
`X3 = A s1 ≡ Y3 = B s2 ≡ 0`, i.e. (I) `q | s1, q | B` or (II) `q | A, q | s2`. `Z4 ≡ 0` gives (III) `q | s1, q | A` or
(IV) `q | B, q | s2`. In all four cases `N(tau0) N(sigma0)` is a unit. In (I) and (III), `s2^2 ≡ k N(tau0)^2`; in (II) and (IV),
`s1^2 ≡ k N(tau0)^2`. So `(k/q) = 1`. One of `F3, F4` is `≡ 0`, so the other is `≡ 2M^2`, so `(2/q) = 1`.

**B.2 Reduction.** With `2, k ∈ Q_q*^2`, `(2k, y3)_q = (k, w34)_q = 0`. By I2, `alpha beta` is 2 times a square, so
`beta ≡ alpha` mod squares, and **`inv_q Gamma'_d = (d s1 s2, alpha)_q`**.

**B.3 The four configurations.** Write `v(·)` for `v_q`, and `α1, β1` (or `a1, b2`) for the valuations of the two vanishing forms.
- (III) `y3` is a unit and `X3 = A s1 ≡ 0`, so `alpha = y3^2 (1 + X3/y3)` is a unit square: 0.
- (IV) `y3 ≡ ±X3`. On the + branch `alpha ≡ 2 X3^2`. On the − branch `alpha = −X3 · Y3^2/(y3 − X3) ≡ Y3^2/2`. Either way alpha is a square: 0.
- (I), `α1 = v(s1) ≠ β1 = v(B)`. If `α1 < β1`, then `y3 = ±X3(1 + O(q))` and `alpha ≡ 2X3^2` or `Y3^2/2`, a square. If
  `α1 > β1`, then `y3 = ±Y3(1 + O(q))` and `alpha ≡ Y3^2`, a square. Either way 0.
- (I), `α1 = β1 = e`. Put `x = X3/q^e`, `y = Y3/q^e`.
  - If `x^2 + y^2 ≢ 0` (always so for q inert), `Z3` has valuation e in every component, so e is odd. Then
    `v(d s1 s2) = 1 + e` is even and `v(alpha) = 2e` (since `y3 + X3 = q^e (ỹ + x)` with `(ỹ + x)(ỹ − x) = y^2` a unit). The symbol
    is `(u_{ds1s2}/q)^{2e} (alpha'/q)^{1+e} = 1`, i.e. 0.
  - If `x ≡ −iota y` (split q; `x ≡ +iota y` is the same with `iota -> −iota`), then `v(Z3_+) = e + f` and `v(Z3_-) = e`.
    Both are odd, so e is odd and f is even. Then `v(y3) = e + f/2`, `v(alpha) = 2e + f/2`, and the symbol is
    `(u/q)^{v(alpha)}` with `u = d' s1' s2` the unit part of `d s1 s2`. The cover condition on the − component gives
    `(d'/q) = (Z3_- Z4_- / q)` with `Z3_- ≡ 2x = 2 A s1'` and `Z4_- ≡ −iota A s2`. So
    `(d'/q) = (2/q)(iota/q)(s1' s2/q) = (s1' s2 / q)`, since q ≡ 1 mod 8. Hence `(u/q) = 1`: 0.
- (II): the same computation with `(a1, b2) = (v(A), v(s2))`. In the unequal cases alpha is a square. If `a1 = b2 = e` and
  `x^2 + y^2 ≢ 0`, then e is odd, `v(d s1 s2) = 1 + e` is even and `v(alpha)` is even. If `x ≡ −iota y`, the cover gives
  `(d'/q) = (A' B / q)`. From `A' s1 ≡ −iota B s2'` we get `(A' B s1 s2'/q) = (−iota/q) = 1`, so the unit part of `d s1 s2` is a square: 0.

So **`inv_q Gamma'_d = 0` at every point of `U^(d)(Q_q)`** and `c_q(Gamma_d) = (d, −1)_q = [q ≡ 3 mod 4]`. Since
`(2/q) = 1` (B.1), this is `[q ≡ 7 mod 8]`, WILD_C's rule.
**Test** (`corner_test.py` -> `corner.jsonl`). sigma0 is taken near a sigma-form root to depth n <= 5, and tau0 is a root of
`Z_j^(±)(·, sigma0)` to depth n + f, f <= 6, or near a tau-form root; this puts points on the strict transforms of the corner curves through
the corners. Results: q = 7 (977/7), 89 (977/89), 17 (2857/17), 73 (3593/73), 47 (617/47 and 1513/47), 41 (4561/41),
31 (977/31): 9,780 points, Gamma'_d = 0 at all of them. The naive class takes both values at q = 7, 31, 47 (it is constant
at 89, 17, 73 (value 1) and at 41 (value 0)): a working control.

## C. L_good: the 25 corner points at good p (proved by hand)

Let `p ∤ 2kd`. Constants are units, and `(c, x)_p = [c]·v(x)` with `[c]` the Legendre bit. Write `x_±` for the split components
(p ≡ 1 mod 4). The identities used:

`Z3_+ = (1/2)[S_+(1 − iota) b + S_-(1 + iota) a]`, `Z3_- = (1/2)[S_+(1 − iota) a + S_-(1 + iota) b]`,
`Z4_+ = (1/2)[S_+(1 + iota) a + S_-(1 − iota) b]`, `Z4_- = (1/2)[S_+(1 + iota) b + S_-(1 − iota) a]`,

which follow from `Z3 = t1 T + t2 Tbar`, `Z4 = t1 T − t2 Tbar`, `T_+ ± iota T_- = (1 ∓ iota) b`, (1 ± iota) a, etc.;
checked symbolically by expanding `t1 = (S_+ + S_-)/2`, `t2 = (S_+ − S_-)/(2 iota)`, `s1 = (T_+ + T_-)/2`,
`s2 = (T_+ − T_-)/(2 iota)`.

**C.1 The corner curves.** `2 Z3_+ = S_+T_+ − iota S_+T_- + S_-T_+ + iota S_-T_-`. This is bilinear in `(S_+, S_-)` and `(T_+, T_-)`, with determinant
`iota/2 ≠ 0`, and `S_± = pi_± sigma_±^2`, `T_± = pi_± tau_±^2`. So `C3^+` is the pull-back, by the squaring maps, of the graph
of a Möbius map. That graph is smooth and transversal to the branch lines; it could be singular only over the points
`(sigma_± = 0, tau_± = 0)`, and those are not on C3 (there `Z3_± ≡ t2 T_-` and the like are units). So C3 and C4 are smooth mod p for
every `p ∤ 2k`. This closes the "argued" step of Part 1 §4.4.

**C.2 The 15 trivial corners** (all entries are units, or the non-unit entries enter with even valuation or against a square
constant; each is a line of Part 1's codimension-1 computation, which used only that the other forms are units):
- `(a or b) x (t1 or t2)`: all entries are units.
- `(a or b) x (A or B)`, and `(N_tau) x (A or B)`: `y3 ± X3` or `y3 ± Y3` has even valuation, alpha is a unit square and w34 is a unit.
- `(T = 0, t1)` and `(Tbar = 0, t2)`: units.
- `(N_tau) x (N_sigma)`: only w34 is small, and `v(w34) = v(N(S))` is even.
- `(s1 or s2) x (t1 or t2)`: as on the generic s-line.
- `(s1 or s2) x (N_sigma)`: as on the s-line, with `v(w34) = v(s_i) + v(N(S))` and k a square mod p on the s-lines.

**C.3 The four corners `(s1, A)`, `(s2, B)`, `(s1, B)`, `(s2, A)`.** On the s-lines k is a square mod p, so `(k, ·) = 0`.
- At `(s1, A)` and `(s2, B)`, y3 is a unit, and alpha (resp. beta) is a unit square or has even valuation against a unit: 0.
- At `(s1, B)` and `(s2, A)`, `F4 ≡ 2M^2` with M a unit, so `(2/p) = 1`. As in B.2, `inv = (d s1 s2, alpha)_p`, and the case analysis of
  B.3 (I)/(II) applies word for word except for parity. d is now a unit, so the cover forces e to be **even** (instead of
  odd). The symbol is `(u/p)^{v(alpha)} (alpha'/p)^{v(d s1 s2)}`, with `v(d s1 s2) = e` (even), and `v(alpha) = 2e` or
  `2e + f/2`. In the latter case the same cover computation gives `(u/p) = 1` (p ≡ 1 mod 8, because `(2/p) = 1` and p splits). So 0.

**C.4 The six corners on C3 ∩ C4 and C3 ∩ Cbar4** (split p only).
- `(T = 0, t2 = 0)`. Here `s1, s2, A, B, N(S)` are units, so `alpha`, `beta` have valuation `v(y3)` and w34 is a unit. So
  `inv = v(y3) [2kd s1 s2]`. Now `t1^2 ≡ k N(sigma0)^2` gives `(k/p) = 1`; `Z34_- ≡ t1^2 T_-^2` is a unit in `d Q_p*^2`, so
  `(d/p) = 1`; and `s1 s2 ≡ iota T_-^2/4`. Hence `[2kd s1 s2] = [2] + [iota] = 0`, because `(2/p) = (iota/p)` for p ≡ 1 mod 4. So 0,
  whatever `v(y3)` is. `(Tbar = 0, t1 = 0)`: the same with `+ <-> −`.
- `(a, S_+ = 0)`, with `m = v(a)` and `v(S_+) = 2j`.
  - Setup. With `u = (1 − iota) b S_+` and `w = (1 + iota) S_- a`: `2 Z3_+ = u + w` and `2 Z4_- = iota (u − w)`, while `Z3_-`, `Z4_+` are units with
    `Z4_+/Z3_- ≡ −iota`.
  - Constants. `s1 s2 ≡ −s1^2` is a square. `2 s1^2 ≡ k N(tau0)^2` gives `(k/p) = (2/p)`. `Z34_+ = F3 (Z4_+/Z3_-)` gives
    `(d/p) = (iota/p) = (2/p)`. Hence `inv = (v(y3) + v(w34)) [k]`.
  - Valuations (`X34 = AB ab` with `v = m`; `Y34 = 2 N(S) s1 s2` with `v = 2j`):
    - `m < 2j`: `v(y3) = m/2`, `v(w34) ∈ {m/2, 2j − m/2}`;
    - `m > 2j`: `v(y3) = v(w34) = j`;
    - `m = 2j` with no extra cancellation: `v(y3) = v(w34) = j`.

    The sum is even in all three cases.
  - The remaining case is `m = 2j` with `v(u + w) = 2j + f`, `f > 0`. There `v(y3) = j + f/2` and `v(w34) = j`, but
    `F4 = Z4_+ Z4_- ≡ b^2 N(S) = b^2 k N(sigma0)^2`. So F4 is a square only if `(k/p) = 1`, and then `[k] = 0`. The case
    `v(u − w) > 2j` is the same, with `F3 ≡ b^2 N(S)`. So 0.
  - `(a, S_-)`: apply `iota -> −iota`. `(b, S_±)`: the displayed formulas, with `u' = (1 − iota) a S_+` and
    `w' = (1 + iota) S_- b` in `Z3_-` and `Z4_+`, give the identical computation.

Together with Part 1 §4.4, **`inv_p Gamma'_d = 0` at every point of `U^(d)(Q_p)` for every `p ∤ 2kd`**: L_good.
**Test** (`corner.jsonl`). Good primes 3, 5, 11, 13, 17, 29, 37, 53 for 977/7; 5, 13 for 977/89; 5 for 2857/17; 13 for 3593/73;
5, 13 for 617/47; 5 for 1513/47; 13 for 4561/41; 37 for 977/31. Gamma'_d is 0 at all 24,880 points. The strict
transforms reached include:
- `Z3^±` through `(a/b, N_sigma)` at p = 5, 13, 37 (≡ 5 mod 8: the case C.4 where `(k/p) = −1`);
- `Z3, Z4` through `(s, A/B)` at p ≡ ±1 mod 8, and `Z_j` through `(·, t_i)` at 11, 29.

The naive class takes both values at p = 5 and 13 (every pair tested there) and at 37 for 977/31. It is constant at 29, 37 and 53 for 977/7, where `(7/p) = 1`. At p = 41 for 977/7 the random draws found no points.

**C.5 Unramifiedness (S5, argued).** Suppose Gamma'_d had a non-trivial residue along a prime divisor E of a smooth
proper model (in particular an exceptional curve over a corner point). The standard argument (Harari's formal lemma:
a class with a non-trivial residue along E takes both values on the Q_p-points near E for infinitely many p, by
Chebotarev in the residue field of E) would then give non-constancy at some good p, contrary to L_good. So Gamma'_d is
unramified; with Part 1 §5 this is (i). The theorem does not use it.

## D. Files (this folder)
- `l2_exhaust.py` -> `l2.out`: §A.
- `corner_test.py`, `queue3.sh` -> `corner.jsonl`, `corner.err`: §§B, C.
- Part 1 files are unchanged.
