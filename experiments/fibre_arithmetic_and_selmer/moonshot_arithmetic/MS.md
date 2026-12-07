Written with Claude (an AI model) for this project (agent ms).

> Integrator's note (I25, release 0.8.5, 4 December 2026; an AI model, not read by a person). This file is agent ms's `MS.md` (3–4 December 2026) as delivered, with the following changes, all marked `[I25…]` or `[= …]` in the text, made after the repository check that the release's brief asks for (nothing else was edited; no statement was strengthened; two wording brackets of the hostile review REV25-C, marked `[REV25-C …]`/`[I25/REV25-C …]`, were added later):
> - §8.2's "Theorem D" is renamed "the density bound (a special case of Loughran–Smeets 2016, Thm 1.2, given Δ = 1/2)" (heading and §8.3), and its novelty sentence is corrected: density zero is already argued in `docs/G1_FULL_SYSTEM.md`, Result 1b; what §8.2 adds is the rate, which is Loughran–Smeets's.
> - "L5" is Result 1b's law, the Lean theorem `IsMSS.edge_norm` (in the repository since release 0.3.2): said where the law is stated and on every line where L5 appears.
> - The multiplicities of the elliptic quotients and the two-map Demjanenko–Manin closures (§11) and Lemma F (§16.2, `LEMMA_F_NOTE.md`) extend Result 4 of `docs/G1_FULL_SYSTEM.md`: said at §11, §12.5 and §16.2.
> - The mirror lemma (Lemma P, §12.4) concerns the partner map of `MagicSquareOfSquares/CensusPartners.lean` and `G1Relations.lean`: said at §12.4 and §12.5.
> - Of the six rows "open" in the extended census (§10.4, §13–§17), this file closes three, (12201, 7360), (13348, 3795) and (12204, 9853) (the last conditional on a rank bound from one Magma command), as second routes for rows that already have tier-D closures; its mirror lemma gives (12703, 2767) only the partner closure already in the table [corrected after REV25-B] (`experiments/census_extended/extended_table/build_table.py`, `OTHER_CLOSURES`): said at §10.4, §14 and §17.2; nothing in the census table changes.
> Tier D throughout (one AI agent; not reviewed). The folder's `README.md` labels every item: already in the repository, extends, new, or withdrawn.

# MS: moonshots toward the full 3×3 magic square of squares problem

Agent `ms`, run 20, 3–4 December 2026. Tier D throughout (one AI agent, no review). No census count changes.
Status words: **proved** = written argument whose computational steps are exact scripts I ran (listed);
**computed** = exact output of a script here; **evidence** = numerical or modular; **as read** = from a paper through a
summarising page reader. "Not found in the sources searched" is the only novelty statement made.

Notation (as in `MOONSHOT_M3.md` §10): `P² = {(E : α : β)}`, the nine cell lines `ℓ_ij = E + iα + jβ`,
`i, j ∈ {−1, 0, 1}` (Lucas form); their dual points form the 3×3 grid, so the arrangement `A` has the 8 triple points
of the 8 grid lines (3 rows, 3 columns, 2 diagonals) and 12 double points. `V → P²` is the `(ℤ/2)⁸`-cover branched
on `A` (the surface of magic squares of squares, 256 nodes over the triple points), `Ṽ` its minimal resolution,
`V° = V ∖ nodes`. `Γ = π₁^orb(P², ½A)` (weight 2 on each line; triple points are orbifold points of order 16).

## 0. Bottom line

| idea | verdict | tier |
|---|---|---|
| 1. covers + Faltings | **no-go, closed for covers étale in codimension one**: `Γ` is finite of order 2¹⁵; every such cover of `V` sits under one smooth simply connected surface `Y_max` with `q = 0` | D (computed, two programs) |
| 2. κ-fibration | **no-go as a uniform obstruction**: κ is 4-valued on `V` with monodromy `S₄` over `ℚ(V)` and `ℂ(V)`; the fibration lives on a degree-4 cover | D (proved, exact) |
| 3. arrangement / uniformisation | **absent**: `V` is not a ball or bidisc quotient in any orbifold sense compatible with its nodes (finite orbifold π₁); no Hirzebruch–Kummer cover of `A` has `c₁² = 3c₂` | D |
| 4. construction search | **bounded search done, null**: 107104 points on rational κ-leaves, largest square class 4; no 7- or 8-square near miss; no enrichment over random points (as R2-1 predicts) | D (computed) |
| 5. other routes | Lawrence–Venkatesh, Darmon/Campana orbifold points, counting: no-go or no gain; live direction: Brauer–Manin/descent on the twists of the second-descent covers (§5) | D (reasons) |
| 7. the live direction, pursued | **dies**: the natural algebraic Brauer classes `(c, L_g/L_g′)` vanish on every local point (proved at ∞ and all odd `p`, sampled at 2); any such class is subsumed by the second descent; the Kummer-variety theorems prove existence, not emptiness, and need an abelian variety | D (§7) |

## 1. Covers and Faltings

**What it would give.** A finite cover `Y → V` with finitely many twists `Y^σ` covering `V(ℚ)` (Chevalley–Weil) and
a non-constant map from `Y` to a curve of genus ≥ 2 or to an abelian variety would give, by Faltings, non-density
of `V(ℚ)` unconditionally.

**What I did** (`item1/`). (a) A presentation of `π₁(P² ∖ A)` by the wiring-diagram form of the Zariski–van Kampen
theorem (all nine lines are real; `arr_pi1.py`), and `Γ = π₁(P² ∖ A)/⟨⟨x_ℓ²⟩⟩`. (b) Own Todd–Coxeter (`tc.py`), own
cellular homology of covers of the presentation complex with ranks modulo primes (`cover_h1.py`, `twisted.py`,
`even_sets.py`), and three Magma requests through the lease (`magma_gamma.m`, `ms_2.m`, `ms_3.m`; answers verbatim
in `magma_ms_*_answer.txt`).

Controls, all passed: abelianisations `ℤ⁸` (nine cell lines), `ℤ⁵` (A3), `ℤ³` (four general lines);
`Γ/⟨⟨node loops⟩⟩` has order 256 for the cell lines, so `π₁(V) = 1`, as Lefschetz for complete intersections says
(the node loop at a triple point is `(abc)²`, `a, b, c` the local meridians); order 32 for A3 (the Kummer K3 is
simply connected); A3 with weight 2 (Euclidean orbifold, a quotient of an abelian surface): pro-2 quotients grow
without bound, Todd–Coxeter overflows, and the twisted homology finds exactly one node-branched double cover with
`b₁ = 4` (the abelian surface). So the method sees a Kummer structure when there is one.

**Results (computed).**

- **R1-1.** `Γ` is a finite 2-group of order 2¹⁵ = 32768 (own Todd–Coxeter in 9 s; Magma `ToddCoxeter` 32768;
  Magma `pQuotient`: the 2-quotients stop growing at class 2, order 2¹⁵). `Γ/Γ' = (ℤ/2)⁸`, and
  `Γ' = π₁(V°) ≅ (ℤ/2)⁷` is central and elementary abelian. The nine generators are involutions; `x_ℓ` and `x_ℓ'`
  commute exactly when `ℓ ∩ ℓ'` is one of the 12 double points (Magma lists exactly those 12 pairs), and their
  commutator has order 2 when `ℓ ∩ ℓ'` is a triple point.
- **R1-2.** The quasi-étale double covers of `V` (étale outside the nodes) are the 127 non-zero classes of
  `H¹(V°; F₂) = F₂⁷`; their branch sets form exactly the even sets of nodes, and these are **the unions of the full
  32-node fibres over an even number of the 8 triple points** (weights 64²⁸, 128⁷⁰, 192²⁸, 256¹). The all-node
  cover is G1C's `Z` (`g1c/G1C.md`, G1-Z: smooth, `K² = 1152`, `c₂ = 768`, group `2^{1+8}` over `P²`).
- **R1-3.** The universal orbifold cover `Y_max → V` (Galois, group `(ℤ/2)⁷`, degree 128, branched at all 256
  nodes) is a **smooth, simply connected** minimal surface of general type with `K² = 73728`, `c₂ = 49152`,
  `χ = 10240`, `q = 0`. (Smooth: every node is branched, and the only connected local cover of an `A₁` point that
  is étale off the point is `ℂ² → ℂ²/±1`. Simply connected: `π₁(Y_max) = ker(Γ → Γ) = 1`.) Hence `π₁(Z) = (ℤ/2)⁶`,
  `q(Z) = 0`, and `Y_max → Z` is the universal cover.
- **R1-4.** Every finite cover of `V` that is étale in codimension one is `Y_max/H` for a subgroup `H ⊂ (ℤ/2)⁷`, so
  it is abelian over `V` and has `q = 0` (`q(Y_max/H) ≤ q(Y_max) = 0`; checked independently for the 127 double
  covers: `b₁^χ = 0` for every character, an upper bound modulo 1000003). **None of them maps non-trivially to a
  curve of genus ≥ 1 or to an abelian variety.** With `π₁(Ṽ) = 1` and `q(Ṽ) = 0` (Auel–Singer; Lefschetz; also
  Eyssidieux arXiv:1611.09178 Thm 2.4 as read), the Faltings route through covers étale in codimension one is
  closed, whether or not one allows infinitely many twists.
- **R1-5 (the explicit covers; proved by hand given R1-2).** For a grid line `g` with cells `a, b, c` in arithmetic
  progression (`z_a² + z_c² = 2z_b²`), let `L_g = z_a + z_c − 2z_b`, the pull-back by `φ_g = (z_a : z_b : z_c) :
  V ⇢ C_g` of the tangent at `(1:1:1)` of the conic `C_g`. Since that tangent cuts `2·pt` on `C_g` and `φ_g` is
  defined off the 32 nodes over `p_g`, `div L_g` is even off those nodes; so `√(L_g/L_g')` is étale off the nodes
  over `p_g, p_g'` and its code word is `∅` or `{p_g, p_g'}`. It is `{p_g, p_g'}` for every pair: restricted to the
  conics over `α = 0` (`1 − b = u²`, `1 + b = w²`, `u² + w² = 2v²`) the forms `L` of the columns −1, 0, +1 are
  constants times `u, v, w`, and those of rows and diagonals are tangent lines (constants times squares), so
  `L_{col}/L_{col'}` and `L_{diag}/L_{col}` are odd exactly at the nodes over the columns involved; the conics over
  `β = 0` do the same for rows; code words add. (Choose conic components on which the forms are not identically 0.)
  Hence `Z` is `w² = Π_g L_g / z₀₀⁸` and `X_exc` (§ below) is `w² = L_{d1}/L_{d2}`, both over `ℚ`.
  For three squares `a², b², c²` in progression with difference `D`, `P = (b², abc)` on `y² = x³ − D²x` is `2Q`
  and `x(Q) = (b + a)(b + c) = (a + c)(a + c + 2b)/2 ≡ −2(a + c)·L_g` modulo squares. So **the covers étale in
  codimension one are the second (4-)descent on the eight congruent-number curves of the grid lines**, which the
  census already uses: the "étale descent" of `V` ends at the second descent, and every further descent is
  branched along curves.

