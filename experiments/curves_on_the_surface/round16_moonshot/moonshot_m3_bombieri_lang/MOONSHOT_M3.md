Written by an AI model, not read by a person.

# Moon shot M3: Bombieri–Lang for the surface of magic squares of squares, and the curves of genus ≤ 1

Sub-agent `m3`, round 16, 29–30 November 2026. Tier D (unreviewed). Nothing here changes a count of the census.
No existing file was edited. No claim of novelty or priority is made anywhere.

**Kill-test verdict (first paragraph, as asked).** The lane's kill test is "a family of curves of genus ≤ 1 you
cannot enumerate, or one with infinitely many non-degenerate points". **The lane fails the first clause.** The
family of curves of genus ≤ 1 on `V = X5` and on `X_exc` is finite (Bruin–Thomas–Várilly-Alvarado for `V`; M3-5),
but I cannot enumerate it: the classification is complete only for base curves of bidegree ≤ (1,1) (M3-8) and,
in bidegree (1,2) and (2,1), for the curves that avoid eight rational points (M3-11); the only explicit degree
bound I can derive is `d_x + d_t ≤ 55296` and holds only for part of the curves (M3-6); and the Mason–Stothers
route proposed in the brief gives no bound at all (M3-7, a negative result with its reason).
The second clause did not trigger: no curve of genus ≤ 1 with infinitely many non-degenerate rational points was
found. Independently of the kill test, **the deliverable as worded ("Bombieri–Lang for X_exc ⇒ no 3×3 magic
square of squares") cannot be reached by any argument of this kind** (M3-3): the conjecture gives finiteness
outside a list of curves, never emptiness, and for `X_exc` alone it speaks only of the solutions whose ratio is
exceptional. What can be stated is M3-1 and M3-2.

Status words: **proved** = argument written out here, with what it rests on; **proved given X** = the same, X
being a quoted theorem or a statement of the repository; **computed** = output of a script of this folder;
**as read** = taken from a paper through a summarising page reader (formulas can be garbled; said where);
**from memory** = standard fact recalled by the model, not checked against a page in this session;
**negative result** = a route that does not work, with the reason; **not done** = not done.

Notation: `B = P^1 × P^1` with `x = m/n`, `t = u/v`. The twelve branch curves: the eight graphs (two for each
of `F0, F8, L, U`, conjugate over `Q(i)`; `D_j` is the pair) and the four fibres `x = ±i`, `t = ±i`.
`X5`: the `(Z/2)^5`-cover given by `√F0, √F8, √L, √U, √F4`; `X_exc`: the `(Z/2)^6`-cover with `√(x²+1)`,
`√(2(t²+1))` in place of `√F4`; `X_max`: the `(Z/2)^10`-cover (over `Q(i)`) branched on the twelve curves
separately (`xexc_geometry/XEXC_GEOMETRY.md`). `V ⊂ P^8`: the surface of 3×3 magic squares of squares
(Auel–Singer); `U ⊂ V`: nine distinct entries. For a rational curve `Γ ⊂ B` with birational parametrisation
`φ: P^1_s → Γ`, `d_x, d_t` are the degrees of `x∘φ, t∘φ` and `d = d_x + d_t`; `b`, `r` are the number of points
of `P^1_s` with non-zero parity vector and the rank, so that the components of the preimage have genus
`1 + 2^(r−2)(b − 4)` (`xexc_curves/XEXC_CURVES.md` §1).

---

## 1. Which surface parametrises what (remark R1)

**M3-2 (proved given `G1_FULL_SYSTEM.md`, "The system", and `XEXC_GEOMETRY.md` §1–2, DES-24).**

1. The variety of all 3×3 magic squares of squares is the surface `V ⊂ P^8` (six quadrics, degree 64, 256 nodes).
   Its minimal resolution is minimal of general type with `q = 0`, `p_g = 111`, `K² = 576`, `c_2 = 768`
   (Auel–Singer, arXiv:2609.09351, Theorem 2 and Lemma 1.1, as read in `xexc_prior_art/PRIOR_ART.md`; re-derived
   in the repository as the invariants of `X5`, which is `V`). A point of `V(Q)` is a magic square of rational
   squares up to a common factor and the signs of the nine roots; every one comes from a point
   `(m : n, u : v)` of `B(Q)` at which the five forms are squares. So **the surface whose rational points are the
   magic squares of squares is `V = X5`, and it is of general type.** This is the surface to which
   Bombieri–Lang has to be applied.
2. `X_exc → X5` is a double cover, étale outside 64 nodes. A rational point of `X5` with `m, n` coprime
   integers has `m² + n² = δk²` with `δ` squarefree, and then `2(u² + v²) = δ·□` (because `F4` is a square). It
   lifts to a rational point of the twist `X_exc^(δ)`: `z₁² = δ(m² + n²)`, `z₂² = 2δ(u² + v²)`. So
   `X5(Q) = ⋃_δ image of X_exc^(δ)(Q)`, the union over the squarefree `δ > 0` that are sums of two squares.
   `X_exc = X_exc^(1)` carries exactly the solutions with `m² + n²` a square; the partner map
   `(m, n, t) ↦ (m + n, m − n, (t+1)/(t−1))` of `X5` exchanges the images of `X_exc^(2)(Q)` and `X_exc^(1)(Q)`. The "exceptional
   locus" of the repository is `δ ∈ {1, 2}`.
3. Non-density of `V(Q)` implies non-density of `X_exc^(δ)(Q)` for every `δ` (the preimage of a proper closed
   subset under a finite map is a proper closed subset). The converse direction fails as a matter of logic: a
   countable union of non-dense sets can be dense. So **"Bombieri–Lang for X_exc" is a statement about the
   solutions with exceptional ratio only**; it covers all solutions exactly under the repository's pairing
   conjecture (every solution has `δ ∈ {1, 2}`; known for `m ≤ 1000`, CEN-02). Because `Ṽ` is simply connected
   (Auel–Singer), the cover `X_exc → V` is not étale on the smooth model and Chevalley–Weil gives no finite set
   of twists (`XEXC_GEOMETRY.md` §6.2 says the same for the Gaussian covers).

## 2. The exact conditional theorem (remark R1)

Let `𝒞` be the set of integral curves of geometric genus ≤ 1 on `V` (over `Q̄`), and `𝒞_Q ⊂ 𝒞` the subset of
curves that are defined over `Q` and have infinitely many rational points.

**M3-1 (proved; rests on Faltings' theorem for curves; the finiteness of `𝒞` is Bruin–Thomas–Várilly-Alvarado,
Theorem 1.5, and is not needed for the equivalence).** The following are equivalent:

- (BL_V) `V(Q)` is not Zariski dense in `V` (the statement of the Bombieri–Lang conjecture for the surface
  of general type `V`);
- (F) `𝒞_Q` is finite and `V(Q) ∖ ⋃_{C ∈ 𝒞_Q} C(Q)` is finite.

Consequently, under (BL_V): **all but finitely many magic squares of rational squares (up to scaling and signs
of roots) lie on the curves of `𝒞_Q`; and if every curve of `𝒞_Q` lies in the non-distinct locus `V ∖ U`
(hypothesis (H) of `XEXC_CURVES.md` §5), then there are only finitely many 3×3 magic squares of nine distinct
squares up to scaling.** Nothing in (BL_V), with or without (H), gives that there are none.

*Proof.* (BL_V) ⇒ (F): let `Z` be the Zariski closure of `V(Q)`, a proper closed subset defined over `Q`: a
finite set of points and finitely many curves, each irreducible over `Q` and containing a dense, hence infinite,
set of rational points. Such a curve `C` is geometrically irreducible (a rational point lies on every geometric
component, and two distinct components meet in finitely many points), and has geometric genus ≤ 1 by Faltings.
So the curves of `Z` belong to `𝒞_Q`; conversely every member of `𝒞_Q` lies in `Z`; so `𝒞_Q` is the finite set
of curves of `Z`, and the points of `V(Q)` off these curves are the isolated points of `Z`. (F) ⇒ (BL_V):
`V(Q)` lies in a finite union of curves and points. ∎

What is known about `𝒞_Q` (all from the repository and Auel–Singer, re-checked here only where a script is
named): it contains the 128 conics over the eight fibres `x, t ∈ {0, ∞, 1, −1}` (all over `Q` with rational
points on `V`; they lie in `V ∖ U`). The 16 curves of genus 1 over `x = ±i`, `t = ±i` (centre 0) belong to `𝒞`
but not to `𝒞_Q`: they are defined over `Q(i)` and have no real point. No other member of `𝒞` is known. By M3-8
no member of `𝒞` other than these lies over a base curve of bidegree ≤ (1,1).

**The version for `X_exc` (proved, same proof).** If `X_exc(Q)` is not Zariski dense, then all but finitely
many rational points of `X_exc` lie on the finitely many curves of genus ≤ 1 defined over `Q` with infinitely
many rational points; the known ones are the 128 conics over `t = ±1`, `x = 0, ∞`, which consist of degenerate
squares. Under the pairing conjecture and the analogue of (H) for `X_exc` this gives finitely many magic
squares of distinct squares; without the pairing conjecture it gives finiteness only for exceptional ratios.

**M3-3 (negative result, with its reason; and what stronger conjectures give).**

1. *Emptiness cannot follow.* Every conjecture of this family (Bombieri–Lang; Lang's conjecture on the
   exceptional set; Vojta's conjecture) controls rational points outside a proper closed subset up to a finite
   set. None of them distinguishes "finitely many" from "none". For curves the model is Faltings' theorem: it
   never shows that a curve of genus ≥ 2 has no rational point. So "Bombieri–Lang ⇒ no magic square of squares"
   is not the right form of a theorem; the right form is M3-1. Auel–Singer make the same remark in their
   introduction (as read in `PRIOR_ART.md` §1.1).
2. *Lang's conjecture on the exceptional set* (Hindry–Silverman, Part F.5.2; Abramovich's notes; both from
   memory): the union of the images of non-constant maps from `P^1` and from abelian varieties is contained in
   a proper closed subset `Exc(V)` (geometric part), and `(V ∖ Exc(V))(K)` is finite for every number field `K`
   (arithmetic part). For `V` the geometric part is a theorem: `Exc(V) = ⋃ 𝒞`, a finite union of curves
   (Bruin–Thomas–Várilly-Alvarado). The arithmetic part would give: for every number field `K`, all but
   finitely many magic squares of squares over `K` lie on the curves of `𝒞`. This is stronger than M3-1 in the
   field, not in the conclusion: still finiteness. Note that `Exc(V)` meets `U` (the 16 centre-zero curves), so
   over number fields containing `i` the exceptional set does carry infinitely many squares with nine distinct
   entries when the curve `y² = x³ − x` has positive rank over the field (Auel–Singer, Propositions 3.3–3.5 as
   read).
3. *Uniformity* (Caporaso–Harris–Mazur, J. Amer. Math. Soc. 10 (1997); from memory): if Bombieri–Lang holds for
   all varieties of general type, the number of rational points of a curve of genus `g ≥ 2` over `Q` is bounded
   by a constant `B(g)`. Applied to the ratio curves `C(m : n)` (genus 49 when `m : n` is not one of the 26
   special values): a bound, independent of the ratio, for the number of magic squares of squares with a given
   ratio. This needs the conjecture for varieties other than `V`.
4. *Vojta's conjecture* for `Ṽ` (canonical class `π*O(3)`, empty boundary; from memory): for every `ε > 0`
   there are a proper closed `Z_ε` and a constant `C_ε` with `(3 − ε)·h(P) ≤ C_ε` for `P ∈ V(Q) ∖ Z_ε`, `h` the
   logarithmic height in `P^8`. So it gives the same finiteness, in the form of a height bound for the nine
   roots. It is effective exactly when `Z_ε` and `C_ε` are; no effective form is known, and none is a standard
   conjecture. An effective form would reduce the problem to: (a) the list `𝒞_Q`, (b) the points of the curves
   of `𝒞_Q`, (c) a finite search up to height `C_ε/(3 − ε)`.
5. *What would give emptiness.* (a) An explicit `𝒞_Q` with (H); (b) either an effective height bound as in 4 or
   an arithmetic argument for the finitely many remaining points. Neither (a) nor (b) is supplied by any
   conjecture of this family, and (a) is where this lane stops (section 4).

## 3. Finiteness of the curves of genus ≤ 1; orbifold Chern numbers (remark R2)

**M3-4 (computed, `invariants.py`; the local group orders by hand).** The twelve branch curves are smooth
rational curves, pairwise transversal, with 60 points on two or more of them: 44 on exactly two, 16 on exactly
three, none on four (agrees with `xexc_geometry/branch.txt`). For the orbifold pair
`(B, Δ)`, `Δ = ½·(sum of the twelve curves)`:

    c_1²(B, Δ) = (K_B + Δ)² = O(3,3)² = 18,
    c_2(B, Δ) = e_orb = e(B ∖ D) + ½·e(D ∖ special points) + 44/4 + 16/16 = 56 − 56 + 11 + 1 = 12.

The weight 1/4 at a double point is the local group `(Z/2)²`. The weight 1/16 at a triple point: the local
cover `z₁² = a, z₂² = b, z₃² = αa + βb` of degree 8 is the cone `z₃² = αz₁² + βz₂²`, itself the quotient of
`C²` by `±1`, so the local uniformising group has order 16 (this is `4/(Σ 1/m_i − 1)²` for three lines of
weight 2). So **`c_1² = 18 > c_2 = 12` for the base pair** (and `c_1² ≤ 3c_2`). For every cover of the tower
the orbifold numbers are these times the degree; they agree with the invariants of the repository through
`N·e_orb = c_2 − (3/2)·#nodes`:

| | degree `N` | `K²` | `c_2` (smooth model) | nodes | `N·18`, `N·12` | `K² > c_2` on the smooth model | `(K² − c_2)/6 + (4/27)·nodes` |
|---|---|---|---|---|---|---|---|
| X5 = V | 32 | 576 | 768 | 256 | 576, 384 | no | 160/27 > 0 |
| X_exc | 64 | 1152 | 1344 | 384 | 1152, 768 | no | 224/9 > 0 |
| X_max | 1024 | 18432 | 15360 | 2048 | 18432, 12288 | **yes** | 22016/27 > 0 |

So the coordinator's remark is right for the smooth models of `X5` and `X_exc` (Bogomolov's theorem does not
apply to them as it stands), the orbifold inequality holds for all of them, and the plain inequality holds on
the smooth model high enough in the tower (`X_max`).

