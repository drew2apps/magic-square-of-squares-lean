> Integrator's note (I15b, run 15): paths under `z39/` (`/home/claude/conductor/z39/`) are the reviewer's working copy; its seven scripts and their outputs are committed in `experiments/referee_z39/` (the reruns of the authors' scripts, `*_rerun.txt`, are not). Written by an AI model, not read by a person.

Written by an AI model (z39), not read by a person.

# z39 report: review of nine_ratios_sheets/ (round 10) and hourglass_four_forms/ (round 11)

Started: Sat Nov 28 22:52 UTC 2026 (`date -u`). Hard stop 01:00 UTC.

## Progress log
- 22:53 started; read BRIEF_COMMON15.md incl. 22:55 update.
- 23:10 A: structTable located (CoverDescentTable.lean, structChunk9/12/13/16/18 hold (440,279), (627,364), (719,161), (861,620), (991,263)); "5 of 9" holds. Θ₄ for (440,279) is LEDGER line 73, under the Tier C header (line 66): holds. cert_probe.py rerun 22:54 UTC, 38.8 s, `# matches`. partner_forms / partner_forms_half (G1Relations.lean) read; also found lean_rank `CensusClosure.ratio_ne_partner` (square-level partner theorem) not cited by the sheets.
- 23:08 A: identities rechecked with own pair-coordinate code (`z39/check_identities.py`, 22:57 UTC, 0.7 s): the four q₊ identities hold exactly as stated (and four q₋ ones). Lean-order cost of the (195,28) certificate simulated (`z39/cert_cost.py`, 23:00 UTC, 0.04 s): passes, 9,264,398 residue tests (under the 1.7·10⁷ bound). Partner maps checked (`z39/partner_check.py`). Found: SHEET_809_409 §2 mixes F4 conventions (factor 4).
- 23:12 B: a_identities.py rerun 23:04 UTC from the repository root, 3.1 s, all `ok`, `# matches`. Own point counts of D_P against E1² × E3 × E4² (`z39/dp_pointcount.py`, 23:05 UTC, 0.8 s): 6 values of P (d = 1, 2, 194), all good l < 400 (70–73 primes each) and over F_(l²) for l < 60: all agree. Wording of the sieve's bounds being checked; found that b_mwsieve.py's λ₁ is a minimum over the box |b_i| ≤ 12 (not shown to be the lattice minimum).
- 23:12 extra reruns for CI timings: a_controls.py 23:10 UTC 4.7 s `# matches`; c_generic.py 23:10 UTC 30.4 s `# matches`. Own checks: lambda_check.py (23:07, 0.7 s), triv_rank.py (23:08), lean_targets_check.py (23:10). `git status` in int15 clean after every rerun (nothing written there).

## Final

Bottom line. A (nine_ratios_sheets): every factual claim about the repository that I checked holds; the new
composition for (861,620) is sound; the certificate list is usable after four corrections (below). B
(hourglass_four_forms): the identities, the 32 trivial points, genus 5 and the splitting `Jac(D_P) ~ E1² × E3 × E4²`
hold (the last with a missing citation; my own point counts agree); Proposition S is a correct conditional
reduction; the height bounds are mostly labelled conditional, but four sentences state them flatly or omit the
from-memory Silverman constants. No census count is affected; nothing in int15 was edited.

### Part A: verdicts (claims restated with their hypotheses)

A1. "Lean's `structTable` already holds 5 of the 9 open ratios." **Holds.** `MagicSquareOfSquares/CoverDescentTable.lean`,
`structTable = structChunk0 ++ … ++ structChunk18` (line 598): (440,279) line 469 and (719,161) line 527, class 231518
(chunks 9, 13); (627,364) line 510 and (991,263) line 591, class 521266 (chunks 12, 18); (861,620) line 562, class
713842 (chunk 16). Not present: (195,28), (223,167), (609,200), (809,409). Gap in the probe only: `cert_probe.py` (A)
matches the tuple shape anywhere in the file, so `structZero` rows would also count; none of the nine is there.

A2. "For (861,620) its class 713842 is the class of the closing quartic `q₊L2L3`, so that class step is tier A up to
one identity." **Holds.** Recomputed in my own pair coordinates (`z39/check_identities.py`, not from `cert_probe.py`):
`Q 861 620 u v (false,false,false) = P0·P8·PL·PU = −2i·conj(v⁴·q₊L2L3(−iu/v))` for all `m, n, u, v` (and the three other
q₊ identities, and four q₋ ones); `713842 = 2(861² − 620²)`, the degenerate class (`class_p23_square_type`), equal
to the `d` of curve `+23` in `second_123.jsonl`; numerically `713842·Q_f` is a Gaussian square at `(u, v) = (±1, 1)` for
all eight `f`. With `class_of_mem_structTable` (hypotheses: `IsCoprime u v`, the four norms squares; supplied from
`FullSquares` exactly as in `no_fullSquares_of_entry`, lines 770–787) this gives `713842·Q(s0) ∈ K*²`. Precisely:
tier A + one ring identity (sympy, not yet Lean) + one line by hand (divide by `(1 − i)²`, conjugate); the link
`u/V = |t|` stays by hand, as on every route. Not said in `SECOND_DESCENT_CHAIN.md`, `SECOND_DESCENT.md`,
`audit/SECOND_DESCENT_SHEET.md` (0 occurrences of `structTable`) nor in any review (grep).

A3. "`Θ₄` is tier C in LEDGER.md." **Holds** (row at line 73, under the Tier C header of line 66; the `L`-value row,
line 130, is under Tier D, line 111).

A4. "`LAST_PAIR.md` §3 prints older constants than §18." **Holds, incomplete.** §3 Lemma 4: `c₁ = 236.45`, `c₂ = 216.64`,
`h₂(C) ≤ 7.78·10⁵`; also Lemma 5 (`6.03·10⁹`, `a, b ≤ 14,175`) and §4's table (`7.78·10⁵`, `6.03·10⁹`, `14,175`);
§18 / `exact_last_pair.txt` S8: `197.623`, `177.860`, `7.0104·10⁵`, `5.3929·10⁹`, `13406`.

A5. Partner implications. **Holds with gaps.** The partner map is in Lean only as identities: `G1.partner_forms`
(used for 609:200 → 809:409, `m + n` odd) and `G1.partner_forms_half` (223:167 → 195:28, 719:161 → 440:279,
991:263 → 627:364), each with `t − 1 ≠ 0`; plus, not cited by the sheets, the square-level
`LeanRank.CensusClosure.ratio_ne_partner` (lean_rank). Rechecked (`z39/partner_check.py`): each partner form at
`(t+1)/(t−1)` is a rational square times a form at `t` (order `[3, 1, 4, 0, 2]`), and `t = 1` is a solution iff `S` is
a square (only for 609:200). Errors in the stated implications: the disjunct `t = 0 ∨` (223, 719, 991) is
superfluous, so the statement asked for is weaker than what the identities give; only `t = 1` matters (not `±1`);
the non-square needed is `S` (`4S` equivalent); "`norm_num`" is unverified; `SHEET_223_167` says "three
identities" (there are five) and states two different implications (lines 61, 63).

A6. Chains against LEDGER and the chain. **Holds with gaps.** Tiers cited agree with the ledger (class A; local step
D; `L`-value D; `Θ₄` C; `E_a` D, z26; Theorem A C). Missing: chain risk 4 (special points and order-2 torsion treated
in code only) appears in no sheet; the one-line class composition of chain step 4 is untagged in sheets 195, 440;
`SHEET_809_409` §2 mixes conventions (`F4 = 2S(t²+1)` with `φ₁ = (ct², 2cy)`: false by a factor 4; checked by sympy;
`ea_dm.py` uses `F4 = S(t²+1)/2`). Totals of the summary (31, 23, 8, 5) recomputed: right.

A7. `cert_probe.py`: read, rerun 22:54 UTC, 38.8 s, `# matches`. Its (C) predicate re-implemented by me from
`RankZeroGen.lean` itself, in Lean's evaluation order (`z39/cert_cost.py`): the (195,28) certificate passes;
9,264,398 residue tests, so "at most 1.7·10⁷" holds.

### Part A: the certificate list (a), (b), (c) — specification and the Lean statements I would ask for

(a) "eight products equal quartics" is overstated: four of the eight products are `±2i` times a `q₊` quartic or its
conjugate (the same four are `±2i` times a `q₋` one); four match nothing. Otherwise well specified. Ask for, in
`namespace MagicSquareOfSquares.CoverDescent` (all checked by `z39/lean_targets_check.py`, sympy):

```lean
/-- `v⁴·q₊L1L4(−iu/v)` (= right side of `SecondDescentIdentities.coords_quartic_p14`). -/
def V14 (m n u v : ℤ) : ℤ × ℤ :=
  (m*n*(m^2+n^2)*v^4 - 2*(m^4+m^3*n+m*n^3-n^4)*u^2*v^2 + m*n*(m^2+n^2)*u^4,
   (m^4+2*m^3*n+2*m^2*n^2-2*m*n^3+n^4)*(u*v^3 - u^3*v))
/-- `v⁴·q₊L2L3(−iu/v)` (= right side of `coords_quartic_p23`). -/
def V23 (m n u v : ℤ) : ℤ × ℤ :=
  (m*n*(m^2+n^2)*v^4 - 2*(-m^4+m^3*n+m*n^3+n^4)*u^2*v^2 + m*n*(m^2+n^2)*u^4,
   (m^4-2*m^3*n+2*m^2*n^2+2*m*n^3+n^4)*(u^3*v - u*v^3))
/-- `v⁴·Q₁(−iu/v)`, `Q₁ = q₊L1L3` (LAST_PAIR §1). -/
def V13 (m n u v : ℤ) : ℤ × ℤ :=
  (m*n*(m^2+n^2)*v^4 + 2*(m-n)^2*(m+n)^2*u^2*v^2 - m*n*(m^2+n^2)*u^4,
   (m-n)*(m+n)^3*u^3*v - (m-n)^3*(m+n)*u*v^3)
/-- `v⁴·Q₂(−iu/v)`, `Q₂ = q₊L2L4`. -/
def V24 (m n u v : ℤ) : ℤ × ℤ :=
  (m*n*(m^2+n^2)*v^4 - 2*(m-n)^2*(m+n)^2*u^2*v^2 - m*n*(m^2+n^2)*u^4,
   (m-n)*(m+n)^3*u*v^3 - (m-n)^3*(m+n)*u^3*v)

theorem Q_fff (m n u v : ℤ) : Q m n u v (false, false, false) = gm (0, -2) (cj (V23 m n u v))
theorem Q_ftt (m n u v : ℤ) : Q m n u v (false, true, true) = gm (0, 2) (V14 m n u v)
theorem Q_ttt (m n u v : ℤ) : Q m n u v (true, true, true) = gm (0, 2) (V13 m n u v)
theorem Q_tff (m n u v : ℤ) : Q m n u v (true, false, false) = gm (0, -2) (cj (V24 m n u v))
-- `±2i = (1 ± i)²`: from `d·(±2i)·p = (a+bi)²`, `a ≡ b (mod 2)`; take `((a+b)/2, (b−a)/2)`, resp. `((a−b)/2, (a+b)/2)`
theorem GSqP.of_gm_two {d : ℤ} {p : ℤ × ℤ} (h : GSqP d (gm (0, 2) p)) : GSqP d p
theorem GSqP.of_gm_neg_two {d : ℤ} {p : ℤ × ℤ} (h : GSqP d (gm (0, -2) p)) : GSqP d p
theorem class_861_620 {u v : ℤ} (hcop : IsCoprime u v)
    (h0 : ∃ w, nrm (P0 861 620 u v) = w ^ 2) (h8 : ∃ w, nrm (P8 861 620 u v) = w ^ 2)
    (hL : ∃ w, nrm (PL 861 620 u v) = w ^ 2) (hU : ∃ w, nrm (PU 861 620 u v) = w ^ 2) :
    GSqP 713842 (V23 861 620 u v)
theorem class_627_364 {u v : ℤ} (hcop : IsCoprime u v) (h0 …) (h8 …) (hL …) (hU …) :   -- as above at 627 364
    GSqP 521266 (V13 627 364 u v) ∧ GSqP 521266 (V24 627 364 u v)
```
(membership: `(861, 620, [2, 3, 5, 7, 31, 41, 241, 1481], 713842, [13, 37, 61, 1061]) ∈ structTable` and
`(627, 364, [2, 3, 7, 11, 13, 19, 263, 991], 521266, [5, 29, 37]) ∈ structTable`, by `decide +kernel`). Optional and
worth it: strengthen `G1.exists_coprime_squares_full` with `(u : ℚ) / V = |t|`, which removes the step-1 hand link.

(b) Well specified; data verified. In `lean_rank`, beside `RankZeroCensus` (open `LeanRank.RankZeroGen`):
```lean
def c_195_28 : Cert where
  e₂ := 77618
  e₃ := 49729
  S₁ := [2, 197, 223]
  S₂ := [2, 167, 197]
  good := [(1, 1), (1, -1), (2, 2), (2, -2)]
  tables := [(2, 4, sq4), (2, 8, sq8), (2, 16, sq16), (2, 32, sq32), (167, 167, sq167), (197, 197, sq197)]
theorem c_195_28_check : c_195_28.check = true := by decide +kernel
theorem c_195_28_tables : c_195_28.TablesOK := …
/-- `y² = x(x − 2·197²)(x − 223²)`, the translate `x ↦ x − 223²` of the Frey curve
`y² = x(x + 223²)(x − 167²)` of `GaussDescent.quartic_b_frey` at 195 : 28. -/
theorem finrank_195_28 : Module.finrank ℤ (curve 77618 49729).Point = 0
```
via `finrank_eq_zero_of` with `cover_of_factor` lists `[2, 197, 197, 223, 223]`, `[2, 167, 167, 197, 197]` and
witnesses `t0`: class `(2, −2)`, `(w₁, w₂, w₃) = (197·223, 197, 223/2)`; `t2`: `(2, 2)`, `(197, 197·167, 167/2)`; `t3`:
`(1, −1)`, `(223, 167, 223·167)`. Not stated in the list: the translation to the Frey model is a separate Lean step,
and the Frey algebra is in the main library (toolchain v4.33.1) while the checker is in lean_rank (v4.36.0).

(c) Well specified after correcting A5. In `namespace MagicSquareOfSquares.G1` (a file importing `G1Full`,
`G1Relations`):
```lean
theorem fullSquares_partner {m n M N : ℕ} (hM : (M : ℚ) = m + n) (hN : (N : ℚ) = m - n) {t : ℚ}
    (ht : t ≠ 1) (h : FullSquares m n t) : FullSquares M N ((t + 1) / (t - 1))
theorem fullSquares_partner_half {m n M N : ℕ} (hM : 2 * (M : ℚ) = m + n) (hN : 2 * (N : ℚ) = m - n)
    {t : ℚ} (ht : t ≠ 1) (h : FullSquares m n t) : FullSquares M N ((t + 1) / (t - 1))
theorem not_fullSquares_one {m n : ℕ} (h : ¬ IsSquare ((m : ℚ) ^ 2 + (n : ℚ) ^ 2)) : ¬ FullSquares m n 1
theorem fullSquares_223_167 {t : ℚ} (h : FullSquares 223 167 t) : FullSquares 195 28 ((t + 1) / (t - 1))
theorem fullSquares_719_161 {t : ℚ} (h : FullSquares 719 161 t) : FullSquares 440 279 ((t + 1) / (t - 1))
theorem fullSquares_991_263 {t : ℚ} (h : FullSquares 991 263 t) : FullSquares 627 364 ((t + 1) / (t - 1))
theorem fullSquares_609_200 {t : ℚ} (h : FullSquares 609 200 t) :
    t = 1 ∨ FullSquares 809 409 ((t + 1) / (t - 1))
```
(non-squares `77618, 542882, 1051250`: brackets `278 < r < 279`, `736 < r < 737`, `1025 < r < 1026`, the pattern of
`Examples.bremner_not_isSquare` after a cast lemma such as lean_rank's `Rat.isSquare_intCast_iff`.)

### Part B: verdicts

B1. Four forms squares ⇔ third line full (given lines `PQ`, `P·conj Q`, `e² = N(P)N(Q)`): **holds.** `a_identities.py`
rerun 23:04 UTC, 3.1 s, all `ok`, `# matches`; the equivalence is one line from `e² ± (a+b) = AQ₁² + BQ₂²`,
`BQ₁² + AQ₂²` and `e² ± a = (Re G_a ± Im G_a)²`. The Hilbert-90 argument that every pair of full lines has this form
is correct as written.
B2. 32 trivial points, `D_P(ℚ) ≠ ∅` for `P₁P₂(P₁² − P₂²) ≠ 0`: **holds.**
B3. Genus 5 and `Jac(D_P) ~ E1² × E3 × E4²`: **holds with a gap** (the decomposition into the seven quotients is
used without a citation). My own count (`z39/dp_pointcount.py`, 23:05 UTC, 0.8 s; no dplib): 6 values of `P`
(`d = 1, 2, 194`), all good `ℓ < 400` (70–73 primes each) and all good `ℓ < 60` over `F_(ℓ²)`: equal in every case.
B4. Ranks of the trivial points 2, 1, 2 (3 on `E4` when `d ≤ 2`): recomputed with my own points (`z39/triv_rank.py`,
PARI height matrices) at 5 `P`: same. Computed (PARI), as the note says; mod-2 descent cannot confirm `E1`'s 2 (the two
classes differ by a torsion class at `P = 3 + 4i`).
B5. Proposition S: **holds** as a conditional reduction (proof read step by step).
B6. Height bounds never presented as theorems: **fails in four places** (replacements below). Also unstated:
`b_mwsieve.py` takes `λ₁` as the minimum over `|b_i| ≤ 12`; in 10 of 10 rank-2/3 clean cases that I recomputed
(`z39/lambda_check.py`, PARI `qfminim`, and `169·μ_min ≥ λ₁`) it is the lattice minimum and equals the printed value.
`ROUND11_NOTES` §1.2 and line 87 are correctly worded.

### Exact replacement text

A, `CERTIFICATE_LIST.md`:
1. Item 1 heading: "**The eight products are the quartics**" → "**Four of the eight products are the `q₊` quartics, up
   to `±2i` and conjugation**".
2. Item 3, from "From `partner_forms`, …" to "…where `t = 1` is degenerate." → "From `partner_forms_half`:
   `FullSquares 223 167 t → FullSquares 195 28 ((t+1)/(t−1))`, and the same for `719 161 → 440 279` and
   `991 263 → 627 364`; from `partner_forms`: `FullSquares 609 200 t → t = 1 ∨ FullSquares 809 409 ((t+1)/(t−1))`.
   The first three need only that `t = 1` is no solution, `¬ IsSquare (S : ℚ)` for `S = 77618, 542882, 1051250`
   (at `t = 1` the middle diagonal cell is `S`); at (609,200) `t = 1` is degenerate. The repository has the identities
   and, for magic squares, `LeanRank.CensusClosure.ratio_ne_partner`, not these implications."
3. Item 2, after "at most 1.7·10⁷ residue tests under `decide +kernel`": insert " (9,264,398 when evaluated in
   Lean's order; review z39)".

A, sheets:
4. `SHEET_223_167.md` §2 step 3: "three identities; that a square times a rational square is a square, and the
   remaining two forms, are by hand, one line;" → "its five identities, one per form; that a rational square
   divided by `(2(t − 1))²` or `(t − 1)²` is a square, by hand, one line;".
5. `SHEET_223_167.md` §4, `SHEET_719_161.md` §4, `SHEET_991_263.md` §4: delete "`t = 0 ∨`" from the Lean statement;
   in `SHEET_223_167.md` replace "`¬ IsSquare (4 * 77618 : ℚ)` by `norm_num`/`decide`" by "`¬ IsSquare (77618 : ℚ)`
   (a cast lemma and the bracket `278 < r < 279`, as in `Examples.bremner_not_isSquare`)".
6. `SHEET_809_409.md` §2, Objects: "`F4 = 2S(t² + 1)`" → "`F4 = S(t² + 1)/2` (as in `ea_dm.py`)".
7. `SHEET_195_28.md` step 10, `SHEET_440_279.md` step 10, `SHEET_861_620.md` step 9: append "The special points and
   the torsion points of order 2 are treated in code only (`second_exact.py`, lines 229–251), with no written argument
   (`SECOND_DESCENT_CHAIN.md` step 8, risk 4)."
8. `SHEET_195_28.md` step 4 and `SHEET_440_279.md` step 4: "**[Lean identity; computation K2]**" → "**[Lean identity;
   by hand, one line; computation K2]**".
