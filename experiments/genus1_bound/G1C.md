Written by an AI model (g1c), not read by a person. Run 18 research agent, 30 November – 1 December 2026 (UTC).
Revised by g1f (an AI model, 2 December 2026) after the hostile review REFG1B (`reports/refg1b.md`): findings M1, M2,
S1–S3 and the nits are applied; every change is listed in §11 and committed separately in `g1f/` (git log).
Nothing here changes a census count. Nothing was sent anywhere. Status words follow the repository's tiers: **proved**
only for a written proof all of whose computational steps are exact scripts I ran; here every "proved" statement is
**tier D** (written by one AI agent; since reviewed by the separate AI reviews REFG1B and REF20A; read by no person) and rests on quoted theorems read through a page-summarising reader.

Corrected after the separate review REF20A ([reviews/review_ref20a.md](../../reviews/review_ref20a.md)) by the
integrator i20 (an AI model, run 20, 2 December 2026): its M-1 (the ramification criterion in §10.1; also
`r17check/single_vs_orbit.py`) and S-3 (G1-S rests on Magma too, ledger row G1-S); each change is marked where it is
made and listed in [README.md](README.md). No number changes. Wording fixes after the pre-publication review REF20B
(i20) are listed there too.

# G1C: curves of genus 1 on the resolved surface of 3×3 magic squares of squares

## 0. What changed (ledger lines)

