# Committed outputs that CI did not regenerate

Written 25 November 2026 (UTC) by an AI model (Claude); not read by a person.

**What CI does.** The jobs of `.github/workflows/ci.yml` rerun programs and compare what they print with committed files
by `diff` (`REPRODUCE.md`, section 4). The jobs `build`, `quick`, `four-points`, `descents`, `research`, `last-pair`, `square-section` and `scan-15000`
end with `git diff --exit-code` (the first had it before), so a program that rewrites a committed file instead of
printing it fails the job. **What CI does not do.** It does not run Magma (its answers are transcripts of the public
calculator) or the long runs of class B below, and it cannot check the notes of class C that were written by hand. A
rerun shows that a program gives the committed output with the pinned versions; it does not show that the program
computes what the prose says.

**This list.** The 78 committed files under `scripts/` whose name did not occur anywhere in `ci.yml` at commit `6a54ef4`
(`rank_indep_all.txt`, also missing then, was added to the job `quick` separately), and two more that this search by
name missed: `g1_full/magma_check.txt`, because a file of the same name in `second_descent` is in `ci.yml` (no other
name is shared in this way), and `second_descent/magma_last_pair_raw.txt`, whose name occurs in `ci.yml` only in a
comment (no other file is named only there). Files that `ci.yml` names only as inputs of a command are not listed.
For each file: the class, the command (run from the directory of the file unless another is given), the CI job that
now regenerates it, and the time.

- **A**: regenerable in a few minutes; the CI job named reruns it and compares it byte for byte (after removing PARI's
  line "PARI stack size set to ..." or header lines that the program does not print), unless the row says otherwise.
- **B**: regenerable with the command shown, but not put under CI: too long (time measured or estimated), or, where the
  row says so, not reproducible byte for byte or assembled by hand from the program's output.
- **C**: a transcript of an external tool (the public Magma calculator), or a note of a run written by hand, or a summary
  whose program is not committed. CI cannot regenerate it; the checker that reads it, if any, is named.
- **D**: an input or hint file read by a program; what reads it is named.

