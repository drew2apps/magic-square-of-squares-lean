# Independent programs of review REV25-A

Written by an AI model (I25, the integrator of release 0.8.5) on 4 December 2026; not read by a person. Every other
file in this folder was written by REV25-A, a separate AI agent that reviewed G1E for 0.8.5 (`reviews/review_rev25a.md`),
or by its programs, and starts with that line; they are copied here unchanged from REV25-A's working folder, as its
recommendation F9 asks, except one header line added at integration to `spec544.log` (marked there). Not copied:
REV25-A's `certs_x/` (copies of the 1977 certificates, which are in `../run_1977/l1/certs_1977.tar.xz`), its report
snapshot (the review is `reviews/review_rev25a.md`) and `logline.sh` (a helper that wrote to that report).

REV25-A wrote these programs from the prose of `G1E.md` and `h1/H1.md` without reading the code of G1E, H1, REFG1E or
L3 (its log, `reviews/review_rev25a.md`, 14:42 to 14:59). They import nothing from the folder above; keep it so.

| program | what it recomputes | outputs here |
| --- | --- | --- |
| `rv_lower.py` | the 13 lower bounds of Lemma LC on one line `y = c1 x + c0` and Lemma D's degree data, from the tensor file (python-flint `fmpq_poly`); at `c* = −2` (`y = −2x + 9`) the sum is 27184 | `out_c-2.json`, `out_c101.json`, `out_c-3001.json`, `log_c101.txt`, `log_c-3001.txt`; `mv_7_3.txt` (= `p6vals.txt`, the same file twice): `M_0, M_1, M_2` at `(x, u) = (3/7, 11/13)` on `y = 7x + 3` |
| `rv_modp.py` | the upper side of Lemma LC / Lemma GL: the minors modulo `p`, the resultants `R_0j` by flint's `nmod_mpoly.resultant` (not G1E's evaluation and interpolation), the gcd degree `D_p`; at `c* = −2`, `p = 67108763`: `D_p = 27184`, non-special part of degree 0 | `log_modp_c-2.txt` |
| `rv_p1.py` | P1, regularity of `pp_1 … pp_9` on `Ṽ`, by the criterion of H1 Prop. 1.2 with its own charts (`--control` divides by `x³ − x`, `--perturb` uses REFG1E's perturbation) | `p1_run.log`: value 0 at all 18 divisor classes for all nine tensors; the control and the perturbation fail where predicted |
| `rv_p5.py` | P5 (H1 Prop. 2.2): forms, branch points, rank over F₂, components and genus over each of the 13 special lines and two control lines; plain Python | none stored (prints 15 lines, the same as `../special_lines.txt`) |
| `rv_batch.py` | the lower side at all 544 specialisations of G1E (`../gen_spec/`), compared with G1E's stored data and with the `c* = −2` reference region of `out_c-2.json` | `spec544/`: 544 JSON files, slopes of index 0 to 543 of `../lines_1977.txt`, 5430 points compared, 0 different, 0 outside the region; `spec544.log` |
| `cmp_spec.py` | compares one `out_c<c>.json` with `../gen_spec/spec_c<c>.json` (contents and Newton chains of the three minors at every point) | none |
| `tally_1977.py` | its own tally of the 1977 certificates (independent of `../check_certs_1977.py` and `../collect_pencil.py`) | none |
| `pert/` | kill test of `rv_lower.py` and `rv_modp.py` on REFG1E's perturbed tensor file (`pp_5`, `Q_7`, coefficient of `x³y⁵` plus 1) on `y = 7x + 3` | `pp5_Q7_x3y5.json` (the perturbed tensor file), `out_7_3_pert.json`, `log_lower.txt` (sum 22956), `log_modp.txt` (`D_p = 23242`): not certified, as it must be |

## Rerun

From the root of the repository. The only variable is `PY`, a Python 3 with python-flint 0.9 (REV25-A and I25 used
0.9.0); `rv_p5.py`, `cmp_spec.py` and `tally_1977.py` need plain Python only.

One cheap check (under 1 s), compared by eye with `experiments/curves_on_the_surface/genus1_classification/special_lines.txt`:

    python3 -I experiments/curves_on_the_surface/genus1_classification/independent/rv_p5.py

The others, with REV25-A's timings:

    $PY -I experiments/curves_on_the_surface/genus1_classification/independent/rv_lower.py experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json -2 9 OUT.json
        # about 10 s; OUT.json equals out_c-2.json
    $PY -I experiments/curves_on_the_surface/genus1_classification/independent/rv_modp.py experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json -2 9
        # 2 to 3 min
    $PY -I experiments/curves_on_the_surface/genus1_classification/independent/rv_p1.py experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json
        # about 30 s; add --control or --perturb for the controls
    python3 -I experiments/curves_on_the_surface/genus1_classification/independent/tally_1977.py UNPACKED_CERTS_1977 experiments/curves_on_the_surface/genus1_classification
        # under 1 s; UNPACKED_CERTS_1977 = the folder unpacked from run_1977/l1/certs_1977.tar.xz
    $PY -I experiments/curves_on_the_surface/genus1_classification/independent/rv_batch.py experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json experiments/curves_on_the_surface/genus1_classification/lines_1977.txt experiments/curves_on_the_surface/genus1_classification/gen_spec OUTDIR 0 544
        # about 3 CPU-hours

Rerun at integration (4 December 2026, python-flint 0.9.0): `rv_p5.py` printed the 15 lines of the table in
`../special_lines.txt` (genus 17, 5, 1, 0, 5; controls 321 and 129); `rv_lower.py` on `-2 9` gave the sum 27184 in 12 s,
and its output equals `out_c-2.json` in every key. The others were not rerun.