**M3-5 (finiteness; proved given the quoted theorems).**

1. `V = X5` contains finitely many curves of genus 0 or 1: Bruin–Thomas–Várilly-Alvarado, Algebra Number
   Theory 16 (2022), Theorem 1.5 (as read: §1.4.2; 256 nodes against a threshold of 217 for six quadrics in
   `P^8`; sections of `S^mΩ` for `m ≥ 47`). Their lower bound (Theorem 1.4, inequality (1.1), as read) is
   `h⁰(S^mΩ) ≥ χ(S^mΩ) + Σ_nodes χ¹`, with leading coefficient `(K² − c_2)/6 + (4/27)·#nodes` in `m³`: the last
   column of the table. The orbifold count of Roulleau–Rousseau gives `1/8` per node (as read in the same
   paper: their `8/3` against `9/4`), which for `V` is exactly 0: `−32 + 256/8 = 0`. So for `V` the orbifold
   inequality `576 > 384` alone is not enough for genuine symmetric differentials on the resolution; the
   refined local count is needed. **The paper proves finiteness only; it does not list the curves and gives no
   degree bound** (as read; their explicit loci are for Barth's sextic and the cuboid surface).
2. `X_exc` contains finitely many curves of genus 0 or 1. First proof: `X_exc → V` is finite, a curve of genus
   ≤ 1 maps onto a curve of genus ≤ 1 or is exceptional, and each curve of `V` has finitely many curves over
   it. A direct proof is expected but not established here: the same count gives `−32 + (4/27)·384 > 0`, and
   even the `1/8` count is positive (`−32 + 48 = 16`); but Theorem 1.4 of the paper is stated for complete
   intersection surfaces with du Val singularities (as read in its §2–3), and `X_exc` is not presented as one
   (the obvious model `z² = (b + d)² + (h + f)²` over `V ⊂ P^8` is not normal: it would have `K = O(4)`, not
   `O(3)`). Whether their Lemma 2.3 and Corollary 2.4 cover `X_exc` was not checked.
3. The minimal resolution of `X_max` has `c_1² > c_2`, so Bogomolov's theorem applies to it directly (from
   memory: finitely many curves of genus ≤ 1 when `c_1² > c_2`), and McQuillan's theorem (from memory: entire
   curves are algebraically degenerate on such a surface) as well.
4. Lu–Miyaoka-type bounds without `c_1² > c_2` exist for *smooth* curves only (Miyaoka, Publ. RIMS 44 (2008),
   Remarks A and D, as read): a smooth rational curve has `K·C ≤ 3c_2 − K² − 5`, a smooth curve of genus 1 has
   `K·C ≤ 3c_2 − K²`. On `Ṽ`: `K·C ≤ 1723`, resp. `1728`, i.e. degree ≤ 574, resp. 576, in `P^8`; on the
   resolution of `X_exc`: 2875, resp. 2880. The curves of genus ≤ 1 one has to fear are singular or pass
   through nodes (`K·C ≥ 3` and ample `K` on the nodal model), so this does not bound them.

**M3-6 (an explicit degree bound, for part of the curves; proved given Miyaoka's Theorem 1.3 (ii) as read, the
invariants of `X_max` (DES-24, tier C) and the Hodge index theorem).** Miyaoka's inequality for an irreducible
curve `C` of geometric genus `g`, not a smooth rational curve, on a minimal surface of general type:
`2(K·C − 3g + 3)² ≤ (3c_2 − K²)(C² + 3K·C − 6g + 6)`, valid when `K·C > 3g − 3`. (Read twice through a page
reader: in the EMS Press PDF of the paper, with a warning about garbled extraction of other formulas, and as
quoted in Bauer et al., "Negative curves on algebraic surfaces", arXiv:1109.1881, Theorem 2.4, inequality (3),
for a surface of non-negative Kodaira dimension; the two readings agree, and agree with what the model recalled
before reading. Not checked against the printed paper.) With `C² ≤ (K·C)²/K²` and the numbers
of `X_max` (`3c_2 − K² = 27648`, `K² = 18432`): `K·C ≤ 165866` for `g = 0`, `K·C ≤ 165888` for `g = 1`
(`invariants.py`). A component of the preimage in `X_max` of a base curve of degree `d = d_x + d_t` has
`K·C = 3d·2^(r′)`. Hence:

