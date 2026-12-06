Written by an AI model, not read by a person.

> Integrator's note (run 17, I17a): since run 16 the census counts (195,28) and (223,167) as closed (Lean, end to end: `LeanRank.NoMSS195Final.no_mss_195_28`, `no_mss_223_167`; the owner's decision of 29 November 2026, `docs/DECISIONS.md`): 425 listed, 418 closed, 7 open. `LEDGER.md`'s row "9 open" is now the row "7 open". The other seven stay open. The text below is as delivered.
>
> Integrator's note (run 17, i17f): since run 17 the census also counts (991,263), (627,364), (719,161) and (440,279) as closed (Lean, end to end: `LeanRank.NoMSS991Census`, `LeanRank.NoMSS719Census`, the census's form `|b + d| : |h + f|`, both orders; X9's case split with the five-class local step; the owner's decision of 30 November 2026, `docs/DECISIONS.md` §2): 425 listed, 422 closed, 3 open. `LEDGER.md`'s row "7 open" is now the row "3 open". Three of the nine stay open: (609,200), (809,409), (861,620).
>
> Integrator's note (run 17, i17i): since the third decision of run 17, the same day (`docs/DECISIONS.md` §3), the census also counts (861,620), (609,200) and (809,409) as closed (Lean, end to end: `LeanRank.NoMSS861Final`, `LeanRank.NoMSS809Closed`, the census's form, both orders; the rank 0 of their curves by build agent K8's full 2-descents over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`): 425 listed, 425 closed, 0 open; none of the nine is open, and `LEDGER.md` has no row of open ratios.

# NOTES: `experiments/census/nine_ratios_sheets/`

Agent `nine`, research round 10, 28 November 2026 (UTC). Task: the nine open census ratios at "counting standard":
one sheet per ratio in the style of `audit/THEOREM_A_SHEET.md`, a summary table, a certificate list for the Lean
builders. Experiment, not counted; the census and its counts are unchanged; no existing file was edited. Reviewed in
run 15 by a separate hostile AI agent (z39, `reviews/review_z39.md`): holds with fixes (applied).

## Files

| file | what it is |
|---|---|
| `SUMMARY.md` | the nine ratios, partners, arguments and tiers; the table; three findings; where documents disagree |
| `CERTIFICATE_LIST.md` | 15 items in four classes (ready; moderate new Lean; new checker; not possible now), with data sizes and Lean statements |
| `SHEET_195_28.md`, `SHEET_440_279.md`, `SHEET_809_409.md`, `SHEET_861_620.md`, `SHEET_627_364.md` | the five base arguments: statement, numbered chain, computations, certificate assessment, weakest link |
| `SHEET_223_167.md`, `SHEET_719_161.md`, `SHEET_609_200.md`, `SHEET_991_263.md` | the four ratios handled through the Lean partner map |
| `cert_probe.py`, `cert_probe.txt` | three exact probes (below) |
| `NOTES.md` | this file |

## `cert_probe.py`

Run from the repository root: `python3 -I experiments/census/nine_ratios_sheets/cert_probe.py`
(38 s here; prints `# matches` when the output equals `cert_probe.txt`; `--write` rewrites it). Needs sympy; no
PARI. Deterministic (no random choice). Run twice here: `# matches`.

- (A) reads `MagicSquareOfSquares/CoverDescentTable.lean` and `scripts/census/second_descent/second_123.jsonl` as text:
  5 of the 9 open ratios are rows of `structTable`; at (861,620) its class equals the recorded `d` of the closing
  curve. Tested on the nine ratios.
- (B) sympy identities in `ℤ[i][m, n, u, v]`: four of the eight products of `CoverDescent.lean` are, up to
  `±2i = (1 ± i)²`, the quartics `q₊L1L4`, `q₊L1L3` and the conjugates of `q₊L2L3`, `q₊L2L4` (and likewise the `q₋`
  ones). An identity, checked symbolically; not a Lean proof.
- (C) the predicate of the Lean rank-0 checker (`RankZeroGen.Cert.check`), re-implemented from
  `lean_rank/scripts/gen_rank_zero_certs.py` with sets, on three curves: the closing curve of (195,28) closes
  (4 classes left, the torsion images) in 2 of its 6 orderings; the curve of the (223,167) class with
  `dim Sel² = 2` does not close with tables up to 2500 (36 or 96 classes left); the control (440,279) does not
  close (16 or 32 left; `|Sel²| = 16`). Tested on 3 curves. The "work bound" is a count of residue tests, not a
  kernel time. The re-implementation was not compared with the Lean function by running Lean.

