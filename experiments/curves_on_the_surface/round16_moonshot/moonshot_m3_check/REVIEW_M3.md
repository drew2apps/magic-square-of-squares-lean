Written by an AI model, not read by a person.

# Hostile review of section 10 of `moonshot_m3_bombieri_lang/MOONSHOT_M3.md` (Theorem M3-12)

Sub-agent `m3check`, round 16, 30 November 2026. Tier D (unreviewed). Nothing was sent or published; no existing
file was edited; no count of the census changes; no novelty or priority claim. Findings are named CK3-n.

**Verdict in one paragraph.** I tried to break Theorem M3-12 at every step named in the brief and did not
succeed. The decisive claim, that `ω_4` is regular on the whole minimal resolution `Ṽ`, was re-derived without
the report's local criteria, by exact computation in local coordinates upstairs (CK3-2), and confirmed by a
separate numerical test on tangent vectors of `V ⊂ P^8` and of its blow-up at the nodes (CK3-3). The integration
of the web is correct and can be stated so that no Legendre-transform caveat remains (CK3-4). The genera are
correct (CK3-5). Two searches that do not use the first integral find nothing else (CK3-6). The two papers do not
contradict the statement and do not contain it (CK3-8). **M3-12: holds, with three small fixes to the write-up
(none changes the statement).** "Proved" here still means: an argument written out by an AI model plus exact
computations by sympy and PARI, read by no person.

Status words: **proved** = argument written out below, depending on the exact computations named; **computed**
= output of a script of this folder (exact unless said otherwise); **tested** = numerical or finite-field
experiment, with counts; **as read** = from a paper through a summarising page reader; **not done** = not done.

## Verdict per statement

| statement | verdict | evidence |
|---|---|---|
| plane model (10, 10.1 item 1) | **holds** | CK3-1 (computed, exact) |
| M3-L items 1, 2, 3, 5 | **holds** | re-derived by hand; CK3-2 does not use them and agrees |
| M3-L item 4 (node criterion) | **holds with a fix**: "if", not "if and only if" | CK3-2, fix F1 |
| M3-W, `ω_4` regular on `Ṽ` | **holds** | CK3-2 (exact), CK3-3 (tested, 37 families of approach) |
| M3-W, `ω_3`: regular on the smooth locus, simple poles on 64 exceptional curves, first integral, resultant | **holds** | CK3-2, CK3-3, CK3-7 |
| M3-W, "`ω_3` spans the only non-zero piece of degree 3", uniqueness of `ω_4` | **not checked** | (M3-D) |
| M3-12 | **holds with fixes F2, F3** (write-up only) | CK3-1 … CK3-6 |
| Corollary on polynomial/rational-function families | **holds given M3-12**, with fix F4 (one sentence) | below |
| M3-14, first statement (`ω_4` has no zero on a curve of genus 1) | **holds**, with fix F5 (the centre line: 3 + a cusp, not 4) | CK3-5, CK3-7 |
| M3-14, the sextic statement; 10.6 (`H_4`, `H_6`); M3-D | **not checked** | not used by M3-12 |

## CK3-1. The plane model (computed, exact; `ck1_plane_model.py`)

- The space of 3×3 magic squares is 3-dimensional; the Lucas square has the nine entries `E + iα + jβ`,
  `i, j ∈ {−1,0,1}`; corners of the square are the cells `(±1,0), (0,±1)`, edges `(±1,±1)`, centre `(0,0)`.
- The nine forms satisfy 6 independent linear relations: `V = {x_c² = ℓ_c}` is the intersection of six quadrics
  in `P^8`, and `V → P^2` is the quotient by the sign changes, `(Z/2)^9/±1 = (Z/2)^8`.
- 20 points lie on two or more cell lines: 12 on exactly two, 8 on exactly three (the 8 lines of the 3×3 grid of
  indices), none on four. The centre line `E = 0` (the line at infinity of the chart `E = 1`) carries 4 triple
  points and no double point; a corner-cell line 2 triple and 4 double points; an edge-cell line 3 and 2.