**`Z` over `ℚ`, and why even a cover of `Z` with `q > 0` would not help (coordinator's note).** G1C writes `Z` as
`w² = Π_g (z_{i_g} + √−1 z_{k_g}) / z₀₀⁸` (product over the 8 grid lines `g`, `i_g, k_g` the end cells), a model over
`ℚ(i)`. **`Z` has a model over `ℚ`: `w² = F_ℚ := Π_g L_g / z₀₀⁸`** (proved): for each `g`, both `z_{i_g} + √−1 z_{k_g}`
and `L_g` are pulled back by `φ_g : V ⇢ C_g` from tangent lines of the conic `C_g ≅ P¹`, each with divisor
2·(point), so their ratio is `c_g·φ_g^*(h_g)²` with `c_g` a constant; hence `F_{G1C} = (Π c_g)·F_ℚ·(square)` and the
two double covers agree geometrically. A rational point `P ∈ V(ℚ)` (with `F_ℚ(P) ≠ 0`) lifts to `Z^δ(ℚ)` only for
the quadratic twist `δ = F_ℚ(P)` mod squares, and **`δ` is unbounded already on the known points**: on the conics over
`α = 0`, `F_ℚ` restricts to `c·u·w·v⁻⁷·(square)` on `u² + w² = 2v²`, odd at six points (the six nodes on the conic),
so the twist classes of the rational points of one conic form infinitely many classes (Hilbert irreducibility, as
below). So `V(ℚ) ⊂ ⋃_δ π(Z^δ(ℚ))` over infinitely many `δ`, exactly as the rational points of a Kummer surface
`A/±1` lift to the quadratic twists `A^d`. If some étale cover of `Z` had `q > 0`, Faltings would control each
`Z^δ(ℚ)` separately, never uniformly in `δ`; the uniformity is the whole problem (Caporaso–Harris–Mazur-type
statements are conditional). In fact the question does not arise: `π₁(Z) = (ℤ/2)⁶`, every étale cover of `Z` is
`Y_max/H`, and `q(Y_max) = 0` (simply connected; also `Σ_χ b₁^χ = 0` computed).

**Why the Chevalley–Weil hypothesis fails, exactly.** (i) `Ṽ` has no étale covers. (ii) For a cover branched at
nodes or along curves, a rational point that reduces to the branch locus modulo `p` can need a twist ramified at
`p`. Rigorous version on the known points: **if the restriction of a finite cover `Y → V` to one of the 128
rational conics `C ≅ P¹_ℚ` has no component birational to `C`, then `C(ℚ) ⊂ V(ℚ)` needs infinitely many twists**
(each twist's points form a thin subset of `P¹(ℚ)`, and `P¹(ℚ)` is not a finite union of thin sets: Hilbert
irreducibility). The conics over `α = 0` (resp. `β = 0`) pass through two nodes over each column (resp. row)
triple point, so 126 of the 127 quasi-étale double covers are non-trivial over some conic. **The one exception is
the code word {two diagonal triple points}** (`E = 0, α = ±β`), which the conics miss; by `XEXC_GEOMETRY.md` §1 and
§5 (branched at 64 nodes; over each of the 128 conics of `V` it has two components, defined over `ℚ` on the conics
over `t = ±1, x = 0, ∞` and conjugate over `ℚ(√2)` on the other four fibres) this is `X_exc`, and the known points
need exactly the twists `δ ∈ {1, 2}`. Its twist is `δ` with `m² + n² = δk²`, so
the repository's pairing conjecture (every solution has `δ ∈ {1, 2}`) is precisely **Chevalley–Weil finiteness for
this one quasi-étale cover**. It has no local proof: for every prime `p ≡ 1 (mod 8)` there are `ℤ_p`-points of `V`
reducing to a node over `(0 : 1 : −1)` (written proof: `E = 25p²`, `α = 1 + 12p²`, `β = −1 + 12p²`; the diagonal
cells are `p²·(1, 25, 49)`, the other six are `±1 + O(p²)` or `±2 + O(p²)`, squares by Hensel when `−1` and `2`
are squares mod `p`).

**Verdict: no-go (tier D, computed).** Kill test that would have falsified it: a node-branched cover with `b₁ > 0`,
or an infinite `Γ`; both were tested, with a positive control (A3) that has them. Not found in the sources
searched: the finiteness and order of `Γ`, the code of even sets, `π₁(Z)`, `Y_max` (Eyssidieux treats the blown-up
orbifold, whose group is `(ℤ/2)⁸` here).

## 2. The κ-fibration

**What it would give.** If a rational point of `V` gave a rational value `t = κ` and a point of `E_t(ℚ)` with descent
conditions, a uniform obstruction might come from the elliptic surface rather than ratio by ratio.

**What I did** (`item2/galois_web.py`, `galois_checks.py`, exact sympy and PARI). With `p = db/da`, `u = ap − b`,
the four web directions at `(a, b)` are the roots of `Q = 2apu(p² − 1) + (u² − 1)(u² − 3p²)`, and
`κ = p(p² − u²)/(u² − 1)`.

**Results.**

- **R2-1 (proved).** `disc_p Q = −432·a²b²·(product of the eight non-centre cells)·G`,
  `G = (a² − b²)² + 2(a² + b²) − 3` (irreducible, square-free, coprime to the cells), and the resolvent cubic is
  irreducible over `ℚ(a, b)`. Hence the Galois group of the four leaves through a point is **`S₄` over `ℚ(a, b)`,
  `ℂ(a, b)`, `ℚ(V)` and `ℂ(V)`**: the cells are squares in `ℚ(V)` but `−3G` is not, so the group is not in `A₄`;
  the resolvent cubic stays irreducible in a 2-extension; geometrically, the web surface is irreducible (it is the
  rational elliptic surface below), so the group is transitive, contains a transposition (simple branching along
  `G = 0`) and is normal in `S₄`: it is `S₄`. Controls: `x⁴ − t` (D₄, resolvent splits) and `x⁴ + x + t` (S₄).
  Evidence: 276 of 278 non-degenerate random rational points have Galois group `S₄` over `ℚ`, 2 have `D₄`.
- **R2-2 (structure; proved from M3 §10–11).** κ is not a function on `V`. The fibration lives on
  `S_V = V ×_{P²} Y`, where `Y = Bl₉(P²)^∨` is the rational elliptic surface of the pencil `E_C` (fibres of type
  IV, IV, I₂, I₂ at `C = 0, ∞, ±1`; Mordell–Weil rank 8 − 6 = 2 over `ℂ(C)`, by Shioda–Tate) and `Y → P²` (a point
  of `E_C` ↦ the point of tangency of its tangent line) has degree 4. The fibre `F_C` of `S_V → P¹` is the
  `(ℤ/2)⁸`-cover of `E_C` branched at 36 points, genus 2305 (M3 §11.2), and
  `Jac F_C ~ E_C × ∏_{T even, ≠ ∅} Prym(D_T/E_C)`, `D_T` the double cover branched at the `4|T|` odd points of the
  lines of `T` (`dim Prym = 2|T|`; total 1 + 2·9·128 = 2305). The branch points of line `i` are the four points
  `S` with `2S = −P_i` (flex origin): a coset of `E_C[2]`, so the `D_T` are not isogeny covers.
- **R2-3 (arithmetic).** A rational point of `V` gives a rational point of `S_V` only if its κ-quartic has a rational
  root. On the degenerate squares (`α = 0`) the values are `κ = ∞` (twice; the leaf is the line `α = 0` itself) and
  `±2b³/(3√3(b² − 1))`, so they sit on a singular fibre. For a general point the four κ-values generate an `S₄`
  quartic field `K_P` depending on the point, and the descent lives on `E_κ(K_P)`.

**Verdict: no-go as a uniform obstruction** (tier D). Rational κ is an extra thin condition, not a consequence of
being on `V`; the fibration offers no ℚ-rational structure through a general point of `V`. What would have changed
this: a factorisation of the κ-quartic over `ℚ(V)` (tested: none).

## 3. The nine-line arrangement and uniformisation

- **Identification.** `A` is dual to the 3×3 grid `{−1, 0, 1}²`: 8 triple points, 12 double points, no point of
  higher multiplicity. Over `F₃` the grid is `AG(2, 3)` with 12 lines (the Hesse configuration, whose dual is the
  dual Hesse/Ceva(3) arrangement, 12 triple points); over `ℂ` the four "broken diagonals" are not collinear, so `A`
  is the dual Hesse incidence with 4 triple points each split into 3 double points. Its combinatorial
  automorphism group is `D₄` (the centre lies on 4 grid lines, corners on 3, edges on 2), realised by the
  symmetries of the grid. It is real (the dual Hesse arrangement is not).
- **Chern numbers.** Orbifold `(P², ½A)`: `c₁² = 9/4`, `e_orb = 3/2`, ratio 3/2 (`V`: 576/384; `Ṽ`: 576/768;
  `Z`: 1152/768; `Y_max`: 73728/49152, all ratio 3/2 on the orbifold or smooth étale-in-codim-1 level).
  Hirzebruch–Kummer covers of `A` with index `n` (computed, `item3/hirzebruch.py`, triple points blown up):
  `c₁²/c₂ = 0.75, 1.87, 2.10, 2.16, 2.18` for `n = 2…6`, at most about 2.19 for every `n`; at `n = 3` (Euclidean
  triple points) the logarithmic ratio is 27/13. Never 3.
- **No uniformisation (proved given R1-1).** A ball quotient or bidisc quotient orbifold has infinite orbifold
  fundamental group (its universal orbifold cover is the domain). The orbifold `V` (nodes as `ℤ/2` points), its
  quasi-étale covers, `Z`, `Y_max` and `(P², ½A)` all have finite orbifold `π₁` with compact universal cover `Y_max`;
  so **none of them is uniformised by the ball or the bidisc**, and `V` is not `(C₁ × C₂)/G` with `G` acting with
  isolated fixed points whose images are the nodes (then `C₁ × C₂` would be a quotient of `Y_max` by a group acting
  freely, with finite `π₁`). Also `Ṽ` is not isogenous to a product (`K² = 576 ≠ 8χ = 896`). Product-quotient
  surfaces with non-nodal singularities (strings through the conics, which are (−8)-curves on `Ṽ`) are not excluded.
- **Verdict: the structure is absent** (tier D). The arrangement's real content is the finite 2-group `Γ`
  (a Heisenberg-type central extension `(ℤ/2)⁷ → Γ → (ℤ/2)⁸` with commutator form "meet at a triple point") and
  the simply connected surface `Y_max`: rigid, with no curves, abelian varieties or symmetric domains behind it.

## 4. A construction attempt: search on the rational κ-leaves

**Design and why it differs from the census and LG10.** The census works ratio by ratio (edge ratio `m : n`), LG10
sieves local conditions on `τ±`-tuples. Here the search runs over points `x ∈ P²(ℚ)` lying on a leaf of the
`ω₄`-web with **rational κ of small height**, i.e. over the rational fibres of the elliptic fibration of §2:
for `κ = r/s` (`|r|, s ≤ 30`, 1108 values) and `T ∈ E_κ(ℚ)` found by PARI `hyperellratpoints` on the quartic model
`w² = (s p³ + r)(s p + r)` with naive height of `p` ≤ 30000, the leaf point `x = (u′(p), u′(p)p − u)` (chart `E = 1`),
the nine cells `1 + ia + jb` scaled to coprime integers, and the size `k` of the largest square class among them
(`k = 9` with distinct cells would be a magic square of nine distinct squares). Script `item4/kappa_search.py`;
output `kappa_run.out`, `kappa_hits.jsonl` (all points with `k ≥ 4`).

**Coverage and result (computed).** 107104 leaf points with non-zero cells (6664 more with a zero cell, at the base
points); `k = 1`: 106312, `k = 2`: 760, `k = 3`: 24, `k = 4`: 8 (one point up to `D₄`: `(a, b) = (11/15, −2/3)`,
`κ = −10`); **no point with seven or more squares**. Every point of `V(ℚ)` whose κ-quartic has a root of height
≤ 30 at a point `T` of naive height ≤ 30000 is in this set; none is a solution.

**Controls.** Null: 20000 random points of `P²(ℚ)` of height ≤ 300 give the same profile (`k ≤ 3` among distinct
cells; `random_control.py`), so the leaves are not enriched, as the `S₄` monodromy of §2 predicts. Planted: a
degenerate square (`a = 0, b = 24/25`) gives `k = 9` and is rejected as non-distinct; Bremner's square with seven
squares (`373² 289² 565² / 360721 425² 23² / 205² 527² 222121`, Lucas form `E = 425², α = −138600, β = 41496`) gives
`k = 7` (`planted7.py`). Side scan (`corner_scan.py`, `H = 50`): 535612 distinct points with the centre and the four
corner cells square by construction (product of two conics); largest class 6 (324 points), no seven squares at that
height.

**Verdict.** Null result, as expected: the κ-leaves carry no square structure. Not worth scaling up.

## 5. Other routes, and the one I would pursue

Each with the reason it fails or what it would need (no computation unless stated).

- **Lawrence–Venkatesh (period maps, big monodromy).** Needs a family over the base whose fibres at the points in
  question have good reduction outside a fixed `S`: their finiteness theorems are for `S`-integral points. Points of
  `V(ℚ)` are rational points of a projective surface; the natural families (ratio curves of genus 49, κ-fibres of
  genus 2305) have bad reduction wherever a point meets the degeneracy loci modulo `p`, unboundedly (the same twist
  phenomenon as in §1). No-go.
- **Darmon / Campana orbifold points.** `V(ℚ)` is exactly the set of points `x ∈ P²(ℤ)` (primitive) at which all nine
  cells are `c·□` with one `c ∈ {1, 2}` up to sign (an odd prime dividing `c` divides all nine cells, hence `E, α, β`).
  These are Darmon points of the general-type orbifold `(P², ½A)`; their non-density is Campana's orbifold Mordell
  conjecture in dimension 2, open and no weaker than Bombieri–Lang for `V`. No gain.
- **Counting (determinant method).** Heath-Brown/Salberger-type bounds give `#{P ∈ V(ℚ): H(P) ≤ B, P off curves of
  low degree} ≪ B^θ` for some `θ < 2`; never 0. Not done; no route to emptiness.
- **κ-web + `Z`.** On `Z` the nodes are smooth points, so the orbifold tensors of M3 §10 with `ν ≥ 0` (not `ν ≥ m`)
  at the nodes are regular on `Z` (e.g. the six of `H₄` for the trivial character): `Z` has many more symmetric
  differentials than `Ṽ`. Useful for curves (G2's lane), not for points.
- **The live direction: Brauer–Manin / descent on the twists of the second-descent covers.** Brauer–Manin on `V`
  itself is dead on arrival (`V(ℚ) ≠ ∅`, W-8c). But §1 shows `V(ℚ) = ⋃_σ π(Y_max^σ(ℚ))` over twists
  `σ ∈ H¹(ℚ, (ℤ/2)⁷)`, with `Y_max` explicit (the functions `L_g`); the known points use only finitely many `σ`
  (for `X_exc`: `δ ∈ {1, 2}`), and the pairing conjecture is the statement that `X_exc^(δ)(ℚ)` is empty for
  `δ ∉ {1, 2}`. These twists are different surfaces, which may have no rational points. M1 shows they are
  everywhere locally soluble for many `δ` (the 997 off-locus ratios with `S(m, n) ≠ ∅`, the first `(291, 224)`), so
  an obstruction must be global: Brauer–Manin or descent **on the twisted surfaces**, uniformly in `δ`, as in the
  work on Hasse principles for Kummer varieties (twists of `A/±1` by 2-coverings; Skorobogatov–Swinnerton-Dyer,
  Harpaz–Skorobogatov; from memory, not re-read). Why this is better than the other routes: it is the only
  mechanism here that can prove *emptiness* rather than finiteness, it acts on whole families of ratios at once,
  and `V` has exactly the Kummer-like structure (a finite quotient `Y_max → V` by `(ℤ/2)⁷` with isolated fixed
  points) that those methods use; what is missing is an abelian variety behind `Y_max` (there is none: `q = 0`),
  so the algebraic Brauer group of the twists must come from their large Picard lattice (256 exceptional curves,
  128 conics, 16 centre curves and their preimages) instead.
  *(Pursued in §7: it dies.)* **Concrete next step as first stated:** (1) compute the Galois module `N ⊂ Pic(Ṽ_ℚ̄)` spanned by the 400 known curves and
  `H¹(ℚ, N)` (candidate algebraic Brauer classes of `V` and of `X_exc`), with the `ℚ(ζ₈)` fields of definition of the
  nodes; (2) for the first everywhere-locally-soluble off-locus ratio `(291, 224)` of M1, take local points of the
  fibre at each bad prime and evaluate the resulting quaternion algebras on `X_exc^(δ)`, `δ` = squarefree part of
  `291² + 224²`; an obstruction there that does not use the ratio would be the first uniform one. Kill test: the
  algebraic Brauer group of `X_exc` modulo constants is zero, or the algebras are constant on the local fibre points.

## 6. What is not done

- No person and no second agent has read any of this. The presentation of `π₁(P² ∖ A)` is my own implementation of
  the real-arrangement Zariski–van Kampen recipe; its checks are the ones listed in §1 (all passed), not a proof of
  the implementation.
- R1-5 is a hand argument (restrictions to the conics), not a script; the identification `X_exc` = {two diagonal
  triple points} rests on `XEXC_GEOMETRY.md` §5 as read, and `δ_{X_exc}(P) ≡ L_{d1}(P)L_{d2}(P)` versus the
  repository's `m² + n²` was not compared on points.
- Product-quotient structures on `Ṽ` with non-nodal singularities are not excluded.
- The minimal models of the Hirzebruch–Kummer covers `X_n`, `n ≥ 4`, were not checked (ratios are for the model on
  `Bl₈P²`).
- §5's live direction: nothing computed.

## 7. The live direction, pursued (coordinator's request, 3 Dec 2026)

**(1) The lattice of the 400 known curves** (`item7/curves400.py`, `run_gram.py`, `hnf_flint.py`, `h1.py`,
`h1_second.py`). Explicit sign models: nodes = (triple point, signs of the six non-zero roots); α-conics `z_ij = ε_ij w_j`;
β-conics `z_ij = η_ij y_i`; centre curves `z_{−P} = τ·√−1·z_P` on the four pairs through the centre. Each `E_n` is the
conic `C_g` of its grid line (projectivised tangent cone); a conic meets it at `(ε_a : 1 : ε_c)`, a centre curve at a
point with `z_b = 0`, `z_a/z_c = ±i`; distinct curves through a node meet `E_n` at distinct points (asserted in the
code), so off-node intersections are the only others (α- with β-conics over `(1:0:0)`). Self-intersections −2, −8,
−12 (adjunction, `K = π*O(3)`). **Checks passed:** `L = π*O_{P²}(1)` written three ways (from the α-conics, the
β-conics, the centre curves, each plus exceptional curves) has `L² = 256` each time and the differences lie in the
radical; the Galois permutations preserve the Gram matrix. **Results (computed):** `rank N = 362` (radical of rank 38);
the action of `Gal(ℚ̄/ℚ)` factors through `G = Gal(ℚ(ζ₈)/ℚ)` (node fields: `ℚ(i)` middle row/column, `ℚ(√2)` outer
rows/columns, `ℚ(ζ₈)` diagonals; conics over `ℚ`; centre curves in 8 conjugate pairs over `ℚ(i)`);
**`H¹(G, N) = (ℤ/2)⁵`** (crossed homomorphisms, exact, PARI on a python-flint HNF basis); for the cyclic subgroups
`H¹ = 0, (ℤ/2)⁵, (ℤ/2)⁴` for `i ↦ −i`, `√2 ↦ −√2`, both, by two methods (directly on `N`, and as
`ker(H²(C₂, K) → H²(C₂, P))` from `0 → K → ℤ⁴⁰⁰ → N → 0`). Caveat: `N ⊊ Pic(Ṽ_ℚ̄)` (`ρ ≤ 544`), and
`H¹(N) → H¹(Pic)` is not known to be injective, so these are candidates, not Brauer classes.

**Explicit classes.** For a constant `c` and grid lines `g, g′` with `√c` in the fields of the nodes over `p_g, p_g′`,
`A = (c, L_g/L_g′)` is unramified on `Ṽ` (proved: by R1-5 the divisor of `L_g/L_g′` is odd only along the `E_n` over
`p_g, p_g′`, where the residue `c` is a square; purity). This gives `c = 2` for `g, g′` among the six lines outer
rows, outer columns, diagonals (a 5-dimensional span, matching `dim H¹(G, N) = 5` in count), `c = −1` among middle
row, middle column, diagonals, and `c = −2` for the two diagonals.

**(2) Evaluation (kill test "constant on the local points": triggered).** Every one of these algebras **vanishes at
every point of `V(ℚ_v)`**: at `v = ∞` (proved: for the four grid lines through the centre `L_g < 0` on real points,
since `|z_a| + |z_c| ≤ 2|z_b|` when `z_a² + z_c² = 2z_b²`; `c = 2 > 0` needs nothing); at `p = 3` (proved: a local law, on
`V(ℚ₃)` all nine cells are 3-adic units, since a cell divisible by 3 forces its grid lines to be divisible by 3, −1 and
2 being non-squares mod 3, and this propagates to all nine cells; so `v₃(L_g/L_g′)` is even); at every `p ≥ 5`
(proved: `v_p(L_g/L_g′)` is even unless the point reduces to a node over `p_g` or `p_g′`, which needs `√c ∈ F_p`, and
then `c` is a square in `ℚ_p`); at `p = 2` only sampled (4057 points of `V(ℚ₂)`, 4 root-sign choices each:
`item7/local_alg.py`; samplers also run at 3, 5, 17; sampler control: the ramified `(3, z₁₀/z₀₀)` at 2 and
`(2, z₁₀/z₀₀)` at 5 do take both values). So these classes obstruct nothing, on `V` or on any twist `X_exc^(δ)`,
`Z^δ`, `Y_max^σ` (their pull-backs are evaluated through `V`).

**Why the direction dies, in general.** (i) *Subsumption (proved):* for any quasi-étale cover `Y_F = {w² = F}` and
constant `c`, `(c, F)(P_v) = (c, δ_v)_v` with `δ_v` the local twist class; if some global `δ′` has local points on
`Y_F^{δ′}` at every place, `Σ_v (c, δ′)_v = 0`. So Brauer–Manin from such algebras never goes beyond descent by the
étale-in-codimension-one torsors, which is the second descent (R1-5), already used fibre by fibre. (ii) *The test
ratio is not open:* at `(291, 224)` only the single class `S(m, n)` passes; M1's four-class tuples `T4` are empty for
every off-locus ratio with `m ≤ 30000` (`MOONSHOT_M1.md`, table (b)), so there is nothing left to obstruct there; the
first ratios with an everywhere-locally-soluble four-class tuple are predicted only conditionally (M1-H, near
`m ≈ 3·10⁵`–`4·10⁶`) and none is known. (iii) *The Kummer theorems point the other way:* Harpaz–Skorobogatov
(Hasse principle for Kummer varieties, Algebra Number Theory 10 (2016) 813–841, abstract and introduction as read)
prove, for Kummer varieties of 2-coverings of an abelian variety with large Galois image on 2-torsion and assuming
finite Shafarevich–Tate groups, that the Hasse principle *holds* (existence of points, via the variation of 2-Selmer
groups of quadratic twists); Skorobogatov–Zarhin (arXiv:1612.05993, as read) note that the Brauer group does not
appear in that statement; Harpaz (arXiv:1703.04992, abstract) adds a second-descent step. They need an abelian
variety, which `V` lacks (`q(Y_max) = 0`), and their conclusion is existence, the opposite of what is needed.

**What is not excluded.** Transcendental classes; algebraic classes from curves outside `N` (Picard rank unknown);
classes on `X_exc` from its own extra curves; an obstruction at an off-locus ratio with non-empty `T4`, if one is
found. Verdict: **dead as a route to uniform emptiness** (tier D); the useful by-products are the lattice `N`
(rank 362) with `H¹(G, N) = (ℤ/2)⁵`. (The local law at 3 is surely classical, e.g. in the folklore that the
entries of a primitive magic square of squares are prime to 6; not searched.)

## 8. Round 2 (from 3 Dec 2026, ~17:00 UTC): a theorem about all ratios

**Choice.** A (density) first, because the round-1 structure says exactly where a uniform local statement can come
from: by Loughran–Smeets (fibrations with few rational points, GAFA 26 (2016); as read through search snippets and
from memory), the everywhere-locally-soluble fibres of a fibration `X → P¹` are sparse exactly when some fibre has
no multiplicity-one component fixed by Galois, and the ratio fibration `x = m/n` of `Ṽ` has such a fibre: over
`x² + 1 = 0` the fifth form `F4 = 2(x² + 1)(t² + 1)` makes the fibre non-reduced (a double component; not a multiple fibre) [REV25-C: wording], and its only multiplicity-one components
are the exceptional curves of the diagonal nodes, which are defined over `ℚ(ζ₈)` and not over the residue field
`ℚ(i)`. B is then the remaining case of the same picture (8.4).

### 8.1 The local law behind it (known; a self-contained proof)

**Law L5** [I25: this is Result 1b's law, `IsMSS.edge_norm`, of `docs/G1_FULL_SYSTEM.md`, Result 1b, in the repository since release 0.3.2]**.** If a 3×3 magic square of nine rational squares has edge ratio `m : n = (b + d) : (h + f)` (coprime,
`(b + d, h + f) ≠ (0, 0)`), then every prime `q ≡ 5 (mod 8)` divides `m² + n²` to an even power.
*Exact hypotheses used by the proof (round 4):* rationals `b, d, f, h, e, a` with `b² + h² = d² + f² = 2e²`, `e ≠ 0`
(the middle row and column are three-term progressions of squares with the same middle), `f² + h² = 2a²` (one
corner: twice a corner is the sum of the two edge cells not touching it), and `(b + d, h + f) ≠ (0, 0)`. It is **not**
a statement about sums of two squares in general.

*Prior art.* This is in the repository: `G1_FULL_SYSTEM.md`, "Three kinds of primes" (the odd squarefree part of
`m² + n²` is a product of primes `≡ 1 (mod 8)`; Lean: `IsMSS.norm_isSquare_or_prime_dvd_center`), where it is traced
to Rabern (Thm 1.4) and Woll (Cor 4.3). M1-C5 has the same necessity for five-class tuples.

*Proof (5 lines; my own, checked against the repository's parametrisation, `G1_FULL_SYSTEM.md` §1).* With
`u = (b + d)/m`, `v = (b − d)/n`, the corner and centre roots satisfy `4a² = F0 := m²v² + n²u²`,
`4i² = F8 := n²v² + m²u²`, `16e² = F4 := 2S(u² + v²)`, `S = m² + n²`. Scale `(u, v)` to a primitive pair in `ℤ_q²`. If
`v_q(S)` is odd, `F4` being a square forces `v_q(u² + v²)` odd, so `u ≡ ε′ιv (mod q)` with `ι² ≡ −1` and `q ∤ uv`; also
`m ≡ ειn`, `q ∤ n`. Then `F0 ≡ −2(nv)²` and `F8 ≡ 2(nv)² (mod q)` are units, and `F0` is a square only if `−2` is a
square mod `q`, which fails for `q ≡ 5 (mod 8)`. ∎ (`e ≠ 0` for a rational square: `u² + v² ≠ 0`.)

### 8.2 The density bound for the edge ratios (a special case of Loughran–Smeets 2016, Thm 1.2, given Δ = 1/2; derived here from L5 [= Result 1b's law, `IsMSS.edge_norm`] and a standard sieve bound) [I25: "Theorem D" in the delivered file]

> The number of coprime pairs `0 < n < m ≤ X` such that `m : n` is the edge ratio of a 3×3 magic square of nine
> rational squares is `O(X² / (log X)^{1/2})`. In particular the possible edge ratios have density zero.

*Proof.* By L5 [= Result 1b's law, `IsMSS.edge_norm`] the pair lies in `A(X) = {(m, n) : every q ≡ 5 (mod 8) has even exponent in m² + n²}`.
`#A(X) ≤ Σ_{N ≤ 2X²} r₂(N)·1_good(N)`, and `g(N) = r₂(N)·1_good(N)/4` is multiplicative with `g(p) = 2` for
`p ≡ 1 (mod 8)`, `g(p) = 0` for `p ≡ 3 (mod 4)` and for `p ≡ 5 (mod 8)`, `g(2) = 1`, and `g(p^k) ≤ k + 1`. By the
Halberstam–Richert/Shiu upper bound for non-negative multiplicative functions,
`Σ_{N ≤ x} g(N) ≪ (x / log x)·exp(Σ_{p ≤ x} g(p)/p) ≪ x (log x)^{−1}(log x)^{1/2}`, since primes `≡ 1 (mod 8)` have
density 1/4 (`Σ g(p)/p = ½ log log x + O(1)`). Take `x = 2X²`. ∎

*Numerics (computed, `item8/law_check.py`).* Proportion of coprime ratios `n < m ≤ X` in `A(X)`: 0.2343, 0.2227,
0.2125, 0.2034 at `X` = 375, 750, 1500, 3000; times `√log X`: 0.570, 0.573, 0.575, 0.576, stable, as the theorem's
shape predicts. All 21,598 rows of the extended census satisfy L5 [= Result 1b's law, `IsMSS.edge_norm`] (so L5 is already inside the census's congruences;
it adds no exclusion there). *Novelty:* the density statement was not found in the repository (M1-Z proves density
zero only for one fixed tuple and says the union over tuples is not covered) nor in one web search; it is an easy
corollary of a known law, so I claim nothing beyond "not found in the sources searched". [I25, 4 December 2026, after the repository check: density zero is already argued in the repository, `docs/G1_FULL_SYSTEM.md`, Result 1b ("the excluded ratios have density 1", not in Lean), from the same law; what this section adds is the rate `(log X)^{−1/2}`, and that rate is a special case of Loughran–Smeets 2016 (GAFA 26), Thm 1.2, given `Δ = 1/2` (§8.3; `history/docs/PRIOR_ART_2026-12.md`, Part A3). Label: extends Result 1b; the rate is in the literature.]

### 8.3 Why `δ = 1/2` is what local methods give (the Loughran–Smeets picture)

For `f : Ṽ′ → P¹_x` (the ratio map, made a morphism by blowing up its base points), `Δ(f) = Σ_D (1 − δ_D)`, `δ_D` the
proportion of the Galois group of the fibre over the closed point `D` fixing a multiplicity-one component. The
singular fibres lie over `x ∈ {0, ∞, ±1}`, `x² + 1 = 0`, and the roots of `Q1, Q2` (the discriminant of
`F0F8GLGUF4` in `t` has only the factors `2, m, n, m ± n, S, Q1, Q2`, M1-H(i)). Over `0, ∞, ±1` the fibres are 16 conics
over `ℚ` (`δ = 1`). Over a root of `Q1` or `Q2` two branch points of *different* forms meet (same-form collisions
happen only at `x ∈ {0, ∞, ±1, ±i}`, from the discriminants of the five quadratics in `t`), so the fibre stays reduced
and irreducible (`δ = 1`; written argument, not computed). [0.9.0 (PROMO), correction from `tier_c/delta_half/PROOF.md`
(D2b, D5; review r1): the fibre over a root of `Q1` or `Q2` is **reducible**: `F0F8FLFU(x0, t)` is `(2mnS)²` times a
square, so it has two geometric components, each defined over `κ(D)`, crossing transversally at 32 points; they occur
on every regular proper model, and the fibre is reduced on the minimal regular model; `δ_D = 1` still.] Over `x² + 1 = 0` the fibre is `2·C′` plus the 32
exceptional curves of the nodes at `(i, ±i)` with multiplicity one (an `A₁` point `w² = (x − i)(t − i)`:
`div(x − i) = 2L + E`); these nodes are the diagonal ones, defined over `ℚ(ζ₈)` and not over `ℚ(i)`, so `δ_D = 1/2`. [0.9.0 (PROMO), correction
from `tier_c/delta_half/PROOF.md` (review r1): the fibre over `x² + 1` also contains 16 exceptional curves of
multiplicity 2, over the four triple points `t ∈ {±1, 0, ∞}` (already recorded in REV25-C's Decision A and RC-37;
missing from this text); they occur on every regular proper model; on the minimal regular model the multiplicity-one
components are exactly the 32 exceptional curves over `(i, ±i)`, and `C′` has four geometric components. Neither
correction changes `Δ = 1/2`, which has a written proof at tier C since 0.9.0 (`tier_c/delta_half/`, confirmed by
0.9.0's hostile review REV09-T).]
Hence **`Δ(f) = 1/2`**, and Loughran–Smeets's theorem gives the same bound as the density bound of §8.2 [I25: "Theorem D" in the delivered file] for the everywhere locally
soluble ratios. Their conjecture (a matching lower bound; known in a weak form, Park–Sofos arXiv:2507.08173, as read
in a search snippet) would say that, **for the local solubility of the fibres of THIS fibration**, nothing does better than
`(log X)^{−1/2}` (correction, round 4: `Δ = ½` is computed for this family's local conditions; it is not a universal
barrier, and global conditions such as descent are not bounded by it); the
Frobenius at `q ≡ 5 (mod 8)` is the element that fixes no component, which is exactly L5 [= Result 1b's law, `IsMSS.edge_norm`] (a consistency check
between the two derivations). The stable constant 0.57 above is consistent with this.

So a theorem with `δ > 1/2` must use global information: the four-class or second descent. There M1-U1 (no finite set
of primes empties `T4`) and M1-H (under Hypothesis H, off-locus ratios with every tuple condition satisfied exist)
show that no provable uniform statement is in sight; the heuristic that `T4`-survivors have positive relative density
among the L5-survivors [L5 = Result 1b's law, `IsMSS.edge_norm`] (Selmer sets in families) is not tested here.

### 8.4 B: the pairing conjecture in this picture

The `X_exc` twist of a point is `δ = sqf(m² + n²)`, and by L5 [= Result 1b's law, `IsMSS.edge_norm`] its odd primes are all `≡ 1 (mod 8)`. So
**the pairing conjecture (`δ ∈ {1, 2}`; OPEN) says exactly: no prime `q ≡ 1 (mod 8)` divides `m² + n²` to an odd power**,
i.e. it concerns precisely the primes whose Frobenius is trivial on `ℚ(ζ₈)`, the field of the branch nodes of
`X_exc`. At those primes the multiplicity-one components over `x² + 1 = 0` are Frobenius-fixed, local points exist
(M1-H's family has its `S`-prime `≡ 1` modulo `8·∏_{p ≤ P} p`), and local methods are blind. A proof for an infinite
family of `δ` (e.g. all primes `q ≡ 1 (mod 8)` with a quartic-residue condition) would need a reciprocity law at
the next descent level; the repository found no residue-symbol feature that separates the cases (`COMPLETE.md` §7,
test 6), and I found none. Verdict for B: reformulated sharply, not advanced.

### 8.5 Verdict of round 2 (so far)

A: **a uniform theorem, proved (given a known law and a standard sieve bound): the edge ratios of magic squares
of squares have density zero, `O(X²/√log X)`, and `1/2` is exactly the Loughran–Smeets invariant of the ratio
fibration**, so local methods are capped there (conditional on the Loughran–Smeets conjecture). Modest, honest:
it is the uniform version of a known law, not a step to non-existence. B: the pairing conjecture is the statement
about the Frobenius-trivial primes `≡ 1 (mod 8)`; no family of `δ` decided.

## 9. Round 3: the pairing conjecture made precise, the census on the locus, and 4-descent

### 9.1 The reformulation (proved; every step)

Let a 3×3 magic square of nine rational squares have edge ratio `m : n` (coprime integers, from `(b + d) : (h + f)`;
the census uses `|b + d| : |h + f|` in either order; `S = m² + n²` does not see signs or the order). Then:
(i) no prime `p ≡ 3 (mod 4)` divides `S` (it would divide `m` and `n`); (ii) `v₂(S) = 1` if `m, n` are both odd and
`0` otherwise; (iii) L5 [= Result 1b's law, `IsMSS.edge_norm`] (§8.1): primes `≡ 5 (mod 8)` have even exponent. Hence
`S = 2^ε·c·k²` with `ε ∈ {0, 1}` and `c` a product of distinct primes `≡ 1 (mod 8)`, and the `X_exc` twist is
`δ = sqf(S) = 2^ε c` (M3-2). **So the pairing conjecture `δ ∈ {1, 2}` is exactly `c = 1`, i.e. `S` is a square or
twice a square**, and its negation is "some prime `≡ 1 (mod 8)` divides `S` to an odd power": the dichotomy (S a square, or twice a
square, or some prime `≡ 1 (mod 8)` divides `S` to an odd power and also divides `e`) is the Lean theorem
`IsMSS.norm_isSquare_or_prime_dvd_center` (`MagicSquareOfSquares/G1Centre.lean:225`). **Lean proves the dichotomy;
the pairing conjecture, that only the first two alternatives occur, is OPEN.** The partner map
`(m, n) ↦ (m + n, m − n)/gcd` sends `S` to `2S` or `S/2`, exchanging the two types; so "on the locus" means: `S` a
square (Pythagorean ratio) or twice a square (its partner).

### 9.2 The census on the locus (from the files)

- `m ≤ 1000` (`COMPLETE.md` §7 test 1): of the 425 listed ratios, 306 are on the locus, 119 off it (115 with no class,
  4 with one, emptied by the four-class descent). All 425 are closed (233 in Lean, 192 by computation; repository
  README).
- `1000 < m ≤ 11000`, and the degenerate types to 14000 (`CENSUS_EXTENDED.tsv`, counted here): 17,636 off-locus rows,
  **all closed by the class / four-class descent**; 3,962 on-locus rows (2,320 square, 1,642 twice), closed by
  second descent (3,385), rank 0 (293), Demjanenko–Manin (214), special (32), `L`-value (23), the repository route (9),
  and **6 open, all in `11000 < m ≤ 14000`**: (11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180)
  (square) and (12703, 2767) (twice). Conditions that remain on closed rows (tier D): 22 rank-0 inputs not confirmed
  by Magma; Demjanenko–Manin closures assume the generator's index has no prime factor above 2000.
- So the census's real work is on the locus, where degenerate rational points exist and no descent can empty the
  fibre: each Pythagorean ratio needs curve arithmetic (rank 0, second descent on quotients, Demjanenko–Manin).
  Off the locus, descent at the Legendre-symbol level has sufficed for every ratio tested. **Correction (round 4):
  this is not a parametric theorem but one method applied ratio by ratio in a finite range**: for each ratio, the
  class criterion of `COMPLETE.md` §7 (`class_selmer_linalg.py`, Legendre-symbol linear algebra over `F₂`) leaves no
  class, or the four-class descent (`tuple_descent.py`, good primes ≤ 150) leaves no tuple (all coprime ratios to
  `m ≤ 15000`, `COMPLETE.md` §7 tests 3–7; the 17,636 off-locus rows of `1000 < m ≤ 11000`, step "class" of
  `CENSUS_EXTENDED.tsv`, rerun by x9k at `24d6ef6`; M1: 340k random ratios to `10⁹`); programs, tier D. A parametric
  version is **not within reach**: M1-U1 (no finite set of primes empties `T4`) and M1-H (under Hypothesis H infinitely
  many off-locus ratios pass every local tuple test). **The full problem = the pairing conjecture (off-locus, density ½-thin) + the
  on-locus problem (a family of about `X` ratios up to `X`, each with known points).**

### 9.3 Is the off-locus descent a 4-descent / Rédei condition?

*What the two levels are.* The first descent `S(m, n)` (the fake 2-Selmer set of a two-cover of the genus-17 corner
curve, `COMPLETE.md` §7) and the four-class descent `T4` (a `(ℤ/2)⁴`-torsor) both impose **Legendre-symbol**
conditions: at the bad primes, Theorem C's table (laws E, F, G, O, at 5) and LG-C/M1-C5 (`(2/q)`, `(7/q)`, `(14/q)`,
`(d_L d_U / q)`); at good primes, residue tables. This is the analogue of 2-descent (Monsky matrices) for congruent
numbers. At a prime `q ≡ 1 (mod 8)` dividing `S` oddly, the fixed symbols `(−1/q)`, `(2/q)` are `+1`; `(7/q)` and the
mutual symbols of the bad primes still see `q`, unless, as in M1-H, every cofactor is `≡ 1` modulo `8·∏_{p≤P} p`.
That is exactly the congruent-number blindness at `p ≡ 1 (mod 8)`. The next level (a descent on the `T4`-torsors,
M1-Q, "open, obstacle named") would bring quartic residue / Rédei symbols, the analogue of 4-descent. So the answer
to the first question is: **`T4` is not a Rédei condition; it is the last Legendre level, and the Rédei level is the
next descent, which nobody has written down for this family.**

*Can its exclusion rate be predicted or proved?* What a theorem "4-descent excludes all but
`O(X²/(log X)^{½+η})`" or "a positive proportion of the L5-survivors [L5 = Result 1b's law, `IsMSS.edge_norm`]" would need, and where each piece stands:

1. **A closed form of the next level as Rédei / quartic symbols** in the primes of `m, n, m ± n, S, Q1, Q2`
   (a Theorem-C-type table for tuples, one level up). Not available; even at the `T4` level the repository found no
   residue-symbol feature separating surviving from emptied ratios (`COMPLETE.md` §7, test 6). A finite but real
   research step.
2. **An equidistribution theorem for those symbols over the ratios.** Smith (arXiv:1702.02325, abstract read)
   proves Delaunay-type distributions of `2^∞`-Selmer groups for quadratic twists `E^d` of **one fixed** curve with full
   rational 2-torsion and no rational cyclic subgroup of order 4, with `|d| < N`; his method needs `d` to run over all
   squarefree integers, whose prime factors vary independently. Here the "twist" is a Selmer *set* of a torsor over a
   2-parameter family of genus-17 curves, and the bad primes are those of six correlated binary forms; no known
   result gives the joint distribution of Legendre, let alone Rédei, symbols among the prime factors of
   `m, n, m ± n, m² + n², Q1, Q2` (even infinitely many `(m, n)` with all six prime is Hypothesis H, M1-H).
   **Out of reach with known tools.**
3. **What it would give if 1 and 2 were available.** In every Smith/Cohen–Lenstra-type model the probability that a
   given descent level is empty tends to a constant in `(0, 1)` as the number of relevant primes grows, so a fixed
   descent level should remove a positive proportion of the L5-survivors [L5 = Result 1b's law, `IsMSS.edge_norm`] (a constant factor), not an extra
   `(log X)^{−η}`. An exponent gain would need the emptiness probability to tend to 1, i.e. the number of independent
   conditions per level to outgrow the unknowns; the stable ~10% survival of `T4` at the bad primes alone
   (`COMPLETE.md` §7, test 6: 101/997, 836/8,739) points the other way. **Conditional (on 1, 2 and a Delaunay-type
   model): "a positive proportion of the L5-survivors [L5 = Result 1b's law, `IsMSS.edge_norm`] is excluded by each further descent level"; an exponent
   better than ½ is not expected from any fixed level.**

### 9.4 Verdict and map

Nothing provable beats the local exponent ½ with known tools. The map: (a) write the second descent on the `T4`
torsors in closed form (Rédei symbols); (b) prove equidistribution of those symbols over binary-form values (the hard
analytic step; the Gaussian-integer part `m + in` is the most promising piece, since spin/Rédei results exist for
primes in `ℤ[i]`, but the other five forms are correlated with it); (c) expect only a constant-factor gain. Since the
off-locus side is empirically emptied at the Legendre level already, the problem's real difficulty sits on the
locus (9.2), where descent cannot help and uniformity would need a Demjanenko–Manin-type theorem across the
Pythagorean family (round 16's M2-U is the existing conditional version).

## 10. Round 4: precision, the Gaussian form, the Pythagorean bridge, the partner map, the six open rows

Corrections asked for are applied in §8.1 (exact hypotheses of L5 [= Result 1b's law, `IsMSS.edge_norm`]), §8.3 (`Δ = ½` is for this family's local
conditions only), §8.4 and §9.1 (**Lean proves the dichotomy, `G1Centre.lean:225`; the pairing conjecture is OPEN**),
§9.2 (the off-locus closures are one method applied ratio by ratio in a finite range, not a parametric theorem).
Scripts: `item10/r4.py`, `item10/quot.py`; outputs `quot_open.out`, `quot_pyth.out`.

### 10.1 The Gaussian form (proved)

**Lemma G.** For coprime integers `m, n`: `m² + n²` is a square (resp. twice a square) iff `m + in = ε·γ²`
(resp. `ε(1 + i)γ²`) with `ε ∈ {±1, ±i}`, `γ ∈ ℤ[i]`. *Proof.* `m + in` is primitive, so in its factorisation into
Gaussian primes no inert prime occurs, `1 + i` occurs at most once, and for a split `p` only one of `π, π̄` occurs; its
norm `2^a ∏ p^{e_p}` is a square (twice a square) iff `a = 0` (`a = 1`) and every `e_p` is even. ∎ This needs no
magic-square hypothesis. **So the pairing conjecture (OPEN) is: the class of `m + in` in
`G = ℚ(i)^×/⟨units, 1 + i, squares⟩` is trivial.** Checked on all 21,598 extended-census rows: the class is trivial
exactly for the "square"/"twice" rows (0 mismatches).

*The identities in `G`* (from `G1_FULL_SYSTEM.md`: `2(b + hi) = (m + in)(u − vi)`, `2(d + fi) = (m + in)(u + vi)`,
`8e² = (m² + n²)(u² + v²)`). Write `z_r = d + fi`, `z_c = b + hi`; `N(z) = 2e²` makes `[z_r], [z_c]` rational classes
(`v_π = v_π̄` parity for every split `p`), equal to `[g_r], [g_c]` with `g_r = gcd(d, f)`, `g_c = gcd(b, h)` up to
squares. Then `[m + in] = [g_r] + [u + iv] = [g_c] + [u − iv]`, and applying conjugation,
`[S] = [m + in] + σ[m + in] = [g_r g_c]`: the primes of odd exponent in `S` are exactly those dividing `g_r g_c` to
odd power, which is the repository's "the prime divides `e` and one whole middle line". These identities are
consistent with any non-trivial `[m + in]` supported on primes `≡ 1 (mod 8)`: **no combination of them forces the
class to be trivial** (they re-encode the known structure; the second ratio `u : v` satisfies the same with the
roles of the two lines exchanged).

### 10.2 The partner map does NOT preserve magic squares over `ℚ` (computed) — **WITHDRAWN in §12.4: this was an error; the partner map is a `ℚ`-automorphism (the mirror symmetry)**

Under `x ↦ (x + 1)/(x − 1)`, `t ↦ (t + 1)/(t − 1)` (with the factor `(x − 1)²(t − 1)²`):
`F0 ↦ 2·F_L`, `F8 ↦ 2·F_U`, `F_L ↦ 16·F0`, `F_U ↦ 16·F8`, `F4 ↦ 8·F4`. A point of `V` (all five forms in one square
class) goes to a point where `F0, F8` are in one class and `F_L, F_U, F4` in twice that class: a point of the twist
`V^(2)` of `V` by `√2` on `L, U, F4`, not of `V` (over `ℚ(√2)` it is an automorphism). So **the two types impose
different conditions**: the twice-square ratios of `V` are the square-type ratios of the different surface `V^(2)`.
(A further `ℚ`-isomorphism `V^(2) ≅ V` was not looked for.)

### 10.3 The Pythagorean bridge (computed; PARI `ellrank` bounds, upper bounds by 2-descent, lower by points)

Square type: `m + in = ε(s + iw)²`, i.e. `(m, n) = (s² − w², 2sw)/g`; twice type: `ε(1 + i)(s + iw)²`. On the locus the
fibre's ten genus-1 quotients `E_ij: y² = F_i(t)F_j(t)` all have the points `t = ±1` (all forms are squares there:
`S`, `S`, `4(m − n)²`, `4(m + n)²`, `4S`), and `t = 0, ∞` on `E_08, E_LU, E_L4, E_U4, …`. Along `(s² − 1, 2s)`,
`s ∈ {2, 3, 4, 5, 7, 8, 11, 13, 17, 19}`:

| quotient | ranks seen | reading (evidence; Silverman specialisation, finitely many exceptions not excluded) |
|---|---|---|
| `E_08`, `E_LU` | 0 at most `s`; 1–2 at a few | generic rank 0 over `ℚ(s)` (agrees with `XEXC_GEOMETRY.md` §6.4 over `ℂ(x)`) |
| `E_0L, E_0U, E_8L, E_8U` | 3 (4, 5 at some `s`) | generic rank 3 |
| `E_04 = E_84`, `E_L4 = E_U4` (equal ranks: the symmetry `t ↦ 1/t`) | 1 at most `s`; **2 at `s` = 5, 8, 17 (`E_04`) and 7, 8, 17, 19 (`E_L4`)** | generic rank 1; even ranks occur, so the root number varies |

**For a uniform Demjanenko–Manin argument** (M2-U, round 16: if `E_a(ℚ) = ⟨G⟩ ⊕ E_a[2]` and `K < 48`, every
solution at the ratio is degenerate; its hypotheses are: rank exactly 1, torsion exactly `E_a[2]`, the generator `G`
saturated at every prime, and the constant `K` computed at the ratio; it uses two independent maps from the fibre
to `E_a`, so it can only handle rank ≤ 1): over the Pythagorean family the rank-1 surfaces `E_04`, `E_L4` give
a section `G(s)`, so the parts that could be uniform are the torsion (generic) and the section itself; what cannot
be uniform is "rank exactly 1": the root number varies, and even rank (≥ 2) occurs on a set that is expected to have
density ½ for each of the two independent quotients. **The weakest missing unconditional statement**: for every
on-locus ratio, some quotient `E` appearing in the fibre's Jacobian with multiplicity `μ_E` (number of independent
maps) has `rank E(ℚ) < μ_E`, together with saturation of the explicit sections. It is a statement about ranks in
families of elliptic curves and is out of reach unconditionally (it is false for any single quotient by parity).

### 10.4 The six open on-locus rows (structure only)

[I25, 4 December 2026, after the repository check: "open" here means open in the extended census table `experiments/census_extended/extended_table/CENSUS_EXTENDED.tsv` (`1000 < m ≤ 14000`, tier D, not counted). Each of these six rows already had a computed closure elsewhere in the repository (tier D), listed in `build_table.py`'s `OTHER_CLOSURES`: (12201, 7360), (13348, 3795) and (12703, 2767) (through its partner (7735, 4968)) by H7 (run 7), and (11165, 7548), (12204, 9853), (13899, 1180) by X9's case-split second descent at their twice-square partners (Magma). This file closes three of them, (12201, 7360) and (13348, 3795) on `E″` and (12204, 9853) on `E_τ1` (the last conditional on a rank bound from one Magma command): **second routes** for rows that already have tier-D closures; its mirror lemma gives (12703, 2767) only the partner closure already in the table, and (11165, 7548), (13899, 1180) are not closed here [corrected after REV25-B]. Nothing in the census table, or in any count, changes. Label: extends (second routes).]

| `(m, n)` | type | `m + in` | `S` | ranks of `E_04, E_L4` (lower, upper) | `E_08`, `E_LU` |
|---|---|---|---|---|---|
| (11165, 7548) | square | `ε(111 + 34i)²` | `13477²` | (3,3), (2,2) | (0,2), (1,3) |
| (12201, 7360) | square | `ε(115 + 32i)²` | `14249²` | (3,3), (3,3) | (0,2), (0,2) |
| (12204, 9853) | square | `ε(54 + 113i)²` | `(5·3137)²` | (2,2), (3,3) | (1,1), (1,3) |
| (13348, 3795) | square | `ε(71 + 94i)²` | `13877²` | (2,2), (2,4) | (1,1), (1,3) |
| (13899, 1180) | square | `ε(118 + 5i)²` | `(13·29·37)²` | (2,2), (2,2) | (1,1), (1,1) |
| (12703, 2767) | twice | `ε(1 + i)(27 + 92i)²` | `2·(29·317)²` | (3,3), (2,2) | (1,1), (0,2) |

All lie on `X_exc^(1)` (square type) or `X_exc^(2)` (twice type), with small Gaussian parameters (`|s|, |w| ≤ 118`).
**Common feature (computed):** in all six, both independent `F4`-quotients have rank ≥ 2 (so the rank-1
Demjanenko–Manin route is unavailable), and neither `E_08` nor `E_LU` has a certified rank 0 (the rank-0 route is
unavailable). In a random sample of 12 closed on-locus rows from the same block (`11000 < m ≤ 14000`), only 3 have
both `F4`-quotients of rank ≥ 2, and 8 of 12 have a certified rank-0 `E_08` or `E_LU` or a certified rank-1
`F4`-quotient; the other 4 ((13000,12921), (12255,3808), (13041,9680), (13063,9247)) have neither and were closed by the
second descent. So the feature is necessary-looking but **not a separator**: the open rows are ratios where parity
blocks the rank-0 and rank-1 routes and the second descent also failed; nothing else seen (size of `S`, its
factorisation, the Gaussian parameter) separates them. Their closure (second descent on rank ≥ 2 quotients, or
Chabauty with more maps) is the long-running session's.

### 10.5 Verdict of round 4

Precise statements: pairing conjecture (OPEN) = triviality of the Gaussian class of `m + in`; nothing in the
square's identities forces it. ~~The partner map changes the surface over `ℚ`~~ (withdrawn in §12.4: it is the mirror symmetry, a
`ℚ`-automorphism; the two types are the same problem). On the locus, uniformity fails for a parity reason: the natural rank-1 quotient surfaces have
varying root number, so about half of the ratios give each of them even rank ≥ 2; the six open rows are ratios where this happens for both and the rank-0 quotients also fail (as do 4 of 12
sampled closed rows, which the second descent closed). What a uniform theorem would need is a rank
statement across the family (out of reach), or more independent maps per quotient than its rank (a structural
question about the fibre's Jacobian that could be computed: the multiplicities `μ_E` of the ten quotients, not done).

## 11. Round 5: multiplicities of the elliptic quotients, and what Demjanenko–Manin can do

[I25, 4 December 2026, after the repository check: the multiplicities of the elliptic quotients in the Jacobian of the genus-49 curve and the Demjanenko–Manin closures with two maps are Result 4 of `docs/G1_FULL_SYSTEM.md` (its table of multiplicities is in the repository since release 0.3.2: `E0L` four times, `E04` and `D1` twice, and `E_a` twice since run 13; the census's 122 + 18 Demjanenko–Manin closures rest on it); this section and Lemma F (§16.2, `LEMMA_F_NOTE.md`) extend Result 4: the whole group `G` of order 128, the 39 atoms and 20 classes over the generic fibre, and their use on rows of the extended census. Label: extends Result 4.]

Scripts `item11/mult.py` (outputs `mult_all.out`), `item11/dm.py` (`dm.out`). The fibre `C = C(m : n)` (genus 49) is
the `(ℤ/2)⁵`-cover `y_j² = F_j(t)`, `j ∈ {0, 8, L, U, 4}`; magic squares with that edge ratio are points of `C(ℚ)`
(`F0 = 4a²`, …, `F4 = 16e²`).

**Decomposition (proved, standard).** `J(C) ~ ∏_T J(C_T)` over the 26 subsets `T` with `|T| ≥ 2`,
`C_T : y² = ∏_{j∈T} F_j(t)`, of genera 1 (10), 2 (10), 3 (5), 4 (1): `10 + 20 + 15 + 4 = 49`. The symmetries
`σ : t ↦ −t` (`F_L ↔ F_U`, exact: `F_L(−t) = F_U(t)`) and `τ : t ↦ 1/t` (`F0 ↔ F8` up to `t²`) are defined over `ℚ`
and permute the characters; so `E_0L ≅ E_0U ≅ E_8L ≅ E_8U`, `E_04 ≅ E_84`, `E_L4 ≅ E_U4` over `ℚ`.

**Lower bounds (proved).** The maps `C → C_T → E` for the characters `T` in one orbit are independent in
`Hom_ℚ(J(C), E)`: the pull-backs of the invariant differential lie in distinct eigenspaces of the deck group on
`H⁰(C, Ω¹)`. Hence `μ(E_0L) ≥ 4`, `μ(E_04) ≥ 2`, `μ(E_L4) ≥ 2`, `μ(E_08) ≥ 1`, `μ(E_LU) ≥ 1`. **No `ℚ`-isogeny between
the five classes** occurs at any of the 28 ratios tested (PARI `ellisomat`, minimal models), so isogenies add nothing.

**Upper bounds (computed; rigorous as upper bounds).** At a good prime `p` the Frobenius polynomial of `J(C)` is the
product of those of the 26 pieces (`hyperellcharpoly`); the number of times `E`'s factor `X² − a_pX + p` divides it
bounds `μ(E)`. With 12 good primes per ratio the bound equals the lower bound at many rows (e.g. all five classes at
(12201, 7360), (11220, 9499), (63, 16)), so there `μ` is determined exactly: **`μ(E_0L) = 4`, `μ(E_04) = μ(E_L4) = 2`,
`μ(E_08) = μ(E_LU) = 1`**. At other rows the upper bound is larger (up to 3–6), so extra copies may come from the
genus-2, 3, 4 pieces at those ratios; not resolved (it would need explicit quotient maps from those pieces).

**Demjanenko–Manin** (`k` independent maps `C → E` with `k > rank E(ℚ)` give finiteness with an effective height
bound) applies on `E` when `rank E(ℚ) < μ(E)`: on `E_0L` for rank ≤ 3, on `E_04`, `E_L4` for rank ≤ 1, on `E_08`, `E_LU`
only for rank 0 (then it is the rank-0 argument). With the rank bounds of §10 (upper bounds by 2-descent) and the
proved `μ` lower bounds:

| rows | DM applies on some quotient (certified) | not decided (rank lower < μ ≤ rank upper) | refuted with these `μ` |
|---|---|---|---|
| six open on-locus rows | **2**: (13348, 3795), (12703, 2767), both on `E_0L` (rank 3 < 4) | 2: (11165, 7548), (12201, 7360) (`E_0L` rank 3 or 5; `E_08` 0 or 2) | **2**: (12204, 9853), (13899, 1180) |
| 12 closed on-locus rows, same block | 10 | 1 ((12255, 3808)) | 1 ((13063, 9247)) |
| 10 Pythagorean `(s² − 1, 2s)`, `s ≤ 19` | 10 | 0 | 0 |

**The statement "at every on-locus ratio some quotient has rank ≤ μ − 1"** is **refuted by the sample with the proved
multiplicities**: at (12204, 9853) the certified ranks are `E_0L` ≥ 4, `E_04` = 2, `E_L4` = 3, `E_08` = 1, `E_LU` ≥ 1;
at (13899, 1180) `E_0L` = 4, `E_04` = 2, `E_L4` = 2, `E_08` = 1, `E_LU` = 1; at (13063, 9247) `E_0L` = 4, `E_04` = `E_L4` = 2,
`E_08` = `E_LU` = 1 (ranks of an isomorphism class: largest lower bound and smallest upper bound over its members). It survives only if the true multiplicities at those rows exceed the orbit
counts (their Frobenius upper bounds allow `μ(E_08) ≤ 3`, `μ(E_LU) ≤ 4`, `μ(E_04) ≤ 4` there): deciding that needs
the explicit elliptic quotients of the genus-2/3/4 pieces at those ratios, which is the concrete next computation.
Note that DM-applicable means finiteness with an effective bound, not a closure: the bound for `E_0L` of rank 3 with
four maps is far larger than M2-U's `K < 48` situation, and nobody has run such a computation.

**Verdict.** Multiplicities are small and mostly exactly the symmetry counts (4, 2, 2, 1, 1). With them,
Demjanenko–Manin is available for most on-locus ratios (22 of 28 sampled rows, all Pythagorean `s ≤ 19`) and for two
of the six open rows (via `E_0L`, rank 3 < 4), but not for all: two open rows and one closed row have every quotient
at rank ≥ its proved multiplicity. So a uniform DM theorem across the locus is refuted in its simplest form; it
could survive only through extra multiplicities from the higher-genus pieces at exactly such ratios.

## 12. Round 6: margins, Chabauty attempt, the family lemma, and the partner map corrected

### 12.1 Margin table (same method for all 18 rows)

`μ` = proved multiplicity (§11, §12.3); ranks `[lower, upper]` by PARI `ellrank` (lower: points found; upper:
2-descent), taken over the `ℚ`-isomorphic members of each class (largest lower, smallest upper); `Δ = μ − rank`;
verdict "DM on X" = certified `rank < μ` on X (Demjanenko–Manin applies: finiteness with an effective bound, not a
closure); "fails" = every class has certified rank ≥ μ.

| row | type | E_0L (μ=4) | E_04 (μ=2) | E_L4 (μ=2) | E_08 (μ=1) | E_LU (μ=1) | verdict |
|---|---|---|---|---|---|---|---|
| (11165,7548) | open | [3,5] Δ∈[-1,1] | [3,3] Δ∈[-1,-1] | [2,2] Δ∈[0,0] | [0,2] Δ∈[-1,1] | [1,3] Δ∈[-2,0] | undecided |
| (12201,7360) | open | [3,5] Δ∈[-1,1] | [3,3] Δ∈[-1,-1] | [3,3] Δ∈[-1,-1] | [0,2] Δ∈[-1,1] | [0,2] Δ∈[-1,1] | undecided |
| (12204,9853) | open | [4,6] Δ∈[-2,0] | [2,2] Δ∈[0,0] | [3,3] Δ∈[-1,-1] | [1,1] Δ∈[0,0] | [1,3] Δ∈[-2,0] | **fails** |
| (13348,3795) | open | [3,3] Δ∈[1,1] | [2,2] Δ∈[0,0] | [2,4] Δ∈[-2,0] | [1,1] Δ∈[0,0] | [1,3] Δ∈[-2,0] | DM on ['0L'] |
| (13899,1180) | open | [4,4] Δ∈[0,0] | [2,2] Δ∈[0,0] | [2,2] Δ∈[0,0] | [1,1] Δ∈[0,0] | [1,1] Δ∈[0,0] | **fails** |
| (12703,2767) | open | [3,3] Δ∈[1,1] | [3,3] Δ∈[-1,-1] | [2,2] Δ∈[0,0] | [1,1] Δ∈[0,0] | [0,2] Δ∈[-1,1] | DM on ['0L'] |
| (11792,3255) | closed | [3,3] Δ∈[1,1] | [1,1] Δ∈[1,1] | [2,2] Δ∈[0,0] | [0,0] Δ∈[1,1] | [0,0] Δ∈[1,1] | DM on ['08', 'LU', '04', '0L'] |
| (13000,12921) | closed | [3,3] Δ∈[1,1] | [2,2] Δ∈[0,0] | [2,2] Δ∈[0,0] | [0,2] Δ∈[-1,1] | [1,1] Δ∈[0,0] | DM on ['0L'] |
| (12833,7177) | closed | [3,5] Δ∈[-1,1] | [2,2] Δ∈[0,0] | [2,2] Δ∈[0,0] | [0,0] Δ∈[1,1] | [1,1] Δ∈[0,0] | DM on ['08'] |
| (11423,713) | closed | [4,4] Δ∈[0,0] | [1,1] Δ∈[1,1] | [2,2] Δ∈[0,0] | [0,0] Δ∈[1,1] | [1,1] Δ∈[0,0] | DM on ['08', '04'] |
| (12255,3808) | closed | [4,4] Δ∈[0,0] | [1,3] Δ∈[-1,1] | [2,2] Δ∈[0,0] | [0,2] Δ∈[-1,1] | [0,2] Δ∈[-1,1] | undecided |
| (13041,9680) | closed | [3,3] Δ∈[1,1] | [1,3] Δ∈[-1,1] | [3,3] Δ∈[-1,-1] | [1,1] Δ∈[0,0] | [1,3] Δ∈[-2,0] | DM on ['0L'] |
| (12600,6031) | closed | [4,4] Δ∈[0,0] | [2,2] Δ∈[0,0] | [1,1] Δ∈[1,1] | [1,1] Δ∈[0,0] | [1,1] Δ∈[0,0] | DM on ['L4'] |
| (13111,2369) | closed | [3,3] Δ∈[1,1] | [2,2] Δ∈[0,0] | [1,1] Δ∈[1,1] | [1,1] Δ∈[0,0] | [1,1] Δ∈[0,0] | DM on ['L4', '0L'] |
| (12959,2287) | closed | [3,3] Δ∈[1,1] | [1,1] Δ∈[1,1] | [1,3] Δ∈[-1,1] | [1,1] Δ∈[0,0] | [1,1] Δ∈[0,0] | DM on ['04', '0L'] |
| (11220,9499) | closed | [3,5] Δ∈[-1,1] | [1,3] Δ∈[-1,1] | [2,2] Δ∈[0,0] | [0,0] Δ∈[1,1] | [0,2] Δ∈[-1,1] | DM on ['08'] |
| (13063,9247) | closed | [4,4] Δ∈[0,0] | [2,2] Δ∈[0,0] | [2,2] Δ∈[0,0] | [1,1] Δ∈[0,0] | [1,1] Δ∈[0,0] | **fails** |
| (11039,5400) | closed | [4,4] Δ∈[0,0] | [1,1] Δ∈[1,1] | [2,2] Δ∈[0,0] | [1,3] Δ∈[-2,0] | [1,1] Δ∈[0,0] | DM on ['04'] |

### 12.2 Chabauty on the genus-2 pieces (attempted; a sharp obstruction, not a closure)

Of the 20 genus-2 pieces `y² = F_iF_jF_k`, those fixed by `σ : t ↦ −t` or `τ : t ↦ 1/t` split over `ℚ` into two
elliptic curves; the only possibly simple class is the orbit of `{0, L, 4}` (four `ℚ`-isomorphic pieces, so
multiplicity 4 in `J(C)`). Magma (lease; transcripts `item12/ms_4_answer.txt`, `ms_5_answer.txt`, `ms_6_answer.txt`):
`RankBound` on `y² = 2(t² + 1)F0F_L` at (12204, 9853) and (13899, 1180) exceeds the calculator's ~300 MB; on the
reduced minimal model at (12204, 9853), **`#Sel²(J) = 2⁹`** (4.8 s). `J[2](ℚ) ⊇ (ℤ/2)²` (three rational quadratic
factors, all split over `ℚ(i)`), so **rank `J` ≤ 7** from 2-descent: Chabauty needs ≤ 1, and the generalised
Demjanenko–Manin criterion with the four maps (`n > rank A / rank End A`) needs rank ≤ 3 if `End A = ℤ` (not
checked). *Obstruction:* closing (12204, 9853) this way needs at least four dimensions of `Sel²` to be Sha, which
2-descent cannot show. The split pieces give eight new elliptic factors per row (`y² = g(x)`, `y² = xg(x)` with
`f(t) = g(t²)`; `item12/split.py`): at (12204, 9853), (13899, 1180), (13063, 9247) several have rank `[0, 2]` or
`[0, 4]`, so a rank-0 certificate on any one of them (2-power isogeny descent or 4-descent; models in `item12/ms_6.m`)
would close the row by the rank-0 route. The calculator timed out on that request (HTTP 504). **Concrete next step:**
a 2-power-isogeny descent or a 4-descent on those curves (Magma's `TwoPowerIsogenyDescentRankBound` / `FourDescent`, which timed out on the calculator) [I25: reworded at integration].

### 12.3 Family lemma (proved)

**Lemma F.** For every coprime `(m, n)` with `mn(m⁴ − n⁴)W(m, n) ≠ 0` (in particular every on-locus ratio), the fibre
`C(m : n)` admits over `ℚ` four independent maps to `E_0L`, two to `E_04`, two to `E_L4`, one each to `E_08` and
`E_LU`; the same holds over the function field `ℚ(x)` and over the Pythagorean family `ℚ(s)`. *Proof.* `σ` and `τ`
are defined over `ℚ(m, n)` (`F_L(−t) = F_U(t)`, `t²F_0(1/t) = F_8(t)`, `t²F_L(1/t) = F_L(t)`, `t²F_4(1/t) = F_4(t)`),
so they give `ℚ`-isomorphisms between the pieces of one orbit; the composite maps `C → C_T → E` pull the invariant
differential back into the `χ_T`-eigenspaces of the deck group `(ℤ/2)⁵` on `H⁰(C, Ω¹)`, distinct for distinct `T`,
so no non-trivial integer combination is constant. The hypothesis makes the ten branch points distinct, so `C` is a
smooth curve of genus 49. ∎ *More copies* occur exactly when a higher-genus piece `J(C_T)`, `|T| ≥ 3`, has a
`ℚ`-isogeny factor isomorphic to one of the five classes (there are no `ℚ`-isogenies between the five classes
themselves at the 28 ratios tested). The Frobenius upper bounds show such possible extra copies at about half the
sampled rows; whether they are real (and on which ratios) is **not decided** (it needs the explicit quotients of the
higher-genus pieces).

### 12.4 The partner map is the mirror symmetry (proved); the √2-twist route does not exist

[I25, 4 December 2026, after the repository check: the partner map `(m, n) ↦ (m + n, m − n)` is in the repository: its identities in `MagicSquareOfSquares/G1Relations.lean` (`partner_forms`, `partner_forms_half`) and the implications between solutions of the five-form system in `MagicSquareOfSquares/CensusPartners.lean` (`fullSquares_partner`, `fullSquares_partner_half`; tier A), used by the census for partner pairs. Lemma P below identifies it with the left–right mirror of the square. Label: already in the repository (the map); the reading as the mirror is a re-derivation.]

**Lemma P.** Under `x ↦ (x + 1)/(x − 1)`, `t ↦ (t + 1)/(t − 1)` the five forms go to `1·F_L, 1·F_U, 16·F_0, 16·F_8,
4·F_4` (times `(x − 1)²(t − 1)²`): all constants are squares, so the partner map is a `ℚ`-automorphism of `V`. On the
nine entries (formulas of `G1_FULL_SYSTEM.md`), `(m, n, u, v) ↦ (m + n, m − n, u + v, u − v)` multiplies every entry
by 4 and acts as `b ↦ b, h ↦ h, e ↦ e, d ↔ f, a ↔ c, i ↔ g`: **the left–right mirror of the square** (exact sympy,
`item12/partner_entries.py`; the formulas' magic sums checked). Example: the twice-type degenerate point
`(x, t) = (7, 0)` (forms 49, 1, 100, 100, 100) goes to `(4/3, −1)` (forms 25/9, 25/9, 196/9, 4/9, 100/9), a
square-type point of `V`. **§10.2 was wrong** (I read the factor `2` inside `F_L = 2(x²t² + x² + t² + 1 − 4xt)` as a
twist): there is no √2-twist, the two types carry the same squares, and the twice-type problem is the square-type
problem for the mirrored square. *Consequence (proved given the census):* a magic square of nine distinct squares
with edge ratio (12703, 2767) would give, mirrored, one with edge ratio `(12703 + 2767, 12703 − 2767)/2` =
**(7735, 4968), a row of the extended census closed by its step "special" (tier D)**; so the twice-type open row is
closed modulo that closure, and **five open rows remain, all of square type**. (Every twice-type ratio is equivalent
to a square-type one in the same way; the census closes both, which is consistent but redundant.)

### 12.5 Verdict of round 6

Lemma F (multiplicities over the whole family; extends Result 4 of `docs/G1_FULL_SYSTEM.md` [I25]) and Lemma P (partner = mirror, a `ℚ`-automorphism; the partner map is that of `MagicSquareOfSquares/CensusPartners.lean` and `G1Relations.lean` [I25]) are proved; the
√2-twist route is dead because the twist is trivial; one open row ((12703, 2767)) reduces to a closed census row.
Chabauty on the genus-2 pieces is blocked at (12204, 9853) by `#Sel² = 2⁹` (rank ≤ 7); the rank-0 route on the split
pieces' elliptic factors is undecided (ranks 0 or 2) and needs 2-isogeny or 4-descent beyond the calculator.

## 13. Round 7: rank-0 certificates on the split factors, and new Demjanenko–Manin configurations

Scripts `item12/split2.py`, `item12/slots.py` (output `slots.out`). "Slots" are the genus-1 pieces of `J(C)`: the ten
`E_ij` and the genus-1 quotients `y² = g(x)`, `y² = x·g(x)` (`f(t) = g(t²)`) of the `σ`-invariant pieces
`{0,8,4}, {L,U,0}, {L,U,8}, {L,U,4}, {0,8,L,U}, {L,U,0,4}, {L,U,8,4}`. Distinct slots are distinct isotypic pieces
for the group generated by the deck group and `σ`, so maps through distinct slots are independent (Lemma F's
argument); a `ℚ`-isogeny class containing `k` slots has `μ ≥ k`. Ranks: PARI `ellrank`, effort 4, over every member
of the class (largest lower bound, smallest upper bound); upper bounds are 2-descent bounds.

**Rank-0 route: no certificate.** With effort 4, most factors that had bounds "0 or 2" at effort 1 now have certified
rank 2 (points found). No slot class at any of the five open square-type rows has certified rank 0. The remaining
candidates (lower 0, upper ≥ 2) are: (12204, 9853) the class `{LU4E1, LU4E2}` (rank 0 to 4); (12201, 7360) `E_08` and
`E_LU` (0 to 2); (11165, 7548) `E_08` (0 to 2). *Obstruction, stated sharply:* for each, the 2-Selmer group has
rank 2 or 4 beyond the torsion; a rank-0 certificate needs those classes to be Sha, i.e. a Cassels–Tate computation
(Fisher's `Θ₄`). The repository's `rank_fisher_theta4_gen.py` is curve-specific (a `rank_fisher_curves.json` entry
with level-3 lifts and cone-conic hints per curve), so applying it to these new curves is new work; not done. The
Lean route `QuadCert` (full 2-descent over `ℚ × ℚ(√D)`) can certify only what 2-descent certifies, so it cannot close
these candidates either (their 2-descent bounds are ≥ 2).

**New Demjanenko–Manin configurations (proved given PARI's rank bounds and isogeny classes).**

| open row | class | slots (`μ ≥`) | certified rank | DM |
|---|---|---|---|---|
| (12201, 7360) | `y² = g(x)` and `y² = x·g(x)` from `{L, U, 4}` (`ℚ`-isogenous) | 2 | **1** | **applies** (rank 1 < 2) |
| (13348, 3795) | `E_0L ≅ E_0U ≅ E_8L ≅ E_8U` | 4 | 3 | applies (§11) |
| (13899, 1180) | none: every class has certified rank ≥ its number of slots | — | — | **fails** |
| (12204, 9853), (11165, 7548) | undecided (rank intervals straddle the slot count) | — | — | not decided |

The (12201, 7360) case is exactly the census's Demjanenko–Manin configuration (rank 1, two independent maps), on a
curve the census did not use: the long-running session's DM programs could close it. "Applies" means finiteness
with an effective height bound, not a closure.

**State of the six open rows after rounds 6–7.** (12703, 2767): reduced by the mirror (Lemma P) to the closed row
(7735, 4968). (12201, 7360) and (13348, 3795): Demjanenko–Manin applicable (rank 1 < 2 on a new isogeny pair; rank 3 < 4
on `E_0L`). (12204, 9853), (11165, 7548): rank-0 candidates needing a Cassels–Tate step. (13899, 1180): no genus-1
slot works; it needs the genus-2/3 pieces (the non-split genus-2 class has `#Sel² = 2⁹` at (12204, 9853); not computed
here) or the census's second descent.

## 14. Round 8: two open rows closed by Demjanenko–Manin on a new curve

[I25: second routes for rows that already have tier-D closures; see the note at the head of §10.4.]

Scripts `item14/dm_new.py` (output `dm_new.out`), `item14/e08.py`. Program: the census's own
`experiments/census_extended/census_1000_3000/dm_pari.py` (`dm_curve`), loaded unchanged; only `rank_bounds` was extended to efforts
0, 1, 2, 4 over the isogeny class (the census uses 0, 1).

**The new curve.** For the `σ`-invariant genus-2 piece `{L, U, 4}`, `F_L F_U F_4 = g(t²)` with `g` a *palindromic*
cubic (`t ↦ 1/t` fixes the piece), so the two quotients `y² = g(x)` and `y² = x·g(x)` (`x = t²`) have the **same**
Weierstrass model `Y² = X³ + c₂X² + c₁c₃X + c₀c₃²` (`c₀ = c₃`, `c₁ = c₂`; PARI `ellisisom` gives the identity), with
`X₁ = c₃x` and `X₂ = c₃/x`. So `C` has two maps to one curve `E`, independent (the pulled-back differentials
`2t dt/y` and `2 dt/y` lie in different `σ`-eigenspaces), with the relation `X₁X₂ = c₃²`: **exactly the shape of the
census's curve "E" (`x x′ = κ²`)**, so `dm_curve` applies as written (relation `−c₃² + X·X′ = 0`; `to_t`:
`t = ±√(X/c₃)`; `Cextra = 2 log(c₃² + 2)`, larger than the census's `2 log κ`, which only enlarges the search).

**Positive control.** The same program on the census row (12959, 2287) (closed in the census by
Demjanenko–Manin): curve "E", rank [1, 1], `ĥ(G) = 9.035`, `B = 89.6`, `amax = 30`, status **closed** (only `t = 0`,
degenerate), as in the census.

**Results.**

| row | rank of `E` | `ĥ(G)` | `B` | `amax` | candidates | rational `t` with all five forms square | status |
|---|---|---|---|---|---|---|---|
| (12201, 7360) | [1, 1] | 9.877 | 128.2 | 53 | 107 | `t = ±1` (degenerate) | **closed** |
| (13348, 3795) | [1, 1] | 9.740 | 131.9 | 54 | 109 | `t = ±1` (degenerate) | **closed** |
| (12204, 9853), (11165, 7548), (13899, 1180) | [2, 2] | — | — | — | — | — | rank not 1 |

**Theorem (tier D, conditional exactly as the census's DM rows).** *No 3×3 magic square of nine distinct squares
has edge ratio 12201 : 7360 or 13348 : 3795.* Inputs: (i) the parametrisation of the edge-ratio fibre by
`(u : v)` with the five forms (`G1_FULL_SYSTEM.md`), a magic square giving a rational `t` with all five forms
squares; (ii) the two independent maps `C → E` above (proved); (iii) rank `E(ℚ) = 1`: lower bound by a point,
upper bound by PARI's 2-descent (`ellrank`, effort ≤ 4) on the isogeny class; (iv) the generator from PARI,
saturated by `ellsaturation` at the primes ≤ 1000 (**condition: the index of the generator has no prime factor
above 1000**, labelled "conditional" by the program, as for the census rows); (v) the height bounds of `dm_pari.py`
(`height_bounds`, after Cremona–Prickett–Siksek/Silverman, floats with a margin); (vi) the enumeration of all
`aG + T`, `|a| ≤ amax`, and of the roots of the relation polynomials for `P′ = ±P + T″`, every candidate `t` tested in
the five forms (`classify_t`). Programs: PARI 2.17.4 through cypari2, Python 3.13. Not reviewed; one program.

**Consequences for the six open rows.** (12703, 2767): reduced by the mirror to the closed (7735, 4968) (§12.4).
(12201, 7360), (13348, 3795): closed above. **Three remain**: (12204, 9853), (11165, 7548), (13899, 1180), all of square
type; at each the new curve has rank 2.

**Cassels–Tate (item 2).** The only rank-0 candidate left is `E_08` at (11165, 7548) (rank 0 to 2 after efforts up to
6 on its isogeny class); the other candidates of §13 now have certified positive rank (`{L,U,4}` at (12204, 9853):
rank 2; `E_08` at (12204, 9853) and (13899, 1180): rank 1). Adapting Fisher's `Θ₄` (curve-specific json with level-3
lifts and cone-conic hints) to that one curve was **not done**; it is the single computation that could close
(11165, 7548) by the rank-0 route.

**Four maps, rank 3 (item 3).** `dm_pari.py` handles rank 1 only (one generator, `|a| ≤ amax`, and `|a| = |b|` from the
Möbius relation). For `E_0L` (rank 3, four maps) one needs a saturated basis of the rank-3 lattice, height-difference
bounds for each of the four maps, and an enumeration of integer vectors `(a₁, a₂, a₃)` in an ellipsoid of radius about
`√(B/λ_min)` per map, with the quadratic-form argument of Demjanenko–Manin replacing `|a| = |b|`. Not implemented in
the repository; for (13348, 3795) it is moot (closed above); at (12204, 9853) and (13899, 1180) `E_0L` has rank ≥ 4, so it
would not apply there anyway.

## 15. Round 9: second program for the two closures; the last three rows

**Second program (Magma, through the lease; verbatim transcripts `item15/ms_7_answer.txt`, `ms_9_answer.txt`,
`ms_10_answer.txt`).** For the curve `E : Y² = X³ + c₂X² + c₂c₃X + c₃³` of §14 at (12201, 7360) and (13348, 3795):
`TwoPowerIsogenyDescentRankBound(E) = 1` (0.11 s and 2.7 s), torsion of order 2, agreeing with PARI; and
`Saturation([G], 2000)` returns a torsion point and a generator of the same canonical height as PARI's `G`
(9.876568…, 9.739688…), so **`G` is saturated at every prime ≤ 2000**. The small-point enumeration was run only by
`dm_pari.py`. **What remains conditional, in the census's words:** "the index of the generator has no prime factor
above 2000" (full saturation not proved); the height bounds of `dm_pari.py` (floats with a margin); one program for
the enumeration. With these, both rows are closed at the census's Demjanenko–Manin standard (tier D).

**(11165, 7548): the Cassels–Tate step (Magma `MordellWeilShaInformation`, `ms_8_answer.txt`).** `E_08` has torsion
`ℤ/2 × ℤ/4`, `Sel²` of rank 6, rank ≤ 4 after 2-descent; the Cassels–Tate pairing on `Sel²/E[2]` has rank 2, so
**rank ≤ 2** and `(ℤ/2)² ≤ Sha[4]`; the calculator then timed out. So rank 0 versus 2 is decided one level up: the
pairing on the 4-Selmer group (Fisher's `Θ₄`, which the repository implements curve by curve) or an 8-descent. If
the rank is 0, the row closes at once: `E_08(ℚ)` has order 8, and the quartic `y² = F0(t)F8(t)` already has the eight
points `t = 0, ∞` (`y = ±mn`) and `t = ±1` (`y = ±S`), so `t ∈ {0, ∞, ±1}`, which are degenerate or not on `C`.
**Single computation that closes (11165, 7548):** `Θ₄` (or a 4-descent with the Cassels–Tate pairing on `Sel⁴`) on
this `E_08`. I did not adapt the curve-specific `rank_fisher_theta4_gen.py` pipeline (a json entry with level-3 lifts
and cone-conic hints); its input is the model above.

**(12204, 9853).** Ranks of every genus-1 slot class (PARI, effort ≤ 4; §13, §14): `E_08` 1, `E_LU` [1, 3],
`E_04` 2, `E_L4` 3, `E_0L` [4, 6], `{084E1, 084E2}` 2, `{LU0E1, LU8E2}` 2, `{LU0E2, LU8E1}` **[1, 5]** (2 slots),
`{L,U,4}` pair 2, `08LUE1` [2, 4], `{LU04E1, LU84E1}` 2. The non-split genus-2 class (4 slots) has `#Sel² = 2⁹`
(rank ≤ 7). The census: "left after every step" (its second-descent chain as for X9's ratios). **Single computation
most likely to close it:** certify rank 1 for the class `{LU0E2, LU8E1}` (two slots swapped by `t ↦ 1/t`;
Magma `MordellWeilShaInformation` or `TwoPowerIsogenyDescentRankBound`), then run `dm_curve` on that pair as in §14 (if
the two quotients are `ℚ`-isomorphic with a Möbius relation, as for `{L, U, 4}`; else the isogeny version).

**(13899, 1180).** Every genus-1 slot class has certified rank ≥ its number of slots: `E_08` 1, `E_LU` 1, `E_04` 2,
`E_L4` 2, `E_0L` 4, `{084}` 2, `{LU0E1, LU8E2}` [2, 4], `{LU0E2, LU8E1}` [2, 4], `{L,U,4}` 2, `08LUE1` 1 (one slot),
`{LU04E1, LU84E1}` 2. So neither the rank-0 nor the genus-1 Demjanenko–Manin route exists. What is left: the
non-split genus-2 class `J(y² = 2(t² + 1)F0F_L)` (4 slots; generalised DM needs rank ≤ 3, Chabauty ≤ 1; its rank
bound exceeded the calculator's memory), the non-elliptic parts of the genus-3/4 pieces, or a deeper descent.
**Single computation most likely to close it:** a rank bound for that genus-2 Jacobian by 2-descent (Magma's `RankBound`; the
calculator's 300 MB was not enough) [I25: reworded at integration], followed by Chabauty or the four-map argument if the rank is small.

**Verdict.** The two Demjanenko–Manin closures now have a second program for rank and saturation (Magma, to 2000),
with the census's remaining condition. (11165, 7548) is one Cassels–Tate level from a rank-0 closure. (12204, 9853)
has a plausible rank-1 pair; (13899, 1180) needs genus-2 arithmetic beyond the calculator.

## 16. Round 10: bookkeeping diagrams, Lemma F explained, the exact Demjanenko–Manin statement

Scripts and outputs in `item16/` (`atoms.py`/`atoms_18.out`, `jexc.py`/`jexc*.out`, `twist04.py`, `newslots.py`/
`newslots.out`, `closures.py`/`closures.out`, `dm_sage.py`/`dm_sage.out`, `saturate_eclib.py`; Magma `ms_11`, `ms_12`
with verbatim answers). Standalone note on Lemma F: **`LEMMA_F_NOTE.md`**. Notation: `S = m² + n²`; a *class* is a
`ℚ`-isogeny class of simple factors ("atoms") of `J(C)`; `μ` = its multiplicity (exact at every row below, §16.2);
ranks are certified intervals `[lower, upper]` over the isogeny class (lower: points; upper: 2-descent or Cassels–Tate).

### 16.1 Bookkeeping diagrams

**(12201, 7360): CLOSED (tier D).** `S = 14249²`, `C` smooth of genus 49.

    C(12201:7360) ──► piece C_LU4 : y² = F_L F_U F_4(t)          (genus 2; fixed by σ and τ)
                    ──► quotients y² = g(x), y² = x·g(x), x = t²  (g palindromic cubic: same Weierstrass model)
                    ──► E : Y² = X³ + c₂X² + c₂c₃X + c₃³,  c₃ = 66957049165693760616816008, c₂ = −8696976402693666349180776
    maps: 2, over ℚ:  φ₁(t,y) = (c₃t², c₃y),  φ₂ = φ₁∘τ̄ = (c₃/t², c₃y/t³);  relation X₁X₂ = c₃²
          independent: pulled-back differentials in the two σ-eigenspaces (Cassels Gram matrix diag(deg φ₁, deg φ₂))
    rank E(ℚ) = 1:  PARI ellrank [1,1] on the isogeny class; Magma TwoPowerIsogenyDescentRankBound = 1;
                    eclib/mwrank E.rank(proof=True) = 1.  Torsion ℤ/2.  Generator G = φ₁(1, 8(m²−n²)·14249) (exact),
                    ĥ(G) = 9.876568; saturated at ALL primes (eclib, index 1; PARI ≤ 1000, Magma ≤ 2000)
    theorem:  DM₁ (§16.3) with φ₁, φ₂ on D = C_LU4
              program 1 (census dm_pari.py): B = 128.20, C = 237.86, amax = 53, 107 candidate X
              program 2 (dm_sage.py, Sage/eclib, no census code): B_lo = 98.21, B_up = 98.21, C = 2 log c₃ = 118.93,
                         amax = 31, 63 candidate X
    point set (both programs): every candidate gives t ∈ {1, −1}.  Hence C_LU4(ℚ) = {(±1, ±8(m² − n²)·14249)}
              (4 points; no rational point at t = ∞ or t = 0, since 2S is not a square) and C(ℚ) = the 2⁶ = 64 points
              over t = ±1 (forms S, S, 4(m ∓ n)², 4(m ± n)², 4S); all degenerate (repeated entries).

**(13348, 3795): CLOSED (tier D)** — by the two-map rank-1 pair on `E″` (the `{L,U,4}` piece), **not** by `E_0L`.
`S = 13877²`. Same diagram with `c₃ = 57129906953154964729437512`, `c₂ = 108140219988614930387685336`; rank 1 by PARI
`[1,1]` and Magma `TwoPowerIsogenyDescentRankBound = 1` (eclib's own 2-descent is inconclusive here: `rank(proof=True)`
fails on every curve of the isogeny class, so the rank rests on PARI and Magma); torsion `ℤ/2`; `G = φ₁(±1)`,
`ĥ(G) = 9.739688`, saturated at all primes (eclib); program 1: `B = 131.91`, `C = 237.23`, `amax = 54`, 109 candidates;
program 2: `B_lo = B_up = 108.64`, `C = 118.61`, `amax = 34`, 69 candidates; point set: `t ∈ {±1}` only,
`C_LU4(ℚ)` = 4 points, `C(ℚ)` = 64 points over `t = ±1`, all degenerate. (`E_0L` here: four maps, rank 3 certified,
so Demjanenko–Manin gives finiteness on it too, but no program for rank 3 exists and none was run; §16.4.)

**(11165, 7548): OPEN.** The rank-0/2 curve is **`E_08` (one map)**; the four-map curve **`E_0L` has rank 3, 4 or 5**.

    C ──► C_08 : y² = F₀F₈(t) (genus 1; 8 visible points: t = 0, ∞ (y = ±mn), t = ±1 (y = ±S)) ──► E_08 = Jac(C_08)
          maps: 1 (μ = 1 exactly).  rank: 0 ≤ r ≤ 2 (Magma: Sel² rank 6, Cassels–Tate on Sel²/E[2] of rank 2;
          r ∈ {0, 2} if Sha[2^∞] is finite); torsion ℤ/2 × ℤ/4.
          theorem if r = 0: C_08 ≅ E_08 over ℚ, so #C_08(ℚ) = 8 = the visible points; every point of C lies over
          t ∈ {0, ∞, ±1}: degenerate.  Missing input: r = 0 (Θ₄ or a 4-descent).
    C ──► C_0L, C_0U, C_8L, C_8U (ℚ-isomorphic via σ, τ) ──► E_0L
          maps: 4 (μ = 4 exactly).  rank: 3 ≤ r ≤ 5 (PARI; Magma ms_12: Sel² rank 7, torsion (ℤ/2)², Cassels–Tate
          pairing on Sel²/E[2] identically ZERO, Sha[4] ≤ (ℤ/4)²; r ∈ {3, 5} if Sha[2^∞] is finite).
          theorem if r = 3: DM (finiteness, effective) — not executable here (§16.4).  Missing: r = 3 and a program.
    (for readers) E_0L would give finiteness at rank 3, but closing the row would also need the unimplemented
          general-rank program; so both routes at this row (E_08 rank 0, E_0L rank 3) are blocked on a rank certificate.
    every other elliptic class: certified rank ≥ μ (E_LU 1; E_04 3; E_L4 2; E′ 2; E″ 2; E₁ 2; E₂ [3,5]; E_τ1 2;
          E_τ2 2; E(08LU) [1,3]; E_a 2; E_b 2; E(LU04) [2,4]; E(08L4) 3).

**(12204, 9853): OPEN at round 10; closed in round 11 via `E_τ1` (§17.2).** Classes with lower rank `< μ`: `E₂ = {LU0/σ̄ι, LU8/σ̄}` (μ 2, rank `[1, 5]`) and, new this
round, `E_τ1 = {08L/τ̄, 08U/τ̄ι}` (μ 2, rank `[1, 3]`); certifying rank 1 on either gives the DM₁ configuration (two
maps exchanged by `t ↦ −t`, i.e. `s ↦ 1/s` in the `τ`-coordinate, so a Möbius relation). Every other class has rank
`≥ μ` (`E_08` 1, `E_LU` `[1,3]`, `E_04` 2, `E_L4` 3, `E_0L` `[4,6]`, `E′` 2, `E″` 2, `E₁` 2, `E_τ2` 2, `E(08LU)`
`[2,4]`, `E_a` 2, `E_b` 1, `E(LU04)` 2, `E(08L4)` 4); the genus-2 class `A₂` (μ 4) has `#Sel² = 2⁹`.

**(13899, 1180): OPEN.** Every one of the 16 elliptic classes has certified rank `≥ μ` (`E_08` 1, `E_LU` 1, `E_04` 2,
`E_L4` 2, `E_0L` 4, `E′` 2, `E″` 2, `E₁` `[2,4]`, `E₂` `[2,4]`, `E_τ1` 2, `E_τ2` `[2,4]`, `E(08LU)` 1, `E_a` 1,
`E_b` 1, `E(LU04)` 2, `E(08L4)` 3): no genus-1 route; what is left is genus 2 (`A₂` μ 4, `B(LU04)`, `B(08L4)`,
`B(all)` μ 2) or deeper descent.

### 16.2 Lemma F explained (summary of `LEMMA_F_NOTE.md`)

[I25: Lemma F's multiplicities and two-map closures extend Result 4 of `docs/G1_FULL_SYSTEM.md` (see the note at the head of §11).]

The group `G = ⟨A, σ, τ⟩` (order 128; `A = (ℤ/2)⁵` sign changes, `σ : t ↦ −t`, `τ : t ↦ 1/t` with the lifts in the
note; `G/A = (ℤ/2)²` acting as `(L U)`, `(0 8)`) is defined over `ℚ`; the mirror pairs `C(m:n)` with `C(m+n:m−n)` and
is not in `G`. On `H⁰(C, Ω¹)` the characters `χ_T` of `A` give `J(C) ~ ∏ J(C_T)`; `G/A` permutes them, and on fixed
pieces `σ̄`, `τ̄` split `J(C_T)` (with `τ̄σ̄τ̄ = σ̄ι^{|T|}`). Result: **39 atoms in 20 classes**:

- **Theorem F1 (proved):** for every smooth fibre, multiplicities `≥` the orbit counts: `E_0L` 4, `E_04` 2, `E_L4` 2,
  `E_08` 1, `E_LU` 1; `E′`, `E″`, `E₁`, `E₂`, `E_τ1`, `E_τ2` 2 each; `A₂` (genus 2) 4; `E(08LU)`, `E_a`, `E_b` 1 each;
  `E(LU04)`, `B(LU04)`, `E(08L4)`, `B(08L4)`, `B(all)` 2 each (dimensions add to 49). The maps are pairwise orthogonal
  (Cassels Gram matrix diagonal), which is the independence used by Demjanenko–Manin.
- **Theorem F2 (proved given the computation):** these are the exact multiplicities over `ℚ(r)`, all 20 classes simple
  and pairwise non-isogenous: certificate at `r = 12201/7360` (Frobenius at 40 primes: pieces = products of atoms,
  classes pairwise distinct, genus-2 Frobenius irreducible), passed at **all 18 sampled rows** (so no row is
  exceptional). This replaces the §11/§12.3 "not resolved": the larger upper bounds there were artifacts of 12 primes
  and of `min_p v_p` (e.g. `min_p v_p(E_LU) = 2` at (11792, 3255) through different atoms at different primes).
- **Hidden twists (new):** `E_LU ≅ E_08^{(−4)}` and `E_L4 ≅ (E_04/C₂)^{(−8)}` identically. They never merge over `ℚ`
  at a rational `r` (that would need CM by `ℚ(i)` resp. `ℚ(√−2)`; no rational `r` has `j ∈ {1728, 287496}` resp. `8000`).
- **Exceptional parameters:** F1 fails exactly at `r ∈ {0, ∞, ±1}`; F2 can fail only on a thin set: no rational `r`
  makes two elliptic classes `N`-isogenous for any prime `N ≤ 19`; composite `N`, `N ∈ {37, 43, 67, 163}` and
  degenerations of the genus-2 classes are **not determined**.
- **Sharp remark on the twists (DM over `ℚ(i)`, `ℚ(√−2)`):** over `ℚ(i)` the class `E_08 = E_LU` has 2 maps and
  rank `rk E_08(ℚ) + rk E_LU(ℚ)`; over `ℚ(√−2)` the class `E_04 = E_L4` has 4 maps and rank `rk E_04 + rk E_L4`. At the
  three open rows these sums are `≥` the map counts except `E_08 + E_LU` at (11165, 7548) when `rk E_08 = 0`, where
  the rank-0 route already closes: the twists add nothing there.

### 16.3 The Demjanenko–Manin statement used, and a decision procedure

**DM (general).** *Let `C/ℚ` be a curve, `E/ℚ` an elliptic curve, `f₁, …, f_N : C → E` morphisms over `ℚ` that are
independent (no non-trivial `Σ nᵢfᵢ` is constant; equivalently Cassels' matrix `(⟨fᵢ, fⱼ⟩)`,
`⟨f, g⟩ = ½(deg(f + g) − deg f − deg g)`, is non-singular), and `rank E(ℚ) < N`. Then `C(ℚ)` is finite, with an
effectively computable height bound.* (Dem'janenko 1968; Manin 1969; Cassels 1968 for the criterion; statement as in
R. Hernandez, arXiv:2510.17791, Thm 2.3, who cites Kulesz 1999 and Girard–Kulesz 2005 for proofs and worked cases.)

**DM₁ (what was executed; proved, elementary).** *Let `E : Y² = X³ + a₂X² + a₄X + a₆` over `ℤ`, `D/ℚ` a curve,
`φ₁, φ₂ : D → E` over `ℚ` with `X(φ₂(P)) = μ(X(φ₁(P)))` for a Möbius `μ ∈ PGL₂(ℚ)`. Hypotheses:*
- *(H1) `φ₁, φ₂` are morphisms over `ℚ` (here `φ₁(t, y) = (c₃t², c₃y)`, `φ₂ = φ₁∘τ̄`, `μ(X) = c₃²/X`);*
- *(H2) for every `T ∈ E(ℚ)_tors` the relation polynomial `R_T(X)` = numerator of `μ(X) − X(Q + T)|_{X(Q) = X}` is not
  identically zero (i.e. `φ₂ ≠ ±φ₁ + T`; implied by the independence of F1; checked by both programs);*
- *(H3) `E(ℚ) = ℤG ⊕ E(ℚ)_tors` (rank exactly 1 and `G` a generator: rank upper bound by descent, lower bound by `G`;
  `G` saturated at every prime);*
- *(H4) height constants: `h(X(P)) − ĥ(P) ≤ B_up` and `ĥ(P) − h(X(P)) ≤ B_lo` for all `P ∈ E(ℚ) ∖ {O}`, with
  `h(a/b) = log max(|a|, |b|)` and `ĥ` normalised as in PARI/Magma/Sage (`ĥ ≈ h(X)`); and `|h(μ(X)) − h(X)| ≤ C`
  (for an integral matrix of `μ`: `C = log` of the largest row sum of the matrix and of its adjugate; for
  `μ(X) = c₃²/X`, `C = 2 log |c₃|`).*

*Then every `P ∈ D(ℚ)` with `φ₁(P), φ₂(P) ≠ O` has `X(φ₁(P))` in the finite set `{X(aG + T) : 0 ≤ a ≤ a_max,
T ∈ E(ℚ)_tors} ∪ {roots of R_T}`, `a_max = ⌊(B_lo + B_up + C)/ĥ(G)⌋`.* *Proof.* Write `φ₁(P) = aG + T`,
`φ₂(P) = bG + T′`. Then `|a² − b²|·ĥ(G) = |ĥ(φ₁P) − ĥ(φ₂P)| ≤ B_lo + C + B_up`. If `|a| ≠ |b|`, then
`max(|a|, |b|) ≤ |a² − b²|`, so `|a| ≤ a_max` (and `X(aG + T) = X(−aG − T)`). If `|a| = |b|`, then
`φ₂(P) = ±φ₁(P) + T″` with `T″` torsion, so `μ(X₁) = X(φ₁(P) + T″)` (`X` is even), a root of `R_{T″}`. ∎
The census program uses `B = max(BUP, U)` on both sides and `C = 2 log(|r| + |K| + 2) ≥ 2 log c₃`, with
`a_max = ⌊1.02(2B + C)/ĥ(G)⌋ + 2`: a superset, so its enumeration covers DM₁'s.

**Status of the hypotheses at the two closed rows.** (H1), (H2): proved. (H3): rank 1 by two programs at
(13348, 3795) and three at (12201, 7360); saturation at all primes by eclib (`saturate(max_prime=-1)`, index 1;
positive controls `2G ↦ index 2`, `3G ↦ index 3`). **The census condition "no prime above 2000 divides the index" is
removed.** (H4): two implementations (census `height_bounds` after Cremona–Prickett–Siksek/Silverman, floats ×1.0001;
Sage's `CPS_height_bound`/`silverman_height_bound` on the minimal model, transferred exactly through
`X = λX_min + ν`, floats ×1.0001). **What remains:** both height-bound implementations are floating point (with
margins); not reviewed. Enumeration: two independent programs agree (`t ∈ {±1}`). *Margin:* pushing the
enumeration to `a ≤ 150` (exact arithmetic, `item16/dm_margin.py`) still gives only `t = ±1` at both rows, so the
conclusion survives any error in the height bounds up to a factor `150/31 ≈ 4.8` (Sage's bounds) resp. `150/53 ≈ 2.8`
(the census's). (Points at `t = 0, ∞`, where `φ₂` resp. `φ₁` is `O`, are not rational on `C_LU4` since `2S` is not a
square.)

**Decision procedure for a ratio `m : n`** (`mn(m⁴ − n⁴)W ≠ 0`; twice-type ratios first mirrored, Lemma P):
1. Atoms and classes (`atoms.py`); confirm the F2 certificate at this ratio (then `μ` = the orbit counts).
2. For each of the 16 elliptic classes `X`: certified rank `[lo_X, hi_X]` over its isogeny class.
3. **(R0)** some `hi_X = 0`: every point of `C` maps into the finite `X(ℚ)_tors` through one map; pull back: closed,
   with the finite point set. **(R1)** some `lo_X = hi_X = 1`, `μ_X ≥ 2`, and two of its maps related by a Möbius map
   on `X`-coordinates (true for each pair of atoms exchanged by `σ` or `τ`, with `μ(X) = c/X` when the two quotients
   share a model): run DM₁ (two programs): closed unless a solution appears. **(Rr)** some `hi_X < μ_X` with rank
   `≥ 2`, or rank 1 without a Möbius relation: finite by DM, no program: undecided. **(U)** some `lo_X < μ_X ≤ hi_X`:
   undecided until the rank is pinned (Cassels–Tate, 4-descent). **(F)** all `lo_X ≥ μ_X`: no genus-1 route; go to the
   genus-2 classes (Chabauty if `rk < 2`; DM with `k` maps), or deeper descent.
4. **Which ranks decide:** exactly those of the classes with `lo_X < μ_X`. At the open rows: (11165, 7548):
   `E_08` (μ 1, `[0, 2]`) and `E_0L` (μ 4, `[3, 5]`); (12204, 9853): `E₂` (μ 2, `[1, 5]`) and `E_τ1` (μ 2, `[1, 3]`);
   (13899, 1180): none (case F).

### 16.4 General-rank Demjanenko–Manin: algorithm, and the sharp obstruction

**Algorithm (for `N` maps, rank `r < N`; not implemented).** (a) Certified rank `r` and a saturated basis of `E(ℚ)`
(Magma `MordellWeilGroup`, eclib). (b) For a height `h` on `C` (e.g. `h(t)`) explicit constants with
`|ĥ(fᵢ(P)) − dᵢh(P)| ≤ αᵢ√h(P) + βᵢ` and `|⟨fᵢ(P), fⱼ(P)⟩| ≤ αᵢⱼ√h(P) + βᵢⱼ` (`i ≠ j`; the leading off-diagonal term is
0 because the maps are orthogonal, F1). (c) Since the `N` vectors `fᵢ(P)` lie in a lattice of rank `r < N`, their Gram
matrix is singular, while by (b) it is `h(P)·diag(dᵢ) + O(√h(P))`; this gives `h(P) ≤ H₀` explicitly. (d) Enumerate
`v ∈ ℤ^r` with `q(v) ≤ d₁H₀ + α₁√H₀ + β₁` (Fincke–Pohst, PARI `qfminim`), recover `t` from `f₁(P) = v`, test the five
forms. (e) Positive control: a ratio where the answer is known and the rank is certified, e.g. `E_0L` at
(13348, 3795) (rank 3, four maps; answer `t = ±1`).

**Sharp obstruction (proved).** The census's mechanism (a Möbius relation between `X`-coordinates, hence
`|h(X₁) − h(X₂)| ≤ C`) does not extend to the four `E_0L` maps, and step (b) is genuinely new work:
- the four images of `P = (t, …)` are the points of the one quartic `C_0L : y² = F₀F_L(t)` with `t`-coordinates
  `t, −t, 1/t, −1/t` (transport by `σ`, `τ`, `στ`); `t` is a degree-2 function on `C_0L` whose polar divisor is the
  two points at infinity (rational iff `2S` is a square, never on-locus where `S` is a square), so `h(t(Q))` is the
  Weil height of the divisor `∞₁ + ∞₂`, i.e. `ĥ(Q) − ⟨Q, R⟩ + O(1)` with `R` the class of `∞₁ + ∞₂ − 2O`: not an
  `X`-coordinate height, and the `X`-coordinates of the four images are not Möbius-related;
- **Lemma (equal `t`-heights carry no finiteness).** The only relations a Möbius-type program sees are
  `h(t(Q₁)) = h(t(Q₂)) = h(t(Q₃)) = h(t(Q₄))`. Every diagonal quadruple `(Q, Q, Q, Q)`, `Q ∈ C_0L(ℚ)`, satisfies them,
  and there are infinitely many when `rank E_0L ≥ 1`; so no bound on `h(t)` follows from them. *Proof:* immediate. ∎
  A bound must use the off-diagonal pairings `⟨Qᵢ, Qⱼ⟩`, i.e. explicit heights of `X(Qᵢ ± Qⱼ)` as functions on the
  genus-3 fibre products `C_0L ×_{P¹} C_0U` (the step Girard–Kulesz carry out for their genus-3 families). Not done.
- **The precondition fails at (11165, 7548) anyway:** rank `E_0L` is not certified 3 (Magma `ms_12`: the Cassels–Tate
  pairing on `Sel²/E[2]` is zero; rank `∈ [3, 5]`, `Sha[4] ≤ (ℤ/4)²`; `ms_13`: `TwoPowerIsogenyDescentRankBound` through
  each of the three rational 2-torsion points gives 5). Pinning it needs a 4-descent with the pairing on
  `Sel⁴` (or Fisher's `Θ₄`), beyond the 60 s calculator. Magma `ms_11` (full saturation in Magma) timed out; eclib
  did it instead.

### 16.5 Verdict of round 10

Bookkeeping: two closed rows with the full point set (`C(ℚ)` = 64 degenerate points over `t = ±1`) and an
independent second program; the saturation condition is gone; what remains conditional is floating-point height
bounds (two implementations) and, at (13348, 3795), a rank certified by PARI and Magma but not by eclib. Lemma F is
now exact (Theorem F2, 18/18 rows), with two hidden twists and an exceptional-parameter statement (singular set exact;
isogeny jumps excluded for prime degree ≤ 19; the rest not determined). DM is stated with every hypothesis, plus a
decision procedure; at the open rows the deciding ranks are `E_08` and `E_0L` at (11165, 7548), `E₂` and the new
`E_τ1` at (12204, 9853), none at (13899, 1180). General-rank DM: algorithm written, not implemented; the census's
Möbius mechanism provably gives nothing for the four `E_0L` maps (Lemma above), and the rank-3 input at (11165, 7548)
is not certified.

## 17. Round 11: rigorous height bounds; (12204, 9853) closed via `E_τ1`

Scripts and outputs in `item17/`: `heights_rigorous.py`/`.out`, `etau1.py`/`.out`, `dm_tau1_census.py`/`.out`,
`dm_sage_tau1.py`/`.out`, `enum_tau1.py`/`.out`; Magma `ms_14.m` with verbatim answer `ms_14_answer.txt`.

### 17.1 Rigorous height bounds for the DM₁ closures

Every quantity in the completeness argument of DM₁ (§16.3) is now computed in interval arithmetic (mpmath `iv`, 256
bits, outward rounding) from exact rational inputs (`heights_rigorous.py`): (i) `B_up ≥ h(X) − ĥ` and `B_lo ≥ ĥ − h(X)`
from **Silverman's published Theorem 1.1** (Math. Comp. 55 (1990) 723–743; any Weierstrass equation with integral
coefficients, so applied to the exact non-minimal model used; constant 0.973 as published, not Bremner's 0.961 used by
Sage/mwrank; `μ(E) = h(Δ)/12 + h_∞(j)/12 + h_∞(b₂/12)/2 + log(2*)/2`; doubled to the PARI/Magma/Sage normalisation
`ĥ = lim h(x(2ⁿP))/4ⁿ`); (ii) `C = 2 log|c₃| ≥ |h(c₃²/X) − h(X)|` (exact inequality); (iii) **no floating canonical
height**: `ĥ(G) ≥ (h(x(150G)) − B_up)/150²` with `x(150G)` computed exactly (PARI's `ellheight(G)` lies in the resulting
interval, a consistency check of the normalisation); (iv) `a_max = ⌊(B_lo + B_up + C)/ĥ_low(G)⌋`.

| row (curve) | `B_up` | `B_lo` | `C` | `ĥ(G) ∈` | rigorous `a_max` | enumerated: census / Sage / exact run |
|---|---|---|---|---|---|---|
| (12201, 7360) (`E″`) | 128.88 | 119.64 | 118.93 | [9.8717, 9.8828] | **37** | 53 / 31 / 150 |
| (13348, 3795) (`E″`) | 132.59 | 122.74 | 118.61 | [9.7347, 9.7460] | **38** | 54 / 34 / 150 |
| (12204, 9853) (`E_τ1`) | 151.67 | 123.19 | 120.06 | [6.4914, 6.5036] | **60** | 87 / 64 / 150 |

(upper endpoints shown for the bounds). The rigorous `a_max` is covered by the census enumeration and by the exact
enumeration to `a ≤ 150` (`item16/dm_margin.py`, `item17/enum_tau1.py`, with all torsion translates and the exact
roots of the relation polynomials), at all three rows; the Sage enumeration alone (31 / 34, from CPS bounds) does not
cover the Silverman bound at the two `E″` rows, but the CPS bound it used is itself a valid (float) bound. **The height
bounds are no longer a condition.** *Independence at the bound level:* the census's `height_bounds` (own Python
formula, local data from PARI's `elllocalred`, floats), Sage's (eclib's C++ `CPS_height_bound`, Sage's Python
`silverman_height_bound`, minimal model with an exact transfer) and this interval computation (published constants,
the model itself) share no code; they share only the literature (Silverman 1990, Cremona–Prickett–Siksek 2006). The
canonical heights the first two used were floats (PARI `ellheight`, Sage `height`); (iii) replaces them.

**Status of (12201, 7360) and (13348, 3795):** closed (tier D). Remaining non-rigorous input: none in the bounds or
the enumeration; the rank upper bound 1 is a descent certificate from programs (PARI, Magma, and at (12201, 7360) also
mwrank), and nothing is reviewed.

### 17.2 (12204, 9853) via `E_τ1`

[I25: a second route for a row that already has a tier-D closure (X9, at its partner (22057, 2351)); see the note at the head of §10.4.]

    C(12204:9853), S = 15685²
      ──► pieces C_08L : y² = F₀F₈F_L(t),  C_08U : y² = F₀F₈F_U(t)   (genus 2 each; swapped by σ)
      ──► τ-coordinate s = (t − 1)/(t + 1):  (1 − s)⁶F₀F₈F_L = g(s²),  (1 − s)⁶F₀F₈F_U = g_U(s²),  g_U(X) = X³g(1/X) (exact)
      ──► atoms 08L/τ̄ : y² = g(X), X = s²;  08U/τ̄ι : y² = X g_U(X) = X⁴g(1/X) ≅ y² = g(Z), Z = 1/s²   (class E_τ1, μ = 2)
      ──► E : Y² = X³ + c₂X² + c₁c₃X + c₀c₃²,  c₃ = 117785266752999111999722500, c₂ = 215976665156335779422772284,
              c₁ = 120223751459894377990657916, c₀ = 1338145511579822576402500 (g not palindromic)
    maps: 2, over ℚ, on D = C_08L ×_{P¹} C_08U:  φ₁ = (c₃s², c₃(1 − s)³y₀y₈y_L),  φ₂ = (c₃/s², c₃(1 − s)³y₀y₈y_U/s³);
          relation X₁X₂ = c₃².  Independent (exact): φ₁^*ω ∈ V_{08L}, φ₂^*ω ∈ V_{08U}, distinct characters of A, so the
          Cassels matrix is diagonal (Theorem F1); (H2) the relation polynomials are not zero (checked exactly).
    rank E(ℚ) = 1:  Magma TwoPowerIsogenyDescentRankBound(E, P) = 1 (ms_14, 14.5 s); Magma 2-descent + Cassels–Tate
          gives 1 ≤ r ≤ 3 (Sel² rank 6, (ℤ/2)² ≤ Sha[4]); PARI ellrank [1, 3] on the isogeny class (efforts ≤ 6).
          Torsion ℤ/2.  Generator G = (142330026351460928803960900, 3048369989614926591076525457540007724800)
          (Magma's point x = 53580562017559880486221249 on the minimal model, moved to this model), ĥ(G) = 6.4973;
          saturated at ALL primes (eclib, index 1; controls 2G ↦ 2, 3G ↦ 3).
    theorem: DM₁ (§16.3).  Positive controls first: census row (12959, 2287) closed by the census program as in the
          census; (12201, 7360) reproduced by the second program.
          program 1 (census dm_curve; rank_bounds set to the certified (1, 1) and the generator supplied — the only
          two changes): B = 151.68, a_max = 87, 177 candidates, status closed.
          program 2 (Sage/eclib): a_max = 64, 131 candidates.   rigorous a_max = 60 (17.1); exact run to a ≤ 150.
    point set: candidates give t ∈ {0, 1}; t = 0 is not on D (2S is not a square); t = −1 (s = ∞, φ₁ = O) and t = 1
          (s = 0, φ₂ = O), outside DM₁, checked directly. So D(ℚ) = the 8 points over t = ±1 and C(ℚ) = the 64 points
          over t = ±1, all degenerate.

**Theorem (tier D).** *No 3×3 magic square of nine distinct squares has edge ratio 12204 : 9853* — **closed,
conditional on the rank upper bound `rank E_τ1(ℚ) ≤ 1`, which only Magma's `TwoPowerIsogenyDescentRankBound`
certifies** (PARI's 2-descent and Magma's 2-descent with Cassels–Tate give ≤ 3). Everything else (generator,
saturation, height bounds, enumeration by two programs, the point set) is certified as for the two `E″` rows. `E₂`
was not needed. With (12703, 2767) mirror-reduced, **two of the six open rows remain: (11165, 7548), (13899, 1180)** [I25/REV25-C: "open" in MS's count; in the extended census both are closed at tier D through their partners].