## Scripts of the repository re-run here (from the repository root; 2 cores; output compared with the committed file)

| command | time | result |
|---|---|---|
| `python3 scripts/census/second_descent/second_exact.py` | 4.0 s | identical to `second_exact.txt` |
| `python3 scripts/census/second_descent/indep_rank.py scripts/census/second_descent/magma_second_ranks.json` | 3.3 s | identical to `indep_rank.txt` (after removing PARI's stack line) |
| `python3 scripts/census/second_descent/rank0_ct.py`; `… --negative` | 5.0 s; 1.1 s | each prints `# matches` |
| `python3 scripts/census/second_descent/indep_fourclass.py` | 0.1 s | identical |
| `python3 scripts/census/cover_descent/tuple_descent.py magic 627,364` | 0.3 s | identical to `tuple_627_364.txt` |
| `python3 scripts/census/second_descent/exact_last_pair.py` | 5.6 s | identical to `exact_last_pair.txt` |
| `python3 -I experiments/census/ea_dm/ea_dm.py` | 9.3 s | `# matches ea_dm.txt` (stdout has that one line more than the file) |
| `python3 -I reviews/checks/z26/iso195_exact.py` | 9.0 s | identical |
| `python3 -I experiments/census/theta4_440_279/theta4_E1.py` | 12.1 s | identical |
| `python3 scripts/census/second_descent/lball_exact.py` (no flag) | 13.7 s | identical to `lball_exact.txt` |
| `python3 scripts/census/second_descent/indep_class.py` with the nine ratios | 71.6 s | identical to `indep_class.txt` |
| `python3 -I experiments/census/theta4_719_161/e_theta.py` | 37.5 s | `# matches` (stdout has a PARI stack line and that line more) |
| `python3 -I experiments/census/local_step_exhaustion/local_bf.py five` | 73.9 s | `# matches` (stdout has that line more) |

These scripts ran without `-I` when they sit in `scripts/` (they import their neighbours), with
`PYTHONDONTWRITEBYTECODE=1`; none was given `--write`; `git status` shows only this folder as new.

**Not re-run** (long, or not reproducible here): `exact_last_pair.py --negative` (225 s per the audit sheet);
`indep_class.py --selftest` (329 s); `scripts/census/gauss_descent/gauss_descent.py --pmax=200` (237 s);
`local_bf.py four`, `--selftest`, `local_bf_compare.py` (about 100 s each); `ea_dm.py --negative` (about 60 s);
`theta4_controls.py` (62 s); `lball_exact.py --all` (63 s); `mw_sieve.py`, `mw_sieve_big.py`; `kctp.py` (about
3 minutes); `scripts/census/g1_full/rank_indep.py` on its own; anything in Sage, Magma (transcripts only) or Lean.

## What is established, and how

- **Proved here:** nothing. The sheets restate arguments of the repository; their status words are the
  repository's (tier C "a proposed proof" for Theorem A; tier D "computed" for the second descent and `E_a`).
- **Checked symbolically (sympy), 4 identities:** four of the eight products against the quartics, up to `±2i` and
  conjugation (probe B; the other four match nothing; review z39).
- **Tested:** the Lean checker's predicate on 3 curves (probe C); the table lookup on 9 ratios (probe A).
- **Re-run:** 13 commands above, all reproducing.
- **Compositions that are this folder's, not the repository's** (each is a rearrangement of existing steps, to be
  checked like any other line): the class of (861,620) from `class_of_mem_structTable` in place of the local step
  (`SHEET_861_620.md`); (223,167) through the partner map and the second descent of (195,28) (`SHEET_223_167.md`).

## What failed or is weak

- The expectation that the 2-isogenous curve of (223,167) would fit the existing Lean format was wrong (probe C).
- Counts of "computations" depend on how a script's steps are grouped; the grouping is stated in each sheet.
- "Certifiable now" was judged by reading Lean statements and one generator, not by building anything.
- One page each was not kept: the base sheets run to about 110–125 lines.

## What was not done

No Lean build, no kernel timing, no certificate file written for Lean. No paper was opened; no web search (nothing
is claimed as new; "not in the documents read" means a grep of the files named in `SUMMARY.md` §3, not a search of
the whole repository history). The `σ`-equation polynomials and the local-step tables were not extracted, so their
sizes are estimates. The reviews in `reviews/` were read only through the ledger, the chain, the audit sheets and
the notes that summarise them (z7, z18, z21, z25, z26), not in full.