Times were measured on 25 November 2026 on a shared 2-core container (load 3 to 11 from other jobs), with Python 3.13,
cypari2 2.2.9 (PARI 2.17.4), sympy 1.14.0, passagemath 10.8.14; GitHub's runner should be faster.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `cover_descent/structure/class_selmer_notes.txt` | C | hand-run with functions of `lean_cert.py` and `class_good.py` (the two short programs are not kept, as its header says); no checker | none |  |
| `cover_descent/structure/xcheck_15000.txt` | A | `(python3 class_selmer_linalg.py 5100 5100 --from 5000; python3 class_selmer_linalg.py 15000 15000 --from 14900)` | scan-15000 | 75 s |
| `cover_descent/tuple_bruteforce_15000_sample.txt` | B | `tail -n +2 tuple_bruteforce_15000_sample_in.txt \| xargs -P 2 -I{} sh -c 'echo "{} $(python3 tuple_bruteforce.py magic {} \| tail -1)"' \| LC_ALL=C sort` (the file is in that order) | none | about 25 s per ratio, 219 ratios: about 1.5 CPU-hours |
| `cover_descent/tuple_bruteforce_15000_sample_in.txt` | D | input of the line above; its lines after the header are `awk 'NR % 40 == 1' structure/class_selmer_15000_list.txt \| cut -d' ' -f1`, which CI now checks | quick (that check) | instant |
| `g1_full/dm4_cross.jsonl` | A | already regenerated: `dm4.py` on the 52 pairs of `dm4_pairs.txt`, compared by `check_evidence.py --dm4` in the fields that do not depend on the basis (not byte for byte: generators and timings can differ); `check_evidence.py` (job `build`) also checks the committed records | four-points (already) | part of that job |
| `g1_full/dm4_log.jsonl` | A | as `dm4_cross.jsonl` (the first 9 pairs of `dm4_pairs.txt`) | four-points (already) | part of that job |
| `g1_full/dm4_degenerate.txt` | A | `python3 dm4_degenerate.py 4,3 15,8 21,20 72,65 425,168 920,129`, against the file without its first line (the command) | four-points | 27 s |
| `g1_full/dm4_validate.txt` | A | `(python3 dm4_validate.py 3,2 2 7/3 11/5 101/17 1009/331 20011/7919; python3 dm4_validate.py 72,65 2 7/3 101/17 1009/331)` (the file names neither pair; found by rerunning) | four-points | 47 s |
| `g1_full/dm_closures.txt` | B | a table assembled from the runs of `dm.py`, `dm2.py`, `dm3.py` (Result 4) and `dm4.py`; no program prints it. `check_evidence.py` (job `build`) checks it against `dm_evidence.txt`, `dm_log.jsonl` and `open_pairs_1000.txt` | none | the runs: about 19 CPU-minutes recorded (sum of the `sec` fields of `dm_log.jsonl`) |
| `g1_full/dm_evidence.txt` | B | as `dm_closures.txt`: assembled from `dm.py - m,n`, `dm2.py m,n`, `dm3.py m,n` on the run pairs (needs passagemath-eclib); checked by `check_evidence.py` | none | as above |
| `g1_full/dm_log.jsonl` | B | the JSON lines of `dm.py`, `dm2.py`, `dm3.py`, one per line of `dm_evidence.txt` (a partner line repeats its run); not byte for byte (field `sec` is a timing); checked by `check_evidence.py` | none | about 19 CPU-minutes recorded |
| `g1_full/dm_sigma_24.jsonl` | A | `python3 dm_sigma.py --effort=4 --magma=magma_sigma2_raw.txt,magma_sigma3_raw.txt` on its 28 pairs in file order (the flags of the job `four-points`, which reruns 9 of them), compared without the field `sec` (a timing). **The committed file is stale in 3 of 56 records**: in two the field `upper` ends with " (magma_sigma2_raw.txt)", which the program no longer prints, and (609,200) E- has rank bounds [2, 4] where the rerun, which now reads Magma's bound 2 in `magma_sigma3_raw.txt`, gives [2, 2] (status "rank not 1" either way; `check_sigma.py` on the rerun reports this one record). So no `diff` line was added; regenerate the file first | none (stale; see the command) | 379 s here under load |
| `g1_full/dm_sigma_306.jsonl` | B | `python3 dm_sigma.py` on its 358 pairs in file order; the flags used are not recorded. A rerun without flags (two processes, 1059 s here) agrees with 641 of the 716 records apart from the timing `sec`; 26 differ only in the generator `G` (PARI can return `-G` or `G + T`; the job `four-points` compares those up to this with `sigma_exact.py --same-group`), 32 have a Magma bound in `magma_sigma2_raw.txt` or `magma_sigma3_raw.txt` (so the file was made with `--magma=...`), and 17 differ in PARI's rank bounds without one. Not byte for byte, so no `diff` line; the job `four-points` reruns 2 of the pairs and compares fields with `check_sigma.py` | none | 1059 s here in two processes (about 5 CPU-minutes recorded) |
| `g1_full/eclib_check.txt` | A | `python3 eclib_check.py`, against the file without its two comment lines; needs passagemath-eclib, which `requirements.txt` does not list, so the job installs `passagemath-eclib==10.8.14` | four-points | 69 s |
| `g1_full/genus2/frobenius.txt` | A | `python3 frobenius.py`, against the file without its first line | quick | 1 s |
| `g1_full/genus2/g2.txt` | C | answers of the public Magma calculator to `magma_g2.py` (network); no checker | none |  |
| `g1_full/genus2/g2_grh.txt` | C | answers to `magma_g2_grh.py` (Magma, network); no checker | none |  |
| `g1_full/genus2/g2_grh_raw.txt` | C | verbatim Magma requests and responses of `magma_g2_grh.py`; no checker | none |  |
| `g1_full/genus2/g2_raw.txt` | C | verbatim Magma requests and responses of `magma_g2.py`; no checker | none |  |
| `g1_full/height_certify.txt` | A | `python3 height_certify.py` | four-points | 29 s |
| `g1_full/height_precision.txt` | A | `python3 height_precision.py` | quick | 1 s |
| `g1_full/local_all_census.txt` | B | `python3 local_all_census.py S 4` for S = 0, 1, 2, 3 (each writes `local_all_census_S.json` in the current directory and prints a line `DONE ...`; the table of the file was assembled from those four lines by hand) | none | not measured (304,191 pairs, PARI) |
| `g1_full/magma_e0l.txt` | C | bounds read by hand from `magma_e0l_raw.txt` (Magma); `dm4.py --upper` cites it; no checker | none |  |
| `g1_full/magma_e0l_raw.txt` | C | verbatim Magma transcript; no checker | none |  |
| `g1_full/magma_open.txt` | C | bounds read from `magma_open_raw.txt` (Magma); no checker | none |  |
| `g1_full/magma_open_raw.txt` | C | verbatim Magma transcript; no checker | none |  |
| `g1_full/magma_points_raw.txt` | C | verbatim Magma requests for points on `E0L`; the point used for (740,539) is checked on the curve by `dm4.py`; no checker of the file | none |  |
| `g1_full/magma_raw.txt` | C | verbatim transcript of `magma_check.py` (Magma, network), for 42 of the 88 curves; no program reads it (`check_evidence.py` reads the parsed answers in `g1_full/magma_check.txt`) | none |  |
| `g1_full/magma_check.txt` | C | answers of the public Magma calculator to `magma_check.py` (network), parsed; verbatim for 42 of the 88 curves in `magma_raw.txt`; read by `check_evidence.py` (job `build`). Not among the 78: a file of the same name in `second_descent` is in `ci.yml` | build (as input) |  |
| `g1_full/magma_sigma.json` | D | the curves sent by `magma_sigma.py` (Magma) | none |  |
| `g1_full/magma_sigma2.json` | D | the curves sent by `magma_sigma2.py`; read by `rank_indep.py` (job `quick`) | quick (as input) |  |
| `g1_full/magma_sigma3.json` | D | read by `rank_indep.py` (job `quick`) | quick (as input) |  |
| `g1_full/magma_sigma_raw.txt` | C | verbatim Magma transcript written by `magma_sigma.py`; no checker | none |  |
| `g1_full/open_pairs_1000.txt` | D | the 157 pairs left by `local.py 1000` and `global.py` (no program prints the file in this form); read by `check_evidence.py` (job `build`) | build (as input) |  |
| `g1_full/rank_indep_control.txt` | A | `python3 rank_indep_control.py 30` (the default count is 40; the committed file has 30 curves, and the first 30 of a run with 40 are the same) | four-points | 41 s with 40 |
| `g1_full/rank_indep_control_census.txt` | A | `python3 rank_indep_control.py --census` | four-points | 41 s |
| `g1_full/rank_indep_hints.json` | D | hints read by `rank_indep.py` and `rank_indep_heights.py` (job `quick`); written only with `--write` | quick (as input) |  |
| `g1_full/requirements-freeze.txt` | D | informational `pip freeze`; no program reads it (`REPRODUCE.md` cites it) | none |  |
| `g1_full/sigma_generic_pari.txt` | A | `python3 sigma_generic.py --pari \| grep -v "PARI stack"` (a guide only; the first 66 lines are those of `sigma_generic.txt`) | four-points | 107 s |
| `gauss_descent/magma_twocover_bounded_raw.txt` | C | verbatim Magma transcript; read by `twocover_check.py --bounded` | quick (checker) |  |
| `gauss_descent/magma_twocover_raw.txt` | C | verbatim Magma transcript; read by `twocover_check.py` | quick, descents (checker) |  |
| `gauss_descent/real_points_681.txt` | A | `python3 real_points.py 200 $(cat pairs_notrivial_1000.txt)`, in the background while the job runs the rest (the job already ran the same program on the 157 ratios) | descents | 323 s here under load |
| `gauss_descent/scan_1000_5000.txt` | B | `python3 scan.py M0 M1 ../g1_full/modp_classes.txt` for (M0, M1) = (1000, 2000), (2000, 2600), (2600, 4000), (4000, 5000), with `sed 's/  \[[0-9]* s\]$//'` on both sides (the lines end with timings); the job `descents` reruns `scan.py 1000 1100` | none | 139 + 164 + 743 + 919 s recorded (about 33 CPU-minutes) |
| `gauss_descent/small_all_60.txt` | A | `python3 small_all.py 60` | descents | 159 s |
| `gauss_descent/subsets_34.txt` | A | `python3 subsets.py $(cat pairs34.txt)`, in the background while the job runs the rest | descents | 669 s (one core, under load) |
| `hill/ap_exact_2000.txt` | B | `gcc -O2 -Wall -Wextra -Werror -fopenmp -o ap_exact ap_exact.c; ./ap_exact 2000` | none | about 40 minutes on two cores (provenance file) |
| `hill/ap_exact_2000_provenance.txt` | C | a note written by hand on the run of `ap_exact_2000.txt` (compiler, flags, hash, time); no checker | none |  |
| `hill/ap_relaxed_1000.txt` | B | `python3 ap_relaxed.py 1000 0 0.29; python3 ap_relaxed.py 1000 0.29 1`, against the file without its first line (written by hand); the job `quick` runs `ap_relaxed.py 250` | none | the first part alone ran for more than 6 CPU-minutes here and was stopped; not finished |
| `perfect_triangle/pt_scan_300_summary.txt` | B | `python3 pt.py scan 1 300 0.867`, of which the file keeps the last line and the SHA-256 (the 23,755 lines are not committed) | none | about 16 minutes (the file) |
| `perfect_triangle/pt_tors.txt` | A | `python3 pt_tors.py 2>/dev/null \| grep -v "PARI stack"` | quick | 0.3 s |
| `search/seven_brute_1300.txt` | A | `gcc -O2 -Wall -Wextra -Werror -o /tmp/seven_brute seven_brute.c && /tmp/seven_brute 1300 \| LC_ALL=C sort -u`, against the file without its two comment lines; the job `build` runs it to 430 | descents | about 3 minutes (the file); 697 s here under load |
| `second_descent/exact_last_pair_hints.json` | D | hints read by `exact_last_pair.py` (job `quick`); written only with `--write` | quick (as input) |  |
| `second_descent/exact_last_pair_route.txt` | A | `python3 exact_last_pair_route.py 187,84 55826 model=...`, the same for `440,279 231518` and `420,341 120238`, with the minimal models (PARI's `ellminimalmodel`; for (440,279) the model of `saturation_440_279.txt`), because `weierstrass()` is not integral there; the program prints each line twice (as it goes, then all again), so CI removes the repeat with `awk '!seen[$0]++'`; it exits with 1 for the last two on purpose | last-pair | 66 s for the three |
| `second_descent/exact_last_pair_route_hints.json` | D | hints read by `exact_last_pair_route.py`; written only with `--write` | last-pair (as input) |  |
| `second_descent/indep_rank_440_279.txt` | A | `python3 indep_rank.py --ainvs 0,-491040,0,-13400146081,0 440,279 \| grep -v "PARI stack"` | quick | 0.6 s |
| `second_descent/kclose_open4.txt` | C | a summary written from a run of `python3 kclose.py 440,279 719,161 627,364 991,263 4,3`; the committed program prints JSON lines instead. A rerun (48 s) gives the same facts: 210 quartics and no closure for the first four, closures by the same six quartics for (4,3). No checker | none | 48 s (the run) |
| `second_descent/kdist_627_364.txt` | A | `python3 kdist.py 627,364` | descents | 22 s |
| `second_descent/lcheck.txt` | B | `python3 lcheck.py 1e14 second_123.jsonl` (the earlier L-value check with PARI's `lfun`, superseded by `lproof.py` and `lball.py`, which the job `descents` reruns; the limit 1e14 is inferred from the largest conductor listed) | none | not measured |
| `second_descent/lproof_440_279.txt` | A | `python3 lproof.py curve 0,-491040,0,-13400146081,0 '(440,279), curve y^2 = x(x - 719^2)(x + 161^2), the twist by -1 of the Frey curve:' \| grep -v "PARI stack"` | quick | 3 s |
| `second_descent/magma_last_raw.txt` | C | verbatim Magma transcript, quoted by hand in the text; no checker | none |  |
| `second_descent/magma_last_pair_raw.txt` | C | verbatim Magma transcript for LAST_PAIR.md, quoted by hand; no checker. Not among the 78: its name occurs in `ci.yml`, but only in a comment | none |  |
| `second_descent/magma_second_ranks_raw.txt` | C | verbatim Magma transcript of `magma_second_ranks.py`; no program reads it (`indep_rank.py` reads the requests, `magma_second_ranks.json`) | none |  |
| `second_descent/magma_second_raw.txt` | C | verbatim Magma transcript; read by `magma_check.py` | quick, descents (checker) |  |
| `second_descent/rank_effort_wide.txt` | B | `python3 rank_effort.py two_map_scope_wide.txt` (PARI `ellrank` with effort 3 and 6, up to 150 s per call; the text notes that one line of the file was not printed by the committed program and was deleted) | none | up to about an hour (27 calls of up to 150 s); not measured |
| `second_descent/rank_pairs_wide.txt` | B | `python3 rank_pairs.py two_map_scope_wide.txt` (effort 6 on 80 curves; "slow" by its docstring) | none | not measured |
| `second_descent/two_map_scope.txt` | A | `python3 two_map_scope.py pairs123.txt \| grep -v "PARI stack"` | last-pair | 37 s |
| `second_descent/two_maps_independent.txt` | A | `python3 two_maps_independent.py`, compared after sorting the dictionary of each line: the program iterates over a set of strings, so the order of the entries depends on Python's hash seed (the counts do not) | descents | 17 s |
| `second_descent/wide_2000_2500.jsonl` | B | `python3 wide.py 2000 2500 ../g1_full/modp_classes.txt` (the job `descents` reruns `wide.py 1000 1020`) | none | about 44 s per ratio here (the 5 ratios of the job `descents` took 218 s); with the partners some 2 hours here |
| `second_descent/wide_2000_2500_lvalue.jsonl` | B | `python3 lvalue_close.py LIMIT` on the open ratios of `wide_2000_2500.jsonl` (LIMIT is not recorded; the job `descents` uses `1e13` for `lvalue_open.jsonl`) | none | not measured |
| `second_descent/wide_2000_2500_lvalue_partners.jsonl` | B | the same on their partners | none | not measured |
| `second_descent/wide_2000_2500_summary.txt` | A | `python3 wide.py --summary wide_2000_2500.jsonl` | quick | instant |
| `second_descent/wide_2000_2500_tally.txt` | C | written by a program that is not committed; read by `wide_open.py` (job `quick`, the lines "not closed"). A reconstruction (not committed) gives all its lines from `wide_2000_2500.jsonl` and the two L-value files | quick (as input) |  |
| `second_descent/wide_2500_3000.jsonl` | B | `python3 wide.py 2500 3000 ../g1_full/modp_classes.txt` (the job `descents` reruns `wide.py 1000 1020`) | none | about 44 s per ratio here (the 5 ratios of the job `descents` took 218 s); with the partners some 2 hours here |
| `second_descent/wide_2500_3000_lvalue.jsonl` | B | `python3 lvalue_close.py LIMIT` on the open ratios of `wide_2500_3000.jsonl` (LIMIT is not recorded; the job `descents` uses `1e13` for `lvalue_open.jsonl`) | none | not measured |
| `second_descent/wide_2500_3000_lvalue_partners.jsonl` | B | the same on their partners | none | not measured |
| `second_descent/wide_2500_3000_summary.txt` | A | `python3 wide.py --summary wide_2500_3000.jsonl` | quick | instant |
| `second_descent/wide_2500_3000_tally.txt` | C | written by a program that is not committed; read by `wide_open.py` (job `quick`, the lines "not closed"). A reconstruction (not committed) gives all its lines from `wide_2500_3000.jsonl` and the two L-value files | quick (as input) |  |
| `second_descent/wide_lvalue.jsonl` | B | as `wide_2000_2500_lvalue.jsonl`, for `wide_1000_2000.jsonl` | none | not measured |
| `second_descent/wide_lvalue_partners.jsonl` | B | the same on the partners | none | not measured |
| `second_descent/wide_tally.txt` | C | as `wide_2000_2500_tally.txt`, for `wide_1000_2000.jsonl` | quick (as input) |  |

**Added on 26 November 2026 (UTC), after the reviews of `391e693`** (written by an AI model; not read by a person). The
outputs of `SELMER_SQUARE.md` and `SQUARE_SECTION.md` committed on 25 November 2026, which this list did not have (all
under `scripts/g1_full/`; the times are from a 2-core container under load). The `--negative` outputs of both, and
`selmer_square_rule_5000.txt`, were already in `quick`.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `selmer_square_5000.tsv` | A for its first 108 rows, B for the rest | `python3 selmer_square.py --max 5000 --write` writes it (with `--jobs 2` on two cores); `python3 selmer_square.py --max 300 --dump-tsv` prints the 108 rows of `m ≤ 300`, compared with the first 109 lines of the file (the rows are in the order of `m`) | quick (`m ≤ 300`) | 10 s (`m ≤ 300`); 26 minutes in full |
| `selmer_square_5000.json` | A for its first 108 records, B for the rest | as above; `--dump-json` prints the records of `m ≤ 300`, compared as data with the first 108 records | quick (`m ≤ 300`) | 10 s (`m ≤ 300`) |
| `selmer_square_5000.txt` | B | the summary of the full run above (5 lines); the counts of `m ≤ 5000` are not rerun | none | 26 minutes |
| `selmer_square_rule_5000.tsv` | A | `python3 selmer_square_rule.py --max 5000 --tsv-to PATH` (the same run as the `.txt`, which the job already compared) | quick | 85 s with the `.txt` |
| `selmer_square_rank2.txt` | A | `python3 selmer_square_rank2.py` (reads the hints and checks every point exactly; no PARI); `--negative` checked by its last line | quick | 1 s |
| `selmer_square_rank2_hints.json` | D | points found by PARI's `ellrank` (`selmer_square_rank2.py --find --write`, a finder only); read by `selmer_square_rank2.py` | quick (as input) |  |
| `selmer_square_pari.txt` | B | `python3 selmer_square_pari.py --write` (PARI's `ellrank` on 120 random curves, a guide only; its counts depend on PARI's internal choices, so it is not compared in CI) | none | not measured |
| `square_section.txt` | A up to the line `Part 2: ...`; B for the two control lines | `python3 square_section.py --mmax 300 --bound 60 --controls --write` writes it; the job runs it without `--controls` (control C2 counts the points PARI's `ellrank` returns) and compares the file up to the line `Part 2: ...` | square-section | about 5 minutes |
| `square_section.tsv` | A | the same run, `--tsv-to PATH` | square-section | (same run) |
| `square_section_hints.json` | D | points of class 2 found by PARI's `ellrank` (`square_section.py --find-hints --write`, a finder only); read and checked exactly by `square_section.py` | square-section (as input) |  |
| `review_t8_class2.txt` | A | `python3 review_t8_rank1.py --class2 300` | quick | 13 s |
| `review_t8_negative.txt` | A | `python3 review_t8_rank1.py --negative` | quick | 30 s |
| `review_t8_rank1.txt` | B | three runs of `review_t8_rank1.py --curves ... --brute --crosscheck` (the commands are its comment lines) and a note of a PARI run; the lines end with timings; one curve alone took 1365 s | none | about 35 minutes |
| `review_t8_alphaK.txt` | B | `review_t8_rank1.py --curves` on nine curves (its first line); the lines end with timings | none | about 5 minutes (the timings in the file add up to 299 s) |

**Counts.** Of the 80 files of this first table, 26 are of class A: 23 regenerated by the lines added here, 2 already regenerated before (the records of `dm4.py`), and 1 not put under CI because the committed file is stale (`dm_sigma_24.jsonl`); 21 are of class B, 24 of class C, 9 of class D.

**How the lines were checked.** Every line added to `ci.yml` was run here from the directory the job is in at that
point (each job's added lines together with all of its top-level `cd` lines, taken from the YAML), and ended with
status 0; then `git diff --exit-code` found no changed file. A forged byte in `pt_tors.txt` made its line fail and then
made `git diff --exit-code` fail; a changed count in `two_maps_independent.txt` and a changed bound in
`exact_last_pair_route.txt` were refused by their comparisons. The jobs were not run as a whole: for the lines that
were already there, the claim that none of them writes a committed file rests on reading the programs (they print to
standard output; the files they write need `--write`, or are named on the command line and are under `/tmp`).

**Not done.** The class B runs were not repeated, except `dm_sigma_306.jsonl` (described in its row), one ratio of
`tuple_bruteforce_15000_sample.txt`, and part of `ap_relaxed_1000.txt` (stopped). The class C summaries were not
checked against their transcripts, except the three wide tallies (by a reconstruction that is not committed).

**Added on 26 November 2026 (UTC), run 4** (written by an AI model; not read by a person). Outputs committed with
run 4 (and run 3's Cassels–Tate and Fisher files, committed with it). Times from a 2-core container.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `g1_full/rank_fisher_theta4.txt`, `_k4.txt`, `_k6.txt`, `_recheck.txt`, `_control.txt`, `_negative.txt` | A | `python3 rank_fisher_theta4[_k4,_k6,_recheck,_control].py`, `python3 rank_fisher_theta4.py --negative` | descents | about 70 s together |
| `g1_full/rank_fisher.txt`, `rank_fisher5.txt`, `rank_fisher5_local.txt`, `rank_second.txt` and their `_negative.txt` | A | `python3 <script>.py` and `--negative` | descents | about 2.5 minutes together |
| `g1_full/e1_rank0_check.txt`, `torsion_e1_check.txt` | A | `python3 <script>.py` | quick | 1 s each |
| `second_descent/kctp.txt`, `kctp_controls.txt`, `kctp_negative.txt`, `kctp_search.txt` (run 3) | B | `python3 kctp.py` (and `--controls`, `--negative`); Sage and PARI | none | not measured here |
| `second_descent/kctp_recheck.txt`, `_controls.txt`, `_negative.txt`; `kctp_isog.txt`; `kctp_isodescent.txt`, `_negative.txt`; `kctp_points.txt` | B | `python3 kctp_recheck.py` (`--controls`, `--negative`), `kctp_isog.py`, `kctp_isodescent.py` (`--negative`), `kctp_points.py`; Sage and PARI | none | one of them about 12 CPU-minutes |
| `second_descent/lball_exact53.txt` | A for lines 1–51, B for lines 52–53 | `python3 lball_exact53.py --maxN 3e10 --nopari` (lines 1–51); lines 52–53, (41,1) and (751,289), by `--apchunk` in 2–3 processes and `--bigmerge` (the commands are in the script's docstring) | quick (lines 1–3), descents (1–51) | about 25 minutes for 1–51 on one core; about 20 minutes each for 52, 53 on 2–3 cores |
| `second_descent/lball_exact53_negative.txt`, `_controls.txt` | A | `python3 lball_exact53.py --negative`, `--controls` | quick | about 25 s together |
| `second_descent/lball_exact53_aptest.txt` | A | `python3 lball_exact53.py --aptest` | descents | about 4 minutes |
| `second_descent/lball_exact53.jsonl`, `_timing.txt` | B | `python3 lball_exact53.py --merge <the run outputs> --write`; timings | none | |
| `experiments/` (every `.json`, `.jsonl`, `.txt`, `.log` under `census2000/`, `census-wide/`, `open-ratio/`, except the files of the run-5 table below) | B | the drivers `census-wide/run7k.sh`, `run9k.sh`, `pipe9k.py`, the scripts named in each write-up; paths as in `experiments/README.md`; PARI 2.19.1 | none | hours per range |
| `g1_full/census_lvalue_exact.txt`, `_negative.txt` | A for lines 1–11 and the refusals; B for lines 12–19 | `python3 census_lvalue_exact.py --pairs '…'` (lines 1–11), `--negative`, `--merge census_lvalue_exact.jsonl` (the isogeny lines); lines 12–19 by `--pairs` one at a time, (700,529) by `census_lvalue_big.py` in three chunks (commands in its docstring) | quick (lines 1–2, refusals, merge), descents (lines 1–11) | about 13 minutes for 1–11; 3 to 6 minutes each for 12–18; about 23 minutes for (700,529) on three cores |
| `g1_full/census_lvalue_identify.txt`, `.json`; `census_lvalue_exact.jsonl`, `_timing.txt`; `census_lvalue_big_700_529.jsonl` | B | `python3 census_lvalue_identify.py --write` (PARI; the `.json` holds timings); the records of the runs above | none | about 9 minutes for the identification |

**Added on 26 November 2026 (UTC), run 5, release 0.6.0** (written by an AI model; not read by a person). Paths under
`scripts/` unless they start with `experiments/` or `reviews/`; experiment commands run from the repository root.
Times from a 2-core container.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `g1_full/census_lvalue_exact_torsion.txt`, `_torsion_negative.txt` | A | `python3 census_lvalue_exact.py --torsion`, `--torsion-negative` | quick | a few seconds |
| `g1_full/rank_fisher_theta4_order.txt`, `_negative.txt` | A | `python3 rank_fisher_theta4_order.py` (and `--negative`) | quick | under a second each |
| `second_descent/kctp_isog_exact.txt`, `_negative.txt` | A | `python3 kctp_isog_exact.py` (and `--negative`); Sage | quick | about 8 s |
| `second_descent/lball_exact_negative.txt`, `lball_exact53_negative.txt` (changed: the refusals now go through `lball_exact.evaluate`) | A | `python3 lball_exact.py --all` (with `lball_exact.txt`), `python3 lball_exact53.py --negative` | quick | about 60 s and 10 s |
| `experiments/census-wide/g4k/g4k_exact.txt`, `_negative.txt`; `g4k_rank_exact.txt`, `_negative.txt`; `dm_g4k.jsonl`, `dm_g4k_negative.txt` | A | `python3 experiments/census-wide/g4k/<script>.py` (and `--negative`), filtered of PARI's stack notice and the `# matches` line | descents | about 2.5 minutes together |
| `experiments/census-wide/rank1/f2_general_3.log`, `_4.log`, `f2_general_negative.txt`, `f2_d1_local2.txt`, `_negative.txt`, `f2_pairing_0.log` to `_2.log` | A | `python3 experiments/census-wide/rank1/f2_general.py 3` (resp. `4`), `f2_general_neg.py`, `f2_d1_local2.py` (and `--negative`), `f2_pairing.py k` | descents | about 2 minutes together |
| `experiments/census-wide/rank1/f2_curves_hints.json` | D | written by `f2_curves.py --find` (PARI `ellrank` hints, checked on the curve by the scripts that read them) | none | |
| `experiments/open-ratio/ctp/validation/val_Q.err` | B | `gp -q val_Q.gp` from `ctp/validation` (random local points; the values at each place vary, the totals must not) | none | about 10 minutes |
| `experiments/open-ratio/ctp/validation/val_Q_run1.log`, `_run2.log`, `_run1.err`, `_run2.err` | C | logs of two runs made before the fix at the real place; not regenerable with the present code | none | |
| `experiments/open-ratio/four/validation/val4.log` | B | `sh experiments/open-ratio/four/validation/val4.sh` (needs `gp`) | none | not measured |
| `reviews/*.md` | C | review reports written by AI agents; no checker | none | |

**Counts, all tables.** The four tables list 117 rows (a row may name several files; the five rows that are A for part of a file and B for the rest count as A): 47 of class A, 32 of class B, 26 of class C
and 12 of class D (before release 0.6.0: 106, that is 41, 30, 24 and 11).

**Added on 27 November 2026 (UTC), run 6, after release 0.6.0** (written by an AI model; not read by a person). Fable run 5 part 2, `Θ₄` on three more curves, and Fable's roadmap G; each reviewed by a separate AI agent (`reviews/review_x4.md`, `review_y5.md`, `review_x6.md`). Paths under `scripts/` unless they start with `experiments/` or `reviews/`.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/census-wide/table/census_table.txt`, `CENSUS_TABLE_1000_11000.tsv` | A | `python3 experiments/census-wide/table/census_table.py` (asserts both; `--write` rewrites them) | descents | under 1 s |
| `experiments/census-wide/table/census_table_negative.txt` | A | `... census_table.py --negative` | descents | 2 s |
| `experiments/census-wide/table/class_step/log.txt`, `linalg_*.txt`, `*.diff` | B | `bash experiments/census-wide/table/class_step.sh REPO OUT` (the session's run used a PARI stand-in for sympy; the script now uses sympy) | none | about 80 min |
| `experiments/census-wide/table/pairs_2000_3000.json` | B | `python3 experiments/census2000/gen_pairs.py 2000 3000 OUT` (paths as in `experiments/README.md`); regenerated by `referee_x4/congr.py` (compared, not written) | descents (via congr.py) | 47 s |
| `experiments/census-wide/{s11_*,g11k*,dm11k*,pipe11k*,open11k_map,after_*_11k,degen_9000_11000,pairs_9000_11000}.*`, `route/*10512*`, `route/scope_11k.jsonl` | B | `run11k.sh`, `pipe11k.py rank0`, `pipe11k.py dm`, `route/route_pari.py`, `route/rank_hard.py` (paths as in `experiments/README.md`); a sample is rerun by `referee_x4/samples_11k.sh` | none | hours |
| `experiments/census-wide/lvalue/selftest.txt` | A | `python3 experiments/census-wide/lvalue/stream_selftest.py` | descents | 50 s |
| `experiments/census-wide/lvalue/test_lball/negative_small.txt` | A | `MSS_STREAM_TEST=1 python3 experiments/census-wide/lvalue/lvalue_stream.py --negative-small` | descents | 50 s |
| `experiments/census-wide/lvalue/r6557/record.json`, `negative.txt` | A | `MSS_PAIR=6557,324 MSS_CURVE='w*f0*f8' python3 experiments/census-wide/lvalue/lvalue_stream.py --merge` (resp. `--negative`) `experiments/census-wide/lvalue/r6557` (from the committed sums) | descents | under 1 s |
| `experiments/census-wide/lvalue/r6557/series_A.json`, `_B`, `_C`, `primes.json`, `ap_4_*.json`, `apcheck.txt`, `times.txt`, `merge.out` | B | `bash experiments/census-wide/lvalue/r6557/run.sh` (writes 465 MB of arrays beside them; one run on the session's machine) | none | about 2 h on 4 cores |
| `experiments/census-wide/lvalue/r700_529/*` | B | `lvalue_big.py --apchunk 3 J` (J = 0, 1, 2), `--bigmerge 3`, `--bigcheck` (the session's run) | none | about 1.5 core-hours |
| `experiments/referee_x4/recount.txt`, `recount_negative.txt`, `spot.txt`, `congr.txt`, `tors6557.txt`, `compare_samples.txt` | A | `python3 experiments/referee_x4/<script>.py` (recount also `--negative`) | descents | about 25 s together |
| `experiments/referee_x4/apsample.txt`, `cond10512.txt` | B | `python3 experiments/referee_x4/apsample.py`, `cond10512.py` (cond10512: PARI's randomised lower rank bounds) | none | 100 s, 2 s |
| `experiments/referee_x4/samples_11k/*` | B | `bash experiments/referee_x4/samples_11k.sh OUT` | none | about 25 min |
| `g1_full/rank_fisher_theta4_gen_72_65.txt`, `_920_129.txt`, `_760_39.txt`, `_631_71_Eprime.txt` and their `_negative.txt` | A | `python3 rank_fisher_theta4_gen.py <m>,<n>` (`--side=E'` for 631,71; and `--negative`) | descents | 10 to 20 s each |
| `g1_full/rank_fisher_theta4_gen_control.txt`, `_recheck.txt`, `_order.txt`, `_order_negative.txt`, `_weil.txt` | A | `python3 rank_fisher_theta4_gen_<name>.py` (order also `--negative`) | descents | about 2.5 minutes together |
| `g1_full/rank_fisher_theta4_gen_hints.json` | D | written by `rank_fisher_theta4_find.py` and `conic_lattice_find.py` (finders: conic points, each re-checked exactly by the scripts that read them) | none | hours |
| `experiments/roadmap-g/g1/test_exact_local.txt` | A | `python3 experiments/roadmap-g/g1/test_exact_local.py` | descents | 3 s |
| `experiments/roadmap-g/g1/g1_k13.txt`, `g1_k20.txt` | A | `python3 experiments/roadmap-g/g1/g1_stress.py 13 20000 200` (and `20`) | descents | 55 s together |
| `experiments/roadmap-g/g1/g1_k14.txt` ... `g1_k19.txt`, `g1_k21.txt` ... `g1_k29.txt` | B | `bash experiments/roadmap-g/g1/run_g1.sh <k>` (k = 29 rerun by review x6: identical) | none | 15 s to 17 min each |
| `experiments/roadmap-g/g1/g1_negative.txt`, `g1_summary.txt` | A | `g1_stress.py --negative`, `g1_summary.py` | descents | 1 s |
| `experiments/roadmap-g/g1/err_k*.txt`, `times.txt` | C | logs of the session's runs | none | |
| `experiments/roadmap-g/g2/g2_summary.txt`, `g2_negative.txt`, `g2_features_997.txt`, `g2_features_15000.txt`, `g2_badalone_witness_g2_997_all.txt` | A | `g2_check.py` (and `--negative`), `g2_features.py g2_<L>_all.txt`, `g2_badalone_witness.py g2_997_all.txt` | descents | 35 s together |
| `experiments/roadmap-g/g2/g2_997_all.txt`, `g2_15000_all.txt`, `g2_15000_need_good.txt`, `g2_g1_kept_0.txt`, `g1_kept.txt`, `g2_badalone_witness_g2_15000_all.txt` | B | `bash run_g2.sh i N` (the 8,739: ~57 min per worker on two), `bash run_g1kept.sh` (8 GB per process), `g2_badalone_witness.py g2_15000_all.txt` | none | 3 min to 1 h |
| `experiments/roadmap-g/g3/g3_table.txt`, `CENSUS_TABLE_G3.tsv`, `g3_table_negative.txt` | A | `python3 experiments/roadmap-g/g3/g3_table.py` (and `--negative`) | descents | under 1 s |
| `experiments/roadmap-g/g3/` records (`sd_*`, `r0_*`, `dm_*`, `stage_*.json`, `fam_11000_30000.json`, `route/*`, logs) | B | `run_g3.sh`, `run_g3_stages.sh`, `route/run_route.sh` (census-wide paths as in `experiments/README.md`); PARI 2.19.1; samples rerun under 2.17.4 by review x6: identical | none | ~3 h per block |
| `experiments/roadmap-g/g4/g4_summary.txt`, `g4_negative.txt`, `square_20000.json` | A | `g4_summary.py`, `g4_search.py --negative`, `gen_square.py 20000` | descents | 14 s together |
| `experiments/roadmap-g/g4/g4_{0,1,2}_3.json`, `pass2_{0,1}_2.jsonl` | B | `bash run_g4.sh i 3`, `bash run_g4_pass2.sh i 2`; PARI 2.19.1, **not reproduced bit for bit under 2.17.4** (PARI's points) | none | ~4.6 h per worker |
| `experiments/referee_x6/local_compare.txt`, `weil_check.txt`, `local_mutation.txt`, `g3_family.txt`, `g3_sample.txt`, `samples/compare.txt` | A | `python3 experiments/referee_x6/<script>.py` | descents | about 1 minute together |
| `experiments/referee_x6/kept63_repo_only.txt`, `control_1109503.txt`, `badalone_witness_all.txt`, `killsets_witness.txt`, `g4_enum.txt`, `samples/*` (reruns) | B | `python3 experiments/referee_x6/<script>.py`; `bash samples/samples.sh` (outputs with timings, or PARI-dependent) | none | 1 to 30 min |

**Added on 27 November 2026 (UTC), run 7, after release 0.6.0** (written by an AI model; not read by a person). Fable's roadmap H, reviewed by three separate AI agents (`reviews/review_z7.md`, `review_z8.md`, `review_z9.md`), their own checks, and `rank0_ct.py`. Under PARI 2.17.4 (CI's version) every class-A output here matches; the session's outputs were made with PARI 2.19.1.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/roadmap-h/h1/h1_pairs_negative.txt`, `h1_scan_negative.txt`, `h1_rank0_exact_negative.txt`, `h1_iso.txt`, `h1_iso_negative.txt` | A | `python3 <script> [--negative]` in `h1/` (each prints `# matches`) | descents | about 2.5 minutes together |
| `experiments/roadmap-h/h1/h1_pairs.txt`, `h1_scan_k*.txt`, `h1_partners.txt`, `h1_allphantoms.txt`, `h1_rank0.txt`, `h1_rank0_exact.txt`, `h1_holdouts.txt`, `h1_phantom.txt` | B | `run_h1_*.sh` (the session's runs, PARI 2.19.1; single ratios rerun under 2.17.4 by review z8: identical) | none | 200 s to 50 min each |
| `experiments/roadmap-h/h1/*_hints.json` | D | written by the finders of `h1_*.py` (PARI points, each checked on use) |  |  |
| `experiments/roadmap-h/h2/h2_summary.txt`, `h2_control.txt`, `h2_control_negative.txt` | A | `python3 h2_summary.py`, `h2_control.py [--negative]` | descents | 3 s |
| `experiments/roadmap-h/h2/h2_ex_*.txt`, `h2_hunt_*.txt`, `h2_design_*.txt` | B | `run_h2_exhaust.sh`, `run_h2_hunt*.sh`, `run_h2_design.sh` (samples rerun by review z9: identical) | none | about 0.6 core-hours per block of 1000; hunts 100 to 5,000 s per range |
| `experiments/roadmap-h/h3/h3_tables.txt`, `h3_tables.json`, `h3_negative.txt`, `h3_check.txt`, `h3_weil_negative.txt`, `h3_sizes.txt` | A | `python3 h3_tables.py [--negative \| --check 2000]`, `h3_weil.py --negative`, `h3_sizes.py` | descents | about 25 s together |
| `experiments/roadmap-h/h3/h3_weil.json`, `h3_weil.txt` | B | `python3 h3_weil.py --write` (method A on every residue) | none | 320 s |
| `experiments/roadmap-h/h4/h4_negative.txt` | A | `python3 h4_split.py --negative` | descents | 5 s |
| `experiments/roadmap-h/h4/h4_split.txt` | B | `python3 h4_split.py` under `ulimit -v 8000000` (rerun by review z9: identical) | none | 411 s |
| `experiments/roadmap-h/h6/h6_split_627_364.json`, `h6_ranks_negative.txt`, `h6_richelot_negative.txt`, `h6_richelot_controls.txt` | A | `python3 h6_split.py 627 364`, `h6_ranks.py --negative`, `h6_richelot.py --negative`, `--controls` | descents | about 20 s together |
| `experiments/roadmap-h/h6/h6_split_991_263.json`, `h6_ranks_627_364.txt`, `h6_ranks_991_263.txt`, `h6_richelot_627_364.txt`, `h6_richelot_991_263.txt` | B | `bash run_h6.sh m n`, `bash run_h6_rich.sh m n` (PARI's `ellrank` as a finder) | none | 3 to 5 min each |
| `experiments/roadmap-h/h7/h7_g4k_rank1.txt`, `h7_g4k_rank1_negative.txt`, `h7_e04_rank.txt`, `h7_e04_rank_negative.txt`, `h7_b13000_rank1.txt` | A | `python3 h7_g4k_rank1.py [--negative]`, `h7_e04_rank.py [--negative]`, `h7_g4k_rank1.py 13348,3795 13899,1180` (compared with `diff`) | descents | about 2 minutes together |
| `experiments/roadmap-h/h7/h7_g4k.jsonl`, `h7_g4k_exact.txt`, `h7_g4k_rank_exact.txt`, `h7_b13000_g4k.jsonl`, `h7_b13000_g4k_exact.txt` | B | `run_h7_g4k.sh`, `run_h7_g4k_exact.sh`, `run_h7_b13000.sh` (F4's scripts, print-only; rerun by review z7 under PARI 2.17.4: identical) | none | 2 to 20 s each |
| `experiments/roadmap-g/g3/` records of the block `13000 < m ≤ 14000` (`sd_13000_*`, `r0_13000_*`, `dm_13000_*`, `stage_13000.json`, `done_13000`) | B | `run_g3.sh 13000`, `run_g3_stages.sh` (PARI 2.19.1; samples rerun under 2.17.4 by review z9) | none | about 2.3 hours |
| `scripts/second_descent/rank0_ct.txt`, `rank0_ct_negative.txt` | A | `python3 scripts/second_descent/rank0_ct.py [--negative]` | descents | 15 s |
| `experiments/referee_z7/my2desc.txt`, `ct_mine.txt`, `velu_check.txt`, `partner_cells.txt`, `run_ct_g4k.txt`, `ct_rank0.txt`, `classes.txt` | A | `python3 -I <script>.py` in `referee_z7/` | descents | about 1 to 3 minutes together |
| `experiments/referee_z7/run_ct_e04.txt`, `forge_e04.txt` | B | `python3 -I run_ct_e04.py`, `forge_e04.py` | none | 4 to 5 min each |
| `experiments/referee_z7/z7_points.json` | D | written by the `--find` modes of `run_ct_g4k.py`, `forge_e04.py` (PARI's points, checked on every run) |  |  |
| `experiments/referee_z8/` outputs of `my_local`, `brute_p2`, `methA_above`, `p3mod4`, `p3_methA`, `h3_counts`, `badprimes_left`, `octic_cut`, `octic_cut_all`, `witness2`, `witness5`, `witness_odd`, `witness_supp` | A | `python3 -I <script>.py` in `referee_z8/` | descents | about 30 s together |
| `experiments/referee_z8/scan_losses.txt`, `full_descent.txt`, `phantom_mid.txt`, `rank0_check.txt` | B | `python3 -I <script>.py` (rank0_check: PARI's `ellrank`, a cross-check) | none | 4 to 12 min each |
| `experiments/referee_z9/recount.txt`, `degcount.txt`, `h6_ident.txt`, `c5.txt`, `g3_family_z9.txt`, `sample_h2.txt` | A | `python3 -I <script>.py` in `referee_z9/` | descents | about 1 minute together |
| `experiments/referee_z9/sample_h2b.txt`, `h4_one.txt`, `g3_samples_compare.txt` | B | `python3 -I sample_h2b.py`, `h4_one.py` (under `ulimit -v 6500000`), `bash g3_samples.sh` then `g3_samples_compare.py` | none | 2 to 6 min each |

**Added on 27 November 2026 (UTC), run 8, after release 0.6.0** (written by an AI model; not read by a person). `Θ₄` on `E⁺` of (945,248), reviewed by a separate AI agent (`reviews/review_z10.md`). The hints file `rank_fisher_theta4_gen_hints.json` (class D, row above) gains the points for this curve.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `scripts/g1_full/rank_fisher_theta4_gen_945_248_Eprime.txt`, `rank_fisher_theta4_gen_945_248_Eprime_negative.txt` | A | `python3 rank_fisher_theta4_gen.py 945,248 --side=E' [--negative]` | descents | about 45 s each |
| `scripts/g1_full/rank_fisher_theta4_norm.txt` | A | `python3 rank_fisher_theta4_norm.py` (re-checks the committed hints exactly; `--find` reproduces them with PARI under GRH, grepped in CI) | descents | 2 s; `--find` 22 s |
| `scripts/g1_full/rank_fisher_theta4_norm_obstruction.txt` | B | `python3 rank_fisher_theta4_norm.py --obstruction` (the dual obstruction of the level-3 lifts, from sampled local points) | none | 127 s |

**Added on 27 November 2026 (UTC), run 9, after release 0.6.0** (written by an AI model; not read by a person). The Cassels–Tate pairing on the pair curves against the good-prime removals, reviewed by a separate AI agent (`reviews/review_z11.md`).

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/conductor-t10/t10_negative.txt`, `t10_h1control.txt`, `t10_summary.txt` | A | `python3 t10_pairct.py --negative`, `--h1control`, `--summarize t10_997_a.txt,t10_997_b.txt,t10_15000_s100_a.txt,t10_15000_s100_b.txt` | descents | about 25 s together |
| `experiments/conductor-t10/t10_997_a.txt`, `t10_997_b.txt`, `t10_15000_s100_a.txt`, `t10_15000_s100_b.txt`, `t10_deep.txt` | B | `python3 t10_pairct.py --list ... --out ...` as in `NOTES.md` (`t10_997_a.txt` cut from the log of a run stopped by the out-of-memory killer; 11 of its ratios rerun identical by review z11) | none | about 2 h of CPU for the four lists; `--deep` 5 min |
| `experiments/conductor-t10/t10_hints_*.json` | D | written by the finder of `t10_pairct.py` (PARI's points, each checked on use) |  |  |
| `experiments/referee_z11/` outputs of `rank0`, `recount`, `wash_check`, `pmat`, `h1_mine`, `forge_t10`, `z11_compare` (and `--set mid`), `z11_pair`, `forge_mine` | A | `python3 -I <script>.py` in `referee_z11/` | descents | about 4.5 minutes together |
| `experiments/referee_z11/z11_compare_big.txt`, `z11_compare_batch30.txt`, `oom_check` output | B | `python3 -I z11_compare.py --set big` (`--set batch30`), `oom_check.py` | none | 4 to 6 min each |

**Added on 27 November 2026 (UTC), run 10, after release 0.6.0** (written by an AI model; not read by a person). The exchange symmetry at the open ratios, and a separate AI session's closed formula for the pairing on `E_08`, `E_LU`, reviewed by a separate AI agent (`reviews/review_z12.md`).

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/exchange/open_pairs.txt` | A | `python3 -I experiments/exchange/open_pairs.py` | quick | under a second |
| `experiments/research-pairing/check_local_08.txt`, `check_local_LU.txt` | A | `python3 ../research-pairing/check_local.py 08` (`LU`), run from `experiments/conductor-t10/` | descents | about 7 s together |
| `experiments/referee_z12/` outputs of `analyse`, `classcheck`, `zlocal`, `brone`, `claims`, `rerun_compare` | A | `python3 -I <script>.py` in `referee_z12/` (`rerun_compare.py` reruns the full test on 6 curves and compares with `full[01].jsonl`) | descents | about 45 s together |
| `experiments/referee_z12/full0.jsonl`, `full1.jsonl` (and `part0.jsonl`, `part1.jsonl`, the logs) | B | `python3 fulltest.py <out> 1,7 m,n,08 ...` with the job lists `jobs0.txt`, `jobs0b.txt`, `jobs1.txt` (restart with `fulltest_lowmem.py`); 6 of the 279 curves rerun in CI | none | about 90 min of CPU |
| `experiments/referee_z12/conv_part.txt` | B | `python3 -I convtest.py conv_part.txt 1,3 part0.jsonl part1.jsonl` | none | several minutes |

**Added on 28 November 2026 (UTC), run 11, after release 0.6.0** (written by an AI model; not read by a person). A separate research session's notes and a separate long-running session's roadmap I, with reviews z13–z17, and three build agents (t11, t12, t13). CI job `research` unless noted.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/research-pairing/note2/closed_formula.txt`, `isogeny_part.txt`, `shape.txt`, `radical.txt`, `two.txt`, `two2.txt` | A | the scripts of `note2/`, from `referee_z12/` (the first four) or `conductor-t10/` (the last two), with `PYTHONPATH` as in `note2/NOTES.md` | research | about 2 minutes together |
| `experiments/research-pairing/note2/h2_check.txt` | C | the session's `h2_check.py` does not run here (a missing module); `referee_z13/h2_rerun_z13.py` recomputes its table | research (the rerun) | 50 s |
| `experiments/referee_z13/` outputs of `gen_jobs` (`jobs.txt`), `claims_z13`, `analyse_z13`, `rerun_z13`, `h2_rerun_z13` | A | `python3 -I <script>.py` in `referee_z13/` | research | about 3 minutes |
| `experiments/referee_z13/indep_a.jsonl`, `indep_b.jsonl` (and logs) | B | `python3 z13_indep.py` with `jobs.txt` (`rerun_z13.py` reruns 25 curves) | none | about 30 min of CPU |
| `experiments/research-pairing/explore3/` (`rank0.txt`, logs), `explore4/` outputs, `explore5/` outputs (`redei_k.txt`, `ghost/`, `kcurve/`) | C | the session's scripts name its own folders and do not run as committed; the reviews recompute what they check (`referee_z14`, `z15`, `z16`) | none |  |
| `experiments/referee_z14/` outputs of `ratios`, `symbolic`, `section_z14`, `mix_analyse` | A | `python3 -I <script>.py` in `referee_z14/` | research | seconds |
| `experiments/referee_z14/` other outputs (`mixtest`, `theoremB_z14`, `rank0_z14`, `kappa_z14`, `conic_test`, `redei_trivial`, `claims_z14`) and the JSONL records | B | the scripts in `referee_z14/` (`claims_z14.py` reads the session's logs from the reviewer's scratch folder) | none | 1 to 20 minutes each |
| `experiments/referee_z15/` outputs of `z15_shapes`, `z15_shapes2`, `z15_shapes3`, `z15_partners`, `z15_tierA`, `z15_compare`, `z15_ghostsample`, `z15_rankbound`, `z15_residual_all` | A | `python3 -I <script>.py` in `referee_z15/` | research | about 70 s |
| `experiments/referee_z15/t10_*.jsonl`, `z15_findpoint*.txt`, `z15_localcoset.txt`, `z15_degenerate.txt`, `z15_models.txt`, `z15_rootno.txt` | B | `z15_t10run.py` (the repository's `t10_pairct`, 194 runs on 174 ratios, about 90 min of CPU), `z15_findpoint*.py` (PARI's `ellrank`, 5–20 min each), the others a few minutes each | none | |
| `experiments/referee_z16/` outputs of `z16_witness`, `z16_laws`, `z16_summary`, `z16_ghost` | A | `python3 -I <script>.py` in `referee_z16/` | research | about 75 s |
| `experiments/referee_z16/out937.jsonl`, `out_samples.jsonl`, `out_open.jsonl` | B | `python3 z16_five.py` | none | about 17 min of CPU |
| `experiments/genus3/` outputs of `genus3_split`, `genus3_points` (and `--negative`), `genus3_isog`, `genus3_mult`, `kcurve_exact` (and `--negative`), `genus3_rank_upper`, and the session's four scripts in `session/` | A | `python3 -I <script>.py` in `genus3/` (resp. `genus3/session/`) | research | about 7 minutes |
| `experiments/conductor-t11/t11_theta_*.txt`, `t11_theta_negative.txt` | A | `python3 -I t11_theta.py "<curve>"` (from the hints, no finder), `--negative` | research | about 15 minutes |
| `experiments/conductor-t11/explore/` | B | the finders and exploration scripts; nothing rests on them | none | hours |
| `experiments/conductor-t13/covers.txt`, `search_*_H2000_torsion.txt`, `certify.txt` | A | `python3 covers.py`; `search.py` as in `NOTES.md`; `certify.py` with the ten search files | research | about 2 minutes |
| `experiments/conductor-t13/search_*_coset*.txt`, `controls.txt`, `altmodels.txt`, `calib_torsion.txt`, `reach_H50000.txt` | B | `search.py`, `controls.py`, `altmodels.py` as in `NOTES.md` | none | minutes to hours (the coset searches: 3–8 min of CPU per 3·10⁹ pairs) |
| `experiments/roadmap-i/` controls (`i1_laws`, `i1_negative`, `i2_residual --negative`, `i3_scan --negative`, `i4_exchange --negative`, `i5_rank --negative`, `i8_pairct --negative`, `--compare50`) | A | through `hm`, as in `roadmap-i/NOTES.md` | research | about 3 minutes |
| `experiments/roadmap-i/` results (`i2_residual.jsonl`, `i8_first360.jsonl`, `i1_hunt_*.txt`, `i3_scan_k*.txt`, `i4` chunks, `i5_rank.txt`) | B | the session's runs (`run_*.sh`); `i5_rank.py` 3–8 min, `i3_scan.py 13` 1.5–5 min | none | hours for the hunts and I2, I8 |
| `experiments/referee_z17/` outputs of `z17_i8count`, `z17_i8compare`, `z17_i2check`, `z17_neither` (a, b, c, e) | A | `python3 -I <script>.py [part]` in `referee_z17/` | research | about a minute |
| `experiments/referee_z17/z17_neither_d.txt`, `z17_i8_sample.txt` | B | `z17_neither.py d`; the t10 reruns | none | 2–4 min; about 20 min |
| `experiments/conductor-t13/covers.json`, `altmodels.json`, the ten `search_*.json`, `hints_t13.json` (empty) | D | written by `covers.py`, `altmodels.py`, `search.py` with `--write`; read by `certify.py` and the searches | research (read) |  |
| `experiments/genus3/genus3_points_hints.json`; `experiments/conductor-t11/t11_hints.json` | D | the points and conic data found by the finders; read and re-checked exactly by `genus3_points.py`, `t11_theta.py` | research (read) |  |
| `experiments/referee_z15/` (`*order*.txt`, `s80_*`, `sample80_*`, `session_data/`), `experiments/referee_z16/` (`ratios*`, `data/`, `sess/`), `experiments/referee_z17/` (`ci/`, `neither/`), `experiments/roadmap-i/` (`i8/neither/`, `i8_first360_summary.txt`, the `i2` lists, the `i4` records), `experiments/referee_z14/e3_rank0_rerun.txt` | D | inputs, job lists, copies of a session's records and the reviewers' intermediate records, read by the scripts of the same folder | research (some read) |  |
| the `times.txt` files and `logs/` of runs 6–11 | C | notes of the runs as they were made (times, logs); no program regenerates them | none |  |

**Added on 28 November 2026 (UTC), run 13, after release 0.7.0 (not released)** (written by an AI model, the integrator I13; not read by a person). Research rounds 6 and 7 of a separate AI research session, checkpoints 1–2 of a separate long-running AI session, build agent B2's `experiments/ea_dm/`, and the checks of reviews z18 to z26. Paths from the repository root. Under PARI 2.17.4 (CI's version) every class-A output here matches. Some CI lines of this run pass on a script's own verdict, with the expected values written into the script, not on a committed file: `ctrl_B_orient.py`, `z19_sym.py`, `z19_thmA.py` and the twelve `z23_*.py` of review z23. Each tests computed values (the expected tuples of `z23_g.py` and `z23_classes.py` are the numbers of `LEDGER.md`), so none is vacuous, but such a check is weaker than a comparison with a committed file (noted by the pre-publication review of run 13; added by the integrator I13b).

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/research-pairing/theta4_440_279/theta4_E1.txt`, `theta4_controls.txt` | A | `python3 -I theta4_E1.py` (resp. `theta4_controls.py`) in the folder; compared with the file (their `# matches` is on the result) | research | 15 s, 60 s |
| `experiments/research-pairing/theta4_440_279/theta4_E1_detail.txt`, `bsd_class.txt` | B | written by `theta4_E1.py` in the session's run (detail); `bsd_class.py` is floating point (a guide) and prints PARI's stack notice on stdout | none | 2 s |
| `experiments/research-pairing/theta4_440_279/theta4_E1_hints.json` | D | conic points found by the finder (two keys tagged `z18` added by review z18's `hensel_recheck.py`); read and re-checked exactly by `theta4_E1.py`; a missing key would be written | research (read) |  |
| `experiments/r12e/e_theta.txt`, `e_theta_negative.txt` | A | `python3 -I e_theta.py` (resp. `--negative`) in `r12e/`, `# matches` against the file | research | 65 s, 3 s |
| `experiments/r12e/e_hints.json`, `e_ri_hints.json` | D | hints read by `e_theta.py` (a missing hint is refused) | research (read) |  |
| `experiments/research-pairing/five_form_pairing/check_curves.txt`, `analyse.txt`, `analyse2.txt` | A | `python3 -I <script>.py` in the folder, PARI's stack notice removed on both sides | research | 5 s, 1 s, 0.1 s |
| `experiments/research-pairing/five_form_pairing/out_71.jsonl`, `out_deg.jsonl`, `out_sample_*.jsonl`, `out_sample2_*.jsonl`, `sample.txt`, `sample2.txt`, `ratios*.txt` | B | `run5.py` on the ratio lists (it writes into the folder: run it from a copy); review z19 reran all five data files (identical apart from `time`) | none | 1–7 min each |
| `experiments/research-pairing/family_theorem/lawb_check.txt`, `shapes_family.txt` | A | `python3 -I lawb_check.py 4000`, `shapes_family.py 10` in the folder (PARI's stack notice removed) | research | 5 s, 2 min |
| `experiments/research-pairing/note4/h2_check.txt`, `prior_art_curves.txt` | A | `python3 -I h2_check.py`, `prior_art_curves.py` in `note4/` | research | 3 s, 0.1 s |
| `experiments/research-pairing/explore_rev/rank0.txt` | A | `python3 -I rank0.py` in `explore_rev/` (PARI's stack notice removed) | research | 15 s |
| `experiments/research-pairing/sunit_theorem/sunit_check.txt` | A | `python3 -I sunit_check.py` in the folder | research | 2 s |
| `experiments/research-pairing/pairing_conjecture/laws_check.txt`, `leftover.txt`, `family_counts.txt`, `family_verify.txt` | A | `python3 -I <script>.py` in the folder (PARI's stack notice removed) | research | 3 s, 28 s, 70 s, 3.5 min |
| `experiments/research-pairing/pairing_conjecture/keepers57.txt` | D | the 57 five-form keepers of `five_form_pairing/`; read by `family_counts.py` and review z23 | research (read) |  |
| `experiments/research-pairing/xexc_geometry/branch.txt`, `qcheck.txt`, `fibres.txt` | A | `python3 -I <script>.py` in the folder (`fibres.txt` holds PARI's `ellrank` bounds: version-sensitive) | research | 1 s, 1 s, 6 s |
| `experiments/r12a/local_bf_selftest.txt`, `local_bf_four.txt`, `local_bf_five.txt`, `local_bf_mutation.txt`, `local_bf_compare.txt` | A | `python3 -I local_bf.py --selftest` (resp. `four`, `five`, `--mutation`), `local_bf_compare.py`, from the root; `# matches` against the file | research | 150, 136, 245, 159, 275 s |
| `experiments/r12c/close_18313_exact.txt`, `close_18313_exact_negative.txt` | A | `python3 -I close_18313_exact.py` (resp. `--negative`) | research | 42 s, 115 s |
| `experiments/r12c/t11_theta_*.txt`, `t11_theta_negative.txt`, `t11_hints.json`; `experiments/conductor-t11/t11_theta_Sigp_18313_120.txt` | A (D for the hints) | the patched t11 code (byte-identical in both folders since run 13); CI runs the curve and the negative test from `conductor-t11/` | research | 125 s for the new curve |
| `experiments/r12c/explore/`, `experiments/r12e/explore/` | B | the sessions' finders and exploration scripts; nothing rests on them | none | hours |
| `experiments/roadmap-i/i8/i8_tierA.txt` | A | `python3 -I i8_tierA.py` in `i8/`, `# matches` | research | 2 s |
| `experiments/roadmap-i/i8/i8_order_r12.txt`, `i8_tierA_done.jsonl`, `i8_tierA_summary.txt`, `i8/neither/neither_log.txt` | B | `i8_tierA_merge.py` and the session's workers (the worker files are not committed); review z21 recomputed every count from `i8_tierA_done.jsonl` | none | hours |
| `experiments/referee_z18/` outputs (`check_B_class_*.txt`, `hensel_recheck_*.txt`, `selmer_own.txt`, `ctrl_B_orient_*_T*.txt`; for these CI reruns the control and checks its verdict (`# matches`), not the file, whose SUMMARY line carries a run time) | A | as in `referee_z18/README.md` | research | about 10 minutes together |
| `experiments/referee_z18/ctrl_hints_*.json` | D | conic data found by PARI's `qfsolve` for `ctrl_B_orient.py` (a missing key would be written) | research (read) |  |
| `experiments/referee_z19/z19_lemma3.txt` | A | `python3 -I z19_lemma3.py` in the folder (produced by the integrator) | research | 70 s |
| `experiments/referee_z20/z20_prior_art.txt`, `indep.jsonl` | A | `python3 -I z20_prior_art.py`; `drive_indep.py OUT` writes OUT, compared with `indep.jsonl` | research | 1 s, 20 s |
| `experiments/referee_z20/z20_pairing_725_497_LU.txt` | C | an output kept by the reviewer; no checker | none |  |
| `experiments/referee_z21/my_five.txt`, `my_four.txt` | A | `python3 -I my_local.py five` (resp. `four`) on the nine ratios open in 0.7.0 | research | 6 s, 5 s |
| `experiments/referee_z21/my_tierA_kept.txt`, `dm58391/out.jsonl` | B | `my_tierA.py` (arguments in `README.md`); `experiments/census2000/dm_pari.py` on `dm58391/pairs.json` (PARI's `ellrank`; not byte for byte across versions) | none | 2 s; 36 s |
| `experiments/referee_z22/r1_check.txt`, `indep_search_20000.txt` | A | `python3 -I r1_check.py`, `indep_search.py 20000` | research | 2 s each |
| `experiments/referee_z22/search_1e6.txt` | B | `python3 -I indep_search.py 1000000` | none | 72 s |
| `experiments/referee_z23/passers_5000.txt`, `brute4_1000_300.txt` | A | written by `z23_g.py 5000 0` (CI's `git diff` checks it); `brute4 1000 300` (C, `gcc -O2`), compared | research | 10 s; 20 s |
| `experiments/referee_z23/brute4_300_1500.txt`, `brute3_300_300.txt`, `z23_local_300_s2.txt` | B | `brute4 300 1500`, `brute3 300 300`, `z23_local.py 300 2` | none | about 1.5 min each |
| `experiments/referee_z24/indep.txt`, `magic_check.txt`, `qgcd2_43_59.txt` | A | `python3 -I indep.py`, `magic_check.py`, `qgcd2.py 43 59` (produced by the integrator) | research | 3 s, 1 s, 1 s |
| `experiments/referee_z25/dsets_check.txt` | A | `python3 -I dsets_check.py ../../scripts/second_descent/indep_class.py ../../scripts/gauss_descent/gauss_descent.py` in the folder | research | 1 s |
| `experiments/referee_z25/brunori_1e6.txt` | B | `python3 -I brunori_search.py 1000000` | none | about 25 minutes |
| `experiments/ea_dm/ea_dm.txt`, `ea_dm_negative.txt`, `ea_rank_z7.txt`, `ea_rank_table.txt` | A | `python3 -I ea_dm.py` (resp. `--negative`), `ea_rank_z7.py`, `ea_rank_table.py` in `ea_dm/`, each `# matches` against its file (`ea_rank_table.py` takes its lower bounds' points from PARI) | research | 10 s, 60 s, 6 s, 12 s |
| `experiments/ea_dm/ea_dm_hints.json` | D | PARI's points and minimal-model changes, checked exactly by `ea_dm.py` (a missing key would be found and written) | research (read) | |
| `experiments/referee_z26/iso195_exact.txt` | A | `python3 -I iso195_exact.py` in the folder (produced by the integrator) | research | 10 s |
| `experiments/referee_z26/forge.txt`, `plant_search.out`, `anrank.out` | B | `forge.py` (65 s), `plant_search.py`, `anrank.py` (333 s; numerical) | none | minutes |
| `experiments/r12a/times.txt`, `experiments/r12c/times.txt`, `experiments/r12c/run_all.sh`, `experiments/roadmap-i/i4/resume_18000.sh` | C | notes of the session's runs and its drivers; no program regenerates them | none |  |

**Added on 28 November 2026 (UTC), run 14, after release 0.7.0 (not released)** (written by an AI model, the integrator I14; not read by a person). Research round 8 of a separate AI research session, checkpoints 1–4 of a separate long-running AI session (round 14), and the checks of reviews z27, z28, z29 and z31 (review z30's scripts are not committed); then agent N9's nine-square bundle (`experiments/research-pairing/nine_two_primes/`, NT below) and the checks of review z33 (rows added by the integrator I14b). Paths from the repository root; the job `research` runs every class-A file below from the root with `python3 -I -B` or in the folder named. Under PARI 2.17.4 (CI's version) every class-A output here matches on a clean dry run of the new lines (`CHANGES.md`, *Fourteenth run*). `l4_brute.py`, `exc_compare.py` and `l3_table.py` compare themselves with their committed files and print `# <file> matches`; CI checks that line.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/research-pairing/sunit_r1/s1_check.txt`, `p2q_identity.txt` | A | `python3 -I -B <script>.py` | research | 0.4 s, 1 s |
| `experiments/research-pairing/sunit_r2/s2_setup_check.txt`, `s2_patterns.txt`, `s2_rule_checks.txt`, `s2_p2q.txt`, `s2_search.txt` | A | `python3 -I -B <script>.py` (the whole output of `s2_patterns.py` is compared: its `# matches` checks only `e = pq`, review z28; PARI's stack notice removed for `s2_rule_checks`) | research | 0.1 s, 0.7 s, 4 s, 3 s, 31 s |
| `experiments/research-pairing/good_prime_mechanism/crt_check.txt`, `g2_dist.txt`, `uncovered25.txt`, `good_direct.txt`, `good_model.txt` | A | `python3 -I -B <script>.py` (PARI's stack notice removed on both sides) | research | 5 s, 0.1 s, 2 s, 13 s, 18 s |
| `experiments/research-pairing/good_prime_mechanism/theorem_e_t1.txt`, `theorem_e_t2b.txt` | A | `python3 -I -B theorem_e.py t1` (resp. `t2b`) | research | 5 s, 30 s |
| `experiments/research-pairing/good_prime_mechanism/theorem_e_t2a.txt` | B | `python3 -I -B theorem_e.py t2a` (rerun by review z29: identical) | none | 166 s |
| `experiments/research-pairing/good_prime_mechanism/uncovered25_list.txt` | D | the 25 uncovered ratios; input of `five_form_pairing/run5.py` | none |  |
| `experiments/research-pairing/good_prime_mechanism/uncovered25_pairings.jsonl` | B | `five_form_pairing/run5.py` on `uncovered25_list.txt` (it writes into its folder: run it from a copy); regenerated by review z29, 25 of 25 records identical (time field aside); read by `uncovered25.py` | research (read) | 11 s |
| `experiments/research-pairing/xexc_curves/specialise.txt` | A | `python3 -I -B specialise.py` (PARI's `ellrank` bounds: version-sensitive) | research | 3 s |
| `experiments/research-pairing/xexc_curves/curves_scan.txt`, `emix_rank.txt`, `emix_exc_ranks.txt` | B | `python3 -I <script>.py` (each run once by the session; not rerun by review z30) | none | 94 s, 180 s, 117 s |
| `experiments/l2-exceptional/exc_compare.txt` | A | `python3 -I -B exc_compare.py` (compiles `exc_search.c` in a temporary folder; compares itself with the file) | research | 10 s |
| `experiments/l2-exceptional/exc_coverage_1e6.txt` | A | `python3 -I -B exc_coverage.py 1000000 1000000` (produced by the integrator; review z31's [fix]) | research | 2 s |
| `experiments/l2-exceptional/l2_runs.txt` | C | the SUMMARY lines of the session's runs (the part files are not committed; review z31 checked every number against them) and z31's rerun of the `2·10⁵` box | none |  |
| `experiments/l3-killing-prime/l3_table.txt`, `l3_plot.svg` | A | `python3 -I -B l3_table.py` (compares itself with both files) | research | 0.1 s |
| `experiments/l4-few-primes/l4_brute.txt` | A | `python3 -I -B l4_brute.py` (compiles `l4_search.c` in a temporary folder; compares itself with the file) | research | 45 s |
| `experiments/l4-few-primes/l4_runs.txt` | C | the SUMMARY lines, times and exact checks of the session's runs (the run outputs are not committed; review z31 audited every part file of run 14, review z36 the 32 parts of round 15's `q < 10⁶`, `a, b ≤ 6`) | none |  |
| `experiments/referee_z27/certify_ruleE.txt`, `indep_two_primes.txt`, `p2q_reduction.txt`, `rank_check.txt`, `rules_PQ_indep.txt`, `supports_indep.txt` | A | `python3 -I -B <script>.py` in the folder (PARI's stack notice removed on both sides) | research | about 2.5 min in all |
| `experiments/referee_z28/z28_patterns.txt`, `z28_search.txt`, `z28_ultra.txt`, `z28_sieve.txt` | A | `python3 -I -B <script>.py` in the folder | research | about 40 s in all |
| `experiments/referee_z29/propN_check.txt`, `klein_check.txt`, `branch_effect.txt`, `hw_threshold.txt`, `disc8.txt`, `law_q.txt`, `spot25.txt`, `my_cand_400.txt`, `my_t1_100_200.txt`, `gen_f0f8_500_100000.txt`, `my_t2b.txt` | A | `python3 -I -B <script>.py [arguments in the file name]` in the folder; `my_t2.py b` (PARI's stack notice removed) | research | about 1 min in all |
| `experiments/referee_z29/my_t2a.txt` | B | `python3 -I -B my_t2.py a` in the folder (the last four lines are the shell's `time` output) | none | 224 s |
| `experiments/referee_z31/z31_indep_two_600_3_3.txt`, `z31_indep_one_3000_12.txt`, `z31_plant_twop_60_3_3.txt`, `z31_plant_two_20_3_3.txt` | A | `python3 -I -B z31_indep.py two 600 3 3` (resp. `one 3000 12`); `z31_plant.c` compiled with `gcc -O2` in a temporary folder, run with `twop 60 3 3` (resp. `two 20 3 3`); produced by the integrator | research | 4 s, 1 s |

| `experiments/research-pairing/nine_two_primes/fs2_primes_66.txt`, `fs2_primes_120.txt`, `fs2_primes_180.txt` | A | `python3 -I -B fs2_primes.py 66` (resp. `120`, `180`) in NT; prints `# matches` | research | 0.1 s, 0.2 s, 3 s |
| `experiments/research-pairing/nine_two_primes/fs2_primes_248.txt` | B | `python3 -I -B fs2_primes.py 248` in NT (rerun by review z33: `# matches`) | none | 97 s |
| `experiments/research-pairing/nine_two_primes/direct40.txt` | A | `python3 -I -B direct90.py 40` in NT (with review z33's positive control; produced by the integrator: the `k, l ≤ 40` lines of `direct90.txt` and their total) | research | 7 s |
| `experiments/research-pairing/nine_two_primes/direct90.txt`, `direct124.txt`, `direct90_unfiltered_15.txt` | B | `python3 -I -B direct90.py 90` (resp. `124`, `15 --unfiltered`) in NT; rerun by the integrator after the positive control was added: `# matches` | none | 50 s, 193 s, 82 s |
| `experiments/research-pairing/nine_two_primes/uniform_12.txt`, `uniform_6_res.txt` | A | `python3 -I -B uniform.py 12` (resp. `6 --resultants`) in NT | research | 11 s, 20 s |
| `experiments/research-pairing/nine_two_primes/fs2_check_12.txt`, `extremes_check_3.txt` | A | `python3 -I -B fs2_check.py 12` (resp. `extremes_check.py 3`) in NT | research | 20 s, 5 s |
| `experiments/research-pairing/nine_two_primes/nine2_1_1_3_3.txt`, `nine2fast_1_1_6_6.txt` | A | `python3 -I -B nine2.py 3 3` (resp. `nine2fast.py 6 6`) in NT | research | 7 s, 17 s |
| `experiments/research-pairing/nine_two_primes/nine2_1_1_2_2.txt`, `nine2_1_1_5_5.txt`, `nine2fast_1_1_12_12.txt`, `nine2fast_1_1_9_9_full.txt` | B | `python3 -I -B nine2.py 2 2` (rerun by the integrator: `# matches`; resp. `nine2.py 5 5`, `nine2fast.py 12 12`, `nine2fast.py 9 9 --full`, run once by N9, not rerun by review z33) in NT | none | 1 s, 12 min, 5 min, 12.5 min |
| `experiments/research-pairing/nine_two_primes/crosscheck_probe9b.txt` | A | `python3 -I -B crosscheck_probe9b.py 2` in NT (sympy; imports `probe9b_copy.py`, a byte copy of the conductor's probe) | research | 60 s |
| `experiments/referee_z33/z33_bb_40.txt` | A | `python3 -I -B z33_bb.py 40 40 --plant` in the folder; produced by the integrator | research | 4 s |
| `experiments/referee_z33/z33_bb_124.txt` | B | `python3 -I -B z33_bb.py 124 124 --plant` in the folder; produced by the integrator, equal to z33's run | none | 39 s |
| `experiments/referee_z33/z33_elim_2.txt` | A | `python3 -I -B z33_elim.py 2 --plant` in the folder, compared with the run times (`t=`) removed on both sides; produced by the integrator | research | 4 s |
| `experiments/referee_z33/z33_elim_3.txt`, `z33_elim_4max.txt` | B | `python3 -I -B z33_elim.py 3 --plant` (produced by the integrator; equal to z33's run apart from the run times) and `z33_elim.py 4 --onlymax` (z33's run, with PARI's stack line) in the folder; not byte for byte (run times) | none | 40 s, 419 s |
| `experiments/referee_z33/z33_table_248.txt` | B | `python3 -I -B z33_table.py 248` in the folder (z33's run; its last line is a run time, so not byte for byte; the same primes as `fs2_primes_248.txt`) | none | 186 s |

**Added on 28 November 2026 (UTC), run 15, after release 0.7.0 (not released)** (written by an AI model, the integrator I15b; not read by a person). Research rounds 9 to 11 of the separate AI research session, rounds 15 and 16 of the long-running AI session, and the reviews z34, z36, z38, z39. The folders `hourglass_fixed_cofactor/`, `hourglass_fixed_cofactor_check/`, `hourglass_fixed_prime_power/` and review z37 (the last seven rows) were added by the integrator I15c (an AI model, not read by a person). The run outputs of L4-3, L6, L7 and L1 are not committed (their notes give the counts). Commands from the directory named.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `experiments/research-pairing/nine_two_primes_all/lemma_h_check.txt` | A | `python3 -I -B experiments/research-pairing/nine_two_primes_all/lemma_h_check.py` from the repository root (prints `# matches`; the whole output is compared) | research | 0.2 s |
| `experiments/research-pairing/nine_two_primes_check/check_endgame.txt`, `check_x_h.txt` | A | `python3 -I -B <script>.py` from the repository root | research | 0.3 s, 16 s |
| `experiments/research-pairing/nine_two_primes_check/cross_n9.txt`, `search_counter.txt` | B | `python3 -I -B <script>.py` from the repository root (`cross_n9.py` needs cypari2 and imports `n9_copy/`; rerun by the research session) | none | 16 s, 10 s |
| `experiments/research-pairing/nine_two_primes_check/n9_copy/fs2_primes_180.txt`, `fs2_primes_248.txt` | D | byte copies of agent N9's files (sha256 in `NOTES.md`), read by `check_endgame.py` | none |  |
| `experiments/research-pairing/nine_three_primes/classify_3.txt`, `lemma_x3h3_check.txt`, `curves111.txt` | A | `python3 -I -B classify.py 3` (resp. `lemma_x3h3_check.py`, `curves111.py`) from the repository root | research | 12 s, 3 s, 64 s |
| `experiments/research-pairing/nine_three_primes/nonplanar111.txt`, `o1_quotients.txt`, `search3_3000_900_250_1000.txt` | B | `python3 -I -B nonplanar111.py` (resp. `o1_quotients.py`, `search3.py 3000 900 250 1000 2000000`) from the repository root (`search3.py` rerun by review z36: identical) | none | 13 s, 2 s, 76 s |
| `experiments/research-pairing/seven_two_primes/ident_check.txt`, `p4q_check.txt`, `contents_12.txt` | A | `python3 -I -B ident_check.py` (resp. `p4q_check.py`, `contents.py 12`) from the repository root | research | 2 s, 1 s, 6 s |
| `experiments/research-pairing/seven_two_primes/seven_rules_6_6.txt`, `seven_rules_16_1.txt`, `seven_rules_10_2.txt`; `residual_k6_l6.txt`, `residual_k16_l1.txt`, `residual_k10_l2.txt` | A | `python3 -I -B seven_rules.py 6 6` (resp. `16 1`, `10 2`) from the repository root; it prints the first and rewrites the second in place, so CI runs it on a copy of the folder (with `../sunit_r2/`) in a temporary folder and compares both | research | 18 s in all |
| `experiments/research-pairing/seven_two_primes/small_search.txt` | B | `python3 -I -B small_search.py` from the repository root (rerun by review z38: identical) | none | 72 s |
| `experiments/research-pairing/hourglass_long_shots/cyclo_sizes.txt`, `curves_pari.txt`, `side_search.txt` | A | `python3 -I -B <script>.py` from the repository root (`curves_pari.txt`: PARI's stack notice removed on both sides) | research | 1 s, 3 s, 14 s |
| `experiments/research-pairing/hourglass_long_shots/input_residual_k6_l6.txt`, `input_residual_k16_l1.txt`, `input_residual_k10_l2.txt` | D | copies of round 10's residual lists, the inputs of `lslib.py` | none |  |
| `experiments/research-pairing/nine_ratios_sheets/cert_probe.txt` | A | `python3 -I -B cert_probe.py` from the repository root (prints the file and `# matches`) | research | 40 s |
| `experiments/research-pairing/hourglass_four_forms/a_identities.txt`, `a_controls.txt` | A | `python3 -I -B <script>.py` from the repository root | research | 3 s, 4 s |
| `experiments/research-pairing/hourglass_four_forms/c_generic.txt`, `b_table.txt`, `b_search.txt`, `b_mwsieve.txt`, `b_mwsieve_control.txt` | B | `python3 -I -B <script>.py` from the repository root (`c_generic.py` rerun by review z39: `# matches`; the `b_` scripts not rerun; `b_mwsieve.py` fixes PARI's random state) | none | 30 s, 2 min 44 s, about 17 min, 11 min, 3 min |
| `experiments/l4-few-primes/l4_brute3.txt` | B | `python3 -I -B experiments/l4-few-primes/l4_brute3.py` from the repository root (compares itself with the file; rerun by review z36: `# matches`) | none | 70 s |
| `experiments/referee_z34/z34_formal_13.txt`, `z34_numeric_5_13.txt`, `z34_local_3_8.txt`, `z34_local_4_4.txt`, `z34_local_3_6_p1mod8.txt`, `z34_local_BB17.txt`, `z34_endgame.txt` | B | z34's runs (`z34_formal.py 13`, `z34_numeric.py 5 13 60`, `z34_local.py 3 8 5,13,17`, `4 4 5`, `3 6 17,41,73`, `2 34 17 '' 34 BB`, `z34_endgame.py`), the shell's `time` lines removed; CI runs smaller ranges and checks the exit status | none | 281 s, 89 s, 131 s, 18 s, 97 s, 4 s, 0.5 s |
| `experiments/referee_z36/curves_z36.txt`, `deep_z36.txt`, `tabcheck_200.txt` | A | `python3 -I -B curves_z36.py` (compared without the Cremona label, which needs elldata), `deep_z36.py`, `tabcheck_z36.py <table> '2,1,1,7;2,1,14,2' 200 100000 2` on the table that `l6_tables.py 2,1,1,7 1153` writes; in the folder; produced by the integrator | research | 0.3 s, 0.6 s, 5 s |
| `experiments/referee_z38/r66.txt`, `r66C.txt`, `r10_2.txt`, `r16_1C.txt`, `thmC.txt`, `p4q_direct.txt`, `search_2000.txt` | A | `python3 -I -B resid.py 6 6` (resp. `6 6 --C`, `10 2`, `16 1 --C`), `thmC.py`, `p4q_direct.py`, and `search.py 2000 K L` for the six pairs `(2,1) (4,1) (3,1) (2,2) (3,2) (2,3)` concatenated; in the folder (z38's runs) | research | 30 s, 15 s, 1 s, 6 s |
| `experiments/referee_z38/r44.txt`, `r10_2C.txt`, `r16_1.txt` | B | `python3 -I -B resid.py 4 4` (resp. `10 2 --C`, `16 1`) in the folder (z38's runs) | none | a few seconds each |
| `experiments/referee_z39/check_identities.txt`, `cert_cost.txt`, `partner_check.txt`, `lean_targets_check.txt`, `dp_pointcount.txt`, `lambda_check.txt`, `triv_rank.txt` | A | `python3 -I -B <script>.py` in the folder (z39's runs; PARI's stack notice removed on both sides) | research | 3 s in all |
| `experiments/research-pairing/hourglass_fixed_cofactor/ci_0_100000.txt` | A | `gcc -O2 -o hgm_sweep hgm_sweep.c -lm` (in a temporary folder), then `./hgm_sweep 0 100000` (its `COUNTERS` line; review z37 §9) | research | 3 s |
| `experiments/research-pairing/hourglass_fixed_cofactor/sweep_0_1000000.txt` … `sweep_9000000_10000000.txt` (ten files) | B | `./hgm_sweep a b` for the ten ranges of `10⁶` (rerun by review z37 from the committed source: byte-identical); `verify_flags.py` sums them and checks the ranges in CI | none (read by `verify_flags.py`, research) | 82 s to 271 s each (z37's rerun, 2,034 s in all; about 30 CPU-minutes by the authors) |
| `experiments/research-pairing/hourglass_fixed_prime_power/ci_sweep_0_1e6.txt` | A | `python3 -I -B experiments/research-pairing/hourglass_fixed_prime_power/sweep.py 1000000` from the repository root (review z37 §9) | research | 3 s |
| `experiments/research-pairing/hourglass_fixed_prime_power/sweep_0_1e8.txt`, `sweep_1e8_1e9.txt` | B | `python3 -I -B experiments/research-pairing/hourglass_fixed_prime_power/sweep.py 100000000` (resp. `sweep.py 1000000000 100000000`) from the repository root (not rerun by review z37) | none | 6, 63 CPU-minutes |
| `experiments/research-pairing/hourglass_fixed_cofactor_check/brute_lines.txt`, `brute_all_100000.txt`, `check_*.txt`, `c_event_harness.txt`, `sweep_rerun_0_1000000.txt` | B | the hostile sub-agent's programs (`NOTES.md` there; `brute_lines.c`, `brute_all.c` compiled; the Python scripts from the repository root) | none | under 30 s each; the rerun of the first sweep 81 s |
| `experiments/referee_z37/compare_hgm_2000.txt`, `compare_hgm_20000.txt`, `sharpen_20000.txt`, `c2_spot.txt`, `brute_and_control_all_30000.txt`, `verify_w_all.txt` | B | z37's runs in the folder (`README.md` there; the outputs print run times, so they are not byte-reproducible); CI reruns `compare_hgm.py 2000` and `brute_and_control.py` on the six natural weights and checks their `# matches` line | none (CI reruns `compare_hgm.py 2000` and `brute_and_control.py` and checks `# matches`; these files are not compared) | 0.7 s to 179 s |
| `experiments/referee_z37/planted_weights.txt` | D | the output of `planted.py lines_30000.txt 30000` (seed 37); its weights are the arguments of `brute_and_control.py` and `verify_w.py` | none |  |

**Counts, all tables, after run 15.** The thirteen tables list 305 rows: 146 of class A, 97 of class B, 34 of class C and 28
of class D (298 before the fixed-cofactor folders and review z37, 278 after run 14, 264 before agent N9's bundle and review z33, 244 after run 13, 205 after run 11, 181 after run 10, 176 after run 9, 171 after run 8, 168 after run 7, 146 after run 6, 117 before run 6).

**Added on 29 November 2026 (UTC), run 16, after release 0.7.0 (not released)** (written by an AI model, the integrator I16a; not read by a person). No per-file rows were added for run 16 and the counts above are those after run 15. What the new CI job `research16` regenerates is listed in its comments in `.github/workflows/ci.yml` (from `ci_new.yml`). Committed outputs of run 16 that no job regenerates: `seven_cyclotomic/update_residual.txt`, `residual_k6_l6_round12.txt`, `closed_round12.txt` (about 75 minutes; rerun by the conductor after review z41's fix R14: `residual_k6_l6_round12.txt` byte-identical, 86 supports; `closed_round12.txt` with the true sign patterns), `pinch_33.txt`; `seven_goal_cones/cone_classify.txt`, `cone_landscape_12.txt`, `cone_experiment.txt`; `seven_goal_baker/trinomial_lower.txt`, `yu_numbers.txt`, `fixed_pair_sweep_100.txt`; `seven_goal_modular/frey_levels.txt`, `unit_relation.txt`; `weak_form_tau/lg_*.txt` (the authors' scripts; z48's own programs are in CI); `last_pair_ranks/*.txt` (PARI and `Θ₄` runs; z48's `z48_lp_ranks.py` is in CI); `experiments/l9-failure-atlas/data/atlas_m1000.tsv.gz`; `experiments/l6-els-sieve/data/pass25_3e7.txt`; `x9_plain_descent_routes/c440.txt`, `cand_curves.txt`, `left45.txt`, `variants_991.txt`; `seven_goal_eliminations/run_elim.txt` from scratch (33 minutes; CI reads it); `weak_form_tau/lg_sieve_out/` (production blocks); `experiments/l6-els-sieve/data/survivors_*.txt` (the sieve runs; CI checks the rule on them and reruns small controls); `x7_side_chabauty/*.txt` (PARI runs of minutes; the Chabauty run needs uncommitted caches); `x8_exceptional_rank/*.txt`, `*.jsonl` and `x9_plain_descent_routes/*.jsonl`, `*.json`, `*.log` (PARI runs; partly reproduced by reviews z45, z46, whose fast programs CI reruns); `experiments/referee_z41/pinch_*.txt`, `referee_z47/stage2_*.txt`, `stage1_all400.txt`, `referee_z48/outputs/`, `referee_z49/z49_sage_*.txt`, `z49_descent_*_s*.txt` (reviewers' long runs, records). Research round 14 and checkpoint 2 (added by the integrator I16c): the authors' outputs in `seven_cone_diagonal/`, `seven_cone_symmetric/`, `seven_cone_crosscheck/`, `seven_cone_curves/`, `seven_cone_residual/`, `exceptional_family/`, `nine_ratios_routes/`, `review_fixes_r12_r13/` (no job; the Chabauty scripts and `conegeo_genus_sage.py` need passagemath; reviews z50 and z51 reran the claims with their own programs, which CI runs: every output of `experiments/referee_z50/` except `z50_times.txt` is compared by CI with its script's output, run times stripped); the rerun of (HC2) to `10⁹` by `experiments/l8-hc-extend/` (about 4 minutes; CI reruns it to `10⁶` and compares with `ci_sweep_0_1e6.txt`); review z51's full runs `p_vs_xf_700.txt`, `p_vs_xf_rows_700.jsonl`, `xf8_union_30000.txt`, `xf8_union_rows_30000.jsonl`, `l_laws_6000.txt`, `xf4_composite_300_480.txt`, `p_random_*.txt`, `rootno_60.txt`, `l8/`, `hc1/` (CI runs the same programs at small sizes; `check223.txt`, `check_applied_nf.txt`, `reconcile.txt` are compared in full).

**Added on 30 November 2026 (UTC), run 17 (not released)** (written by an AI model, the integrator i17h; not read by a person). No per-file rows; the counts above are those after run 15. What the new job `research17` of `.github/workflows/research.yml` regenerates is listed in its comments: `experiments/l12-five-class-step3/l12_step3.txt`, `l12_selftest.txt`, `experiments/l8-hc-extend/data/hc2/k2_1e9_1e11.txt`, `data/hc1/sweep_10000000_11000000.txt`, `experiments/referee_z52/pi41_a.txt`, `pi41_b.txt` (byte for byte), and in `experiments/research-pairing/round16_moonshot/m3_verification/` the outputs `v1_regularity.txt`, `v1b_controls.txt`, `v2_web.txt`, `v3_genera.txt`, `v3b_kani_rosen.txt`, `magma_3_genera.m`, `v4b_search_Q.txt`, `v4_search_a.txt` (run times stripped), `v1c_m4_space.txt` and `v1d_m4_identify.txt` (from their second line). Committed outputs of run 17's research material that no job regenerates: the long-running session's round 20, `experiments/l8-hc-extend/data/hc1/` (89 of the 90 blocks; about 16 core-hours; `l8_sum.py` and the `SHA256SUMS` check them for gaps and events, and z52's own sieve recounts their cofactor counters in CI), `data/hc2/k1_*.txt` (20 jobs, about 8.3 core-hours; z52's own prime counts are compared with their `pk` counters in CI), `experiments/l6-els-sieve/data/survivors_3e8_rule.txt` (64 sieve parts; review z52 reran part 0, 1115 s) and the exact stage on its 423 survivors (about 95 minutes; CI reruns one survivor and z52's sample of 20; rerun once in full by i17h, `data/exact_3e8_rule_i17h.txt`, the same counts); review z52's records `experiments/referee_z52/*.txt` other than `pi41_a.txt`, `pi41_b.txt` (CI reruns their programs and checks exit codes); research round 16, every output of `experiments/research-pairing/round16_moonshot/` written by the research session (no job; the session's coordinator reran most of them, `ROUND16_NOTES_2026-11-30.md`, "Files"), and in `m3_verification/` the outputs `v4_search_small.txt` (an older print format), `v4_search_b.txt`, `v4_search_c.txt` (up to 843 s per prime), `magma_*_output.txt` and `m3v_raw.txt` (the public Magma calculator; network), and `m3p/*.out` (36 s at most; byte-identical on i17h's rerun).

**Added on 1 December 2026 (UTC), run 18 (release 0.8.1)** (written by an AI model, the integrator i18, after review REF18; not read by a person). No per-file rows; the counts above are those after run 15. New committed outputs of run 18: `docs/CENSUS_TABLE.md` is regenerated by `ci.yml`'s job `quick` (`scripts/census_table.py | cmp`, byte for byte). In `experiments/research-pairing/round16_moonshot/m3_verification/p18_retest/` (agent p18; times on a shared 2-core container, its `README.md`): the job `research17` of `research.yml` regenerates `compare_research.txt` (under 1 s), `controls.txt` (3 to 6 s) and `twisted_exact_check.txt` (31 to 71 s), byte for byte (added by i18; dry run on a fresh copy of the tree: identical, no file written). Class B, regenerable but not under CI (too long): `scan_m2345.txt` (25 s, kept out with the other scans), `scan_m678.txt` (121 + 553 + 1728 s), `scan_m9.txt` (4032 s), `scan_m10_trivial.txt`, `scan_m11_trivial.txt` (233 s, 226 s, 3 GB each), `node_formula_check.txt` (214 s), `m6_exact_pari.txt`, `m6_exact_pari_m4control.txt` (160 s, 40 s); p18 reran `node_formula_check.py`, `controls.py`, `twisted_exact_check.py`, `compare_research.py` and `scan.py "2 3 4 5"` with identical results. Class C: `p18_magma_1_output.txt` and `p18_raw.txt` (the public Magma calculator, through the owner's computer), with `p18_magma_1.m`, its input, generated by `magma_gen.py`.

**Added on 1 December 2026 (UTC), run 18, after release 0.8.1 (released in 0.8.2)** (written by an AI model, h18; not read by a person). The
closing curves and the second programs of the 192 closures that rest on computations only
(`experiments/census_second_program/README.md`). Paths from the repository root.

| File | Class | Command | CI job | Time |
|---|---|---|---|---|
| `scripts/g1_full/closing_curves_192.tsv` | A for the models (rebuilt from `(m, n)` and compared); B for which of `global.py`'s curves close the 60 rank-0 rows (PARI) | `python3 -I -B scripts/g1_full/closing_curves_192.py --write` (cypari2); without `--write` the check | quick | 0.2 s (check); about 3 minutes (write) |
| `experiments/census_second_program/magma_h18_raw.txt` | C | requests to the public Magma calculator by `~/rh-replay/mss/magma_open/ask.py` (outside the repository), appended verbatim; read by `check_second_program.py` | quick (as input) | |
| `experiments/census_second_program/rank0_selmer.txt` | A | `python3 -I -B experiments/census_second_program/descent2.py --write` | quick | 2 s |
| `experiments/census_second_program/second_program.tsv` | A | `python3 -I -B experiments/census_second_program/check_second_program.py --write` | quick | 3 s |
| `experiments/census_second_program/rank0_lvalue.jsonl` | B | `python3 -I -B experiments/census_second_program/rank0_lvalue.py --run` (one niced process; records made by a scratch copy with the same plan, see the README) | none (the records are checked against the curves by `--check`, job quick) | about 11 hours for the 36 classes on a shared core; under a second to 57 minutes per class |
| `experiments/census_second_program/rank0_lvalue.txt` | A | `python3 -I -B experiments/census_second_program/rank0_lvalue.py --check --write` | quick | 1 s |
| `experiments/census_second_program/rank0_torsion.txt` | A | `python3 -I -B experiments/census_second_program/rank0_torsion.py --write` | quick | 20 s |
| `experiments/census_second_program/rank0_lvalue_pari.txt` | B | `python3 -I -B experiments/census_second_program/rank0_lvalue_pari.py --write` (cypari2; a check, not used) | none | about half an hour |

**Added on 1 December 2026 (UTC), run 19 (release 0.8.2)** (written by an AI model, the integrator i19; not read by a person). No per-file rows. `experiments/census-extended/` (x9k, run 18): `CENSUS_EXTENDED.tsv`, `census_extended.txt`, `curves.tsv`, `lean_candidates.tsv`, `other_closures.json`, `routes/route_curves.json`, `routes/ct_curves_18713.json` are rebuilt from the committed inputs and compared by `build_table.py` in `ci.yml`'s job `quick` (under a second), and `build_table_negative.txt` is what `build_table.py --negative` prints (19 forged inputs, all caught; about 7 s); `curves.jsonl` is rebuilt in content, not byte for byte, by `inventory.py` (cypari2, about 2 minutes; not in CI; the folder's `README.md`); `magma_x9k_raw.txt` is the calculator's answers, verbatim, read by the check. `experiments/research-pairing/round17/` (research round 17): the outputs are as delivered (`round17.tgz`, byte-identical); no job regenerates them (the round's coordinator and the review REF17 reran the scripts listed in `round17/README.md`). *Not regenerated by any job* (added by i19b after the review REF19, 1 December 2026): the ten generated `lean_rank/LeanRank/QuadCert{809,861,D7,Dm6,Dm119,D1241,Dm527,Dm1,D45241,Dm32039}.lean` (`lean_rank/scripts/gen_quad_cert.py`, sympy; CI does not compare them with their generator; the kernel re-checks each certificate when CI builds them; REF19 regenerated D7, Dm6, Dm119 and 809 byte for byte, i19b all ten, with sympy 1.14.0 and cypari2 present); in `experiments/census-extended/`: `routes/indep_class_open.txt` and `routes/indep_class_open2.txt` (step 3 of the three G3 closures), `routes/routes_open.*`, `routes/sextic_open.*`, `routes/close_open.*` and `routes/close_ct.jsonl` (the two `.jsonl` of `close_open`, `close_ct` are read as input by `build_table.py`), `torsion_check.txt` and `isoclass.json`, `isoclass2.json` (read as input), `curves_v1.jsonl` and `gens_pinned.json` (inputs of `inventory.py`), `iso_pick.json`, `gens_fix.json`, `open_cands.json`, `requests.json`.
