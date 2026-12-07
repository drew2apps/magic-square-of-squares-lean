Written with Claude (an AI model) for this project (agent I25, the integrator of release 0.8.5). 4 December 2026 (UTC).

# The 1977-line run: G1E's per-line certificate on the 1977 lines of the pencil (tier D, a cross-check)

The round-23 long-running session (an AI session, 3–4 December 2026; its notes: [ROUND23_LR_NOTES.md](ROUND23_LR_NOTES.md))
ran G1E's per-line certificate `line_cert.py` (Lemma LC, `../G1E.md` §4) on the 1977 lines `y = c(x − 2) + 5` of
`../lines_1977.txt`, as `../RUN_1977.md` planned: **all 1977 lines CERTIFIED**, every one with the same
multiplicities at the 13 special points (`2809 ×4, 2539 ×4, 2565, 295, 5, 5; 2922`, sum 27184 = `D_p`), no non-special
root anywhere. It also ran cross-checks at another prime and with other combinations of minors (20 slopes), REF17's
own program on 10 slopes, and **L3**, its own re-implementation of the certificate, written from the prose before it
read G1E's code, on 20 lines: equal to G1E's certificates on all 20.

**Tier D (computed / experimental), not counted; not a step of Theorem G1E.** Each certificate is an exact statement
about one rational line (exact lower bounds over ℤ; the gcd modulo `p = 67108763` used only as an upper bound,
`../G1E.md` §3, Lemma S). Theorem G1E is proved over the generic line of the pencil (route (a), `../G1E.md` §5); the
1977 lines give a second passage from lines to curves only **with G1-B** (every curve of genus 1 other than the 16 has
plane degree `d ≤ 152`, tier D, given Miyaoka's Remark G; `experiments/curves_on_the_surface/genus1_bound/`): a curve meets the 13 special
lines in at most `13 · 152 = 1976` points, so one of 1977 lines of the pencil meets it at a non-special point
(`../RUN_1977.md` §1). That passage does not use Lemma D or the 544 specialisations of route (a).

**What is independent and what is not.** The 1977 certificates were made with **G1E's own code, unchanged**: every
one records the same sha256 triple (tensor file `5f7b4a7c…ff0639f5`, `line_cert.py` `607f80df…`, `g1e_lib.py`
`81eedbe2…`), equal to the files in `..` (so they repeat G1E's program on new inputs; they do not check it). The
cross-checks at `p = 67108859`, seed 7 also use G1E's code. Only **L3** (`l3/`) and **REF17's program** (`ref17_*`;
REF17's `ref17_line.py` itself is not in this repository, only its outputs and the session's wrapper) are other
implementations. The conductor audited the certificates on 3 December (1977 files = `lines_1977.txt`, one hash
triple, one multiplicity pattern, `D_p = 27184` each; its script is not in the repository); `check_certs_1977.py`
below is the integrator's own tally.

## Files

| file | what |
|---|---|
| [ROUND23_LR_NOTES.md](ROUND23_LR_NOTES.md) | the session's notes: summary, L1 (the run), L3 (the re-implementation); L2 and L4 as an appendix note, for the record only (their data are not here) |
| `l1/certs_1977.tar.xz` | the 1977 certificates `certs_1977/pencil_c<c>.json` (one per line, as `line_cert.py` writes them), one xz archive (103 KB; 16 MB unpacked); sha256 `29d62ecdffdf0c94d083b08b18ba5c517c100197e12cace39e3e44b9a389c9d8` |
| `l1/certs_1977.sha256` | the sha256 of each of the 1977 files (`sha256sum -c` inside the unpacked folder) |
| `l1/collect_1977.txt` | G1E's collector on the 1977 certificates: `VERDICT: ALL 1977 LINES CERTIFIED` |
| `l1/run_1977_shard0.log` … `shard3.log`, `l1/ctrl.log` | the four shards' logs (one line per certified line, with its time); the pre-flight control (`controls_planted.py 7 3`: planted FAIL, null CERTIFIED) |
| `l1/crosschecks/` | `line_cert.py c (5 − 2c) --p 67108859 --seed 7` on 20 seeded slopes (`slopes20.txt`; `lc_*.json`, `lc_*.txt`), REF17's program on the first 10 (`ref17_c*.txt`, through the wrapper `ref17_on_slope.py`), the driver `run_xchk.sh` (the session's paths), the summary `XCHK_SUMMARY.txt` (`xchk_summary.py`) |
| `l3/l3_minors.py`, `l3/l3_cert.py`, `l3/t_res.py` | L3: minors, the certificate (mixed areas of Newton polygons at computed common roots; flint's bivariate resultant modulo `p`), a resultant test |
| `l3/out/` | L3's 20 certificates (`l3_c<c>.json`), `SELECTION.txt` (slope −2, 18 seeded slopes, slope 994), `l3_run.log` |
| `l3/l3_compare.py`, `l3/L3_COMPARISON.txt` | the comparison with G1E's certificates: 20 of 20 equal (13 lower bounds, sum, `D_p`, the mod-p orders, verdict) |
| `l3/L3_DIFFERENCES.md` | the differences of method between L3 and G1E (written after L3 had run) |
| `check_certs_1977.py` | (I25) a plain-Python tally of the archive against `lines_1977.txt`, the sha256 list and the repository's files, with five negative controls |

Every JSON and log here was written by the session's programs (G1E's for the certificates); none carries the
AI-written line itself, and none was read by a person. The session's bundle also held `README_AI_WRITTEN.txt` (the
same statement), L2's and L4's folders (not included, see the notes' appendix) and the unpacked certificates (in the
archive).

## How to rerun (from this folder)

    python3 -I -B check_certs_1977.py              # 1977 files, one pattern, one triple = the repository's files: ALL CHECKS PASS (< 1 s)
    python3 -I -B check_certs_1977.py --negative   # 5 of 5 controls caught
    T=$(mktemp -d); tar -xJf l1/certs_1977.tar.xz -C $T; (cd $T/certs_1977 && sha256sum -c --quiet $OLDPWD/l1/certs_1977.sha256)
    (cd .. && $PY -I -B g1e_run.py collect_pencil.py 1977 $T/certs_1977 --expect-sha)   # = l1/collect_1977.txt but its last four lines (the shell's `time`)
    python3 -I -B l3/l3_compare.py l3/out $T/certs_1977 | diff - l3/L3_COMPARISON.txt
    $PY -I -B l3/l3_cert.py ../../round17/round17_tensor_scan/new24_exact.json $T 89   # one line by L3, about 4 min
    (cd .. && $PY -I -B g1e_run.py line_cert.py 92 -179 --p 67108859 --seed 7)   # one cross-check line, 30 s

(`PY` a Python 3 with python-flint 0.9 and numpy.) Done for this release, in a scratch directory: all of these;
results in `../i25_rerun.txt`. The full run (`run_pencil.py run 1977 …`) takes about 18 CPU-hours and was not
repeated.

## What a rerun does not show

The tally and the collector check that the certificates are complete, consistent and made by the files of this
repository; they recompute nothing. A rerun of `line_cert.py` on a line repeats G1E's program. Agreement with L3 and
REF17's program on 20 and 10 lines is agreement of independent programs, not a proof that either is right. The
counting argument of `../RUN_1977.md` §1 needs G1-B, which rests on Miyaoka's Remark G (read by no person).