| id | statement | tier | rests on |
|---|---|---|---|
| G1-B | **Given Miyaoka's Remark G** (Publ. RIMS 44 (2008), p. 408): every irreducible curve of geometric genus 1 on `Ṽ`, other than the 16 curves over the centre line, lies over a plane curve `Γ ⊂ ℙ²` of degree `d ≤ 152`; if it does not meet the 256 exceptional curves, `d ≤ 4`. More precisely `d ≤ D(S1)` with `S1 = Σ_P mult_P(Γ)` over the 8 triple points (table §2.6: `D(0) = 4`, `D(1) = 5`, `D(2) = 6`, …) | D, given Remark G | Miyaoka, Publ. RIMS 44 (2008), Thm 1.3 (i) (p. 404) and Remark G (p. 408) (as read through page readers, by g1c four times and REFG1B three times; no person has read the printed page); Lemma G1-Z; Lemma G1-n; `g1_degree_bound.py` (exact). Self-contained proof for a referee: `G1B_NOTE.md` (g1f). Reconciled with round 17 in §10.1 |
| G1-Z | The 256 nodes of `V` form an even set: there is a smooth double cover `Z → V` branched exactly at the nodes, explicitly `w² = Π_P (z_{i_P} + √−1 z_{k_P}) / z_{00}^8` (product over the 8 progressions `(i_P, m_P, k_P)`); `K_Z² = 1152`, `c₂(Z) = 768`, `χ(O_Z) = 160`, `c₁² > c₂`. (Remark: `Z → ℙ²` is Galois with group the extraspecial group `2^{1+8}`.) | D | **Proof: the explicit equation** (§2.2, `z_explicit.py`; `G1B_NOTE.md` §2, `g1f/g1b_note_check.py`). Remark only, not used: the group-theoretic construction (`h_group.py`) via Randell's presentation (Invent. Math. 69 (1982) 103–108, correction 80 (1985) 467–468; bibliographic data checked by g1f, content not re-read) |
| G1-n | For the `G`-orbit `D` of a curve on `Ṽ` over `Γ` and a node `x` over a triple point `P`: `D·E_x = 4·mult_P(Γ)` | D (short proof, §2.3) | `Ṽ/G = Bl_8 ℙ²` with `ψ*F_P = 2Σ_{x/P} E_x` |
| G1-Q | (a) An irreducible plane quartic of geometric genus 1 has at most 8 lines meeting it with even multiplicity at every branch; so no curve of genus 1 on `Ṽ` lies over a quartic of genus 1. (b) A rational plane quartic has at most 4 lines `L` with `f*L` a square; so a curve of genus 1 over a rational quartic needs at least two of its 4 odd points over triple points | D (written proofs, §3.4; elementary) | Riemann–Roch on the normalisation; Bézout for a plane and the projected Veronese surface |
| G1-Q4 | **No curve of geometric genus 1 on `Ṽ` lies over a plane quartic** (G1-Q (a), (b) plus the 21 remaining configurations of (b), each shown to have no solution whose image is a curve by a Gröbner basis over `ℚ`) | D (exact; the Gröbner bases are Magma's, externally trusted) | `lowdeg/configs_d4.py`, `gen_magma_d4.py`, `gen_magma_compact.py`, `lowdeg/magma/g1c_raw.txt`; control: degree-4 covers of the centre line found before the rank saturation |
| G1-Q5 | **No curve of geometric genus 1 on `Ṽ` lies over a plane quintic.** (Degree 5 is odd, so `Γ̃` cannot have genus 1 with `b = 0`; hence `Γ̃ = ℙ¹`, `b = 4`.) There are **48** odd-point configurations up to `D4` (REFG1B M1: g1c's list had 39; the key of `canon()` lost 9; fixed by g1f, `lowdeg/configs_d5all.py`, `configs_d5all_v3.json`, cross-check `lowdeg/d5_crossref.py`). All 48 have no solution: 39 by g1c's Magma runs; the other 9 by REFG1B's exact SymPy computation (hand reduction + Gröbner bases over `ℚ`, re-run by g1f, `lowdeg/refg1b_m9/`) **and** by Magma (g1f, one request each, all unit; 6 of the 9 also by Singular). The 39 rest on Magma alone | D (exact; Magma externally trusted) | see §3.4 (g) and §11 |
| G1-S | Every curve of geometric genus 1 other than the 16 lies over a plane curve of degree `d ≥ 6` and passes through the triple points with total multiplicity `S1 = Σ_P mult_P(Γ) ≥ 2`; if `S1 = 2` then `d = 6` | D, given Remark G and Magma (externally trusted: G1-Q4, and G1-Q5, whose 39 classes of g1c rest on Magma alone; review REF20A, S-3, applied by i20) | M3-16/M3-17 (`d ≤ 3`, tier D), G1-Q4 (`d = 4`), G1-Q5 (`d = 5`, all 48 configurations), G1-E (`S1 ≠ 0`), G1-B table `D(1) = 5`, `D(2) = 6`. (REFG1B: the parts `S1 ≥ 2` and `S1 = 2 ⇒ d = 6` never depended on the 9 missing quintic classes, whose minimal `S1` is 3 or 5) |
| G1-E | **Every curve of geometric genus 1 on `Ṽ` meets the union of the 256 exceptional curves** (equivalently: every curve of genus 1 on `V` passes through a node) | D, given Remark G | G1-B at `S1 = 0` (`d ≤ 4`), **which rests on Remark G** (without it, G1-B0 gives only `d ≤ 2304` at `S1 = 0`); G1-Q, the parity count for cubics and lines (§3.4), `lowdeg/conics_s0.py` (the 28 conics tangent to five cell lines; exact) |
| G1-B0 | The part of G1-B without Miyaoka's Remark G: a curve of genus 1 with `σ = S1/d < 4 − 2√2 ≈ 1.1716` has `d ≤ max(2304, B(σ))`, `B(σ) = 1152(9 − 1.5σ)/(2(3 − 0.75σ)² − 9)`; `d ≤ 2304` if `S1 = 0`, `d ≤ 1152` if `S1 = 1` (§10.1). **Corrected by g1f (REFG1B M2)**: the earlier version allowed a split preimage on `Z` only for `S1 = 0` and stated `d ≤ B(σ)`, with table entries `1153 … 1162` for `S1 = 2 … 12`; those entries were not justified and are now `2304` | D | Miyaoka Thm 1.3 for one irreducible curve on `Z`, Hodge index, Lemma G1-Z, G1-n, the local monodromy at a node (§10.1); `r17check/single_vs_orbit.py` |
| G1-R17 | Independent check (own code and criterion) of round 17's tensors: `η₂₀` and the twelve exact degree-24 tensors are regular on `Ṽ` (all nine cell lines, the line at infinity, the nodes over all eight triple points); on the binodal quartics `F1, F2, F3` the rank condition of round 17 fails (rank 3) and `row1/η₂₀` is not constant (§10.2–10.3) | D (exact for 10.2; modulo `10⁹+7` for 10.3) | `r17check/eta20_check.py`, `r17check/check_more.py`, `r17check/rank_check.py`; round 17's data (untrusted) |
| G1-L | Conditional: if the pair `(V, (c/d)·π⁻¹Γ)` is log canonical for the relevant `c ≈ 2.4`, then `d ≤ 22` | E (conditional, numerical table only) | Langer, math/0012180, Thm 0.1, Cor 7.8, Lemma 7.1 (as read); `bmy_bound.py`, `bmy_table.py` |

Further sections (searches, structure, prior art, dead ends) follow §2.

## 1. Set-up and notation

`ℓ_ij = E + iα + jβ` (`i, j ∈ {−1,0,1}`) the nine cell lines; 20 special points: 8 triple points (the 8 three-term
progressions of the 3×3 index grid), 12 double points. `π: V → ℙ²` the `(ℤ/2)^8`-cover (`G` = sign changes of the nine
`z_ij` modulo `±1`), `V ⊂ ℙ⁸` with 256 nodes (32 over each triple point), `ρ: Ṽ → V` the minimal resolution with
exceptional curves `E_x`. `K_V = π*O(3/2)`, `K² = 576`, `c₂(Ṽ) = 768`, `e(V) = 512`, `e_orb(V) = 384`
(`g1_degree_bound.py` Part A recomputes these from the arrangement).

Let `C ⊂ Ṽ` be irreducible of geometric genus 1, not one of the 16 centre curves. `C` is not exceptional (those are
rational) and its image `Γ` is not a cell line (over the other cell lines the components have genus 17 or 5), so `Γ`
is an irreducible plane curve of degree `d`, not contained in the branch locus. `D ⊂ Ṽ` denotes the orbit `Σ_{g∈G/Stab} gC`
= the strict transform of `π⁻¹(Γ)`: a reduced curve all of whose components have geometric genus 1. For a node `x`,
`n_x := D·E_x`; `N1 = Σ_x n_x`, `N2 = Σ_x n_x²`, `S1 = N1/128`, `S2 = N2/512`.

## 2. Theorem G1-B (degree bound)

### 2.1 Statement

**Theorem G1-B.** With the notation above, `d ≤ 152`. If moreover `C` meets none of the 256 exceptional curves, then
`d ≤ 4`. In general `d ≤ D(S1)` where `S1 = Σ_P mult_P(Γ)` (sum over the 8 triple points) and `D` is tabulated in 2.6
(`D(0) = 4, D(1) = 5, D(2) = 6, D(3) = D(4) = 7, D(5) = 8, …`, `max_S1 D(S1) = 152`).

Consequence (with M3-16/M3-17, tier D, which exclude `d ≤ 3`): a curve of genus 1 other than the 16 that misses the
exceptional curves lies over a plane quartic; section 3 searches those.

Plane degree `d ≤ 152` means degree `2^{r−1}d ≤ 608` in `ℙ⁸` (`r ≤ 3` is the rank of the cover `C → Γ̃`).

### 2.2 Lemma G1-Z (the double cover branched at the nodes)

*Statement.* There is a smooth projective surface `Z` with a double cover `Z → V` branched exactly over the 256 nodes
(étale elsewhere). Hence `K_Z = ρ_Z* K_V` (ample), `K_Z² = 1152`, `e(Z) = 2·512 − 256 = 768`, `χ(O_Z) = 160`; `Z` is
minimal of general type with `c₁² > c₂`.

*Proof (explicit equation; the primary proof since g1f, REFG1B S2).* For a triple point `P` with cells `(i, m, k)` in
progression (`ℓ_i + ℓ_k = 2ℓ_m`) one has `(z_i + √−1 z_k)(z_i − √−1 z_k) = 2z_m²` on `V`; the hyperplane section
`{z_i + √−1 z_k = 0}` lies in `R_m = {z_m = 0}` and equals `2R_m⁻` (`R_m⁻`: the part where `z_i = −√−1 z_k`), and at a
node over `P` the curve `R_m⁻` is a single ruling of the `A₁` cone. Put
`F = Π_{P} (z_{i_P} + √−1 z_{k_P}) / z_{00}^8` and `Z :` the normalisation of `V` in `ℂ(V)(√F)`.
`div F = 2Σ_P R_{m_P}⁻ − 8R_{00}` is even, so `Z → V` is étale over the smooth locus. At a node over `P`, in the chart
`z_i + √−1 z_k = 2ξ₁²`, `z_i − √−1 z_k = 2ξ₂²`, `z_m = √2 ξ₁ξ₂` (the cone is the `ξ`-plane modulo `±1`), the factor of
`P` is `2ξ₁²`, and for every other progression `Q` either its middle cell is not a cell of `P` (its factor is a unit at
the node) or neither of its outer cells is a cell of `P` (its factor is a unit or `2z_{m_Q}²`/unit, and `z_{m_Q}` is an
even function of `ξ`); `z_{00}^8` is a unit or the square of the even function `z_{00}^4`. So `F = ξ₁²·u·h²` with `u` an
even unit and `h` even, `√F` is an odd function of `ξ`, and `Z` is locally the `ξ`-plane: smooth, branched at the node.
`z_explicit.py` checks the identity for the 8 progressions and the combinatorial condition for all 56 ordered pairs
(none fails; two progressions share at most one cell); `g1f/g1b_note_check.py` re-checks both and the chart identity.
Full write-up for a referee: `G1B_NOTE.md` §2.

*Remark (not used; the original first proof of g1c).* `Z → ℙ²` is Galois with group the extraspecial group
`H = 2^{1+8}`: in the chart `E = 1`, `W = F₂^8` with basis `e_ℓ`, `ω(e_ℓ, e_ℓ') = 1` iff `ℓ, ℓ'` pass through a common
triple point, `β` upper-triangular with `β + βᵀ = ω`, `H = W × ℤ/2` with `(w,s)(w',s') = (w+w', s+s'+β(w,w'))`; the
meridians map to `g_ℓ = (e_ℓ, 0)`. That this defines a homomorphism from the orbifold fundamental group uses
Randell's presentation of the fundamental group of the complement of a complexified real arrangement (R. Randell,
Invent. Math. 69 (1982) 103–108; correction, Invent. Math. 80 (1985) 467–468, where the arrangement is assumed real and
the hyperplanes ordered; bibliographic data checked by g1f on 2 Dec 2026, the theorem itself not re-read). `h_group.py`
checks the local relations at all 20 multiple points; the local image at each triple point is the Pauli group of order
16 (which contains the central element), so the cover is smooth and `Z → V` is branched exactly at the nodes. A double
cover of `V` branched exactly at the nodes is unique (two of them differ by an étale double cover of `Ṽ`, which is
simply connected), so the remark describes the same `Z`.

Checks: the numbers are consistent (`χ(O_Z) = (1152 + 768)/12 = 160`; on `Ṽ`, `ΣE_x = 2L` gives
`χ(O_{Z̃}) = 2·112 + (L² + K·L)/2 = 224 − 64 = 160`); every known curve meets the exceptional curves an even number
of times (conics 6, curves over `a = b` 8, `R̃_ℓ·E_x = 2`), as an even set requires.

### 2.3 Lemma G1-n (node intersection = 4 × multiplicity)

`G` acts on `Ṽ` with quotient `Y = Bl_8 ℙ²` (blown up at the triple points; exceptional `F_P`): the element of the
stabiliser `(ℤ/2)³` of a node that changes the three signs at once fixes `E_x` pointwise (it is `ξ ↦ iξ` on the
`ξ`-plane of the `A₁` chart), the rest acts on `E_x` as a Klein group; the quotient is smooth (reflection groups) and
`ψ: Ṽ → Y` satisfies `ψ*F_P = 2Σ_{x/P} E_x` (consistent: `(ψ*F_P)² = 4·32·(−2) = −256 = 256·F_P²`). `D = ψ*Γ'`
(`Γ'` the strict transform), so `256·mult_P(Γ) = 256·Γ'·F_P = D·ψ*F_P = 64·n_P`, i.e. **`n_x = 4 mult_P(Γ)`**. Hence
`S1 = Σ_P m_P`, `S2 = Σ_P m_P²` (`m_P = mult_P Γ`), `S2 ≥ S1²/8`, and Bézout on each cell line gives
`Σ_{P∈ℓ} m_P ≤ d`, so `S1 ≤ 3d`. Check: the conics over `α = 0` (`m_P = 1` at three triple points) have `n_x = 4`, as
counted directly.

### 2.4 Three inequalities

Miyaoka's Theorem 1.3 (i) (as read): for a smooth projective surface `X` of non-negative Kodaira dimension, a curve
`C` of geometric genus `g` and `0 ≤ α ≤ 1`,
`M(α) = (α²/2)(C² + 3C·K − 6g + 6) − 2α(C·K − 3g + 3) + 3c₂ − K² ≥ 0`;
by his Remark G (as read: "In the subsequent proof, we do not use the irreducibility of C") it holds for reduced
reducible `C` with `g − 1 = Σ(g(C_i) − 1)`. No log-canonicity hypothesis. Applied to:

| surface | `K²`, `c₂` | curve | `C²` | `C·K` | `g − 1` |
|---|---|---|---|---|---|
| `Ṽ` | 576, 768 | `D` | `256d² − N2/2` | `384d` | 0 |
| `Z` | 1152, 768 | `D_Z = Ψ⁻¹Γ` | `512d²` | `768d` | `r/2`, `0 ≤ r ≤ N1` |
| `Z'` = `Z` blown up at the 256 points over the nodes | 896, 1024 | strict transform | `512d² − N2` | `768d + N1` | `r/2` |

(`D² = 256d² − N2/2` because `ρ*D_V = D + Σ(n_x/2)E_x`; on `Z` the point over a node is the `ξ`-plane and `D_Z` has
multiplicity `n_x` there; `D̃_Z → D̃` is a double cover ramified at `r ≤ N1` points over nodes; `M` increases with
`r`, so `r = N1` is the worst case.) Normalised (`g1_degree_bound.py` Part B):

    F_V~ = 27/4 − 3αd + α²(d²/2 + 9d/4) − α² S2/2
    F_Z  =  9/4 − 3αd + (3/4) α S1 + α²(d²/2 + 9d/4 − (3/8) S1)
    F_Z' = 17/4 − 3αd + (1/4) α S1 + α²(d²/2 + 9d/4 − S2/2)

each `≥ 0` for every `α ∈ [0,1]`.

### 2.5 The certificate

`g1_degree_bound.py` Part E: in the variables `c = αd`, `σ = S1/d` and with the smallest admissible `S2 = σ²d²/8`
(larger `S2` only lowers `F_V~`, `F_Z'`), the three functions are non-increasing in `d` for fixed `(c, σ)`,
`σ ≤ 3` (derivatives `−9c²/(4d²)`, `3c²(σ−6)/(8d²)`, `−9c²/(4d²)`). At `d₀ = 154` three exact pieces cover all real
`σ ∈ [0,3]`: `F_Z` with `c = 5113/2000` on `[0, 21627/20000]`, `F_Z` with `c = 21017/10000` on
`[21627/20000, 4553/4000]`, `F_Z'` with `c = 3131/1000` on `[4553/4000, 3]` — each negative on its whole interval (exact
check of a quadratic in `σ` at endpoints and vertex). So no `d ≥ 154` survives. For `d ≤ 153` the integer lattice
(`S1 ∈ ℤ` by Lemma G1-n) is scanned exactly (Part D): the last survivor is `d = 152` (only `S1 = 173`; `d = 150, 151`: only `S1 = 171, 172`), and no
`S1 ∈ ¼ℤ` survives at `d = 153` (a float probe, `real_sigma_probe.py`, shows a real survivor at `d = 153` only at
the single point `σ ≈ 1.1381`, not an integer `S1`).

### 2.6 Table `D(S1)` (largest surviving `d` for given `S1`)

`S1 = 0: 4; 1: 5; 2: 6; 3: 7; 4: 7; 5: 8; 6: 9; 7: 10; 8: 11; 9: 12; 10: 12; 11: 13; 12: 14` (Part D); asymptotically
the survivors have `S1/d ∈ (1.14, 1.88)` shrinking to `σ ≈ 1.138` at `d = 152`. Meaning: a genus-1 curve of large
degree must pass through the triple points with total multiplicity about `1.14 d`.

### 2.7 Dependency list for G1-B

(a) Miyaoka 1.3 (i) and Remark G: read through a page reader twice (statement, hypotheses, Remark G quoted); formula
agrees with M3-6's reading and, for nodal curves, with an independent derivation from Langer's orbifold BMY
(`bmy_bound.py` Part 5: identical polynomial). (b) Lemma G1-Z: the explicit equation (§2.2, `z_explicit.py`; since
g1f the primary proof; the group-theoretic remark via Randell is not used). (c) Lemma G1-n and the intersection
numbers: written proofs above. (d) The numerical certificate: `g1_degree_bound.py` (exact Fractions/sympy, about a
minute), recomputed independently by `g1f/g1b_note_check.py`. The complete dependency table with the pages of
Miyaoka (2008) a person must read is in `G1B_NOTE.md` §7.

### 2.8 Kill tests run on G1-B

- *Positive controls* (Part C): the 64 conics over `α = 0` (genus 0, through 6 nodes each), the curves of genus 5 over
  `a = b` and over `Γ_+`, of genus 49 over `a + b = √3`, the general leaf (genus 2305): all three `M ≥ 0` for every
  `α ∈ [0,1]` (minima 1088 … 2176). An error making the inequalities too strong would likely show here; the controls
  have slack, so they are weak tests.
- *Second derivation*: `bmy_bound.py` derives the `V`-orbifold version from Langer's local orbifold Euler numbers;
  restricted to one nodal curve on a smooth surface it equals Miyaoka's polynomial identically (Part 5).
- *Mutation*: dropping the node term from the orbifold version makes the conic control fail (`bmy_bound.py`):
  the node bookkeeping matters and is caught.
- *Edge*: `S1 = 0` (curves missing the exceptional curves) gives `d ≤ 4` from `F_Z` alone; `d = 5` is excluded at
  `α = 3/10` (`F_Z = −9/80`).
- Not run: a reading of Miyaoka's printed text by a person (only page-reader extractions: g1c four, REFG1B three,
  g1f one for the page numbers). (The explicit equation of `Z`, listed here before as not run, is §2.2's proof.)

### 2.9 What fails / what the method cannot do (item 1 of the brief)

- Miyaoka on `Ṽ` alone (`F_V~`): constrains only `S2 ≲ d²/3`; no degree bound (`3c₂ − K² = 3K²` on `Ṽ`), as M3-5/M3-6
  found. The single-component version with the Hodge index is far worse (constant `1728/2^r` per component).
- Langer's BMY on the orbifold `(V, αD_V)` (nodes as `ℤ/2` points) gives a better inequality
  (`9/4 − 3αd + (3/4)αS1 + α²(d²/2 + 9d/4) − (3/4)α²S2`, `bmy_bound.py`) and `d ≤ 22`, but needs `(V, αD_V)` log
  canonical at `α ≈ 2.4/d`, which can fail at points of `Γ` of multiplicity `≳ 0.8d` (or at heavily tangent
  configurations); I could not remove the hypothesis. Recorded as G1-L (conditional).
- Lu–Miyaoka bounds for *smooth* curves (M3-5.4) do not apply (the curves pass through nodes and are singular).
- No inequality used here sees the arithmetic (CM, ranks); `152` is not expected to be sharp.

## 3. Searches (item 2)

All over finite fields; **evidence**, not proof, unless said otherwise. Scripts in `search/`.

### 3.1 Rational image, `b = 4` (`search/rat_b4.py`)

A curve of genus 1 over a rational `Γ` (degree `d`, parametrised by `(E, α, β)` binary forms with no common zero)
needs exactly `b = 4` points of `ℙ¹` where some cell form `f_ij = E + iα + jβ` has odd order (genus
`1 + 2^{r−2}(b − 4)`). So every `f_ij = λ·O_ij·q_ij²` with `O_ij` dividing one squarefree quartic `B`. Exhaustive over
`F_p` for every `B` up to `PGL₂(F_p)` × scaling: centre form `E` and the edge forms `E ± α`, `E ± β` from the allowed
set, meet-in-the-middle (as m3v's `v4_search.py`), the four corner forms tested; hits classified by the rank of
`(E, α, β)` (rank 3 = the image is a curve).
- Controls: `b = 3`, `d = 1` finds exactly the lines `α = 0`, `β = 0` (the 128 conics); with `E = 0` allowed, `d = 1`
  finds the centre line (`b = 4`, the 16 curves of genus 1). Both pass.
- Results: `p = 7`, `d = 2, 3, 4`: no rank-3 hit (all hits have image a point or a line); `p = 11`, `d = 4`: no rank-3
  hit (316982 degenerate hits, 402 s). (`d = 5` runs were interrupted to keep one heavy process; see the log.)
- Covers every configuration (through triple points or not), but only maps defined over `F_p`.

### 3.2 Genus-1 image, `b = 0`, plane quartics (`search/quartic_b0.py`)

A curve of genus 1 over `Γ` of geometric genus 1 needs `b = 0`; for a quartic this implies that the restriction of `F`
to each cell line is a constant times a square (necessary, not sufficient: at a singular point of `Γ` on a line the
parities are per branch). Exhaustive over `F_p`: `F` from its restrictions to five cell lines with no three
concurrent (sequential filtering at the ten intersection points, about `p⁵` steps), the other four lines checked.
- `p = 7`: 19146 quartics pass, 19131 behave like double conics `cQ²` (square on three random lines), 15 others.
  Three of the 15 are `D4`-invariant and lift to `ℚ` (`search/d4_quartics.py`, Gröbner basis over `ℚ` of the
  `D4`-invariant family, all components listed):
  `F1 = 2E⁴ − E²(α²+β²) + α²β²`, `F2 = 3E⁴ − 6E²(α²+β²) − (α²−β²)²`, `F3 = 5E⁴ − 2E²(α²+β²) + (α²−β²)²`
  (plus double conics and cones). Each is irreducible with exactly two nodes, at two triple points on the centre
  line (`search/analyse_quartics.py`): geometric genus 1. But at each node both branches meet the cell lines through
  it with odd contact (they are transversal to, or tangent to only one of, the three lines), so `b = 4`, and the
  components over them have genus `1 + 2^r ≥ 3`, not 1. The other 12 hits have no singular point over `F_49`
  (`search/p7_hits.py`): smooth over `F_49`, so they cannot carry genus 1 (genus 3), whatever they are over `ℚ̄`.
- `p = 11`: see the log (`search/quartic_b0_p11.txt`).

### 3.4 Low degree by counting (G1-Q: written proofs, tier D; G1-E: tier D, given Remark G through G1-B)

Notation: `f: Γ̃ → ℙ²` the normalisation of `Γ` (degree `d`), `M = f*O(1)`, `W ⊂ H⁰(Γ̃, M)` the 3-dimensional image
of the linear forms; the cell lines give nine points of `ℙ(W)`. An *odd point* is a point of `Γ̃` where some cell
form has odd order; `b` = their number; a curve of genus 1 over `Γ` needs `b = 4` (`Γ̃` rational) or `b = 0` (`Γ̃` of
genus 1). For an odd point `p` let `t(p)` = number of cell lines with odd order at `p` (`≤ 2` unless `f(p)` is a
triple point).

*(a) Quartic, `Γ̃` of genus 1.* `deg M = 4`, `h⁰(M) = 4`. A line `L` with `f*L = 2D` gives `N = O(D)` with
`N^{⊗2} ≅ M`: one of the 4 square roots. For each `N` (`h⁰(N) = 2`) the squares `s²`, `s ∈ H⁰(N)`, form a smooth
conic in the plane `Π_N = ℙ(Sym² H⁰(N)) ⊂ ℙ(H⁰(M)) = ℙ³` (the three products of a basis are independent, since `|N|`
is a degree-2 map to `ℙ¹`). `Π_N ≠ ℙ(W)` (otherwise `f` factors through `|N|` and `Γ` is a conic), so
`ℙ(W) ∩ Π_N` is a line and meets the conic in at most 2 points. Hence at most 8 such lines; nine are needed (`b = 0`
means every cell line has even order at every point). ∎ (This is the classical "8 bitangents" of a binodal quartic.)

*(b) Quartic, `Γ̃ = ℙ¹`, `b = 4`.* Each cell form is `λ·O·q²` with `O` the product of the odd points on that line
(degree 0, 2 or 4). At most one line has `O` of degree 4 (two would be proportional). The lines with `O = 1` give
points of `ℙ(W) ∩ S`, `S = {q²}` ⊂ `ℙ⁴` the projected Veronese surface (degree 4); the intersection is finite (a
curve in it would give infinitely many lines meeting `Γ` with even multiplicity everywhere, impossible in
characteristic 0 for an irreducible plane curve that is not a line), so at most 4 lines have `O = 1`. The number of
lines with `O ≠ 1` is at most `Σ_p t(p)/2`. So `9 ≤ 4 + Σ t(p)/2`, i.e. `Σ t(p) ≥ 10`: at least two odd points lie
over triple points. ∎

*(c) Cubics.* `d = 3` is odd, so every cell line has an odd point; `Γ̃` is rational (`b = 0` impossible) and
`Σ t(p) ≥ 9`: at least one odd point over a triple point. *(d) Conics avoiding the triple points*: each cell line is
tangent or meets `Γ` in two odd points, `Σ t ≤ 8`, so at least five cell lines are tangent; the 28 conics tangent to
five cell lines (no three concurrent) are computed exactly (`lowdeg/conics_s0.py`): none avoids the triple points
with exactly 4 odd points (they have 6, 7 or 8). *(e) Lines* avoiding the triple points meet the cell lines in
`≥ 5` points: `b ≥ 5`.

**G1-E.** If `C` misses the exceptional curves, then `Γ` misses the triple points (`S1 = 0`, Lemma G1-n), so `d ≤ 4`
(G1-B, given Miyaoka's Remark G), and (a)–(e) exclude `d ≤ 4`. Hence every curve of geometric genus 1 on `Ṽ` meets an exceptional curve. The
16 known curves do (they pass through the nodes over the four triple points of the centre line). Compare
Bruin–Thomas–Várilly-Alvarado for the cuboid surface: there genus-1 curves "must pass through at least two
singularities" (as read through a page reader, abstract-level only).

Also, for `S1 = 1` (`Γ` passes through exactly one triple point, with multiplicity 1): G1-B gives `d ≤ 5`; (a), (b)
exclude `d = 4` (`Σ t ≤ 3 + 2 + 2 + 2 = 9 < 10`); `d ≤ 3` is excluded by M3-16, M3-17 (tier D; counting alone
does not exclude a cubic with `Σ t = 9`); for `d = 5` every cell line carries exactly one odd point (one over the
triple point with `t = 3`, three over double points, the nine lines partitioned 3 + 2 + 2 + 2). Searched over `F_7`
by `rat_b4.py` (`d = 5`, all configurations): none.

*(f) The rest of degree 4 and the case `S1 = 1` by Gröbner bases (G1-Q4, G1-S).* `lowdeg/configs_d4.py` lists the
odd-point configurations left by (b) (at least two odd points over triple points; every cell line with an even number
of odd points; `N₁ ≤ 4`, `N_O ≤ 2`, `N_B ≤ 1`): 21 up to `D4`, each overdetermined (12 or 13 conditions on 7
unknowns). For each, the system over `ℚ` (odd points at `0, ∞, 1, λ`; `f(p_k) = c_k P_k`; for every cell line the
quotient of `f_c` by the linear forms of its odd points is a constant times a square: the four quartic conditions read
from both ends, or the discriminant) is saturated by `λ(λ−1)c₂c₃c₄` and by the `3×3` minors of the coefficient matrix
(image not a line). Magma (public calculator, `lowdeg/magma/`): the unit ideal for all 21. Control: in configuration 11
(odd points over the two triple points `(0:1:±1)` of the centre line) the ideal before the rank saturation is proper
(degree-4 covers of the centre line exist; one is written down in `debug_ctrl.py` and satisfies the generated
equations), after it the unit ideal. A first version of the generator was wrong (sympy's `div` returns quotient 0
over a polynomial-ring coefficient domain; found because the control came out unit; replaced by explicit synthetic
division; the buggy request is kept in the log, marked). For `S1 = 1`, `d = 5` there is exactly one configuration up
to `D4` (`configs_d5.py`): unit ideal (33.8 s). (The first general quintic list, `configs_d5all.json`, 35 classes without
type T1, was superseded; see (g).)

*(g) All quintics (G1-Q5).* A plane quintic has odd degree, so every cell line has a point of odd order and `b = 0` is
impossible: `Γ̃ = ℙ¹`, `b = 4`. `configs_d5all.py` lists all configurations of four odd points (types T, T2, T1, D,
D1, S; every cell line with an odd number of odd points; repeated images allowed) up to `D4`: **48** (v3 list,
`configs_d5all_v3.json`). *Correction (g1f, REFG1B M1):* g1c's list had 39 classes (v2); its `canon()` keyed an odd
point by (label, odd lines) without its image point, so a T1 or D1 point at two different special points of the same
line got the same key and 9 classes were dropped. The key is now (label, image point = the set of cell lines through
it, odd set); `lowdeg/d5_crossref.py` checks: v2 ⊂ v3, v3 ∖ v2 = REFG1B's 9 (`refg1b_m9/orig_configs_d5_missing9.json`),
the degree-4 list is unchanged (21 classes; same fix applied to `configs_d4.py`), and the old key merges the 48 to
exactly 39. The 9 classes all contain a T1 or D1 point; their minimal `S1` is 3 (three classes) or 5 (six).
g1c's runs: one Magma request per configuration of v2 (`gen_magma_compact.py`, Rabinowitsch variable,
saturation by the special-point ideal for type S, rank saturation only if proper); **all 39 give the unit ideal**
(35 of them already before the rank saturation; the other four are treated below). The other 9: see §11. Details (`lowdeg/magma/README.md`, table 2): configurations 15, 16, 19,
20 (type S) ran out of memory in the (redundant) point saturation, so variants printing the verdict *before* that
saturation were run: unit for all four. Configurations 32, 33, 35, 38 have all four odd points over the four triple
points of the centre line, and the rank saturation timed out (60 s): there `E(0) = E(1) = E(λ) = 0` and `deg E ≤ 4`, so
`E ≢ 0` iff `e₁ ≠ 0` or `e₄ ≠ 0` (in the generator's indexing `Ec = [e0, …, e5]`, `e0` the coefficient of `t⁵`:
`E(∞) = E(0) = 0` give `E = t(e₁t³ + e₂t² + e₃t + e₄)`; if `e₁ = e₄ = 0` then `E = t²(e₂t + e₃)`, and the two roots
`1 ≠ λ` force `E = 0`; nit corrected by g1f, the text had `t²(e₂ + e₃t)`);
the two cases were run separately with a Rabinowitsch factor `e₁`, resp. `e₄` and `e₁ = 0`: unit in all eight runs. A
solution with `E ≢ 0` has an image that is not a line (four distinct collinear images lie only on `E = 0`), and the
image of a degree-5 parametrisation is a line or a quintic, so no rank saturation is needed there.

### 3.5 What the searches do and do not show

The `F_p` searches (3.1, 3.2: `p = 7, 11, 13` for quartics, `p = 7, 11` for quintics) agree with 3.4 and found
nothing; degrees 4 and 5 are settled exactly (3.4 (f), (g); degree 5 with all 48 classes, §11). **Not settled**:
every degree `6 ≤ d ≤ 152`.

## 4. Structure (item 3)

`structure/quotients.py`.
- `Ṽ` is of general type: it has no fibration with fibres of genus 1. The quotients `V/H` are covers of `ℙ²` branched
  on `n` of the nine lines with `K = π*O(n/2 − 3)` (up to the exceptional correction): rational for `n ≤ 5`,
  `K`-trivial for `n = 6` (84 double sextics `X_T`, `|T| = 6`, K3 surfaces with `A1`/`D4` points), of general type
  for `n ≥ 7`. So genus-1 fibrations live only on the rational and the K3 quotients.
- On a K3 double sextic `X_T` the pencils of lines through a double or triple point of the six lines are elliptic
  fibrations. Lifted to `V`, a general line through a special point lies under components of genus 49 (point on three
  cell lines; `b = 7`, `r = 6`) or 129 (point on two; `b = 8`, `r = 7`). The special members (lines through two
  special points, 60 of them besides the cell lines) carry components of genus 0 (`α = 0`, `β = 0`), 5, 17 or 49;
  among all members, genus 1 occurs only over the centre line (the 16 known curves). So **the genus-1 fibres of the
  quotients are curves of genus 1 on the quotients only**, except the centre line's components. (This is M3-16's line
  list seen from the quotients; conic and cubic pencils are covered by M3-16, M3-17.)
- The web of `ω₄` is itself a genus-1 family in the plane: its leaves are the duals of the smooth cubics of a pencil
  (sextics with nine cusps, genus 1), and their preimages in `V` have genus 2305 (M3-14).
- The double cover `Z` of 2.2 (`c₁² = 1152 > c₂ = 768`) is the surface on which Bogomolov's theorem and Miyaoka's
  Theorem 1.1 apply directly; `V` itself (`K² < c₂(Ṽ)`) is not.

## 5. Prior art (searched 30 Nov – 1 Dec 2026; page-summarising reader, no PDF read in full)

- **Miyaoka**, Publ. RIMS 44 (2008) 403–417 (EMS Press PDF through the reader, four readings; the fourth, 1 Dec ~02:00 UTC, quotes Theorem 1.3's hypotheses and Remark G verbatim, §10.1): Theorem 1.3 (i)
  (smooth projective `X`, Kodaira dimension ≥ 0, any curve, `0 ≤ α ≤ 1`, no log-canonicity hypothesis) and Remark G
  (reducible reduced curves allowed with `g − 1 = Σ(g_i − 1)`; quoted: "In the subsequent proof, we do not use the
  irreducibility of C."). Used as a black box. Theorem 1.1 (uniform bound when `K² > c₂`) applies to `Z` directly.
- **Langer**, arXiv:math/0012180 (orbifold Euler numbers; Thm 0.1, Cor 7.8, Lemma 7.1, Thm 0.3, Thm 10.1, as read):
  used only for the conditional G1-L and the second derivation (Part 5 of `bmy_bound.py`).
- **Sabatino**, arXiv:1901.02541: the log (reduced boundary) version; not applicable (our boundary has weight ½).
- **Bruin–Thomas–Várilly-Alvarado**, ANT 16 (2022) (`1912.08908`): finiteness of curves of genus 0 and 1 on `V`; no
  list, no degree bound (as read by m3p and here, abstract level); for the cuboid surface they show genus-1 curves pass
  through at least two singularities (abstract-level reading) — the analogue of G1-E.
- **Auel–Singer**, arXiv:2609.09351 (as read): the 16 genus-1 curves; Picard rank of `Ṽ` between 518 and 544,
  torsion-free; nothing on even sets of nodes, double covers branched at the nodes, or fundamental groups.
- **Cogolludo–Kloosterman**, arXiv:1203.1645, Prop. 1.18 (a 7-line arrangement with weight 2, quadruple points):
  different situation (infinite local groups); nothing on our arrangement.
- **Randell** (Invent. Math. 69 (1982), correction 80 (1985)): presentation of the fundamental group of a complexified
  real arrangement; quoted from memory, not re-read; only the first proof of G1-Z uses it.
- Classical: "a binodal plane quartic has 8 bitangents, a trinodal one 4" (G1-Q (a), (b) are proofs of the bounds we
  need, from memory consistent with these counts).
- Not found in the sources searched: an explicit degree bound for the genus-1 curves of `V`; the double cover `Z`
  branched at the 256 nodes (or the statement that the nodes form an even set); the statement G1-E. Not searched:
  MathSciNet, zbMATH, MathPages, multimagie.com; MagicNumbers' archive beyond what p18/m3p recorded (it reports no
  genus-1 classification).

## 6. Kill tests and self-review (summary)

| claim | test | outcome |
|---|---|---|
| G1-B inequalities | positive controls (128 conics, genus 5/49/2305 curves, and the 16 centre curves treated the same way) | all satisfy all three for every `α ∈ [0,1]` |
| G1-B bookkeeping | second derivation via Langer's orbifold Euler numbers; equals Miyaoka for one nodal curve (identity) | holds |
| G1-B intersection numbers | `D² = 256d² − N2/2`, `D_Z² = 512d²` recomputed by hand on the conics over `α = 0` (component by component, with cross terms at the nodes) | agree (`−512`, `512`) |
| G1-B certificate | second implementation (`z_table3.py`, integer scan to `d = 800`) and float probe (`real_sigma_probe.py`) | same last survivor `d = 152` (`S1 = 173`) |
| G1-Z | two independent proofs (group `2^{1+8}`; explicit equation); numerology `χ(O_Z) = 160` twice | consistent |
| G1-n | conics over `α = 0` and curves over `a = b` (`m_P = 1`): `n_x = 4` counted directly | agree |
| G1-Q4 (Magma) | control configuration (covers of the centre line) found before the rank saturation; a buggy first generator detected by this control | control works; bug fixed and logged |
| configuration lists | self-review found a missing odd-point type (one odd line at a triple point); added | degree-4 list unchanged |
| searches | `F_p` controls: `b = 3` lines (the conics) and the centre line are found | pass |

Weakest links, in order: (1) Miyaoka's Remark G, read only through a summariser (G1-B and G1-E need it; without it
Miyaoka's inequality applies only to one component, which gives G1-B0 (corrected by g1f) — a bound `max(2304, B(σ))`
for `S1/d < 4 − 2√2`, `d ≤ 2304` for
curves missing the nodes — and nothing for `S1/d ∈ [4 − 2√2, ≈ 2√2]`, the region round 17 identified, §10.1); (2) the page-reader extraction of Theorem 1.3 (i) (cross-checked as above); (3) Magma
(externally trusted) for G1-Q4 and G1-S; (4) M3-16/M3-17 (tier D, unreviewed) only in G1-S.

## 7. Dead ends (time-boxed)

- Miyaoka on `Ṽ` alone, or on one component with the Hodge index: no bound (constant `1728/2^r` per component).
- Langer's orbifold BMY on `(V, αD)`: gives `d ≤ 22` but needs log canonicity at `α ≈ 2.4/d`, which can fail at heavily
  singular points; not removable with the tools here (G1-L conditional).
- The dual picture (the first integral `C(p,u)` restricted to `Γ^∨`, a multisection of the rational elliptic surface
  of the cubic pencil): `φ` is unramified at simple tangencies with cell lines; no usable constraint found.
- Adding the ramification curves to the curve in Miyaoka's inequality, or blowing up further points of multiplicity
  ≤ 2: only weakens the inequalities.
- Blow-up gains at heavy points other than the nodes: the adversarial configuration (multiplicity `≈ 0.14 d` at each
  of the 8 triple points, light elsewhere) avoids them; this is why the bound stops at 152.

## 8. Not done

- Degrees `6 ≤ d ≤ 152` in general (quintics are done, G1-Q5; `F_p`
  searches at `p = 7, 11` found nothing; sextics and higher: nothing exact).
- Removing the log-canonical hypothesis of G1-L (would give `d ≤ 22`).
- A person's check of Remark G in Miyaoka's printed paper.
- Ranks/points: no new curve of genus 1 was found, so nothing to compute.
- The elimination of §10.4 item 3 (rank locus over `ℚ` on 1977 lines, or over `ℚ(t)`); the 2 unlifted degree-24 tensors.
- Lean: none of this is formalised.
- (g1f) A non-Magma check of g1c's 39 quintic classes: Singular did not finish (§11); they rest on Magma only.

## 9. Files

Scratch `/home/claude/conductor/g1c/` (every script regenerates its `.txt`); g1f's revised copy `/home/claude/conductor/g1f/`
adds `G1B_NOTE.md`, `g1b_note_check.py`, `lowdeg/d5_crossref.py`, `lowdeg/refg1b_m9/`, `lowdeg/magma_g1f/`,
`lowdeg/prop/`, `lowdeg/sqrt_enc/` (§11):
`g1_degree_bound.py` (G1-B: invariants, the three inequalities, controls, survivors, certificate),
`h_group.py`, `z_explicit.py` (G1-Z, two proofs), `bmy_bound.py`, `bmy_table.py` (the Langer version, G1-L, and the
Miyaoka identity), `z_table*.py`, `real_sigma_probe.py` (second implementations / probes of the survivor scan),
`explore_dual*.py` (dead end), `search/` (`rat_b4.py`, `quartic_b0.py`, `d4_quartics.py`, `analyse_quartics.py`,
`p7_hits.py` and outputs), `lowdeg/` (`conics_s0.py`, `configs_d4.py`, `configs_d5.py`, `configs_d5all.py`,
`gen_magma_*.py`, `debug_ctrl.py`, `magma/` transcript), `structure/quotients.py`.
`r17check/` (§10): `eta20_check.py`, `check_more.py`, `rank_check.py`, `single_vs_orbit.py` and their `.txt` outputs.

## 10. Round 17 reconciliation (1 December 2026, 01:40–02:10 UTC; conductor's request)

Round-17 material read (untrusted, read-only, `/home/claude/untrusted/g1c/r17/`): `ROUND17_NOTES_2026-11-30.md` §1,
`round17_genus1_bound/GENUS1_BOUND.md` (G1-1..G1-9; there "G1-k" means round 17's items, not mine),
`round17_tensor_scan/TENSOR_SCAN.md` §1, §5 and the JSON data, one log of `round17_contracted_locus/`. No round-17
script was run; only the integer data of `new20_exact.json`, `new24_exact.json` was read, by my own code.

### 10.1 G1-B against round 17's G1-1..G1-3 and G1-9 (task 1)

- **No contradiction with G1-1..G1-3.** They show that `ω₄` alone (its regularity, the divisor identity, the local
  table) gives no degree bound; the model `E₀ × E₀ → ℙ¹ × ℙ¹` shows it. G1-B does not use `ω₄` at all. The model
  has Kodaira dimension 0, `K ≡ 0`, `3c₂ − c₁² = 0`: Miyaoka 1.3 (i) there reads `(α²/2)·C² ≥ 0` for a curve of
  genus 1, which holds for every curve. What G1-B needs and the model lacks: `K·D` growing linearly in `d` (general
  type) and a smooth surface on which the orbit-normalised constant `(3c₂ − K²)/(orbit size)` is below `9/2`
  (`Z`: `9/4`). Round 17's own conclusion to G1-3 ("any proof must use general type through an inequality of Miyaoka
  type") is exactly what G1-B does.
- **The real difference is round 17's G1-9, items 1–3** ("Miyaoka gives nothing on `Ṽ`; the orbifold form is an
  obstacle; at least `(2 − √2)d` cuspidal passages through triple points are not excluded by any tool"). G1-B uses
  two inputs G1-9 does not have:
  1. **Miyaoka's Remark G.** Re-read on 1 Dec 2026 ~02:00 UTC (EMS Press PDF of Publ. RIMS 44 (2008), page-summarising
     reader, fourth reading). Theorem 1.3 is stated for "a surface of non-negative Kodaira dimension (i.e., X is not
     a ruled surface)" (all surfaces smooth projective by the paper's convention) "and … an irreducible curve of genus
     g" — round 17's reading of the statement is right — and Remark G says, verbatim as extracted: "In the subsequent
     proof, we do not use the irreducibility of C. Theorem 1.3 (i) stays true for reduced reducible curve C = ΣC_i if
     we define the genus g(C) by g(C) − 1 = Σ(g(C_i) − 1)." Round 17 did not use Remark G. With it the whole
     `G`-orbit `D` (and its preimages on `Z`, `Z'`) is one curve: its self-intersection is known exactly, including
     the `−S2` terms from the exceptional curves, and the constant `3c₂ − K²` is shared by all its components.
     Theorem 1.3 needs Kodaira dimension `≥ 0`, not minimality, so `Z'` (a blow-up) is allowed.
  2. **Lemma G1-Z** (`Z`, smooth, branched exactly at the 256 nodes, `K_Z² = 1152 > c₂ = 768`). Round 17 had only
     `X_max`, smooth over at least 192 of the nodes; its "expected orbifold inequality" is Miyaoka on `Z`.