> every rational base curve `Γ` whose preimage in `X_max` has components of genus ≤ 1 (`b′ ≤ 4`, where `b′`
> counts the points at which one of the twelve pulled-back divisors has odd order), and every base curve of
> genus 1 over which `X_max` is unramified, has `d_x + d_t ≤ 55296` (and `≤ 27648, 13824, 6912` for
> `r′ = 1, 2, 3`).

`b′ = b_exc + ν`, `ν` the number of points of `P^1_s` over the eight points `(0,0), (∞,∞), (0,∞), (∞,0),
(±1,±1)` (the crossing points of the two graphs of one form) at which both graphs have odd order (proved: a
point has trivial inertia in `X_max` iff all twelve orders are even, because at most three curves pass through
a point). So the bound covers the curves of genus ≤ 1 of `X_exc` whose base curve has `ν = 0`, in particular
those avoiding these eight rational points. For `ν > 0` the lifted curve has genus `1 + 2^(r′−2)·(b′ − 4)`,
and the same inequality bounds `d` only while `ν < 0.53·d` roughly (`(g − 1)/(K·C) < (1 − √(3/4))/3`); `ν ≤ 2d`
is all I can prove. **So no degree bound is established for all curves of genus ≤ 1 on `X_exc` or `X5`, and
the bound obtained is far outside any enumeration.** An effective orbifold version of the theorem on `X_exc`
itself (nodes of weight 2) would scale to about `K·C ≤ 3456` on `X_exc` and `1728` on `V`; I did not find such
a theorem stated for genuine (non-orbifold) curves of genus ≤ 1 and did not prove one.

## 4. The classification by base curves (remark R3)

**Frame (proved; `XEXC_CURVES.md` §1 and Riemann–Hurwitz).** A curve of genus ≤ 1 on `X5` or `X_exc` is an
exceptional curve over a node, or a component of the preimage of a base curve `Γ ⊂ B` that is (i) rational
with `b ≤ 4`, or (ii) of geometric genus 1 with `b = 0` (the cover of its normalisation is unramified). A base
curve of genus ≥ 2 carries only curves of genus ≥ 2, because genus does not drop under a finite map.

**M3-7 (negative result: Mason–Stothers does not bound the degree).** Let `A + B = C` be a linear relation
between three of the forms, for example `F0 + F8 = F4/2` or `L + U = 2F4`. On `P^1_s` write `A = gA′` etc. with
`g` the greatest common divisor, so that `A′ + B′ = C′` with coprime terms of degree `δ ≤ 2d`. If the orders of
`A, B, C` are even at a point, so are those of `A′, B′, C′` (the minimum of the three orders is attained twice,
hence is even). With at most `b` points of odd order, the number of distinct zeros of `A′B′C′` is at most
`(3δ − b)/2 + b`. Mason–Stothers gives `δ + 2 ≤ 3δ/2 + b/2`, that is `δ ≥ 4 − b`: **a lower bound, vacuous as
an upper bound.** The reason is structural: the pencil spanned by `F0, F8` (or by `L, U`) has three members
made of branch curves (`F0`, `F8`, `F0 + F8 = F4/2`), and a line with three orbifold points of weight 2 is spherical
(`2 − 3/2 > 0`); squares satisfying `A + B = C` exist in every degree (Pythagorean triples). The many-term
versions (Brownawell–Masser, Voloch; Cartan's second main theorem over function fields; from memory) truncate
multiplicities at level `n − 1 ≥ 2` for relations with `n + 1 ≥ 4` terms, and a double zero truncated at level 2
is not reduced: for the twelve bilinear forms as hyperplanes of `P^3` the best possible shape is
`(12 − 4)·d ≤ Σ N^(3) − 12 ≤ 12d − 12`, again vacuous. What is needed is the inequality with truncation at
level 1 on a surface. That is the content of Bogomolov–Miyaoka (section 3), which holds here because
`c_1² > c_2` for the orbifold pair, but only non-effectively (M3-5) or with the constants of M3-6.
Evidence that single characters cannot bound anything: on every curve of the `(y, w)`-plane of
`XEXC_GEOMETRY.md` §1 the two fibre forms are squares identically; the double covers `√F_j` of `B` are rational
surfaces; the covers `√(F_iF_j)` are K3 surfaces.

**M3-9 (a parity lemma; proved).** Let `Γ` be rational with `d = d_x + d_t` odd and `b ≤ 4` on `X5` or on
`X_exc`. Then
for each `j ∈ {0, 8, L, U}`: `Γ` passes through one of the two crossing points of the graphs of `F_j`, or two
of the at most four odd points lie on `D_j`, one on each graph. *Proof.* Each graph pulls back to a divisor
of odd degree `d`, so it has a point `p` of odd order. If the other graph of `F_j` also has odd order at `p`,
then `φ(p)` is a crossing point of the two graphs. Otherwise `F_j` has odd order at `p`. ∎ In particular, if
`Γ` avoids the eight crossing points `(0,0), (∞,∞), (0,∞), (∞,0), (±1,±1)`, then each of the eight graphs
contains an odd point; a point of `B` off the eight crossing points lies on at most two graphs, and the points
on two graphs are the 16 triple points and the 32 crossing points of `D_{0,8}` with `D_{L,U}`
(`classify_12.py`: each of the 48 lies on exactly two). So `b = 4`, the four odd points map to four of these 48
points, and each graph contains exactly one of them.

**M3-8 (classification in bidegree ≤ (1,1); proved given the computations `t2_systems.py` and
`classify_11.py`, and `analyse()` of `xexc_curves/xc_common.py`).**

> No irreducible curve of bidegree (1,1) on `B` has `b ≤ 4` on `X5` or on `X_exc`. Together with the
> classification of the fibres (`XEXC_CURVES.md` §3, exact): the base curves of bidegree ≤ (1,1) that carry
> curves of genus ≤ 1 are exactly the eight fibres `x, t ∈ {0, ∞, 1, −1}` (conics) and, on `X5` only, the four
> fibres `x, t = ±i` (the 16 curves of genus 1).

*Proof.* Let `Γ: t = g(x)` be irreducible of bidegree (1,1), not one of the eight graphs (for those `b = 12`,
`XEXC_CURVES.md` §3). `Γ` is smooth, meets each graph in 2 points with multiplicity and each fibre once,
transversally. `S` denotes the set of points of `Γ` with non-zero parity vector, `O_j ⊂ S` the points where
`F_j` has odd order (`j = 0, 8, L, U`); `|O_j|` is even.

*Local facts.* The twelve curves are pairwise transversal (`invariants.py`: no tangent pair), so at a point
`Γ` is tangent to at most one of them. (1) The two graphs of `F_j` meet only at their two crossing points.
(2) Two forms of different types (`{0,8}` and `{L,U}`) vanish together only at the 32 crossing points; `F0` and
`F8` (or `L` and `U`) only at triple points, which lie on the fibres `x = ±i`, `t = ±i`; the four points
`Q = (±i, ±i)` lie on no graph. (3) `O_j = ∅` if and only if (a) `Γ` is tangent to both graphs of `F_j`, or
(b) `Γ` passes through both crossing points of the graphs of `F_j`. Indeed, if a graph meets `Γ` in `P + P′`,
`P ≠ P′`, the order of `F_j` at `P` is even only if `P` is on the other graph too, i.e. a crossing point, and
then the same holds for `P′`; if it meets `Γ` in `2P` and `P` is a crossing point, the order of `F_j` at `P`
is 3; and a graph tangent to `Γ` away from the crossing points cannot be paired with a graph through both
crossing points, because these lie on both graphs.

*T2: no curve has `O_j = ∅` for both forms of one type* (`t2_systems.py`): (a)+(a) is four quadrics in `P^3`
plus `ad − bc ≠ 0`, Gröbner basis `[1]` for both types; (a)+(b): in the pencil through the two crossing points
of one form the two discriminants of the other form have a common root only at reducible members; (b)+(b) is
impossible because two of the four points lie on one fibre.

*`X_exc`.* The fibre forms have odd order exactly at the points `p_1, …, p_4` of `Γ` on `x = ±i`, `t = ±i`;
`W = {p_1, …, p_4}` has 4, 3 or 2 elements according to the number (0, 1, 2) of points `Q` on `Γ`.
- `|W| = 4`: `S = W`. If `O_j ≠ ∅` then `O_j ⊂ W` consists of triple points of the type of `j`, at least two.
  By T2 both types have a form with `O_j ≠ ∅`, so `Γ` passes through four triple points, one on each fibre:
  list T1.
- `|W| = 3`: `S ⊂ {Q, p_a, p_b, p}` with one free point `p`. By T2 there are `j ∈ {0,8}`, `j′ ∈ {L,U}` with
  non-empty `O_j, O_{j′} ⊂ {p_a, p_b, p}`; a common point is `p`; so `{O_j, O_{j′}} = {{p_a, p}, {p_b, p}}` and
  `p_a, p_b` are triple points: list T3.
- `|W| = 2`: `S ⊂ {Q_1, Q_2, p, p′}`; by T2, `O_j = O_{j′} = {p, p′}` for some `j, j′` of different types, so
  `p` is one of the 32 crossing points: list T4.

*`X5`.* Now `F4` has odd order at the points `p_k` that are not points `Q`.
- No `Q` on `Γ`: as the first case above: T1.
- One `Q`: `S ⊂ {p_a, p_b, p, p′}` with two free points. Take `j, j′` as above. A point of `O_j ∩ O_{j′}` is a
  crossing point (it is not `p_a` or `p_b`, which can only be triple points, of one type); a point `p_a` or `p_b`
  that lies in `O_j` or `O_{j′}` is a triple point. If the two sets have two common points, `Γ` passes through
  two crossing points. If exactly one, each set has a further point outside the other, two different points
  among the three remaining ones, so one of them is `p_a` or `p_b`: a crossing point and a triple point. If
  none, the two sets cover `{p_a, p_b, p, p′}`: two triple points. In every case `Γ` passes through `Q` and two
  points among the eight triple points of the two other fibres and the 32 crossing points: list T3 (as
  enumerated: all pairs).
- Two `Q`: `S` consists of at most four free points. If `O_j ∩ O_{j′} ≠ ∅`: a crossing point, list T4. If
  not, `O_j` and `O_{j′}` are two disjoint pairs. The partner `j*` of `j` (same type) has `O_{j*} = ∅`, or
  `O_{j*}` meets `O_j` (a triple point: impossible, the points of `Γ` on the four fibres are `Q_1, Q_2`), or
  `O_{j*} = O_{j′}` (a crossing point: T4). The same for the partner of `j′`. So outside T4 one form of each
  type is even on a member of the pencil through `Q_1, Q_2`: list T6. In both pencils the two discriminants of
  each form are coprime as polynomials in the parameter, so case (a) does not occur for finite parameter; the
  members with case (b), which include the two members at infinite parameter, are `t = ±x^{±1}`.

*Enumeration* (`classify_11.py`, exact over `Q(ζ24)`): T1: 256 point sets, 64 reducible, 32 are branch graphs,
160 curves with `b = 12` on both surfaces; T3: 3120 point sets, 432 reducible, 2688 curves, `b ≥ 8` on `X5` and
`≥ 10` on `X_exc`; T4: 64 curves, `b ∈ {8, 12}` resp. `{10, 14}`; T6: four curves, `b = 8` resp. `10`. In all
2420 distinct irreducible curves; smallest `b`: 8 on `X5`, 10 on `X_exc`; none with `b ≤ 4`. ∎

The proof gives no statement such as "`b ≥ 8` for every (1,1)-curve"; it excludes `b ≤ 4` only.

**M3-11 (bidegree (1,2) and (2,1), partial; proved given `classify_12.py` and M3-9).**

> No curve `t = N(x)/D(x)` or `x = N(t)/D(t)` with `N/D` of degree 2 that avoids the eight crossing points
> `(0,0), (∞,∞), (0,∞), (∞,0), (±1,±1)` has `b ≤ 4` on `X5` or on `X_exc`.

*Proof.* Let `Γ: t = N(x)/D(x)`; `d = 3`. By M3-9 the odd points are four of the 48 special points, with
distinct `x` (a graph has one point over each `x`), covering the eight graphs once each. On each graph `γ` the
pulled-back cubic has all its odd-order points among the odd points of `Γ` (the other graph of the same form
does not meet `γ` on `Γ`), so it is `(x − x_s)·(square)` or `(x − x_s)³`, `s` the odd point on `γ`: the residual
quadratic has discriminant 0. `classify_12.py` enumerates the 960 sets of four special points covering the
eight graphs once each: 388 have two points with the same `x`; 10 lie on one fibre `t = c`, where every form
through them is reducible; for the other 562 the forms `tD − N` through the four points are a pencil, the
eight discriminants are polynomials in the pencil parameter with constant gcd, and they do not all vanish at
the member at infinity. So no such curve exists. The exchange `(x, t) ↦ (t, x)` preserves the twelve curves
and the eight points. ∎

*Slightly more (proved).* A curve of bidegree (1,2) or (2,1) with `b ≤ 4` passes through one of the eight
crossing points with odd contact with both graphs there. Indeed, at a crossing point on `Γ` the two contacts
are (1,1), (3,1), (1,3) (both odd) or (2,1), (1,2) (then the point is an odd point lying on one graph with odd
order only); if no crossing point has both contacts odd, the eight graphs need eight odd-order incidences
from at most four odd points with at most two each, so no odd point is a crossing point, `Γ` avoids the
eight points, and the statement above applies.

Not covered: the curves of bidegree (1,2), (2,1) through one of the eight points with both contacts odd.

*What is left in bidegree (1,2), for `X_exc` (proved; a reduction, not a result).* Let `Γ: t = N(x)/D(x)` have
`b ≤ 4` on `X_exc`. Its odd points are `p_±` (over `x = ±i`) and at most two more, `s_3, s_4`. Each of the
eight graphs has a point of odd order that is a crossing point with both contacts odd (it serves both graphs
of its form) or an odd point of `Γ`. An odd point serves at most two graphs; `p_±` serves a graph only if it is
a triple point; `s_3` or `s_4` serves two graphs only if it is one of the 48 special points. If `ν′` forms are
served by crossing points, `a` of the points `p_±` are triple points and `s` of the points `s_3, s_4` are
special, then `2a + 2s + (2 − s) ≥ 8 − 2ν′`, and `Γ` satisfies at least `ν′ + a + s ≥ 3` linear incidence
conditions with explicitly listed points (the minimum 3 is attained for `(ν′, a, s) = (3, 0, 0), (2, 1, 0),
(1, 2, 0)`). So the curves not covered by M3-11 lie in finitely many explicit linear families of dimension ≤ 2
of the 5-dimensional space of such curves, each still subject to about ten further conditions (tangency to the
graphs without odd point, and to the fibres `t = ±i`). These families were not computed.

**Beyond that: not done.** The same method (odd points are forced onto the 60 special points; even points are
tangencies or crossing points) applies in principle to bidegree (1,2), (2,1), (2,2), with tangency systems in 5
and 8 parameters; I did not carry it out. The dimension count is `2d − 1` parameters against about `5d − 2`
conditions, so curves with `b ≤ 4` have to pass through special points with high contact; that is a heuristic,
not a bound. Base curves of genus 1 with `b = 0` (first possible in bidegree (2,2): 20 conditions on 8
parameters) were not searched. The repository's searches (`XEXC_CURVES.md` §3: 6,464 graphs of degree 2 over
`Q` in a box, exact, smallest `b = 18`) are the only data beyond (1,1). The 1204 curves of Auel–Singer's Picard
lattice were not examined for their genus.

