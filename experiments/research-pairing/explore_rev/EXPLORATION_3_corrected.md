Written by an AI model, not read by a person.

# Mixed curves, the modular picture, and where the difficulty sits (third note), corrected after review z14

27 November 2026 (UTC). Corrected copy of `../explore3/EXPLORATION_3.md` (written by an AI model with two
sub-agents). Sections 1, 2 and 4 were reviewed by the AI reviewer z14 (`reviews/review_z14.md`); section 3 was not
reviewed. Not read by a person. Tier D; no count changes. Every change is listed in `CHANGES.md` and marked
"[z14]" here. Counts printed by the session's programs are lines of the pilot's files unless a distinct count is
given.

## 1. The mixed curve: on the soluble pairs tested, a Rédei symbol with the octahedral invariant

With `(A, B, C) = (m² − n², 2mn, m² + n²)`, `R± = C² ± AB`, `W = R₊R₋ = m⁸ + 14m⁴n⁴ + n⁸`: the mixed
curve is `y² = (x − e1)(x − e2)(x − e3)` with `e2 − e1 = 2R₋`, `e3 − e1 = 2R₊`, `e3 − e2 = 4AB` exactly, on
all 804 printed models of the pilot; in the triple it is `y² = (x + 2C²)(x − 2AB)(x + 2AB)`.
[z14] The four "mixed curves" `E_0L, E_0U, E_8L, E_8U` of a ratio are one curve (the pilot prints the same model
four times; the four names test different classes `d_j·d_k`), and partner ratios `(m, n)`, `(m + n, m − n)` give
isomorphic curves. So the 804 models are 201 ratios and **160 distinct curves**.

- **A general implementation of Cassels' pairing** (`cassels.py`: conics by `qfsolve`, local points
  by search, the real place by signs) gives −1 on all 6,776 mixed kill lines of the pilot, and on
  all 1,280 + 874 lines of `E_08`, `E_LU`. [z14] In distinct cases: the 6,776 lines are 1,183 distinct
  (ratio, `a`, `b`) and 1,009 distinct (curve up to isomorphism, `a`, `b`); the 2,154 lines are 133 + 111 = 244
  distinct cases. Outside the pilot, z14 found `cassels.py` equal to the repository's `DFull` on 16,401 of 16,401
  pairs on 134 mixed curves; this checks the implementation, not the theory (both implement the same formula).
  Controls on 300 lines: `⟨a, a⟩ = 1`, `⟨a, T_i⟩ = 1` for the
  three points of order 2, symmetry; four seeds give the same value and the same local factors on
  200 lines (`task1.log`, `extra_checks.log`).
- **Classes `(1, d, d)`** (first component at `e1`): the quartic
  `w² = d·t⁴ + 8C²·t²z² + (16A²B²/d)·z⁴` has a conic which becomes, with `s = dT + 4ABZ`, `D = dT − 4ABZ`,

      R₊·s² − R₋·D² = 2AB·d·w² ,

  and this conic has a point exactly when `d` is a norm from `ℚ(√W)` (everywhere locally). [z14] Two corrections.
  (i) That quartic is the covering of class `d` of the 2-isogenous curve `Y² = X(X² + 8C²X + 16A²B²)`, not the
  2-covering of `(1, d, d)` on the mixed curve itself; that its tangent form gives the pairing is the
  compatibility of the pairing with the isogeny, tested here, not proved. (ii) "`d` a norm" is the condition for
  the conic, not for `(1, d, d) ∈ Sel²`: on z14's 134 curves the set `V = {d : (1, d, d) ∈ Sel²}` lies inside the
  norms `N` on 134 of 134 and equals `N` on 0 of 134 (`dim V` 1 to 8, `dim N` 3 to 10); the rest are the local
  conditions at 2 and the primes of `AB`.
  The pairing of `(1, d, d)` with `(1, β, β)` computed from the tangent form of this conic equals the general
  pairing on 2,995 + 2,784 pairs, no disagreement (`task23_*.log`). [z14] The two runs are seed 11 (60 ratios, 57
  curves) and seed 12 (201 ratios, 160 curves, containing the 57), so they are not independent; 370 + 529 of the
  pairs are diagonal `(d, d)`; the comparison is with `cassels.py`, not with `rank_second`. Outside the pilot z14
  found 558 of 558 against `DFull`. The set of such `d` has dimension 2 to 8 on the pilot's 160 curves (1 to 8 on
  z14's 134); the same linear algebra reproduces the pilot's dimension of Sel² on all of them.