- Jacobian criterion, for every possible set of vanishing coordinates: rank 6 (smooth) when no, one or two
  (double point) coordinates vanish; rank 5 over the 8 triple points. There the third form is `−ℓ_1 + 2ℓ_2`, so
  locally `z_3² = −z_1² + 2z_2²`: an ordinary double point. `8 × 2^6/2 = 256` nodes, and nothing else is singular.
- Ramification index 2 along each of the nine curves `x_c = 0` (stabiliser = one sign change).
- The projective symmetries of the arrangement form a group of order 8; with the sign changes, 2048 (the order
  Auel–Singer give for `Aut V`, Theorem 1, as read). The lines `α = 0`, `β = 0` form one orbit; `α = ±β` another.

## CK3-2. Regularity of `ω_4` on `Ṽ`, directly (computed, exact; `ck2_regularity_symbolic.py`)

Set-up (my own; the criteria of 10.1 are not used). In homogeneous form `ω_4 = N_4(w)/(E²·P_8)` with
`w = P × dP` and `P_8` the product of the eight non-central cells (checked equal to the report's formula in the
chart `E = 1`; degree 10 over degree 10). So the tensor can be evaluated with any polynomial lift of
`(E, α, β)`; numerators and denominators are polynomials and only valuations are needed.

- *Smooth locus.* For each of the 36 pairs of cells `c_1, c_2`, with a third cell `c_3` not concurrent:
  `X_1 = x_{c1}/x_{c3}`, `X_2 = x_{c2}/x_{c3}` are local coordinates on `V` wherever no other cell vanishes.
  Result: **0 of 36 pairs show a pole along `X_1 = 0` or `X_2 = 0`**; the order of `ω_4` along each of the 9
  ramification curves is exactly 0 (no pole, no zero), including the centre line `E = 0`; regular at the points
  over **12 of 12** double points. A symmetric differential on a smooth surface without polar divisor is regular,
  so `ω_4` is regular on the smooth locus of `V`.
- *Nodes.* At each of the 8 triple points: `Z_1 = s²−t²−2st`, `Z_2 = s²−t²+2st`, `Z_m = s²+t²` parametrise the
  cone (`Z_1² + Z_2² = 2Z_m²`); blow-up in both charts, coordinates `(z, h)`, `z = ζ²`. Result: at **8 of 8**
  triple points the order of `ω_4` along the exceptional curve is exactly 0, the coefficients are functions of
  `z`, and the order along the strict transforms of the three ramification curves through the exceptional curve
  is ≥ 0 in both charts. So `ω_4` is regular at every point of each of the 256 exceptional curves.
- *Controls.* `db⁴/D`: poles of order 2 along 6 ramification curves and along the exceptional curves over 4 triple
  points. `ω_4/(1−a)`: pole of order 2 along one ramification curve and one family of exceptional curves. `ω_3`
  (with its half-twist): no pole on the smooth locus; orders along the exceptional curves `0, 1, 0, 0, 1, 0, −1,
  −1` (rows, columns, two diagonals): **simple poles exactly over the two triple points `E = 0, α = ±β`**, as the
  report says (its `ν = 3, 5, 3, 3, 5, 3, 1, 1` is the same list, `order = (ν − 3)/2`).

## CK3-3. The same, numerically (tested; `ck3_regularity_numeric.py`)

No local coordinates: `|ω(v)|` is maximised over unit tangent vectors of `V ⊂ P^8` (ambient metric), resp. of
the strict transform in the blow-up of the ambient affine space at a node, at points at distance `~ε` from the
special locus, `ε = 10⁻² … 10⁻⁶`, 60 digits; the slope of `log max` against `log ε` is rounded to an integer.
Families of approach: 9 ramification curves, 12 double points, 8 triple points (general point of the
exceptional curve), 8 triple points (a point where a ramification curve crosses the exceptional curve);
6 points × 12 vectors × 5 values of `ε` each. **`ω_4`: slope 0 in 37 of 37 families** (bounded, and not tending
to 0). The slopes of `ω_3` and of the two controls reproduce the exact orders of CK3-2 in every family where a
pole or a zero was found exactly (e.g. −1, −1 for `ω_3` on the two diagonal triple points; −2 for the
controls; +12 for `db⁴/D` at the triple point `(0:1:0)`).

