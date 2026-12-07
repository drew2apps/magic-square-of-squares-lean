Written with Claude (an AI model) for this project. A draft referee packet (run 18, 30 November 2026); nothing has
been sent to anyone. Every argument and computation below was produced and checked by AI models only.

# Referee packet: the rational curves on the resolved surface of 3×3 magic squares of squares (M3-12)

Repository paths are relative to the root. `R16/` abbreviates `experiments/curves_on_the_surface/round16_moonshot/`.
The source write-up is `R16/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10 (kept as delivered) with its erratum
`R16/moonshot_m3_bombieri_lang/ERRATUM_M3.md`; the reviews are `R16/moonshot_m3_check/REVIEW_M3.md` ("m3check"),
`reviews/review_m3v.md` ("m3v"), `reviews/review_m3p.md` (prior art, with p18's addendum). Status: tier C in
`LEDGER.md` (a written proof whose computational steps were recomputed exactly by two AI agents other than its
author); not yet peer-reviewed.

*Added in release 0.8.2 (run 19, i19, an AI model):* the paper written from this proof is posted
on aiXiv as aiXiv:2612.00004v1, <https://aixiv.online/abs/2612.00004> (not peer reviewed; its numbering differs from this packet's; a later version, with different numbering, is `papers/rational-curves/` (release 0.9.1), posted on aiXiv as aiXiv:2612.00004v2 on 7 December 2026). Some of its algebra
and finite computations are kernel-checked in Lean (`LEDGER.md`, section "Round 16", the row on M3-12's Lean check, in
the wording of the review REFK13); the geometry is not, and the theorem stays tier C.

*Added in release 0.8.3 (run 20, i20, an AI model):* a second Lean pass (build agent K14, review
REFK14) checks more of that algebra: `LEDGER.md`, section "Round 16", the row "The second Lean check of M3-12's algebra",
in the wording of the review REFK14; the charts, uniformisers, Kummer theory, Riemann–Hurwitz and the deductions are not
formalised, and the theorem stays tier C. For curves of genus 1 on the same surface see `experiments/curves_on_the_surface/genus1_bound/`
(tier D).

## 1. The statement

**Surface.** Index the cells of a 3×3 square by `(i, j) ∈ {−1, 0, 1}²` and write every 3×3 magic square (rows,
columns and both diagonals with one sum) in Lucas' form: the cell `(i, j)` holds `ℓ_ij = E + iα + jβ`. The corners
of the square are the cells `(±1, 0), (0, ±1)`, the edge cells `(±1, ±1)`, the centre `(0, 0)`. Let

> `V = {[z] ∈ ℙ⁸ : z_ij² = ℓ_ij(E, α, β) for some (E : α : β)}`,

the complete intersection of the six quadrics expressing that `(z_ij²)` lies in the 3-dimensional space of magic
squares. This is the surface `V` of Auel–Singer (arXiv:2609.09351) and `X_ms` of Bruin–Thomas–Várilly-Alvarado
(Algebra Number Theory 16 (2022), Thm 1.5). `π : V → ℙ² = {(E : α : β)}` is the quotient by the sign changes
`(ℤ/2)⁹/±1 = (ℤ/2)⁸`, branched along the nine **cell lines** `ℓ_ij = 0`. `V` has exactly 256 singular points, all
ordinary double points; `Ṽ` denotes the blow-up of these 256 points (the minimal resolution; a minimal surface of
general type with `q = 0`, `p_g = 111`, `K² = 576`, `c₂ = 768`, Auel–Singer as read).

**Theorem (M3-12).** Over `ℂ` (equivalently over any algebraically closed field of characteristic 0), the
irreducible curves `C ⊂ Ṽ` of geometric genus 0 are exactly

1. the 256 exceptional curves of `Ṽ → V`, and
2. the strict transforms of the 128 conics of `V ⊂ ℙ⁸` lying over the lines `α = 0` and `β = 0` of `ℙ²`
   (64 over each; their points are the squares with entries `E − β, E, E + β`, resp. `E − α, E, E + α`, each three
   times; Auel–Singer's family `Z₃`).

"Geometric genus 0" = the normalisation of `C` is `ℙ¹`. No hypothesis beyond characteristic 0.

**Corollaries (proved from the theorem).** (a) Every 3×3 magic square of squares with entries in `ℂ(s)` (up to a
common factor) is constant or one of the two degenerate families of (2); there is no non-constant rational or
polynomial family of magic squares of nine distinct squares over a field of characteristic 0 (that is, no
non-constant rational map `ℙ¹ → V`; families are taken up to a common factor: `z_c = s·a_c` with `a_c²` the Lo Shu
square is a non-constant family over `ℚ(√2, √3, √5, √7)(s)` but a constant point of `V`; wording of run 18, i18,
after a hostile referee of the M3-12 note). (b) The 128 conics
are all the conics on `V` (Auel–Singer's Remark A.2; proved earlier by another route, §5).

## 2. The proof, in the order a referee would check it

### 2.1 The cover and its singularities

The nine linear forms satisfy six independent linear relations, so `V` is the stated intersection of six
quadrics and `π` is the quotient by the sign changes. The cell lines meet in 20 points: 12 on exactly two lines,
8 on exactly three, none on four; the 8 triple points correspond to the 8 lines of the 3×3 grid of indices
(three cells in arithmetic progression). Jacobian criterion: `V` is smooth except over the triple points, where
the middle cell of the progression is the mean of the outer two and `V` is locally `z_m² = (z₁² + z₂²)/2`, an
`A₁` point; `8 × 2⁶ / 2 = 256` nodes. `V` is normal (a complete intersection with isolated singularities), hence
equal to the normalisation of `ℙ²` in the function field of the cover. Checks: m3check `ck1_plane_model.py`; m3v
(restatement in `review_m3v.md`, item 1); Auel–Singer (256 nodes, invariants). Characters of the cover are the
even subsets `T` of the nine lines (eigenfunction `√(∏_T ℓ)` up to a power of a linear form).

### 2.2 The local criterion (only the "if" at the nodes)

Let `η = Σ_k c_k (df)^k (ds)^(m−k)` be a rational symmetric `m`-differential on `ℙ²` near a general point of a cell
line `f = 0` (`s` transversal). For the trivial character, `π*η` is regular over that point **iff**
`ord_f c_k ≥ −⌊k/2⌋` for all `k` (with `w² = f`, `df = 2w dw`); for a character containing the line, `−⌊(k+1)/2⌋`.
Changing `s` moves terms only to higher `k`, so the condition is coordinate-free. Over the 12 double points `V` is
smooth and regularity extends (Hartogs for the locally free `S^mΩ_Ṽ`). (`MOONSHOT_M3.md` §10.1 (2), (3); re-derived
by m3check and m3v.)

At a node: write the cone as `ℂ²_ξ/±1`, so that `A, B` (two of the three lines through the triple point, divided
by a linear form not vanishing there) are quartic forms in `ξ`. If the expansion of `η·√(∏_T ℓ)` in `(A, B)` starts
in homogeneous degree `δ` (half-integral when `T` contains lines through the point), its pull-back to `ℂ²_ξ` starts
in degree `ν = 4δ + 3m`; on the blow-up (`ζ = ξ₁`, `h = ξ₂/ξ₁`, `z = ζ²` an equation of the exceptional curve) a
term of degree `ν` becomes `z^((ν+2l−m)/2) dz^(m−l) dh^l`, so `ν ≥ m` implies regularity along the exceptional
curve. **Only this "if" is used.** The converse
stated in §10.1 (4) is false (`ERRATUM_M3.md`; m3v's example `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁²`, `ν = 1 < m = 3`, regular).
For `ω₄` the regularity at the nodes is in any case checked directly in a chart of the resolution (2.3).

### 2.3 The differential `ω₄` and its regularity on `Ṽ`

In the chart `E = 1`, `a = α/E`, `b = β/E`, with `u₀ = a db − b da` and `D = ∏` of the eight non-central cells
`= (1−a²)(1−b²)(1−(a−b)²)(1−(a+b)²)`:

    ω₄ = [ u₀⁴ − a² db⁴ − b² da⁴ − 3(a²+b²) da² db² + 4ab da db (da² + db²) + 3 da² db² ] / D.

Homogeneously (m3v), with `w = x × dx`, `x = (E, α, β)`: `ω₄ = Ñ / (E² ∏₈ ℓ)`,
`Ñ = E²w₀⁴ − α²w₁⁴ − β²w₂⁴ − 3(α²+β²)w₁²w₂² − 4αβ w₁w₂(w₁²+w₂²) + 3E²w₁²w₂²` (degree 10 over degree 10, a rational
section of `S⁴Ω_{ℙ²}`, trivial character). It was found by linear algebra as the element, unique up to a scalar, of
the 6-dimensional space `H₄` (tensors regular on the smooth locus) with `ν ≥ 4` at every node; m3v and p18 found
the same line with the exact criterion. The proof needs only the formula.

Claims to check: (i) along each of the nine lines (including the centre line `E = 0`, the line at infinity of the
chart) the pole orders of the coefficients satisfy 2.2; m3v's orders of the coefficients of `dw^(4−k) ds^k`
upstairs are `[2,1,0,1,0]` (eight lines) and `[2,1,2,1,0]` (centre): all ≥ 0; (ii) regular over the 12 double
points; (iii) at each of the 8 triple points, in the resolution chart `z_a = t`, `z_b = ts` (`A = t²`,
`B = t²s²`, `t = 0` the exceptional curve), the coefficients of `dt^(4−k) ds^k` have `t`-orders exactly
`0, 1, 2, 3, 4`: regular, and not identically 0 on the exceptional curve. One chart per triple point suffices: the
32 nodes over it are permuted by the deck group, under which `ω₄` is invariant. Points of `Ṽ` not yet covered are
finitely many (Hartogs). Hence **`ω₄ ∈ H⁰(Ṽ, S⁴Ω_Ṽ)`**. Consistency check: on the centre line (`c = β/α`)
`ω₄ = dc⁴ / (c²(c²−1)²)`, the fourth power of the invariant differential of `y² = c(c² − 1)`, as it must be on the
16 curves of genus 1 over `E = 0`.

### 2.4 Rational curves are integral curves of the web of `ω₄`

Let `C ⊂ Ṽ` be irreducible of geometric genus 0, `ν : ℙ¹ → C` its normalisation. Then `ν*ω₄ ∈ H⁰(ℙ¹, (Ω_{ℙ¹})^{⊗4})
= H⁰(ℙ¹, O(−8)) = 0`. If `C` is not exceptional, its image `Γ = π(C) ⊂ ℙ²` is a curve (`π` is finite).

- If `Γ` is a cell line, `C` is a component of the strict transform of its preimage, of genus 17 (corner cell),
  5 (edge cell) or 1 (centre) (2.6): impossible.
- Otherwise `π` is étale over a general point of `Γ`, so `ω₄` restricted to `Γ` vanishes: writing `Q(a, b; da, db)`
  for the numerator, **`Q(γ; γ′) = 0` at general points of `Γ`** (`γ` a local parametrisation). `Γ` is an integral
  curve of the 4-web `Q = 0`.

### 2.5 Integration of the web: the complete list of integral curves

Put `db = p da` and `u = ap − b` (the tangent line is `b = pa − u`). Identically

    Q(a, ap − u; 1, p) = 2apu(p² − 1) + (u² − 1)(u² − 3p²).

*Lines.* `b = p₀a − u₀` is a leaf iff `p₀u₀(p₀² − 1) = 0` and `(u₀² − 1)(u₀² − 3p₀²) = 0`; `a = a₀` iff
`a₀²(a₀² − 1) = 0`; the line at infinity is the centre line. Over `ℚ̄` exactly 15 lines: the nine cell lines,
`α = 0`, `β = 0`, and `a ± b = ±√3`.

*Curves that are not lines.* With `C(p, u) = p(p² − u²)/(u² − 1)` one has the identity
**`C_p + a·C_u = −Q(a, ap − u; 1, p)/(u² − 1)²`** (m3check's form of the argument, fix F2). On an arc
`b = b(a)` of `Γ`, `du/da = a·p′`, so `dC/da = p′(C_p + aC_u) = 0`. (If `u² ≡ 1` on `Γ`, all tangent lines pass
through `(0, ±1)` and `Γ` is a line.) So `C` is constant on `Γ`, and the dual curve `Γ^∨` lies in one member of the
pencil of plane cubics **`u²(p + C) = p³ + C`** (homogeneously `u²(p + Cz) = p³ + Cz³`), whose nine base points
are the points dual to the nine cell lines. This uses only `Q(γ; γ′) = 0` on `Γ`: envelopes, singular solutions
and curves inside the discriminant are covered. (m3v derives the same first integral from a Riccati equation in
`U = u²` with the particular solution `U = 1`.)

*The pencil.* Singular members exactly at `C ∈ {0, ∞, 1, −1}`: `C = 0, ∞` three concurrent lines; `C = ±1` the
line `p = ∓1` and the conic `u² = p² ∓ p + 1`, meeting in two points. Independent count: the Euler numbers of the
singular fibres of the rational elliptic surface sum to `4 + 4 + 2 + 2 = 12`, so there is no other singular
member. Since `Γ` is not a line, `Γ^∨` is an irreducible curve, not a line, hence either a smooth member (genus 1;
`Γ = (Γ^∨)^∨` is birational to it in characteristic 0, so `Γ` has geometric genus 1 and `C`, which maps onto
`Γ`, is not rational) or one of the two conics, whose duals are **`Γ_± : 4(a² ∓ ab + b²) = 3`**.

*Vanishing locus and discriminant (consistency).* As a tensor `ω₄` vanishes only at the four triple points
`(a, b) = (±1, 0), (0, ±1)`; the discriminant of `Q` in `p` is `−432a²b²·D·T` with
`T = (a² − b²)² + 2(a² + b²) − 3` absolutely irreducible and not a leaf.

**Complete list of rational integral curves of the web:** the 9 cell lines, `α = 0`, `β = 0`, `a ± b = ±√3`,
`Γ₊`, `Γ₋`.

### 2.6 The genera of the preimages

For a rational curve `Γ ⊂ ℙ²` not a cell line, let `b` be the number of points of its normalisation at which some
cell form has odd order and `r` the rank of the parity vectors (in `(ℤ/2)⁹/(1,…,1)`); every component of the
preimage is a `(ℤ/2)^r`-cover of `ℙ¹` with `b` branch points of index 2, of genus `1 + 2^(r−2)(b − 4)`, and there
are `2^(8−r)` components (Riemann–Hurwitz).

| curve | b | r | genus | components |
|---|---|---|---|---|
| `α = 0`, `β = 0` (three triple points each, transversal) | 3 | 2 | **0** | 64 each |
| `a ± b = ±√3` | 7 | 6 | 49 | 4 each |
| `Γ_±` (tangent to six cell lines, two points on each of the other three) | 6 | 3 | 5 | 32 each |
| corner-cell line / edge-cell line / centre line (components of the branch curves) | 6 / 5 / 4 | 5 / 4 / 3 | 17 / 5 / 1 | 4 / 8 / 16 |

Only `α = 0`, `β = 0` give genus 0: the 128 conics (degree 2 in `ℙ⁸`). With 2.4 and 2.5 this proves the
theorem; conversely the listed curves are rational. ∎

**A second, weaker argument (independent of `ω₄`).** The ten tensors of the trivial piece `H₆` (exact over `ℚ`;
poles of order ≤ 2 along exceptional curves) have no common integral curve other than the cell lines
(`sd_locus.py 6`), so every rational curve of `Ṽ` meets the exceptional curves at least 6 times; the conics meet
them exactly 6 times (§10.6). Not needed for the theorem.

## 3. Every computation, with its script and the independent check

| step | what | author (round 16, sympy/PARI) | independent recomputation |
|---|---|---|---|
| 2.1 | plane model, 20 special points, 256 nodes, local model | §10.1 (1) | m3check `R16/moonshot_m3_check/ck1_plane_model.py` (Jacobian ranks, exact); Auel–Singer |
| 2.3 (i)(ii) | `ω₄` along the lines and over the double points | `R16/moonshot_m3_bombieri_lang/sd_theorem.py` step 1 | m3check `ck2_regularity_symbolic.py` (exact, upstairs coordinates), `ck3_regularity_numeric.py` (numerical, 37 families of approach); m3v `R16/m3_verification/v1_regularity.py` (PARI), `magma_1_regularity.m` (Magma V2.29-10) |
| 2.3 (iii) | `ω₄` at the 8 triple points | `sd_theorem.py` step 2 (`ν = 4`) | m3check `ck2` (blow-up, both charts); m3v `v1_regularity.py` (orders `0..4`) and `magma_1_regularity.m` (through the `ξ`-cover, order exactly 4); p18 `R16/m3_verification/p18_retest/controls.py` (`ω₄` satisfies the exact node conditions of `sdx.py`; `ω₃`, `ω₃²` fail exactly at `(0 : 1 : ±1)`) |
| 2.3 | `ω₄` spans the regular part of `H₄` | `sd_exact.py`, `sd_theorem.py` step 0 | m3v `v1c_m4_space.py`, `v1d_m4_identify.py` (exact criterion, PARI); p18 `p18_retest/scan.py` (own parametrisation; `scan_m2345.txt`) |
| 2.5 | identity for `Q`, first integral, line leaves, pencil | `sd_theorem.py` steps 3–4, `sd_web.py` | m3check `ck4_web.py` (identity `C_p + aC_u`, all four singular members, Euler count); m3v `v2_web.py` (PARI resultants), `magma_2_groebner.m` (Gröbner bases: 15 lines, `C³ − C`, vanishing locus, discriminant) |
| 2.5 | no other conic/leaf (tests, not proofs) | — | m3check `ck6_bruteforce.py` (all smooth conics over `F₇, F₁₁, F₁₃`; power-series leaves) |
| 2.6 | genera | `sd_theorem.py` step 5 | m3check `ck5_genera.py` (also all 69 lines through two special points); m3v `v3_genera.py` (Riemann–Hurwitz), `v3b_kani_rosen.py` + `magma_3_genera.m` (Kani–Rosen with Magma's `Genus`) |
| theorem | rational curves on `V` found without `ω₄` | — | m3v `v4_search.py` (exhaustive over `F_p` up to plane degree 8, 10 at `p = 11, 13`), `v4b_search_Q.py` (small height over `ℚ`): only the 128 conics |
| cor. (b) | conics with a model over small fields | — | m3v `v4_search.py` (`e = 2`): only the 128 |

Times: m3v's scripts rerun in under a minute each (`R16/m3_verification/README.md`, table "Rerun"), except
`v4_search.py` at `p = 13, e = 5` (843 s); `sd_theorem.py` about 10 s. The three Magma runs went through the public
calculator; their log `R16/m3_verification/m3v_raw.txt` is the record and cannot be regenerated in CI.

*Added in release 0.8.4 (i21, 3 December 2026; an AI model):* the rows "theorem" and "cor. (b)" rest, for plane degree 8 and 10 and for the larger primes, on m3v's runs alone. `v4_search.py` was rerun by i17h (30 November 2026) only with the arguments of `v4_search_a.txt` (`37:1 37:2 13:3`) and of `v4_search_small.txt` (`13:1 13:2`); the runs recorded in `v4_search_b.txt` (`p = 61, 97`, `e ≤ 2`; `p = 73`, `e = 2`; `p = 37`, `e = 3`; `p = 13`, `e = 4`) and `v4_search_c.txt` (`p = 17, 23`, `e = 4`; `p = 11, 13`, `e = 5`, plane degree 10) have not been rerun by anyone but m3v (`R16/m3_verification/README.md`, table "Rerun": "not rerun"). They are searches over finite fields, evidence and not part of the proof.

## 4. Context: genus 1 (not part of the theorem)

Bruin–Thomas–Várilly-Alvarado prove that `V` has finitely many curves of geometric genus 0 or 1. Known genus-1
curves: the 16 curves over the centre line (Auel–Singer). Round 16 proves constraints only (M3-14 to M3-17, tier D,
checked by no second agent: on any other genus-1 curve `ω₄` has no zero; its image is not a line, a smooth conic
or an irreducible cubic of the plane). A second regular symmetric differential would be needed for a list. Retest of the round's scan with the exact node criterion
(p18, `p18_retest/`, modulo `p = 10⁹ + 7`, zeros proved): for `m ≤ 8` and all 256 characters, the only tensors
regular on `Ṽ` are `ω₄` (`m = 4`) and `ω₄²` (`m = 8`); see `ERRATUM_M3.md` §5 and `m3_verification/p18_retest/README.md`.

## 5. Prior art: what is known, and what was not found in the sources searched

- **Bruin–Thomas–Várilly-Alvarado** (ANT 2022, Thm 1.5): finiteness of the curves of genus 0 and 1 on `V`, by a
  count of sections (`S^mΩ` big; sections for `m ≥ 47`); no explicit differential on `V`, no list, the explicit
  computation said to be out of reach (as read).
- **Auel–Singer** (arXiv:2609.09351v1, unrefereed): the 128 conics (`Z₃`), the 16 genus-1 curves over the centre, no
  lines on `V` (Prop. A.1); whether the 128 conics are all the conics is left open (Remark A.2); no symmetric
  differentials (as read by m3p).
- **MagicNumbers** (labs.ofertiber.com; AI-written and AI-reviewed, unrefereed), 12 September 2026, as read through
  summaries: `V` has **no lines and exactly 128 conics** over an algebraically closed field of characteristic 0, by
  an elementary proof (binary forms, unique factorisation, a case analysis on the centre); and on every
  non-constant `ℙ¹ → V` of degree `d` the centre does not vanish identically and vanishes to order `≤ ⌊d/2⌋`. It
  states that it does not classify curves of higher degree or of genus 1, and that no explicit differential was
  found. **So corollary (b) is MagicNumbers' theorem, earlier and by another proof.**
- **Precedents for the method** (explicit symmetric differentials whose web is integrated, on covers of `ℙ²`
  branched along lines): Vojta 2000 (Büchi's surfaces), García-Fritz–Urzúa, Math. Z. 2020 (Cor. 4.3), and
  Bruin–Thomas–Várilly-Alvarado for Barth's sextic (§8). M3-12 is this method applied to the nine-line arrangement
  of the 3×3 grid.
- *Added in release 0.9.1 (INT33, 7 December 2026):* **the list of all rational curves on `Ṽ` and corollary (a) are
  not new.** They were stated first by C. Dzoba (`E1-DIFFERENTIALS.md`, Theorem 6.4, 24 October 2026; unrefereed;
  known here only through V. Jandhyala's account), by a symmetric differential and the same pencil of plane cubics, and
  checked by Jandhyala's computer check (Zenodo 10.5281/zenodo.24441957), which also states corollary (a). No
  priority is claimed (`docs/NOVELTY.md`, row M3-12). The next item records what the searches of 30 November 2026 found.
- **Not found in the sources searched** (m3p; p18; `docs/NOVELTY.md` row M3-12; until 0.9.0): the differential `ω₄` (and `ω₃`), the
  integration of its web by the pencil of cubics, the list of all rational curves on `Ṽ`, and corollary (a). The
  searches were made through page-summarising readers and code search; MathPages, multimagie.com, zbMATH and
  MathSciNet were not searched.
- *Added in release 0.8.4 (i21, 3 December 2026):* the sentence above describes the searches of m3p and p18 only (30 November
  2026); for zbMATH it is stale. The paper posted as aiXiv:2612.00004v1 (a later version, with different numbering, is `papers/rational-curves/` (release 0.9.1), posted on aiXiv as aiXiv:2612.00004v2 on 7 December 2026) has an appendix "Sources
  checked" (Appendix C; read by i21 in the LaTeX source that `LEDGER.md` cites, SHA-256 `29f99be6…bc1ea`, which differs
  from the posted source only in two comment lines). It states a later search by the author with AI research tools
  (22 November to 1 December 2026): the works cited, the papers citing Bruin–Thomas–Várilly-Alvarado and Auel–Singer on
  Semantic Scholar (six of the thirteen citing the first judged by title only), recent arXiv preprints, web and GitHub
  searches, and **zbMATH Open on 1 December 2026** (the title "squares of squares": eight documents; "magic square" with
  "curve", "surface" or "elliptic": twelve; "symmetric differentials" with "rational curves": only
  Bruin–Thomas–Várilly-Alvarado); in none of them was the list of rational curves or `ω₄` found. MathSciNet was not
  consulted; MathPages and multimagie.com are not named there. That search is the author's, as the paper states it;
  no agent of this repository repeated it.

## 6. The five places to attack first

1. **Regularity of `ω₄` along the 256 exceptional curves (2.3 (iii)).** The whole theorem rests on `ω₄` being a
   global section on `Ṽ`. Check the local model `z_m² = (z₁² + z₂²)/2`, that `(t, s)` with `z₁ = t`, `z₂ = ts` is a chart
   of the minimal resolution near a general point of the exceptional conic, and the orders `0, 1, 2, 3, 4`; check
   that the false converse of §10.1 (4) is nowhere used for `ω₄`.
2. **Regularity on the smooth locus, especially along the centre line `E = 0`** (2.3 (i)). The chart formula hides
   the centre line at infinity; in homogeneous form the denominator has `E²`, the largest allowed pole for `m = 4`.
   Check the pole bound `⌊k/2⌋` for each coefficient of `(dE)^k ds^(4−k)` there and on one corner and one edge line
   (the others follow by the symmetry group of order 8).
3. **Completeness of the integral curves (2.5).** The identity `C_p + aC_u = −Q/(u² − 1)²`; the case `u² ≡ 1`;
   vertical lines and the line at infinity; that a curve whose dual lies in a smooth cubic has geometric genus 1
   (biduality, characteristic 0); that the pencil has no singular member besides `C ∈ {0, ±1, ∞}` (the Euler count
   presupposes nine distinct base points and a relatively minimal elliptic fibration: check both).
4. **The genera (2.6), above all the claim that nothing else drops to genus 0.** The parity vectors at the triple
   points on `α = 0` (three lines meeting the leaf transversally at one point), the rank `r = 2`, and for `Γ_±`
   the six tangencies (even order, no branching) and the two crossings with each of the other three lines.
5. **The reduction 2.4.** That a curve of `Ṽ` is exceptional, a component over a cell line, or maps generically
   étale onto a plane curve; that `ω₄|_C = 0` forces `Q(γ; γ′) = 0` (and not merely its vanishing at isolated
   points); and the identification of Auel–Singer's `V ⊂ ℙ⁸` with the normal `(ℤ/2)⁸`-cover of `ℙ²` used throughout.
