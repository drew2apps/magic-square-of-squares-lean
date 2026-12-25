> Integrator's note (DOCS, integration INT095, 24 December 2026 (UTC); written with Claude, an AI model): the report of REVLEAN, the separate hostile AI review (not peer review) of `MagicSquareOfSquares/ThreePrimeRelations.lean`, `scripts/checks/ThreePrimeForge.lean` and their documents (24 December 2026, from 21:20 UTC; nothing compiled by it). Copied from the conductor's reports folder (`reports/REVLEAN.md`, sha256 `b131e9dfab81ca09…`) unedited (it has no machine path of the workspace; it names folders of the owner's Mac relative to its scratch folder). Verdict: no FATAL; faithfulness, vacuity, forge and documents hold with gaps, hygiene holds; findings F1–F11 (2 MUST, 4 SHOULD, 5 NIT). **Applied:** F2's docstring part, F9 and F10 by the conductor in the two Lean files (docstrings only), and the forge file gained three forged claims that the kernel refuses on explicit data (examples 7–9) and keeps two accepted controls (6, 10): errors at exactly 36 43 49 58 66 76 83 87 (the conductor's build, 21:33 and 21:35 UTC); F1 in `LEDGER.md` with the conductor's text (it cites `reviews/checks/revlean/e1search.py`); F2's note part, F4, F5, F6, F8 in `experiments/centre_primes/nine_three_primes_squarefree/THREE_PRIMES_SQUAREFREE.md`; F3 in `docs/LEAN_RESULTS.md` (its pointer sentence as "No non-degenerate instance of E1 and E2 is known (`LEDGER.md`)"); F7 in `LEDGER.md`; F8 in `docs/RESULTS_INDEX.md`; F11 in `CHANGES.md` and `LEDGER.md` with "in a build of the module alone". Not applied: none. The reviewer's programs are in `reviews/checks/revlean/` (unedited except one line of `e1search.py` and `forgecand.py`: the absolute path in `sys.path.insert` replaced by the script's own directory; both rerun with `python3 -I` by DOCS, output unchanged). Its verdicts are an AI reviewer's, not a person's.

Written with Claude (an AI model) for this project.

# REVLEAN: hostile review of ThreePrimeRelations.lean and its documents
Start: Thu Dec 24 21:20:32 UTC 2026 (first `date -u`)
Stop: see the end of this file.

Scope read: `MagicSquareOfSquares/ThreePrimeRelations.lean` (sha256 e6783011…, 556 lines), `scripts/checks/ThreePrimeForge.lean`
(c2a4d398…), the diffs against 7562032 of `LEDGER.md`, `docs/LEAN_RESULTS.md`, `docs/RESULTS_INDEX.md`, `docs/NOVELTY.md`,
`docs/MAP.md`, `docs/GLOSSARY.md`, `CHANGES.md`, `REPRODUCE.md`, `CITATION.cff`, `.github/workflows/{ci,lean-ci}.yml`,
`scripts/checks/*`; sections 1, 4, 5, 6, 9 of `THREE_PRIMES_SQUAREFREE.md`; the build logs on the Mac
(`scratch/r16_k/tpr2/build_1.txt`, `build_2_forge_probe.txt`, read only); LEANPREP's report and the Lean agent's
`LEAN_BUILD.md`. Nothing compiled. My Python (exact integers) is in `work/REVLEAN/` (`reading.py`, `e1search.py`,
`forgecand.py`): it tests my reading of the definitions, not Lean.

## Verdicts

| Area | Verdict |
|---|---|
| Faithfulness | HOLDS WITH GAPS (every headline statement is the lemma it is said to be, in a divisibility form; the forms used by the certificates are not stated, and the documents say so except in three places, findings 4 to 6) |
| Vacuity | HOLDS WITH GAPS (no theorem is true for a hidden trivial reason; but the LEDGER sentence on instances of E1 is false as written, and no document says which theorems have hypotheses never shown to hold: findings 1, 2) |
| Hygiene | HOLDS (no sorry, native_decide, axiom, unsafe, opaque, implemented_by, extern, set_option, Classical in either file; 30 axiom lines standard; audit files changed only by the module's lines; a prediction until CI) |
| Forge | HOLDS WITH GAPS (1 and 5 are real falsities; 2 is refused by a tactic failure only; 3 and 4 only check the statement text; three stronger variants proposed, two with kernel-evaluated teeth) |
| Documents | HOLDS WITH GAPS (one false sentence (MUST), one missing hypothesis and missing "axiom audit" in LEAN_RESULTS, three overstated or incomplete sentences in the note) |

No FATAL finding.

## Task 1. Plain restatement

Common types: `GaussianInt = ℤ[i]` (Mathlib `Zsqrtd (-1)`), `star` = complex conjugation, `Prime` = Mathlib's
`Prime` in the commutative monoid `ℤ[i]` (non-zero, non-unit, `π ∣ xy ⇒ π ∣ x ∨ π ∣ y`), `Associated x y` = `x = u·y`
with `u` a unit. `Fin 3` rows `j`, `Fin 4` columns `0,1,2,3` = the note's `n1,n2,n3,n4`. No type-class assumption
appears except `[Fact p.Prime]` in `two_sq_of_steps`. "hp(j)" below abbreviates `((p : ℤ) : ℤ[i]) = π_j · π̄_j` with
`p : ℕ` (no primality of `p` assumed).

**Definitions**

| Name | Ordinary mathematics |
|---|---|
| `bk π κ` | `π⁴` if `κ = 1`; `π̄⁴` if `κ = −1`; `π²π̄²` for every other integer `κ` (so `κ = 2, 5, …` act as `0`) |
| `twoI` | the Gaussian integer `2i` |
| `Pat` | a function `Fin 3 → Fin 4 → ℤ`, a 3×4 integer matrix (no restriction to `{−1,0,1}`) |
| `col π K a` | `w_a = ∏_{i=0..2} bk(π_i, K_{i,a})` |
| `step π K a` | `n_a = Im w_a ∈ ℤ` (signed; no absolute value) |
| `E1 π K` | `n_0 + n_1 − n_2 = 0` (note: `n1 + n2 − n3 = 0`) |
| `E2 π K` | `n_0 − n_1 − n_3 = 0` (note: `n1 − n2 − n4 = 0`) |
| `Wr π K j a` | `W_a = ∏_{i≠j} bk(π_i, K_{i,a})` |
| `Vr π K j a` | `V_a = ∏_{i≠j} bk(π_i, −K_{j,a}·K_{i,a})` |
| `phi3 π K j a b c λa λb λc` | `Φ = Σ_{x∈{a,b,c}} (−λ_x K_{j,x}) V_x` |
| `phi2 π K j a b λa λb` | `Φ = (−λ_a K_{j,a}) V_a + (−λ_b K_{j,b}) V_b` |
| `acol π K j a` | `a_x = w_x` if `K_{j,x} = −1`, else `−w̄_x` (also for `K_{j,x} ∈ {0, 1, 2, …}`) |
| `πex` | `(2+i, 3+2i, 4+i)`, norms 5, 13, 17 |
| `Kex` | rows `(−1,−1,−1,−1)`, `(−1,1,0,1)`, `(1,1,1,−1)` |

**The 30 theorems** (all arguments listed; `{…}` implicit)

| # | Name | Statement |
|---|---|---|
| 1 | `bk_one` | for every `π`: `bk π 1 = π⁴` |
| 2 | `bk_neg_one` | `bk π (−1) = π̄⁴` |
| 3 | `bk_zero` | `bk π 0 = π²π̄²` |
| 4 | `star_bk` | for every `π`, every `κ ∈ ℤ`: `conj(bk π κ) = bk π (−κ)` |
| 5 | `bk_norm` | `{π, p}`, hp: for every `κ`, `N(bk π κ) = p⁴` |
| 6 | `int_of_star_eq` | `{R}`: `R̄ = R ⇒ R = (Re R : ℤ)` |
| 7 | `sub_star_eq` | for every `v`: `v − v̄ = (Im v)·2i` |
| 8 | `phi_eq_int_mul` | `{π}`, `π` prime, `π` not associated to `π̄`, `{p}`, `p = ππ̄`, `{Φ}`: `π̄⁴Φ = π⁴Φ̄ ⇒ ∃ t ∈ ℤ, Φ = t·π⁴` |
| 9 | `col_split` | for every `π, K, j, a`: `w_a = bk(π_j, K_{j,a})·W_a` |
| 10 | `Vr_of_neg` | `{π,K,j,a}`, `K_{j,a} = −1 ⇒ V_a = W_a` |
| 11 | `Vr_of_pos` | `K_{j,a} = 1 ⇒ V_a = W̄_a` |
| 12 | `col_twoI` | for every `π, K, j, a` with `K_{j,a} ∈ {1,−1}`: `n_a·2i = −K_{j,a}·(π̄_j⁴ V_a − π_j⁴ V̄_a)` (no hypothesis on `π`) |
| 13 | `relation_identity3` | for every `π, K, j`, columns `a,b,c` (not necessarily distinct), `λ ∈ ℤ³`, with `K_{j,a}, K_{j,b}, K_{j,c} ∈ {±1}`: `(λ_a n_a + λ_b n_b + λ_c n_c)·2i = π̄_j⁴Φ − π_j⁴Φ̄`, `Φ = phi3` |
| 14 | `lemmaR_a` | `{π,K,j}`, `π_j` prime, not associated to `π̄_j`, `{p}`, hp(j), `{a,b,c,λ}`, the three entries `±1`, `λ_a n_a + λ_b n_b + λ_c n_c = 0` ⇒ `∃ t ∈ ℤ, phi3 = t·π_j⁴` |
| 15 | `lemmaR_a_E1` | same primality hypotheses, `K_{j,0}, K_{j,1}, K_{j,2} ∈ {±1}`, `E1` ⇒ `∃ t, phi3(cols 0,1,2; λ = 1,1,−1) = t·π_j⁴` |
| 16 | `lemmaR_a_E2` | same, `K_{j,0}, K_{j,1}, K_{j,3} ∈ {±1}`, `E2` ⇒ `∃ t, phi3(cols 0,1,3; λ = 1,−1,−1) = t·π_j⁴` |
| 17 | `norm_Vr` | `{π,K,j,a}`, `{p : Fin 3 → ℕ}`, `p_i = π_iπ̄_i` for all `i`: `N(V_a) = ∏_{i≠j} p_i⁴` |
| 18 | `lemmaR_a_bound` | `{π,K,j,p}`, `p_i = π_iπ̄_i` for all `i` (no primality), entries `±1` at `a,b,c`, `{t}`, `phi3 = t·π_j⁴` ⇒ `t²p_j⁴ ≤ 3(λ_a²+λ_b²+λ_c²)∏_{i≠j}p_i⁴` |
| 19 | `zero_col_dvd` | `{π,K,j,c,p}`, hp(j), `K_{j,c} = 0` ⇒ `p² ∣ n_c` in ℤ (no primality) |
| 20 | `zero_col_dvd_gauss` | same ⇒ `π_j² ∣ n_c` in `ℤ[i]` |
| 21 | `lemmaI_int` | `{π,K,j,p}`, hp(j), `{a,b,c,λ}`, `K_{j,c} = 0`, `λ_a n_a + λ_b n_b + λ_c n_c = 0` ⇒ `p² ∣ λ_a n_a + λ_b n_b` (no primality, no condition on `K_{j,a}, K_{j,b}`) |
| 22 | `lemmaR_b` | `π_j` prime, not associated to `π̄_j`, hp(j), `K_{j,a}, K_{j,b} ∈ {±1}`, `K_{j,c} = 0`, the relation ⇒ `π_j² ∣ phi2(a, b; λ_a, λ_b)` |
| 23 | `half_int` | `{π,K}`, `E1 ∧ E2` ⇒ `n_3 − 2n_0 = −n_2` and `n_2 − 2n_0 = −n_3` |
| 24 | `half_int_dvd` | hp(j), E1, E2, `K_{j,2} = 0` ⇒ `p² ∣ n_3 − 2n_0` |
| 25 | `half_int_dvd'` | hp(j), E1, E2, `K_{j,3} = 0` ⇒ `p² ∣ n_2 − 2n_0` |
| 26 | `acol_cong` | for every `π,K,j,a` with `K_{j,a} ∈ {±1}`: `π_j⁴ ∣ n_a·2i − a_a` |
| 27 | `half_gauss_gen` | `{π,K,j,p}`, hp(j), `{c,d}`, `n_d − 2n_0 = −n_c`, `K_{j,c} = 0`, `K_{j,0}, K_{j,d} ∈ {±1}` ⇒ `π_j² ∣ a_d − 2a_0` |
| 28 | `half_gauss` | hp(j), E1, E2, `K_{j,2} = 0`, `K_{j,0}, K_{j,3} ∈ {±1}` ⇒ `π_j² ∣ a_3 − 2a_0` |
| 29 | `half_gauss'` | hp(j), E1, E2, `K_{j,3} = 0`, `K_{j,0}, K_{j,2} ∈ {±1}` ⇒ `π_j² ∣ a_2 − 2a_0` |
| 30 | `two_sq_of_steps` | `{p : ℕ}`, `[Fact p.Prime]`, `p ≠ 2`, `{e,a,b : ℤ}`, `p ∣ e`, `e²+a` and `e²+b` squares in ℤ, `p ∤ a`, `p ∣ b − 2a` ⇒ `p mod 8 ∈ {1, 7}` |

Seven `example`s (lines 483–520): (i) `π̄⁴Φ = π⁴Φ̄` for `π = 2+i`, `Φ = 3π⁴` (`decide`); (ii) `col_twoI` at `πex, Kex`, row
0, column 0 evaluated by `decide +kernel`; (iii) `lemmaR_a` applied at row 0 with `p = 5` and `λ = (n_1, −n_0, 0)` on
columns `0,1,2`; (iv) `lemmaR_b` at row 1 (`3+2i`, `p = 13`), zero in column 2, `λ = (n_1, −n_0, 0)`, with a proof that
`3+2i` is not associated to its conjugate; (v), (vi) `two_sq_of_steps` at `p = 17` (`a = 1, b = 36`) and `p = 7`
(`a = 1, b = 9`).

## Task 2. Faithfulness

Notation check by hand. The note's `b_j(κ) = (π_j^(1+κ) c_j^(1−κ))²` gives `π⁴, p², c⁴` for `κ = 1, 0, −1` = `bk`; `w_a`,
`n_a = Im w_a` = `col`, `step`; `V_a = b_(i1)(−ε_a K[i1][a])·b_(i2)(−ε_a K[i2][a])` = `Vr` (product over `i ≠ j`); `Φ_r =
Σ (−λ_a ε_a) V_a` = `phi3`/`phi2`; `a_x` (section 5, `A_x = M0² ∏ π_i^(2+2K) c_i^(2−2K)` = `w_x` with `M0 = 1`) = `acol`.
Columns `0..3` = `n1..n4`: E1 (`(1,2,3); (1,1,−1)`) = `E1`, E2 (`(1,2,4); (1,−1,−1)`) = `E2`. Signs: `col_twoI` for
`ε = +1`: `w = π⁴W`, `V = W̄`, so `w − w̄ = π⁴V̄ − π̄⁴V = −(π̄⁴V − π⁴V̄)`; for `ε = −1`: `w = π̄⁴W`, `V = W`, so
`w − w̄ = +(π̄⁴V − π⁴V̄)`; both `= −ε(…)`. Summing `λ_x·(−ε_x)(…)` gives the note's `2i·E_r = c_j⁴Φ_r − π_j⁴Φ̄_r`. Agrees.

Python check of my reading (`work/REVLEAN/reading.py`, 24,018 assertions, exact integers): on `πex, Kex` and on 300 random
`K ∈ {−1,0,1}^{3×4}` for each of the triples `(1+2i, 2+3i, 1+4i)` and `(5+2i, 6+i, 5+4i)` (norms 5, 13, 17 and 29, 37,
41): `col_twoI` at every `(j, a)` with `ε = ±1`; the dropped-sign version false whenever `n_a ≠ 0`; `acol_cong`
(`π_j⁴ ∣ 2i n_a − a_a`) and its conjugate form (`π̄_j⁴ ∣ 2i n_a + ā_a`); `p_j² ∣ n_c` at zeros; the full identity of
Lemma R with random `λ ∈ [−3,3]³` on every triple of columns, including the note's extra term `λ_c p_j²(W_c − W̄_c)` at
a zero. All pass. On `πex, Kex`: `n = (103776, 1215696, −936936, −566544)`; forge 1's two sides are `207552i` and
`−207552i`. Integer vs Gaussian level 2 (`p_j² ∣ λ_a n_a + λ_b n_b` against `π_j² ∣ phi2`, random `K`, no relation
imposed): agree in 1799 of 1799 cases, as the two-term identity predicts.

| Lean | Note | Verdict |
|---|---|---|
| `phi_eq_int_mul` | §6 (a), the step "`R = c_j⁴Φ_r` equals its conjugate, `π_j⁴ ∣ R`, `c_j⁴ ∣ R`, so `p_j⁴ ∣ R`" | SAME (the core, isolated) |
| `relation_identity3` | §6, the exact identity, no zero in row `j` | SAME for the no-zero case; the case with a zero (extra term) is not stated (used inside `lemmaR_b`), as the file says. STRONGER in that `λ` and the columns are arbitrary |
| `col_twoI` | §6, one column of the identity | SAME |
| `lemmaR_a`, `_E1`, `_E2` | §6 (a) | SAME (general `λ`; `_E1`, `_E2` are the note's two relations with the right columns and signs) |
| `lemmaR_a_bound` | not in the note | NEW to the note; correct reading: for E1, E2 `Σλ² = 3`, so `t²p_j⁴ ≤ 9Q⁴`; the note's §6 sentence says the chain does not use it. Needs no primality |
| `zero_col_dvd` | §4 "In integers: `p_j² ∣ n_c`" | SAME (no primality needed) |
| `lemmaI_int` | §4 "`p_j^l ∣ λ_a n_a + λ_b n_b` ⇔ the binomial holds modulo `π_j^l` (`l = 1, 2`)" | WEAKER: only the divisibility at `l = 2` derived from the relation; the equivalence with the binomial, the level `l = 1` as used by certificates, and `p_j ∤ n_a n_b` are not stated |
| `lemmaR_b` | §6 (b) `π_j² ∣ Φ_r`; §4 Lemma I `∏ u_i^(m_i) ≡ s (mod π_j²)` | SAME as §6 (b). As Lemma I: DIFFERENT IN FORM. `V_a = Q²·∏u_i^(−ε_aK_ia)`, so `π_j² ∣ Φ` ⇔ `∏u_i^(m_i) ≡ −(λ_aε_a)(λ_bε_b) (mod π_j²)` with the note's `m_i`, but only after dividing by `Q²` and by a unit, which needs `π_j ∤ Q` (distinct primes) and `λ = ±1`; neither step is in Lean. The congruence at `conj(π_j)²` is not stated |
| `half_int` | §5 "E1 and E2 give `n_d = 2n_1 − n_c`" | SAME |
| `half_int_dvd`, `'` | §5 "`n_4 ≡ 2n_1 (mod p_j²)` when `p_j² ∣ n_3`" | SAME (hypothesis is `K_{j,c} = 0`, from which `p_j² ∣ n_c` follows) |
| `acol_cong` | §5 "`2i·n_x ≡ a_x (mod π_j⁴)`" | SAME |
| `half_gauss`, `'`, `_gen` | §5 Lemma H, `∏ u_i^(m'_i) = t/2 (mod π_j²)` | DIFFERENT IN FORM: `π_j² ∣ a_d − 2a_1`, i.e. `a_1/a_d ≡ 1/2`; the monomial form with `t = ε_1ε_d` needs the same division by units as above, not in Lean; the form at `conj(π_j)` (constant `2t`) is not stated. The file and §5 say "without the quotient `t/2`" |
| `two_sq_of_steps` | §5 "Consequence: `p_j ≡ 1 (mod 8)`" | WEAKER and free-standing: `±1 (mod 8)`; `p ∤ a` is a hypothesis (in the note it comes from Lemma I's `p_j ∤ n_a n_b`, not in Lean); `e, a, b` are arbitrary integers, not tied in Lean to `step` (the reader instantiates `e = M`, `a = n_1`, `b = n_d`); `p ∣ b − 2a` follows from `half_int_dvd`, but no Lean theorem composes the two |

Can the certificates be checked from the Lean statements as they stand? No, and the documents say so: link 2's
certificates use the monomial binomials at levels 1 and 2 and Lemmas C, Z, Z′; link 3's the binomial with `t/2` and the
bound; link 4's the local form `F_r` and Lemmas E, V, B, Y, S. The Lean file gives the divisibilities from which each of
those binomials is obtained by a unit division that is not formalised.

## Task 3. Vacuity and satisfiability

Each hypothesis alone is satisfiable: `Prime π` and non-association by `split_five` (`2+i`) and the example for `3+2i`;
`p = ππ̄` likewise; entries `±1`/`0` by `Kex`; the relations by the `example`s with the trivial `λ = (n_1, −n_0, 0)`
(`n_1·n_0 − n_0·n_1 + 0·n_2 = 0`). What the examples establish exactly: the hypotheses of `lemmaR_a` (row 0) and
`lemmaR_b` (row 1) hold jointly on explicit split primes for **a** relation that is an identity in the steps; nothing
about E1 or E2. `col_twoI` is evaluated on data; `two_sq_of_steps` is met at `p = 17` and `p = 7`.

**E1 and E2 do have instances with split primes, but only degenerate ones** (`work/REVLEAN/e1search.py`, all
`3¹² = 531,441` matrices `K ∈ {−1,0,1}^{3×4}` for each of three triples: `(2+i, 3+2i, 4+i)`, `(1+2i, 2+3i, 1+4i)`,
`(2+i, 5+2i, 6+5i)`): 53 matrices satisfy E1 ∧ E2 for each triple, all degenerate (a zero step or two equal
`|n_a|`), e.g. columns `(v, 0, v, v)` for any `v`: `n = (n, 0, n, n)`. None is non-degenerate. Among them, the hypotheses
of `lemmaR_a_E1`, `lemmaR_a_E2`, `half_gauss`, `half_gauss'` are met at **no** row (0 of 159 row-instances for each),
those of `lemmaR_b` with E1 at 108 row-instances (with `Φ = 0` trivially, since there `V_0 = V_2` and `λ = (1, −1)`), and
those of `half_int_dvd` at the rows where `v_j = 0`. So:

* **Conditional statements whose hypotheses may never hold for split primes** (none shown to hold, and none hold for
  `K ∈ {−1,0,1}^{3×4}` on the three triples I tried): `lemmaR_a_E1`, `lemmaR_a_E2`, `half_gauss`, `half_gauss'`;
  and, with non-degenerate `K`, every theorem with `E1`/`E2` hypotheses (`half_int`, `half_int_dvd`, `half_int_dvd'`).
  This is expected (the lemmas live inside proofs by contradiction), but only `LEDGER.md` says anything about it, and
  what it says is false (finding 1). Non-vacuity of the general forms (`lemmaR_a`, `lemmaR_b`, `half_gauss_gen`
  — the last with no example at all) is what the examples show, and only on an identity relation.
* The LEDGER sentence "a search of triples of the 116 primes ≡ 1 (mod 4) below 1500 found none" comes from
  the Lean agent's `LEAN_BUILD.md` (outputs `lean_build/`, line 184, "own C code, cloud"), which is not in the repository; read literally ("no instance of E1 at
  all") it is contradicted by the degenerate instances above, which hold for every triple. It must say non-degenerate
  (and say where the search is recorded, or that it is not).

**Degenerate cases admitted silently, and whether any makes a theorem trivially true:**

* `π_j = 0` or a unit: excluded by `Prime` where it is assumed (`phi_eq_int_mul`, `lemmaR_a*`, `lemmaR_b`). The
  theorems without primality (`zero_col_dvd`, `lemmaI_int`, `half_int_dvd*`, `acol_cong`, `half_gauss*`,
  `relation_identity3`, `lemmaR_a_bound`) are true for every Gaussian integer (`π_j = 0` gives `p = 0` and `n_c = 0`; a
  unit gives `p = 1`); they are stronger, not trivial, and the documents do not claim primality for them. Not hidden.
* Entries outside `{−1, 0, 1}`: `bk` maps them to `π²π̄²`, so `col` is then not the note's `w_a` (whose `b(2)` is not
  even integral). No theorem becomes trivial: hypotheses ask `K j a = 0` or `= ±1` exactly, and other rows' entries enter
  `col` and `Vr` consistently. Said in the docstring of `bk` and of the module. Fine.
* `λ = 0`, or `a = b = c`: `lemmaR_a` then holds trivially (`Φ = 0`, or a single column); allowed, harmless, not claimed.
* Equal primes or coinciding rows (`π_i = π_j` or `π_i = π̄_j`, `i ≠ j`): admitted; R(a), R(b), H remain true (the
  proofs use only row `j`), but then the unit division to the note's monomial form fails; not a Lean overclaim.
* `p = 2`: `1+i` is associated to its conjugate, so excluded where `hna` is assumed; `two_sq_of_steps` assumes `p ≠ 2`.
* Signed steps: Lean's `n_a` are signed `Im w_a`; the note's §2 steps are `|Im Z|` with the signs absorbed into the
  columns; §6 uses signed `n_a = Im w_a`. Consistent with §6.

## Task 4. Hygiene

* Grep of both files for `sorry`, `native_decide`, `axiom` (other than the 30 `#print axioms` lines), `unsafe`,
  `opaque`, `implemented_by`, `extern`, `set_option`, `Classical`, `macro`, `elab`, `notation`, `instance`, `attribute`:
  **none**. No option is set.
* `decide +kernel`: library line 490 (the `col_twoI` example) and forge line 28 (forge 1). Plain `decide` (kernel
  checks the `Decidable` proof term): library lines 484, 496 (×4), 502, 507, 508, 511 (×4); in `split_five`'s style.
* `build_1.txt` (module `ThreePrimeRelations`, 19 s, "Build completed successfully (8728 jobs)", exit 0, 0 errors): 30
  `#print axioms` lines for the 30 theorems at lines 527–556: 4 `[propext]` (`bk_one`, `bk_neg_one`, `bk_zero`,
  `sub_star_eq`), 3 `[propext, Quot.sound]` (`star_bk`, `bk_norm`, `int_of_star_eq`), 23 `[propext, Classical.choice,
  Quot.sound]`; no `sorryAx`, no other axiom (`grep -ic sorry` = 0). `build_2_forge_probe.txt`: forge errors at 28:2,
  35:2, 41:2, 50:2, 58:4, then "Lean exited with code 1"; none in example 6; the probe lists 30 SHOWN + 11 INTERNAL names
  (Lean 4.33.1). The forge was built there as `MagicSquareOfSquares/TprForge.lean`; the tree file's lines 28, 35, 41, 50,
  58 are the same tactic lines (checked), so CI's expected string `28 35 41 50 58 ` should match.
* `git diff 7562032 -- scripts/checks/`: `declared_theorems.txt` 1543 → 1573 (+30 = the 30 `theorem` lines);
  `audit_output.txt` +30 names (exactly the 30 theorems) and the count line 2835 → 2876; `audit_internal.txt` +11 names
  (exactly the probe's INTERNAL list) and `1532/1303/2835 → 1562/1314/2876` (1562 + 1314 = 2876); `audit_line.txt` the
  count line; `ThreePrimeForge.lean` new. One more file changed under `scripts/checks/`, `check_tiers.py` (+1 line, the
  sign-law row, not this module). **These audit files were extended from a probe, not from a run of `Audit.lean` /
  `AuditInternal.lean` on this tree: they are a prediction until CI runs the audit.** The documents say so (CHANGES,
  LEDGER "the full-library audit is CI's").

## Task 5. The forge file

| # | Forged claim | Near-miss? | Refused because |
|---|---|---|---|
| 1 | `col_twoI` with `−ε` dropped, on `πex, Kex`, row 0, column 0 | yes, the most likely sign slip; but only at `ε = −1` (row 0 of `Kex` is all `−1`) | false: kernel evaluates `207552i ≠ −207552i` |
| 2 | half relation with 3 for 2 | moderate | `linarith` fails; not shown false (no E1/E2 instance is used) |
| 3 | `phi_eq_int_mul` with `π⁵` | weak | type mismatch of the proof term: shows only that the stated theorem is not the stronger text; a careless *statement* with `π⁵` would not be caught by this (it would fail to prove, which is the same observation) |
| 4 | `lemmaR_b` with `π³` | weak, same as 3 | type mismatch |
| 5 | mod-8 step with `p ≡ 1 (mod 8)` only | yes (the note's own conclusion without `p ≡ 1 mod 4`) | `omega` fails on the case 7; and the library example at `p = 7` shows the case occurs, so it is false |
| 6 | honest half relation | positive control | accepted: shows the namespace, names and elaboration work in the forge context; honest |

Proposed further variants (not applied; Lean text for the conductor, not compiled; numbers from my Python):

```lean
-- 7  `col_twoI` with `−ε` dropped at a column with ε = +1 (row 2, column 0 of Kex; n₀ = 103776 ≠ 0): must be refused
example : ((step πex Kex 0 : ℤ) : GaussianInt) * twoI =
    ((Kex 2 0 : ℤ) : GaussianInt) *
      (star (πex 2) ^ 4 * Vr πex Kex 2 0 - πex 2 ^ 4 * star (Vr πex Kex 2 0)) := by
  decide +kernel

-- 8  the half relation with the zero in a corner column n₂ instead of an edge column, made false on data:
--    Kdeg has columns (v, 0, v, v), v = (−1, −1, 1); E1 and E2 hold (steps 103776, 0, 103776, 103776), row 0 has its
--    zero in column n₂, and n₄ − 2n₁ = −103776 is not divisible by 5² (remainder 24): must be refused
def Kdeg : Pat := ![![-1, 0, -1, -1], ![-1, 0, -1, -1], ![1, 0, 1, 1]]
example : (step πex Kdeg 3 - 2 * step πex Kdeg 0) % 25 = 0 := by decide +kernel
--    (with, as a positive control that must be accepted:
--     example : E1 πex Kdeg ∧ E2 πex Kdeg ∧ Kdeg 0 1 = 0 := by unfold E1 E2; decide +kernel )

-- 9  the Gaussian half relation at the conjugate prime with the constant of π_j (the note: at conj π_j the constant is
--    2t, not t/2): must be refused (by type mismatch only; I found no data meeting `half_gauss_gen`'s hypotheses on πex)
example {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (h1 : E1 π K) (h2 : E2 π K)
    (hc : K j 2 = 0) (h0 : K j 0 = 1 ∨ K j 0 = -1) (hd : K j 3 = 1 ∨ K j 3 = -1) :
    star (π j) ^ 2 ∣ acol π K j 3 - 2 * acol π K j 0 :=
  half_gauss hp h1 h2 hc h0 hd
```

Variant 8 also gives forge 2 teeth if wanted: on `Kdeg`, `n₄ − 3n₁ = −207552 ≠ −n₃ = −103776`, so
`example : step πex Kdeg 3 - 3 * step πex Kdeg 0 = -step πex Kdeg 2 := by decide +kernel` is false, not merely
unprovable. If any is added, the line list in `ci.yml`/`lean-ci.yml` and the docstring change with it. `% 25` on `ℤ` is
`Int.emod` (non-negative), matching my Python; that `decide +kernel` evaluates `step πex Kdeg` within the default limits
is not checked (example (ii) evaluates a comparable term, so I expect it to).

## Task 6. The documents, name by name

Every name in the LEDGER row, the LEAN_RESULTS row, R-LEAN-093-TRI, the note's §§4, 5, 6, 9 passages, MAP, GLOSSARY,
NOVELTY TRI-03 and CHANGES exists in the file with the stated content (checked against the table of task 1:
`lemmaR_a`, `lemmaR_a_E1`, `lemmaR_a_E2`, `phi_eq_int_mul`, `relation_identity3`, `col_twoI`, `lemmaR_a_bound`,
`zero_col_dvd`, `lemmaI_int`, `lemmaR_b`, `half_int`, `half_int_dvd`, `half_int_dvd'`, `acol_cong`, `half_gauss`,
`half_gauss'`, `two_sq_of_steps`). The bound is stated correctly everywhere (`t²p_j⁴ ≤ 3Σλ²∏p_i⁴`; `|t| ≤ 3Q²/p_j²`
for E1, E2). The mod-8 step is stated as `±1` in the LEDGER, CHANGES, R-LEAN-093-TRI, the module docstring and §5.
No document says "Lemma R in Lean" without qualification except the alias list of R-LEAN-093-TRI (an alias, acceptable).
"Tier A subject to the CI build and axiom audit": LEDGER yes; CHANGES yes; R-LEAN-093-TRI "CI build and audit"; note §9
"CI build and audit"; LEAN_RESULTS "Subject to the CI build of the release" (no audit): finding 3. Counts: 30 theorems,
1573, 10530 = 1579 + 8951, 2876 = 1562 + 1314 consistent across LEDGER, REPRODUCE, GLOSSARY, MAP, RESULTS_INDEX,
CITATION.cff (now 10530).

## Findings

**F1 (MUST, LEDGER, the row "The algebra of three primes, squarefree, in Lean").** False as written: E1 and E2 hold
for degenerate matrices with any split primes (columns `(v, 0, v, v)`; 53 of 531,441 `K` per triple, task 3), and the
search cited is not in the repository.
Old: "No instance of E1 with split primes is given (a search of triples of the 116 primes `≡ 1 (mod 4)` below 1500 found none): the hypotheses of the general forms are shown satisfiable on explicit primes with a trivial relation."
New: "No non-degenerate instance of E1 and E2 with split primes is known: E1 and E2 do hold for degenerate matrices (columns `(v, 0, v, v)`, a zero step), and for `K` with entries in `{−1, 0, 1}` on the primes above 5, 13, 17 (and two other triples) only degenerate matrices satisfy both, and none of them meets the hypotheses of `lemmaR_a_E1`, `lemmaR_a_E2`, `half_gauss` or `half_gauss'` (a separate AI review, REVLEAN, by exhaustion of the 531,441 matrices; not in the repository). So those four theorems, and every theorem with E1, E2 hypotheses on a non-degenerate `K`, are conditional statements whose hypotheses may never hold; that is expected, since they are used inside proofs that no such matrix exists. The hypotheses of the general forms `lemmaR_a`, `lemmaR_b` are shown satisfiable jointly on explicit primes, with a relation that is an identity in the steps (`n₂·n₁ − n₁·n₂ + 0·n₃ = 0`)."
(If the conductor prefers no reference to a review in the LEDGER, drop the parenthesis and the "(and two other triples)"; the first and third sentences are what must change.)

**F2 (MUST, the note §9 and the module docstring).** The conditional character is stated nowhere a reader of the note
or the Lean file will see it.
Note §9, old: "as statements about Gaussian integers
  satisfying E1, E2, not about squares."
New: "as statements about Gaussian integers
  satisfying E1, E2, not about squares; no non-degenerate instance of E1 and E2 with split primes is known, so the
  forms with E1, E2 hypotheses are conditional (their hypotheses are shown satisfiable only for the general forms, on
  explicit primes with a relation that is an identity in the steps)."
Module docstring, old: "**Not in Lean:** the size lemmas"
New: "**Satisfiability.** The `example`s at the end meet every hypothesis of `lemmaR_a` and `lemmaR_b` on explicit
split primes, with the identity relation `n₂·n₁ − n₁·n₂ + 0·n₃ = 0`, not with E1 or E2. E1 and E2 hold only for
degenerate pattern matrices in every case searched (e.g. columns `(v, 0, v, v)`); no instance meets the hypotheses of
`lemmaR_a_E1`, `lemmaR_a_E2`, `half_gauss`, `half_gauss'`. These are conditional statements, used inside proofs that
no such instance exists.

**Not in Lean:** the size lemmas"

**F3 (SHOULD, `docs/LEAN_RESULTS.md`, the new row).** Omits the primality hypotheses of R(a), R(b), omits the mod-8
step although it lists `two_sq_of_steps`, and says "CI build" without the axiom audit.
Old: "at a row without a zero, the three-term sum `Φ` is a rational integer times `π_j⁴`, with a bound on that integer (Lemma R(a)); at a row with one zero, `π_j² ∣ Φ` and `p_j²` divides the zero column's step (Lemma R(b), Lemma I); at a zero in an edge column, `p_j² ∣ n₄ − 2n₁` or `n₃ − 2n₁` (the half relation). Subject to the CI build of the release"
New: "if `π_j` is a Gaussian prime not associated to its conjugate and `p_j = π_j π̄_j`: at a row without a zero, the three-term sum `Φ` is a rational integer times `π_j⁴`, with a bound on that integer (Lemma R(a)); at a row with one zero, `π_j² ∣ Φ` (Lemma R(b)), and `p_j²` divides the zero column's step (Lemma I; this needs only `p_j = π_j π̄_j`); at a zero in an edge column, `p_j² ∣ n₄ − 2n₁` or `n₃ − 2n₁` (the half relation); and an odd prime dividing `e` with `e² + a`, `e² + b` squares, `p ∤ a`, `p ∣ b − 2a` is `≡ ±1 (mod 8)`. No non-degenerate instance of E1 and E2 is known (`LEDGER.md`). Tier A subject to the CI build and axiom audit of the release"

**F4 (SHOULD, the note, introduction, lines 11–14).** "stated and proved in Lean" overstates: the Lean forms are
divisibilities, not the monomial forms the certificates use; and the clause before it ("which no program checks") now
reads against the parenthesis.
Old: "each certificate rests on a written lemma of sections 4 to 6, which no program checks. (Three of those lemmas, I, H and
R, are also stated and proved in Lean as statements about Gaussian integers, `MagicSquareOfSquares/ThreePrimeRelations.lean`;
the size lemmas, the certificates and the dictionary are not: sections 4 to 6 and 9.)"
New: "each certificate rests on a written lemma of sections 4 to 6, which `check_all.py` does not check. (Three of those
lemmas, I, H and R, are kernel-checked in Lean, `MagicSquareOfSquares/ThreePrimeRelations.lean`, as divisibilities between
Gaussian integers, not in the monomial forms that the certificates use; the step from one form to the other, the size
lemmas, the certificates and the dictionary are not in Lean: sections 4 to 6 and 9.)"
(The note is in neither `papers/CITED_FILES.tsv` nor any `SHA256SUMS`: checked with `grep -F`.)

**F5 (SHOULD, the note §4, last sentence).**
Old: "for Gaussian integers and
not in the monomial form above; `p_j ∤ n_a n_b`, Lemmas C, Z, Z′ and the certificates are not in Lean."
New: "for Gaussian integers and
not in the monomial form above: at `π_j` and level 2 only, and only from the relation to the divisibility (the step to
the binomial divides by `Q²` and by a unit, which needs `π_j ∤ Q`; the level 1, the congruence at `conj(π_j)` and the
equivalence `p_j^l ∣ λ_a n_a + λ_b n_b ⇔` binomial are not stated); `p_j ∤ n_a n_b`, Lemmas C, Z, Z′ and the certificates
are not in Lean."

**F6 (SHOULD, the note §5, last sentence).**
Old: "and the consequence modulo 8 is `two_sq_of_steps`, which
gives `p ≡ ±1 (mod 8)` without assuming `p ≡ 1 (mod 4)`; the bound and the certificates are not in Lean."
New: "at `π_j` only (the form at `conj(π_j)`, with constant `2t`, is not stated); the consequence modulo 8 is
`two_sq_of_steps`, an arithmetic statement about integers `e, a, b` (not tied in Lean to the steps) which takes `p ∤ a`
(here `p_j ∤ n_1`, from Lemma I, not in Lean) as a hypothesis and gives `p ≡ ±1 (mod 8)` without assuming
`p ≡ 1 (mod 4)`; the bound and the certificates are not in Lean."

**F7 (NIT, LEDGER, the mod-8 clause).** Old: "which the Lean statement does not assume." New: "which the Lean statement
does not assume; `e, a, b` are integers not tied in Lean to the steps, and no Lean theorem composes it with
`half_int_dvd`."

**F8 (NIT, note §9 and R-LEAN-093-TRI).** Old (§9): "tier A subject to the CI build and audit of the
  release" New: "tier A subject to the CI build and axiom audit of the
  release". Old (RESULTS_INDEX tier cell): "A (subject to the CI build and audit of the release)" New: "A (subject to the
CI build and axiom audit of the release)".

**F9 (NIT, forge docstring).** State what 3 and 4 test. Old: "3 Lemma R(a) with `π⁵` in place of `π⁴`
4 Lemma R(b) with `π³` in place of `π²`" New: "3 Lemma R(a) with `π⁵` in place of `π⁴` (refused by type mismatch: the
proved statement is not the stronger one; no data show it false)
4 Lemma R(b) with `π³` in place of `π²` (the same)". And for 2, append "(refused because `linarith` fails; not shown
false on data)". Optional: add variants 7–9 (task 5).

**F10 (NIT, module docstring line 6).** "Kernel-checked algebraic steps of the three-prime argument (tier D) of" can
be read as "these steps are tier D". New: "Kernel-checked algebraic steps of the three-prime argument of", and after
"…section 2 of the note) is not in this file, nor anywhere in Lean." add "The argument of the note stays tier D."

**F11 (NIT, CHANGES and LEDGER).** "Not reviewed as Lean by a separate agent" is now out of date in part. If the
conductor keeps this review: "Its statements, hypotheses and wiring were read by one separate AI review (REVLEAN; not
compiled by it, not peer review); its proofs were checked only by the Lean kernel in the module build."

## What I could not check without compiling

* That the proofs compile: taken from the module build log (`build_1.txt`, exit 0, 30 standard axiom lines); I read
  every statement and proof sketch but proved nothing myself in Lean.
* That the audit of the whole library on this tree prints exactly the extended `audit_*.txt` (a prediction from the
  probe), and that `lake env lean scripts/checks/ThreePrimeForge.lean` from the repository root prints the same five
  line numbers with the path prefix CI's `sed` expects (the probe built it under another path).
* That my proposed forges 7–9 elaborate and that `decide +kernel` evaluates `Kdeg` within limits.
* My checks of signs, identities and the E1/E2 exhaustion are of my own Python reading of the definitions, not of Lean.

## What a person must still check

* That `bk`, `col`, `Vr`, `acol` are the note's `b_j(κ)`, `w_a`, `V_a`, `a_x` (my table above is one AI reading).
* That the unit division from `π_j² ∣ Φ` (and `π_j² ∣ a_d − 2a_1`) to the monomial congruences of Lemmas I and H used
  by the certificates is right (`π_j ∤ Q`, `λ = ±1`): it is the one algebraic step between the Lean file and the note's
  certificates, and it is prose only.
* That CI's full build and audit pass on the release tree.

## Memory note for the conductor

Nothing from the user's memory was used beyond the repository conventions already in COMMON_RULES.
Stop: Thu Dec 24 21:29:04 UTC 2026