9. `SUMMARY.md` §4, second bullet, append: "§3's Lemma 5 and §4's table also keep `6.03·10⁹` and `a, b ≤ 14,175`
   (§18: `5.39·10⁹`, `13,406`)."
10. `SUMMARY.md` §3 item 1 and `SHEET_861_620.md` §2: "up to a one-line identification" → "up to one ring identity
    (sympy, not yet in Lean) and one line by hand".

B:
11. `FOUR_FORMS.md` §0 item 5: "bounds `log N(Q) > 1.6·10¹⁷ … 7.4·10⁷⁰` under an assumption on generators (section
    5.4)." → "bounds `log N(Q) > 1.6·10¹⁷ … 7.4·10⁷⁰` that are not theorems: they assume that PARI's points generate
    `E(ℚ)` (saturated at primes ≤ 100 only), take the rank from PARI's `ellrank`, and use Silverman's `μ(E)` with
    coefficients quoted from memory (sections 5.3–5.4)."
12. `FOUR_FORMS.md` §5.4, example bullet: "`ĥ(M) ≥ 2.5·10⁶⁵`." → "`ĥ(M) ≥ 2.5·10⁶⁵` if PARI's generator generates
    `E3(ℚ)` modulo torsion (saturated at primes ≤ 100 only); not a theorem."
