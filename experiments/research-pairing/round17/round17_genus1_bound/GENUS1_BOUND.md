Written by an AI model, not read by a person.

# Route B: does `ω₄` bound the plane degree of a curve of genus 1 on `Ṽ`? (round 17, sub-agent g1)

30 November 2026. Tier D (unreviewed). No existing file was edited; no count of the census changes; nothing was
sent or published; no novelty or priority claim.

**Kill-test verdict (first paragraph, as asked): the lane fails its kill test. The statement "`ω₄|_C` is a non-zero
constant" gives no bound on the plane degree `d` of the image of a curve `C` of genus 1, and no count of
conditions derived from it can give one.** Three reasons, each proved below: (i) the global count is exactly
Riemann–Hurwitz (G1-1, the coordinator's computation is right, with one correction of bookkeeping); (ii) the local
conditions of M3-15 are not extra equations: for a curve that is not a leaf, "`ω₄` has divisor `−2·(branch points)`
on the normalisation of the image" is **equivalent** to "`C` has genus 1" (G1-2), so counting them is counting the
original problem, and the first integral of the web gives the same identity again (G1-4); (iii) there is a model
with the same structure (a `(ℤ/2)²`-cover of `ℙ¹ × ℙ¹` branched with index 2 on eight lines, a regular quartic
tensor, the same local conditions) on which curves of genus 1 with non-zero constant restriction exist in every
degree (G1-3), so no argument that uses only regularity, the divisor identity and the local conditions can bound
the degree. The naive parameter count is negative for every degree (`1 − 3d/2` and lower, G1-5), which is
evidence for hypothesis (H) but not a proof and not a bound. For the other sources of a bound (part b): none
applies to `Ṽ` as it stands (G1-9). What does come out (parts c, d): the exact criterion at a node for every `m`
(G1-6), a description of `Ṽ` that turns it into the weight-2 condition on a normal-crossing divisor and makes
every character piece the space of sections of an explicit vector bundle on a rational surface (G1-7), the exact
degrees at which Riemann–Roch forces sections (`m = 47` for `S^mΩ`, as in Bruin–Thomas–Várilly-Alvarado, and
`m = 79` for `S^mΩ(−H)`, G1-8), and the finite problems these define, with what is missing (G1-10).

Status words: **proved** = argument written out here, with what it rests on; **proved given X**; **computed** =
exact output of a script of this folder; **tested on N** = N instances; **as read** = from a paper through a
summarising page reader (formulas can be garbled; said where); **from memory** = recalled by the model, not checked
against a page in this session; **heuristic**; **obstacle**; **not done**.

Notation (as in `round16_moonshot/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10–11, called M3 below). `ℙ² ∋ (E : α : β)`,
nine cell lines `ℓ_ij = {E + iα + jβ = 0}`, 8 triple points, 12 double points ("special points"). `V → ℙ²` the
`(ℤ/2)⁸`-cover, `Ṽ` its minimal resolution (`K² = 576`, `c₂ = 768`, 256 nodes), `H` the pull-back of a line
(`H² = 256`, `K = (3/2)H`). Chart `E = 1`, `a = α/E`, `b = β/E`; `ω₄ = Q(da, db)/D` (M3 §10.4). For a curve
`C ⊂ Ṽ`, not exceptional: `Γ ⊂ ℙ²` its image of degree `d`, `φ: Γ̃ → ℙ²` the normalisation, of genus `g₀`,
`C̃ → Γ̃` of degree `2^r` with ramification indices `e_x ∈ {1, 2}` (an inertia group of a curve is cyclic, and a
cyclic subgroup of `(ℤ/2)⁸` has order ≤ 2). `B ⊂ Γ̃` the set of branch points (`e_x = 2`): the points where the
vector of the nine contact orders has an odd entry. `g(C) = 1 + 2^(r−2)(#B − 4)` if `g₀ = 0`.

---

## Part (a): the kill test

### G1-1. The global count is Riemann–Hurwitz (proved; the formulas computed in `g1_local_orders.py`)

1. *Homogeneous form.* With `w = x × dx` (`w₀ = α dβ − β dα`, `w₁ = β dE − E dβ`, `w₂ = E dα − α dE`, sections of
   `Ω_{ℙ²}(2)`), `ω₄ = N₄(w)/(E²·P₈)`, `P₈` the product of the eight cells other than the centre and
   `N₄ = E²w₀⁴ − α²w₁⁴ − β²w₂⁴ − 3(α²+β²)w₁²w₂² − 4αβ w₁w₂(w₁²+w₂²) + 3E²w₁²w₂²` (computed; `da = w₂/E²`,
   `db = −w₁/E²`, `a db − b da = w₀/E²`). So the numerator is a section `s` of `Sym⁴Ω_{ℙ²}(10)` and the denominator
   has degree 10, the centre line counted twice. **Correction of bookkeeping to the coordinator's count** ("a
   section of `Sym⁴Ω(9)` with simple poles on the nine lines"): it is `Sym⁴Ω(10)` with the divisor
   `2ℓ₀₀ + Σ_{others} ℓ_ij`; the numerator vanishes on the centre line in its own direction (computed), and the
   order of `φ^*ω₄` at a transversal crossing of the centre line is `−1`, as for the other eight lines (tested:
   all crossings of 3 general curves). So the count "9d" is right in effect.
2. *The identity.* `φ^*ω₄` is a rational quartic differential on `Γ̃`; let `o_x` be its order at `x`. Then
   `Σ_x o_x = 4(2g₀ − 2)`. On `C̃`, at a point `y` over `x`: `ord_y = e_x·o_x + 4(e_x − 1)`. `ω₄` is regular on
   `Ṽ` (M3-W, confirmed by m3v and REVIEW_M3), so `ord_y ≥ 0`: `o_x ≥ 0` off `B` and `o_x ≥ −2` on `B`. If `C` has
   genus 1 and is not over a leaf, `ord_y = 0` everywhere (a non-zero section of a trivial bundle): `o_x = 0` off
   `B`, `o_x = −2` on `B`. Summing: `−2·#B = 8g₀ − 8`, i.e. `#B = 4 − 4g₀`: this is Riemann–Hurwitz for `C̃ → Γ̃`
   and nothing else. In the coordinator's notation (`I_x` = intersection number with the nine lines, the centre
   line twice): `ord_x(φ^*s) = I_x + o_x`; the sum of `e_x·ord_x(s) + 4(e_x − 1) − e_x·I_x` over the points of `C̃`
   is 0 identically in `d`. **The global count gives no bound: confirmed.**
3. *Tests on known curves (computed).* The centre line: `ω₄ = dc⁴/(c²(c²−1)²)`, orders `−2` at the four triple
   points `c = 0, ±1, ∞`, sum `−8`, `e = 2` there, upstairs order `2·(−2) + 4 = 0`: no zero on the 16 curves of
   genus 1. The line `α = β` (32 curves of genus 5): orders `−1, −1` (two transversal crossings of single lines),
   `−2, −2` (two double points), `−2` (the triple point at infinity), no zero elsewhere, sum `−8`; `#B = 5`,
   cover of degree 16, zeros upstairs `2` at each of the 16 points over the two crossings: `32 = 4(2g − 2)`,
   `g = 5`. General rational curves of degree 2, 3, 4: all `9d` crossings have order `−1`, and the number of
   zeros off the lines (tangencies with the 4-web, with multiplicity) is `Z = 9d − 8` = 10, 19, 28.

### G1-2. The local conditions are equivalent to "genus 1" (proved given the regularity of `ω₄`; the table tested on 17 curves)

> Let `Γ` be a plane curve that is not a cell line and not a leaf of the web of `ω₄`, and `C` a component of its
> preimage. Then `C` has genus 1 **if and only if** `div(φ^*ω₄) = −2·B` on `Γ̃` (`B` the set of branch points).

*Proof.* "Only if" is G1-1 (2). "If": then `ord_y = e_x o_x + 4(e_x − 1) = 0` at every point of `C̃`, so `K_{C̃}^{⊗4}`
has a nowhere-vanishing section, `deg K_{C̃} = 0`. ∎ (The number of zeros of `ω₄` on `C̃` is `4(2g − 2)` in
general; for `g₀ = 0` it is `2^(r+1)(#B − 4)`.)

So the conditions of M3-15 are the hypothesis itself, written point by point. They are necessary **and
sufficient**, hence a complete local test (useful for a search: G1-10 (iv)), and for the same reason they cannot
add an equation to a count: the set of curves `Γ` of degree `d` that satisfy them is exactly the set of curves
under curves of genus 1 (leaves apart, and no leaf carries one: M3-14). Table of `o_x` (the order of `φ^*ω₄`;
upstairs order `e·o + 4(e − 1)`; "allowed" = upstairs order 0). The rows on a single line are proved from the
pole orders `0, 0, −1, −1, −1` of the coefficients of `df^k ds^(4−k)` (M3-15 (1); a smooth branch of contact `μ` has
term orders `0, μ−1, μ−2, 2μ−3, 3μ−4`); all rows were confirmed on explicit curves (`g1_local_orders.py`,
17 curves; "generic" = for the instance tested, and for an open set of branches of that type).

| point of `Γ̃` | contacts with the lines through it | `e` | `o_x` | upstairs | |
|---|---|---|---|---|---|
| off the lines, immersed, transversal to the web | — | 1 | 0 | 0 | allowed |
| off the lines, tangent to a leaf | — | 1 | ≥ 1 | ≥ 1 | excluded |
| off the lines, cusp | — | 1 | 4 (tested) | 4 | excluded |
| one line, transversal crossing (centre line or not) | (1) | 2 | −1 | 2 | excluded |
| one line, simple tangency, smooth branch | (2) | 1 | 0 (generic; one open condition) | 0 | allowed |
| one line, contact `μ ≥ 3`, smooth branch | (μ) | 1 or 2 | 0 if the restriction of `ω₄` to the line does not vanish there | 0 (`μ` even), 4 (`μ` odd) | allowed for even `μ` |
| one line, cusp with transversal cuspidal tangent | (2) | 1 | 2 (tested) | 2 | excluded |
| double point, smooth branch transversal to both lines | (1,1) | 2 | −2 | 0 | allowed: a branch point |
| double point, smooth branch tangent to one line | (2,1) | 2 | −1 (tested) | 2 | excluded |
| double point, cusp | (2,2) | 1 | 0 (generic) | 0 | allowed |
| triple point, smooth branch | (1,1,1) | 2 | −2 | 0 | allowed: a branch point |
| triple point, smooth branch tangent to one of the lines | (2,1,1); (3,1,1) with the centre line | 2 | −2 (tested) | 0 | allowed: a branch point |
| triple point, cusp | (2,2,2) | 1 | 0 (generic) | 0 | allowed |

At the nodes: by M3-15 (3) the strict transform crosses the exceptional curve transversally; in the chart `ℂ²_ξ`
the lift is a smooth branch through the origin in a direction `v`, and the value of `ω₄|_C` there is
`P(v)/16`, `P(v)` the leading quartic form of `ω₄` (degree 4 in `ξ`) contracted four times with the radial
vector: a form of degree 8 on the exceptional curve. So a curve of genus 1 crosses each exceptional curve away
from at most 8 points, and **nothing limits how often it crosses**: the number of passages through nodes is not
bounded by `ω₄` (proved). At singular points of `Γ` each branch is treated separately (the table is per point of
`Γ̃`); nodes of `Γ` off the lines are free.

### G1-3. A model with the same structure and unbounded degree (proved)

Let `E₀` be an elliptic curve, `x: E₀ → ℙ¹` the quotient by `±1`, `S = E₀ × E₀ → ℙ¹ × ℙ¹` the quotient by
`(±1, ±1)`: a `(ℤ/2)²`-cover branched with index 2 along eight lines (four fibres of each ruling), smooth, with
16 double points of the branch locus. `ω = dz₁⁴ + dz₂⁴ = dx₁⁴/f(x₁)² + dx₂⁴/f(x₂)²` is a regular quartic tensor on
`S` satisfying the same pole rule (order ≤ `⌊k/2⌋` on the coefficient of `df^k`). Every statement used for `ω₄`
holds verbatim: restriction to a curve of genus 1 is constant; G1-1 (2); G1-2; the local table (same proofs). For
`n ≥ 1` the graph `C_n` of multiplication by `n` is a curve of genus 1 with `ω|_{C_n} = (1 + n⁴)dz⁴ ≠ 0`; its image
is the graph of the Lattès map of degree `n²`, a rational curve of class `(n², 1)`, with `#B = 4`, meeting the
branch lines `x₂ = e_j` in tangencies and special points only, as in M3-15. Its degree is unbounded; its general
translates give images of geometric genus 1 with `#B = 0`, also of unbounded degree.

> **So no bound on the degree follows from: (R) regularity of one tensor, (D) the divisor identity, (L) the local
> conditions.** Any proof of a degree bound for `Ṽ` must use something `S` does not have: general type (through
> an inequality of Miyaoka type or through many sections of `S^mΩ`), or the special web of `ω₄`.

Difference to keep in mind: on `S` the naive count is borderline (the model is flat), on `Ṽ` it is strongly
negative (G1-5). The model kills the method, not the hypothesis.

### G1-4. The first integral gives the same identity (proved; computed on 6 curves and numerically consistent for 4 ≤ d ≤ 40)

Let `γ: Γ̃ → ℙ²^∨` be the Gauss map and `F = C∘γ`, `C = p(p² − u²)/(u² − 1)` the pencil parameter (M3-12). Then
`dF/dτ = −p′·Q(a′, b′)/(a′⁴(u² − 1)²)` (computed, identically on each test curve): `dF` and `φ^*ω₄` differ by the
divisor of `dp` (flexes of `Γ`, and the crossings of the line at infinity of the chart), of `da` and of `u² − 1`.
Hence the critical points of `F` are: the tangencies with the web and the flexes off the lines, and points on
the lines. Degrees: `deg F = 3d* − Σ_i (intersection of Γ^∨ with the base point ℓ_i^∨)`, `d*` the class.

- General rational curve: `deg F = 3(2d − 2) = 6d − 6`, ramification `12d − 14 = (9d − 8) + (3d − 6)`: tangencies
  with the web plus flexes (computed: conic 6, 10 = 10 + 0; cubic 12, 22 = 19 + 3).
- A simple tangency with a cell line lowers `deg F` by 1 (computed: conic tangent to `E = α`: 5) and, when `ω₄`
  does not vanish there, `F` is unramified at it. A smooth passage through a triple point is a simple
  ramification point of `F` (the tangent line lies on a line component of a singular member; computed: conic
  and cubic through a triple point, ramification `= Z + flexes + 1`). A passage through a double point is not.
- For a curve under a curve of genus 1 of the generic type (`4 − 4g₀` smooth passages, `n₃` of them through
  triple points, using `ρ = 8 + n₃` (if `g₀ = 0`) intersection units; all other intersections simple tangencies):
  `deg F = 3(2d − 2 + 2g₀) − (9d − ρ)/2 = (3d + ρ)/2 − 6 + 6g₀`, and Riemann–Hurwitz for `F` reads
  `2 deg F + 2g₀ − 2 = (3d + 6g₀ − 6) + n₃`: flexes plus triple passages. **It holds identically in `d`**
  (script, step 6: all `4 ≤ d ≤ 40`, `g₀ = 0, 1`, all `n₃`); `deg F ≥ 1` for every `d ≥ 4`. Cuspidal passages keep
  the identity (by the local argument, not computed): a cusp at a triple point lowers `d*` by 1 and uses six
  intersection units, so `deg F` is unchanged; it removes two flexes and is a ramification point of index 3 of
  `F` (the dual branch is a flex whose tangent is a line component of a singular member). A cusp at a double
  point lowers `deg F` by 1 and removes two flexes. No inequality appears: `F` is forced to have degree about
  `3d/2` and its ramification is absorbed by the `3d − 6` flexes of `Γ`, which are not constrained by `ω₄`.

### G1-5. The parameter count (heuristic)

A curve of degree `d` and genus `g₀` moves in a family of dimension `3d − 1 + g₀`. Each unit of intersection
with a line costs 1/2 condition (a tangency or a `(1,1)` passage: 2 units, 1 condition; a `(2,2,2)` cusp: 6
units, 3 conditions), except the at most four `(1,1,1)` passages (3 units, 1 condition) and `(2,2)` cusps (4 units,
3 conditions, worse). So the expected dimension is at most `3d − 1 + g₀ − (9d − 4)/2 = 1 + g₀ − 3d/2`: negative for
`d ≥ 2`, decreasing. This is the count behind hypothesis (H) for genus 1. It is not a proof: the arrangement is
in special position and overdetermined curves exist (the lines `α = 0`, `β = 0` through three triple points:
expected dimension −1; the two conics `4(a² ∓ ab + b²) = 3` tangent to six cell lines: expected dimension −1;
the centre curves). No bound follows.

---

## Part (b): other sources of a degree bound

### G1-9. What each theorem gives on `Ṽ`, with the numbers (proved given the theorems as read; `g1_node_criterion.py` part D)

1. **Miyaoka, Publ. RIMS 44 (2008)** (the EMS Press PDF through a page reader; Theorem 1.3 (i), (ii) agree with
   the quotation in Ciliberto–Roulleau, arXiv:1406.7478, Theorem 2.1, which I also read; the explicit constants of
   Theorem 1.1 and Corollary 1.4 were garbled and are not used). As read: surfaces are **smooth** projective of
   non-negative Kodaira dimension; `C` is any irreducible curve, `g` its geometric genus, singular curves
   allowed in 1.1 and 1.3. Theorem 1.3 (ii): `2(K·C − 3g + 3)² ≤ (3c₂ − K²)(C² + 3K·C − 6g + 6)` when
   `K·C > 3g − 3`, `C ≇ ℙ¹`. With the Hodge index theorem and `g = 1`: `(2 − a/K²)·K·C ≤ 3a`, `a = 3c₂ − K²`.
   A bound exists iff `a < 2K²`, i.e. iff `K² > c₂`. On `Ṽ`: `a = 1728 ≥ 1152`: **no bound** (the inequality holds
   for every curve; 1.3 (iii) with `σ = c₂/K² = 4/3 > 1` bounds `C²` from below only). On the resolution of
   `X_exc`: `a = 2880 ≥ 2304`: no bound. On the resolution of `X_max`: `a = 27648 < 36864`, `K·C ≤ 165888` for a
   curve of genus 1 **of `X_max`** (this is M3-6).
2. **`V` as an orbifold** (`c₁² = 576 > e_orb = 768 − (3/2)·256 = 384`: checked). Miyaoka's theorem as read is
   not stated for surfaces with quotient singularities (his orbifold structures live on the smooth surface along
   the curve), so nothing can be quoted. **Expected form (obstacle, not a theorem):** a curve of genus 1 through
   `n` nodes (transversally to the exceptional curves, which M3-15 guarantees) is an orbifold curve of orbifold
   Euler number `−n/2`, so `g − 1` is replaced by `n/4`:
   `K·C ≤ 6(n/4) + 864 + √(18(n/4)² + 6912(n/4) + 864²)`: 1728 for `n = 0`, slope `(6 + 3√2)/4 ≈ 2.56` per passage
   for large `n`. So what such a theorem gives is, exactly as the brief guessed, **a bound on `K·C` in terms of
   the genus and the number of node passages**. A statement of that shape for surfaces with quotient
   singularities should follow from Langer's logarithmic orbifold Miyaoka–Yau inequality (arXiv:math/0012180;
   seen in the search, **not opened**); I did not derive it. M3-6 is the proved substitute: `X_max → V` is étale in
   codimension 1 (degree 32; index 2 along each of the twelve curves in both, M3 §10.1) and has 2048 nodes, so it
   is smooth over at least 192 of the 256 nodes of `V` (over a node a cover étale in codimension 1 is trivial,
   32 nodes above, or smooth above); the lift of `C` has genus `1 + 2^(r′−2)·ν`, `ν` counting the passages
   through resolved nodes (M3-6).
3. **Can the number of node passages be bounded otherwise? No (proved for the three tools named).**
   `n = 2^r(n₁/2 + n₂)`: `n₁ ≤ 4` ramified passages, `n₂` cuspidal `(2,2,2)` passages, and `K·C = (3/2)·2^r·d`. The
   expected inequality bounds `d` only if `n₂ < 0.586·d − const` (`6/(6 + 3√2)`). (i) `ω₄`: a cuspidal passage is
   allowed (table of G1-2; tested) and their number is free (G1-2, last paragraph). (ii) Bézout: `n₂ ≤ 3d/2`.
   (iii) Plücker (flexes `3d − 6 + 6g₀ − 2κ ≥ 0`): `n₂ ≤ 3d/2 − 3 + 3g₀`. (iv) the exceptional curves being disjoint
   `(−2)`-curves, with the Hodge index theorem: `n² ≤ 512·((H·C)²/256 − C²)`, i.e. `n ≤ √2·H·C·(1 + o(1))`: weaker
   than Bézout. `3/2 > 0.586`: no contradiction. **A curve of genus 1 of large degree must have at least about
   `0.586·d` cuspidal passages through triple points (conditional on the expected orbifold inequality); that is
   the shape a counterexample to a degree bound would have, and none of the tools excludes it.**
4. **Curves avoiding the nodes.** The orbifold form would give `H·C ≤ 1152`. M3-14 (second statement,
   unreviewed) is much stronger: plane degree ≤ 6, from the six tensors of `H₄` regular on the smooth locus.
   The mechanism is the one of G1-10 (iii) applied to tensors with poles on the exceptional curves.
5. **Lu–Miyaoka** (Math. Res. Lett. 2 (1995); **not opened**: no page with the statement was found; from memory:
   a bound for the canonical degree of curves of bounded genus when `c₁² > c₂`, and for smooth curves in
   general). On `Ṽ` and on `X_exc`: `c₁² < c₂`, not applicable; smooth curves of genus 1 on `Ṽ`: Miyaoka's Remark D
   as read gives `K·C ≤ 3c₂ − K² = 1728` (M3-5 (4)); a curve of genus 1 need not be smooth. `c₁² > c₂` holds on
   `X_max` only among the covers of the repository. **A curve of genus 1 on `Ṽ` is not dominated by a curve of
   bounded genus on `X_max`**: the genus of the lift grows with the number of passages through the resolved nodes
   (item 2); so `X_max` bounds only the curves with few such passages (M3-6: `ν < 0.53·d` roughly).
6. **Bogomolov's finiteness, Jouanolou.** One tensor gives a web; curves of genus ≤ 1 on which it vanishes are
   leaves; Jouanolou's theorem (from memory: a foliation of the plane with infinitely many algebraic leaves has
   a rational first integral) gives finiteness of algebraic leaves or a first integral, **and no degree bound**
   (the Poincaré problem has no general solution; from memory: Carnicer, Cerveau–Lins Neto bound the degree in
   terms of the foliation under hypotheses on the singularities, and Lins Neto's families show that no bound in
   terms of the degree of the foliation alone exists). For `ω₄` the first integral exists and the question is
   closed for curves on which `ω₄` vanishes (M3-12, M3-14); curves of genus 1 are exactly those on which it does
   not. A degree bound needs at least two tensors vanishing on the curve (a resultant), i.e. G1-10.