- **Rédei form.** When `x² − d·y² = β·z²` has a rational point `(x0, y0, z0)`, the pairing equals

      ∏_{p | W, odd exponent}  ( (x0 + y0·√d) / p ) ,

  the Legendre symbol at `p` of `x0 + y0·s`, `s² ≡ d (mod p)`. This held on 14,160 of 14,160 pairs
  and on 16,638 of 16,638 in a second run. [z14] These are 747 + 13,413 and 902 + 15,736 (the sample of the
  previous item plus "extra" pairs), on the same 57 and 160 curves, so not two independent samples; 84 and 105 of
  the first parts are trivial (`d = 1`, `β = 1` or `d = β`); the comparison is with `cassels.py` only. That the value
  did not depend on the sign of `s` or on the solution (14 solutions per pair) is forced by the arithmetic (the odd
  primes of `W` are `≡ 1 mod 12`, `W ≡ 1 mod 8`), so it is not evidence; and the controls `S·J(−1)`, `S·J(2)` of
  `task23.py` are identically true and test nothing. Outside the pilot, against `DFull`: 863 of 863 soluble pairs
  on 134 curves (823 with `d ≠ β`, 169 with value −1).
  By z14's argument (elementary; checked by nobody else) the product is a well-defined function of `(d, β)` and
  equals Stevenhagen's Rédei symbol `[d, β, W]` (arXiv:1806.06250, Theorem 1.1 = 7.9, Definition 7.8).
  [z14] **Where `x² − d·y² = β·z²` has no point, no Rédei symbol is defined.** This is the case for 2,248 of the
  first 2,995 pairs. There `(d, β)_v = −1` at some place, and Stevenhagen's condition (1) asks for all three
  Hilbert symbols `(a, b)_v`, `(a, c)_v`, `(b, c)_v` to be trivial; it is symmetric, so neither `[d, β, W]` nor
  `[W, d, β]` is defined. The sentence of the first version, "only the second reading is defined", was wrong. On
  those pairs the pairing is computed (by the conic over `ℚ(√W)`), but it is not a Rédei symbol in Stevenhagen's
  sense (in z14's sample: 4,279 such pairs, 1,266 of them with pairing −1).
- So on the pairs with first component 1 for which `x² − d·y² = β·z²` is soluble, the pairing on the mixed curve
  is, in every case tested, a Rédei symbol whose third entry is the octahedral form `W`, and not a product of
  Legendre symbols of the primes of the ratio. This is tested, not proved (see `EXPLORATION_5_corrected.md` §1 for
  what is and is not derived). [z14] It covers none of the pilot's kills: every mixed kill line has `a` with first
  component 2 (6,776 of 6,776 lines). The killing classes `b` of the pilot have first component 1 on 2,760 lines,
  2 on 488, another divisor of `2R₊R₋` on 3,528; in distinct (curve, `a`, `b`): 400, 79, 530.
- **Where degenerate ratios show up here.** With `α1 = m(m + n)`, `β1 = n(m − n)`, `α2 = m(m − n)`,
  `β2 = n(m + n)`: `α1β1 = α2β2 = AB/2`, `R₊ = α1² + β1²`, `R₋ = α2² + β2²`, and
  `m² + n² = α1 − β1 = α2 + β2`. So `x² − α2·y² = β2·z²` and `x² − α1·y² = −β1·z²` have the point
  `(√(m² + n²), 1, 1)` exactly when `m² + n²` is a square. Not yet used.

## 2. The modular picture (checked by hand; rechecked symbolically by z14, with two rewordings)

The `r`-line (`r = m/n`) is the modular curve `X(4)`: its six cusps are `r ∈ {0, ∞, ±1, ±i}`, the
zeros of `mn(m⁴ − n⁴)`; [z14] the octahedral group `S4 = PSL2(ℤ/4)` is the group that permutes these six cusps
(the automorphism group of the line itself is `PGL2`, and only a dihedral group of order 8 of the octahedral
group is defined over `ℚ`: `r ↦ ±r^{±1}`, `±((r + 1)/(r − 1))^{±1}`); `E_08: y² = x(x − A²)(x − C²)` has
six fibres of type `I4` there and all its 4-torsion over `ℚ(i)(r)` (the halves of `(0, 0)` are
`x = ±AC`, `y = i·AC(C − A)`), so it is the elliptic modular surface of level 4, a K3 surface;
`E_LU` is its twist by −1. `E_mix` is another elliptic K3 over the same line, with twelve fibres
`I2` (at four cusps and at the eight zeros of `W`; [z14] these are the points where `j(E_08) = 0`, while on
`E_mix` itself they carry `I2` fibres, `j = ∞`) and a section of infinite order (z14: infinite order checked at
5 specialisations). The four corner forms vanish on the graphs of eight automorphisms of `X(4)`
(`t = ±i·r`, `t = ±i/r` and their conjugates by `x ↦ (x − 1)/(x + 1)`); the exchange of the two ratios
is `γ ↦ γ⁻¹` (not checked by z14). Each pair surface `y² = F_j·F_k` is a K3 with two elliptic fibrations, one over each
ratio. I know no method that uses this for rational points.

## 3. The panel (one agent as statistician, surface geometer and referee; with web search). Not reviewed

- **A density theorem is plausible, "100 per cent" probably is not**: the number of locally allowed
  tuples and the size of the radicals are bounded in distribution, so a positive proportion of
  ratios should keep a tuple in every radical; the pilot already has two such ratios (they are partners under
  `(m, n) → (m + n, m − n)`, so one example seen twice: review z13, finding 8).
- Closest theorems are for twists of one curve (Smith; Kane) and do not apply: the family is not a
  twist family and has a rational point of order 4. Structurally nearest: Koymans–Pagano
  (arXiv:2412.01768). Needed and not found anywhere: joint equidistribution of Legendre symbols
  among primes of `m, n, m ± n, m² + n²` at one `(m, n)`, and of quartic symbols at the Gaussian
  primes of `m + ni` (sums of "spin" type).
- Rejected: Brauer–Manin on the surface; a Hilbert-modular reading (Chern numbers do not fit a
  quotient of a bidisc); Chabauty at degenerate ratios; Bombieri–Lang.
- Its honest answer on (R) for every ratio: no known route; through pair curves it needs the
  Mordell–Weil group modulo 2 of every member of a non-isotrivial family.

## 4. Where the difficulty sits: the parity of the two Frey curves (`rank0.py`, `rank0.txt`)

Rank 0 of `E_08` or of `E_LU` excludes a ratio (their eight torsion points lie over
`t ∈ {0, ±1, ∞}`). With the general code (Sel² and the pairing), on 150 random non-degenerate
ratios with `m ≤ 3000` and a 2-adic point: the bound is 0 on `E_08` for 37, on `E_LU` for 34, on at
least one for 62 (41 per cent). The parities of the two bounds are (even, even) 36, (even, odd) 47,
(odd, even) 41, (odd, odd) 26. So for about five ratios in six one of the two curves has an even bound.
[z14] What an even bound means: bound 0 proves rank 0, with no hypothesis on Ш (62 of the 150 ratios have bound 0
on at least one curve). For an even bound `≥ 2`, if `Ш[2^∞]` is finite, the alternatives are rank 0 with Ш
containing `(ℤ/4)²`, or rank `≥ 2`; neither is a consequence of the parity. (The first version said such a curve
"should have rank 0 or a large Ш"; that is the minimalist heuristic, and its two halves are the same branch.)
**The hard ratios are those where both bounds are odd** (26 of 150 here; a quarter is the natural guess), where
both curves have a point of infinite order if `Ш[2^∞]` is finite.
[z14] Checks. The bounds equal those of the repository's `rank_second` on 150 of 150 of these ratios; an
independent draw (seed 6, 150 ratios) gives bound 0 on `E_08` for 43, on `E_LU` for 47, on at least one for 77, and
parities 40 / 37 / 41 / 32. `rank0.py` counted a pairing entry that the engine fails to decide (value `None`) as
−1, which would raise the pairing rank and could fake a bound 0. The corrected `rank0.py` of this folder refuses
such a ratio ("undecided") instead; rerun: **no entry is undecided and no number changes** (37 / 34 / 62 and
36 / 47 / 41 / 26; `rank0.txt`).
On 80 ratios of square type the numbers are similar. [z14] The first version's "rank 0 on one curve for 38" is not
reproducible: the height used was not recorded and no height tried gives it; at `H = 3000` the count is 40 (bound
0 on `E_08` for 24, on the other curve for 26; parities 19 / 23 / 18 / 20), which the corrected script reproduces.
A magic square of squares needs positive rank on `E_08`, `E_LU` at both of its ratios.

## 5. What I would do next

1. Write the bad-prime laws of tuples (I1) as linear conditions, next to `S′` and `Θ` of the second
   note and the Rédei symbol above. Then "which tuples survive" is linear algebra over `𝔽₂` with
   symbols as entries, and the failure rate `f(H)` the panel asks for can be computed to large
   height without any descent code.
2. Prove the Rédei form of section 1 and find the classes with first component not 1. [z14] Status after
   explorations 4 and 5: an intermediate identity (Theorem B) is proved given Cassels' formula; the local factors
   above 2, ∞, `d`, `β`, the primes of `z0` and the bad primes of `AB` are not computed, so the Rédei form is still
   tested, not derived; Stevenhagen's paper states no product formula of the needed kind.
3. Restrict attention to the both-odd ratios of section 4: describe them by root numbers (a
   count of primes `≡ 3 mod 4` of `mn(m² − n²)` and a term at 2), and test whether the local
   conditions of a solution correlate with that parity.

## What was not done (added)

- The Rédei form is not derived (section 1); first component 2, the case of every kill of the pilot, is not
  covered; pairs with `x² − d·y² = β·z²` insoluble have no symbol.
- Section 3 was reviewed by nobody.
- The square-type count of section 4 in the first version (38) cannot be reproduced.