13. `FOUR_FORMS.md` §5.4, "saturation is certified by PARI at primes ≤ 100 only):" → "saturation is certified by PARI
    at primes ≤ 100 only; `λ₁` is the minimum over `|b_i| ≤ 12`), and, for `N(Q)`, Silverman's bound of §5.3 with
    `μ(E)` as quoted from memory:".
14. `NOTES.md` finding 6: "(assumption: the PARI points generate; saturated at primes ≤ 100 only):" → "(assumptions,
    so not theorems: the PARI points generate, saturated at primes ≤ 100 only; Silverman's `μ(E)` as quoted from
    memory):"; and "`log N(Q) > 2.5·10⁶⁵`." → "`log N(Q) > 2.5·10⁶⁵` under the same assumptions."
15. `FOUR_FORMS.md` §4.3 heading: "(proved from 4.1–4.2 for the listed `P`;" → "(follows from the ranks computed
    (PARI) in 4.1–4.2, for the listed `P`;".
16. `FOUR_FORMS.md` §2, after "So `Jac(D_P) ~ E1² × E3 × E4²`.": insert "(the Jacobian of a `(ℤ/2)³`-cover of the line
    is isogenous to the product of the Jacobians of its seven quotients by subgroups of order 4: Kani–Rosen, Math.
    Ann. 284 (1989); citation from memory, not opened)".

