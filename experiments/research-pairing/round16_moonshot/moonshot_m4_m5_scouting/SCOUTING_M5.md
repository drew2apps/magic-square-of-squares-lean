# M5 (scouting): density one

Written by an AI model, not read by a person. Sub-agent `m45`, round 16, 29–30 November 2026. Tier D. No census
count changes, no existing file edited, nothing sent or published. No novelty or priority is claimed. Status words
as in `SCOUTING_M4.md`. Theorems of the literature are **quoted from memory unless marked "abstract opened"**; none
was read in full in this session.

**Kill test of the lane: FAILED.** "100 per cent of exceptional ratios are excluded" is not reachable by the
present routes even conjecturally: at a quarter of the square-type ratios both `E_b` and its twist have root number
`−1` (M5-P), no theorem on Selmer distributions covers the family (M5-L), and the proportion actually closed is
0.343 to `m = 30000` and falls slowly (M5-D). Off the locus the single-class statement is heuristically true but
with exponent about 0.10 in `log m` (M5-A), and I see no way to prove it.

## 1. (i) What is known about Selmer distributions, and whether it covers this family

The second-descent curve is `E(a, b): y² = x(x + b²)(x − a²)` with `a² + b² = 2k²`, i.e. a one-parameter family over
the conic, parametrised by `(r : s)`; its `j`-invariant varies, so it is **not** a family of quadratic twists. It has
full rational 2-torsion and (generically) no rational cyclic 4-isogeny (the three products
`(e_i − e_j)(e_i − e_k)` are `−a²b²`, `2b²k²`, `2a²k²`, none a square).

| source | family | statement (as I recall it, or as the abstract says) | covers `E(a(r,s), b(r,s))`? |
|---|---|---|---|
| Heath-Brown, Invent. 1993/1994 | twists of the congruent number curve | distribution of 2-Selmer ranks; positive proportions of rank 0 and of 2-Selmer rank ≤ 1 | no (one curve, its twists) |
| Swinnerton-Dyer 2008; Kane 2013 | quadratic twists of a curve with full 2-torsion and no cyclic 4-isogeny | the same limit distribution (Kane: by natural density) | no |
| Klagsbrun–Mazur–Rubin 2013/2014 | quadratic twists, any 2-torsion structure | disparity and distribution of 2-Selmer ranks, in a non-natural ordering | no |
| Smith, arXiv:1702.02325 (2017) | twists, full 2-torsion, no cyclic 4-isogeny | `2^∞`-Selmer corank 0 or 1 for 100 per cent, half each; Goldfeld given BSD | no |
| Smith, arXiv:2207.05674, 2207.05143 (abstract of the first opened) | "twist families of Galois modules": quadratic twists of a curve, degree-`ℓ` twists | almost all quadratic twists have rank ≤ 1 under technical conditions | no: twists of one fixed module |
| Smith, arXiv:2503.17619 (abstract opened) | quadratic twists of **any** `E/ℚ` | half have `2^∞`-Selmer corank 0, half corank 1; 2-Selmer distribution, not always Poonen–Rains | no |
| Bhargava–Shankar; Bhargava–Ho, arXiv:2207.03309 (title seen, not opened) | **all** curves by height; universal families with marked points or prescribed torsion | average size of 2-, 3-Selmer groups; positive proportion of small rank | no: universal families ordered by height; ours is a thin one-parameter subfamily |
| Klagsbrun–Lemke Oliver 2014 | all curves with a rational 2-torsion point | the average 2-Selmer size is unbounded | no; a warning that averages over families with 2-torsion need not be finite |
| Wang, arXiv:1703.05909; Wang–Zhang, arXiv:2303.05058 (opened by the `exc` agent and review z45, not by me) | `y² = x(x − a²)(x + b²)`, `2(a² + b²)` a square: **the same curves**, but their quadratic twists by `n`, base curve with minimal 2-Selmer group | Legendre-matrix form of `Sel₂` (Lemma 3.5); twists of rank 0 with `Ш[2^∞] ≅ (ℤ/2)²` | the matrix at `n = 1` is Theorem B/XF-1; the density statements are along twists, not along the conic |