7. **Bruin–Thomas–Várilly-Alvarado**, arXiv:1912.08908 (the arXiv PDF through a page reader). As read: Theorem
   1.4, inequality (1.1), for `m ≥ 3`: `h⁰(Y, S^mΩ) ≥ χ(Y, S^mΩ) + Σ_nodes χ¹`, with
   `χ(Y, S^mΩ) = (1/12)[2(K² − c₂)m³ − 6c₂m² − (K² + 3c₂)m + K² + c₂]` (their (A.5)) and, per node (Prop. 3.7),
   `χ¹ = (4/27)m³ + (4/9)m² + (1/3)m`, `+ 2/27` more, or `(4/27)m³ + (4/9)m² + (1/9)m − 5/27`, for `m ≡ 0, 1, 2 (mod 3)`;
   inequality (1.2): `h⁰(Y, S^mΩ) ≥ h⁰(X, Ŝ^mΩ) − Σ χ⁰`, `χ⁰` the number of conditions at a node (leading coefficient
   11/108). For the magic square surface: 256 nodes against a threshold 217, sections for `m ≥ 47`,
   `h⁰(S⁴⁷Ω) ≥ 8448`. They use `S^mΩ(−H)` through a lemma for big `Ω` (their Lemma 6.1, no explicit `m`), Jouanolou
   through an argument attributed to Debarre (Prop. 6.2), and a resultant of two tensors (Prop. 6.3, 6.4,
   Cor. 6.5: curves of genus 0, and of genus 1 meeting a divisor on which both vanish); explicit tensors only
   for Barth's sextic and the cuboid surface, in degree 2; for the magic square surface they say the
   computation is out of range. Evaluated in G1-8.