## CK3-4. The web (proved, given the exact identities of `ck4_web.py`)

1. `Q(a, ap−u; 1, p) = 2apu(p²−1) + (u²−1)(u²−3p²)`: true (computed).
2. With `C = p(p²−u²)/(u²−1)`: **`C_p + a·C_u = −Q/(u²−1)²` identically** (computed). Let `Γ` be an irreducible
   plane curve, not a line, with `ω_4|_Γ = 0`. On an arc `b = b(a)`: `p = b′`, `u = ap − b`, `du/da = a·p′`, so
   `dC/da = p′·(C_p + aC_u) = 0` wherever `u² ≠ 1`. If `u² ≡ 1` on `Γ`, all tangent lines pass through
   `(0, ∓1)` and `Γ` is a line. So `C` is constant on `Γ`: every tangent line of `Γ` is a point of one cubic
   `p³ + c = u²(p + c)`, and the dual curve `Γ^∨` (irreducible, not a point) is a component of that cubic, not a
   line; `Γ = (Γ^∨)^∨`. **This uses no uniqueness of solutions and no genericity**: envelopes, singular
   solutions, curves inside the discriminant, multiple directions are all covered, because only "`Q(Γ′) = 0` on
   `Γ`" is used. A curve not meeting the chart `E = 1` is the line `E = 0`, a cell line. Vertical tangents occur at
   finitely many points of a curve that is not a line.
3. The dual map is birational (characteristic 0), so `Γ` is rational iff `Γ^∨` is: a conic component or an
   irreducible singular member.
4. Singular members (computed, over `Q̄`, three affine charts, both normalisations `λ = 1` and `μ = 1` of
   `λ·p(p²−u²) + μ·w(w²−u²)`): exactly `C ∈ {0, ∞, 1, −1}`; `C = 0, ∞` three concurrent lines; `C = ±1` a smooth
   conic and a line meeting in 2 distinct points. Independent count: the 9 base points are distinct (the duals of
   the nine cell lines), so the Euler numbers of the singular members add up to 12, and `4 + 4 + 2 + 2 = 12`:
   no further singular member, in particular no nodal or cuspidal cubic and no non-reduced member.
5. Lines (computed): on `b = p_0a − u_0`, `Q = 2p_0u_0(p_0²−1)·a − (3p_0²−u_0²)(u_0²−1)`; on `a = a_0`,
   `Q = a²(a²−1)`. Leaves: the cell lines, `a = 0`, `b = 0`, and `a ± b = ±√3`. Nothing else.
6. The duals of the two conics are `4(a² ∓ ab + b²) = 3` (computed), and `Q` vanishes on them.
7. `ω_4` is invariant under the group of order 8 (computed on generators). The discriminant of `Q` in `p` is
   `−432·a²b²·D·T`, `T = (a²−b²)² + 2(a²+b²) − 3`; the quartic `T` is not a leaf (computed).

So the rational curves `Γ ⊂ P^2`, not cell lines, with `ω_4|_Γ = 0` are exactly: `a = 0`, `b = 0`, the four lines
`a ± b = ±√3`, and the two conics. This is the report's list.

## CK3-5. Genera upstairs (computed, exact; `ck5_genera.py`)

