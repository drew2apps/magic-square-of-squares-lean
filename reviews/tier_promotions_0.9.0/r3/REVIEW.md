Separate AI review (Claude), not a reading by a person

# Review r3 of the w3 tier-C proposals: `low_degree/` and `thm96/`

Reviewer: a separate AI agent (Claude), session r3, 4 December 2026. I took no part in writing either proof. Material
read: `w3/ITEM_REPORT.md`, `w3/low_degree/PROOF.md`, `w3/thm96/PROOF.md` and their programs, line by line; for
comparison, the repository (`tierwork`, HEAD `2b489fc`, read only) `experiments/genus2/G2.md` §0–§4, §9, `q5/count_m*.txt`,
`LEDGER.md` ("Tiers"; the row "Genus 2–4 (agent g2)"), and the referee report `final-review/g1e_referee.md` §8. Nothing
of the writer's or of the repository was edited. Python 3.13, SymPy 1.14, python-flint 0.9 (exact integer ranks).

Files here: `scripts/` (my programs), `outputs/` (their outputs), `writer_reruns/` (the writer's programs rerun from a
copy in `/home/claude/scratch_r3/w3copy/`, with `python3 -I`), `SHA256SUMS`. My scripts use absolute paths under
`/home/claude/scratch_r3/` (where they were run); `run_all.py`, `sanity.py` import `indep_hT.py` from there.

## 0. Verdicts

| Item | Verdict | Tier C? |
|---|---|---|
| Genus 2–4 not over plane curves of degree ≤ 3; genus 2 and 4 not over rational plane curves of degree 4, 5 (`low_degree/`) | **holds, with gaps G1–G4** (all presentational; none affects a statement) | **yes, after the fixes G1–G4** (G1–G3 are one-line edits; G4 is LEDGER wording) |
| `H⁰(Ṽ, S²Ω) = 0` and `H⁰(Z, S²Ω_Z) = 0` (`thm96/`) | **holds, with gaps G5–G8** (citation / wording; no mathematical error found) | **yes, after the fixes G5–G8**; with this review's exact counts the mod-p step can be dropped (G6) |

No error was found in either proof. Every program of the writer reproduces its committed output byte for byte (apart
from timing lines); every number I recomputed independently agrees.

## 1. Checksums and reruns

`sha256sum -c SHA256SUMS`: all OK in both folders (7 files in `low_degree/`, 11 in `thm96/`; `ITEM_REPORT.md` is not
covered by either list). Reruns (`writer_reruns/`), each diffed against the committed output with the `real/user/sys`
lines removed: `conics_d2.py`, `cubic_d3.py`, `enum_configs.py 2 3 4 5`, `orbi_affine.py controls`, `2 --exact`, `2`,
`3`, `4`, `4 2305843009213693951`, `commutator.py`: **all identical**. (The machine was shared and loaded; `m = 4`
took about 11 min per prime.)

## 2. Item 1: `low_degree/PROOF.md`

### 2.1 Line by line

