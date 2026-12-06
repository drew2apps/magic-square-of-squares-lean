Written by an AI model (Claude), not read by a person; proposed tier C. Revised on 5 December 2026 after the separate AI
review r3 (gaps G5–G8; see `../FIXES.md`).

# Theorem 9.6: no symmetric 2-differentials on `Z`, and none on `Ṽ`

Session w3, 4 December 2026. Written for the repository `magic-square-of-squares-lean` at `081e699` (branch `tierwork`,
`2b489fc`), item "Theorem 9.6, `H⁰(Z, S²Ω_Z) = 0`, hence `H⁰(Ṽ, S²Ω) = 0`" of `experiments/genus2/G2.md` §9.6. Here the
input that G2.md takes from the M3-12 paper (its Lemma `lem:ram`: `ι`-invariant symmetric differentials are the
`χ_T`-parts with explicit local conditions) is proved (§2, Lemma 2.3, Proposition 2.4, and §3, Proposition 3.4), the
double cover `Z` and its group are re-derived (§3, following the argument of G1B_NOTE §2, written out here in full), and
the counts are recomputed by an independent program, `orbi_affine.py`, written from §2 of this text; it does not
import, copy or adapt `experiments/genus2/q5/orbi_count.py`. The `m = 4` count used for part (b) is now the exact count
over `ℚ` of the separate AI review r3, made by a second construction in another chart (`r3_indep_hT.py`, copied here
from `reviews/r3/scripts/` with credit and rerun; Proposition 2.4′); the writer's own count modulo two primes is kept
as an independent second proof of the same vanishing.

## 0. Statement

Let `V`, `V^sm`, `Ṽ`, `Z` be as in §1 and §3.

**Theorem.** (a) `H⁰(V^sm, S²Ω) = 0`; hence `H⁰(Ṽ, S²Ω_Ṽ) = 0`.
(b) `H⁰(Z, S²Ω_Z) = 0`.

(a) uses only §2 and the exact computation `count_m2_exact.txt` (confirmed exactly by review r3's construction,
`r3_m2_exact.txt`). (b) uses in addition §3 and the vanishing of 245 of the 256 character spaces of
`H⁰(V^sm, S⁴Ω)`, which is computed **exactly over `ℚ`** by review r3's program (`r3_m4_exact.txt`, Proposition 2.4′,
Theorem 2.5 (b)).

*Choice made for review r3's gap G6.* The proof cites review r3's exact count (program copied into this folder,
credited, rerun; output kept). The writer's mod-p argument (`count_m4_modp.txt`, ranks modulo the prime `10⁹ + 7`,
an upper bound for the dimension; repeated modulo `2⁶¹ − 1` in `count_m4_modp_p2.txt`) is kept as a second,
independent proof of the 245 zeros in the other chart; it agrees with the exact count character by character
(`r3_compare.txt`). Either suffices.

## 1. Set-up

`ℙ² = {(E : α : β)}`, cells `c = (i, j) ∈ {−1, 0, 1}²`, `l_c = E + iα + jβ`, `ℓ_c = {l_c = 0}`. A *progression*
is a line of the `3 × 3` grid (3 rows, 3 columns, 2 diagonals). Facts on the arrangement (Lemma A.1 in the appendix,
copied with its proof from `../low_degree/PROOF.md` Lemma 1.1 so that this folder stands alone; review r3, G8): the nine lines are distinct; three are concurrent iff their cells form a
progression, and then `l_a + l_b = 2l_m` (`m` the middle cell); no four are concurrent; so the lines meet in 8 triple
points (one per progression) and 12 double points. The centre `00` is the middle cell of the four progressions
through it and the outer cell of none; two progressions share at most one cell.

`V ⊂ ℙ⁸ = {(z_c)}` is the surface `{z : (z_c²)_c = (l_c(x))_c for some x ∈ ℙ²}`, `π(z) = x`, finite of degree
`2⁸`. `G = {±1}⁹/⟨−1⟩ ≅ (ℤ/2)⁸` acts by sign changes, `σ_c` changing the sign of `z_c`. Its characters are the
`χ_T(σ) = ∏_{c ∈ T} σ_c` for the 256 subsets `T` of cells of even size ("even sets").

**Lemma 1.1 (local structure).** Over a point of `ℙ²` on no cell line `π` is étale; over a point of exactly one cell
line `ℓ_c`, `V` is smooth (`z_c² = l_c`, `l_c` a local coordinate); over a double point `ℓ_a ∩ ℓ_b`, smooth
(`z_a² = l_a`, `z_b² = l_b`, `l_a, l_b` local coordinates); over the triple point of a progression `(i, m, k)`, with
`l_i, l_k` as local coordinates, the germ of `V` at each of the `2⁶/2 = 32` points over it is
`ℂ{z_i, z_m, z_k}/(z_i² + z_k² − 2z_m²)`, an `A₁` point (node). The other six `z_c` are square roots of units there,
hence (after dividing by one of them) holomorphic functions of `l_i = z_i²`, `l_k = z_k²`. So `V` has exactly 256
nodes, `V^sm := V ∖ {nodes}` is smooth, and `Ṽ`, the minimal resolution of the nodes, contains `V^sm` as a dense open
subset.

*Proof.* The local equations are those displayed (choose a coordinate `z_e` with `l_e(x) ≠ 0` to dehomogenise); at a
triple point `l_m = (l_i + l_k)/2`. `z_i² + z_k² = 2z_m²` is a non-degenerate quadratic cone. The points over a point
`x` are the sign vectors of the non-zero `z_c(x)`, modulo the global sign. □

## 2. Symmetric differentials on `V^sm`, character by character

Work in the chart `E = 1`, `a = α/E`, `b = β/E`; `L_c = l_c/E = 1 + ia + jb`; the centre line `ℓ_00 = {E = 0}` is the
line at infinity. For `c ≠ 00` put `y_c = z_c/z_00`, so `y_c² = L_c`.

**Lemma 2.1 (decomposition).** `ℂ(V) = ℂ(a, b)(y_c : c ≠ 00)` is a Galois extension of `ℂ(ℙ²)` of degree `2⁸` with
group `G`. For an even set `T` put `φ_T = ∏_{c ∈ T, c ≠ 00} y_c`; then `σ*φ_T = χ_T(σ) φ_T`, and the `χ_T`-eigenspace of
the space of rational symmetric `m`-differentials on `V` is `{φ_T · π*θ}`, `θ` running over the rational symmetric
`m`-differentials of `ℙ²`, `θ = Σ_{k=0}^m f_k da^{m−k} db^k`, `f_k ∈ ℂ(a, b)`.

