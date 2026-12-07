Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# Selmer sessions of 3–4 December 2026: `E_08`'s 2-Selmer matrix, the generic ranks of Lemma F's classes, the parity barrier, row (13899, 1180)

**Who wrote it.** Outside AI sessions, not agents of this repository's runs: the round-23 session (Claude, the
long-running session's follow-ups after its L1–L4 bundle: `e08_selmer/`, `row3_qi/`, `row3_chabauty/`,
`parity_barrier/`) and another research session (`other_session/selmer_matrix_e08.py`, its "computation strand"
review of `d477b59`). The conductor wrote the three checks in `parity_barrier/`. **Tier D throughout, not counted,
reviewed only in part (by the hostile review REV25-C, `reviews/review_rev25c.md`); every rank, Selmer or root-number figure comes from one program unless a note says two.** Nothing here
changes a census count, a tier or a closure (425 listed, 425 closed, 0 open; 233 Lean, 192 computation only), and
nothing here has been read by a person.

**Since 0.9.0, three items were promoted to tier C** (written proofs and second exact programs by separate AI writers, w1 and w2,
separate AI reviews, r1 and r2, and a pass confirming the fixes; put in tier C by the owner on 5 December 2026,
passed by 0.9.0's hostile review REV09-T, a separate AI review; `LEDGER.md`, section "Tier promotions of 0.9.0"; review trail
`reviews/tier_promotions_0.9.0/`): for coprime `m, n` with `m − n` odd, `E_08`'s 2-Selmer group as the kernel of the explicit matrix, every local image
proved ([e08_selmer/tier_c_w2/](e08_selmer/tier_c_w2/README.md)); the generic-rank lower bounds of twelve of Lemma
F's classes, with Lemma F ([e08_selmer/generic_rank/tier_c/](e08_selmer/generic_rank/tier_c/README.md)); the closed
forms of the root numbers of `E_08`, `E_LU` and of `E′` when `4 | mn`, every local factor proved
([parity_barrier/tier_c_w2/](parity_barrier/tier_c_w2/README.md)). After the deep review DR26 (5 December 2026) the
owner moved the full closed forms of the root numbers to tier D (second kind): their proof rests on Rohrlich 1993, read
only through PDF-to-text tools; their prime-2 factors `w₂` too (their reduction types at 2 are proved by hand, their
signs rest on the same reading). The rest stays tier D, among it the generic-rank
upper bounds, `E″`'s root number and `E′`'s factor at 2 when `v₂(mn) = 1`.