| Step | Verdict | Notes |
|---|---|---|
| Lemma 1.1 (a), (b) | holds | 8 progressions, 20 special points, 12 double points; recomputed (`configs_check.py` asserts 20 special points, 69 lines through ≥ 2 of them, 9 of them cell lines). |
| Lemma 1.1 (c) | holds, **wording (G1)** | "the union of the progressions through two cells has at most 7 elements" means "at most 7 of the 8 progressions pass through one of two given cells" (indeed ≤ 6). The conclusion "any 7 cells contain a progression" is right. |
| Lemma 1.2 | holds | |
| Lemma 2.1 (a) (Lemma A, any `h`) | holds | Kummer: `A ≅ L^{2^{8−r}}`; the local criterion "some `v_P(L_c)` odd ⇔ `P` odd" is correct because by 1.2 (d) some `v_P(c) = 0`; Riemann–Hurwitz gives `2g − 2 = 2^r(2h − 2) + 2^{r−1}b`. This answers the referee's item (1) for `h ≥ 1`. |
| Lemma 2.1 (b)–(d) | holds | (d): for `ℂ(ℙ¹)` a function is a square iff its divisor is even; `[L_c] ↦ u_c + u_{c₀}` injective. |
| Lemma 2.2 (cell lines: 1, 5, 17) | holds | `b = 4, 5, 6`, `r = b − 1`. |
| Lemma 2.3 (targets) | holds | I re-solved `2^{r−2}(b − 4) ∈ {1,2,3}` and `2^{r−2}b ∈ {1,2,3}`. The `h = 1` row keeps `b = 1` (`(1,2)`, `(1,3)`), which G2.md excludes; harmless (a superset). |
| Lemma 3.1 (Lemma P) | holds | `deg p = d − m_Q`; `L_c/L_{c'} = φ²` because constants are squares. |
| Lemma 3.2 (a), (b) | holds | (b): `σ = (s_a : s_b : s_m)` lands on the smooth conic `X² + Y² = 2Z²`; `O(1)` has degree 2 on it, so the coprime forms have degree `2 deg σ ≥ 2`. Holds for empty `u` too. |
| Lemma 3.2 (c), `d = 4` only | holds | The two conics `{h_i(q²) = 0}` in `ℙ(S²)`: not all of `ℙ²` (squares span `S⁴`); the same conic ⇒ proportional forms ⇒ dependent `h_i` (also when the conic is a double line); a common line ⇒ `W = ⟨q₀², q₀q₁, q₁²⟩` ⇒ `Γ` a conic. Bezout: ≤ 4. |
| Prop. 4.1 (`d = 1`) | holds | `g = 1 + 2^{b−3}(b − 4)`, `b = 3..9`: 0, 1, 5, 17, 49, 129, 321. |
| Prop. 4.2 (`d = 2`) (i)–(iii) | holds | (iii) "with `∅` in the span" means "`∅` is a value, so the affine rank is the linear rank of `u₁, u₂, u₃`"; fine. |
| Prop. 4.2 (iv) | holds | Graph rank over `𝔽₂` = `b − #components` (valid because `n_t ≥ 1`, so the affine rank is the linear rank); components of sizes 2 and 3; ≤ 4 edges; `n_t ≥ 5`; five tangent cells with no progression determine `Γ*`. The 18 conics: **recomputed independently** (`conics_check.py`: conic through the five dual points by a null space, `Γ` as the adjugate, intersection points of every non-tangent cell line with `Γ` found explicitly to 60 digits and grouped, `r` as an `𝔽₂` rank): 18 distinct conics, data `(n_t, b, r, g) ∈ {(5,7,4,13), (5,8,4,17), (6,6,3,5)}`, none with `(b, r) = (5, 3)` — identical to `conics_d2_out.txt`, conic by conic. |
| Prop. 4.3, smooth cubics | holds | `3 − m_Q` even and positive forces `deg φ = 1`. |
| Prop. 4.3 (i)–(iii) | holds | The counting `n₁ + 3n₃ ≤ 15`, "four singletons are affinely independent", the forced structure `u_{d_k} = {y, z, x_k}`, and the partition argument (rows or columns). Recomputed: exactly 2 partitions of the cells into three progressions, 10 pairs `(P₀, partition)`, 3 orbits under `D4` (`cubic_check.py`). |
| Prop. 4.3 (iv) | holds | I checked by hand and by program that `T = (0:0:1)` is `P₀`'s triple point and `T_k = (−k:1:0)` the row's, in all three coordinate systems; the parametrisation `(sQ : tQ : −K)` satisfies `ZQ + K = 0` identically and is birational. |
| Prop. 4.3 (v) | holds | `(s + it)` divides `f*l_c`; a quadric with only even zeros off `x_i` has zero discriminant. **Recomputed independently** from the parametrisation in `(E, α, β)` (not from the writer's `λ`-formulas): the three identities `ΣD = 6κ², 6κ², 12κ²` hold, and solving for all constant combinations `Σ g_c D_c = κ²` gives a one-parameter family in each case containing the writer's (`cubic_check.py`). So `κ = 0`, contradiction. |
| Prop. 4.4 (`d = 4`, `h = 0`) | holds, **gap G2 (one line)** | Class sizes `≤ 4` (empty `u`, 3.2 (c)), `≤ 2` (`|u| = 2`), `1` (`|u| = 4`). For `r = 2` the text says "three classes with non-empty `u₁, u₂, u₃` holding at least 5 cells"; it should say why there are three: with `∅` and at most two other classes there are at most `4 + 2 + 2 = 8` cells. Then `u₃ = u₁ + u₂`, `b ≤ 4`. |
| Prop. 4.5 (`d = 5`, `h = 0`) | holds | Partitions of 9 into ≤ 4 parts of size ≤ 3 are exactly `(3,3,3)`, `(3,3,2,1)`, `(3,2,2,2)`; in `(3,3,2,1)` the class of 2 has `|u| ≤ 3`, so `u₃ = S`, `u₄ = S ∪ {x, y}`, `|v_x| ≥ 4`; in `(3,2,2,2)` `|v_x| ≥ 5`. |
| Proof of the Theorem | holds | Every irreducible conic is smooth, every irreducible cubic smooth or rational; cell lines by 2.2. |
| §5 N1–N7 (cross-check) | holds | N2, N6, N7 proofs correct (N7: `δ_Q ≥ n(n−1)/2` from pairwise branch intersections). |

### 2.2 Recomputed counts (cross-check, §5)

`configs_check.py`, my own enumeration with a different algorithm (depth-first search over multisets of the 53 types
with incremental `𝔽₂`-span pruning `dim(span + ⟨𝟙⟩) ≤ 4`, `|u_c| ≤ d`; canonical form under `D4`; N1–N7 coded from
G2.md §4.1's prose), `outputs/out_configs.txt`:

| `d` | N1–N3 | N1–N7 | breakdown |
|---|---|---|---|
| 2 | 139 | 10 | 138 × (5,3,3), 1 × (6,2,3); all 10 (5,3,3) |
| 3 | 14 | 3 | (5,3,3) × 10, (7,2,4) × 2, (5,2,2) × 2; 3 × (5,3,3) |
| 4 | 261 | 176 | (5,3,3) × 239, (6,2,3) × 22; 176 × (5,3,3) |
| 5 | 26 | 20 | (5,3,3) × 20, (7,2,4) × 4, (5,2,2) × 2; 20 × (5,3,3) |

All eight of G2.md's counts and the writer's breakdowns are reproduced (also "N1–N3 + N5": 10, 3, 188, 20 as in
`enum_configs_out.txt`). No genus-2 or genus-4 configuration survives N5 for `d ≤ 5`, consistent with §4. The
writer's remark that G2.md's row `d = 2` ("all (5,3,3) except one (6,2,3)") describes the 139, not the 10, is correct.

### 2.3 Scope, dependencies, what the referee asked

- Exclusions are correct: genus 3 at `d = 4, 5` (rational) is not claimed; `h ≥ 1` at `d = 4, 5` is not claimed;
  Lemma C (c) is proved for `d = 4` only and only used there. Nothing depends on Miyaoka's Remark G or on M3-12
  (Lemma 2.2 is proved here; it agrees with H1 Prop. 2.2).
- The referee (§8) asked for (1) a review of Lemma A for `h ≥ 1`, Lemmas B, C, N1–N7 — done here, all hold; (2) the
  in-tree `configs.py` run beyond `d = 3` — not done by the writer, but replaced by two independent enumerations (the
  writer's and mine) that reproduce the counts; (3) a rerun of `verify.py`/`verify3.py` — not done, and **not needed**:
  the proof no longer uses the Gröbner verdicts (Props. 4.2–4.5 are hand proofs plus two exact SymPy-free programs,
  now also checked with SymPy here). See G4.
- **G3:** the enumeration of §5 is a cross-check "not used by the proof"; that is true and should stay so in the
  LEDGER (the proof of `d = 4, 5` is Props. 4.4, 4.5, not the counts).

### 2.4 Gaps (item 1)

- **G1** Lemma 1.1 (c): reword "the union of the progressions through two cells has at most 7 elements" as "at most 7
  (in fact 6) of the 8 progressions pass through one of two given cells, so one progression avoids both".
- **G2** Prop. 4.4, case `r = 2`: add the line "with the class `∅` and at most two other classes there are at most
  `4 + 2 + 2 = 8` cells, so there are three non-empty classes".
- **G3** The `(1,2)`, `(1,3)` entries of Lemma 2.3's `h = 1` row: add "(G2.md shows `b = 1` is impossible; kept here
  as a superset)" next to the table, not only below it — purely cosmetic. (Also the phrase "`∅` in the span" in
  Prop. 4.2 (iii): "`∅` is one of the values".)
- **G4** LEDGER wording: state that G2.md §4's Gröbner/Magma verdicts and Lemma C (c) for `d ≥ 6` are **not** part of
  the tier-C item and stay tier D; the proposed text does say "C (c) for degree 4", but should add "the
  `verify.py`/`verify3.py`/Magma runs of G2.md §4.1 are not used".

**Verdict, item 1: holds, with gaps G1–G4. May be raised to tier C after G1–G4 (wording only), with the LEDGER text
below.**

## 3. Item 2: `thm96/PROOF.md`

### 3.1 Line by line

| Step | Verdict | Notes |
|---|---|---|
| Lemma 1.1 (local structure; 256 nodes) | holds | Over a triple point `l_m = (l_i + l_k)/2` gives the cone `z_i² + z_k² = 2z_m²`; `2⁶/2 = 32` points over each of 8 triple points. |
| Lemma 2.1 (character decomposition) | holds | The eight `L_c` are pairwise non-associate primes; `y_S ↦ χ_T` is a bijection onto the even sets. |
| Lemma 2.2 (i)–(iii) | holds | (iii) checked: `ϖ² = u/(1+u)`, `du = 2ϖ(1 − ϖ²)^{−2}dϖ`, `v_D(φ_T) = −(|T| − ε₀₀)`. |
| Lemma 2.3 (local conditions; replaces `lem:ram`) | holds | Hartogs on the smooth `V^sm` reduces regularity to codimension 1; the three kinds of divisor are exhausted; the inequalities `ε_c + 2v(g) + m − k ≥ 0` and `−(|T| − ε₀₀) + 2v_u(h_j) + m − j ≥ 0` are right. I also checked that the condition (Rc) does not depend on the chart: with a uniformiser `w` with `w² = t·(unit)` only, the change from `dt^{m−k}ds^k` to `w^{m−k}dw^{m−k}ds^k` is triangular with unit diagonal, so the same inequalities are necessary and sufficient (this is what makes my second implementation, in another chart, a test of the same statement). |
| Prop. 2.4 (linear system, degree bound) | holds | `h_j = (−1)^{m−j}u^{j−2m}Σ_{k≥j}C(k,j)v^{k−j}f_k` re-derived; `ρ_j(D_g) ≥ ⌊j/2⌋ + m − j ≥ 0`; the top-degree argument (descending from `S_m = F̃_m`) is correct. |
| Theorem 2.5 (a), (b) | holds | See §3.2: **exact over `ℚ`** in this review, by a second construction. |
| Controls | holds | Rerun: `ω₄ ∈` kernel (`m = 4`, `T = ∅`), `ω₃ ∈` kernel; three perturbations rejected. |
| Corollary 2.6 (`Ṽ`) | holds | Restriction to the dense open `V^sm` is injective on sections of a locally free sheaf. Uses only `m = 2`. |
| Lemma 3.1 (`Z`; G1-Z re-derived) | holds, **citation gap G5** | (a) `f_P f̄_P = 2z_m²`, `f_P + f̄_P = 2z_i`, so `div F = 2(ΣR_P⁻ − 4R₀₀)`; locally `F = e·h²`, `O[√e]` étale. (b) At a node every factor of `F` is in `ℂ{ξ}^{ev}` (I checked the three cases `m_Q ∉ P`, `m_Q ∈ P`, and `z₀₀`; also the case where an outer cell of `Q` is a cell of `P`, which the text covers implicitly since `z_i, z_k, z_m` are even); `√F = ξ₁√(2e)h` is odd. The step "normalisation commutes with passing to the analytic local ring" is a standard fact but is quoted loosely (see G5). (c) correct. |
| Lemma 3.2 (`H` extraspecial) | holds | `σ_c*F = s_c²F` checked in both cases (`c = k_P`: ratio `(√2z_m/f_P)²`; `c = i_P`: `(I√2z_m/f_P)²`); the three commutator cases (`a ∉` common progression; `a = m_P`; both outer, `δ_a/δ_b = −1`) re-derived by hand. `𝔽₂`-rank of `B`: **recomputed** (`comm_check.py`): rank 8, radical `{0, 𝟙}`, degrees 8/6/4. |
| Lemma 3.3 (representations) | holds | 257 classes; `χ_ρ = 0` off the centre; `ρ ⊗ ρ` regular on `G`. (As the referee notes, only reality of `χ_ρ` is needed; here it is real since it is 0 off the centre and ±16 on it.) |
| Prop. 3.4 (`ι`-invariants = `H⁰(V^sm, ·)`) | holds | `Z ∖ Z°` = 256 points on the smooth `Z` (Hartogs); `Z° → V^sm` finite étale with group `⟨ι⟩` (descent). No local computation at the branch points is needed because `Z` is smooth there; this is the correct replacement of "orbifold differentials": on `(V, nodes)` they are by definition the sections over `V^sm`, and those are exactly the `ι`-invariant sections on `Z`. |
| Theorem 3.5 (part (b)) | holds | See §3.3. |
| Remark 3.6 (route through `Z'`) | holds | Not needed. |

### 3.2 The counts, recomputed

`scripts/indep_hT.py` (with `run_all.py`): a second construction written from the mathematics, not from either
program. Differences from `orbi_affine.py`: the line at infinity is the **non-cell line** `λ = E + 2α + 5β`, so all
nine cell lines (the centre line included) are affine and get the same condition, the line at infinity is unbranched
(`v(φ_T) = −|T|/2`, condition `v_u(h_j) ≥ |T|/2`); `φ_T = ∏_{c∈T} z_c / λ^{|T|/2}`; the frame changes and the
expansion at infinity are done by multiplying 1-forms with polynomial coefficients (no binomial formula is used); the
degree bound is the generous `N = deg P − m` (I derived `deg F_k ≤ deg P − m − |T|/2` by the top-degree argument, and
checked `N + 2` gives the same `h`: `outputs/out_sanity.txt`); ranks are **exact over `ℚ`** (`flint.fmpz_mat.rank` on
the denominator-cleared integer matrix).

Sanity: `m = 0` gives `h = 1` for `T = ∅` and 0 otherwise; `m = 3`, `T = {(±1,0),(0,±1)}` gives 1 (`ω₃`); `m = 4`,
`T = ∅` gives 6 (MS's six of `H₄`).

Results (`outputs/out_m2_exact.txt`, `out_m3_exact.txt`, `out_m4_exact.txt`; all exact over `ℚ`):

- `m = 2`: `h_T(2) = 0` for all 256 characters.
- `m = 3`: 0 for 255 characters; 1 for `T = {(−1,0),(0,−1),(0,1),(1,0)}`.
- `m = 4`: **`h_T(4) = 0` for exactly 245 characters**; `h = 6` for `∅` and `h = 1` for each of the ten sets
  `{c, 00}` (8) and `{(−1,−1),(1,1)}`, `{(−1,1),(1,−1)}`; total 16.

`compare.py` (`outputs/out_compare.txt`): my exact values equal the writer's tables **character by character** for
`m = 2` (exact), `m = 3` and `m = 4` (both primes). They also agree with the repository's `q5/count_m4.txt` (by `D4`
orbit: 6, and 1 on the orbits of `{corner, 00}` ×4, `{edge, 00}` ×4, diagonal pairs ×2; `count_m2.txt`: 0). So three
implementations by three authors, in two charts, agree, and the writer's mod-p upper bounds are in fact the exact values.

On the direction of the inequality (checked as asked): for an integer matrix `A`, `rank_{𝔽_p}(A mod p) ≤ rank_ℚ(A)`,
so the printed `n − rank_p` is an **upper bound for the kernel dimension `h`**; a printed 0 proves `h = 0`. The
program reduces the integer entries themselves (`x % p`, no denominators: the frame changes have `i, j ∈ {±1}`), and
the two moduli are primes. The argument is valid; with this review it is also unnecessary.

### 3.3 Part (b), inference by inference

1. `A = A⁺ ⊕ A⁻` (`ι` central, order 2, characteristic 0): valid.
2. `A⁺ ≅ H⁰(V^sm, S²Ω) = 0`: Prop. 3.4 and the `m = 2` count. Valid.
3. `A⁻ ≠ 0` ⇒ `A⁻ ⊇ W ≅ ρ`: every `H`-module with `ι = −1` is a sum of copies of `ρ` (Lemma 3.3). Valid.
4. `μ : S²W → H⁰(Z, S⁴Ω)^ι ≅ H⁰(V^sm, S⁴Ω)` is `H`-equivariant, `G`-equivariantly identified: valid (Prop. 3.4 for
   `m = 4`).
5. `S²W ⊂ W ⊗ W ≅` regular rep of `G` ⇒ each `χ_T` occurs at most once in `S²W`; the `χ_T`-part of the image lies in
   `H⁰(V^sm, S⁴Ω)_T`, zero for 245 `T` ⇒ `dim μ(S²W) ≤ 11`. Valid (any labelling convention of characters gives the
   same, since every character occurs once in the regular representation).
6. `N ≤ 11` quadratic forms on `ℂ¹⁶` have a common non-zero zero (projective dimension theorem in `ℙ¹⁵`, dimension
   `≥ 4`). Valid (any `N ≤ 15` would do).
7. `w ≠ 0`, `w² = 0` contradicts `S^•Ω_Z` being a sheaf of domains on the integral `Z` (at the generic point it is
   `ℂ(Z)[dx, dy]`; a non-zero section of a locally free sheaf is non-zero there). Valid.
8. Birational invariance is used only in Remark 3.6, not in the proof. The statement for `Ṽ` comes from Corollary 2.6
   with the `m = 2` count only.

### 3.4 Scope and dependencies

- Not claimed, correctly: twists by characters of `π₁(Z)`; exact values of the 11 remaining `h_T(4)` (now known
  exactly: 6, 1 × 10, not needed).
- No dependence on Miyaoka's Remark G. No dependence on the M3-12 paper: `lem:ram` is replaced by Lemma 2.3, Prop. 2.4
  and Prop. 3.4; `ω₃`, `ω₄` from MOONSHOT_M3 enter only as program controls. G1-Z is re-derived (Lemma 3.1).
  `thm96/PROOF.md` cites `../low_degree/PROOF.md` Lemma 1.1 (the arrangement): the two folders must be promoted
  together, or the lemma copied (G8).

### 3.5 Gaps (item 2)

- **G5** Lemma 3.1 (b): give a precise reference for the step "normalisation commutes with completion / analytic
  localisation" (e.g. for an excellent local domain `O` with normalisation `O'` in a finite extension, `O' ⊗_O Ô`
  is the normalisation of `Ô` in `Ô ⊗_O L`, Matsumura, *Commutative Ring Theory*, §32–33 / EGA IV 7.8.3; and the
  comparison of `ℂ{ξ}` with `ℂ[[ξ]]`), or argue formally throughout. Standard; not an error.