## 5. Rational points on the curves found

**M3-10 (computed, `ranks.py`; ranks by PARI `ellrank`, not certified by a second system).**

| curves | surface | genus | field | rational points | non-degenerate rational points |
|---|---|---|---|---|---|
| 128 conics over `x, t ∈ {0, ∞, ±1}` | X5 | 0 | `Q` | infinitely many | none (the curves lie in `V ∖ U`) |
| 128 conics over `t = ±1`, `x = 0, ∞` | X_exc | 0 | `Q` | infinitely many | none |
| 128 conics over `t = 0, ∞`, `x = ±1` | X_exc | 0 | `Q(√2)` | none | none |
| exceptional curves (256 / 384) | resolutions | 0 | not determined | points of the nodal model | none (nodes have zero or repeated cells, or centre 0) |
| 16 curves over `x = ±i`, `t = ±i` | X5 | 1, `j = 1728` | `Q(i)` | none (no real point) | none |

For the 16 curves of genus 1: each is `y₁² = t² − 1, y₂² = t` over `Q(i)` (checked on `x = i`), i.e.
`y² = s⁴ − 1`, with Jacobian `y² = x³ + 4x` (conductor 32), 2-isogenous to `y² = x³ − x`. PARI: rank 0 over
`Q` for both and for their twists by −1 (the same curves), hence rank 0 over `Q(i)`; torsion over `Q(i)` of
order 8. The eight points with `s ∈ {0, ∞, ±1, ±i}` are therefore all the points over `Q(i)`, and they have
`t ∈ {0, ∞, 1, −1}`: **even over `Q(i)` these curves carry only points on the degenerate fibres.** (The other
fibres follow by the symmetries `x ↦ −x`, exchange; not recomputed.) No elliptic curve of positive rank over
`Q` occurs in the list, so the second clause of the kill test did not trigger. This is the whole list of
curves "where examples could be" that is established: it contains no candidate.

## 6. `X5` off the exceptional locus (item 4)

The three items for `X5 = V` are the statements above: the conditional theorem is M3-1 (it is about `V`);
finiteness is Bruin–Thomas–Várilly-Alvarado's theorem, with orbifold numbers `576 > 384` and smooth numbers
`576 < 768` (M3-4, M3-5); the classification by base curves is M3-8 (done for `X5` and `X_exc` together), with
the 16 curves of genus 1 as the only difference. Off the exceptional locus nothing more is available: the twists
`X_exc^(δ)` have the same geometry, so the same finite list of base curves, and their rational points are
governed curve by curve.

## 7. What is true unconditionally from this lane (item 5)

1. (Faltings + M3-8 + `XEXC_CURVES.md` §3.) For every Möbius transformation `g ∈ PGL_2(Q)` there are only
   finitely many magic squares of rational squares, degenerate ones included, whose two ratios satisfy
   `u/v = g(m/n)`; and for every ratio `m/n ∉ {0, ∞, ±1}` only finitely many with that ratio (known). Reason:
   the curves over these base curves have genus ≥ 2. The same holds for the relations `u/v = g(m/n)` and
   `m/n = g(u/v)` with `g` of degree 2 over `Q` whose graph avoids the eight points of M3-11. This is an
   explicit infinite list of curves of genus ≥ 2 with finitely many points each, with no bound on the number
   of points and no uniformity.