---

## Part (c): the exact criterion at a node and all `m`

### G1-6. The criterion at a node, for every `m` (proved; confirmed by linear algebra for the 20 pairs `(m, ν)` with `m ≤ 9`)

`ℂ²_ξ/±1`, minimal resolution with charts `ζ = ξ₁`, `η = ξ₂/ξ₁` (and the symmetric one), `z = ζ²` an equation of the
exceptional curve. A polynomial tensor `Σ P_l(ξ) dξ₁^(m−l) dξ₂^l` is invariant iff every monomial has
`deg P ≡ m (mod 2)`; regularity on the resolution can be tested weight by weight (the `ℂ^*`-action lifts). Let
`θ = ξ₁dξ₂ − ξ₂dξ₁` (the contraction of the area form with the radial field).

> A tensor of degree `m` with homogeneous coefficients of degree `ν`, `ν ≡ m (mod 2)`, is regular along the
> exceptional curve iff `ν ≥ m`, or `ν < m` and it is divisible by `θ^k`, `k = (m − ν)/2`. For `ν < m` the regular
> ones form the space `θ^k·{tensors of degree m − k with coefficients of degree ν − k}`, of dimension
> `(m − k + 1)(ν − k + 1)` if `ν ≥ k` (i.e. `ν ≥ m/3`) and 0 if `ν < m/3`.

