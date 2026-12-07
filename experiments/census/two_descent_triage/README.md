Written with Claude (an AI model) for this project (agent i21, run 21, release 0.8.4).

# `two_descent_triage/`: can a 2-descent move a computation-only closure to Lean? (K12's triage, REFK12's exact bounds)

**Tier D (computed / experimental)** (`LEDGER.md`, "Tiers"). Not counted; it changes no closure and no count (425
listed, 425 closed, 0 open; 293 with a Lean proof, 132 on computations only since release 0.9.1; 233 / 192 before). No person has read any of it. Until
release 0.8.4 these programs were outside the repository (`LEDGER.md`, the row of K12's checker, said so); i21 copied
them here and reran the cheap steps.

## The question and the answer

Build agent K12 (run 18) wrote a Lean checker for full 2-descents over `ℚ × ℚ(√D)` (`lean_rank/LeanRank/QuadCert.lean`,
`LEDGER.md` tier A) and asked which computation-only closures it could move to Lean. A 2-descent (full, or along
2-isogenies) proves rank 0 on a curve `E` only if `dim Sel²(E) = dim E(ℚ)[2]`. K12 computed, for every curve of every
"closing" isogeny class, whether that holds.

- **Rows**: 136 = the 78 census pairs closed by rank 0 that have no Lean proof (`census78.txt`; i21 checked on 3 December
  2026 that they are exactly the 78 rows of `docs/CENSUS_TABLE.md` with a rank-0 method and tier "computation only") ∪
  the 118 rows that build agent K7 (run 17) found blocked by `Ш[2]` (overlap 60; the other 58 already have a Lean proof).
- **Closing classes**: the isogeny classes (PARI's `ellisomat`, untrusted) of K7's 16 curves per pair (the 12 curves of
  `docs/G1_FULL_SYSTEM.md` Result 3 and 4 full-2-torsion curves of the partner) that have PARI rank bound 0 somewhere in
  the class, and for the `L`-value rows both `w·f0·f8` and `w·K`; 109 classes, 772 curves. That each class is closed
  under rational 2-isogenies is checked exactly (`closure.py`, 118 classes with the dropped ones; REFK12's
  `refk12/closure_check.py`, the 109: 1326 isogenies, 0 failures).
- **Answer: 0 of 136 rows.** On all 772 curves `dim Sel²(E) > dim E(ℚ)[2]`, by exact lower bounds with no PARI in the
  bound from REFK12's separate code: the 2-isogeny bound of `refk12/isog_sel.py` (sampled local images, each sample an
  exact square test, so a lower bound), `refk12/full2.py` (complete 2-descent over `ℚ × ℚ` on the curves with full
  2-torsion), on 771 curves (`refk12/triage_all.tsv`); on the 772nd (`a = −709289630404`, `b = 20882706457600000000`)
  explicit everywhere-local witnesses, `refk12/lift_witness.py`, `refk12/lift_witness_709.txt`, give `dim Sel² ≥ 3 > 1`.
  So **none of the 78 rank-0 computation-only closures moves to Lean through such a 2-descent**; the split stayed 233 /
  192 (since release 0.9.1, 60 of the 78 are in Lean by 4-descents, `lean_rank/LeanRank/QF78/`; `LEDGER.md`). Scope (REFK12's correction of K12's wording): curves of the classes of the 12 curves of the pair and the 4
  full-2-torsion curves of the partner; REFK12's PARI screen of the partner's other 8 curves (`refk12/partner_check.*`)
  finds none either; other quotient curves, 3-descents, Cassels–Tate pairings and second descents are not covered;
  the other 114 computation-only closures (Demjanenko–Manin, four points) were not triaged.
- K12's own values (`sel2.py`: exact local images, global generators from PARI's `S`-units, so a lower bound only if
  those are independent modulo squares, which `selpari.py` does not check) equal PARI's `ellrank` on 771 curves and are
  a lower bound (`selsmall.py`, small generators kept only when independent) on one. The verdicts rest on REFK12's
  bounds, not on these.

Reviews: REFK12 ([reviews/review_refk12.md](../../../reviews/review_refk12.md)): the checker holds; the triage holds with
gaps in wording (applied in 0.8.2). K12's report and REFK12's report are the conductor's; their findings are summarised
in that review.

## Files

