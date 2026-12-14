# Moonshot, part 2 (7–8 December 2026): the surface W, taken as true

Written with Claude (an AI model). Assumes the corner law of `NOTE.md`, so that every magic square of squares lies on
W. Computations with PARI 2.17.4 (`ellrank`, `elltors`, `ellfromeqn`); no person has read this; nothing is in Lean.
Tier D, conditional.

## 1. W as four Gaussian conditions

With `τ² = s1 + i·s2` and `σ² = t1 + i·t2`, the four corners of the square are squares exactly when the four Gaussian
integers

    Z1 = s1·σ² + s2·σ̄²,   Z2 = s1·σ² − s2·σ̄²,   Z3 = t1·τ² + t2·τ̄²,   Z4 = t1·τ² − t2·τ̄²

have square norms. Equivalently, `N(Z1) = (t1(s1+s2))² + (t2(s1−s2))²`, and so on: four Pythagorean conditions.
In angle form (`A = 4·arg τ`, `B = 4·arg σ`): `sin A·cos B` and `cos A·sin B` are both sines of twice a rational
angle. W is symmetric under `τ ↔ σ`.

**Where the degenerate points are.** All 131,200 points of the control search lie where `τ` or `σ` has angle a
multiple of `π/4`. The fibres over those special values are the 128 conics. Over any other `τ` the degenerate points
are `t1/t2 ∈ {0, ∞}`.

## 2. The fibre over a fixed τ

For fixed `τ`, write `x = t1/t2`. The fibre is cut out by five quadratic forms in `(t1, t2)` being squares:

    C1 = (s1+s2)²t1² + (s1−s2)²t2²     C2 = (s1−s2)²t1² + (s1+s2)²t2²
    C3 = (s1²+s2²)(t1²+t2²) + 2(s1²−s2²)t1t2     C4 = the same with −     Wt = t1² + t2²  (σ² a square)

So the fibre is a (ℤ/2)⁵ cover of ℙ¹ branched at 10 points, of genus 49. Its 10 elliptic quotients are
`y² = Ci·Cj`. The automorphisms `x ↦ −x` (swaps C3 and C4) and `x ↦ 1/x` (swaps C1 and C2) give:

- `E13 ≅ E14 ≅ E23 ≅ E24`: four independent maps from the fibre to one elliptic curve;
- `E1w ≅ E2w` and `E3w ≅ E4w`: two maps each;
- `E12` and `E34`: one map each, torsion `ℤ/4 × ℤ/2` for `E12`.

None of these is isotrivial: the j-invariants vary with τ. For `E1w`, the j-invariant has the factor `λ⁴ + 14λ² + 1`.
That is the octic `W(m, n)` of `docs/COMPLETE.md`.

## 3. Closing fibres

**Rule.** If one quotient `y² = Ci·Cj` has rank 0 (`ellrank` upper bound 0), all its rational points are torsion.
They are listed by a search that counts the points found against the torsion order (`fibres2.py`). If none of those
points other than `x = 0, ∞` makes all five forms squares, the fibre has only degenerate points.

**Results** for every primitive `τ = r + is`, `0 < s < r ≤ 13`, `r − s` odd (37 fibres; the rest follow by units,
conjugation and the factor `1+i`):

- **23 fibres are certified empty** of non-degenerate points. In every case the point count matches the torsion
  order. The quotients used were `E12` or `E34`.
- **14 fibres are "bad"**: no quotient of provable rank 0. They are (4,1), (5,2), (8,7), (9,4), (10,1), (10,3),
  (11,2), (11,8), (11,10), (12,7), (12,11), (13,6), (13,8), (13,10). In each one some elliptic factor has rank below
  its number of maps: `E13` of rank ≤ 3 with 4 maps, or `E1w` or `E3w` of rank 1 with 2 maps. So Demjanenko–Manin
  applies fibre by fibre. That has not been carried out here.

**Consequence (conditional on the corner law).** Since W is symmetric in `τ` and `σ`, a non-degenerate magic square of
squares needs both `τ` and `σ` bad. In this range the bad share is 14 of 37.

## 4. What this does not do

- No uniform argument: the share of bad fibres grows with height (4 of 18 up to r ≤ 9, 14 of 37 up to r ≤ 13), as
  expected for families with full 2-torsion where root numbers vary. So the original wall comes back in the same
  shape: on W, fibre by fibre, rank-0 or Demjanenko–Manin closures, with no control over all fibres at once.
- Each condition `y² = Ci·Cj` on both fibrations defines a K3 surface (a double cover of ℙ¹ × ℙ¹ branched along a
  (4,4) curve). W is the fibre product of several of them. K3s with positive-rank elliptic fibrations usually have
  dense rational points, so no single K3 is a contradiction.
- Everything rests on the corner law, which is proved in Lean for m ≤ 1000 and computed for m ≤ 15000.

## 5. Next, if pursued

1. Demjanenko–Manin on the bad fibres with `E13` (rank 3, 4 maps), using the repository's DM code from the census.
   That would certify more fibres empty and give a "W-census".
2. A parity or Selmer argument that every fibre has either a rank-0 quotient or a factor of rank below its number of
   maps. Unlikely to be uniform, but it is the precise statement the data suggest.
3. Prior art: O. M. Cain, arXiv:1908.03236 (Gaussian-integer case); also search for "magic square of squares" with
   K3 or fibre product.

Files: `fibres.py`, `fibres2.py`, `fibres.json`, `ranks1.py`, `jinv.py`.