*Proof.* The `L_c` (`c ≠ 00`) are distinct irreducible polynomials, independent in `ℂ(a, b)*/ℂ(a, b)*²`; by Kummer theory
the extension has degree `2⁸`, with basis the products `y_S = ∏_{c ∈ S} y_c`, `S ⊂ cells ∖ {00}`. `σ` acts on `y_c` by
`σ_cσ_00`, so `y_S` has character `χ_T` with `T = S` if `|S|` is even and `T = S ∪ {00}` if odd: a bijection between
the `S` and the even sets, so the `χ_T`-eigenspace of `ℂ(V)` is `φ_T ℂ(a, b)`. Rational symmetric differentials:
`S^mΩ_{ℂ(V)} = ℂ(V) ⊗_{ℂ(a,b)} S^mΩ_{ℂ(a,b)}` (finite separable extension), `G` acting on the first factor only. □

**Lemma 2.2 (frames along the divisors).** Let `D` be a prime divisor of `V`.
(i) If `π(D)` is not a cell line, `π` is étale at the generic point of `D`, `φ_T` is a unit there, and `da, db` (if
`π(D)` meets the chart) pull back to a basis of `Ω_V` at `D`.
(ii) If `π(D) = ℓ_c`, `c ≠ 00`: put `t = L_c` and `s = a` if `j ≠ 0`, `s = b` if `j = 0` (affine coordinates of the
chart, an invertible affine-linear change of `(a, b)`), and `w = y_c`. Then `O_{V,D}` is a discrete valuation ring with
uniformiser `w`, `w² = t`, `v_D(g) = 2v_{L_c}(g)` for `g ∈ ℂ(a, b)`, `dw, ds` is a basis of `Ω_V` at `D`, and
`v_D(φ_T) = ε_c := [c ∈ T]`.
(iii) If `π(D) = ℓ_00`: put `u = 1/a = E/α`, `v = b/a = β/α`, `ϖ = z_00/z_10`. Then `ϖ² = u/(1 + u)`, `O_{V,D}` is a
discrete valuation ring with uniformiser `ϖ`, `v_D(g) = 2v_u(g)` for `g ∈ ℂ(a, b)`, `du = 2ϖ(1 − ϖ²)^{−2} dϖ`, `dϖ, dv`
is a basis of `Ω_V` at `D`, and `v_D(φ_T) = −(|T| − ε_00)`.

*Proof.* (i) Off the cell lines all `L_c` are units and the `y_c` are square roots of units: étale. (ii) At the
generic point of `ℓ_c` the other `L_{c'}` are units, so `y_{c'}` are units with `dy_{c'} = dL_{c'}/(2y_{c'})` in the span
of `dt, ds`; and `w² = t` with `t` a uniformiser of `O_{ℙ²,ℓ_c}`: so `O_{V,D}` is the DVR generated by `w` over an étale
extension, `v_D(t) = 2`, and `dt = 2w dw`; hence `Ω_V` at `D` is generated by `dw, ds`, free of rank 2 since `V` is
smooth at the generic point of `D` (Lemma 1.1). `φ_T` contains `y_c = w` iff `c ∈ T`; its other factors are units.
(iii) At the generic point of `E = 0` (where `α ≠ 0`), `l_{c'}/(E + α) = (u + i' + j'v)/(1 + u)` is a unit for every
`c' = (i', j') ≠ 00`, so `z_{c'}/z_10` is a unit, while `ϖ² = E/(E + α) = u/(1 + u)`, `u` a uniformiser of `ℓ_00`;
so as in (ii) `ϖ` is a uniformiser with `v_D(u) = 2`, and `u = ϖ²/(1 − ϖ²)` gives `du`. `y_{c'} = (z_{c'}/z_10)/ϖ` has
`v_D = −1` for every `c' ≠ 00`, and `φ_T` has `|T| − ε_00` such factors. □

