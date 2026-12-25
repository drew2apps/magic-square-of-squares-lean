Written with Claude (an AI model) for this project (PACKW, integration INT095, 24 December 2026 UTC). The programs
were written by an AI research session (agents MIX2 and MASTER, and the conducting session) on 23–24 December 2026;
the research was led by Drew Carlson.

# surface_w/class_census: the class censuses of the surface W

## What this folder shows

Three censuses of the fine classes `(d1, d2, d3, d4)` on the fibres of the surface W and of its twists `W_k`, made
in the research rounds of 23–24 December 2026, with the exact definitions in [CLASS_CENSUS.md](CLASS_CENSUS.md):

1. **the class `e = 1`**: of the fibres `τ = r + is` with `r ≤ 10^7`, 8,934 pass the single-prime test at the 80
   primes `l ≡ 1 (mod 4)`, `l ≤ 997`; on all 8,934 the joint class test leaves 0 of 2,266,260 candidate pairs, and the
   test with the two diagonal classes alone also excludes every one;
2. **the mixed classes** (`e ≠ 1`, `f ≠ 1`): 0 survive on 3,536,323,687 fibres (`13,001 ≤ r ≤ 118,000` and
   `125,001 ≤ r ≤ 139,000`, 119 chunks); the 19 SURVIVOR lines are the swap class (`f = 1`), not mixed; and 0 on the
   34,247,993 fibres with `r ≤ 13,000` (13 chunks, run during the integration with the same program);
3. **the twelve surfaces `W_k` of sign +1**: 0 surviving classes in 480 chunks (8,901,015,789 fibres; `k = 617` to
   `r = 65,000`, 2857 to 46,000, 5233 to 39,000, the other nine chains to 40,000), and in the 30 chunks of
   `r ≤ 10,000` for 617, 2857 and 5233 (run during the integration), so every `k` is covered from `r = 1`.

**Tier D (computed). Label: extends** the LEDGER row "Searches and censuses of W (surface W)" (section "The surface
W"). Not counted; no census count of the repository changes. A census is evidence, not a proof: each test is a
necessary condition at finitely many primes, on finitely many fibres.

**How much a second program re-ran.** Census 1: the single-prime step by two programs on the whole range
`3·10^6 < r ≤ 10^7` (identical lists), and by the second program alone for `r ≤ 3·10^6`, its comparison with the
research session's program recorded only in a message; the joint step by two programs on all 8,934 fibres (one prose derivation behind
both); the diagonal-class test by two reviewers' programs. **Census 2: review rev_b9 re-ran 4,735,327 fibres
(0.13 per cent) in 11 windows with an independent program and reproduced all 19 survivor fibres; the other 99.87 per
cent rest on one program** (`fc3`). Review rev_fc re-ran the swap class alone on every fibre to `r ≤ 131,000`.
Census 3: one program; review rev_mix2 re-ran `r ≤ 300` for 617, 2857, 5233.

## What would falsify it, and the controls

A fibre in the ranges on which a point of W (or `W_k`) of the class in question exists would contradict the census;
so would a rerun of a chunk that gives other numbers than the tables, or a census-1 fibre that passes the 80 primes but
is missing from the tables. Controls run by `check_window.py`: the degenerate class, exactly checked, survives on
every fibre of `r = 28,843` (14,421 fibres); the fibre `τ = 1` (`s = 0`, where `σ = 1` has `e = 1`) passes the direct
single-prime test at all 80 primes; three planted faults are detected (primes `l < 100` instead of `l < 1000`: 2,396
SURVIVOR lines instead of 1; the condition on `N(Z3)` dropped: 62,664 fibres instead of 0 in a window; a table line
altered). The controls of the reviews are in their reports.

## Commands (from the repository root)

```
python3 -I -B experiments/exceptional_locus/surface_w/class_census/check_window.py           # about 45 s on 2 cores, < 100 MB
python3 -I -B experiments/exceptional_locus/surface_w/class_census/check_window.py --write   # rewrites check_window.txt
(cd experiments/exceptional_locus/surface_w/class_census && sha256sum -c SHA256SUMS)
```

