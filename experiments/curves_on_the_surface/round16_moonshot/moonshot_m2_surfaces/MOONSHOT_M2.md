Written by an AI model, not read by a person.

# M2: the second-descent curves on the exceptional locus as elliptic surfaces, their root numbers, and the true residual

Lane M2 of round 16 ("the moon shot"), 29 November 2026 (UTC). Tier D (experiment) with some written arguments
(tier C at best: read by no person and by no reviewer). The census and its counts are not changed; no existing file
was edited; nothing was sent or published. No novelty or priority is claimed (section 8). Status words on every
statement: **proved** (written out here, dependencies named), **proved given X**, **computed** (exact computation by
a script of this folder), **tested on N** (experiment on N distinct cases), **heuristic**, **conjecture**,
**obstacle**.

**Kill-test verdict (first paragraph, as asked).** The lane's kill test was: a rank-0 route can only work if its
surface has generic rank 0. **Passed by 17 route curves, failed by all the others.** Over `ℚ(T)`, `T = r/s`, the
chain's genus-one curves fall into 54 isomorphism classes; 48 generic ranks are determined exactly (M2-3). The
routes of generic rank 0 are: on the square type the Frey curve `E_b` and its twist by `−1`, the summand `E` of
`q₊·L1·L4` and the summand `E⁽⁻¹⁾` of `q₊·L2·L3` (the chain's three quartics, and no other); on the twice-square
type, in case `t = 0`, the curve `Y² = −Q(0)·Q` for 15 quartics (13 new curves and the last two again). Every other
route carries a section of infinite order, which is the degenerate point itself or its trace (M2-4), so it is dead
for all but finitely many ratios. **The main output (M2-9):** the 17 root numbers are explicit products of Legendre
symbols in `(r, s)` (M2-7; equal to PARI's on 124,712 curves); they satisfy exactly one relation; and the set of
pairs `(r : s)` on which all 17 equal `−1` is **not empty**: its first member is `(r, s) = (56, 5)`, the ratio
`(3111, 560)` with partner `(3671, 2551)`: there each of the 17 live curves has root number `−1` and proved upper
bound 1, each of the 27 dead route classes has a checked point of infinite order, and no class has upper bound 0
(computed, PARI). So no rank-0 argument on any curve of the chain's family, plain or pairing-assisted, can close
that pair. To `m = 30000` the residual is 1 ratio of 5,356; to `r ≤ 500` it is
12 pairs of 50,765 (2.4·10⁻⁴); in the limit the equidistribution heuristic gives the positive proportion `2⁻¹⁶`
(not proved; the finite-range frequencies are about fifteen times higher). No congruence class of `(r, s)` was found on which any of the 17
root numbers is constant (M2-10). The uniform routes therefore need a rank-one method on a set of positive
(conjectural) proportion; section 7 says what that would take.

## 1. Setting

`(r, s)` coprime of opposite parity, `r > s > 0` (the scripts' normalisation; `EXCEPTIONAL_FAMILY.md` uses `r` odd,
`s` even of either sign, which is the same set of ratios). `T = r/s` (the task calls it `t`; here `t` stays the
parameter of a solution and `z = −it` is the quartic variable, called `s` in `SECOND_DESCENT.md`).

- square type: `(m, n) = (r² − s², 2rs)`, `S = m² + n² = k²`, `k = r² + s²`;
- twice-square type (the partner): `(m, n) = (r² + 2rs − s², r² − 2rs − s²) = (b, a)`, `S = 2k²`.
- Forms at `(r, s)`: `r, s, r + s, r − s, k, a, b` and the two octics `G±` (homogenised
  `T⁸ ± 4T⁷ + 4T⁶ ∓ 28T⁵ + 6T⁴ ± 28T³ + 4T² ∓ 4T + 1`; each is irreducible over `ℚ`, splits into two quartics over
  `ℚ(i)`, and its field contains `ℚ(i, √3)`, so its prime divisors are `≡ 1 (mod 12)` apart from the primes
  dividing the discriminant, `2` and `3`). `G±` are the places where a root of `q₊` meets a root of another factor.

A **route** is a pair (quartic `Q` of the family of 24, twist `d`) such that, given the class step of the chain
(step 3 of `SECOND_DESCENT_CHAIN.md`, five classes), every solution gives a `ℚ(i)`-point of `Y² = dQ(z)`, and such
that rank 0 of `Jac(Y² = dQ)` over `ℚ` forces `t ∈ {0, ±1, ∞}` (steps 4–9; NR-1 for the twice-square type). On the
square type the twists are `d` and `−d` (`E` and `E⁽⁻¹⁾`), with `d` the class of `Q(∓i)`; on the twice-square type
they are `±Q(0)` (case `t = 0`) and `±lc(Q)` (case `t = ∞`), and by NR-1 part 4 one route of case `t = 0` is enough.
A route closes the ratio and its partner (chain step 10, NR-1 part 5). The three even quartics are not routes (the
last step is an identity). Names: `sq:1356:+` = square type, `L1L3L5L6`, twist `+d`; `tw:+15:0:-` = twice-square
type, `q₊L1L5`, case `t = 0`, twist `−Q(0)`.

## 2. The inventory (task 1)

**M2-1 (computed; `M2_inventory.py`, `.txt`).**
(a) *Square type.* The class of `Q(−i)` in `K(T)*/K(T)*²` is rational for exactly 12 of the 24 quartics, and then
equals the class of `Q(+i)`: `1` for `1234, 1356, 1456`; `2` for `1256, 3456`; `ab = T⁴ − 6T² + 1` for `+12, +34`;
`2ab` for `+13, +14, +23, +24, +56`. For the other 12 it is `(1 ± i)` times a rational class, so it is rational at
no ratio. Nine of the twelve are not even: 18 curves.
(b) *Twice-square type.* `Q(0)` and `lc(Q)` modulo squares for all 24 are in the table of `M2_inventory.txt`
(classes among `±1, ±2, ±a, ±b, ±ab, ±2a, ±2b, ±2ab`); with two cases and two signs, 96 curves. The mirror statement
of NR-1 part 4 holds identically in `T`: the curve (`Q`, case `∞`, sign) is isomorphic over `ℚ(T)` to
(`Q*`, case `0`, some sign), 48 of 48.
(c) With `E⁺, E⁻` of `UNIFORM_RANK.md` on both types and the Frey curve and its twist: 126 names, **54 isomorphism
classes over `ℚ(T)`, 52 classes up to 2-isogeny over `ℚ(T)`** (isogeny search to depth 3). The models are those of
`NR_lib.weier` (compared at 4 numerical ratios, 240 curves, by minimal models: no difference); `sq:1356:±` are the
Frey curve `y² = x(x + b²)(x − a²)` and its twist.
(d) Coincidences: `sq:+14:±` are the curves `tw:+14:0:∓`, and `sq:+23:±` are `tw:+23:0:±`; the Jacobians of
`L1L4L5L6` and of `q₊L5L6` have **`j = 1728` identically** (cross-ratio `−1`): they are quartic twists of
`y² = x³ − x`, isotrivial, and `sq:1456` is 2-isogenous to `tw:+56`, `sq:+56` to `tw:1456` (the two merges that give
52).

## 3. The surfaces (task 2)

Method: a model `y² = x³ − 27c4·x − 54c6` with `c4, c6 ∈ ℚ[T]` minimal at every finite place; `N` least with
`deg c4 ≤ 4N`, `deg c6 ≤ 6N`; Euler number `12N` (rational `N = 1`, K3 `N = 2`, Kodaira dimension 1 for `N ≥ 3`,
with `h^{1,1} = 10N`). Kodaira types from `(v(c4), v(c6), v(Δ))` (residue characteristic 0, Tate's algorithm);
the script asserts that the Euler numbers of the fibres add up to `12N` for all 126 curves. Shioda–Tate:
`rank E(ℚ̄(T)) = ρ − 2 − Σ(m_v − 1) ≤ 10N − 2 − Σ(m_v − 1)` (quoted, standard; equality with `ρ = 10` only for
`N = 1`, which does not occur here).

**M2-2 (computed).** The 17 live classes ("`2×`" = two conjugate fibres; `8×` = the eight roots of an octic):

| class | curve | `N`, `e` | singular fibres | trivial lattice | S–T bound | torsion over `ℚ(T)` |
|---|---|---|---|---|---|---|
| 5, 6 | `sq:1356:±` (Frey, twist) | 2, 24 (K3) | `2×I4` at each of `k, a, b` | 20 | 0 | `(ℤ/2)²` |
| 12 | `sq:+14:+` | 6, 72 | `I2` at `r, s, r±s`; `2×I2*` at `a`, at `b`; `8×I4` at `G−` | 54 | 6 | `ℤ/2` |
| 15 | `sq:+23:-` | 6, 72 | the same with `G+` | 54 | 6 | `ℤ/2` |
| 18, 20 | `tw:1235:0:-`, `tw:1346:0:-` | 4, 48 | `I4` at `r, s`; `I0*` at `r±s`; `2×I4` at `k`; `2×I2`, `2×I2*` at `b, a` (resp. `a, b`) | 36 | 4 | `(ℤ/2)²` |
| 22, 24 | `tw:1236:0:-`, `tw:1345:0:-` | 4, 48 | `I0*` at `r, s`; `I4` at `r±s`; `2×I4` at `k`; `2×I2`, `2×I2*` at `b, a` (resp. `a, b`) | 36 | 4 | `(ℤ/2)²` |
| 28 | `tw:1356:0:-` | 4, 48 | `I4` at `r, s, r±s`; `2×I4` at `k`; `2×I0*` at `a`, at `b` | 36 | 4 | `(ℤ/2)²` |
| 35, 49 | `tw:+15:0:-`, `tw:+36:0:-` | 4, 48 | `I2` at `r, s`; `2×I2*`, `2×I0*` at `b, a` (resp. `a, b`); `8×I2` at `G−` (resp. `G+`) | 32 | 8 | `ℤ/2` |
| 41, 43 | `tw:+46:0:-`, `tw:+25:0:-` | 4, 48 | `I2` at `r±s`; `2×I2*`, `2×I0*` at `a, b` (resp. `b, a`); `8×I2` at `G−` (resp. `G+`) | 32 | 8 | `ℤ/2` |
| 37, 47 | `tw:+45:0:-`, `tw:+26:0:-` | 2, 24 (K3) | `I2` at `r, s`; `2×I2` at `b` (resp. `a`); `8×I2` at `G−` (resp. `G+`) | 14 | 6 | `ℤ/2` |
| 39, 45 | `tw:+16:0:-`, `tw:+35:0:-` | 2, 24 (K3) | `I2` at `r±s`; `2×I2` at `a` (resp. `b`); `8×I2` at `G−` (resp. `G+`) | 14 | 6 | `ℤ/2` |

All 54 classes are in `M2_inventory.txt` (part B and C) and `M2_ranks.txt`. Torsion: the intersection of the torsion
groups of 30 good specialisations equals the group of the visible 2-torsion sections, and torsion sections inject
into good fibres (standard), so the column is exact. `E⁺, E⁻`: `N = 6`, trivial lattice 48, bound 12, torsion `ℤ/2`.

**The Frey surface is the elliptic modular surface of level 4** (proved given the classification quoted): six `I4`
fibres, Euler number 24, trivial lattice of rank 20 = the maximum for a K3 surface, so `ρ = 20` and the
Mordell–Weil rank over `ℚ̄(T)` is 0 (Shioda–Tate), with no computation of ranks. This is the known K3 surface of
Picard number 20 with six `I4` fibres (Shioda's modular surface for `Γ(4)`; I. Shimada, arXiv:1806.05787, abstract
read: "Picard number 20"; the fibre configuration and `MW = (ℤ/4)²` over `ℚ̄(T)` are quoted from memory). So
**rank `E_b(ℚ(T)) = 0` and the same for its twist: proved given Shioda–Tate and `ρ ≤ 20`.**

**M2-3 (generic ranks; proved given the criterion of Gusić–Tadić and PARI's `ellrank` bounds; `M2_gusic_tadic.py`).**
Quoted (arXiv:1409.7189, Theorems 1.1 and 1.3, read through a fetch tool): for `y² = (x − e1)(x − e2)(x − e3)`,
`e_i ∈ ℤ[t]`, the specialisation at `t0` is injective if no nonconstant squarefree divisor `h ∈ ℤ[t]` of the three
products `(e_i − e_j)(e_i − e_k)` has `h(t0)` a rational square; the same for exactly one rational point of order 2
with the divisors of `f′(e1)` and of the discriminant of the quadratic factor. For each class the script finds a
pair `(r, s)` satisfying the hypothesis (a superset of the divisors is tested) and takes PARI's proved upper bound
there; the lower bound is the rank of the height matrix of the known sections at two specialisations
(`M2_ranks.py`). Result: **48 of 54 generic ranks exact**:
- rank 0: the 17 live classes of M2-2 and four classes of even quartics (1, 2, 3, 25);
- rank 1: 25 classes (22 of the 27 dead route classes, one even class, and `E⁺, E⁻` on the square type);
- rank 2: `E⁺, E⁻` on the twice-square type (so `UNIFORM_RANK.md`'s `≥ 1`, `≥ 2` are the generic ranks exactly);
- not determined: class 8 (`sq:+12:+`, in `[1, 3]`), classes 36, 38, 44, 46 (`tw:+45:0:+`, `tw:+16:0:+`,
  `tw:+35:0:+`, `tw:+26:0:+`, in `[1, 2]`; the least proved rank over 30 specialisations is 2, a second section is
  probably missing), class 26 (even, in `[0, 1]`). All of these are dead or even, so nothing below depends on them.
Silverman's specialisation theorem (the specialisation map is injective for all but finitely many `t0`; quoted,
Silverman 1983, not opened) is what makes "generic rank ≥ 1" fatal for a route; it is not used for the upper
bounds. Reduction modulo two primes (van Luijk's method, arXiv:math/0506416) was **not done**: the ranks over `ℚ(T)`
are already exact where it matters; the geometric ranks of the K3 classes 37, 39, 45, 47 (bound 6) are not
determined.

**M2-4 (the dead routes; proved given one height computation each).** (a) Twice-square type, twist `+Q(0)`: the
degenerate point `(z, Y) = (0, √(d·Q(0)))` is a section, and it has infinite order on all 21 curves (its
specialisation at `T = 3/2` or `7/4` is not torsion). So "the summand that contains the degenerate point" is never
of rank 0, which is NR-1's remark F2 in uniform form. (b) Twist `−Q(0)` with `lc(Q)·Q(0) ∈ −ℚ(T)*²` (`+12, +34,
+13, +24, +56, 1456`): the point at `z = ∞` is such a section. (c) Square type: the trace `P + σP` of the degenerate
point `z = −i` is a section of infinite order on `sq:1456`, `sq:+56`, `sq:+12:±`, `sq:+13:±`, `sq:+14:-`,
`sq:+23:+` (and their mirrors `+24`, `+34`); on the four live curves it is torsion.

**M2-5 (the kill test; follows from M2-3, M2-4).** The live routes are exactly the 17 classes of M2-2. On the
square type: 4 (`E_b`, `E_b⁽⁻¹⁾`, `E(q₊L1L4)`, `E⁽⁻¹⁾(q₊L2L3)`). On the twice-square type, case `t = 0`: 15
(`−Q(0)·Q` for `1235, 1346, 1236, 1345, 1356, +15, +45, +16, +46, +25, +35, +26, +36`, and `+14`, `+23`, which are
two of the square-type curves again). `E⁺, E⁻` are not routes of rank 0 at any but finitely many ratios (generic
rank 1, resp. 2). Among the first 30 pairs the live curves have a proved rank-0 specialisation 4 to 16 times each.

## 4. Root numbers (task 3)

Quoted: (R) D. Rohrlich, Compositio Math. 87 (1993), Proposition 2, as stated in J. Desjardins, arXiv:1610.07440,
Proposition 3.1 (read through a fetch tool), for `p ≥ 5`: `w_p = −(−c6/p)` for type `I_n`; `(−1/p)` for
`I_n*, I_0*, II, II*`; `(−2/p)` for `III, III*`; `(−3/p)` for `IV, IV*`; `w_∞ = −1`. (P) the 2-parity theorem
for curves with a rational 2-isogeny: T. and V. Dokchitser, arXiv:0906.1815, Theorem 1.8 (read through a fetch
tool): `(−1)^{rk₂(E/ℚ)} = w(E/ℚ)`, `rk₂` the `ℤ₂`-corank of the `2^∞`-Selmer group. Every curve here has a rational
point of order 2, so (P) applies; for general `E/ℚ` this is Monsky's theorem (P. Monsky, Math. Z. 221 (1996)
415–420, Theorem 1.5: **not opened; I cannot quote it exactly**, and state only the form above).

**M2-6 (the Frey curve; proved given (R) and XF-1 Corollary 4, or given (R) and `w_2 = −1`; tested on 50,765
pairs, 0 failures).** For `E(α, β): y² = x(x + β²)(x − α²)`:
`w = (−1)^{ω(α) + ω₁(β) + ω(k)}` (`ω₁`: primes `≡ 1 (mod 8)`), so
`w(E_b) = (−1)^{ω(a) + ω₁(b) + ω(k)}`, `w(E_b⁽⁻¹⁾) = (−1)^{ω(b) + ω₁(a) + ω(k)}`, and
`w(E_b)·w(E_b⁽⁻¹⁾) = (−1)^{ω₇(a) + ω₇(b)}`.
*Proof.* The bad odd primes divide `abk`, none is 3 (primes of `ab` are `≡ ±1 (mod 8)`, of `k` are `≡ 1 (mod 4)`),
the reduction is multiplicative, split at `p | αk` and at `p | β` exactly when `−1` is a square (the class of `−c6`
at the three places is `1, 1, −1`; `M2_local_rules.txt`). So `w = −w_2·(−1)^{ω(α)+ω₁(β)+ω(k)}`. `w_2 = −1` for every
`(r, s)`: computed for 50,765 pairs, and it follows from XF-1 Corollary 4 (the same formula from the Selmer
parity and (P)). ∎ The independent derivation here confirms XF-1's corollary without (P).

**M2-7 (all 17 routes; computed rule table, tested).** For a route and a form `f` of section 1, the fibre at the
place of `f` is good, multiplicative or additive (`I_0*`, `I_2*`). Then

    w(route at (r, s)) = − w_2 · ∏_{f multiplicative} ∏_{p | f(r,s), p odd} ( −(c_f / p) ) · ∏_{f additive} ∏_{p | f(r,s), v_p odd} (−1/p),

`c_f` being the class of `−c6` in the residue field of the place (computed with `nfeltissquare`), and `w_2 = −1`,
except for `tw:1236:0:-` and `tw:1345:0:-`, where `w_2 = −(2/u)^v` with `rs = 2^v·u`, `u` odd. The table:

| route | multiplicative forms, with `c_f` | additive forms |
|---|---|---|
| `sq:1356:+` (`E_b`) | `k: 1`, `a: 1`, `b: −1` | — |
| `sq:1356:-` | `k: 1`, `b: 1`, `a: −1` | — |
| `sq:+14:+` | `r, s, r±s: −2`; `G−: 1` | `a, b` |
| `sq:+23:-` | `r, s, r±s: −2`; `G+: 1` | `a, b` |
| `tw:1235:0:-` | `r, s: −1`; `k: s(s − r)`; `b: 1` | `r±s`, `a` |
| `tw:1346:0:-` | `r, s: −1`; `k: s(s + r)`; `a: 1` | `r±s`, `b` |
| `tw:1236:0:-` | `r±s: −1`; `k: s(s + r)`; `b: 1` | `r, s`, `a` |
| `tw:1345:0:-` | `r±s: −1`; `k: s(s − r)`; `a: 1` | `r, s`, `b` |
| `tw:1356:0:-` | `r, s, r±s: −1`; `k: 2` | `a, b` |
| `tw:+15:0:-` | `r, s: −2`; `G−: rs` | `a, b` |
| `tw:+45:0:-` | `r, s: −2`; `b: −1`; `G−: 2rs` | — |
| `tw:+16:0:-` | `r±s: −2`; `a: −1`; `G−: rs` | — |
| `tw:+46:0:-` | `r±s: −2`; `G−: 2rs` | `a, b` |
| `tw:+25:0:-` | `r±s: −2`; `G+: 2rs` | `a, b` |
| `tw:+35:0:-` | `r±s: −2`; `b: −1`; `G+: rs` | — |
| `tw:+26:0:-` | `r, s: −2`; `a: −1`; `G+: 2rs` | — |
| `tw:+36:0:-` | `r, s: −2`; `G+: rs` | `a, b` |

Example: `w(sq:+14:+) = (−1)^{#{p | rs(r²−s²) odd, p ≡ 1, 3 (8)}} · (−1)^{#{p | ab, v_p odd, p ≡ 7 (8)}} · (−1)^{ω(G−(r,s))}`.
Status. The derivation is (R) at `p ≥ 5` applied to the fibre types (when `p` divides one form only, the type at
`p` is the fibre type with `n` multiplied by `v_p`, resp. the quadratic twist of it); at `p = 3` and at 2 it is
**tested, not proved**. Tests: (i) `M2_rootno_data.py`: the product of the odd local root numbers computed from
PARI's Kodaira types by (R), times `−w_2`, equals PARI's `ellrootno` on **124,712 of 124,712** curves (7,336 pairs
`r ≤ 190`, 17 routes), with no fallback at 3; and on 863,005 of 863,005 curves for `r ≤ 500` (50,765 pairs); (ii) `M2_closed_forms.py`: the
table above, evaluated from the factorisations of the nine forms alone, equals PARI on **37,837 of 37,837** cases
(2,480 pairs `r ≤ 110`; a pair is skipped for a route when an additive form has an even exponent: 4,323 skipped
cases; for those the rule is the numerical one of (i)); (iii) `M2_rootno.py` part D: with the 2-adic rule taken
from other pairs, 34,000 of 34,000 on 2,000 pairs. The task's "2,000 ratios" is covered by each of the three.

**M2-8 (parity consequence; proved given (P)).** If `w = −1` at a ratio for a route curve `E`, then `rk₂(E/ℚ)` is
odd, so the `2^∞`-Selmer group of `E` is infinite: no 2-descent, no descent by 2-power isogenies, no
Cassels–Tate pairing (on any curve of the isogeny class) and no `L`-value (`L(E, 1) = 0`) can prove
`rank E(ℚ) = 0`; and the rank is `≥ 1` unless `Ш(E)[2^∞]` is infinite. (For descents at an odd prime `p` the
`p`-parity theorem over `ℚ` gives the same; quoted from memory: Nekovář, Kim, Dokchitser–Dokchitser; not opened.)
So such a route can never be closed by a rank-0 argument on that curve.

**M2-9 (the true residual; the main output).** Let `𝓡` be the set of exceptional pairs `(r : s)` (equivalently:
square-type ratios, or twice-square ratios, since partners share `(r, s)`) for which all 17 live routes have
`w = −1`.

1. *(one relation; tested on all 50,765 pairs with `r ≤ 500`; explained prime by prime from M2-7)* The product of the root
   numbers of the twelve routes `tw:1235, 1346, 1236, 1345, +15, +45, +16, +46, +25, +35, +26, +36` (case 0,
   sign −) is `+1` at every pair. From the table: at `p | r` the twelve contributions are
   `(−(−1/p))²·(−1/p)²·(−(−2/p))⁴ = 1`; at `p | k`: `(s(s−r)/p)²·(s(s+r)/p)² = 1`; at `p | G±`:
   `(rs/p)²(2rs/p)² = 1`; at `p | a, b`: an even number of each symbol; at 2 and ∞: `(−1)^{10}·w_2² · (−1)^{12}`.
   There is **no other** affine `𝔽₂`-relation among the 17 signs (rank 17 of 18 on the data). In particular the two
   Frey signs, the two other square-type signs and the 13 twice-square signs are not tied to each other.
2. *(description)* `(r : s) ∈ 𝓡` iff the 17 products of M2-7 are all `−1`; by 1 this is 16 independent parity
   conditions on the numbers of prime factors, in prescribed classes, of the nine forms. For the square-type
   routes alone: `ω(a) + ω₁(b) + ω(k)` odd, `ω(b) + ω₁(a) + ω(k)` odd, and the two conditions on
   `rs(r² − s²)`, `ab`, `G∓`.
3. *(not empty; computed)* `(56, 5) ∈ 𝓡`: ratio **(3111, 560)**, `k = 3161`, partner **(3671, 2551)**. At this
   pair (`M2_residual_pair.txt`): on each of the 17 live curves `w = −1` and PARI's proved upper bound is 1
   (2-Selmer rank 1 modulo torsion on 13 of them; 3 with a Cassels pairing of rank 2 on 4); on each of the 27
   dead route classes there is a point of infinite order, checked with `ellisoncurve` and `ellorder` (PARI's
   points for 26, the section `z = 0` for class 13); no class has upper bound 0. So the dead routes have rank
   `≥ 1` unconditionally, and each live curve has rank 1, or rank 0 with `Ш ⊇ ℚ₂/ℤ₂`; either way no descent,
   pairing or `L`-value proves rank 0 (M2-8). PARI's own lower bound 1 on the live curves is returned without a
   point and assumes `Ш[2^∞]` finite; a search with effort up to 6 (40 s per call, `M2_residual_points.py`) found
   no point of infinite order on any of the 17 live curves (0 of 17). That every live curve really has rank 1 there is
   therefore **proved given the finiteness of `Ш[2^∞]`**, not unconditionally.
4. *(counts; computed)* Square-type ratios with `m ≤ 30000`: **1 of 5,356** (0.019 %). Twice-square ratios
   `(b, |a|)` with `b ≤ 30000`: **1 of 3,792** (the partner (3671, 2551)). For comparison, among the 5,356: both
   Frey curves have `w = −1` at 1,350 (25.2 %); all four square-type routes at 339 (6.3 %); all 13
   twice-square-only routes at 12 (0.22 %). All pairs `r ≤ 500`: **12 of 50,765** (0.024 %):
   `(r, s)` = (56,5), (236,55), (236,95), (269,100), (297,32), (321,64), (329,16), (349,116), (379,108),
   (407,126), (484,105), (496,79); there both Frey signs are `−1` at 21.3 %, the four square-type signs at 5.4 %,
   the 13 others at 0.17 %. (7 pairs have all 17 root numbers `+1`.)
5. *(density; heuristic and conjecture)* If the 16 independent signs are equidistributed (a Chowla-type
   statement for the nine forms; for one sign and average 0 this is Helfgott's conditional theorem, section 8),
   `𝓡` has natural density `2⁻¹⁶ ≈ 1.5·10⁻⁵`: **a positive proportion, thin, not empty.** At this range the
   distribution of the number of `+1` routes has much heavier tails than the model (`r ≤ 500`: 172 pairs with at
   most two `+1` routes against 63.5 expected; chi-square 856 on 14 cells; the means of the 17 signs are within
   0.01 of 0 and the pairwise correlations within 0.011, except −0.146 between the two Frey signs, so the
   dependence is of higher order), as one expects when each form has few prime factors and the sign vector is a
   product of few "prime vectors". So the observed frequency, about `2·10⁻⁴` with no visible trend between
   `r ≤ 190` and `r ≤ 500`, is well above `2⁻¹⁶`, and **the data do not confirm the value `2⁻¹⁶`**; they are
   consistent with a positive proportion of this order of magnitude over any range one can compute. Neither
   "positive density" nor "infinite" is proved; proving either would need the parity of `ω` on several forms at
   once (the parity problem again).
6. *(what the residual is not)* For a pair outside `𝓡` some live route has `w = +1`, but rank 0 is not implied.
   `M2_closure.py` (PARI, effort 1: 2-descent and Cassels pairing), all 2,930 pairs with `r ≤ 120`: a live route
   of proved rank 0 exists at **2,905** pairs (at 1,806 of them already one of the two Frey curves; each of the
   17 routes is the first to succeed somewhere, the last one twice); **24** pairs have routes with `w = +1` but
   none of proved rank 0 (least upper bound 2 at all 24: rank 2 or a larger `Ш`; the first is `(23, 20)`, the
   ratio (920,129) that `SECOND_DESCENT.md` §6 closes by an `L`-value); **1** pair is in `𝓡`. So the practical
   residual of the rank-0 strategy with PARI's tools is 25 of 2,930 pairs (0.85 %) at this range, of which one is
   beyond any rank-0 tool.
   And a route of rank 0 closes the ratio only with the class step (five classes) at that ratio, which this lane
   did not compute.

Scope of "every route": the 24 quartics over `ℚ` with both twists, both types, the mirror and the partner. Not
covered: the 210 quartics over `ℚ(i)` of `SECOND_DESCENT.md` §6 (curves not defined over `ℚ`; a rank-0 route
there needs two curves of rank 0 over `ℚ(i)`); curves outside the chain (`E_a` of the Demjanenko–Manin route, the
pair curves); finitely many pairs at which a dead route could have rank 0 because its section specialises to a
torsion point (none at `(56, 5)`).

## 5. Congruence classes (task 4, second half)

**M2-10 (tested; conditional statement quoted).** On the 50,765 pairs with `r ≤ 500`, for
`M ∈ {3, 4, 5, 7, 8, 15, 16, 21, 24, 32, 35, 40, 56}`, every class of `(r, s)` modulo `M` with at least 30 pairs
contains both signs of `w(E_b)`, of `w(E_b⁽⁻¹⁾)`, and of each of the other 15 root numbers: **0 constant
(route, class) pairs of 79,713** (`M2_rootno_r500.txt`, part F). (On `r ≤ 190` with classes of at least 8 pairs:
0 of 18,360 for `M ≤ 24`, and a few constant classes of 8 to 12 pairs for `M = 32, 35, 40, 56`, at the rate
expected by chance; they disappear at `r ≤ 500`.) So XF-7's claim stands on this evidence: **no congruence class was found on
which a root number is constant, hence none that could be closed outright.** A proof is not given, and I do not
see one: `w(E_b)` is a Liouville-type function of the sextic form `abk`, and that it takes both values on every
lattice class is a case of Chowla's conjecture for a product of three binary quadratic forms. What is known
(quoted): Helfgott (arXiv:math/0408141, abstract read): a family over `ℚ(T)` with a place of multiplicative
reduction has average root number 0 **conditionally** on two standard conjectures for two polynomials attached to
the family; Desjardins (arXiv:1610.07440, Theorems 1.2, 1.3): both signs occur infinitely often under the
squarefree and Chowla conjectures. All 17 live surfaces have multiplicative places.

**M2-13 (the cleanest closable family; proved given the repository's XF-1, XF-2, XF-5 and X8's R3; counted
here).** Let `(α, β) = (a, b)` or `(b, a)` and `α*` the normalised sign (`α* ≡ 1 (mod 8)`). If
**`|α|` is prime, `k` is prime, every prime of `β` is `≡ 7 (mod 8)`, `α* ≡ 9 (mod 16)`** (family `Φ`), then
`Sel²(E(α, β)) = E[2]` and the rank is 0 (XF-4 case 1; the condition `α* ≡ 9 (mod 16)` is `(k/|α|) = −1`, XF-2).
If moreover **no prime `≡ ±1 (mod 8)` divides `rs(r² − s²)`** (S1), the ratio and its partner are closed with no
computation at all (XF-5 for the class of `Q_b`, R3 for the last step). Counts to `m = 30000`
(`M2_family.py`): `Φ` holds at **289** ratios (311 curves; PARI's upper bound is 0 and `w = +1` on all 311; the
symbol identity holds on all 637 curves of the prime shape, all of which have `w = +1`); **`Φ` and S1 at 26**:
(4,3), (15,8), (60,11), (55,48), (72,65), (180,19), (209,120), (741,580), … With XF-8's criterion S3 in place of
S1 the repository reports more (1,331 with all of XF-1/XF-4); not recomputed here. Conditional or unproved:
infinitude (needs two prime forms at once); everything rests on files read by AI reviewers only.

## 6. The pairing law for many primes (task 4, first half)

**M2-11 (what is proved, and where it stops).** Level 1 (quoted, proved in the repository: XF-1 = X8's Theorem B;
published for this family by Wang and Wang–Zhang, arXiv:1703.05909, 2303.05058): for any number of primes,
`Sel²(E(α, β))/E[2] = ker M`, `M` the Legendre matrix on `A ∪ B₁ ∪ K`; its corank has the parity of
`|A| + |B₁| + |K|`, which M2-6 identifies with the root number independently. Level 2: the Cassels–Tate pairing on
`ker M` is alternating, and `rank ≤ dim ker M − rank(CT)`. By Cassels' formula (quoted in XF-3 with its
hypotheses T1–T4) an entry `⟨Λ, μ⟩` is a product of Hilbert symbols of tangent forms at **global points of three
conics attached to `Λ`**. Such points exist as polynomial identities in `(r, s)` for two "full-block"
classes (on `E(a, b)`, roots `0, −b², a²`):

    Λ_K = (1, k, k):  (u₂,u₃,u₀) = (2k+1, 2k−1, 2) on u₂² − u₃² = 2k·u₀²,   (u₁,u₂,u₀) = (rb, b, s) on u₁² − k·u₂² = −b²·u₀²   (XF-3);
    Λ_A = (a, 1, a):  (u₂,u₃,u₀) = ((r−s)k, k, s) on u₂² − a·u₃² = 2k²·u₀²   (because a = (r−s)² − 2s², a signed),
                      ((a+1)/2, (a−1)/2, 1) on u₁² − u₃² = a·u₀²,  (0, b, 1) on a·u₁² − u₂² = −b²·u₀².

(The identities for `Λ_A` are one-line checks; they are stated here, not used in a computation. For the block
`B₁` I found no such point: `(b, b, 1)` needs `−2k²` as a norm from `ℚ(√b)`, which fails at every prime
`≡ 7 (mod 8)` of `b`, in agreement with XF-1.) When `|a|, k` are prime and `B₁` is empty these classes generate
`ker M`, and the law is a congruence law in `(r, s)`: XF-4 = Theorem P. For a class supported on a **proper** divisor (`(D, 1, D)`, `D | a`, `1 < D < |a|`) the conic
`u₂² − D·u₃² = 2k²·u₀²` has no polynomial point; its solution depends on the factorisation of `a`, and the entry is
a Rédei-type symbol that is not a function of `(r, s)` modulo anything. **What is missing for a general law in
governing-field form:** (i) a formula for the entries between two proper-divisor classes of the same block
(`⟨(p₁,1,p₁), (p₂,1,p₂)⟩`): no global point, no reciprocity law available to me that evaluates it; (ii) for twist
families such entries are Rédei symbols with a reciprocity law and a governing field (A. Smith's work on
`2^∞`-Selmer groups; Kane, Heath-Brown, Swinnerton-Dyer for the 2-Selmer distribution in twist families; named
from memory, **not opened**), but this family is not a twist family (`j` varies; XF-7 (v)); (iii) the 2-adic factor
for `s ≡ 2 (mod 4)` beyond the prime case.

**M2-12 (a partial law for composite `α`; derived as in XF-3, tested one-sidedly on 344 cases: 260 of 260).** Let
`(r, s)` be normalised (`r` odd, `s` even of either sign) with `4 | s`, `Λ_K = (1, k, k) ∈ Sel²` and `p` a prime
of `α = a` with `(p, 1, p) ∈ Sel²` (so `(k/p) = 1`). The local computation of XF-3 at `p` uses only `p | a` and
`(k/p) = 1`, so it applies prime by prime:

    ⟨Λ_K, (p, 1, p)⟩ = t₂·t_p·∏_{q | b} t_q,   t_p = +1 iff p ≡ 1, 15 (mod 32),   t₂ = −1 iff p ≡ 7 (mod 8),
    t_q = −1 iff v_q(b) odd, (k/q) = −1, (p/q) = −1      (every prime of b being ≡ 7 mod 8).

This is a law in the **residues of the individual primes of `a` modulo 32** (governing field `ℚ(ζ₃₂)`), not in
`(r, s)`. Status: the factor at `p` is XF-3's proof verbatim; the factor at 2 for `4 | s` is XF-3's hand
computation, which does not use the sign of `a`; the factors at the other primes of `a` are 1 by the argument XF-3
gives for `q | b` with `(k/q) = 1`; T4 as in XF-3. **Not re-derived line by line here; treat as a conjecture with
a test.** Test (`M2_pairing_test.py`): `k` prime, `|a| = p₁p₂`, `(k/p₁) = (k/p₂) = 1`, primes of `b` all
`≡ 7 (mod 8)`, `r, |s| < 400`: 344 curves; `dim Sel²/E[2] = 3`. Whenever the formula gives `−1` for `p₁` or
`p₂` (260 curves) PARI's `ellrank` returns the upper bound 1 (pairing of rank 2): 260 of 260. On the other 84 the
bound is 3 on 48 and 1 on 36 (the entry `⟨(p₁,1,p₁), (p₂,1,p₂)⟩`, not predicted). If the formula were
uninformative, about 36 of the 260 (the overall rate 48/344 of the bound 3) would have failed. The test is one-sided and does not check the entries
separately.

## 7. What a rank-one method would need on the residual (task 5; no computation)

On `𝓡` every live curve has odd `2^∞`-Selmer corank, and at `(56, 5)` rank exactly 1; the dead routes have rank
`≥ 1` by their sections, and `E⁺, E⁻` rank `≥ 1` or `≥ 2` always. The precise obstacles: (1) *Demjanenko–Manin*
needs two independent maps from the curve of solutions to **one** elliptic curve of rank 1 over `ℚ`, a generator,
and explicit height-difference bounds; the two maps exist in pairs (`P + σP` on `E(Q)` and `P − σP` on
`E(Q′)⁽⁻¹⁾` when `E(Q′)⁽⁻¹⁾ ≅ E(Q)`, as for `q₊L1L3`, `q₊L2L4` in `SECOND_DESCENT.md` §6, or the two maps
`X = 2Sm²n²t^{±2}` to `E_a`), but the generator is a point whose height grows with `(r, s)` and is found ratio by
ratio; a uniform statement needs a **section** of infinite order generating the rank-1 group for all `(r, s)`,
and on the live curves the generic rank is 0 (M2-3), so on `𝓡` the point of infinite order is never a section: it
is a "Heegner-type" point with no formula. On the dead routes the section exists, but there the solution's own
point is commensurable with it, which gives no contradiction. (2) *Chabauty–Coleman* on the genus-3 curve `W` of
`SECOND_DESCENT.md` §2 (`Jac W ~ E × E⁽⁻¹⁾ × Jac D`) or on the larger covers (genus 17 and more) needs
`rank < genus` for a quotient and then a `p`-adic computation at one ratio: not uniform, and the number of zeros
is not controlled uniformly. (3) *Elliptic Chabauty over `ℚ(i)`* needs a curve over `ℚ(i)` of rank `≤ 1` (less
than the degree 2) on which `t` is a function with rational values; the 210 quartics give candidates, but their
ranks over `ℚ(i)` are sums of ranks of two curves over `ℚ` when the curve descends, and otherwise need a descent
over `ℚ(i)` per ratio (`kdescent.py`); again no section, no uniformity. In each case the missing object is the
same: **a uniform description of the rank-one group on a non-isotrivial family where the root number is `−1` on
a set defined by parities of numbers of prime factors.** That is a Gross–Zagier-type construction in a family,
not a descent.

## 8. Prior art searched; no novelty claimed

Opened through a fetch tool (abstract or HTML): Gusić–Tadić arXiv:1409.7189 and 1211.3851 (the criteria);
Dokchitser–Dokchitser arXiv:0906.1815 (Theorems 1.7, 1.8 as returned by the tool); Desjardins arXiv:1610.07440
(Proposition 3.1 = Rohrlich's formulas; Theorems 1.2, 1.3); Helfgott arXiv:math/0408141 (abstract); van Luijk
arXiv:math/0506416 (abstract; the method was not on the page); Shimada arXiv:1806.05787 (abstract); Auel–Singer,
"The algebraic geometry of 3-by-3 magic squares of squares", arXiv:2609.09351 (abstract: the surface of magic
squares as a complete intersection of six quadrics, a rank-518 sublattice of the Picard group, del Pezzo, K3 and
Enriques quotients; it does not mention these elliptic surfaces, root numbers or ranks in families); Kline,
arXiv:1111.2321 (for the reference to Monsky's Theorem 1.5). Searches (web search tool): Gusić–Tadić
specialisation; Monsky parity; van Luijk Picard number; modular surface of level 4; Rohrlich/Halberstadt root
numbers; "magic square of squares elliptic surface root number". **Not opened:** Monsky 1996; Rohrlich 1993;
Halberstadt 1998 (local root numbers at 2 and 3: the rule at 2 here is empirical); Shioda's papers; Silverman
1983; Smith, Kane, Heath-Brown, Swinnerton-Dyer; Bremner; Robertson; Wang–Zhang (relied on the repository's
reading). **Not searched this round:** Zenodo, GitHub, MathPages, multimagie.com for these surfaces. The Frey
surface is a known modular surface; root-number formulas in families and the non-constancy of root numbers are
standard subjects (Rohrlich, Helfgott, Desjardins); the application to this family is routine and I do not claim
it is new. The pair (3111, 560) is outside every list of the repository that I saw (`m ≤ 3000`).

## 9. Not done

A reading by a person. The class step at any ratio. The root-number rules at 2 and 3 by proof (Halberstadt's
tables). Van Luijk's method (geometric Picard numbers of the four K3 classes with bound 6 and of the surfaces with
`N ≥ 4`). The six undetermined generic ranks. The 210 quartics over `ℚ(i)`. A proof of M2-12; the
entries of the pairing between proper-divisor classes. Any uniform rank-one argument. The closure run
(`M2_closure.py`) beyond `r ≤ 120`, and any run of the routes' last step (step 8) at new ratios. Nothing in Lean.

## 10. Follow-up (coordinator's request): one pair, `(r, s) = (56, 5)`, with rank-one methods

Added 29 November 2026 (later the same day); sections 1 to 9 are unchanged. A single-ratio experiment, nothing
uniform. Scripts `M2b_*.py`. **Kill test of the follow-up ("none of (a), (b), (d) applies or terminates"): not
met. Method (a) applies and terminates: the pair (3111, 560) / (3671, 2551) is closed, by the repository's own
Demjanenko–Manin route on `E_a` (run 13), at each of the two ratios independently and without the class step.**
`E_a` is not a curve of the chain's family of 24 quartics, which is why M2-9 does not contain it (M2-9's scope
note names it as not covered); nothing in M2-9 is contradicted, but "the true residual" of section 4 is the
residual of the **rank-0** routes only.

**M2-14 (preconditions; computed).**
(i) *Class step, five classes* (`M2b_class_step.py`, which runs the repository's programs unchanged). (3671, 2551):
`NR_step3.py`'s own test (524,288 tuples; 2 left, last change at 37; primes to 61 and 109), `indep_class.py` and
`gauss_descent.py` (primes to 11941): exactly `τ0, τ∞`, the same classes in the three programs. (3111, 560):
`indep_class.py` and `gauss_descent.py` (524,288 tuples; 2 left, last change at 37): exactly the two degenerate
tuples (`NR_step3.py`'s own test is written for the twice-square type only). So step 3 holds at both ratios, as
far as these AI-written programs go.
(ii) *Points on the 17 live curves* (`M2b_points.py`: `ellrank` with effort 8, 12, 16, 150 s per call, 25
minutes in all; `ellheegner` only where the conductor has at most 13 digits): **no point of infinite order was found on any of the 17** (0 of 17; the conductors have 12 digits for
the two Frey curves and 21 to 35 digits for the others; `ellheegner` on the two Frey curves did not finish in 300 s
within 1.2 GB). Torsion (exact, PARI):
`(ℤ/2)²` on `sq:1356:±`, `tw:1235`, `tw:1346`, `tw:1236`, `tw:1345`, `tw:1356`; `ℤ/2` on the ten others. So on
the live curves "rank exactly 1" stays **proved given the finiteness of `Ш[2^∞]`** (upper bound 1 proved, root
number −1) wherever no point was found. Not tried: 4-coverings (no 4-descent in PARI), Heegner points on the 15
curves of large conductor.

**M2-15 (method (a) on `E_a`: closed; computed in exact arithmetic by `experiments/census/ea_dm/ea_dm.py`, run through
`M2b_ea_dm.py`; rests on the theorems that program quotes).** `C: y² = F0·F8·F4`, `c = 2Sm²n²`,
`E_a: Y² = (X + c)(X + 2Sm⁴)(X + 2Sn⁴)`, and the two maps `φ1 = (ct², 2cy)`, `φ2 = (c/t², 2cy/t³)`, so
`X(φ1)·X(φ2) = c²`. The statement used is the explicit one of `ea_dm.py`, step (7): if `E_a(ℚ) = ⟨G⟩ ⊕ E_a[2]`
then `φ1 = aG + T`, `φ2 = a′G + T′` and `|a² − a′²|·ĥ(G) = |ĥ(φ1) − ĥ(φ2)| ≤ B + U + 2·log c` (`B`, `U` the
bounds between naive and canonical height on the model), so `max(|a|, |a′|) ≤ amax` unless `|a| = |a′|`, which
gives `X(P)·X(P + T″) = c²`, a quadratic in `X` for each torsion point. (This is the Demjanenko–Manin method:
Demjanenko 1966, Manin 1969; Serre, *Lectures on the Mordell–Weil theorem*, §5.2. **None of these was opened**;
the explicit inequality is the repository's.) Output:
- (3111, 560): `dim Sel² = 3`, pairing of rank 0, so rank 1; the generator `G` is the degenerate point itself
  (`X = c`, i.e. `t = ±1`, `a = 1`); `8.276 ≤ ĥ(G) ≤ 8.289`; `G` saturated at 2 and at every odd prime `≤ 97`;
  bound 301.16, `amax = 18`; 75 candidate `X`; the only `t` on `C`: `±1`, degenerate.
- (3671, 2551): rank 1 the same way; `amax = 39`; 160 candidates; the only `t` on `C`: `0` (`a = 2`), degenerate.
So every rational `t` with the five forms square at either ratio is degenerate. Depends on: `ea_dm.py` and the
routines it imports (`rank_second.py`: complete 2-descent and Cassels–Tate pairing; `exact_last_pair.py`: height
enclosures, lower bound for heights, saturation), reviewed by AI agents only (z26, for four other ratios); the
quoted theorems of its docstring (Mazur; Silverman 1990; Cremona–Prickett–Siksek 2006; Cassels 1998 /
Skorobogatov); PARI as a finder only; Lean's `partner_forms` is **not** needed since both ratios are done. About
10 to 45 s per ratio. Tier D, like the four ratios of run 13; the census is not changed.
*`E_a` as a surface* (`M2b_ea_surface.py`; computed, and proved given Gusić–Tadić and PARI): on both types
`N = 4` (Euler number 48), trivial lattice 36; **generic rank exactly 1**, generated up to finite index by the
section of the degenerate solution. So `E_a` is by nature a rank-one route: available exactly where
`rank E_a(ℚ) = 1`.

**M2-16 (two maps inside the chain's family; identities by sympy, the independence argument by hand; not
run).** With `(m′, n′) = (m + n, m − n)`, `(u′, v′) = (u + v, u − v)`: `α0′ = (1 + i)·γ̄L`, `α8′ = (1 + i)·γU`,
`γ4′ = (1 + i)·γ̄4`, `(1 − i)·γL′ = 4ᾱ0`, `(1 + i)·γU′ = 4α8` (`M2b_partner_forms.py`). So every quartic of either
type is a set of four of the ten linear forms `α0, α8, γL, γU, γ4` and conjugates; two quartics give the same
map (up to sign and translation) iff the sets are equal or conjugate, and different sets give maps in different
isotypic parts of the Jacobian of the `(ℤ/2)⁹`-cover, hence independent. Consequences:
- the coincidences `sq:+14 = tw:+14`, `sq:+23 = tw:+23` are **one map each** (the partner map sends the set to
  its conjugate): no Demjanenko–Manin there, which answers the coordinator's question about them;
- two independent maps from one solution to one curve exist on the classes 8, 9, 10, 11 (`q₊L1L2` with
  `q₊L3L4`, `q₊L1L3` with `q₊L2L4`), 30 to 33 (the same on the twice-square type), and 7, 16, 29, 50 (`j = 1728`:
  `P + σP` and `P − σP` land on the same curve); all twelve are dead routes;
- at `(56, 5)` the rank is exactly 1 (upper bound 1 and a checked point) on **six** of them: 9, 11, 16, 29, 30,
  31. The hypothesis of Demjanenko–Manin holds there. **Not run:** on these curves `X∘φ` is not a rational
  function of `t` (it lives on the genus-3 curve `W`), so the one-line bound `X(φ1)X(φ2) = c²` has no analogue
  and one needs explicit height-difference bounds on `W` for `φ1, φ2, φ1 ± φ2`. That is the cost of a rank-one
  method inside the family; on `E_a` it is free because both maps are functions of `t²`.

**M2-17 (method (b), Chabauty; obstacle, nothing computed).** Every elliptic factor reachable has rank `≥ 1`
here (M2-18), and three rank-1 factors give rank = dimension. Genus-2 quotients over `ℚ`: `y² = d·F_iF_jF_k`
for the ten triples of the five quadratics (these are the sets of six linear forms closed under conjugation).
Six of them have an involution (`t → −t` for `F0F8F4`, `F0LU`, `F8LU`, `F4LU`; `t → 1/t` for `F0F8L`, `F0F8U`), so
their Jacobians are isogenous to products of two elliptic curves: `E_a × E_a` (rank 2 here), `E⁺ × E⁻` (rank `≥ 1` each at every ratio by
`UNIFORM_RANK.md`, upper bound 2 each here), and the partner's; rank `≥` genus, no Chabauty (stated from the involutions,
**not recomputed here**). The other four, `F0F4L`, `F0F4U`, `F8F4L`, `F8F4U`, are exchanged by `t → −t` and
`t → 1/t`: one curve, a sextic with **no rational root** (three quadratics, each irreducible over `ℚ`, split over
`ℚ(i)`). The repository's 2-descents (`hyp2descent.py`, `h2descent.py`) need odd degree. **Missing:** the
even-degree 2-descent (Stoll 2001: the fake 2-Selmer group in `L*/L*²ℚ*`, `L = ℚ(i)³`, with the norm condition,
the local images from pairs of points, and the comparison of the fake and the true Selmer group). All the
arithmetic is in `ℚ(i)` (class number 1), so it is feasible, but it was not written in this time box. No rank
bound, no Chabauty.

**M2-18 (method (c); one line, from `M2_residual_pair.txt`).** `rank E(ℚ(i)) = rank E(ℚ) + rank E⁽⁻¹⁾(ℚ)`; for
the Frey curve both twists are live (root number −1, upper bound 1 each), and for every other live curve the twist
is a dead class with a checked point of infinite order; so `rank E(ℚ(i)) ≥ 2` unless a live curve has rank 0 with
infinite `Ш[2^∞]`, and in no case is `rank ≤ 1` provable: elliptic Chabauty over `ℚ(i)` is excluded.

**M2-19 (method (d); not run).** A second descent cannot help where the rank is 1. A Mordell–Weil sieve on three
rank-1 curves needs generators: on the live curves none was found (M2-14); on the dead routes and on `E_a` generators are
sections. With `E_a` the sieve is superseded by M2-15. What a sieve would prove if run: that no point of
`C(ℚ)` maps into the subgroup generated by the known points outside the listed residue classes; it becomes a
proof only with saturation of those points (as `ea_dm.py` does for `G`) and a bound on the index or height,
which again is Demjanenko–Manin.

**M2-20 (the moon shot: cost and scale; computed).**
- The twelve residual pairs with `r ≤ 500` (`M2b_ea_scan.txt`, `M2b_ea_dm_twelve.txt`): PARI's upper bound for
  `rank E_a` is 1 at one of the two ratios for 8 pairs, and `ea_dm.py` **closes all 8** (about 10 s each):
  (56,5), (236,55), (236,95), (269,100), (297,32), (379,108), (484,105), (496,79). **4 are left**: (321,64),
  (329,16), (349,116), (407,126); there `E_a` has root number +1 (rank `≥ 2`) at one ratio and upper bound 3
  with root number −1 at the other (rank 3, or rank 1 behind `Ш[2]`).
- All 2,930 pairs with `r ≤ 120`: the `E_a` route is available (rank exactly 1 at one of the two ratios) at
  **1,559 (53.2 %)**, with no class step. Of the 25 pairs that the rank-0 routes leave (M2-9.6), `ea_dm.py`
  closes **14** (`M2b_ea_dm_left25.txt`); **11 are left**: (25,24), (56,39), (61,54), (73,40), (90,17), (104,25),
  (104,33), (104,61), (113,48), (119,8), (120,71).
- So the honest residual of "rank 0 on the 17 routes, or rank 1 on `E_a`" is 11 of 2,930 pairs at `r ≤ 120`
  (given the class step at the pairs closed by rank 0, which was not run), and at least 4 of 50,765 at
  `r ≤ 500`. For those the next tools in order of cost are: the in-family two-map curves of M2-16 (needs height
  bounds on `W`), `E_a` or a live curve of rank 0 or 1 hidden behind `Ш[2]` (a 4-descent or an `L`-value), and
  the genus-2 curve of M2-17 (needs the even-degree descent). A uniform statement is not in sight: the `E_a`
  route needs `w(E_a) = −1` at one of the two ratios and a small Selmer group, again parity conditions.

Not done in the follow-up: everything marked "not run" above; a reading of Demjanenko, Manin, Serre, Stoll; the
class step at the eleven and the four pairs left (not needed for the `E_a` route, needed for any route inside
the family); any check of `ea_dm.py` itself beyond running it (its review is z26).

## 11. Third follow-up (coordinator's idea): Demjanenko–Manin on `E_a`, uniform in the ratio

Added 29 November 2026 (late). Sections 1 to 10 are unchanged. Script `M2c_uniform.py` (outputs
`M2c_uniform_sections.txt`, `M2c_uniform_data.txt`). **Kill test of this follow-up (amax unbounded with no
repair; or an identity in (U4); or a curve of genus ≤ 1 in the case `|a| = |a′|`): not met.** The bound is
bounded in the data and in the limit; none of the 24 polynomials is zero; the case `|a| = |a′|` is a single
point, not a curve. The holes that remain are named after the theorem.

Notation. `E_a`, `c = 2Sm²n²`, `φ1 = (ct², ·)`, `φ2 = (c/t², ·)` as in M2-15. Square type: the section
`G = (c, 2ck³)` (`t = 1`). Twice-square type: the section `G_d = (0, 2c·mnk)` (`t = 0`); `G_d = 2R` with `R` a
section over `ℚ(T)` (explicit halving: `−e_i = (2kmn)², (2km²)², (2kn²)²`; checked by doubling). `M = max(r, s)`.
`B, U`: Silverman's bounds as the repository computes them (`exact_last_pair.height_bounds`: Silverman 1990,
Theorem 1.1, doubled for PARI's normalisation `ĥ = lim h(x(2ⁿP))/4ⁿ`; quoted, not opened by me):
`h(X(P)) − ĥ(P) ≤ B`, `ĥ(P) − h(X(P)) ≤ U`. `K(r, s) := (B + U + 2·log c)/ĥ(G)`, resp. `/ĥ(G_d)`.

**Theorem M2-U (proved given Silverman's theorem as quoted, standard facts on the 2-descent map, and two exact
computations over `ℚ(T)`; no fitted constant enters).**
(sq) Let `(r, s)` be an exceptional pair and `(m, n)` its square-type ratio. Suppose
(H1) `E_a(ℚ) = ⟨G⟩ ⊕ E_a[2]` (rank 1, `G` a generator modulo torsion, torsion `E_a[2]`), and (H2) `K(r, s) < 48`.
Then every rational `t` at which `F0, F8, F4` are squares is `t = ±1`: every solution at the ratio is degenerate.
(tw) Let `(m, n)` be the twice-square ratio of the pair. Suppose (H1′) `E_a(ℚ) = ⟨R⟩ ⊕ E_a[2]`, and
(H2′) `K(r, s) < 24`. Then every rational `t` at which `F0, F8, F4` are squares is `t = 0` or `∞`.
In both cases the partner ratio is closed as well (Lean's `partner_forms`). No class step is used.

*Proof.* (1) *The 2-descent class.* For `P = φ1(t)`: `X − e1 = c(t² + 1) = 4m²n²·F4`,
`X − e2 = 2Sm²·F0`, `X − e3 = 2Sn²·F8`; for `P′ = φ2(t)` the same with `F0, F8` exchanged and divided by `t²`.
So at a solution both have the class `(1, 2S, 2S)`, the class of `G` (square type), resp. the trivial class
(twice-square type, `2S = 4k²`). Hence `P − G, P′ − G ∈ 2E_a(ℚ)`, resp. `P, P′ ∈ 2E_a(ℚ)` (injectivity of the
descent map on `E(ℚ)/2E(ℚ)`, standard). By (H1), `2E_a(ℚ) = ⟨2G⟩`: `P = aG`, `P′ = a′G` with `a, a′` **odd and no
torsion term**; by (H1′), `2E_a(ℚ) = ⟨2R⟩ = ⟨G_d⟩`: `P = bG_d`, `P′ = b′G_d`.
(2) *The bound.* `X(P)·X(P′) = c²` gives `|h(X(P)) − h(X(P′))| ≤ 2 log c`, so
`|a² − a′²|·ĥ(G) = |ĥ(P) − ĥ(P′)| ≤ B + U + 2 log c`, i.e. `|a² − a′²| ≤ K < 48`, resp. `|b² − b′²| < 24`.
(3) *Equal absolute values.* `P′ = ±P` gives `X(P)² = c²`, `X = ct² = c` (the other sign needs `t² = −1`), so
`t = ±1`: degenerate on the square type; on the twice-square type `F4(±1) = S = 2k²` is not a square. `b = 0` or
`b′ = 0` is `t = ∞` or `0`. So there is no curve here, only these points.
(4) *The finite list.* Otherwise `(|a|, |a′|)` is one of `(3,1), (5,1), (5,3), (7,3), (7,5), (9,7), (11,9)` (odd,
difference of squares below 48: two odd numbers with larger one `a` differ in squares by at least `4a − 4`),
resp. `(|b|, |b′|)` one of the 17 pairs `b > b′ ≥ 1`, `b² − b′² < 24` (`b ≤ 12`). `aG`, `a′G` are sections, and
specialisation is a homomorphism on good fibres, so `T = r/s` is a rational root of
`F_{a,a′}(T) = numerator of X_{aG}(T)·X_{a′G}(T) − c(T)²`. **Computed exactly** (PARI, `ellmul` over `ℚ(T)`,
`nfroots`): all 7 + 17 polynomials are non-zero (degrees 36 to 420, resp. 24 to 544); on the square type the
only rational roots are `T = 0, ±1`, which are bad fibres (`mn(m² − n²) = 0`), not ratios; on the twice-square
type there is no rational root at all. So the exceptional set `Z` is empty. ∎

**What is proved, what is computed, what is fitted.**
- *Proved by hand from the formula of `B, U`* (and checked on 2,009 curves, 0 violations):
  `B + U + 2 log c ≤ 82·log M + 32.08` (square type), `≤ 82·log M + 47.3` (twice-square type). Ingredients:
  `Δ = 2¹⁰S⁸m⁴n⁴(m² − n²)⁶`, `j = 256(m⁴ + m²n² + n⁴)³/(m⁴n⁴S²)`, `b2/12 = (2S/3)(m⁴ + m²n² + n⁴)`, and
  `|m|, |n| ≤ 2M²`, `S ≤ 4M⁴` resp. `8M⁴`, `|mn|, |m² − n²| ≤ 4M⁴` (sharper on the square type).
- *Computed exactly:* the Shioda heights `⟨G, G⟩ = 2`, `⟨G_d, G_d⟩ = 4`, `⟨R, R⟩ = 1` (from `4P`, which meets
  every fibre in its identity component: `⟨P, P⟩ = (2χ + 2(4P·O))/16`, `χ = 4`, `(4G·O) = 12`,
  `(4G_d·O) = 28`); the polynomials and their roots.
- *Quoted (not opened):* Tate's theorem (Amer. J. Math. 105 (1983)): `ĥ(G_T) = ⟨G, G⟩·log M + O(1)` on a
  family over `P¹`. With the proved bound it gives `limsup K ≤ 82/2 = 41 < 48`, resp. `82/4 = 20.5 < 24`: **(H2)
  holds for all `M > H0`, with an `H0` that is not explicit** (the `O(1)` is not).
- *Fitted (data only):* `ĥ(G) − 2 log M ∈ [0.13, 0.82]` and `ĥ(G_d) − 4 log M ∈ [0.02, 1.38]` on the 2,009
  curves; if `ĥ(G) ≥ 2 log M` and `ĥ(G_d) ≥ 4 log M` always, then (H2) holds for `M ≥ 10`, (H2′) for `M ≥ 30`.
  Observed: `K ∈ [35.7, 37.1]` (square type, 929 curves), `K ∈ [17.1, 20.0]` (twice-square type, 1,080
  curves), with no growth from `r ≤ 120` to `r ≤ 500`. (H2) is in any case one number per ratio.
- *Agreement with the per-ratio runs:* `ea_dm.py`'s `amax` (18 or 19; 37 to 39 in units of `R`) is bounded, as
  predicted; its lists are much longer than the 7 and 17 pairs because it does not use step (1) (it allows all
  `a` and all torsion); at the 24 ratios it closed, its only points are `a = a′ = 1`, resp. `b = 1, b′ = 0`.

**The holes.**
1. (H1) is still a per-ratio certificate: the rank bound (2-descent and pairing) **and the saturation of `G`,
   resp. `R`**. On the 1,835 curves of rank 1 with `r ≤ 120` and 174 more to `r ≤ 500`, `G` (resp. `R`) is not
   divisible by 2 or by any prime `≤ 13` modulo torsion (tested with `ellisdivisible`, 0 exceptions); primes
   above 13 and the torsion statement are certified only where `ea_dm.py` ran (24 ratios). A uniform
   saturation statement would need a uniform lower bound for the height on these curves (Lang's conjecture;
   Hindry–Silverman under a bounded Szpiro ratio): **not available; this is the real hole in a fully uniform
   theorem.** If `G = N·G0` with `N > 1`, the same proof gives `|a² − a′²| ≤ N²K` for multiples of `G0`, which
   is not a section; the solutions then lie on finitely many curves of `N`-division points, and nothing was
   computed for them ((U5) not done; I did not use M3's statement).
2. `H0` is not explicit. Making it explicit needs a lower bound `ĥ(G_T) ≥ 2 log M − C′` with a proved `C′`
   (local heights of the section, fibre by fibre and at infinity): not done.
3. The theorem is about the curve `C: y² = F0F8F4` only through solutions (step (1) uses that the three forms
   are squares separately); it does not determine `C(ℚ)`.
4. Rank `≥ 2` (root number `+1`, or a larger Selmer group) is outside the theorem: 1,371 of the 2,930 pairs.

**Numbers (computed; `M2c_uniform_data.txt`).** Pairs with `r ≤ 120`: (H2) and the tested part of (H1) hold at
849 square-type and 986 twice-square ratios, at one of the two ratios for **1,559 of 2,930 pairs (53.2 %)**; for
these the theorem replaces `ea_dm.py`'s step (7) by the certificate alone. Together with the 17 rank-0 routes
(M2-9.6; these need the class step, not run): 2,905 + 14 = **2,919 of 2,930**; the 11 pairs of M2-20 are left.
Sample of 299 pairs with `120 < r ≤ 500`: 151. Of the twelve residual pairs of M2-9: 8 (M2-20).

Not done: (U5); an explicit `H0`; saturation beyond the primes `≤ 13` outside the 24 ratios of `ea_dm.py`;
a second implementation of the sections and of the roots; reading Silverman 1990, Tate 1983, Shioda.