*Proof.* In the chart, `dξ₁ = dz/(2ζ)`, `dξ₂ = η dz/(2ζ) + ζ dη`, so the coefficient of `dz^(m−i) dη^i` is
`ζ^(ν−m+2i) = z^(i−k)` times a polynomial in `η`: the tensor is regular iff the coefficients of `dη^i`, `i < k`,
vanish, i.e. iff, as a polynomial on tangent vectors, it is divisible by the `k`-th power of the linear form
`dη = θ/ξ₁²`. `θ` is irreducible in `ℂ[ξ, dξ]`, so this is divisibility by `θ^k` there; the quotient has degree
`m − k` and coefficients of degree `ν − k`. The condition is symmetric in `ξ₁, ξ₂`, so the other chart gives the
same. ∎ The erratum's example `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁²` is `(m, ν, k) = (3, 1, 1)`. The "if" of M3-L (4) is `k ≤ 0`; the
false "only if" misses exactly the multiples of `θ^k`.

*Number of conditions per node* on tensors regular on the punctured neighbourhood:
`c(m) = Σ_{k=1}^{⌊m/2⌋} [(m+1)(m−2k+1) − max(0, (m−k+1)(m−3k+1))]` = 0, 3, 5, 12, 21, 34, 49, 75, 98, 134, 174, 222 for
`m = 1, …, 12`; `c(m) ~ (11/108)m³`. **Check against the literature (computed):** `c(m) + χ¹_BTV(m)` equals the
difference per node of the orbifold and the smooth Riemann–Roch numbers, `(m+1)(2m²+4m−1)/8 + (−1)^m(m+1)/8`,
for all 298 values `3 ≤ m ≤ 300`. So `c(m)` is the `χ⁰` of Bruin–Thomas–Várilly-Alvarado, obtained here in closed
form by a different route, and the formula for the orbifold Euler characteristic that M3 §10.3 quoted from
memory (`χ_orb = 32m³ − 192m² − 144m + 80 + 32(−1)^m(m+1)`) is consistent with their Prop. 3.7.