`check_window.py` needs gcc and numpy (`pip install -c requirements.txt numpy`); it compiles `fc3.c` and
`reviews/checks/rev_census/rev_census.c` in a temporary directory and never writes into the tree without `--write`.
The full censuses (not rerun by CI; `docs/OUTPUTS.md`):

```
D=experiments/exceptional_locus/surface_w/class_census
B=$(mktemp -d); gcc -O2 -o $B/fc3 $D/fc3.c -lm
python3 -I -B $D/c4_census_e1_crt.py 1000 R0 R1          # census 1, step 1, on R0 < r <= R1 (about 1 s per 1,000 r near 3*10^6)
python3 -I -B $D/joint58.py FIBRES.txt                    # census 1, step 2 ("r s" per line; about 0.1 s per fibre)
$B/fc3 1 0      R0 R1 1000                                   # census 2 on R0 <= r <= R1 (20 s per 1,000 r at 13,000; 494 s at 139,000)
$B/fc3 C D      R0 R1 1000                                   # census 3 with pi = C + D i (2 to 175 s per chunk)
```

The run times are those of the logs (the owner's Mac, one core per process): census 1 on `3·10^6 < r ≤ 10^7`, about
1.5 hours with 3 workers; census 2, 21,252 CPU seconds; census 3, 18,402 CPU seconds. Memory: under 100 MB per
process. The drivers `run_e1_census.sh`, `run_w.sh`, `run_wk.sh` are the research session's, with its working folder
replaced by `<workspace>/`; they record how the chunks were cut, and do not run as they stand.

## Files

| File | What |
|---|---|
| `CLASS_CENSUS.md` | the definitions, results, runs and limits of the three censuses; the diagonal classes and the dictionary to C. D. Long's notes |
| `c4_census_e1_crt.py`, `run_e1_census.sh` | census 1, step 1 (sha256 of the research session's copies: `1afd0379…57b46`, `f52a124d…f254`) |
| `joint58.py` | census 1, step 2 (MASTER's program; one authorship line added; sha256 of the original `1a6e4627…c5c`) |
| `fc3.c`, `run_w.sh`, `run_wk.sh` | censuses 2 and 3 (fc3 unchanged, `6b6b7874…5b63`; drivers `e326a08f…fa56`, `d772227a…1ceb6` before the path replacement) |
| `e1_census_r_le_3e6.tsv`, `e1_census_3e6_1e7.tsv` | census 1: the 784 + 8,150 fibres, with the joint-test and ρ-test columns |
| `mixed_chunks.tsv`, `mixed_survivors_19.txt` | census 2: the 119 chunks, the 19 SURVIVOR lines |
| `mixed_chunks_r_le_13000.tsv` | census 2: the 13 chunks of `1 ≤ r ≤ 13,000` (run during the integration, same program) |
| `wk_chunks.tsv`, `wk_summary.tsv` | census 3: the 480 chunks, one line per chain |
| `wk_chunks_r_le_10000.tsv` | census 3: the 30 chunks of `1 ≤ r ≤ 10,000` for `k = 617, 2857, 5233` (run during the integration, same program) |
| `check_window.py`, `check_window.txt` | the window rerun and its output |
| `SHA256SUMS` | the committed outputs |

Not committed (bulky; in the research record on the owner's Mac): the 480 + 119 + 65 chunk logs, from which every
table here was rebuilt (`CLASS_CENSUS.md` §6), and the joint and ρ outputs of the reviews.

## Reviews

Separate AI reviews, not peer review: [rev_fc](../../../../reviews/review_rev_fc.md),
[rev_census](../../../../reviews/review_rev_census.md), [rev_b9](../../../../reviews/review_rev_b9.md),
[rev_rho](../../../../reviews/review_rev_rho.md), [rev_pi1](../../../../reviews/review_rev_pi1.md),
[rev_mix2](../../../../reviews/review_rev_mix2.md); programs in `reviews/checks/rev_fc/` and the like. What each judged:
`CLASS_CENSUS.md` §5.