2. (Bruin–Thomas–Várilly-Alvarado.) The set `𝒞` is finite, so `𝒞_Q` is finite; on `X_exc` as well (M3-5).
3. The known part of `𝒞`: 128 conics, 256 exceptional curves, 16 curves of genus 1 over `Q(i)`; of these only
   the conics have infinitely many rational points, all degenerate (M3-10).
4. Nothing more: no unconditional finiteness or emptiness statement for `U(Q)` follows.

## 8. Prior art, and what this lane adds

Already in the literature or in the repository: the surface, its invariants and its general type (Auel–Singer);
finiteness of `𝒞` (Bruin–Thomas–Várilly-Alvarado, Theorem 1.5); the conics and the 16 centre-zero curves
(Auel–Singer §3); the remark that Bombieri–Lang would not settle the problem (Auel–Singer, introduction); the
cuboid analogue of the conditional statement (Stoll–Testa §7); the conditional proposition with hypothesis (H)
(`XEXC_CURVES.md` §5, DES-27, "routine"); `X_exc` and its invariants (DES-24); the genus formula and the
searches (DES-27, DES-28).

Added here, none of it deep: the equivalence form M3-1 and the bookkeeping M3-2 (twists, what "for X_exc"
covers); the orbifold Chern numbers `18 > 12` of the base pair and the table of M3-4, with the observation that
the `1/8`-per-node count is exactly 0 on `V`; the explicit but useless bound M3-6; the negative result M3-7; the
complete classification in bidegree (1,1) (M3-8), which turns the repository's numerical scan of Möbius graphs
in boxes into a statement for all (1,1)-curves; M3-9 and the partial classification M3-11 in bidegree (1,2),
(2,1); the `Q(i)`-points of the centre-zero curves (M3-10).

Searched (29–30 November 2026): arXiv (through a web search engine; abstract page and ar5iv HTML of
arXiv:1912.08908; PDF of arXiv:1109.1881 for the quotation of Miyaoka's inequality), EMS Press page and PDF of
Miyaoka's paper, web searches for "magic square of squares" with
"Bombieri–Lang", "Lang's conjecture", "Vojta", "general type", restricted also to Zenodo and GitHub: nothing
beyond the sources already in `xexc_prior_art/PRIOR_ART.md`. MathPages and multimagie.com were not re-opened in
this lane (the repository's earlier notes report no statement on Bombieri–Lang there). Not opened: Hindry–
Silverman, Abramovich's notes, Caporaso–Harris–Mazur, Lu–Miyaoka (Math. Res. Lett. 1995), McQuillan, Bogomolov
(all quoted from memory); Auel–Singer and Stoll–Testa were not re-opened (quoted from `PRIOR_ART.md`);
Bremner, Robertson, Várilly-Alvarado's survey likewise. The ar5iv page of arXiv:1611.06420 (orbifold Chern
class inequalities) was opened and concerns threefolds; it has no bound for curves on orbifold surfaces in the
part read.

## 9. Not done

Classification of base curves of bidegree (1,2), (2,1) through one of the eight crossing points, and of
bidegree (2,2) and higher; base curves of genus 1; a degree
bound valid for all curves of genus ≤ 1 on `X_exc` or `V`; an effective orbifold Bogomolov–Miyaoka inequality
on the nodal surfaces; checking Miyaoka's inequality and the Bruin–Thomas–Várilly-Alvarado bound against the
printed papers; the genera of the 1204 curves of Auel–Singer; the fields of the exceptional curves; the centre-
zero curves on the three other fibres by direct computation; any certification of the rank-0 statements beyond
PARI's `ellrank`.

---

## 10. Follow-up (30 November 2026): explicit symmetric differentials; the rational curves on V

Appended after the coordinator's follow-up. Sub-agent `m3`, tier D (unreviewed; exact computations, read by no
person). No novelty or priority claim; what was searched is at the end of this section.

**Kill-test verdict of the follow-up.** Not triggered: the first non-zero spaces occur at `m = 3` and `m = 4`.
Outcome (c) of the brief for genus 0, with no hypothesis: **there is a symmetric 4-differential `ω_4` that is
regular on the whole minimal resolution `Ṽ` of the surface of magic squares of squares; its web is integrable in
closed form; and the rational curves on `Ṽ` are exactly the 256 exceptional curves and the 128 known conics
(Theorem M3-12).** This replaces, for genus 0, the first-paragraph verdict of this file ("cannot enumerate"):
the genus-0 part of the list is now complete; the genus-1 part is not (M3-14 gives a constraint only).

The computation was done on the plane model suggested by the coordinator's tip, not on `P^1 × P^1`:
`P^2 = {(E : α : β)}`, the nine cells of the square are `E + iα + jβ`, `i, j ∈ {−1, 0, 1}` (Lucas form; `E` is
the centre), and `V → P^2`, roots ↦ (centre, two differences), is the `(Z/2)^8`-cover branched on the nine
**cell lines** `ℓ_ij = {E + iα + jβ = 0}`. In the square, `E ± α`, `E ± β` are the four corner cells and
`E ± (α+β)`, `E ± (α−β)` the four edge cells (the cells that are identically squares in the `(m, n, u, v)`
parametrisation). Three cell lines meet exactly at the eight points where three cells in arithmetic progression
vanish (the eight lines of the 3×3 grid of indices `(i, j)`); twelve further points lie on two cell lines.
Affine chart used in the statements: `E = 1`, `a = α/E`, `b = β/E`.

### 10.1 The local condition (M3-L, proved)

1. *Ramification.* The characters of the cover are the even subsets `T` of the nine lines (the function
   `√(∏_{T} ℓ)` up to a power of a fixed linear form); the inertia element of a line pairs non-trivially with
   some character, and the elements of three lines are independent. So the ramification index is 2 along each
   cell line; over a point on two lines `V` is smooth; over each of the eight triple points there are 32 points,
   each locally `z₁² = l₁, z₂² = l₂, z₃² = λl₁ + μl₂`, a node: these are the 256 nodes of `V`. (For the
   coordinator's set-up: each of the twelve curves of `B = P^1 × P^1` is a component of exactly one of the five
   branch divisors of `X5 → B`, so the index is 2 along each of them as well. `B → P^2` has degree 8, its
   characters are the even subsets of the four edge-cell lines, and the space `H_m` of the brief on `B` is the
   sum of the eight corresponding pieces below.)
2. *Along a line.* Let `f` be a local equation of a cell line and `s` a transversal coordinate. A rational
   symmetric `m`-differential `η = Σ_k c_k (df)^k ds^(m−k)` on `P^2` has the property that `η·√(∏_T ℓ)` is
   regular on `V` over the general point of the line if and only if `c_k` has a pole of order at most
   `⌊k/2⌋` (line not in `T`), resp. `⌊(k+1)/2⌋` (line in `T`). *Proof.* With `w² = f`: `df = 2w dw`, so
   `c_k (df)^k = 2^k c_k w^k (dw)^k`, multiplied by `w` if the line is in `T`; regular iff
   `2·ord_f(c_k) + k (+1) ≥ 0`. The condition does not depend on `s`, because `ds → ds + h df` only moves
   terms to higher `k`. ∎
3. *Everywhere else on the smooth locus of `V`.* A tensor satisfying 2 along the nine lines is regular on the
   smooth locus of `V` (Hartogs, at the points over the twelve double points). Call `H_m^T` the space of such
   `η`; `H_m = H_m^∅`. At infinity of a chart whose line at infinity is not a cell line the condition is
   ordinary regularity of `η·√(∏_T ℓ)`.
4. *At a node.* Let `p` be a triple point, `(A, B)` linear coordinates centred at `p` with `A, B` two of the
   three lines. The cone `z₃² = λz₁² + μz₂²` is `C²_ξ/±1` with `z_i` quadratic in `ξ`, so `A, B` are quartic
   forms in `ξ`. A tensor of `H_m^T` pulls back to a regular tensor on `C²_ξ` (regular off the origin by 2,
   then Hartogs). If the expansion of `η√(…)` at `p` starts in homogeneous degree `δ` (order of the numerators
   minus order of the denominators, plus half the number of lines of `T` through `p`), its pull-back starts in
   degree `ν = 4δ + 3m ≥ 0` in `ξ`, `ν ≡ m (mod 2)`. On the minimal resolution (blow-up of `C²_ξ` divided by
   `±1`; `ζ = ξ₁`, `η = ξ₂/ξ₁`, `z = ζ²` an equation of the exceptional curve `E_p`) a term of degree `ν` becomes
   `z^((ν+2l−m)/2) dz^(m−l) dη^l`. So the tensor has a pole of order at most `(m − ν)/2` along `E_p`, and it is
   **regular along `E_p` if and only if `ν ≥ m`**, i.e. `δ ≥ −m/2`. ∎
5. *Restriction to curves.* If `ω` is regular on `Ṽ` and `C ⊂ Ṽ` has geometric genus 0, then `ω|_C = 0`; for
   genus 1, `ω|_C = c·(dz)^m` with `c` constant. If `ω` has poles of order at most `q` along some exceptional
   curves, a rational curve meeting those curves with total multiplicity `< 2m/q` still has `ω|_C = 0`.

### 10.2 The method and its test (computed)

`sd_common.py`: unknown numerators of the forced degree, linear conditions from the jets along each line at
sample points and from the divisibility at infinity, solved modulo a prime below `2^26` (a dimension modulo `p`
is an upper bound for the dimension over `Q`; 0 modulo `p` proves 0). Non-zero spaces used below are lifted to
`Q` (40 primes, rational reconstruction) and re-verified exactly by a separate PARI routine (`sd_exact.py`).