[0.9.0 note: `row3_chabauty/ROW3_CHABAUTY_NOTE.md` (pinned) quotes a sentence of `BEYOND_THE_WALL.md` ("which needs
Magma") that 0.8.5 removed.]

[I-note for `parity_barrier/PARITY_NOTE.md` (0.9.0, PROMO; the file is pinned by `parity_barrier/SHA256SUMS`, so the
note is here and in `parity_barrier/tier_c_w2/README.md`), to its I25 notes at line 34 ("additive cases were read off
data tables") and line 67 ("Not proved: 2-adic and additive local factors"): for E08, ELU, and E' when 4 | mn, every
local factor, the 2-adic ones and the additive odd cases included, is proved in `parity_barrier/tier_c_w2/PROOF.md`
(LEDGER row "Closed forms of the global root numbers …", tier D (second kind) since DR26, the prime-2 factors included); E'' and E' with v2(mn) = 1 stay from data.]

## Corrections (made by the sessions themselves or at integration; marked in the files)

- **The `p : 2` family is already excluded by Result 1b.** `E08_SELMER_NOTE.md` §4 and `NOTE_4DEC_PART2.md` §4 derive
  rank 0 of `E_08` on a thin family of ratios `p : 2`; every ratio with `v₂(mn) = 1` is already excluded by the Lean
  theorem `IsMSS.edge_norm` (Result 1b of `docs/G1_FULL_SYSTEM.md`: primes `≡ 5 (mod 8)` divide `m² + n²` to an even
  power, and `p² + 4 ≡ 5 (mod 8)`). The session said so itself (`NOTE_4DEC_PART3.md` §1, §4, and dated corrections in
  the two notes). The Selmer computations stand; the family adds nothing. **Withdrawn** as a result about the problem.
- **`other_session/selmer_matrix_e08.py`'s identity `dim Sel² = dim Sel^φ + dim Sel^φ̂` is false in general:** the
  sum is an upper bound for `dim Sel²(E_08)`, not equal to it (on 23 of 297 ratios compared it is exactly 2 more, and
  PARI's `ellrank` agrees with the smaller value on all 23; `NOTE_4DEC_PART2.md` §2). The bound to quote is the full
  2-Selmer matrix bound `rank E_08(ℚ) ≤ dim Sel² − 2` of `e08_selmer/selm.py`. A correction is inserted in the script's
  docstring (marked `[I25 …]`) and an AI-written line after its first line (the script is otherwise as received, sha256 of the received file
  `ddcbfa250530f49f…a7e704728`); it was not run here. When run, its printed `dim Sel^2=` is the upper bound
  `dim Sel^φ + dim Sel^φ̂`, not `dim Sel²`.
- **The cubic models of `row3_qi/` are unsound for elliptic Chabauty** (`row3_chabauty/ROW3_CHABAUTY_NOTE.md`, finding
  1: with `t = a/b` the class of `t − θ` is `δ·b`, so a product of an odd number of linear factors carries the unknown
  class of `b`; only the quartic curves `D_S`, `|S| = 4`, are valid). `row3_chabauty/` supersedes `row3_qi`'s Magma
  scripts `row3_chabauty_t-1.m`, `row3_ellchab.m` and its rank bounds on three-root subsets (`row1_quotient_ranks.*`,
  `row3_quotient_ranks.*`); the 2-cover descent of `ROW3_DESCENT_NOTE.md` itself (2 of `2⁴²` classes survive) is not
  affected by that finding. **Row (13899, 1180) stays closed through its partner** (15079, 12719) (X9's case-split
  second descent, Magma; `experiments/census_extended/extended_table/README.md`, "Degenerate types"); `row3_chabauty` shows that
  elliptic Chabauty over ℚ(i) cannot be run with ranks that 2-descent proves (ten of the twelve quartic quotients have
  rank ≥ 2 if Sha is finite; rank 1 on the last pair would need `dim Sha[2] ≥ 6`), so it gives no second closure with
  present tools.
- **Wording of the parity barrier.** At a ratio where all four root numbers are −1, **2-descent (or any 2-power descent) cannot prove rank 0 for any of
  the four rank-0 elliptic quotients** (`E_08`, `E_LU`, `E′`, `E″`; 2-parity, quoted). Nothing else is barred: `E′` and
  `E″` occur twice in the Jacobian, so Demjanenko–Manin with rank 1 on one of them can close such a ratio (the
  repository's route on `E_a` = `E′`, which closes (609, 200) and, through its partner (223, 167), (195, 28), is of this
  kind: `LEDGER.md`, row "Demjanenko–Manin on `E_a`"), and so can every method that does not need rank 0 of these four.
  The 20 such ratios with `m ≤ 1000` are all closed in the census (`docs/CENSUS_TABLE.md`: 16 by Demjanenko–Manin,
  (195, 28) and (609, 200) by the Lean second-descent chains, (820, 799) and (889, 320) by Magma's two-cover
  descent; in the census also in Lean, `IsMSS.ratio_ne_of_coverDescent`). Two sentences of `PARITY_NOTE.md` and one of `NOTE_4DEC_PART3.md` were completed accordingly (marked
  `[I25 …]`) and made precise by the hostile review REV25-C (marked `[REV25-C …]`).

## What is here, with tier and label

Labels: **already in repo**, **extends**, **new** (not found in the repository; searched `docs/NOVELTY.md`, `LEDGER.md`,
`docs/*.md`, the Lean names, the experiment READMEs), **withdrawn**. The labels follow agent INDEX's
reconciliation (`history/docs/RECONCILE_0.8.5.md`, rows RC-56 to RC-67, RC-80, RC-88, RC-89) where the two differed;
`docs/RESULTS_INDEX.md` (section "Release 0.8.5") lists the results. `row3_chabauty/`, `parity_barrier/`, `parity_barrier/prime2/` and
`uniform_closure/` came after that reconciliation; their labels are the conductor's (4 December).

| folder / file | what | tier | label |
|---|---|---|---|
| `e08_selmer/E08_SELMER_NOTE.md`, `selm.py`, `sel08.py`, `mine.py`, `an.py`, `two.py`, `tab.py`, outputs | `E_08 = Jac(y² = F₀F₈)` as `y² = x(x − a²)(x − b²)`; its full 2-Selmer group as an `F₂`-matrix of Legendre symbols (`selm.py`), agreeing with PARI's `ellrank` on the 500 ratios of `val2_pari.out` and with PARI on the 60 family members of `fam_pari.out` (see `E08_SELMER_NOTE.md` §3) [0.9.0: was "on 560 ratios"]; local images first found by sampling | D (computed; one program, PARI agreeing) | **extends** DES-12, DES-17 (`experiments/local_laws_and_pairings/family_theorem/LAW_B_AND_FAMILY.md`: the forced class `(1, 2mn, 2mn)` in `Sel²(E_08)` and local laws, tier C); the matrix and its rules are new to the repository; that `E_08` is the Legendre curve over `X(4)` is **already in repo** (`experiments/local_laws_and_pairings/explore3/EXPLORATION_3.md`) |
| `E08_SELMER_NOTE.md` §4, "a forced Selmer increase" | `(b, 1) ∈ Sel²` when no prime `≡ 5 (mod 8)` divides `m² − n²` | D | **already in repo**: it is DES-17's Law (b) (`(b, 1)` times the torsion class `(b, 2mn)` is `(1, 2mn)`) |
| `E08_SELMER_NOTE.md` §4 and `NOTE_4DEC_PART2.md` §4, the `p : 2` family | rank 0 of `E_08` on ratios `p : 2` | D | **withdrawn** (already excluded by Result 1b, `IsMSS.edge_norm`) |
| `NOTE_4DEC_PART2.md` §1, `e08_selmer/lemma_f_j/` | the j-invariants of all 16 elliptic classes of Lemma F (none constant; 15 distinct j-functions); the 4 genus-2 classes not isotrivial (numerically) | D (one program each) | **extends** (`XEXC_GEOMETRY.md`, Result 4; Lemma F of this release, `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/LEMMA_F_NOTE.md`) |
| `NOTE_4DEC_PART2.md` §2, `e08_selmer/xchk/` | the cross-check of `other_session/selmer_matrix_e08.py` against `selm.py` (the correction above) | D | **new** (a cross-check) |
| `NOTE_4DEC_PART2.md` §3 | written proofs of the local images of `E_08`'s 2-descent map at every place | D (AI-written proof, unchecked) | **extends** DES-17 (local laws there for the four-form tuples) |
| `NOTE_4DEC_PART3.md` §2, `generic_rank/fam4.py`, `probe.py` | on the one-prime families probed, none forces `dim Sel² = 2` (evidence on samples, not a theorem) | D (computed) | **new** (a negative probe) |
| `NOTE_4DEC_PART3.md` §3, `generic_rank/` | **the generic Mordell–Weil ranks over `ℚ(r)` of the 16 Lemma F classes**: 0 for `E_08`, `E_LU`, `E′`, `E″`; 1 for the other 12 (upper bounds by the Gusić–Tadić specialisation criterion, read from a paraphrase; lower bounds by explicit sections of infinite order); so only the four rank-0 classes can close more than finitely many ratios by rank 0 (with one map); a class of multiplicity `k ≥ 2` still closes a ratio by Demjanenko–Manin wherever its rank is below `k` (e.g. (21, 20) by `E04`, `docs/CENSUS_TABLE.md`) | D (one program, PARI; Gusić–Tadić quoted) | for `E_08`, `E_LU` (rank 0) and `E_0L`, `E_04`, `E_L4` (rank 1): **already in repo** (`XEXC_GEOMETRY.md` §3 over `ℂ(x)`; `EMIX_RANK.md`: `E_mix` = `E_0L`, and `E_c1` ≅ `E_04`, `E_c2` ≅ `E_L4` by `XEXC_GEOMETRY.md:126-127`, by the same Gusić–Tadić method; PART3's explicit sections make the lower bounds for `E_04`, `E_L4` exact); for the other eleven classes: **extends** (new: the ranks over the whole ratio line ℚ(r), among them rank 0 of `E′` (= the repository's `E_a`) and `E″`) |
| `NOTE_4DEC_PART3.md` §5, `generic_rank/fourw.gp`, `four_w.out`, `ratios.*` | the root numbers of the four rank-0 quotients look independent (all four −1 on 20 of 263 filtered ratios `m ≤ 1000`); those 20 are among the 157 pairs Result 3 leaves open, and all are closed in the census by other methods | D (one program, PARI `ellrootno`; `selm.py` agrees on the parity for `E_08`) | **new** (to the repository) |
| `parity_barrier/` (`PARITY_NOTE.md`, PARI code and outputs, `SHA256SUMS`) | closed forms for the root numbers of `E_08`, `E_LU`, `E′`, `E″` found from data and checked against PARI on 18,281 + 1,500 ratios; the 16 sign patterns each about 1/16 on 96,219 admissible ratios; a Chowla-type reading of the density | D (one program; formulas found from data; 2-adic and additive factors not proved) | the 1/16 observation **extends** `NOTE_4DEC_PART3.md` §5 (this release); the closed forms are **new** to the repository (root numbers appear only per curve: CEN-15, TOOL-04, `docs/SECOND_DESCENT.md`; 2-parity is quoted in `docs/SELMER_SQUARE.md`) |
| `parity_barrier/parity_barrier_check_*.py`, `parity_barrier_check_results.txt` | the conductor's checks of the closed forms without PARI (the repository's `lball_exact.py`) | D (a second program) | (a check) |
| `parity_barrier/prime2/` (`PRIME2_NOTE.md`, PARI code and outputs, `SHA256SUMS`, the conductor's `conductor_symid_check.py`; second intake of 4 December) | the prime-2 factors `w₂` of the closed forms, proved by hand for `E_08`, `E_LU` (coprime `m, n` with `m − n` odd; for `E_LU` the closed form fails when both are odd: REV09-T, M2) and `E′` (when `4 \| mn`, every admissible ratio); `w₂(E″)` from data only | D (written proofs, unreviewed except: REV25-C found Steps 2 and 5 to hold, with "ramified" made explicit in (F2), a bracketed reviewer's correction; the conductor checked Step 1 with sympy and read Steps 3–4) | **new** to the repository (no literature search was made; the tools are standard, Frey curves and twists by a ramified character, and Rizzo's table gives the same values on REV25-C's samples; supersedes `PARITY_NOTE.md`'s "2-adic factors from data" for three of the four) |
| `uniform_closure/` (`UNIFORM_NOTE.md`, PARI code and outputs, `summary.py`, `SHA256SUMS`; second intake of 4 December) | a timeboxed search found no infinite family of admissible ratios closed uniformly by 2-descent on the four rank-0 quotients (not a theorem); the measured share closed is 0.58 (all `m < 60`) and at least about 0.42 in every random sample up to `m = 2·10⁵` | D (computed, one program; some runs out of memory, so only lower ends are firm) | **new** (a negative result and a measurement); extends the parity barrier and §2 of `NOTE_4DEC_PART3.md` |
| `row3_qi/` | row (13899, 1180): 2-cover descent of the genus-2 curve over ℚ(i) (2 of `2⁴²` classes in class (2, 1, 2) survive, those of `t = ±1`); Magma scripts not run; rank bounds on three-root subsets (also for row (11165, 7548), `row1/`) | D (one program) | **extends** (rows already closed in the extended census through their partners); the cubic-model parts are superseded (above) |
| `row3_chabauty/` (as received, with its `SHA256SUMS`) | why elliptic Chabauty over ℚ(i) does not close row (13899, 1180): `rank J(ℚ) ≥ 2`, no real multiplication; all 12 quartic curves `E_S/K` of rank ≥ 1, ten of even rank ≥ 2 if Sha is finite; the last pair needs `dim Sha[2] ≥ 6` for rank 1 (two Selmer programs agree) | D (unreviewed; one or two programs as each line says; some conclusions assume Sha finite) | **new** (a negative result); supersedes `row3_qi`'s cubic models; the row stays closed through its partner |
| `other_session/selmer_matrix_e08.py` | the other session's 2-isogeny Selmer program for `E_08` (exact integers and SymPy), validated there on 11 rows of `reviews/checks/z13/indep_b.jsonl` | D | **new** as a program; its "dim Sel² = …" identity **withdrawn** (above) |
| `README_FOLLOWUP_4DEC.txt` | the round-23 session's own index of `e08_selmer/` and `row3_qi/` | — | — |

## Findings worth keeping

1. The generic ranks of the 16 elliptic classes of Lemma F over `ℚ(m/n)` (0 for four classes, 1 for twelve): only
   `E_08`, `E_LU`, `E′`, `E″` can close more than finitely many ratios by rank 0.
2. The parity barrier: the root numbers of those four look independent, so about one ratio in 16 has all four equal to
   −1, and there 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients (Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred); with `m ≤ 1000` there are 20 such
   ratios, all among the 157 that Result 3 leaves open and all closed in the census by Demjanenko–Manin, the Lean
   chains or two-cover descent. The closed forms of the four root numbers (from data; checked by the conductor's
   second program without PARI where the repository's code reaches).

## Sources, and what was left out

- `e08_selmer/` and `row3_qi/`: the round-23 session's follow-up bundle (`<workspace>/b_87e01745/`, from
  its archive `lr23_followup_4dec`, sha256 `e5810612…0f7a0ff`), with `E08_SELMER_NOTE.md` and `NOTE_4DEC_PART2.md`
  replaced by their later versions (the same text plus the dated corrections) from the part-3 bundle
  (`lr23_selmer_part3_4dec`, sha256 `cb942ca8…28a92cfb`), which also gave `NOTE_4DEC_PART3.md` and
  `e08_selmer/generic_rank/`. `NOTE_4DEC_PART3.md` is byte-identical to the uploaded `NOTE_4DEC_PART3.md` before the
  I25 completion. `mine.py` writes `rows.pkl`, which `an.py` reads; `rows.pkl` was not in the bundle.
- `row3_chabauty/`, `parity_barrier/`: the conductor's intake of 4 December (archives
  `lr23_row3_chabauty_4dec` and `lr23_parity_barrier_4dec`; `SHA256SUMS` inside each verified at intake and here,
  `parity_barrier/PARITY_NOTE.md` was changed after intake (the I25 completion of two sentences, REV25-C's brackets,
  one sentence reworded), so its line in `SHA256SUMS` was updated at integration, and lines for the files added at
  integration were added (`parity_barrier/README.md` says which); the received file's sha256 is
  `b3793044fce4fdb8…09d9aed`). The uploaded `ROW3_CHABAUTY_NOTE.md` is
  byte-identical to `row3_chabauty/ROW3_CHABAUTY_NOTE.md`.
- `parity_barrier/prime2/` and `uniform_closure/`: the conductor's second intake of 4 December (archive
  `lr23_prime2_uniform_4dec`, sha256 `61a7bc1e…74b30e`; `SHA256SUMS` inside each verified), with the conductor's
  `conductor_symid_check.py`; their READMEs say what was changed (two bracketed reviewer's corrections in
  `PRIME2_NOTE.md`, one bracket in `UNIFORM_NOTE.md`) and which lines of their `SHA256SUMS` were updated or added at
  integration.
- The conductor's three check scripts: the path of its own clone replaced by the repository's
  `scripts/census/second_descent/` (lines marked `# I25`).
- Outputs and lists cannot carry the AI-written line: `e08_selmer/generic_rank/*.out`, `ratios.txt`, `e08_selmer/xchk/*.txt`, `parity_barrier/*.out` and the two `SHA256SUMS`; they were written by the sessions' programs (PARI, Python) or at intake, and none was read by a person.

## How to rerun

PARI scripts: `gp -q FILE.gp < /dev/null` from their folder (PARI/GP 2.15 or later). Python: `python3 -I -B FILE.py`
(SymPy). The conductor's checks import `lball_exact.py` through their own path line, which since release 0.9.0
(one folder deeper; `scripts/census/second_descent/`) no longer finds it; they are pinned by `parity_barrier/SHA256SUMS`,
so they are run, unchanged, through the runner beside this README (added in 0.9.0; it puts the folder on `sys.path` in
memory), from any directory:

    python3 -I -B experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py E08_ELU   # 17 s
    python3 -I -B experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py Ep_Epp    # 7 s
    python3 -I -B experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py oddpart   # 7 s

(Rerun in 0.9.0 by RS: the three outputs equal `parity_barrier/parity_barrier_check_results.txt`.)

Run by I25 on 4 December 2026: the three checks, results in `parity_barrier/parity_barrier_check_results.txt`
(no disagreement: `w(E_08)` 1037/1037, `w(E_LU)` 527/527 with 510 not computable at 2, full `w(E′)` 74/74,
odd-prime part 284/284 for `E′` and 305/305 for `E″` of 481 ratios; the rest not computable by the repository's code
at 2 or 3). Nothing else in this folder was rerun.