### G1-7. `Ṽ` as a cover of the blown-up plane; the character decomposition (proved)

Let `Y → ℙ²` be the blow-up of the eight triple points, `E_p` the exceptional lines, `ℓ̃_ij` the strict transforms.
The 17 curves form a divisor with normal crossings (12 + 24 double points, nothing worse).

> `Ṽ` is the `(ℤ/2)⁸`-cover of `Y` branched with index 2 along the 17 curves; it is the fibre product of the
> double covers, smooth because the branch divisor has normal crossings. The exceptional curve of a node maps
> 4 : 1 onto `E_p` and is a ramification curve of index 2 (32 curves over each `E_p`: `32·4·2 = 256`).

*Proof.* In the chart of G1-6 the two lines `A, B` are quartic forms in `ξ`: `t := A = z²·A(1, η)`, `s := B/A` a
function of `η` alone. So `(z, η) ↦ (t, s)` is ramified of order 2 along `z = 0` and maps it onto the exceptional
line `t = 0` of the blow-up. (Equivalently: the local group of order 16 contains the scalar `i`, which acts
trivially on the exceptional curve.) Check: `K_Y + ½(Σℓ̃ + ΣE_p) = (3/2)H` (pulls back to `K_Ṽ`, trivial on the
exceptional curves), and `256·e_orb(Y, ½·17 curves) = 256·(13 − 19 + 9) = 768 = c₂(Ṽ)`. ∎