**M5-L (obstacle; an assessment from the search below, not a theorem).** No theorem found gives the distribution of
any Selmer group, or a positive proportion of rank 0, for a non-isotrivial one-parameter family of elliptic curves
ordered by the height of the parameter, with or without full 2-torsion. The methods of the table use that the
primes of the twisting parameter vary independently (Heath-Brown/Fouvry–Klüners character sums; Smith's grids of
primes). Here the entries of the Legendre matrix are symbols between the prime factors of **three binary quadratic
forms at the same point** `(r, s)`; even the parity of the size of the matrix is a Liouville-type function of the
sextic form `a·b·k` (XF-7), and equidistribution of such a parity is known only for forms of degree ≤ 3
(Helfgott, from memory, not opened). So even "half of the root numbers are `−1`" is unproved for this family.
Searches: see `PRIOR_ART.md` §3; two-parameter families (`a, b` free) are covered by nothing either.

## 2. (ii) The parity obstruction, and the best proportion one can hope for

By XF-1 Corollary 4 (given the 2-parity theorem; agreement with PARI's root number on 1,442 curves, review z51) the
root numbers are `w(E(a,b)) = (−1)^{|A|+|B₁|+|K|}` and `w(E(b,a)) = (−1)^{|B|+|A₁|+|K|}` (`A, B, K` the primes of
`a, b, k`; index 1 = those `≡ 1 mod 8`). Their ratio is `(−1)^{#\{primes ≡ 7 (mod 8) of ab\}}`.

**M5-P (computed on 5,356 distinct ratios, `M5_density.txt`).** Of the square-type ratios with `m ≤ 30000`: both
matrices of odd size at **1,350 (0.252)**, exactly one even at 2,703 (0.505), both even at 1,303 (0.243). The
heuristic limit is 1/4, 1/2, 1/4 (two independent fair parities). No rank-0 criterion fires where both are odd
(checked: 0 of 1,350).

**(Proved given the 2-parity theorem.)** At these 1,350 ratios the `2^∞`-Selmer corank of both curves is odd, so no
2-power descent can show rank 0 on `E_b` or on its twist; if `Ш[2^∞]` is finite both have rank ≥ 1. With the two
routes `E_b`, `E_b^{(−1)}`:

- ceiling: **about 75 per cent** of the square-type ratios (0.748 to 30000; no visible trend over the six windows:
  0.739, 0.743, 0.758, 0.756, 0.742, 0.749);
- under a Smith-type heuristic (corank 0 for 100 per cent of the even-parity curves; a theorem only for twist
  families) the ceiling would be attained curve by curve by going up the 2-power tower, not by a law: at each
  level the answer is a new matrix (2-Selmer: XF-1; next: Cassels–Tate, XF-3/4 in the prime case only);
- the class step is not the limit: with the computed first descent `d0·d8 = 2` holds at every tuple left at 1,147
  of 1,147 square-type ratios to 6400 (`SCOUTING_M4.md`, M4-D 6); with the closed criteria (Theorem E, Theorem G,
  S3 together) it holds at 0.853 of the ratios to 30000;
- the other quartics of the case split (`q₊·L1·L4`, `q₊·L2·L3`, with their classes `d`) are further curves with
  root numbers of their own; if those behaved independently the 25 per cent would shrink, but X8's R9 found no
  rank-0 summand among the twists of `E_b` by the other Theorem-E classes on its data, and **no family-wide data
  for the other two quartics on the locus exist in the repository. Not done here.** At rank ≥ 1 on both
  summands the curve over `ℚ(i)` has rank ≥ 2 and Chabauty over `ℚ(i)` (degree 2) does not apply.

## 3. (iv) First computation: the proportion closed, by route and by window

`M5_density.py` (criteria only: Legendre matrices, the pairing law XF-4, Theorem E's `cand`, Theorem G's
`crit_side`, S3 re-implemented from XF-8's text). It reproduces the recorded counts exactly: 5,356 ratios; rank 0
by XF-1 2,030, with XF-4 2,153; U 1,162; U′ 1,695; S3 3,436; XF-8 1,331; U′ ∪ XF-8 1,774; all routes with the
pairing law on every class step 1,838. Every "closed" is conditional on what the routes depend on (step (C) = X8's
R3, Theorems E, G, the quoted pairing formula), exactly as in `x8_exceptional_rank/` and `exceptional_family/`.

**M5-D (computed; proportions of the ratios of each window).**

| window of `m` | ratios | parity allows | rank 0 (2-descent) | rank 0 (+XF-4) | class step | U | U′ | XF-8 | all routes | all / parity allows |
|---|---|---|---|---|---|---|---|---|---|---|
| (0, 5000] | 890 | 0.739 | 0.420 | 0.451 | 0.872 | 0.263 | 0.361 | 0.303 | **0.389** | 0.526 |
| (5000, 10000] | 898 | 0.743 | 0.381 | 0.410 | 0.842 | 0.216 | 0.313 | 0.242 | **0.344** | 0.463 |
| (10000, 15000] | 890 | 0.758 | 0.388 | 0.415 | 0.862 | 0.234 | 0.331 | 0.263 | **0.357** | 0.471 |
| (15000, 20000] | 895 | 0.756 | 0.370 | 0.392 | 0.853 | 0.202 | 0.309 | 0.232 | **0.339** | 0.448 |
| (20000, 25000] | 894 | 0.742 | 0.364 | 0.378 | 0.834 | 0.198 | 0.287 | 0.221 | **0.313** | 0.422 |
| (25000, 30000] | 889 | 0.749 | 0.352 | 0.367 | 0.857 | 0.189 | 0.297 | 0.229 | **0.317** | 0.423 |

Cumulative proportion closed by all routes: 0.503 (`m ≤ 1000`, 179 ratios), 0.423 (3000), 0.389 (5000), 0.366
(10000), 0.363 (15000), 0.357 (20000), 0.348 (25000), **0.343 (30000; 1,838 of 5,356)**.
Twice-square type (partners `(m+n, m−n)`, closed with their partner): 3,792 ratios with `m ≤ 30000`, 1,338 closed
(0.353); windows of 10000: 0.382, 0.333, 0.344.

**Trend.** Downward and slow: the parity ceiling and the class step are flat; what falls is the proportion of
invertible Legendre matrices (0.420 → 0.352), as the number of prime factors grows (by `ω(abk)`: 0.592 at 3 primes,
0.444 at 4, 0.372 at 5, 0.362 at 6, 0.378 at 7), and the share of the prime-case pairing law (0.031 → 0.015).
Heuristic: a random alternating matrix of even size over `𝔽₂` is invertible with probability tending to
`∏_{j ≥ 1}(1 − 2^{1−2j}) ≈ 0.419`, and the block shape (zero diagonal blocks; corank at least the imbalance of the
blocks, XF-1 Corollary 2) lowers it; so "rank 0 by the 2-Selmer group alone" should tend to a limit below
`0.75 × 0.42 ≈ 0.31` of all ratios, and the routes of this round to a limit below that times the class-step
proportion. The data (0.317 in the last window, with the pairing law still contributing) are compatible with a
limit between 0.2 and 0.3. **This is a reading of six windows, not a fit.**

## 4. (iii) The `τ^±` laws and which density statements are meaningful

**On the locus the local laws say nothing.** LL-2, LL-5, LL-7 are conditions for the tuples of the ratio 4:3 to pass
at 2, 5, 7 at another ratio. On the locus the tuples to test are the ratio's own degenerate tuples, which pass
everywhere (they are tuples of rational points; 1,954 of 1,954 in `M4_analyse.txt`). No local law can exclude a
positive proportion of the locus. (And under H the tuples of 4:3 themselves pass at infinitely many square-type
ratios: M4-H.)

**Off the locus, one class.** The criterion of `COMPLETE.md` §7 item 5: `S(m, n)` is the solution set of a linear
system over `𝔽₂` with
- unknowns: the primes `≡ ±1 (mod 8)` of `mn(m² − n²)`; their number `t` has normal order `2·log log m` (four
  linear forms, half of the primes each);
- equations: one for each odd prime of `(m² + n²)·W` (`W` the octic), plus a bounded number (at 5; the rows `R`, `N`
  of the good-prime table); their number `e` has normal order `3·log log m` (`m² + n²`: two roots at half of the
  primes; `Q1`, `Q2`: four roots each at the primes that split in `ℚ(ζ12)`, a quarter of the primes).

**M5-A (heuristic; assumes the symbols behave as independent fair bits and `t`, `e` as independent Poisson
variables of means `2L`, `3L`, `L = log log m`).** A random inhomogeneous system with `e` equations and `t`
unknowns is soluble with probability about `2^{−(e−t)}` when `e > t` and about 1 when `e ≤ t`. The dominant event is
`e ≤ t`, a large deviation of probability `exp(−(√3 − √2)²·L)` up to lower-order factors (the tilt
`θ = −log 2` would put the optimum at `e − t < 0`, so the boundary `e = t` dominates). Hence

    P(S(m, n) ≠ ∅ | points everywhere)  ≈  c · (log m)^{−(5 − 2√6)} · (lower order),     5 − 2√6 ≈ 0.101.

It **tends to 0**, but between `m = 5000` and `m = 15000` the predicted change is a factor
`(9.62/8.52)^{−0.101} ≈ 0.988`, invisible against the observed 1.45, 1.53, 1.57 per cent; at `m = 10^{100}` the
factor would be about 0.72. So "no visible decline to 15000" (COMPLETE §7, items 3, 7) is what the linear algebra
predicts, and `LAST_PAIR.md` §17's "no statement of density 1 for one class" should read: density 1 is expected,
at a rate no computation will show. **Not done:** a simulation of the model at the actual sizes; the constant `c`.

**Is it provable?** (obstacle; assessment.) Theorems C, C′ turn the question into the rank of a matrix of Legendre
symbols between the prime factors of `m, n, m ± n` and those of `m² + n², Q1, Q2`. Erdős–Kac and Selberg–Delange
give the **number** of prime factors of each form; what is needed is cancellation in sums of products of Jacobi
symbols `(p/q)` with `p | mn(m² − n²)`, `q | (m² + n²)Q1Q2`, where `q` is not a free variable but a divisor of a form
of degree 2 or 4 at the same `(m, n)`. The known proofs of this kind (Heath-Brown, Fouvry–Klüners; from memory)
need both entries of the symbol to range over independent integers. I know no version for divisors of binary
forms of degree 4. So: not provable by a count of that type with what I know; an upper bound for the first
moment `E[#S]` does not help either (the mean is dominated by rare ratios with large `S`; in the model
`E[2^{t−e}] = e^{L/2}` grows).

**The meaningful statements, in order of strength.**
1. Off the locus, one class: `S(m, n) = ∅` for 100 per cent (heuristic, exponent 0.101; unproved).
2. Off the locus, four classes: the tuple descent set is empty for every ratio tested (every coprime ratio with
   `m ≤ 15000`, `COMPLETE.md` §7); for **all** ratios it fails under H (LG-H); for 100 per cent it is plausible and
   unproved; the density of failures predicted by LG §10 is of the order `10⁻¹⁷`.
3. On the locus, strict descent claim: true at 1,954 of 1,954 ratios to 6400, false under H at infinitely many
   (M4-H); density 1 plausible, unproved.
4. On the locus, "closed": at most about 75 per cent by `E_b` and its twist (M5-P); 34 per cent achieved to 30000,
   falling.

## 5. Not done

A reading by a person. No source of §1 was read in full; the rows "from memory" may be imprecise in hypotheses
and years. The other two quartics on the locus. A simulation of M5-A. The proportion closed beyond 30000. The
two-parameter family (free `a, b`). Nothing in Lean.