- **G6** Theorem 2.5 (b) and the LEDGER text: either keep "ranks modulo `10⁹ + 7`, an upper bound", or (better) cite
  this review's exact recomputation over `ℚ` (`reviews/r3/outputs/out_m4_exact.txt`, a second construction in another
  chart) and say "exact over `ℚ` by two constructions (w3 modulo two primes, r3 over `ℚ`)". Add `rank_{𝔽_p} ≤ rank_ℚ`
  to "rests on" only if the mod-p route is kept.
- **G7** Lemma 3.1 (b), case `m_Q ∉ P`: add half a sentence that `f_Q` is even even when an outer cell of `Q` lies in
  `P` (because `z_i, z_k, z_m` are even: `z_i = ξ₁² + ξ₂²`, `z_k = (ξ₁² − ξ₂²)/I`, `z_m = √2ξ₁ξ₂`).
- **G8** Packaging: `thm96/PROOF.md` depends on `../low_degree/PROOF.md` Lemma 1.1; promote both or copy the lemma.
  `ITEM_REPORT.md` is not in either `SHA256SUMS`.

**Verdict, item 2: holds, with gaps G5–G8. May be raised to tier C after G5–G8 (citation and wording only).**

## 4. Proposed LEDGER wording (my edits of the writer's)

**Item 1.** "**Genus 2–4 not over plane curves of degree ≤ 3; genus 2 and 4 not over rational plane curves of
degree 4 or 5** (w3, 4 December 2026; separate AI review r3): an irreducible, non-exceptional curve on `Ṽ` of geometric
genus 2, 3 or 4 does not lie over a plane curve of degree `≤ 3`; one of genus 2 or 4 does not lie over a rational plane
curve of degree 4 or 5. Written proof (Kummer genus formula for any genus of the plane curve; Lemmas P and C, C (c) for
degree 4 only; a case analysis by degree) and two exact programs (the 18 conics tangent to five cell lines; three
discriminant identities for rational cubics), both recomputed by the review with SymPy. Two independent enumerations
(w3, r3) reproduce G2.md's counts 139/14/261/26 and 10/3/176/20 (cross-check, not used). Not covered: genus 3 over
rational quartics and quintics; non-rational quartics and quintics; Lemma C (c) for `d ≥ 6`; G2.md §4.1's
Gröbner/Magma verdicts are not used and stay tier D | C | `experiments/genus2/tierC/low_degree/` | standard facts only
(no Remark G, no M3-12)".