| file | what | by |
|---|---|---|
| `triage.py`, `sel2.py`, `selpari.py`, `selsmall.py` | the triage: per row, the closing classes, PARI's torsion and `ellrank`, K12's `dim Sel²` | K12 |
| `triage2.jsonl`, `triage2.log` | its output (the second pass, classes told apart by minimal models; the first pass, `triage.jsonl`, told them apart by `j` and merged twists: not copied) | K12 |
| `redo4.py`, `redo4.out`, `triage_fix.jsonl` | the 4 curves the PARI path did not finish: one by `sel2` with a wider real-place sampling, three by `selsmall.py` (exact lower bounds) | K12 |
| `summarize_triage.py`, `triage_k12.tsv` | the table, one row per pair, regenerated from `triage2.jsonl` and `triage_fix.jsonl` | K12 |
| `closure.py` | the exact check that every class of `triage2.jsonl` is closed under rational 2-isogenies | K12 |
| `census78.txt` | the 78 rows | K12 |
| `k7_inputs/curves12.py`, `curves12.jsonl`, `curves12.log` | K7's stage 1 (run 17): PARI data on the 16 curves of each of the 268 rank-0 pairs; read by `triage.py` | K7 |
| `k7_inputs/triage.tsv` | K7's triage table (its stage 2, from files not copied here); `triage.py` reads only its status column | K7 |
| `refk12/isog_sel.py`, `full2.py`, `lift_witness.py`, `lift_witness_709.txt` | REFK12's exact lower bounds and the witnesses for the one curve where the isogeny bound is not enough | REFK12 |
| `refk12/triage_check.py`, `triage_all.tsv`, `triage_all.log` | the bounds on all 772 curves, with PARI's `C = T + r2 + s` beside them (a comparison, not an input) | REFK12 |
| `refk12/triage_sample.tsv`, `triage_sample.log` | an earlier run of `triage_check.py` on 47 curves, before `full2.py` was used for full 2-torsion (on 13 of them its column L is the isogeny bound alone, lower than in `triage_all.tsv`; 15 rows differ in some column) | REFK12 |
| `refk12/closure_check.py`, `test_isog.py`, `test_full2.py` | the 2-isogeny closure of the 109 classes; sanity tests of `isog_sel.py` (never above PARI's `C`, 298 random curves) and `full2.py` (equal to PARI's `C`, 199 random curves) | REFK12 |
| `refk12/partner_check.py`, `partner_check.jsonl`, `partner_check.log` | the PARI screen of the partner's other 8 curves | REFK12 |

Provenance: K12's scratch folder `k12/` (30 November – 1 December 2026), K7's `k7/` (29 November 2026), REFK12's
`refk12/` (1 December 2026), copied unchanged except the lines that named folders outside the repository (each marked
`# i21`): the scripts now read this folder, `k7_inputs/`, and the repository's `scripts/census/g1_full/global.py` (byte for byte
the copy REFK12 used) and `lean_rank/scripts/gen_quad_cert.py` (`lift_witness.py`; REFK12 used an earlier version, with
the same output, below); `summarize_triage.py` writes to `$TRIAGE_TSV` if set. Not copied: K12's other scratch (the
checker's demonstrations and forge twins, which are in `lean_rank/scripts/`), the first pass `triage.jsonl`, K7's stage 2
files (`triage2.py`, 2 MB of output), REFK12's Lean forge (run on GitHub in run 18) and `census_spot.py`.

## How to run (from the repository root; Python 3.13, SymPy, cypari2 with PARI 2.17.4)

| command | i21, 3 December 2026 |
|---|---|
| `python3 -I experiments/census/two_descent_triage/closure.py` | 1 s: `118 classes, 844 curves; classes not closed under 2-isogenies: 0` |
| `TRIAGE_TSV=$(mktemp) python3 -I experiments/census/two_descent_triage/summarize_triage.py` | under 1 s; the table byte-identical to `triage_k12.tsv`; `136 rows; 1228 curve computations; 0 errors`; 58 + 18 + 60 rows "not reachable" |
| `python3 -I experiments/census/two_descent_triage/refk12/closure_check.py` | 4 s: `classes 109 curves 772 2-isogenies checked 1326 failures 0` |
| `python3 -I experiments/census/two_descent_triage/refk12/test_isog.py` | 38 s: `curves 298 L>C (bug) 0 L==C 188` |
| `python3 -I experiments/census/two_descent_triage/refk12/test_full2.py` | 1 s: `curves 199 bad 0 inexact 0` |
| `python3 -I experiments/census/two_descent_triage/refk12/lift_witness.py -709289630404 20882706457600000000` | 66 s; output equal to `refk12/lift_witness_709.txt` after its header line |
| `python3 -I experiments/census/two_descent_triage/refk12/triage_check.py OUT.tsv sample` | 15 s; the 47 rows equal to the same rows of `refk12/triage_all.tsv` in every column but the time |
| `python3 -I experiments/census/two_descent_triage/refk12/triage_check.py OUT.tsv all` | about 7 minutes (PARI prints many "not enough memory, new thread stack" warnings under a 5 GB `ulimit -v`; harmless); all 772 rows equal to `refk12/triage_all.tsv` in every column but the time: `L > dim E(ℚ)[2]` on 771, the 772nd is the curve of `lift_witness.py` |

Not rerun: `triage.py` (PARI on 1228 curve computations; about 25 minutes in K12's second pass), `redo4.py` (a 6 GB PARI stack),
K7's stage 1 (`k7_inputs/curves12.py`, PARI), `refk12/partner_check.py` (a PARI screen).

## Not done

- The selection of the closing classes rests on PARI (`ellisomat`, `ellrank` in K7's stage 1); only their closure
  under 2-isogenies is exact.
- No person has read the programs; REFK12's programs have had no review of their own.
- The 114 Demjanenko–Manin and four-point computation-only closures were not triaged.
