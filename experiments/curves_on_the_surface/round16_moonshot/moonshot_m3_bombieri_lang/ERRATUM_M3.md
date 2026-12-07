Written with Claude (an AI model) for this project (agent i17h).

# Erratum to `MOONSHOT_M3.md` (research round 16): the node criterion of §10.1 (4) holds in one direction only

Integrator's note of run 17 (agent i17h, 30 November 2026, UTC). `MOONSHOT_M3.md` beside this file is kept as the
research session delivered it; this note records a correction to it and traces what the correction touches. Sources:
the independent verification m3v (`reviews/review_m3v.md`, item 1 and item 1b; programs in
`../m3_verification/`) and the round's own review (`../moonshot_m3_check/REVIEW_M3.md`, fix F1), which found the
same defect independently.

## 1. The error

§10.1 (4) ends: "So the tensor has a pole of order at most `(m − ν)/2` along `E_p`, and it is **regular along `E_p`
if and only if `ν ≥ m`**, i.e. `δ ≥ −m/2`."

- The **"if"** is correct: a term of degree `ν` in `ξ` becomes `z^((ν+2l−m)/2) dz^(m−l) dη^l` on the blow-up, so
  `ν ≥ m` suffices (m3v and REVIEW_M3 re-derived it).
- The **"only if" is false.** The leading form can be regular although `ν < m`, when its contraction with the radial
  vector field vanishes. Counterexample (m3v): `(ξ₁dξ₂ − ξ₂dξ₁)·dξ₁²`, with `m = 3`, `ν = 1`, invariant under `±1`. In
  one chart of the blow-up it is `¼ dη·dz²`, in the other `−¼η′²dz′²dη′ − η′z′dz′dη′² − z′²dη′³`: regular along `E_p`.

