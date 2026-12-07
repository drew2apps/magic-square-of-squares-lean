Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1. Not checked by a person.

# `reviews/checks/revp/`: the programs of the review REV-P

REV-P is the separate hostile AI review of Theorems P, P′, P″ (forced class) (a positive proportion of tier-A partner
classes carry no magic square; `experiments/fibre_arithmetic_and_selmer/forced_class/positive_proportion/THEOREM_P.md`);
its report is [../../review_revp.md](../../review_revp.md). What it checks is in LEDGER.md, section "The forced Cassels–Tate class" (tiers C and D by the owner's decision of 7 December 2026).
These are the reviewer's programs and small outputs, unchanged apart from a two-line provenance
header on each program. No CI job runs them.

| File | What (report section) |
|---|---|
| `count.c` | an independent count of tier-A partner classes ordered by `N` (the 34 class tables, cond8, cond32, the primes ≡ 5 (mod 8), `IsMSS.edge_norm`'s P5 clause re-typed from `gen_census1000.py`), with the shares of the three sign laws; with `both`, the tests on both members (partner invariance). Usage `count X modp_classes.txt out.txt [nthreads] [both]` after `gcc -O2 -pthread count.c -o count -lm` (§1) |
| `fast_1e8.txt`, `both_1e8.txt` | its output at `X = 10⁸` (one line per tier-A class), without and with the test on both members |
| `run_1e11.log` | the summary line of the run at `X = 10¹¹`: 19,634,875,099 pairs scanned, 0 member disagreements, 7,242,429 tier-A classes (N square included) (§1.7) |
| `laws_check.py`, `laws_check2.py`; `laws_check*.tsv`, `laws_check*.log` | a third-program check of the three sign laws with REV-B's own pairing code (`../revb/cas.py`, passed as the first argument) on tier-A classes from `fast_1e8.txt`: 32 + 107 + 850 classes, the laws close exactly the sets Theorem P counts (§1.5, §1.6) |

Not committed (over 1 MB): `fast_1e9.txt` (sha256 `1e72b8b452fd7920ba2eaa573aa0803d3869ee7393e38015a8190f5fc0084cd7`),
`fast_1e10.txt` (`0ce77c19ac53cfa36f84013b0661a4c16b94788689e67cea9b4a372389d0b054`) and `fast_1e11.txt`
(`2e788411da34c671182ebd76ff726323244fdbb5e2fc6ca9ac2491de77077137`, 300 MB), the same program at `X = 10⁹, 10¹⁰, 10¹¹`;
`count` regenerates them.

## The command behind each output (INT31b, release 0.9.1, after the referee REF091's item 19)

The report does not record its commands. Below: the command where the referee REF091 reran it (arguments taken from the report; [../../review_ref091.md](../../review_ref091.md), section "Reproducibility"), or the script's usage with the arguments that the file names and logs show, and "not recorded" for the rest. Run each from this folder with `python3 -I -B`; `<repo>` is the repository root.

| Output | Command | Status |
|---|---|---|
| `fast_1e8.txt`, `both_1e8.txt` | `gcc -O2 -o count count.c -lpthread -lm`, then `./count 100000000 <repo>/scripts/census/g1_full/modp_classes.txt fast_1e8.txt NTHREADS` (and `... both_1e8.txt NTHREADS both`) | rerun by REF091 with NTHREADS = 2: the same 9,208 lines (their order depends on the threads), 0 member disagreements; `fast_1e8.txt` again by INT31b (compiled with this command): the same lines |
| `run_1e11.log` | the summary line of `./count 100000000000 ... fast_1e11.txt NTHREADS` (NTHREADS not recorded) | not rerun; `fast_1e9.txt` to `fast_1e11.txt` not committed (their sha256 above) |
| `laws_check.tsv`, `laws_check.log` | `laws_check.py ../revb CLASSES laws_check.tsv SEED > laws_check.log` (CLASSES drawn from `fast_1e8.txt`; SEED not recorded) | not rerun (over 10 minutes) |
| `laws_check2.tsv`, `laws_check2.log`; `laws_check3.tsv`, `laws_check3.log` | `laws_check2.py ../revb CLASSES OUT SEED NMINUS NOTHER` (arguments not recorded) | not rerun (over 10 minutes) |