Test on a case with a known answer (`sd_toy.py`): the complete quadrilateral with weight 2 on its six lines
is a quotient of an abelian surface with linear part the reflection group `G(4,2,2)` (from memory), so the
invariant differentials are its invariant polynomials (degrees 4, 4) and, for the character of all six lines,
its anti-invariants (degree 6 times invariants). Computed: `dim H_m = 0, 0, 0, 2, 0, 0, 0, 3` for
`m = 1..8` (expected the same), and for the twisted piece `0, 0, 0, 0, 0, 1, 0, 0, 0, 2` for `m = 1..10`
(expected the same). 18 of 18 values agree.

### 10.3 Dimensions for the nine cell lines (M3-D; computed)

| `m` | all 256 characters together | trivial character `H_m` | regular on `Ṽ` (`ν ≥ m` at all nodes), trivial character |
|---|---|---|---|
| 1 | 0 (`q = 0`) | 0 | 0 |
| 2 | **0** | 0 | 0 |
| 3 | **1** (the character of the four corner cells) | 0 | — |
| 4 | **16** = 6 + 10 (ten characters of two lines, 1 each) | **6** (exact over `Q`) | **1** (exact over `Q`): `ω_4` |
| 5 | not scanned | 0 | 0 |
| 6 | not scanned | 10 (exact over `Q`) | 0 |
| 7 | not scanned | 10 (mod `p`) | not computed |
| 8 | not scanned | 33 (mod `p`); 13 with `ν ≥ 4` | 1 (mod `p`; contains `ω_4²`) |