- **Quantitative agreement.** Round 17's threshold, `(2 − √2)d` cuspidal passages (each `m_P = 2`), is
  `S1/d ≥ 4 − 2√2 = 1.1716`; this is exactly the asymptotic threshold of my `F_Z`
  (`min_c [9/4 − 3c + (3/4)cσ + c²/2] < 0 ⇔ σ < 4 − 2√2`). Two independent derivations agree.
- **New (G1-B0, tier D): the part of G1-B that does not need Remark G.** One irreducible component on `Z`,
  Theorem 1.3 as stated, the Hodge index theorem on `Z` (`C² ≤ (K·C)²/1152`), worst case over `T = 2^r` and over the
  genus: a curve of genus 1 with `S1 = 0` has `d ≤ 2304`, with `S1 = 1` `d ≤ 1152`; in general
  `d ≤ max(2304, B(σ))`, `B(σ) = 1152(9 − 1.5σ)/(2(3 − 0.75σ)² − 9)`, for `σ = S1/d < 4 − 2√2`
  (`B(1) = 7680`, `B(1.1) = 18357`, `B → ∞` as `σ → 1.1716`; table in `r17check/single_vs_orbit.txt`).
  *Correction (g1f, REFG1B M2).* g1c allowed the preimage of a component `C` on `Z` to split (`C_Z = C' ⊔ C''`, each
  `≅ C`, `K_Z·C' = (3/2)Td`, genus 1, so only `d ≤ 2304`) only when `S1 = 0`, and tabulated `d ≤ 1153 … 1162` for
  `S1 = 2 … 12`. Wrong: `C̃_Z → C̃` is ramified exactly at the branches of `C` through nodes that meet `E_x` with odd
  intersection number (REFG1B: the deck involution `ξ ↦ −ξ` fixes a branch of `Z` at `y_x` exactly when the branch is an
  odd function of its parameter, i.e. has odd multiplicity, i.e. odd intersection with `e_x`). In terms of `Γ` at the
  triple point `P`: a branch meeting at least two of the three cell lines through `P` with odd intersection (local
  monodromy of order 4 in the Pauli group of order 16) always lifts ramified; a branch meeting exactly one of them oddly
  (e.g. type T1) always lifts unramified; a branch meeting none of them oddly can lift either way (an ordinary cusp at
  `P` whose tangent is not a cell line lifts ramified; a branch of multiplicity 4 with intersection numbers `(4, 4, 4)`
  lifts unramified; `ref20a/m2_monodromy.py`, numeric). So split preimages are possible for `S1 ≥ 2`, and the bound
  there is `max(2304, B(σ))` (the entries `S1 = 2 … 12` become 2304). For `S1 = 1` the only branch through a triple
  point is smooth, hence meets at least two of the three lines transversally, and every component meets some `E_x` over
  that point (by symmetry `C·Σ_x E_x = 128/N > 0`); so it lifts ramified and `d ≤ 1152` stands. (These sentences, from
  "Wrong:", are the replacement text of the review REF20A, finding M-1, applied by the integrator i20; g1f's version
  said "ramified exactly at the branches of `Γ` meeting at least two of the three cell lines through `P` with odd
  intersection", which is false for some branches meeting none of them oddly; no number changes.) The closed form: for
  `d > 2304` the minimising `α` lies in `(0, 1)` in both cases (split: `α* = 3/(d/512 + 9/2)`; non-split, `T = 1`:
  `α* = 2(3 − 3σ/4)/(d/128 + 9 − 3σ/2)`), the split case fails exactly for `Td > 2304` and the non-split one for
  `Td > B(σ)`; `single_vs_orbit.py` checks it on a sample (39568 survivors, no violation) and has a control (the old
  rule gives a different answer at `d = 2000`, `S1 = 2`). G1-B itself is not affected: the orbit version ranges over
  all `0 ≤ r ≤ N1`. So round 17's "obstacle" (G1-9 item 2) is removed by
  G1-Z for `σ < 4 − 2√2` without Remark G; the remaining region `σ ≥ 4 − 2√2` (round 17's counterexample shape) is
  excluded only by `F_Z'` (and `F_Ṽ`) with the exact orbit self-intersection, i.e. through Remark G. (Adjunction alone,
  `C² ≥ −K·C`, with `C² ≤ T(d² − S2)` and `S2 ≥ S1²/8`, also excludes `σ > 2√2·(1 + O(1/d))`.)
- **Verdict.** Neither side states something false. Round 17's G1-9 conclusion "none of the tools excludes it" is
  incomplete: Remark G (in the same paper) together with G1-Z excludes every curve of genus 1 of degree `d ≥ 153`
  (G1-B). If Remark G were misread or wrong, G1-B would shrink to G1-B0 and round 17's obstacle would stand exactly for
  `σ ∈ [4 − 2√2, ≈ 2√2]`. The single item a person should check is Remark G on the printed page (and that the proof of
  Theorem 1.3 (i) indeed does not use irreducibility).

### 10.2 Independent check of `η₂₀` (task 2, first half): `r17check/eta20_check.py` (own code, own criterion)

Criterion (derived here, not taken from round 17): along a cell line `f = 0` the cover is `w² = f`, `df = 2w dw`, so
the coefficient of `df^K ds^(m−K)` may have a pole of order `≤ ⌊K/2⌋`; at a triple point with lines `f₁, f₂, f₁ + f₂`
the local cover is a quadric cone, parametrised by `ξ ∈ ℂ²` via `f₁ = ((ξ₁² − ξ₂²)/2)²`, `f₂ = (ξ₁ξ₂)²`,
`f₁ + f₂ = ((ξ₁² + ξ₂²)/2)²` (group of order 16); the pull-back must be a polynomial tensor in `(ξ, dξ)` and must extend
over the exceptional curve of the resolution of `ℂ²/±1`. The last condition is tested twice: (a) the weight-`ν` part is
divisible by `θ^((m−ν)/2)`, `θ = ξ₁dξ₂ − ξ₂dξ₁` (the same as round 17's G1-6 and CUB's Lemma 2, re-derived from the
chart `s = ξ₁², u = ξ₂/ξ₁`, where `θ = s du`); (b) direct substitution into both charts of the resolution and the
requirement of no negative power of `v = √s`. Results (exact over `ℚ`, 645 s):

- `η₂₀` and `row1` (the other basis vector of the file) satisfy the pole conditions on **all nine cell lines**.
- `η₂₀` is regular at the nodes over **all five affine triple points** `(0,0), (±1,±1)`: weights `ν = 8, 12, 16`
  occur (local degree 17 or 18 at the point) and are divisible by `θ⁶, θ⁴, θ²`; tests (a) and (b) agree everywhere.
- Controls: `ω₄` (M3 §10.4) passes everywhere tested; **`ω₃` at `(x,y) = (−1,1)` (`E = 0, α = β`) fails** with
  `ν = 1`, `θ ∤ T₁` and `v^(−2) = s^(−1)`: exactly the simple pole along the exceptional curves that M3 §10.4 states;
  `η₂₀` with one coefficient changed fails a line test (`A₀ += y³⁰`) and the node test at `(0,0)`.
- Extension, `r17check/check_more.py` (same criterion, charts at infinity `(x, y) = (a/q, b/q)`, 667 s): `η₂₀` and
  `row1` are regular at the nodes over the **three triple points at infinity** and along the **line at infinity**
  (numerator divisible by `q^14`, resp. `q^10`); **all twelve exact degree-24 tensors** (`pp_1..9`, `mm_1..3`,
  `A_k = W_k Q_k` expanded) pass all nine cell lines, the nodes over all eight triple points (weights down to `ν = 8`,
  divisible by `θ⁸`) and the line at infinity. Negative control `η₂₀·(1 + x)` fails at infinity. Together with Hartogs
  at the 12 double points (where `V` is smooth) this is a complete independent check: **`η₂₀` and the twelve tensors
  are regular on `Ṽ`** (exact over `ℚ`; given my criterion and code, tier D).

### 10.3 The rank condition on my candidate curves (task 2): `r17check/rank_check.py`

Condition (re-derived): a regular symmetric `m`-differential restricts to a curve of genus 1 as `c·dz^m`, so along
the tangent lift `(x, y, u = dy/dx)` of the plane image the vector `N = (Σ_k A_k^(j) u^(m−k))_j` stays proportional
to a constant vector; hence `rank(N; N_x + uN_y; N_u) ≤ 2`, and `N = 0` for genus 0. Evaluated modulo `10⁹ + 7` at
four `𝔽_p`-points of each curve, with the 12 exact degree-24 tensors (`pp_1..9`, `mm_1..3`) and, separately, the
ratio `row1/η₂₀` (must be constant along a curve of genus 1):

| curve | rank (12 tensors; 9 `pp`) | `row1/η₂₀` | meaning |
|---|---|---|---|
| `F1`, `F2`, `F3` (binodal quartics, components of genus `≥ 3`, §3.2) | 3; 3 at all points | 4 different values each | excluded, consistent with G1-Q4 |
| `α = 0` (the conics, genus 0) | `N = 0` | — | positive control passes |
| `α = β`, `α = −β` (genus 5) | **2; 2** | not constant | in the rank locus of the 12 exact tensors (round 17: only the 14 tensors mod `p` remove them); excluded by `row1/η₂₀` |
| two random conics, a random cubic | 3 | not constant | negative controls |

(The centre line is a cell line, where all numerators vanish identically: no test there.)

### 10.4 What a complete proof of "the 16 centre curves are the only curves of genus 1" needs (task 2)

1. **A degree bound**: G1-B, `d ≤ 152` (tier D; Remark G as in 10.1; G1-Z; G1-n; exact certificate).
2. **Regular tensors over `ℚ`**: `η₂₀` and the 12 exact degree-24 tensors, regular on `Ṽ` (round 17's PARI checks
   and reviewer; independently my 10.2, complete for all thirteen tensors).
3. **The rank locus over `ℚ` on enough lines.** On one line `L` the elimination sees a curve `Γ` only at points of
   `Γ ∩ L` outside the special points of `L`: `L ∩` (nine cell lines) (whole fibres lie in the locus), `L ∩ {α = 0}`,
   `L ∩ {α = ±β}` (tangent lifts, and the "mirror" points), and `L ∩ {β = 0}` (outside the chart) — at most 13 points,
   all on 13 fixed special lines. A curve meeting `L` only there is invisible on `L`. So **one line, or 8 random lines,
   is not a proof** (it is good evidence, since a random line avoids the finitely many points of a given `Γ` on the
   special lines). With the degree bound it becomes finite: take `N` rational lines of a pencil through a point off
   the 13 special lines; a curve `Γ` (not a special line) invisible on all of them passes through `N` distinct points
   of the special lines, but meets them in at most `13d` points (Bézout). So `N = 13·152 + 1 = 1977` lines with an
   exact (over `ℚ`) proof that the locus over each line is only the special part suffice. Cheaper per line (round 17's
   own §7 (i)): exact vanishing orders over `ℚ` at the ≤ 13 special points plus the gcd degree modulo `p`. Alternative
   without the degree bound: one elimination over `ℚ(t)` for the generic line of a pencil (plus the finitely many bad
   `t`). Cost not estimated.
4. **The special lines themselves**: cell lines (M3-16/M3-17 and the paper's Proposition 6.2: only the centre line
   carries genus 1), `α = 0`, `β = 0` (genus 0), `α = ±β` (genus 5): `d = 1` is classified.
5. **A person** reading 1–4, in particular Remark G and G1-Z.

With all five, the list would be complete; nothing here is a claim that it is.

## 11. Changes by g1f (2 December 2026, after REFG1B)

Written by an AI model (g1f), not read by a person. Each item is a separate commit in `g1f/` (git log).

- **M1 (quintic case list).** `lowdeg/configs_d5all.py` and `configs_d4.py`: `canon()` now keys an odd point by
  (label, image point = the set of cell lines through it, odd set). Re-enumeration: **48** quintic classes
  (`configs_d5all_v3.json`), degree 4 unchanged (21, `configs_d4_v2.json`). `lowdeg/d5_crossref.py` (all checks pass):
  g1c's 39 are contained in the 48; the other 9 are exactly REFG1B's `configs_d5_missing9.json`; each of the 39 has a
  unit verdict in g1c's transcript; the old key merges the 48 to exactly 39 (kill test); the 9 have minimal `S1` 3
  (three) or 5 (six). The 9 are closed by
  1. REFG1B's exact SymPy computation (hand reduction of the row through the doubled triple point, then Gröbner bases
     over `ℚ`), copied unchanged to `lowdeg/refg1b_m9/` and **re-run by g1f: all 9 excluded** (every basis `[1]`,
     1.4–1042 s, `rerun_all.txt`). The hand reductions were read; patterns A and B re-derived in full
     (`A − B = −8q t³`, `A = t²(t − q)²`, `q² + 6q + 1 = 0`, `λ = q²`; resp. `A = −2q t³`, `q² = −1`, `λ = −1`), the
     factorisation and base-point arguments of patterns C and D checked; no error found.
  2. **Magma, one configuration per request: all 9 unit** (`lowdeg/magma_g1f/`, transcript `g1f_raw.txt`, 13 requests).
     G1C's generator unchanged (= REFG1B's `missing9_magma_NOT_SENT.m`) exceeded the 60 s limit on #1, so the requests
     use `lowdeg/prop/gen_prop.py`: G1C's system plus vanishing orders derived automatically (at an odd point over a
     special point, a line through it has order at least the smaller of two others' orders, rounded up to its parity);
     sound and tight by `prop_selftest.py`; unit in 0.14–2.67 s. Control request `g1f_ctrl.m`: the generator's
     equations vanish on an explicit degenerate solution and not on two perturbations.
  3. Singular (a third program, prop encoding): #1, #2, #4, #7, #8, #9 unit; #3, #5, #6 time out (120 s).
  So **G1-Q5 holds for all 48 classes by Magma** (39 g1c, 9 g1f) and **the 9 new classes also by SymPy** (and 6 of them
  by Singular). Not done: a non-Magma program for g1c's 39 (Singular did not finish with any strategy tried).
  G1-S: `S1 ≥ 2` and `S1 = 2 ⇒ d = 6` never depended on the 9; `d ≥ 6` now rests on all 48.
- **M2 (G1-B0).** §10.1 and `r17check/single_vs_orbit.py`: split preimages allowed for every `S1 ≠ 1`; bound
  `max(2304, B(σ))`; table `S1 = 2 … 12` now 2304.
- **S1.** G1-B is labelled "given Miyaoka's Remark G" (ledger; `G1B_NOTE.md`).
- **S2.** §2.2: the explicit equation is the proof of G1-Z; the group-theoretic construction is a remark, with the
  checked citation of Randell (Invent. Math. 69 (1982) 103–108; correction 80 (1985) 467–468).
- **S3.** G1-E (and G1-S) state that they rest on Remark G through G1-B at `S1 = 0`.
- **Nits.** §3.4 (g) indexing `E = t(e₁t³ + e₂t² + e₃t + e₄)`; the stale message of `configs_d5all.py`.
- **New:** `G1B_NOTE.md` (self-contained proof of G1-B for a referee, with the dependency table and the pages of
  Miyaoka 2008 to read) and `g1b_note_check.py` (every number recomputed from scratch; 28 checks pass).