Consequences.

1. **The exact node criterion in plane terms, all `m`:** a tensor regular on the smooth locus of `V` is regular
   on `Ṽ` iff, in the coordinates `(t, s)` of the blow-up at each triple point (`t = 0` the exceptional line), its
   coefficient of `dt^k ds^(m−k)` has a pole of order at most `k/2` in `t` (orders in `½ℤ` for the twisted pieces):
   the same rule as along a cell line. (This is the form p18's retest used as a chart; here it is derived from
   G1-6: the weight-`ν` part is divisible by `θ^((m−ν)/2)` iff the coefficients of `ds^i`, `i < (m − ν)/2`, vanish.)
2. **Character decomposition.** For an even subset `T` of the nine lines put `ε(ℓ) = 1` if `ℓ ∈ T`, else 0, and
   `ε(E_p) = 1` if an odd number of the three lines through `p` lie in `T`, else 0. Let `S^m_T` be the sheaf on `Y` of
   rational symmetric `m`-tensors `η` such that along each of the 17 curves (`f` a local equation) the coefficient
   of `df^k ds^(m−k)` has a pole of order ≤ `⌊(k + ε)/2⌋`. Then `S^m_T` is **locally free of rank `m + 1`** (at a
   crossing `f₁f₂ = 0` it is generated by `f₁^(−⌊(k+ε₁)/2⌋) f₂^(−⌊(m−k+ε₂)/2⌋) df₁^k df₂^(m−k)`), and

       H⁰(Ṽ, S^mΩ) = ⊕_T H⁰(Y, S^m_T)·√(∏_T ℓ)        (256 pieces; 51 orbits under the group of order 8).

   Twisting by `−H`: replace `S^m_T` by `S^m_T(−1)`. So every piece is the space of sections of an explicit vector
   bundle on a rational surface, `S^mΩ_Y ⊂ S^m_T ⊂ S^mΩ_Y(log D)⊗O(…)`.
3. **Dimension: what is known for every `m`.** Lower bound (G1-8): `Σ_T h⁰(Y, S^m_T) ≥ L₀(m)`, positive exactly for
   `m ≥ 47`. Upper bounds for every `m`: none better than the orbifold space; **no closed formula was obtained**,
   and `χ(Y, S^m_T)` is of no use (its average over `T` is `χ(Ṽ, S^mΩ)/256 ~ −m³/8`, while the average of `h⁰` is at
   least `(5/216)m³`: `h¹` dominates). Exact values: 0 for `m ≤ 9` in every character except `⟨ω₄⟩`, `⟨ω₄²⟩`; 0 for
   the trivial character at `m = 10, 11` (retest p18, modulo a prime, zeros proved). The split of `χ_orb` and of
   `c(m)` among the characters (by the characters of the local group of order 16) was **not done**.