**Item 2.** "**`H⁰(Ṽ, S²Ω) = 0`, and `H⁰(Z, S²Ω_Z) = 0` for the double cover `Z` branched at the 256 nodes** (G2.md
Theorem 9.6; w3, 4 December 2026; separate AI review r3): written proof of the character decomposition of symmetric
differentials on the smooth locus `V^sm` with explicit local conditions along the nine cell lines (replacing the input
G2.md took from M3-12's `lem:ram`), of `Z` (G1-Z re-derived) and of its group (extraspecial `2^{1+8}`); counts:
`h_T(2) = 0` for all 256 characters and `h_T(4) = 0` for 245 characters, exact over `ℚ` (w3: `m = 2` over `ℚ`, `m = 4`
modulo two primes as upper bounds; r3: all exact over `ℚ` by a second construction in another chart, equal character
by character). The statement for `Ṽ` uses only the `m = 2` count. Twists by characters of `π₁(Z)` are not covered | C |
`experiments/genus2/tierC/thm96/` | standard facts only (no Remark G; M3-12 and G1-Z not used as inputs)".

## 5. Commands (from `/home/claude/scratch_r3/r3/`)

- `python3 -I indep_hT.py 2 exact` (≈ 30 s); `python3 -I run_all.py 3` (5 min, loaded machine); `python3 -I run_all.py 4`
  (11 min, 3 workers, loaded machine); `python3 -I sanity.py`; `python3 -I compare.py`;
- `python3 -I conics_check.py` (2 s); `python3 -I cubic_check.py` (2 s); `python3 -I comm_check.py`;
- `python3 -I configs_check.py 2 3 4 5` (2 min 42 s).