Zeros are proved; the entries "exact" are proved (verified basis plus the upper bound mod `p`); the others are
upper bounds. Comparison with Riemann–Roch: the orbifold formula for `V` with its 256 nodes (Kawasaki; from
memory, and `h² = 0` assumed) gives `χ = 32m³ − 192m² − 144m + 80 + 32(−1)^m(m+1)`: −624, −1344, −1360 for
`m = 2, 3, 4`, first positive at `m = 7` (384). So Riemann–Roch predicts nothing below `m = 7`; the sections at
`m = 3, 4` come from the special position of the nine lines. For the trivial character the leading term is
`m³(9/4 − 3/2)/6 = m³/8` (coordinator's numbers; 64 at `m = 8` against 33 found). For the coordinator's `B`:
`dim H_m(B) = 0, 0, 0, 8` for `m = 1..4` (the sum of the eight pieces; not computed on `B` itself, so the
"common piece" comparison of the two models was **not done**).

### 10.4 The two differentials (M3-W; proved given `sd_theorem.py`, `sd_web.py`, `sd_exact.py`)

With `u₀ = a db − b da` and `D = (1−a²)(1−b²)(1−(a−b)²)(1−(a+b)²)` (the product of the eight cells other than
the centre, in the chart `E = 1`):

    ω_3 = [ u₀³ − a db³ + b da³ ] · √((1−a²)(1−b²)) / D,
    ω_4 = [ u₀⁴ − a² db⁴ − b² da⁴ − 3(a²+b²) da² db² + 4ab da db (da² + db²) + 3 da² db² ] / D.

(In the coordinates `w₀ = α dβ − β dα`, `w₁ = β dE − E dβ`, `w₂ = E dα − α dE` the numerator of `ω_3` is
`E w₀³ + α w₁³ + β w₂³`.)

- `ω_3` spans the only non-zero piece of degree 3 (all 256 characters scanned). It is regular on the smooth
  locus of `V`; `ν = 3, 5, 3, 3, 5, 3, 1, 1` at the eight triple points, so it is regular on `Ṽ` except for
  simple poles along the 64 exceptional curves over the two points `E = 0, α = ±β` (centre and two opposite
  edge cells vanish).
- **`ω_4` is regular on all of `Ṽ`:** the pole condition holds along the nine lines (checked in two charts),
  and its homogeneous degree is −2 at each of the eight triple points, so `ν = 4 = m` (`sd_theorem.py`, steps
  1, 2; a negative control fails as it should). It is, up to a constant, the tensor found by the linear algebra
  with the extra vanishing at the triple points (ratio 1/74), and that tensor was verified by the independent
  PARI routine. **Independent confirmation:** its restriction to the centre line `E = 0` (`c = β/α`) is
  `dc⁴/(c²(c²−1)²) = (dc²/(c(c²−1)))²`, the fourth power of the invariant differential of `y² = c(c²−1)`: on the
  16 known curves of genus 1 (centre 0, `j = 1728`) it is the constant multiple of `(dz)⁴` that item 5 of 10.1
  demands.

### 10.5 The web of `ω_4` and the rational curves (Theorem M3-12)

**M3-12 (proved, given the exact computations of `sd_theorem.py` (sympy) and the arguments of 10.1; rests on
nothing conditional).**

> The irreducible curves of geometric genus 0 on the minimal resolution `Ṽ` of the surface of 3×3 magic squares
> of squares are exactly the 256 exceptional curves and the 128 conics of the non-distinct locus (the 64 + 64
> curves over the lines `α = 0` and `β = 0`: squares whose nine entries are `c − β, c, c + β`, each three times).

*Proof.* Let `C ⊂ Ṽ` be rational, not exceptional, and `Γ ⊂ P^2` its image, a curve. By 10.1 (5) and the
regularity of `ω_4`, `ω_4|_C = 0`.

(i) *`Γ` a cell line.* Then `C` is a component of the reduced preimage of a cell line; these have genus 17
(corner cell), 5 (edge cell), 1 (centre) (`sd_theorem.py` step 5; the same numbers as in `XEXC_CURVES.md` and
Auel–Singer). Not rational.

(ii) *`Γ` not a cell line.* Then `Q(Γ′) = 0` along `Γ`, `Q` the numerator of `ω_4`. With `db = p da` and
`u = ap − b` (the line `b = pa − u` is the tangent line), identically

    Q = 2 a p u (p² − 1) + (u² − 1)(u² − 3p²).

*Lines.* `b = p₀a − u₀` is a leaf iff `p₀u₀(p₀²−1) = 0` and `(u₀²−1)(u₀²−3p₀²) = 0`; `a = a₀` iff
`a₀²(a₀²−1) = 0`. So the linear leaves are: `a = 0`, `b = 0`; the eight cell lines of the chart; and the four
lines `a ± b = ±√3`. Over `a = 0` and `b = 0` the components are the 128 conics (`b = 3`, `r = 2`, genus 0, 64
components each); over `a ± b = ±√3` they have genus 49 (`b = 7`, `r = 6`).

*Other curves.* The dual curve `Γ^∨` (tangent lines, coordinates `(p, u)`) satisfies `a = du/dp`, so along it
`2pu(p²−1) du + (u²−1)(u²−3p²) dp = 0`. The function `C = p(p² − u²)/(u² − 1)` is a first integral (checked),
so `Γ^∨` is a component, not a line, of a member of the pencil of cubics

    u²(p + C) = p³ + C      (the pencil of cubics through the nine points dual to the nine cell lines).

Its singular members are `C = 0, ∞` (three concurrent lines each) and `C = ±1` (a line and the conic
`u² = p² ∓ p + 1`); all other members are smooth cubics (Gröbner computation). The dual of a smooth cubic has
genus 1, so it is not `Γ`. The duals of the two conics are the conics `Γ_±: 4(a² ∓ ab + b²) = 3`; each is
tangent to six of the nine cell lines and meets the other three in two points each, so the components over it
have `b = 6`, `r = 3`: genus 5 (32 components each). Not rational. ∎

Checks that the statement passes: the base lines of the 128 conics are leaves of the web of `ω_4` (they have to
be); `ω_4` restricts to `(dz)⁴` on the 16 curves of genus 1; the 32 curves of genus 5 of the non-distinct locus
(over `a = ±b`) are not leaves (`Q = 3` there), which is allowed.

**Consequences (proved given M3-12).**

1. *Polynomial analogue.* A rational curve on `V` is a non-constant family of magic squares of squares with
   entries in `C(s)`. So: **every 3×3 magic square whose nine entries are squares in `C(s)` is, up to a common
   factor, either constant or one of the degenerate families with three distinct values (`α = 0` or `β = 0`).
   There is no parametric family of magic squares of nine distinct squares, over any field of characteristic
   0.** (Parametric families with seven or fewer square entries are not concerned.)
2. *Conics.* The 128 conics are all the conics on `V`, and all its rational curves; Auel–Singer leave the
   question for conics open (their Remark A.2, as reported in `PRIOR_ART.md`).
3. *For M3-1.* The genus-0 members of `𝒞` are known: `𝒞_Q` consists of the 128 conics (which lie in `V ∖ U`)
   and of curves of genus 1 over `Q` of positive rank, if any. Under Bombieri–Lang for `V`, all but finitely
   many magic squares of rational squares lie on the conics or on such curves of genus 1.
4. *For `X_exc` and the base model.* A rational curve on `X_exc` maps onto one on `V`, so the rational curves
   on `X_exc` are the exceptional curves and the curves over the 128 conics. M3-8 and M3-11 (no base curve of
   bidegree (1,1), resp. (1,2) off eight points, carries a curve of genus 0) are special cases; their
   genus-1 parts are not implied.

### 10.6 Earlier steps of the same computation (kept as cross-checks)

- `ω_3` (M3-W): every rational curve meeting the 64 exceptional curves over `E = 0, α = ±β` with total
  multiplicity at most 5 is a leaf of the 3-web `u₀³ = a db³ − b da³`. This web is integrable too:
  `(u²−1)p²/(u²(p²−1))` is a first integral, the leaves are the duals of the quartics
  `p²(u²−1) = C u²(p²−1)` and twelve lines (the eight cell lines of the chart and `a = 0`, `b = 0`, `a = ±b`).
  `Res_p(ω_3, ω_4) = 27 a²b²(a²−1)(b²−1)((a−b)²−1)²((a+b)²−1)²`: the common leaves of the two webs are
  `a = 0`, `b = 0` and cell lines, in agreement with M3-12.
- `H_4` (six tensors, exact): each 5×5 minor of the 6×5 coefficient matrix is (product of the nine lines)⁶
  times a sextic, and the sextics have no common factor (`sd_locus.py 4`): no curve other than the cell lines
  is a common integral curve. `H_6` (ten tensors, exact; `ν ≥ 2` at every node, so poles of order ≤ 2 on the
  exceptional curves): each 7×7 minor examined is (lines: multiplicities 12 or 13) times a polynomial of
  degree 14, with constant gcd (`sd_locus.py 6`, 5 minutes). By 10.1 (5) this gives, independently of `ω_4`:
  every rational curve on `Ṽ` meets the exceptional curves at least 6 times; the conics meet them exactly 6
  times (two points over each of three triple points).

### 10.7 Genus 1 (M3-14; proved given the same computations; a constraint, not a classification)

Let `C ⊂ Ṽ` have geometric genus 1. Then `ω_4|_C = c·(dz)⁴` with `c ≠ 0`: if `c = 0`, the image `Γ` is a leaf;
over the rational leaves the genera are 0, 5, 49, 17, 5 (and 1 over the centre line, where `c ≠ 0`); over a
leaf of genus 1 the cover is ramified (each cell line `ℓ_i` meets the leaf with odd contact at the four points
given by the tangents from the base point `ℓ_i^∨` to the cubic), so the genus is ≥ 2. Hence **on every curve
of genus 1 of `Ṽ` the quartic differential `ω_4` has no zero**: its image is nowhere tangent to the web of
`ω_4` outside the cell lines, and for a rational image `Γ` the quartic differential `Q(Γ′)/D` on `P^1` has
divisor exactly −2·(the four branch points). The known examples are the 16 curves over the centre line. Also
(from `H_4`, `sd_sextics.py`): a curve of genus 1 that avoids the 256 nodes and is not over a cell line has its
image inside a member of an explicit 5-dimensional linear system of plane sextics (the six sextics are
linearly independent), so its image has degree ≤ 6 in the plane `(E : α : β)`. Neither statement was pushed to
a list; a second regular differential would do it, and none exists in degrees 2, 3, 5, 6 for the trivial
character or in degrees 2, 3 for any character (table of 10.3).

### 10.8 Status, searches, not done

- Every step of M3-12 is an exact symbolic computation of small size (`sd_theorem.py`, about 10 seconds) or an
  argument written above. Nothing was checked by a person or by a second computer algebra system beyond the
  sympy/PARI cross-check of `ω_4` and the restriction to the centre line. The points where an error would be
  most damaging: 10.1 (4) (regularity along the exceptional curves from `ν ≥ m`) and the completeness of the
  list of leaves (the dual-curve argument).
- Searched (30 November 2026): two web searches (rational curves / symmetric differentials on the surface of
  magic squares of squares; nine-line arrangement), and the public-access copy of Bruin–Thomas–Várilly-Alvarado
  re-read through a summarising reader for this point: as read, they give no explicit differential on `X_ms`,
  say that the explicit determination is out of reach of their computations, and do not list its curves.
  Auel–Singer was not re-opened (their Remark A.2 as reported in the repository). No source with `ω_3`, `ω_4`
  or the list of rational curves was found; the search was short, and MathPages, multimagie.com, Zenodo and
  GitHub were not searched for this follow-up.
- Not done: the computation on `P^1 × P^1` itself and the comparison of the two models; the characters other
  than the trivial one for `m ≥ 5`; regular differentials for `m ≥ 5` in other characters (a second one would
  give the genus-1 list); an interpretation of `ω_3`, `ω_4` (why they exist); the classification of the curves
  of genus 1; exact lifts for `m = 7, 8`; a check of the Riemann–Roch formula quoted from memory.

---

## 11. Second follow-up (30 November 2026): curves of genus 1

Appended; section 10 is not rewritten (corrections to it are in 11.7). Sub-agent `m3`, tier D, unreviewed.

**Kill-test verdict of this follow-up: triggered on its first two clauses, not on the third.** No tensor
regular on `Ṽ` other than `ω_4` and `ω_4²` exists for `m ≤ 8` in any of the 256 characters, hence no section
vanishing on a divisor either (M3-S). Item 3 does give something beyond the 16 known curves, but not a
list: a local structure theorem for every curve of genus 1 (M3-15) and, from it, the exclusion of all lines and
conics and cubics of the plane (M3-16, M3-17). **The curves of genus 1 on `Ṽ` are not classified; the 16 centre
curves remain the only ones known; any other one has an image of degree ≥ 4 in the plane `(E : α : β)`.**

### 11.1 Scan for a second regular tensor (M3-S; computed modulo a prime, so the zeros are proved)

Symmetry used: the dihedral group `D4` of the 3×3 grid of indices, generated by
`(i,j) ↦ (−i,j), (i,−j), (j,i)`; it preserves the nine lines (it is the quotient of order 8 of `Aut(V)`, of order
2048 according to Auel–Singer as reported; whether the arrangement has further projective symmetries was not
examined and is not needed). It has 51 orbits on the 256 characters (`sd_scan.py`). For each orbit and each `m`: `d0 = dim H_m^T`; the subspace
regular on `Ṽ` (at each triple point `ν = 4δ + 3m ≥ m`, with `δ` = order of the numerators − `Σ e_i` + half the
number of lines of `T` through the point); and inside it the tensors vanishing on the pull-back `H` of a general
line (sections of `S^mΩ(−H)`), on the 256 exceptional curves (`ν ≥ m + 2`), on the 128 conics.

| `m` | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|
| sum of `dim H_m^T` over the 256 characters (mod `p`) | 0 | 1 | 16 | 12 | 226 | 1076 | 3626 |
| of which regular on `Ṽ` | 0 | 0 | 1 (`ω_4`) | 0 | 0 | 0 | 1 (`ω_4²`) |
| vanishing on `H`, on the exceptional curves, or on the conics | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

(Kawasaki's count of 10.3 gives 384 at `m = 7` and 3312 at `m = 8`; 1076 and 3626 are consistent with it.)
Consequences:

- Item 1: **no second regular tensor for `m ≤ 8`** other than `ω_4²`, in any character. The ten two-line characters of `m = 4` are
  not regular (`ν = 0` or 2 at some node). Products such as `ω_3·η` lie in the scanned spaces, so no product
  of `ω_3` with a twisted tensor of degree ≤ 4 is regular.
- Item 2: a tensor regular on `Ṽ` and vanishing on an effective divisor is in particular regular, so for
  `m ≤ 8` the only candidates are `ω_4` and `ω_4²`; `ω_4` vanishes on none of `H`, the exceptional curves, the conics, the
  ramification curves (its `ds⁴`-coefficient along a cell line is not zero; as a tensor it vanishes only over
  four of the triple points, `sd_genus1.py` step 5). **No vanishing section for `m ≤ 8`.**
- By Bruin–Thomas–Várilly-Alvarado's bigness, sections of `S^mΩ(−H)` exist for large `m`; any one of them
  would make every curve of genus ≤ 1 a leaf of its web. The first such `m` is not known; it is ≥ 9.

### 11.2 Leaves of the web of `ω_4` carry no curve of genus 1 (item 3; proved given `sd_genus1.py` step 4)

A general leaf is the dual of a smooth cubic `E_C` of the pencil through the nine dual points `P_i`. The cell
line `ℓ_i` pulls back to `E_C` (through the Gauss map) as `2P_i + S_1 + … + S_4`, the `S_k` being the points
whose tangent passes through `P_i` (`2S + P_i ∼ 0`, four points, none a flex); for the centre line, `P_i` is a
flex of every member and the divisor is `3P_i + S_1 + S_2 + S_3`. A point of tangency determines its `P_i`, so
the 36 points of odd order are distinct (checked exactly for `C = 2, 3`; true for every smooth member by the
group law). So **the preimage in `V` of a general leaf is one irreducible curve of genus `1 + 2^6·36 = 2305`**
(`b = 36`, `r = 8`), for every smooth member of the pencil; nothing drops to genus 1. With the rational leaves
(genus 0, 5, 49, 17, 5, and 1 only over the centre line, where `ω_4 ≠ 0`): no curve of genus 1 is a leaf, as
claimed in M3-14. Every curve of genus 1 has `ω_4|_C = c·dz⁴`, `c ≠ 0`.

### 11.3 Local structure of a curve of genus 1 (M3-15; proved, given the closed form of `ω_4` and `sd_genus1.py`)

Let `C ⊂ Ṽ` be a curve of geometric genus 1 that is not one of the 16 centre curves, `C̃` its normalisation,
`Γ` its image in the plane (not a cell line: the components over the other cell lines have genus 17 and 5),
`Γ̃` the normalisation of `Γ`. Then:

1. *At a point of exactly one cell line `ℓ`*, the contact of `Γ̃` with `ℓ` is even, so `C̃ → Γ̃` is unramified
   there. *Proof.* If the contact `μ` is odd, `C̃` has a parameter `σ` with `f = σ^(2μ)·unit`, `w = σ^μ·unit`
   (`w² = f`), and `s − s₀` of order ≥ 2 in `σ`. The term `c_k (df)^k ds^(4−k)` of `ω_4` (with `c_0, c_1` regular
   and `c_2, c_3, c_4` having at most a simple pole in `f`) has order ≥ `4, 2μ+2, 2μ, 4μ−2, 6μ−4` in `σ` for
   `k = 0..4`: all positive. So `ω_4|_C` vanishes there, against `c ≠ 0`. (The orders of the `c_k` in `f` are
   `0, 0, −1, −1, −1` along `a = 1` and along `a + b = 1`, and `0, —, 0, −1, 0` along the centre line, where the
   same estimate holds; the other lines follow by `D4`. `sd_genus1.py` step 6.) ∎
2. *At a double point* (lines `f₁, f₂`; `V` is smooth there, `w_i² = f_i`), `ω_4 = 16·a₂·dw₁²dw₂²` + terms
   vanishing at the point, with `a₂ = −1/4` or `1/8` at the twelve points (never 0). A branch of `Γ̃` with
   contacts `(μ₁, μ₂)` is allowed only for `(1,1)` (then `C̃ → Γ̃` is ramified) and `(2,2)` (unramified, a
   singular branch of `Γ`); `(odd, even)` and `(3,1)` etc. force a zero of `ω_4|_C`.
3. *At a node* (over a triple point): `C̃` meets the exceptional curve transversally. *Proof.* In the chart
   `C²_ξ`, `ω_4` vanishes to order 4. If `C̃` meets the exceptional curve with multiplicity `μ`, its lift to
   `C²_ξ` is one branch of multiplicity `μ` with parameter `σ`, `σ² =` parameter of `C̃` (`μ` odd), or two
   branches of multiplicity `μ/2` (`μ` even); the restricted tensor has order ≥ `(8μ − 4)/2 − 2 = 4μ − 4` in
   the parameter of `C̃` in the first case and ≥ `4μ − 4 ≥ 4` in the second. So `μ = 1`. ∎ In the plane: the
   branch of `Γ̃` at the triple point has contacts `(1,1,1)` with the three lines and `C̃ → Γ̃` is ramified
   (like the conics and the centre curves), or contacts `(2,2,2)`, unramified; one contact is larger when the
   branch is tangent to one of the three lines.
4. Outside the cell lines `Γ̃ → P^2` is an immersion and `Γ` is nowhere tangent to a leaf of the web.
5. Hence the branch points of `C̃ → Γ̃` are exactly the `(1,1)` passages through double points and the
   ramified passages through triple points; there are 4 of them if `Γ` is rational and 0 if `Γ` has genus 1.
   Counting parities on each of the nine lines: if `Γ` is rational of odd degree, the four branch points are
   one triple and three double points, or three triple points and one double point, and every line carries an
   odd number of them.

*Test of the local orders on known curves* (`sd_genus1.py` step 7). Over the line `a = b` lie 32 curves of genus
5 (non-distinct locus). There `ω_4 = 3 dτ⁴/((1−τ²)²(1−4τ²))`; the cover of the line has degree 16 and five
branch points: `τ = ±1` (double points, passage `(1,1)`), `τ = ∞` (a triple point), `τ = ±1/2` (transversal
crossings of `a + b = ±1` at simple points). The rules above give order 0 at the points over `τ = ±1, ∞` and
order 2 at the 16 points over `τ = ±1/2`: 32 zeros in all, which is `4(2g − 2)` for `g = 5`, as it must be.

### 11.4 Lines, conics and cubics (M3-16, M3-17; proved given M3-15 and the exact enumerations)

> No line and no smooth conic of the plane `(E : α : β)`, other than the centre line, carries a curve of genus
> 1 of `Ṽ`. So a curve of genus 1 other than the 16 centre curves has an image of degree ≥ 3 in the plane.

*Lines* (`sd_genus1.py` step 3): by M3-15 all nine intersections with the cell lines are special points. The
only such lines, other than cell lines, are `α = 0` and `β = 0` (three triple points each; genus 0).
*Conics* (`sd_conics.py`): by M3-15 every cell line is tangent to the conic or meets it in two special points
(or is tangent at a special point); such a conic is tangent to five cell lines (28 conics), or passes through
five special points (3368 quintuples), or passes through exactly four and is tangent to at least three lines
(no member found; no common root, rational or not, of three tangency quadratics). 2691 distinct smooth conics
were examined; the genera of the components over them are 5 (the two conics of M3-12), 13, 17, 65, …, 577;
none ≤ 1. ∎

**M3-17 (plane cubics; proved given M3-15 and `sd_cubics.py`).**

> No irreducible cubic of the plane carries a curve of genus 1 of `Ṽ`. So a curve of genus 1 other than the 16
> centre curves has an image of degree ≥ 4 in the plane `(E : α : β)`.

*Proof.* Let `Γ` be an irreducible cubic under a curve of genus 1. By M3-15 every point of odd contact with a
cell line is a branch point of `C̃ → Γ̃`, and each line, cutting a divisor of degree 3, carries an odd number of
them. A smooth cubic would need no branch point: impossible. So `Γ` is rational with four branch points, lying
over special points through which a smooth branch of `Γ` passes. Two of them cannot lie over the same special
point (a node there): the images would be at most three points meeting all nine lines, i.e. the three triple
points of three parallel lines of the grid, which are collinear, with the node at one of them, so that their
line would meet `Γ` four times. Hence the images form a set `P` of four distinct special points meeting every
cell line, and on a cell line `ℓ`: `Γ·ℓ = x + 2y` if `P ∩ ℓ = {x}`; `Γ·ℓ = 2x + x′` or `x + 2x′` if
`P ∩ ℓ = {x, x′}`; no condition if `P ∩ ℓ` has three points. There are 60 such sets `P` (not on one cell line).
For 26 of them the conditions (quadrics on the 6-dimensional space of cubics through `P`) have no common zero
at all (Gröbner bases over `Q`); for the other 34, three points of `P` are collinear and every solution
contains their line (the ideal becomes the unit ideal when "does not contain the line" is added), so it is
reducible. ∎

The same method applies to quartics (15 coefficients, even parities, rational or of genus 1 with `b = 0`); it
was not carried out. No bound on the degree was obtained.

### 11.5 Ranks

No new curve of genus 1 was found, so there is no new rank to compute. The 16 centre curves: `y² = x³ − x`
over `Q(i)`, rank 0 over `Q(i)` (PARI `ellrank` on the curve and its twist, M3-10), eight points over `Q(i)`
each, none real.

### 11.6 What remains under Bombieri–Lang (update of M3-1)

Unconditionally: the curves of genus 0 on `Ṽ` are the 256 exceptional curves and the 128 conics (M3-12); the
set of curves of genus 1 is finite (Bruin–Thomas–Várilly-Alvarado), contains the 16 centre curves, and every
other member `C` satisfies: `ω_4|_C` has no zero; `C` is not over a leaf, a line, a conic or a cubic of the
plane; M3-15 holds.

Under Bombieri–Lang for `V`: the rational points of `V` outside the 128 conics are finite in number, except
for the points of the finitely many curves of genus 1 defined over `Q` with positive rank. So **what remains
is exactly: (a) to list the curves of genus 1 other than the 16 centre curves (possibly none), and for those
defined over `Q` to decide rank and points; (b) the finitely many points outside all curves, which no
conjecture of this family controls.** If (a) is empty (which is the hypothesis (H) for genus 1), Bombieri–Lang
gives: only finitely many 3×3 magic squares of nine distinct rational squares up to scaling.

### 11.7 Corrections and additions to section 10 (found by the author)

- 10.7 says each cell line meets a general leaf with odd contact "at the four points given by the tangents
  from the base point". For the centre line the base point is a flex: the contacts are 3 at one point and 1 at
  three others. The conclusion (the cover of a leaf of genus 1 is ramified) is unchanged; 11.2 has the exact
  count.
- 10.3, rows `m = 5, 6, 7`, "not scanned": now scanned (11.1): 12, 226, 1076 in all characters; and the
  sentence of 10.7 "none exists in degrees 2, 3, 5, 6 for the trivial character or in degrees 2, 3 for any
  character" becomes: no second regular tensor in degrees ≤ 8 for any character, apart from `ω_4²`.
- The name "edges" used in the scripts for the cells `E ± α`, `E ± β` is a misnomer (they are the corner cells
  of the square); the text of section 10 uses the right names.
- No other error was found in section 10 on re-reading; the two most exposed steps are still 10.1 (4) and the
  dual-curve argument of 10.5. One more consistency check was added: by 11.3 (3) a curve of genus 1 must cross
  the exceptional curves transversally, and the 16 centre curves do (their `ω_4` is `dz⁴`, regular and
  non-zero at the four points over the triple points of the centre line).

### 11.8 Not done

Plane quartics and higher degree with the structure of M3-15; base curves of genus 1 of degree ≥ 4; any bound
on the plane degree of a curve of genus 1; tensors with prescribed poles on some exceptional curves and zeros on others (they
would control the curves of genus 1 avoiding the corresponding nodes); `m ≥ 9`; the comparison with the
`P^1 × P^1` model; any review.
