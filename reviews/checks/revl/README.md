Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1. Not checked by a person.

# `reviews/checks/revl/`: the programs of the review REV-L

REV-L is the separate hostile AI review of the sign laws and structural claims of the forced-class research
(`experiments/fibre_arithmetic_and_selmer/forced_class/`): Corollary 4 (forced class), the partner swap, Theorem B′
without hypothesis, Theorem OP, Lemma F1, Theorems R and S, and round 33's negative claims. Its report is
[../../review_revl.md](../../review_revl.md). What it checks is in LEDGER.md, section "The forced Cassels–Tate class" (tiers C and D by the owner's decision of 7 December 2026).
These are the reviewer's programs and outputs (every file under 1 MB; nothing larger existed), changed only by
a two-line provenance header on each program and, in six of them, the path of REV-B's `cas.py`, now `../revb`. No CI job
runs them. They need cypari2 (PARI) and sympy.

| Files | What (report item) |
|---|---|
| `swap_identities.py`, `.out` | the partner identities `ff0(R,S,t) = ffL(m,n,τ)/(4(τ−1)²)` etc., exact (sympy) (item 2) |
| `swap_numeric.py`, `swap_60.jsonl`, `.log` | `E_08` ↔ `E_LU` isomorphisms, `E′` ↔ `E″` 2-isogenies (PARI `ellisomat`) and controls on 60 classes; `Jac(C_LU) ~ E″²` by characteristic polynomials (item 2) |
| `laws.py`, `summarize_laws.py`, `laws_summary.txt`; `bp_*`, `bpx_*`, `op_*`, `op2_40.jsonl` | Lemma A′ and Theorem B′ (255 ratios), the control without (E2) (80), Theorem OP: O1, O3 and the sign (410 ratios, 347 pairings), with REV-B's pairing code (items 3, 4) |
| `pari_sha.py`, `sha_*.jsonl`, `.log` | PARI's Sha bound `s ≥ 2` wherever a law gives −1 (213 of 213) |
| `f1_check.py`, `.jsonl`, `.out` | Lemma F1: torsion and `c ∉ δ(E′[2])` on 200 curves (item 5) |
| `sdelta.py`, `summarize_sdelta.py`, `sd_multi_R*.jsonl`, `sdR_neg.jsonl`, `sdS_1e3/4/5.jsonl`, `sdS.log` | Theorem R with Lemma H's point (82 of 82), Proposition R3 (1,454 cases), Theorem S's shares (0.3%, 2.0%, 1.5%) (item 6) |
| `r2_fixed_d*.py`, `r2_fixed_d*.jsonl`, `.out` | `⟨c, s_δ⟩·(2/δ)₄` constant on all classes of each of 8 two-prime `d` (128 pairings) (item 6, addendum) |
| `r33_points.py`, `.out`; `r33_kappa_local.py`, `.jsonl`, `.out` | round 33: explicit rational points realising the forced classes at `p = 233, 281`; the local criterion of `κ` on `J` (480 of 480) (item 7) |

## The command behind each output (INT31b, release 0.9.1, after the referee REF091's item 19)

The report does not record its commands. Below: the command where the referee REF091 reran it (arguments taken from the report; [../../review_ref091.md](../../review_ref091.md), section "Reproducibility"), or the script's usage with the arguments that the file names and logs show, and "not recorded" for the rest. Run each from this folder with `python3 -I -B`; `<repo>` is the repository root.

| Output | Command | Status |
|---|---|---|
| `swap_identities.out` | `swap_identities.py > swap_identities.out` | rerun by REF091: identical |
| `swap_60.jsonl`, `swap_60.log` | `swap_numeric.py SEED 60 swap_60.jsonl > swap_60.log` (SEED not recorded) | not rerun |
| `op_70.jsonl` (`.log`), `op_300.jsonl`, `op2_40.jsonl`, `bp_55.jsonl` (`.log`), `bp_200.jsonl`, `bpx_20.jsonl` (`.log`), `bpx_60.jsonl` | `laws.py GROUP SEED COUNT OUT [MMAX]` with GROUP (OP, OP2, BP, BPX) and COUNT in the file name; SEED and MMAX not recorded | not rerun (over 10 minutes) |
| `op_300_neg.jsonl`, `bp_200_neg.jsonl` | not recorded (the controls of the report's item 3) | — |
| `laws_summary.txt` | `summarize_laws.py op_70 op_300 op2_40 bp_55 bp_200 bpx_20 bpx_60 > laws_summary.txt` | rerun by REF091: identical |
| `sha_small.jsonl`, `sha_sdR.jsonl`, `sha_neg_big.jsonl` (`.log`) | `pari_sha.py OUT MMAX in.jsonl ...` (inputs and MMAX not recorded) | not rerun |
| `f1_check.jsonl`, `f1_check.out` | `f1_check.py 51 100 f1_check.jsonl > f1_check.out` | rerun by REF091: identical |
| `sd_multi_R.jsonl`, `sd_multi_R2.jsonl` (`.log`), `sdR_neg.jsonl`, `sdS_1e3.jsonl`, `sdS_1e4.jsonl`, `sdS_1e5.jsonl`, `sdS.log` | `sdelta.py SEED LO HI COUNT OUT [R]` (arguments not recorded); `summarize_sdelta.py FILE ...` prints the shares | not rerun |
| `r2_fixed_d.jsonl`, `r2_fixed_d_b.jsonl` (`.out`), `r2_fixed_d_c.jsonl` (`.out`), `r2_fixed_d_full.jsonl` (`.out`) | `r2_fixed_d.py SEED OUT` (likewise `_b`, `_c`; SEED not recorded); how the `_full` files were made, not recorded | not rerun |
| `r33_points.out` | `r33_points.py > r33_points.out` | rerun by REF091: identical |
| `r33_kappa_local.jsonl`, `r33_kappa_local.out` | `r33_kappa_local.py 7 60 r33_kappa_local.jsonl > r33_kappa_local.out` | rerun by REF091: identical |