### CI lines (times measured here, 2 shared cores, `nice -n 10`, from the repository root)
- `python3 -I experiments/research-pairing/nine_ratios_sheets/cert_probe.py` — 22:54 UTC, 38.8 s, `# matches`.
- `python3 -I experiments/research-pairing/hourglass_four_forms/a_identities.py` — 23:04 UTC, 3.1 s, `# matches`.
- `python3 -I experiments/research-pairing/hourglass_four_forms/a_controls.py` — 23:10 UTC, 4.7 s, `# matches`.
- `python3 -I experiments/research-pairing/hourglass_four_forms/c_generic.py` — 23:10 UTC, 30.4 s, `# matches`.
Not rerun: `b_table.py`, `b_search.py`, `b_mwsieve.py`, `b_mwsieve_control.py` (minutes; not in CI).
Review scripts (in `/home/claude/conductor/z39/`, outputs beside them): `check_identities.py` (0.7 s),
`cert_cost.py` (0.04 s), `partner_check.py`, `lean_targets_check.py`, `dp_pointcount.py` (0.8 s),
`lambda_check.py` (0.7 s, PARI), `triv_rank.py` (PARI).

Not done: no Lean build (none here); no paper opened (Silverman's `μ(E)` agrees with my recollection, which is also
memory); `b_search.py`, `b_mwsieve.py` not rerun.
