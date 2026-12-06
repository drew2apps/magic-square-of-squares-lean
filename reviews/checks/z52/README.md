# referee_z52: the programs of review z52

Written by an AI model (z52, run 17, 30 November 2026), not read by a person. Nothing here is counted in the census.

**What.** The checks that the separate hostile AI reviewer z52 wrote and ran for `reviews/review_z52.md` (run 17): the
long-running session's round-20 checkpoint, L8 ((HC1) to `M ≤ 10⁸`, (HC2) to `p^k ≤ 10¹¹`), L6 (the `τ±` sieve to
`m ≤ 3·10⁸`) and L12 (the five-class step 3 at the three twice-square ratios). Written from the claims and from the
definitions of the systems, not from the programs checked, except where a file says that it reruns one.

| file | what it checks | output |
|---|---|---|
| `z52_hc1_count.c` | a sieve of `T(M) = τ(M²)`: per block of `10⁶` the eligible cofactors, `Σ T`, `max T`, `Σ 4·C(T,3)` (step-A triples), `Σ 2·C(T,2)` (step-B pairs) | `hc1_count.txt` |
| `z52_pi41.c` | a segmented sieve: the primes `p ≡ 1 (mod 4)` in each range of the (HC2) jobs | `pi41_a.txt`, `pi41_b.txt` |
| `z52_l8_compare.py` | the two outputs above against the 100 (HC1) block files and the 20 (HC2) `k = 1` files | `l8_compare.txt` |
| `z52_hc2_window.sh` | `hgfix_k1.c` (both parts) against `hc2_indep.py` with `k = 1` on windows above `10⁹` | `hc2_windows.txt` |
| `z52_l8_sum_mut.sh` | `fixed_cofactor_sweeps_extended/l8_sum.py` on mutated copies of `data/` (a gap, an event, an extra line, a wrong header, …) | `l8_sum_mut.txt` |
| `z52_l6_local.py` | an independent local test at odd `p` for the four forms of `tuple_descent.magic` and a tuple `τ` (discs of `P¹(ℤ_p)`; "excluded" is exact, "allowed" may be generous); `selftest`: planted points kept, forged tuples excluded | `l6_selftest.txt` |
| `z52_l6_check.py` | `tables`: random rule pairs in `10⁸ < m ≤ 3·10⁸`, every exclusion of the 1153 table tested; `survivors`: 20 random survivors of the 423 | `l6_tables.txt`, `l6_survivors20.txt` |
| `z52_l6_atprime.py` | the same test at `l6_exact.py`'s excluding prime for the 20 sampled survivors (`sample20.txt`, `random.Random(52)`) and LG's survivor `(224032728, 55281971)` | `l6_atprime.txt` |
| `z52_l12_compare.py` | L12's survivors against `indep_class.txt` and the boxes of the K5/K6 Lean certificates (class map checked by sympy) | `l12_compare.txt` |
| `runs.txt` | the reruns of the checkpoint's own lines (two (HC1) blocks, the (HC2) `k ≥ 2` line, L12's two lines, the L6 1277 line, `l6_exact.py` on the 20 survivors, sieve part 0 of 64), with times and exit codes | |

The table file `tab1153` is not committed: it is the output of `l6_tables.py 2,1,1,7 1153 OUT` (sha256 `bea132bf…bbe5`). Commands: `reviews/review_z52.md`, section "Proposed CI lines". **Tier.** These are the reviewer's own computations, evidence for the review's verdicts (tier D as computations); the
claims checked are tier D. **LEDGER.** Tier D rows "(HC1)", "(HC2)" and "L6 extended". **CI.** None of these runs in a
job; the commands are in `reviews/review_z52.md`.