**Lemma 2.3 (the local conditions; the analogue of M3-12's `lem:ram`).** Let `η = φ_T π*θ`, `θ = Σ f_k da^{m−k}db^k`.
`η` is regular on `V^sm` iff all three hold:
(R0) every `f_k` is regular on the affine chart off the eight lines `L_c = 0`, `c ≠ 00`;
(Rc) for every `c ≠ 00`: writing `θ = Σ_k g_{c,k} dt^{m−k} ds^k` in the frame of Lemma 2.2 (ii),
`v_{L_c}(g_{c,k}) ≥ −⌊(m − k + ε_c)/2⌋` for all `k`;
(R∞) writing `θ = Σ_j h_j du^{m−j} dv^j`, `v_u(h_j) ≥ ⌈(|T| − ε_00 − m + j)/2⌉` for all `j`.

*Proof.* `V^sm` is smooth and `S^mΩ` is locally free, so a rational section is regular iff it is regular at the generic
point of every prime divisor (algebraic Hartogs on a normal variety). Every prime divisor of `V^sm` is the trace of a
prime divisor `D` of `V` (the nodes are finitely many points), and `π(D)` is a curve. If `π(D)` is not a cell line it
meets the chart; by Lemma 2.2 (i) `η` is regular at `D` iff the `f_k` are regular at the generic point of `π(D)`
(`v_D = v_{π(D)}` on `ℂ(a, b)` as `π` is unramified there): this is (R0), over all such curves. If `π(D) = ℓ_c`:
`π*θ = Σ g_{c,k} (2w)^{m−k} dw^{m−k} ds^k`, so `η` is regular at `D` iff `ε_c + 2v_{L_c}(g_{c,k}) + m − k ≥ 0` for all
`k`, which is (Rc). If `π(D) = ℓ_00`: `π*θ = Σ h_j (2ϖ(1 − ϖ²)^{−2})^{m−j} dϖ^{m−j} dv^j`, so the condition is
`−(|T| − ε_00) + 2v_u(h_j) + m − j ≥ 0`, which is (R∞). □

**Proposition 2.4 (the linear system).** For `c ≠ 00` let `e_c = ⌊(m + ε_c)/2⌋`, `P = ∏_{c ≠ 00} L_c^{e_c}`,
`D_g = deg P − m − ⌈(|T| − ε_00 − m)/2⌉`. The map `(F_0, …, F_m) ↦ φ_T π*(Σ (F_k/P) da^{m−k} db^k)` is an isomorphism
from the space of tuples of polynomials `F_k ∈ ℂ[a, b]` of degree `≤ D_g` satisfying

- (Lc) for every `c ≠ 00` and `k`: `G_{c,k}` is divisible by `L_c^{e_c − ⌊(m − k + ε_c)/2⌋}`, where
  `P θ = Σ_k G_{c,k} dt^{m−k} ds^k` (the `G_{c,k}` are `ℤ`-linear combinations of the `F_k`, as the frame change
  `da = …, db = …` in terms of `dt, ds` has integer constant coefficients);
- (L∞) for every `k`: `S_k(u, v) = Σ_{j ≥ k} C(j, k) v^{j−k} F̃_j(u, v)` is divisible by `u^{ρ_k}`, where
  `F̃_j(u, v) = u^{D_g} F_j(1/u, v/u)` and `ρ_k = ⌈(|T| − ε_00 − m + k)/2⌉ − k + 2m + D_g − deg P`;

onto the `χ_T`-part `H⁰(V^sm, S^mΩ)_T`. (If `D_g < 0` the space is 0.) We write `h_T(m)` for its dimension.

*Proof.* By Lemma 2.1 every element of `H⁰(V^sm, S^mΩ)_T` is `φ_T π*θ` for a unique `θ`. Let `θ` satisfy (R0), (Rc),
(R∞). The coefficients `g_{c,k}` are constant linear combinations of the `f_k` and conversely, so (Rc) gives
`v_{L_c}(f_k) ≥ min_k(−⌊(m − k + ε_c)/2⌋) = −e_c`; with (R0) and unique factorisation in `ℂ[a, b]`, `f_k = F_k/P`
with `F_k` polynomials. Then `g_{c,k} = G_{c,k}/P` and (Rc) is (Lc). For (R∞): `a = 1/u`, `b = v/u`, so
`da = −du/u²`, `db = (u dv − v du)/u²`, and expanding `da^{m−k}db^k = u^{−2m}(−du)^{m−k}(u dv − v du)^k` gives
`h_j = (−1)^{m−j} u^{j−2m} Σ_{k ≥ j} C(k, j) v^{k−j} f_k`. Let `N ≥ max deg F_k` and `F̃_k = u^N F_k(1/u, v/u)`
(polynomials); `P(1/u, v/u) = u^{−deg P} P̃` with `P̃ = ∏(u + i + jv)^{e_c}` not divisible by `u`. So
`h_j = ±u^{j − 2m − N + deg P} S_j/P̃` and (R∞) reads `v_u(S_j) ≥ ρ_j(N)`, `ρ_j(N)` being `ρ_j` with `N` for `D_g`.
*Degree bound.* With `X = |T| − ε_00 − m`, `ρ_j(D_g) = ⌈(X + j)/2⌉ − ⌈X/2⌉ + m − j ≥ ⌊j/2⌋ + m − j ≥ 0` for
`0 ≤ j ≤ m`. If some `F_k ≠ 0` had degree `N > D_g`, take this `N`: `ρ_j(N) ≥ N − D_g ≥ 1`, so `u | S_j` for all `j`;
descending from `S_m = F̃_m`, `u | F̃_j` for all `j`; but `F̃_k(0, v)` is the top-degree part of `F_k` at `(1, v)`, not
0. So all `deg F_k ≤ D_g`, and with `N = D_g`, (R∞) is (L∞). Conversely tuples satisfying (Lc), (L∞) with
`deg F_k ≤ D_g` give `θ` satisfying (R0), (Rc), (R∞) by the same computations; Lemma 2.3 finishes. □

**Proposition 2.4′ (the same system in the chart of review r3).** Put `λ = E + 2α + 5β` (not a cell line),
`x = α/λ`, `y = β/λ`, so that all nine `L_c := l_c/λ = 1 + (i − 2)x + (j − 5)y` are affine, `φ_T = ∏_{c ∈ T} z_c / λ^{|T|/2}`
(`φ_T² = ∏_{c∈T} L_c`), `e_c = ⌊(m + ε_c)/2⌋` for all nine cells, `P = ∏_c L_c^{e_c}`, `N = deg P − m`. Then
`H⁰(V^sm, S^mΩ)_T` is isomorphic to the space of tuples `(F_0, …, F_m)` of polynomials in `x, y` of degree `≤ N`
such that
- (Lc′) for each of the nine cells, in the frame `t = L_c`, `s = y`, the coefficient of `dt^{m−k′}ds^{k′}` in
  `Σ F_k dx^{m−k}dy^k` is divisible by `L_c^{e_c − ⌊(m − k′ + ε_c)/2⌋}`;
- (L∞′) with `u = 1/x`, `v = y/x` and `F̃_k = u^N F_k(1/u, v/u)`, the coefficient `S_j` of `du^{m−j}dv^j` in
  `Σ_k F̃_k · (u²dx)^{m−k}(u²dy)^k` (`u²dx = −du`, `u²dy = u dv − v du`) is divisible by `u^{|T|/2 + N + 2m − deg P}`.

*Proof.* As for Lemma 2.3 and Proposition 2.4, with three changes, all checked by review r3 (§3.1, §3.2 of the
review). (1) The line at infinity `λ = 0` is not a cell line, so `π` is étale over its generic point and
`v_D(φ_T) = −|T|/2` there; the condition is `v_u(h_j) ≥ |T|/2` for the coefficients `h_j` of `du^{m−j}dv^j`, which is
(L∞′) after clearing `P(1/u, v/u) = u^{−deg P}P̃` (`P̃(0, v) ≠ 0`). (2) Every cell line is affine and gets the
condition of Lemma 2.3 (Rc). In this chart a uniformiser `w` along `ℓ_c` satisfies only `w² = t · (unit)`; then
`dt = w · (unit · dw + w · (…) ds)`, so the passage from the frame `dt^{m−k}ds^k` to `w^{m−k}dw^{m−k}ds^k` is triangular
with unit diagonal, and the inequalities `ε_c + 2v(g_k) + m − k ≥ 0` are again necessary and sufficient (review r3,
§3.1, row Lemma 2.3). (3) Degree bound: if `N₀ = max deg F_k > deg P − m − |T|/2`, then (L∞′) with `N = N₀` asks
`u^{m+1} | S_j`; the coefficient of `du^{m−j}dv^j` in `(−du)^{m−k}(u dv − v du)^k` is `u^j` times a polynomial in `v`,
with `±1` for `k = j`, so descending from `j = m` gives `u | F̃_k` for all `k`, contradicting `F̃_k(0, v) ≠ 0`. Hence
`deg F_k ≤ deg P − m − |T|/2 ≤ N`, and for any `N` at least the true degrees (L∞′) is exactly the condition at
infinity. □

**Theorem 2.5 (the counts).** (a) `h_T(2) = 0` for all 256 even sets `T`.
(b) `h_T(4) = 0` for all even sets `T` except the 11 sets `∅`, `{c, 00}` for the 8 cells `c ≠ 00`, `{(−1,−1),(1,1)}`
and `{(−1,1),(1,−1)}` (for which, not used: `h_∅(4) = 6`, and `h_T(4) = 1` for the ten others).

*Proof.* `orbi_affine.py` builds, for each `T`, the integer matrix of the linear conditions (Lc), (L∞) on the
coefficients of `F_0, …, F_m` (each divisibility condition says that the coefficients of `t^x s^y`, `x < r`, resp.
`u^x v^y`, `x < ρ_k`, vanish), and prints `h = (number of unknowns) − rank`. (a) `count_m2_exact.txt`: rank over `ℚ`
in exact rational arithmetic; `h = 0` for all 256 (and again in review r3's chart: `r3_m2_exact.txt`).
(b) *Exact (the proof; review r3's program).* `r3_run_all.py 4` builds, for each `T`, the matrix of the conditions
(Lc′), (L∞′) of Proposition 2.4′ over `ℚ`, clears denominators row by row and takes the rank of the integer matrix
exactly (FLINT's `fmpz_mat.rank`, through python-flint). `r3_m4_exact.txt`: `h = 0` for exactly 245 sets, `h = 6` for
`∅`, `h = 1` for the ten others listed. The rank is the same over `ℂ` as over `ℚ`, the matrix being rational.
*Second, independent proof (w3; kept).* `count_m4_modp.txt`: `orbi_affine.py` builds the matrix of (Lc), (L∞) of
Proposition 2.4 (the other chart) and takes its rank modulo the prime `p = 10⁹ + 7`. For an integer matrix `A` every
minor that vanishes over `ℚ` vanishes modulo `p`, so `rank_{𝔽_p}(A mod p) ≤ rank_ℚ(A)` and the printed `h` is `≥` the
true `h_T(4)`; a printed 0 proves `h_T(4) = 0`. It is printed for the same 245 sets, and the printed values on the 11
others are 6 and 1, as in the exact count. The same table is obtained modulo `2⁶¹ − 1` (`count_m4_modp_p2.txt`).
`r3_compare.py` (`r3_compare.txt`) checks that the exact table and both mod-p tables are equal character by character
(also for `m = 2`, and for `m = 3`, where only `T = {(±1,0),(0,±1)}` has `h = 1`). □

*Controls* (`controls.txt`, exact over `ℚ`): the two tensors of MOONSHOT_M3.md §10.4 (formulas read as data) are in
the kernels the program builds, `ω₄` (`m = 4`, `T = ∅`, numerator
`u₀⁴ − a²db⁴ − b²da⁴ − 3(a² + b²)da²db² + 4ab da db(da² + db²) + 3da²db²` over `∏_{c≠00} L_c`, `u₀ = a db − b da`)
and `ω₃` (`m = 3`, `T = {(±1, 0), (0, ±1)}`); three perturbations are not (`ω₄ + da⁴/P`, `a·ω₃`, and `ω₃`'s `θ` in the
character `{(±1, 0)}`). By Proposition 2.4 this proves that `ω₄`, `ω₃` are regular on `V^sm`; it shows that the
program does not impose conditions that true sections fail. For review r3's program, `r3_sanity.txt`: `m = 0` gives
`h = 1` for `T = ∅` only (the constants); `m = 3`, `T = {(±1,0),(0,±1)}` gives 1 (`ω₃`); `m = 4`, `T = ∅` gives 6;
and raising `N` by 2 does not change `h` in these cases. The table for `m = 3` (`count_m3_modp.txt`: only
`T = {(±1,0),(0,±1)}`, bound 1) and the `m = 2, 4` tables agree with the repository's `count_m2.txt`, `count_m3.txt`,
`count_m4.txt` (G2.md §9.2: 0; `≤ 1`; `≤ 16` = 6 + 10 · 1).

**Corollary 2.6.** `H⁰(V^sm, S²Ω) = 0` and `H⁰(Ṽ, S²Ω_Ṽ) = 0`.
*Proof.* The first is `⊕_T H⁰(V^sm, S²Ω)_T` (a finite group acting on a vector space) and Theorem 2.5 (a). `V^sm` is a
dense open subset of `Ṽ` (Lemma 1.1), and restriction of sections of the locally free sheaf `S²Ω_Ṽ` to a dense open
subset is injective. □

This is part (a) of the Theorem. It does not use `Z`.

## 3. The double cover `Z` and part (b)

For a progression `P` choose an ordering `(i_P, m_P, k_P)` of its cells with `m_P` the middle one, and put
`f_P = z_{i_P} + I z_{k_P}`, `f̄_P = z_{i_P} − I z_{k_P}` (`I = √−1`). On `V`, `f_P f̄_P = l_{i_P} + l_{k_P} =
2z_{m_P}²`. Let `F = ∏_P f_P / z_00⁸` (eight linear forms over the eighth power of one: a rational function on `V`), and
let `ψ : Z → V` be the normalisation of `V` in `ℂ(V)(√F)`. Let `R_c = π⁻¹(ℓ_c)_red = {z_c = 0}`.

**Lemma 3.1 (G1B_NOTE's Lemma G1-Z, re-derived).** (a) `div F` is even, and `ψ` is finite étale of degree 2 over
`V^sm`. (b) Over each node `x`, `Z` has one point `y_x`, `Z` is smooth there, and `Ô_{Z,y_x} = ℂ[[ξ₁, ξ₂]]` with
`Ô_{V,x} = ℂ[[ξ₁, ξ₂]]^{ev}` (even power series) and `ι` acting by `ξ ↦ −ξ`. (c) `F` is not a square in `ℂ(V)`, so `Z` is an irreducible smooth projective
surface, `ψ` is the quotient by an involution `ι` (`√F ↦ −√F`), branched exactly at the 256 points `y_x`.

*Proof.* (a) Every component `D` of `R_m` has `v_D(z_m) = 1` (Lemma 2.2 (ii), (iii): `v_D(l_m) = 2`), so `f_P f̄_P`
(as sections of `O(2)`) vanishes to order 2 along each component of `R_{m_P}` and nowhere else. On `D`, `z_{i_P}` does not
vanish identically (`D` lies over `ℓ_{m_P}`, not over `ℓ_{i_P}`), and `f_P + f̄_P = 2z_{i_P}`, so at most one of
`f_P, f̄_P` vanishes along `D`, and that one to order exactly 2. Hence `div f_P = 2R_P⁻` with `R_P⁻` a union of components
of `R_{m_P}`, `div z_00 = R_00`, and `div F = 2(Σ_P R_P⁻ − 4R_00)`. On the smooth `V^sm` every Weil divisor is Cartier,
so locally `F = e · h²` with `e` a unit; the normalisation of a regular local ring `O` in `Frac(O)(√e)` is `O[√e]`,
étale over `O` (`2, e` units).
(b) Let `x` lie over the triple point of `P = (i, m, k)`. Put `X = z_i + Iz_k = f_P`, `Y = z_i − Iz_k`; the germ of `V`
is `ℂ{X, Y, z_m}/(XY − 2z_m²)` (Lemma 1.1), and `X ↦ 2ξ₁²`, `Y ↦ 2ξ₂²`, `z_m ↦ √2 ξ₁ξ₂` identifies it with
`ℂ{ξ₁, ξ₂}^{ev}`, the even power series (`ℂ{ξ₁², ξ₂², ξ₁ξ₂} ≅ ℂ{A, B, W}/(AB − W²)`). Dehomogenise by a coordinate
`z_e` with `z_e(x) ≠ 0`. The factors of `F`: `f_P = 2ξ₁²`. For `Q ≠ P`: if `m_Q ∉ P`, `z_{m_Q}(x) ≠ 0`, so `f_Q f̄_Q`
is a unit and `f_Q` is a unit — also when an outer cell of `Q` lies in `P`, `f_Q` is then still an even function,
because `z_i, z_k, z_m` are even: `z_i = ξ₁² + ξ₂²`, `z_k = (ξ₁² − ξ₂²)/I`, `z_m = √2 ξ₁ξ₂` (review r3, G7); if `m_Q ∈ P`, then the outer cells of `Q` are not in `P` (two progressions share at most
one cell), so `z_{i_Q}(x) ≠ 0`, `f_Q + f̄_Q = 2z_{i_Q}` is a unit, one of `f_Q, f̄_Q` is a unit, and `f_Q` is a unit or
`2z_{m_Q}²/f̄_Q` with `f̄_Q` a unit and `z_{m_Q} ∈ {z_i, z_m, z_k}`. `z_00` is a unit unless `00 ∈ P`, and then
`00 = m`. All these functions are in `ℂ{ξ}^{ev}`. So `F = ξ₁² · e · h²` with `e` an even unit and `h` a quotient of
even functions. `√e` is even (the square root with value `√e(0)` at 0 is unique, and `ξ ↦ √e(−ξ)` is another one), so
`√F = ξ₁ √e h` is odd. Hence `Frac(ℂ{ξ}^{ev})(√F) = Frac(ℂ{ξ}^{ev})(ξ₁) = Frac(ℂ{ξ})` (`ξ₂ = ξ₁ξ₂/ξ₁`), and the
normalisation of `ℂ{ξ}^{ev}` in it is `ℂ{ξ}` (integral over `ℂ{ξ}^{ev}`, and normal). All of this holds verbatim
with formal power series `ℂ[[ξ]]` in place of `ℂ{ξ}`, and `Ô_{V,x} = ℂ[[X, Y, z_m]]/(XY − 2z_m²) = ℂ[[ξ]]^{ev}`.
*Passing from the completion to `Z` (precise form; review r3, G5).* Let `O = O_{V,x}`, `K = ℂ(V)`, `L = K(√F)`, and
`O′` the integral closure of `O` in `L` (the semi-local ring of `Z` over `x`). `O` is excellent (a localisation of a
finitely generated `ℂ`-algebra), `O′` is finite over `O` (Z is the normalisation of `V` in `L`) and excellent, and
normal. (1) `Ô ⊗_O O′ ≅ ∏_{y ↦ x} Ô′_y`, the product of the completions of `O′` at its maximal ideals, i.e. at the
points of `Z` over `x` (`O′` is finite over `O`, so `Ô ⊗_O O′` is the `m_O`-adic completion of `O′`, cf. Matsumura,
*Commutative Ring Theory*, Thm. 8.7; `m_O O′` is primary to the Jacobson radical of the semi-local `O′`, and the
completion of a semi-local ring is the product of its local completions, cf. ibid. Thm. 8.15). (2) Each `Ô′_y` is a normal
domain, because the completion of an excellent normal local ring is normal (EGA IV₂, Scholie 7.8.3 (v); Matsumura,
§32–§33). (3) `Ô ⊗_O O′` is torsion free over `Ô` (`O′` embeds in a free `O`-module and `Ô` is flat over `O`), and
`(Ô ⊗_O O′) ⊗_Ô Frac(Ô) = L ⊗_K Frac(Ô) = Frac(Ô)[T]/(T² − F)`, which is the field `Frac(Ô)(√F) = Frac(ℂ[[ξ]])` because
the square roots `±ξ₁√e h` of `F` are odd, hence not in `Frac(ℂ[[ξ]]^{ev})`. So `Ô ⊗_O O′` embeds in a field: it is a
domain, hence has one factor in (1), i.e. there is one point `y_x` over `x`; and it is a normal domain, finite over
`Ô = ℂ[[ξ]]^{ev}`, with fraction field `Frac(ℂ[[ξ]])`, so it is the integral closure of `ℂ[[ξ]]^{ev}` there, namely
`ℂ[[ξ]]`. Thus `Ô_{Z,y_x} ≅ ℂ[[ξ₁, ξ₂]]` is regular, so `O_{Z,y_x}` is regular (a Noetherian local ring and its
completion have the same dimension and the same `dim_k m/m²`), and the non-trivial `Ô`-automorphism `ι` of `ℂ[[ξ]]` is `ξ ↦ −ξ`.
(c) `√F` is odd at a node, so it is not in `Frac(ℂ{ξ}^{ev}) ⊃ ℂ(V)`; so `ℂ(V)(√F)` is a field of degree 2 and `Z` is
irreducible. It is normal, finite over the projective `V`, smooth by (a), (b). □

**Lemma 3.2 (the group `H`).** For each cell `c` put `s_c = ∏_{P : c ∈ {i_P, k_P}} κ_{P,c} √2 z_{m_P}/f_P` with
`κ_{P,c} = I` if `c = i_P` and `1` if `c = k_P`. Then `σ_c*F = s_c² F`, so `σ_c` lifts to the automorphism
`σ̃_c` of `ℂ(Z) = ℂ(V)(w)`, `w² = F`, with `σ̃_c|ℂ(V) = σ_c*` and `σ̃_c(w) = s_c w`. Let `H` be the group generated by
the `σ̃_c` and `ι`. Then `H` acts on `Z`, `|H| = 2⁹`, `H/⟨ι⟩ = G`, and
`[σ̃_a, σ̃_b] = ι` iff `a ≠ b` lie on a common progression, `= 1` otherwise. Consequently `[H, H] = Z(H) = ⟨ι⟩`: `H` is
extraspecial of order `2^{1+8}`.

*Proof.* `σ_c` fixes `z_00` and the `f_P` with `c ∉ {i_P, k_P}`. If `c = k_P`, `σ_c f_P = f̄_P = 2z_{m_P}²/f_P`, ratio
`(√2 z_{m_P}/f_P)²`; if `c = i_P`, `σ_c f_P = −f̄_P`, ratio `(I√2 z_{m_P}/f_P)²`. So `σ_c*F/F = s_c²`, and `σ̃_c` is a
well-defined field automorphism. It maps `O_V` to itself (as `σ_c` does), hence the integral closure of `O_V` in `ℂ(Z)`
to itself: `H` acts on `Z`, compatibly with `G` on `V`. An automorphism of `ℂ(Z)` that is the identity on `ℂ(V)` is 1
or `ι`; every element of `G` is a product of `σ_c`; so `H → G` is onto with kernel `⟨ι⟩`, `|H| = 2⁹`.
Commutators: `σ̃_aσ̃_b(w) = σ_a*(s_b) s_a w` and `σ̃_bσ̃_a(w) = σ_b*(s_a) s_b w`; both composites restrict to
`σ_aσ_b = σ_bσ_a` on `ℂ(V)`, so they differ by `ι^ε` with `(−1)^ε = R(a, b) := [σ_a*(s_b)/s_b] / [σ_b*(s_a)/s_a]`.
For `a ≠ b` and a factor `g = κ√2 z_{m_P}/f_P` of `s_b` (`b` outer in `P`): `σ_a*g/g = 1` if `a ∉ P`; `−1` if
`a = m_P`; and `f_P/σ_a*(f_P) = δ_a f_P²/(2z_{m_P}²)` if `a` is the other outer cell, `δ_a = +1` if `a = k_P`, `−1` if
`a = i_P`. Two cells share at most one progression. If `a, b` are not collinear, `R = 1`. If `a = m_P`, `b` outer:
`σ_a*(s_b)/s_b = −1` and `σ_b*(s_a)/s_a = 1` (`s_a` has no factor from `P`, and its other factors do not involve `b`),
`R = −1`; symmetrically if `b = m_P`. If `a, b` are the two outer cells of `P`: `R = δ_a/δ_b = −1`. So
`[σ̃_a, σ̃_b] = ι^{B(a,b)}`, `B(a, b) = 1` iff `a ≠ b` collinear. As `H/⟨ι⟩` is abelian, `[H, H] ⊂ ⟨ι⟩` is central,
the commutator is bimultiplicative, and `[h, h']` is `ι^{B(ā, b̄)}` for the images `ā, b̄ ∈ 𝔽₂⁹` of `h, h'` (well defined
on `G = 𝔽₂⁹/⟨𝟙⟩` because `𝟙` is in the radical of `B`). `commutator.py` Part 1 checks exactly over `𝔽₂`: `B` is
alternating, its radical is `{0, 𝟙}` (rank 8). (By hand: every cell is collinear with an even number of others — 8, 6
or 4 — so `𝟙` is in the radical.) So `B` is non-degenerate on `G`, `Z(H) = ⟨ι⟩`, and `[H, H] = ⟨ι⟩` since `B ≠ 0`. □

(`commutator.py` Part 2 also evaluates `F` and the `s_c` at 20 random points of `V(𝔽_p)` and confirms
`σ_c*F = s_c²F` and the 81 commutator signs: a numerical sanity check of the hand computation, not an input.)

**Lemma 3.3 (representations of `H`).** `H` has 257 conjugacy classes and 257 irreducible complex representations:
the 256 characters of `G = H/⟨ι⟩` (on which `ι` acts by `+1`) and one `ρ` of dimension 16, on which `ι` acts by `−1`.
The character of `ρ` is `16` at 1, `−16` at `ι`, 0 elsewhere; so the character of `ρ ⊗ ρ` is 256 at `1` and at `ι`
and 0 elsewhere, i.e. `ρ ⊗ ρ` is the regular representation of `G` (each of its 256 characters once). Every
representation of `H` on which `ι` acts by `−1` is a sum of copies of `ρ`.

*Proof.* For `h ∉ Z(H)` there is `h'` with `[h', h] = ι`, so the class of `h` is `{h, hι}` (it is contained in
`h[H, H]`); with the two central classes: `2 + (2⁹ − 2)/2 = 257` classes. Linear characters: `|H/[H, H]| = 256`, all
trivial on `ι`. The remaining irreducible `ρ` has `dim² = 2⁹ − 256`, `dim ρ = 16`. `ι` acts on `ρ` by a scalar `±1`
(Schur, `ι² = 1`), not `+1` (else `ρ` would be a representation of the abelian `G`), so by `−1`: `χ_ρ(ι) = −16`. For
`h ∉ Z(H)`, `h` and `hι` are conjugate, so `χ_ρ(h) = χ_ρ(hι) = −χ_ρ(h)`, i.e. 0. Then `χ_ρ²` is as stated; `ι` acts
trivially on `ρ ⊗ ρ`, which is a representation of `G` with character `256 · δ_1`, the regular one. A representation
on which `ι` acts by `−1` has no constituent on which `ι` acts by `+1`. □

**Proposition 3.4 (`ι`-invariant differentials; the analogue of `lem:ram`'s use in G2.md).** For every `m`,
restriction to `Z° = ψ⁻¹(V^sm)` and descent give an isomorphism `H⁰(Z, S^mΩ_Z)^ι ≅ H⁰(V^sm, S^mΩ_V)`, equivariant for
`G = H/⟨ι⟩`. Combined with Proposition 2.4: the `ι`-invariant symmetric `m`-differentials of `Z` are, character by
character, the `φ_T π*θ` with the conditions (Lc), (L∞).

*Proof.* `Z ∖ Z°` is the 256 points `y_x`; `Z` is smooth, so restriction `H⁰(Z, S^mΩ) → H⁰(Z°, S^mΩ)` is an
isomorphism (Hartogs for a locally free sheaf, codimension 2). `ψ : Z° → V^sm` is finite étale with group `⟨ι⟩`, so
`Ω_{Z°} = ψ*Ω_{V^sm}` and `(ψ_*ψ*E)^ι = E ⊗ (ψ_*O_{Z°})^ι = E` for `E = S^mΩ_{V^sm}`: `H⁰(Z°, S^mΩ)^ι = H⁰(V^sm,
S^mΩ)`. Both maps commute with `H`, which acts on `V^sm` through `G`. □

**Theorem 3.5 (part (b)).** `H⁰(Z, S²Ω_Z) = 0`.

*Proof.* Let `A = H⁰(Z, S²Ω_Z) = A⁺ ⊕ A⁻`, the `ι`-eigenspaces (`ι` is central, so both are `H`-stable). By
Proposition 3.4 and Corollary 2.6, `A⁺ ≅ H⁰(V^sm, S²Ω) = 0`. Suppose `A⁻ ≠ 0`. By Lemma 3.3 it contains an
`H`-submodule `W ≅ ρ`, `dim W = 16`. Multiplication in the symmetric algebra gives an `H`-equivariant map
`μ : S²W → H⁰(Z, S⁴Ω_Z)`, with image in the `ι`-invariants (`ι` acts by `(−1)²`), which by Proposition 3.4 is
`≅ H⁰(V^sm, S⁴Ω) = ⊕_T H⁰(V^sm, S⁴Ω)_T` as a `G`-module. `S²W ⊂ W ⊗ W ≅ ρ ⊗ ρ`, the regular representation of `G`
(Lemma 3.3), so each `χ_T`-isotypic part `(S²W)_T` has dimension `≤ 1`, and `μ` maps it into `H⁰(V^sm, S⁴Ω)_T`, which is 0
for the 245 sets of Theorem 2.5 (b). So `dim μ(S²W) ≤ 11`. Choose a basis `e_1, …, e_N` of `μ(S²W)`, `N ≤ 11`, and
write `μ(w·w) = Σ_n q_n(w) e_n`; the `q_n` are quadratic forms on `W ≅ ℂ¹⁶`. `N ≤ 11 < 16` forms have a common zero
`w ≠ 0` (in `ℙ¹⁵` each hypersurface lowers the dimension by at most one: the common zero set has dimension
`≥ 15 − 11 = 4`). Then `w ≠ 0` and `w² = 0` in `H⁰(Z, S⁴Ω_Z)`. At the generic point of the integral surface `Z`,
`S^•Ω` is the polynomial ring `ℂ(Z)[dx, dy]` (`dx, dy` a basis of `Ω_{ℂ(Z)/ℂ}`), a domain, and a non-zero section of a
locally free sheaf on an integral scheme is non-zero there. Contradiction; so `A⁻ = 0`. □

**Remark 3.6 (G2.md's route from `Z` to `Ṽ`).** G2.md deduces `H⁰(Ṽ, S²Ω) = 0` from (b) through `Z'` (the blow-up of
`Z` at the 256 points, a double cover of `Ṽ` branched along the exceptional curves). That route is correct: pull-back
along the finite, generically étale `Z' → Ṽ` is injective on symmetric differentials (it is injective at the generic
point), and `H⁰(Z', S^mΩ) = H⁰(Z, S^mΩ)` (birational invariance for a blow-up `σ : Z' → Z` of points: restriction to
`Z' ∖ exceptional = Z ∖ points` is injective, `H⁰(Z ∖ points) = H⁰(Z)` by Hartogs, and `σ*` gives the inverse). Part (a)
gives the statement for `Ṽ` more directly, without `Z`.

## 4. The programs

`orbi_affine.py` (Proposition 2.4 → integer matrices; ranks exact over `ℚ` with `--exact`, else modulo a prime, checked
prime by a deterministic Miller–Rabin test; 4 worker processes). Frame change for (Lc): if `j ≠ 0`, `s = a`,
`b = j(t − 1 − is)`, `da = ds`, `db = j(dt − i ds)`; if `j = 0`, `a = i(t − 1)`, `b = s`, `da = i dt`, `db = ds`. For
(L∞), the monomial `a^p b^q` of `F_j` contributes `u^{D_g − p − q} v^{q + j − k}` to `S_k` with weight `C(j, k)`.
`commutator.py` (Lemma 3.2: Part 1 exact over `𝔽₂`; Part 2 a numerical check modulo `10⁹ + 9`).

From review r3 (copied from `reviews/r3/scripts/` with credit; `r3_indep_hT.py` byte-identical to the review's
`indep_hT.py`; in `r3_run_all.py`, `r3_sanity.py`, `r3_compare.py` only the import and file paths were changed to this
folder, as their header lines say): `r3_indep_hT.py` (Proposition 2.4′ → rational matrices; frames and the expansion
at infinity by multiplying 1-forms with polynomial coefficients; ranks exact with python-flint's `fmpz_mat.rank`);
`r3_run_all.py m` (all 256 characters, 3 worker processes); `r3_sanity.py`; `r3_compare.py` (character-by-character
comparison with `count_m2_exact.txt`, `count_m3_modp.txt`, `count_m4_modp.txt`, `count_m4_modp_p2.txt`). They need
python-flint (0.9.0 here) besides the standard library. Commands (from `w3/thm96/`, rerun on 5 December 2026; the
outputs end with the timing lines): `(time python3 -I r3_run_all.py M) > r3_mM_exact.txt 2>&1` for `M = 2, 3, 4`;
`(time python3 -I r3_sanity.py) > r3_sanity.txt 2>&1`; `python3 -I r3_compare.py > r3_compare.txt`.

## 5. Step → how checked

| Step | How checked |
|---|---|
| Lemma 1.1 (nodes, `V^sm`) | hand proof (as G1B_NOTE §1.2) |
| Lemma 2.1 (character decomposition) | hand proof (Kummer theory) |
| Lemma 2.2 (uniformisers, frames, `v_D(φ_T)`) | hand proof |
| Lemma 2.3 (local conditions, iff) | hand proof |
| Proposition 2.4 (linear system, degree bound) | hand proof; implementation `orbi_affine.py`, controls `controls.txt` (2 positive, 3 negative, exact) |
| Proposition 2.4′ (the system in review r3's chart) | hand proof (changes to 2.3/2.4, as checked in review r3 §3.1–3.2); implementation `r3_indep_hT.py` (review r3), sanity checks `r3_sanity.txt` |
| Theorem 2.5 (a), `h_T(2) = 0`, all 256 `T` | `orbi_affine.py 2 --exact` (`count_m2_exact.txt`, exact over `ℚ`, 4 s); also modulo `10⁹ + 7`; also exact in review r3's chart (`r3_m2_exact.txt`) |
| Theorem 2.5 (b), `h_T(4) = 0` for 245 `T` | **exact over `ℚ`:** `r3_run_all.py 4` (review r3's program, `r3_m4_exact.txt`); **independently, upper bounds:** `orbi_affine.py 4` (`count_m4_modp.txt`, modulo `10⁹ + 7`); again modulo `2⁶¹ − 1` (`count_m4_modp_p2.txt`); all three tables equal character by character (`r3_compare.txt`) |
| Corollary 2.6 (`Ṽ`) | hand proof |
| Lemma 3.1 (`Z` smooth, étale over `V^sm`, branched at the nodes) | hand proof (re-derivation of G1B_NOTE §2 (a)–(c)); passage from the completion made precise after review r3 (G5) |
| Lemma 3.2 (`H` extraspecial) | hand computation of the commutators; `commutator.py` Part 1 (exact, rank of `B` over `𝔽₂`); Part 2 numerical sanity check |
| Lemma 3.3 (`ρ`, `ρ ⊗ ρ` regular) | hand proof (character theory) |
| Proposition 3.4 (`ι`-invariants = `H⁰(V^sm, ·)`) | hand proof |
| Theorem 3.5 (anti-invariant part 0) | hand proof from 2.5 (b), 3.3, 3.4 |
| Lemma A.1 (the arrangement) | hand proof (copy of `../low_degree/PROOF.md` Lemma 1.1) |
| Agreement with the repository's counts (`m = 2, 3, 4`) | comparison of `count_m*.txt` here with `experiments/genus2/q5/count_m2.txt`, `count_m3.txt`, `count_m4.txt` |

## 6. What it rests on

No theorem of another author specific to this problem: not Miyaoka's Remark G, not the M3-12 paper (its `lem:ram` is
replaced by Lemma 2.3 and Proposition 3.4), not G1C's Lemma G1-Z (re-derived as Lemma 3.1). Standard facts used as
such: Kummer theory; algebraic Hartogs for locally free sheaves on normal varieties; `Ω` of an étale morphism and étale
descent for a free `ℤ/2`-action; for Lemma 3.1 (b): completion of a finite module over a Noetherian local ring and of
a semi-local ring (Matsumura, *Commutative Ring Theory*, Thms. 8.7, 8.15), and normality of the completion of an
excellent normal local ring (EGA IV₂ 7.8.3 (v); Matsumura §32–§33); character theory of finite groups (Schur's lemma,
`Σ dim² = |H|`, number of irreducibles = number of classes); the projective dimension theorem; the correctness of
FLINT's exact integer rank (`fmpz_mat.rank`, through python-flint) for the exact `m = 4` count. Only for the second,
independent proof of Theorem 2.5 (b): `rank_{𝔽_p} ≤ rank_ℚ` for integer matrices.

Not done here: twists by the non-trivial characters of `π₁(Z)` (as in G2.md, not covered); `h_T(4)` for the 11
remaining characters is now known exactly from review r3's count (6 for `∅`, 1 for the ten others) but is not used;
the repository's `orbi_count.py` was not run (the comparison uses its committed outputs).

## Appendix A. The arrangement (copied from `../low_degree/PROOF.md`, Lemma 1.1; review r3, G8)

Notation as in §1 (`l_c = E + iα + jβ`).

**Lemma A.1 (the arrangement; = `../low_degree/PROOF.md` Lemma 1.1).** (a) The nine cell lines are distinct. Three of them are concurrent iff their cells
form a progression; no four are concurrent. For a progression `(a, m, b)` with middle cell `m`,
`l_a + l_b = 2 l_m`. (b) Hence the points where two or more cell lines meet are the 8 *triple points* (one per
progression) and `36 − 8·3 = 12` *double points*: 20 *special points*. (c) Two distinct cells lie on at most one
common progression, and at most 7 (in fact 6) of the 8 progressions pass through one of two given cells, so one
progression avoids both; so any 7 cells contain a progression (the two cells outside them are avoided by some
progression).

*Proof.* `l_c` corresponds to the point `(1, i, j)` of the dual plane. Three lines are concurrent iff the three
points are collinear, i.e. iff the three cells are collinear in the affine plane `ℝ²`. The lines of `ℝ²` with three
points of `{−1, 0, 1}²` are the eight progressions (a line with three grid points has a direction `(1, 0)`, `(0, 1)`,
`(1, ±1)` and passes through the middle point of the three), and no line has four. For a progression the middle cell
is the average of the outer ones, so `(1, a) + (1, b) = 2(1, m)`. (c) Two points determine a line. The centre lies on
4 progressions, a cell `(±1, ±1)` on 3, a cell `(±1, 0)`, `(0, ±1)` on 2; so two distinct cells lie on at most
`4 + 3 = 7` of the 8 progressions (in fact at most 6, since two cells lying on 4 + 3 or 3 + 3 progressions share
one: the centre lies on a common progression with every cell, and two cells `(±1, ±1)` that are not opposite share an
edge row or column, opposite ones a diagonal), and a progression through neither of them lies in the other 7 cells. □