4. **For which `m` and `T` can a tensor other than a power of `ω₄` exist?** Unknown for `10 ≤ m ≤ 46` (trivial
   character: `12 ≤ m ≤ 46`); forced in total for `m ≥ 47` (at least 8448 independent ones at `m = 47`, a degree
   in which there is no power of `ω₄`). *Structural reason for the late start (the answer to the brief's question):* per node
   the resolution imposes `c(m) ≈ (11/108)m³` conditions, 256 nodes impose `≈ 26.07m³` on an orbifold space of
   dimension `≈ 32m³ − 192m²`: `L₀(m) = (160/27)m³ − (2432/9)m² + O(m)`, a leading coefficient of 5.93 against a
   second coefficient of −270.2, negative until `m = 46` (`L₀(46) = −1968`). At `m = 9`:
   `25088` conditions on a space of dimension 6880. Below `m = 47` a regular tensor exists only if the conditions
   are dependent, as they are for `ω₄` (`m = 4`: 3072 conditions on 16 dimensions, one survivor). **The argument
   stops here:** I have no vanishing theorem for `H⁰(Y, S^m_T)` in the range `10 ≤ m ≤ 46` and no proof that the
   ring `⊕_m H⁰(Ṽ, S^mΩ)` is `ℂ[ω₄]` up to some degree beyond the computed one; neither "every regular tensor of
   degree < 47 is a power of `ω₄`" nor its negation is established.

### G1-8. The degrees at which sections are forced (`L₀`: proved given Theorem 1.4 of Bruin–Thomas–Várilly-Alvarado as read; `L₁`: proved given G1-6, the orbifold Riemann–Roch formula and the semistability named below; numbers computed)

With `χ_orb(m) = χ(Ṽ, S^mΩ) + 256(c(m) + χ¹(m))`:

    L₀(m) = χ_orb(m) − 256·c(m) = χ(Ṽ, S^mΩ) + 256·χ¹(m)              ≤ h⁰(Ṽ, S^mΩ),        m ≥ 3,
    L₁(m) = L₀(m) − 192(m² − 1) + 128(m + 1)                          ≤ h⁰(Ṽ, S^mΩ(−H)),    m ≥ 4.

(The twist: `χ(F ⊗ O(−H)) = χ(F) − H·(c₁(F) − rk·K/2) + rk·H²/2` with `c₁(S^mΩ) = m(m+1)K/2`, `K·H = 384`, `H² = 256`;
the local terms are unchanged because `O(−H)` is trivial near the nodes. What the bound needs is
`h⁰_orb ≥ χ_orb`, i.e. `H²(V, Ŝ^mΩ(−H)) = 0` for the reflexive sheaf on the nodal `V`; by duality this is
`H⁰(V_reg, S^mΩ ⊗ K^(1−m)(H)) = 0`, which holds for `m ≥ 4` by slopes (`(1 − m/2)·576 + 384 < 0`) given the
semistability of the orbifold cotangent sheaf of `V` with respect to the ample `K_V` (from memory: orbifold
Kähler–Einstein metric; not checked against a source). Without the twist the same argument needs `m ≥ 3`, the
range of their theorem.) Both have leading term `(160/27)m³`.

- `L₀(m) > 0` first at **`m = 47`**, `L₀(47) = 8448`, `L₀(46) = −1968`, and for all `47 ≤ m < 2000`: the numbers of
  Bruin–Thomas–Várilly-Alvarado §1.4.2, reproduced.
- `L₁(m) > 0` first at **`m = 79`**, `L₁(79) = 35328` (so at least two, in fact tens of thousands), `L₁(78) = −1648`,
  and for all `79 ≤ m < 2000`. **`m = 79` is the smallest degree at which Riemann–Roch with their bound forces a
  section of `S^mΩ_Ṽ(−H)`.** The true first degree is at least 10 (p18) and may be far below 79.

---

## Part (d): the finite problems, and what is missing

### G1-10. (proved where marked; otherwise a specification)

(i) **Two twisted sections (proved, conditional on the two sections).** If `σ₁, σ₂ ∈ H⁰(Ṽ, S^mΩ(−H))` have no
common component as divisors of `ℙ(T_Ṽ)` (class `mξ − π^*H`, `π_*ξ² = K`, `π_*ξ = 1`), then every curve `C` of genus
≤ 1 that is not exceptional satisfies `σ_i|_C = 0` (negative degree) and lies in the image of `{σ₁ = σ₂ = 0}`, of
class `m²K − 2mH`: **`H·C ≤ 128·m(3m − 4)`**, and `Γ` is a component of the explicit plane curve
`Res_p(σ₁, σ₂) = 0`. At `m = 79`: `H·C ≤ 2 356 096`, and such sections exist (G1-8), but the absence of a common
component is not known. *The finite problem:* for each of the 51 orbits of characters compute
`H⁰(Y, S^79_T(−1))` (linear algebra; `χ_orb(79)/256 ≈ 57 000` is the average dimension of the orbifold piece, the
ambient spaces of numerators have about `80 × (9·40 + 80)²/2 ≈ 8·10⁶` unknowns per character), take two sections,
factor the resultant, compute the genus of the components (parity vectors). **Cost: out of reach of the method
used so far** (dense elimination on `10⁶–10⁷` unknowns; p18's scan stopped at total dimension 6880 for `m = 9`);
a structured method (the bundle `S^m_T` restricted to the pencil of lines through a triple point, or sparse
elimination modulo a prime) would be needed. Not attempted.

(ii) **Four untwisted sections, genus 1 only (proved, conditional).** If `η₀, …, η₃ ∈ H⁰(Ṽ, S^mΩ)` define a
generically finite map `Φ: ℙ(T_Ṽ) ⇢ ℙ³`, then the tangent lift of every curve of genus 1 is contracted by `Φ`
(each `η_i|_C` is a constant times `dz^m`) or lies in the common zeros of the four; in both cases it lies in the
Jacobian divisor (the determinant of the `η_i` and their differentials), of class `4mξ + K_{ℙ(T)} =
(4m − 2)ξ + 2π^*K`. With a fifth section and two Jacobian divisors without common component,
`H·C ≤ H·π_*((4m − 2)ξ + 2π^*K)² = 384(4m − 2)(4m + 2)`. At `m = 47` (8448 sections forced):
`H·C ≤ 13 570 560`. Same cost problem; the bound is conditional on generic finiteness and on the two divisors.

(iii) **What a small computation could give (the realistic route).** Let `R = ⊕_m H⁰(Ṽ, S^mΩ)`, the ring of
functions of `ℙ(T_Ṽ)` in degrees `m`. Known: `R = ℂ[ω₄]` in degrees ≤ 9 (≤ 11 for the trivial character). For a
curve `C` of genus 1 every element of `R_m` restricts to a constant. With `ω₄` and **one** more tensor `η`
(degree `m₁`): `η⁴/ω₄^(m₁)` is constant on the lift, so `C` is a leaf of one web of the pencil `η⁴ = c·ω₄^(m₁)`: a
one-parameter family of equations, no list. With **two** more: the lift lies in a fibre of a map
`ℙ(T_Ṽ) ⇢ ℙ¹ × ℙ¹`; the fibres are a 2-parameter family of curves and the tangent lifts among them are cut out by
one more closed condition: a finite computation if the result is zero-dimensional. With **three** more
(generically finite `Φ`): (ii). So **what would be needed is three regular tensors beyond the powers of `ω₄`,
algebraically independent with it on `ℙ(T_Ṽ)`, in degrees small enough to compute** (the scan of all 256
characters for `m = 10, 11, 12, …`; each new tensor found also has to be checked not to be a product). For curves
avoiding the nodes the six tensors of `H₄` already do this (M3-14, second statement: plane degree ≤ 6).

(iv) **The degree-by-degree classification (finite for each `d`, no bound on `d`).** By G1-2 a curve `Γ` over `ℚ`
(for (H): `C` over `ℚ` with infinitely many rational points has its image over `ℚ`, of genus 0 or 1) carries a
curve of genus 1 iff it is not a leaf and its contact vector with the nine lines is even at all points of `Γ̃`
except `4 − 4g₀`. For degree `d`: choose the type (`4 − 4g₀` branch passages at special points, all 20 of which are
rational; cuspidal passages `(2,2)`, `(2,2,2)`; tangencies of even order making up `d` on each line; parities as
in M3-15 (5)), impose it on the `(d+1)(d+2)/2` coefficients (or on a parametrisation, `3d + 2` coefficients), and
solve over `ℚ̄` (Gröbner bases over `ℚ`; expected dimension `≤ 1 − 3d/2`). `d ≤ 3` is done (M3-16, M3-17); `d = 4`
needs the quartics of the 5-dimensional systems through four branch points or with two nodes at special
points, etc.; the search agent G1C covers `4 ≤ d ≤ 8` over finite fields. The table of G1-2 gives the complete
list of admissible local types, so a finite-field search can test `#B = 4 − 4g₀` directly and needs no further
condition from `ω₄`.

**What would be needed for a bound on `d` (summary).** One of: (1) an orbifold inequality of Miyaoka type for `V`
*and* a bound `n₂ < 0.586·d` on the cuspidal passages through triple points (G1-9 (2), (3)); (2) three more regular
tensors in computable degree (G1-10 (iii)), or the two twisted sections at `m = 79` computed and coprime
(G1-10 (i)); (3) an argument special to the web of `ω₄` (the rational elliptic surface of the dual pencil, fibres
`IV, IV, I₂, I₂`: the dual of `Γ` is a curve of genus ≤ 1 on it whose only tangencies with the fibres are forced
by flexes of `Γ` and by the triple points, G1-4) — no inequality was found there, and the pencil has sections of
unbounded degree, so none is expected without using the cover.

---

## Prior art, searches, and what could not be opened

Opened through a summarising page reader (30 November 2026): arXiv:1912.08908 (abstract page and PDF;
Theorem 1.4, Prop. 3.3, 3.7, (A.5), §1.4.2, §6: as reported in G1-9 (7)); Miyaoka, Publ. RIMS 44 (2008), EMS Press PDF
(Theorems 1.1, 1.3, Cor. 1.2, 1.4, Remarks A–D; the constants of 1.1 and 1.4 garbled); Ciliberto–Roulleau,
arXiv:1406.7478 (Theorem 2.1 = Miyaoka's inequalities; their own results concern negative curves and curves with
`K·C > (3 + ε)(g − 1)`, not used); arXiv:2305.17923 (abstract only: a bound with slope −1 under vanishing
hypotheses, not applicable). Seen in search results, **not opened**: Langer, arXiv:math/0012180; Roulleau–Rousseau,
arXiv:1303.3377 (canonical surfaces with big cotangent bundle; their count per node as quoted in M3-5);
Bogomolov–De Oliveira (preprint on nodal surfaces); arXiv:2512.06145 (sharpness of Miyaoka's bound for smooth
rational curves); arXiv:1109.1881. **Not found / not opened:** Lu–Miyaoka (1995); Jouanolou's book; the papers on
the Poincaré problem (quoted from memory, marked). From memory, unchecked: Hirzebruch's Kummer coverings of
line arrangements (G1-7 is the case `n = 2` of that construction for this arrangement; no source with the
symmetric tensors of this cover was looked for beyond the searches above). Two web searches in all (Miyaoka's
theorem; symmetric differentials on Kummer covers of arrangements) and one for Lu–Miyaoka. **Not searched for
this lane:** Zenodo, GitHub, MathPages, multimagie.com (the questions here are about general theorems; the prior
art on the surface itself is the one recorded in the rules: MagicNumbers 12 Sep 2026, Bruin–Thomas–Várilly-Alvarado,
Auel–Singer). Nothing found states G1-2, G1-3, G1-6 or G1-7 for this surface; G1-6 is, by the check in
`g1_node_criterion.py`, the closed form of the local count `χ⁰` that Bruin–Thomas–Várilly-Alvarado tabulate, and
may well be in their §3 in another form (their Prop. 3.3 was read only through the summary).

## Not done

The orbifold Miyaoka inequality for `V` (not derived, not found); any bound on the number of cuspidal passages;
the split of `χ_orb` and `c(m)` by character; an upper bound for `h⁰(Y, S^m_T)` for general `m`; any scan beyond
p18's; the computations at `m = 47, 79` (cost above); quartics and higher (G1C's task); the check of M3-14's second
statement; a review by a second agent of anything here. The table of G1-2 is proved only for the rows on a single
line; the other rows rest on M3-15 and on one tested curve each.