Replacement text (m3v's, exact), for the last two sentences of §10.1 (4): "So the tensor has a pole of order at most
`(m − ν)/2` along `E_p`; in particular it is regular along `E_p` if `ν ≥ m`. The converse fails in general (the
contraction of the leading form with the radial vector field can vanish; e.g. `(ξ₁dξ₂ − ξ₂dξ₁)dξ₁²` has
`ν = 1 < m = 3` and is regular). ∎"

## 2. What does not change: Theorem M3-12

M3-12 (§10.5) uses only the "if": `ω₄` has `ν = 4 = m` at each of the eight triple points (checked exactly by m3v
in PARI on the blow-up charts, orders `0, 1, 2, 3, 4` of the coefficients of `dt^(4−k) ds^k`, and in Magma through the
`ξ`-cover, order exactly 4; and by REVIEW_M3 in its own coordinates). **M3-12 stands**, and so do its corollaries
(no non-constant rational family of magic squares of nine distinct squares over `ℂ`, that is, no non-constant rational
map `ℙ¹ → V`, families being taken up to a common factor (wording of run 18, §7); the 128 conics are all the
conics on `V`). The other uses of the criterion in §10 that bound a pole from above are the "if" direction and
are not affected: §10.6 (`H_6`, poles of order at most 2; "every rational curve meets the exceptional curves at
least 6 times") and the `ω₃` statement of §10.6.

## 3. What is affected: statements that use the "only if" to exclude tensors

These compute the subspace of tensors with `ν ≥ m` at every node, which is contained in the subspace regular on `Ṽ`
and may be smaller. Each holds as a statement about the `ν ≥ m` subspace; as a statement about regularity on `Ṽ` it
is **retest pending** unless marked otherwise.

| place | statement | status |
|---|---|---|
| §10.3, last column, `m = 1, 2, 5` (trivial character) | 0 | **holds**: the whole space `H_m` is 0 there |
| §10.3, last column, `m = 4` | 1 (`ω₄`) | **holds**: m3v computed the subspace of `H_4` regular on all 256 exceptional curves with the exact criterion (`../m3_verification/v1c_m4_space.py`: 240 conditions of rank 5 on the bundle's 6-element basis, whose dimension 6 was not recomputed): dimension 1, spanned by `−½ ω₄` (`v1d_m4_identify.py`) |
| §10.3, last column, `m = 6` | 0 | for `ν ≥ m` only; retest pending |
| §10.3, last column, `m = 8` | 1 (contains `ω₄²`) | for `ν ≥ m` only; retest pending |
| §10.4, `ω₃` "regular on `Ṽ` except for simple poles along the 64 exceptional curves over `E = 0, α = ±β`" | the poles exist | **holds**: m3v checked the poles directly (`v1b_controls.py`: simple poles over `[0:1:±1]` only) |
| §10.7, last sentence: none exists "in degrees 2, 3, 5, 6 for the trivial character or in degrees 2, 3 for any character" | no second regular tensor | **holds** for degrees 2, 3, 5 (the spaces are 0, or the one tensor `ω₃` has poles); degree 6 for `ν ≥ m` only, retest pending |
| §11.1 (M3-S), row "of which regular on `Ṽ`": `m = 4` in the ten characters of two lines ("`ν = 0` or 2 at some node") | 0 | for `ν ≥ m` only; retest pending (m3v rechecked the trivial character only) |
| §11.1 (M3-S), same row, `m = 5, 6, 7, 8` (all characters) | 0, 0, 0, 1 (`ω₄²`) | for `ν ≥ m` only; retest pending |
| §11.1 (M3-S), row "vanishing on `H`, on the exceptional curves, or on the conics" | 0 for `m ≤ 8` | computed inside the `ν ≥ m` subspace: holds for `m ≤ 3` and for `m = 4`, trivial character (`ω₄` vanishes on none of them); otherwise retest pending |
| §11.1, consequences 1 and 2 ("no second regular tensor for `m ≤ 8` other than `ω₄²`, in any character"; "no vanishing section for `m ≤ 8`"), consequence 3 ("the first such `m` … is ≥ 9"), the kill-test verdict at the head of §11 and the second bullet of §11.7 | as stated | proved only for tensors with `ν ≥ m` at every node; with the exact criterion only for `m ≤ 3` (all characters) and `m = 4` (trivial character): the first `m` with a section of `S^mΩ(−H)` is at least 4 as rechecked, at least 9 among tensors with `ν ≥ m`; retest pending |
| `ROUND16_NOTES_2026-11-30.md` (Goal 3, "Genus 1"), `NOTES.md` of `moonshot_m3_bombieri_lang/` (M3-S line) | "only `ω₄` and `ω₄²` are regular on `Ṽ` among all 256 characters for `m ≤ 8`" | the same restriction |

Replacement texts (m3v's, exact): §10.3, header of the last column → "with `ν ≥ m` at every node (sufficient for
regularity on `Ṽ`), trivial character", and under the table: "For `m = 4` the subspace of `H_4` regular on `Ṽ` (exact
criterion) is also `⟨ω₄⟩` (m3v, `v1c_m4_space.py`)."; §11.1, row "of which regular on `Ṽ`" → "of which with `ν ≥ m` at
every node"; first consequence → "no second tensor with `ν ≥ m` at every node for `m ≤ 8` other than `ω₄²`, in any
character (regular tensors with `ν < m` at some node were not excluded for `m ≥ 5`)". (To that last parenthesis add:
"nor, for `m = 4`, in the ten characters of two lines".)

The direction of the error matters for what it can change: if the retest finds more regular tensors than the
`ν ≥ m` counts, the method gets **more** constraints on curves of genus ≤ 1, not fewer. No statement that a curve
exists, and no statement that a curve does not exist, rests on the "only if".

## 4. The genus-1 statements M3-14 to M3-17: which rely on the affected counts

Traced from `MOONSHOT_M3.md` §10.7 and §11.2–11.4, statement by statement. **None of them uses the "only if" or the
counts of §3 above.** Each uses `ω₄` alone: its regularity on `Ṽ` (the "if", with `ν = 4` exactly, confirmed by m3v in
PARI and Magma), §10.1 (5) (re-derived by m3v and REVIEW_M3) and the closed form of `ω₄`.

| statement | what it uses | affected by this erratum | reviewed |
|---|---|---|---|
| M3-14, first statement (§10.7; §11.2): on a curve of genus 1, `ω₄` has no zero; no curve of genus 1 is a leaf | regularity of `ω₄`; §10.1 (5); the list of leaves (proof of M3-12); the genera over the rational leaves (0, 5, 49, 17, 5; m3v `v3_genera.py`); the genus 2305 of the preimage of every smooth leaf (`sd_genus1.py` step 4) | no | REVIEW_M3: holds, with its fix F5 (on the centre line the four odd points are three crossings and one cusp of contact 3; §11.7 makes the same correction); the genus 2305 of §11.2 was recomputed by no second agent |
| M3-14, second statement (§10.7): a curve of genus 1 avoiding the 256 nodes, not over a cell line, has its image in a member of a 5-dimensional linear system of plane sextics | the six tensors of `H_4` restricted to curves that avoid the nodes (no node criterion) | no | not reviewed (REVIEW_M3: not checked) |
| M3-15 (§11.3): local structure of a curve of genus 1 | the closed form of `ω₄`, its pole orders along the cell lines and at the double points (`sd_genus1.py` steps 5, 6), `ω₄` of order exactly 4 at the nodes in the `ξ`-chart, and `c ≠ 0` from M3-14 | no | not reviewed |
| M3-16 (§11.4): no line and no smooth conic other than the centre line carries a curve of genus 1 | M3-15; `sd_genus1.py` step 3; `sd_conics.py` (2691 conics) | no | not reviewed |
| M3-17 (§11.4): no irreducible plane cubic carries a curve of genus 1 | M3-15; `sd_cubics.py` (60 sets of four special points, Gröbner bases over `ℚ`) | no | not reviewed |

So the retest that the erratum calls for is that of M3-S and of the last column of §10.3 (`m = 6, 8`), with the exact
criterion as `v1c_m4_space.py` does at `m = 4`. M3-14 (second statement) to M3-17 stay tier D for another reason: no
agent other than their author has checked them (§11 had no review in round 16, and m3v's brief stopped at what
M3-12 needs).

## 5. The retest (p18, run 18, 30 November 2026, UTC)

Written with Claude (an AI model) for this project (agent p18). Programs and outputs in `../m3_verification/p18_retest/`
(`README.md` there). Own code: no code shared with `sd_common.py`/`sd_scan.py` or with m3v's `v1c_m4_space.py`.

**Method.** For every `m = 2, …, 8` and every one of the 256 characters (one per orbit of the group of order 8, 51
orbits): `H_m^T` as the subspace of `H⁰(ℙ², S^mΩ(N + m)) = {Σ F_γ(x) w^γ}` (`w = x × dx`, a basis of normal forms)
cut out by the pole conditions along the nine lines, and inside it the subspace regular along the 256 exceptional
curves with the **exact** condition: in the chart `A = t²`, `B = t²s²` of the resolution, no negative power of `t`
in any coefficient of `dt^(m−l) ds^l`, written as explicit linear conditions on the Taylor coefficients of the
numerator at each triple point (`sdx.node_conditions`; the bookkeeping checked against a direct symbolic
expansion in 40 cases, `node_formula_check.py`). Linear algebra modulo `p = 10⁹ + 7` (python-flint): a dimension
modulo `p` is an upper bound over `ℚ`; 0 is proved.

**Results** (`scan_m2345.txt`, `scan_m678.txt`, `compare_research.txt`):
- `dim H_m^T` and the count with `ν ≥ m` agree with the research session's `sd_scan_m345.txt`, `sd_scan_m6.txt`,
  `sd_scan_m7.txt`, `sd_scan_m8.txt` in every orbit (other code, other prime): sums 0, 1, 16, 12, 226, 1076, 3626
  for `m = 2, …, 8`.
- **The exact count equals the `ν ≥ m` count in every orbit.** Regular on `Ṽ`: `⟨ω₄⟩` at `m = 4` (trivial
  character), a space of dimension 1 at `m = 8` (trivial character), which is `⟨ω₄²⟩` because `ω₄²` is regular;
  0 for every other `(m, T)` with `m ≤ 8`, in particular for the ten two-line characters at `m = 4`. Inside
  `⟨ω₄⟩` and `⟨ω₄²⟩` no tensor vanishes on the pull-back of a general line, on the 256 exceptional curves, or on the
  128 conics.
- Checks not using `sdx.node_conditions`: `m6_exact_pari.py` (PARI over `ℚ`, the chart of m3v re-implemented, on the
  research's exact basis `sd_basis_m6.txt`): the regular subspace of `H_6` (trivial) is 0 (rank 10 of 336
  conditions; positive control at `m = 4`: dimension 1); `twisted_exact_check.py`: the unique tensor of each of
  the 3 + 4 orbits with `dim H_m^T = 1` at `m = 4, 5`, lifted to `ℚ`, lies in `H_m^T` and its square has a pole
  along exceptional curves; the public Magma calculator (`p18_magma_1.m`, log `p18_raw.txt`) gives the same orders for
one of them and order 0 for `ω₄²` at all eight triple points. Controls (`controls.py`): `ω₄` satisfies every condition; `ω₃` and `ω₃²` fail exactly
  over `(0 : 1 : ±1)`.

**Status of the rows of §3.** Every row marked "retest pending" now **holds with the exact criterion**, as a
computation modulo a prime whose zeros are proved: §10.3, last column, `m = 6` (0) and `m = 8` (1, `⟨ω₄²⟩`); the
last sentence of §10.7 for degree 6; §11.1 (M3-S), row "regular on `Ṽ`" (`m = 4` in the ten two-line characters:
0; `m = 5, 6, 7, 8`: 0, 0, 0, 1 = `⟨ω₄²⟩`), the row "vanishing on `H`, on the exceptional curves, or on the
conics" (0 for `m ≤ 8`), consequences 1–3 ("no second regular tensor for `m ≤ 8` other than `ω₄²`, in any
character"; "no vanishing section for `m ≤ 8`"; "the first such `m` … is ≥ 9"), the kill-test verdict at the
head of §11 and the second bullet of §11.7, and the corresponding lines of `ROUND16_NOTES_2026-11-30.md` and
`NOTES.md`. The replacement texts of §3 (m3v's) are therefore no longer needed for these rows; the statements
can stand as written, read as "computed modulo a prime; the zeros are proved". The correction of §10.1 (4) itself
(§1: "if", not "if and only if") stands: the retest shows only that, for `m ≤ 9`, no tensor of these spaces is
regular with `ν < m` at some node.

**Beyond the brief** (`scan_m9.txt`): at `m = 9` no tensor is regular on `Ṽ` in any of the 256 characters
(`Σ dim H_9^T = 6880`); so no symmetric differential regular on `Ṽ` exists in degrees `m ≤ 9` other than `ω₄`, `ω₄²`,
and the first `m` with a section of `S^mΩ(−H)` is at least 10. For the trivial character alone, also nothing at
`m = 10` and `m = 11` (`dim H = 68, 81`; `scan_m10_trivial.txt`, `scan_m11_trivial.txt`); the other characters
were not scanned for `m ≥ 10`.

**M3-14 to M3-17: none changes.** As traced in §4, none of them uses the counts of §3; each rests on `ω₄` alone.
The retest adds no constraint on curves of genus 1 (no new regular tensor in degrees `≤ 8`). Their tier stays D,
for the reason given in §4 (no second agent has checked M3-14's second statement, M3-15, M3-16, M3-17).

## 6. Prior art for Consequence 2 of §10.5 (i18, run 18, 30 November 2026, UTC)

Written with Claude (an AI model) for this project (agent i18). `MOONSHOT_M3.md` §10.5, *Consequences*, item 2 ("The 128 conics
are all the conics on `V` … Auel–Singer leave the question for conics open (their Remark A.2 …)") is kept as
delivered. Its conic statement was **proved earlier, by another route**: MagicNumbers (labs.ofertiber.com,
`research/conic-classification-20260912/`, 12 September 2026; AI-written and AI-reviewed, read by no person, as far as
its files say) proves by an elementary argument over an algebraically closed field of characteristic 0 that `V ⊂ ℙ⁸`
has no lines and exactly 128 conics. Found by p18 in run 18; exact statements, dates and limits in
`reviews/review_m3p.md`, "Addendum (p18…)", and `docs/NOVELTY.md` (M3-12, M3-12c). What M3-12 adds (`ω₄`, the web, all
rational curves, Corollary (a)) was not found in the sources searched.

## 7. "Non-constant family" means non-constant up to a common factor (i18, run 18, 30 November 2026, UTC)

Written with Claude (an AI model) for this project (agent i18). A hostile referee of the M3-12 note (an AI agent, run 18) found
that the corollary "no non-constant rational (or polynomial) family of magic squares of nine distinct squares", as
`MOONSHOT_M3.md` §10.5 Consequence 1 and §2 above state it, is false if "family" means a vector of rational functions:
over `K = ℚ(√2, √3, √5, √7)`, `z_c = s·a_c`, where `a_c²` is the Lo Shu square (entries 1, …, 9), is a family of magic
squares of nine distinct squares in `K(s)`, non-constant as a vector, constant as a point of `V ⊂ ℙ⁸`. What M3-12 gives
is: no non-constant rational family (that is, no non-constant rational map `ℙ¹ → V`; families are taken up to a common
factor). `MOONSHOT_M3.md` is kept as delivered; read its Consequence 1 with this proviso. M3-12 is not affected. Other places
that state the corollary without the proviso and are not rewritten (records): the 0.8.0 entry of `CHANGES.md`
(run 17, "Research round 16 …"), `ROUND16_NOTES_2026-11-30.md`, `moonshot_m3_check/REVIEW_M3.md` (delivered files)
and the first part of `reviews/review_m3p.md` (a review record); the run-18 addendum of `review_m3p.md` carries the
proviso in brackets, and `reviews/review_m3v.md` (item 5) already defines a family as a rational map `ℙ¹ ⇢ V`, "up to a
common factor".

## 8. Prior art for M3-1 / §11.6 and for M3-10 (i20, run 20, 2 December 2026, UTC)

Written with Claude (an AI model) for this project (agent i20). `MOONSHOT_M3.md` is kept as delivered; these are credits it lacks,
found in run 20 by agent g1p (`experiments/curves_on_the_surface/genus1_bound/g1p/G1P.md` §1), confirmed by the separate review REF20A
(`reviews/review_ref20a.md`) and read again by i20 (Kepler71 in a clone; Auel–Singer's and Stoll–Testa's PDFs through a
fetch tool). (1) *M3-1 and §11.6, the conditional finiteness.* The statement "if the curves of genus 1 other than the 16
centre curves are none, Bombieri–Lang gives only finitely many 3×3 magic squares of nine distinct rational squares up to
scaling" (§11.6; `XEXC_CURVES.md` §5, DES-27, for the earlier form with hypothesis (H)) is, in substance, in two earlier
sources: Stoll–Testa, *Curves on the surface of cuboids*, arXiv:1009.0388, §7 (Question 7.5 and the remark later in §7
that a positive answer and Bombieri–Lang would leave only finitely many rational cuboids up to scaling: the cuboid
analogue; §8 of `MOONSHOT_M3.md` already cites it), and Kepler71's Codex note
`THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md` §6 (github.com/Kepler71/magic-square-of-squares, git 14
September 2026; AI-written, unrefereed): if `U(ℚ)` is not Zariski dense, infinitely many points can come only from a
curve of geometric genus 0 or 1 with infinitely many rational points in `U` (Faltings; Galois-conjugate components), the
non-density being what Bombieri–Lang predicts, and the route (7): non-density plus control of the curves of genus 0 and
1 gives finiteness. What is specific to this repository is the list (M3-12 for genus 0, the 16 curves for genus 1); the
written-out form is C1 (`G1P.md` §2; `LEDGER.md`, section "Genus 1 (run 20)"). (2) *M3-10, the ℚ(i)-points of the 16
centre curves.* Auel–Singer, arXiv:2609.09351 (September 2026), Remark 3.5: `y² = x³ − x` has Mordell–Weil group
`ℤ/2 ⊕ ℤ/4` over ℚ(i) (their reference [41], the LMFDB), so there is no magic square of squares with centre 0 over
`ℤ[i]`, "previously proved by Sallows" (their [8], Boyer's website); their Prop. 3.3 has the 16 curves `≅ y² = x³ − x`
over ℚ(i). This is earlier than M3-10 (§5), which does not cite it; §2 (M3-3, item 2) cites Auel–Singer's Propositions 3.3–3.5
for another point, and §8 lists "the `Q(i)`-points of the centre-zero curves (M3-10)" among what the lane added: read
that item as an independent re-derivation.
