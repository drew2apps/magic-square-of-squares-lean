Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1. Not checked by a person.

# `reviews/checks/revb/`: the programs of the review REV-B

REV-B is the separate hostile AI review of Theorem B and its inputs (Theorem 1, Part A, Part C, Corollaries 1–3,
Theorem B′ as a conditional statement, the tangent lemma) of the forced-class research of 5–6 December 2026; its report
is [../../review_revb.md](../../review_revb.md). What it checks is in LEDGER.md, section "The forced Cassels–Tate class" (tiers C and D by the owner's decision of 7 December 2026;
folder `experiments/fibre_arithmetic_and_selmer/forced_class/`). These are the reviewer's programs and outputs,
changed only in their paths and a two-line provenance header: the reviewer's scratch folder (`sys.path` and one input file of `check6i.py`) is now the
script's own folder. The arXiv sources it opened (its `arxiv/` folder) are not committed. No CI job runs them.

| File | What (report section) | Needs |
|---|---|---|
| `tangent_lemma.py`, `tangent_lemma.out` | the tangent lemma by exact rational-function identities on a generic point of the family: which cone tangent goes with which 2-torsion point (§1); rerun by INT31: output identical | sympy |
| `cas.py` | REV-B's own Cassels-pairing code, written before it read `DFull` or `cassels_own.py` (§2) | cypari2 |
| `props.py`, `props_seed7.out` | the pairing's own properties with the right and two wrong assignments (229 pairings; §2) | cypari2 |
| `family.py`, `fam_s11.tsv`, `fam_s12.tsv`, `fam_s11.log`, `fam_s12.log`, `fam_all.tsv`, `fam_test.tsv`, `t0.py` | 320 ratios of the family F: `c`, `s0` locally soluble, `⟨c, s0⟩ = (−1)^{s/4}` on 320 of 320 (§2a) | cypari2 |
| `other.py`, `other_s21.tsv`, `other_s21.log` | other ratios (opposite parity, group E, controls): 623 pairings, Theorem B′ on 28 of 28 (§2a) | cypari2 |
| `cmp_prog.py`, `cmp_fam.tsv`, `cmp_other.tsv`, `cmp_fam.log`, `cmp_other.log`, `cmp_test.tsv` | REV-B's values against the repository's `DFull` and round 27's `cassels_own.py`: 320 of 320 and 623 of 623 agree (§2b). Usage `python3 -I -B cmp_prog.py <repo> <programs> fam|other in.tsv out.tsv PART NPARTS`, `<programs>` = `experiments/fibre_arithmetic_and_selmer/forced_class/programs` | cypari2 |
| `pari_sha.py`, `pari_sha_81_161.out`, `pari_sha_161_221.out`, `pari_bsd.py`, `pari_bsd2.py` | PARI's `ellrank` Sha bound on 925 family ratios, and analytic orders of Sha (BSD-conditional) on eight curves: no conflict with Theorem B (§2c) | cypari2 |
| `thm1_check.py` | Theorem 1 with its own local-point search, 362 random ratios (§2c) | — |
| `cor3_check.py` | Corollary 3: the 484 classes, the 155-digit prime (PARI ECPP certificate), the 31 census pairs in F and 443 family members (§3.4) | cypari2 |
| `census_e.py` | the census pairs of group E (933 : 331, 879 : 697) with its own code (§3.5) | cypari2 |
| `check6i.py` | the replacement text 5.1 (inert primes): `L` a q-adic unit at 10,188 of 10,188 local points (§3) | cypari2 |

## The command behind each output (INT31b, release 0.9.1, after the referee REF091's item 19)

The report does not record its commands. Below: the command where the referee REF091 reran it (arguments taken from the report; [../../review_ref091.md](../../review_ref091.md), section "Reproducibility"), or the script's usage with the arguments that the file names and logs show, and "not recorded" for the rest. Run each from this folder with `python3 -I -B`; `<repo>` is the repository root.

| Output | Command | Status |
|---|---|---|
| `tangent_lemma.out` | `tangent_lemma.py > tangent_lemma.out` | rerun by INT31 and REF091: identical |
| `props_seed7.out` | `props.py 7 12 120 > props_seed7.out` | rerun by REF091: identical |
| `fam_s11.tsv`, `fam_s11.log`; `fam_s12.tsv`, `fam_s12.log` | `family.py 11 160 fam_s11.tsv > fam_s11.log`; `family.py 12 160 fam_s12.tsv > fam_s12.log` (seed from the name, count from the log) | not rerun |
| `fam_all.tsv`, `fam_test.tsv` | the two family files joined (how, not recorded); a five-row test run of `family.py` (arguments not recorded) | — |
| `other_s21.tsv`, `other_s21.log` | `other.py 21 PER other_s21.tsv > other_s21.log` (seed from the name; PER not recorded: the log's groups have 60, 60, 6 and 6 ratios) | not rerun |
| `cmp_fam.*`, `cmp_other.*`, `cmp_test.tsv` | `cmp_prog.py` as in the table above (PART and NPARTS not recorded) | not rerun (over 10 minutes) |
| `pari_sha_81_161.out`, `pari_sha_161_221.out` | `pari_sha.py 81 161 > pari_sha_81_161.out`; `pari_sha.py 161 221 > pari_sha_161_221.out` (from the names) | not rerun (over 10 minutes) |
| `pari_bsd.py`, `pari_bsd2.py` | no committed output (the eight curves are in the report, §2c): `pari_bsd.py MMAX NMAX`, `pari_bsd2.py t ...` (arguments not recorded) | — |
| `thm1_check.py` | prints to the terminal: `thm1_check.py 31 362 3000` | rerun by REF091: 362 of 362 |
| `cor3_check.py` | prints to the terminal: `cor3_check.py <repo>` | rerun by REF091: 484 classes, `q` of 155 digits, PARI `isprime` 1, `primecert` valid (21 steps), 443 members, 0 failures |
| `census_e.py`, `t0.py` | print to the terminal; no arguments | rerun by REF091 |
| `check6i.py` | prints to the terminal; no arguments (reads `fam_s11.tsv` from this folder) | not rerun |
| `cas.py` | a library, imported by the others | — |
