Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# H1: hardening of the genus-1 classification G1E (tier C as parts of G1E's proof)

H1 (an AI agent, 2–4 December 2026) re-derived and re-implemented the one cited step of G1E, the regularity P1 of the
nine tensors; proved P5 (the curves over the 13 special lines) and the 128 conics from first principles, so that G1E
no longer uses the M3-12 paper; replaced or confirmed every theorem G1E quotes (Matsumura Thm 14.10 for the fact
Lemma E uses, with a self-contained proof (E')); and wrote a deliberately simple plain-Python checker of the
lower-bound side of Lemma GL. Its verdicts: P1 holds; P5 holds, now self-contained; the citations are fixed; the
checker agrees with G1E. **Tier**: H1's written parts (Lemma 1.1, Proposition 1.2, Lemma 2.0, Proposition 2.2, §2.4, (E′), (R′), (S′)) are tier C as parts of G1E's proof since the separate review REV25-A (`reviews/review_rev25a.md`) found them to hold; its computations are exact scripts. H1 itself is not a hostile review, and nothing here was read by a person. Start with
[H1.md](H1.md) §0; its §5 is the updated dependency table of Theorem G1E and the list of what a person must read.
The four last slopes of the 66-slope sample (part B) were run by the conductor on 4 December with H1's unchanged
script after H1 was stopped (H1.md §4.1).

Integrated into release 0.8.5 by I25: H1's two nits for `G1E.md` (the sha256 abbreviation; the Lemma E sentence) are
applied there (`G1E.md` §15). H1's other replacement texts for `G1E.md` (§1.5, §2.6, §3) were not applied: `G1E.md`
stays as REFG1E reviewed it, and this folder states the changes.

## Files

| file | what |
|---|---|
| [H1.md](H1.md) | the report: P1 (§1: Lemma 1.1, the resolution; Proposition 1.2, the regularity criterion; the method; results; controls), P5 and the conics (§2), the quoted theorems (§3, with (E'), (R'), (S')), the simple checker (§4), the updated dependency table (§5) |
| `p1/p1lib.py`, `p1/p1_run.py` | P1: the method (test vectors on explicit cover coordinates in random charts, exact `z`-adic orders over `ℚ(s)`) and the run (restartable) |
| `p1/p1_results.jsonl`, `p1/p1_run.log` | the 18 orders of each tensor and chart seed (`pp_1..pp_9` with two chart seeds, `mm_1..mm_3`, the controls) |
| `p1/make_omegas.py`, `p1/omegas.json` | `ω₄` and `ω₃²` in the chart (controls) |
| `p1/t_basic.py`, `p1/dbg_inf.py`, `p1/dbg2.py` | hand controls; the hunt for the chart-cache bug that the two chart seeds caught (H1.md §1.4) |
| `p4/simple_check.py` | plain Python (no flint, Sage, numpy, sympy): part A (G1E's 544 stored specialisations re-checked), part B (full recomputation from the tensor file at one slope), part D (Lemma D's arithmetic) |
| `p4/run_slopes.py`, `p4/B_slopes/` (66 JSON), `p4/run_slopes_sample.log` | part B at 66 slopes (the reference, the 8 largest `\|c\|`, a seeded sample) |
| `p4/AD.log`, `p4/AD_all.log`, `p4/B.log`, `p4/B_ref_c-2.json` | parts A and D (68-slope sample; all 544), part B at `c* = −2` |
| `p5/p5_genera.py`, `p5/p5_genera.txt`, `p5/p5_genera.json` | P5 recounted (rank two ways), the 128 conics checked on a parametrisation, comparison with G1E's `special_lines.txt` [0.9.0: the brute-force rank now takes `kern.bit_length() - 1` after asserting that `kern` is a power of 2, instead of a rounded floating-point `log2` (the final review); both outputs are byte-identical before and after] |
| `p5/p5_singular.py`, `p5/run_singular.sh`, `p5/p5_singular.txt` | the genera by Singular's `genus` on explicit models (9 of 13 lines within 300 s) |

JSON files and logs cannot carry the AI-written line; they were written by H1's programs. Left out of H1's folder:
its `.git`, Python caches, `p1/t_time.py` (a timing probe), `p5/t_sing.py` and `p5/t_sing.sage.py` (probes of
Singular's interface); none is cited by H1.md.

Changed by I25 (each line marked `# I25`): the absolute paths of the conductor's machine in `p1/p1_run.py` (the
tensor file), `p4/simple_check.py` (the tensor file and G1E's `gen_spec/`) and `p5/p5_genera.py` (G1E's
`special_lines.txt`) now point to the repository's copies
(`experiments/curves_on_the_surface/round17/round17_tensor_scan/new24_exact.json`, `../gen_spec/`, `../special_lines.txt`).
Nothing else was changed.

## How to rerun

The scripts write their outputs into the current directory (`p1_results.jsonl`, `p5_genera.json`, `B_ref_c-2.json`),
so run them from a scratch directory. With `H` this folder, `PY` a Python 3 with python-flint:

    cd "$(mktemp -d)"
    python3 -I -B $H/p5/p5_genera.py | diff - $H/p5/p5_genera.txt           # P5, under 1 s
    python3 -I -B $H/p4/simple_check.py A D all > ad.log                      # parts A, D on all 544: 1 s
    diff <(sed 's/^\[ *[0-9]*s\] //' ad.log) <(sed 's/^\[ *[0-9]*s\] //' $H/p4/AD_all.log)
    python3 -I -B $H/p4/simple_check.py B > b.log; cmp B_ref_c-2.json $H/p4/B_ref_c-2.json   # part B, 41 s
    cp $H/p1/omegas.json . && grep -v '"pp_5", "seed": 2' $H/p1/p1_results.jsonl > p1_results.jsonl
    $PY -I -B $H/p1/p1_run.py         # recomputes only the missing entry (pp_5, chart seed 2), about 2 min

Done for this release (I25, 4 December 2026, in a scratch directory, the tree's scripts): `p5_genera.py`: output and
JSON identical; parts A and D on all 544: log identical but times; part B at `c* = −2`: log identical but times, JSON
byte-identical (41 s); P1 for `pp_5` with chart seed 2, recomputed (123 s): equal to the stored entry but the time (`../i25_rerun.txt`). Not rerun: P1 for all
tensors (about 45 minutes), part B at the 66 slopes (about 2 hours), `p5_singular.py` (Sage).