Parity vectors and Riemann–Hurwitz, my own code. Over `α = 0`, `β = 0`: `b = 3, r = 2`, genus 0, 64 components
each (128 conics). Over the four lines `a ± b = ±√3`: `b = 7, r = 6`, genus 49. Over the two conics (each
tangent to 6 cell lines): `b = 6, r = 3`, genus 5. Components of the ramification curves: genus 17 (corner
cell), 5 (edge cell), 1 (centre, 16 components). All equal to the report. Also: over `α = ±β` genus 5 (16
components each: the 32 curves `Z5` of Auel–Singer, Prop. 3.1 as read); over `α = 2β` genus 49 (4 components;
with the orbit, their 16 curves `Z7`); over `α = 3β` genus 321.

**A check that does not use `ω_4`** (proved by enumeration): a line through at most one special point has
`b ≥ 7`. All 69 lines through two of the 20 special points were computed: 9 are cell lines; the other 60 carry
components of genus 0 (2 lines: `α = 0`, `β = 0`), 5 (10 lines), 17 (20), 49 (28). So **the only lines of the
plane carrying curves of genus 0 are `α = 0` and `β = 0`, and the only line carrying curves of genus 1 is the
cell line `E = 0`**, in agreement with M3-12.

Symmetry (the brief's question): the group of order 8 has orbits `{α = 0, β = 0}` and `{α = β, α = −β}`; they
are different orbits (in the dual grid, `α = 0` is the common point of three parallel grid lines, `α = β` of one
diagonal). So no symmetry sends a conic to a curve outside the list; the lists of leaves (2 lines, 4 lines, 2
conics) are unions of orbits.

## CK3-6. Searches that do not use the first integral (tested; `ck6_bruteforce.py`)

- All smooth conics over `F_l` (16 758 for `l = 7`, 160 930 for `l = 11`, 371 124 for `l = 13`), tested on all
  their points and then exactly: the invariant ones are exactly the two expected conics, for each of the 3 primes.
- Power-series leaves over `F_l`: for a slope `p_0` and every admissible `t ∈ F_l` (the tangent line
  `b = p_0a − t`), the unique series solution to order 44 and the rank of the monomials of degree ≤ 5.
  4 cases (`l = 211`: slopes 2, 3; `l = 1009`: slopes 2, 5), 2412 initial conditions in all: a relation of degree
  ≤ 5 exists exactly for the `t` with `t² = p_0² ∓ p_0 + 1` (0, 2, 4, 2 values), i.e. on the two conics. Control:
  a relation of degree 6 exists for 404 of 404 initial conditions with `l = 211` (the general leaf has degree 6).

These are tests over finite fields, not proofs; the proof of completeness is CK3-4.

## CK3-7. Remaining statements (computed; `ck7_misc.py`)

- `ω_4` on the centre line: `dc⁴/(c²(c²−1)²)`, as stated.
- `ω_3`: `Q_3 = (u³−u) − a(p³−p)`; `I = (u²−1)p²/(u²(p²−1))` satisfies `I_p + aI_u = −2pQ_3/(u³(p²−1)²)`; 12
  linear leaves; the resultant with `Q_4` is as stated.
- M3-14: for the base points `(0,1)` and `(1,1)` (one corner-cell line, one edge-cell line; the others by
  symmetry) the four tangent lines from the base point are distinct for every `C ∉ {0, ±1, ∞}` (discriminant
  `−110592·C⁴(C−1)²(C+1)²`). For the centre line the base point `(0:1:0)` is a flex of every member: three
  simple tangents and the flex tangent (a cusp of the dual curve with contact 3). In all cases the cover of a
  leaf of genus 1 is ramified, so its components have genus ≥ 2. With CK3-5, M3-14's first statement holds.

## CK3-8. Literature (as read; 30 November 2026)

- Bruin–Thomas–Várilly-Alvarado, arXiv:1912.08908 (abstract page and PDF through a summarising reader): Theorem
  1.5 states that the surface is algebraically quasi-hyperbolic (finitely many curves of genus 0 or 1); it comes
  from the count 256 > 217 of nodes and sections of `S^m Ω` for large `m` (as read: `m ≥ 47`); §7 says explicit
  computation on this surface is out of reach; no explicit differential and no list of curves. Consistent with
  M3-12; M3-12 is not in it.
- Auel–Singer, arXiv:2609.09351 (abstract page and PDF, two parts): Prop. 3.1: the non-distinct locus has 128,
  32, 16 components of genus 0, 5, 49 (agrees with CK3-5); Prop. 3.3/3.6: 16 elliptic curves over `E = 0`, genus
  5 and 17 for the other coordinate hyperplanes (agrees); Prop. A.1: no lines on `V`; Remark A.2: whether the
  128 conics are all the conics is left open. No symmetric differentials, no web. No rational curve outside the
  list appears. Consistent with M3-12; M3-12 answers the question of Remark A.2.
- Two web searches (polynomial or function-field magic squares of squares; rational curves and symmetric
  differentials on this surface) returned nothing that contains or contradicts the statement. **Not searched**:
  MathPages, multimagie.com, Zenodo, GitHub.

## The other points of the brief

- *Vanishing principle (item 3).* Applied correctly: `ω_4` is regular on the smooth projective `Ṽ`; for a
  rational curve `C ⊂ Ṽ` with normalisation `ν: P^1 → Ṽ`, `ν^*ω_4` is a section of `(Ω_{P^1})^{⊗4} = O(−8)`,
  so it is 0. Curves in the exceptional locus are in the list; curves in the ramification locus are treated
  apart (genus 17, 5, 1, CK3-5); for every other `C` the map to its image `Γ` is generically étale, so
  `ω_4|_Γ = 0`. A curve of `Ṽ` contracted by `Ṽ → P^2` is exceptional (the map `V → P^2` is finite).
- *Corollary.* A non-constant point of `V` over `C(s)` gives a rational curve in `V`, hence one of the 128
  conics. Note that `[x_c]` is a point of `P^8`, so "squares up to a common factor" is the right notion, and a
  common non-square factor changes nothing.

## Fixes for the write-up (none changes a statement)

- **F1** (10.1 item 4): "regular along `E_p` if and only if `ν ≥ m`" should read "the pole order is at most
  `(m−ν)/2`; in particular regular if `ν ≥ m`". The converse needs the leading form not to vanish on the radial
  vector field. Only the "if" is used.
- **F2** (10.5, "Other curves"): replace "the dual curve satisfies `a = du/dp`, so …" by the identity
  `C_p + aC_u = −Q/(u²−1)²` and the argument of CK3-4 item 2, which needs no parametrisation of the dual curve by
  `p` and covers envelopes and curves with `u² ≡ 1`. Say that the dual map is birational.
- **F3** (10.5): the singular members were computed "by charts" for finite `C`; add the member `C = ∞` to the
  computation (done here) and the Euler-number count `4 + 4 + 2 + 2 = 12`, which excludes any other singular
  member.
- **F4** (Consequence 1): "over any field of characteristic 0" needs one sentence (`V` is defined over `Q`; a
  rational curve over an algebraically closed field of characteristic 0 is defined over a finitely generated
  field, which embeds in `C`).
- **F5** (10.7): for the centre line the four odd points are three transversal crossings and one cusp with
  contact 3, not four tangents from the base point.

## Not done

- M3-D (the table of dimensions; that `ω_4` is unique; that `ω_3` spans degree 3), the toy test, the
  Riemann–Roch formula: not checked. M3-12 does not use them.
- 10.6 (`H_4`, `H_6`, the minors) and the sextic statement of M3-14: not checked.
- The comparison with the model `P^1 × P^1` (10.1 item 1, last sentences): not checked.
- No enumeration, independent of `ω_4`, of base curves of degree ≥ 2 carrying curves of genus ≤ 1 (only lines).
- The finite-field searches of CK3-6 were not repeated in characteristic 0; cubics and quartics were not
  enumerated exhaustively (only through the power-series test).
- No second person or independent system (Magma, Sage) checked any of this; sympy, PARI, numpy and mpmath only.
- The two papers were read through a summarising reader, not in print.
