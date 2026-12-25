# Reproducing and checking a copy

For a reader who wants to rerun things, possibly on a machine without network access. `LEDGER.md` says what each result rests on; this page says how to rerun it. The three levels below are the summary; the sections after them are the detailed reference.

## Three levels

| level | what it checks | needs | time |
|---|---|---|---|
| **Quick** | the files are the committed ones; the census counts and the README's counts, the tiers of the results in its list and every link, against their sources; the census table and the theorem lists regenerated; the 1977 line certificates of G1E's cross-check | Python 3 only | under a minute |
| **Lean** | every proof of both Lean projects, and the axioms of every theorem | Lean (elan), network for Mathlib's cache, 12–16 GB of memory | about 45 minutes, plus 3–4 hours for the 60 census rows of 0.9.1 (`lean_rank/LeanRank/QF78/`) |
| **Full** | everything CI reruns: the three Lean jobs (`build`, `rank`, `qf78`), the census computations, the experiments (`ci.yml` in full, `research.yml` and `qf78.yml`) | GitHub's runners, or a Linux machine with the packages of `requirements.txt` | about 3–6 hours on GitHub (jobs in parallel; `qf78`'s part `large` is the longest, not yet measured on GitHub); about 9–10 hours of runner time in all without `qf78`, whose own time on GitHub is not yet measured |

### Quick (under a minute, Python 3, no packages)

```
bash scripts/checks/quick.sh
```

It runs `verify_manifest.py` (section 1), `check_counts.py` (the census counts stated in the text, against the Lean lists
and data files), `census_table.py` (regenerates `docs/CENSUS_TABLE.md` and compares it byte for byte), `check_tiers.py`
(the tiers of the results in its list, as stated in the front documents and the topic and item READMEs, against
`LEDGER.md`), `check_readme_numbers.py` (the other counts of `README.md` and, since 0.9.1, of the pages its long sections moved to:
`docs/LEAN_RESULTS.md`, `docs/RESULTS_INDEX.md` and three topic READMEs, against the files they come from),
`check_links.py`, `check_pins.py` (the Python pins), `check_sums.py` (every folder checksum list),
`lean_theorems.py --check` (the theorem lists against the Lean sources) and `find_result.py --selftest`, and the tally of
the 1977 certificates (`check_certs_1977.py` with its planted faults). Each prints one line; the script ends with
`quick: ALL OK`. A few more checks need one package (`pip install -c requirements.txt sympy`, seconds each):
`scripts/census/g1_full/closing_curves_192.py` (every closing curve of the 192 closures that were computation-only in release 0.9.0 rebuilt from
`(m, n)`) and `experiments/census/second_programs/check_second_program.py`.

### Lean (both projects)

| project | command, from the repository root | time | memory |
|---|---|---|---|
| main library `MagicSquareOfSquares/` (Lean v4.33.1) | `lake exe cache get && lake build` | about 20 minutes with Mathlib's cache | about 10 GB |
| its axiom audit | `lake env lean scripts/checks/Audit.lean` (ends with `AUDIT OK`) | a few minutes | as above |
| `lean_rank/` (Lean v4.36.0, Mathlib v4.36.0, M. Stoll's `EllipticCurves`) without the 60 census rows of 0.9.1 | `(cd lean_rank && lake exe cache get && LEAN_NUM_THREADS=2 lake build MagicSquareOfSquares $(find LeanRank -name '*.lean' -not -path 'LeanRank/QF78/*' \| sed 's#\.lean$##; s#/#.#g'))` (the target list of CI's `rank` job) | 15–25 minutes (`EllipticCurves` compiles from source) | about 11 GB with two threads, 13 GB with four (section 4a) |
| the 60 census rows of 0.9.1 (`lean_rank/LeanRank/QF78/`, 320 modules) | `(cd lean_rank && LEAN_NUM_THREADS=3 lake build LeanRank.QF78.Census LeanRank.QF78.Controls)`, then the three forge files as in `.github/workflows/qf78.yml` | about 11 h of module time; 3–4 h with three or four processes on the owner's computer (`qf78.yml`'s header); a plain `lake build` in `lean_rank/` builds these too | not measured; every module built in a 10 GiB VM |
| the census closures and the capstone from source, no cache but Mathlib's | `bash scripts/checks/verify_targets.sh` | about 25 minutes on GitHub's runner | about 11 GB, 9 GB of disk (`docs/VERIFIED_BUILD.md` §6) |

The two projects hold 10530 Lean theorems (`theorem` and `lemma` declarations: 1579 in `MagicSquareOfSquares/`, 8951 in `lean_rank/LeanRank/`), counted by `python3 scripts/tools/lean_theorems.py --count`; this is the theorem count used in every document, and CI checks it. Other numbers in older records count other things: `scripts/checks/declared_theorems.txt` (1573) counts the lines that begin with `theorem ` or `private theorem ` in the main library (no `lemma`, no `@[simp] theorem`); the axiom audit's "2876 theorems (including auxiliary ones)" (2835 until 0.9.2) counts every declaration it visits, auxiliary ones included; a build's number of `#print axioms` lines counts the theorems it prints; a count given with a date or a CI run (2827, 1597, …) is that of its date.

`lean_rank/` prints a `#print axioms` line for each theorem it lists; CI checks that every one answers with the three
standard axioms (`propext`, `Classical.choice`, `Quot.sound`). On a machine with less memory, set
`LEAN_NUM_THREADS=1` and expect a slower build; a build stopped by the operating system for lack of memory is not a
failed proof.

### Full (CI)

The executable specification is `.github/workflows/ci.yml` (tiers A and B) and `.github/workflows/research.yml`
(tiers C and D). Section 4 lists every job, what it guards and its time. To run them on GitHub: Actions, "Run
workflow", for each of the two (or push a commit whose message contains `[full ci]`, which runs the long jobs of
`ci.yml`). To run a job by hand: install `requirements.txt`, `export GITHUB_WORKSPACE=$PWD`, and run the commands of its
`run:` blocks from the repository root; each job ends by comparing its outputs with the committed files.

### Memory: the programs that need more than 4 GB

Some PARI programs allocate a PARI stack of 3–6 GB, or start PARI threads with large stacks. **Under a memory limit of
4 GB they stop with `PariError: not enough memory`, or hang without using the CPU. That is a memory failure, not a
wrong result**: the same programs fail in the same way on the tree before the restructure under that limit, and passed on
GitHub's runners (16 GB) for earlier releases. Give them 8 GB or more:

| program | run by |
|---|---|
| `reviews/checks/z13/rerun_z13.py` | `research.yml`, job `research` |
| `reviews/checks/z15/z15_rankbound.py` | `research.yml`, job `research` |
| `experiments/local_laws_and_pairings/pairing_conjecture/family_verify.py` | `research.yml`, job `research` |
| `experiments/seven_squares/seven_cyclotomic/pinch_control.py` | `research.yml`, job `research16` |
| `experiments/seven_squares/seven_goal_eliminations/elim_control.py` | `research.yml`, job `research16` |
| `reviews/checks/z48/z48_lp_ranks.py` | `research.yml`, job `research16` |
| `reviews/checks/z50/z50_constants.py 11` | `research.yml`, job `research16` |
| `experiments/census_extended/stress_test_and_degenerate_types/g1/g1_stress.py 20` (and `--negative`) | `research.yml`, job `descents` |
| `reviews/checks/z8/badprimes_left.py` | `research.yml`, job `descents` |
| `experiments/local_laws_and_pairings/good_prime_removals_and_pairing/t10_pairct.py --h1control` | `research.yml`, job `descents` |
| `reviews/checks/z11/forge_t10.py`, `reviews/checks/z11/oom_check.py` | `research.yml`, job `descents`; the folder's README |
| `reviews/checks/z12/rerun_compare.py` | `research.yml`, job `descents` |

The list is from the restructure of release 0.9.0, which ran the workflows under a 4 GB limit on two cores (each
failure was reproduced on the tree before the restructure, under the same limit). Other programs may need more memory than a small
laptop has; the folder READMEs give each program's time and, where measured, its memory.

## 1. Is this copy the committed one?

```
python3 scripts/checks/verify_manifest.py
```

`MANIFEST.sha256` lists the SHA-256 of every file. The command needs only Python 3 and ends with `MANIFEST OK` when every file has the listed hash and no file is unlisted (build directories `.lake` and Python caches are ignored). CI runs it on every push, so no result file can change without the manifest changing in the same commit. The archived releases at Zenodo (doi:10.5281/zenodo.24435351) are copies of tagged commits: each release `vX.Y.Z` is a git tag and a Zenodo version, and `git tag` lists them.

## 2. Pinned versions

| Component | Version | Where it is pinned |
|---|---|---|
| Lean, main library | `leanprover/lean4:v4.33.1` | `lean-toolchain` |
| Lean, the sub-project `lean_rank/` | `leanprover/lean4:v4.36.0`, with Mathlib `v4.36.0` and M. Stoll's `EllipticCurves` at commit `2164fb57f067b75cd515029cddb2be50fd059983`. It also compiles 26 modules of the main tree (`srcDir = ".."`: the 26 roots of its `lakefile.toml`, closed under imports, among them `Defs`, `G1FullCertificates`, `G1Census1000`, `CoverDescentTable`), so those 26 are checked under both toolchains (`G1Primes.lean` has proofs for both); the rest of the main library only under v4.33.1 | `lean_rank/lean-toolchain`, `lean_rank/lakefile.toml`, `lean_rank/lake-manifest.json` |
| Mathlib and its dependencies | commit `0df444a360eaa60ab8c11dca51a86af692955474` and the revisions of `lake-manifest.json` | `lake-manifest.json` |
| Python | 3.13 | `.github/workflows/ci.yml`, `.github/workflows/research.yml` |
| Python packages | every package CI installs, once: `requirements.txt` (the workflows install from it as constraints, `pip install -c requirements.txt <package>`; `scripts/checks/check_pins.py` checks that no workflow names a version itself) | `requirements.txt` |
| PARI (through `cypari2`), passagemath (Sage libraries, eclib) | `cypari2==2.2.9` (PARI 2.17.4), `passagemath-*==10.8.14` | `requirements.txt`; the four packages of the job `four-points` also in `scripts/census/g1_full/requirements.txt` (checked to agree); `passagemath-eclib` is installed in that job for `eclib_check.py`. The outputs are pinned to PARI 2.17.4: under PARI 2.19.1 the second-twist control of `experiments/census/theta4_719_161/` differs (reported by an outside reviewer; not reproduced here); CI's run is the reference |
| sympy, python-flint, numpy | `sympy==1.14.0`, `python-flint==0.9.0`, `numpy==2.5.5` (`requirements.txt`); with python-flint installed, set `SYMPY_GROUND_TYPES=gmpy` (the committed outputs were made with gmpy ground types; with flint ground types some review scripts stop with a `TypeError`, as `descents` did at `f0d7edc` and `25f4e0b`) | `.github/workflows/ci.yml` |
| GitHub Actions | `actions/checkout`, `actions/setup-python`, `leanprover/lean-action`, each by commit hash; in `lean-ci.yml` and `qf78.yml` also `actions/cache/restore` (the commit that lean-action itself pins) and `actions/upload-artifact` v7.0.2; in `qf78.yml` (0.9.1) also `actions/download-artifact` 37930b1c… (v7.0.0; the commit of the tags v7 and v7.0.0, checked by REV-LR78 with `git ls-remote`) | `.github/workflows/ci.yml`, `research.yml`, `lean-ci.yml`, `qf78.yml` |
| C compiler | `gcc` of the runner image `ubuntu-latest`, not pinned | — |

Not pinned and not reproducible here: **Magma**. Its outputs are transcripts of the public calculator (`*_raw.txt`), with the version printed in each transcript; CI checks that the committed summaries follow from the transcripts, not the transcripts themselves. Python package hashes are not pinned, and only the packages CI names have pinned versions (`requirements.txt`); `scripts/census/g1_full/requirements-freeze.txt` records what pip resolved for the others on 24 November 2026.

## 3. Without network access

On a machine with network access, once:

```
git clone https://github.com/drew2apps/magic-square-of-squares-lean && cd magic-square-of-squares-lean
lake exe cache get          # Mathlib build products for the pinned commit (or build Mathlib from source: several hours)
pip download -d wheels -r requirements.txt
```

Copy the directory (with `.lake` and `wheels`) and the Lean toolchain (`~/.elan`) to the other machine. There:

```
python3 scripts/checks/verify_manifest.py
pip install --no-index --find-links wheels -r requirements.txt
lake build                                        # every Lean proof, about 20 minutes with the Mathlib cache
lake env lean scripts/checks/Audit.lean                  # axioms of every theorem; ends with AUDIT OK
lake env lean scripts/checks/CoverDescentChecks.lean     # the count 306 + 119 = 425, and forged certificates refused
```

This recipe has not been tested as a whole. One step is known to need more on Python 3.13 (the version CI uses):
`passagemath-eclib` 10.8.14 requires `memory_allocator < 0.2`, which has no wheel for Python 3.13 on PyPI (its
wheels stop at 3.12; checked on 5 December 2026), so pip compiles it from source, and `pip download` does not fetch
the packages needed to compile it: put its build requirements (setuptools, Cython) in `wheels/` too, or leave the
four passagemath packages out of the offline install (only CI's job `four-points` uses them).

## 4. The computations (CI)

The executable specification is `.github/workflows/ci.yml` (tiers A and B: what the census counts and what Lean
proves) with `.github/workflows/research.yml` (tiers C and D: the experiments). Every job is plain shell, uses no
network after `pip install`, and compares its output with committed files (`diff`, `cmp`, `git diff --exit-code`). To
rerun a job by hand: install `requirements.txt`, `export GITHUB_WORKSPACE=$PWD`, and run the commands of its `run:`
blocks from the repository root.

Since 0.9.1 a third workflow, `.github/workflows/qf78.yml`, builds the 320 modules of `lean_rank/LeanRank/QF78/` (too long
for `rank`); a release that counts them is made only from a commit on which it is green too.
`ci.yml` runs `build`, `rank` and `quick` on every push to `main`, and all its jobs on a pull request, on a tag, by
hand, and on a push whose commit message contains `[full ci]`. `research.yml` runs once a week on `main` (Sundays
05:17 UTC), on a tag and by hand. **A release is made only from a commit on which both are green.** Before tagging,
start both by hand on the branch whose head is the commit; since 0.9.0's concurrency groups a waiting run is replaced
by a newer push, so start them only when no other push is pending.

| Job | Workflow, when; tier | What it runs | Time on GitHub's runner |
|---|---|---|---|
| `build` | `ci.yml`, every push; A | the main library (`lake build`), the axiom audit (`scripts/checks/Audit.lean`, `AuditInternal.lean`), the checks and forge files of `scripts/checks/`, the generated Lean files against their generators, the C searches on small ranges, the records of the Demjanenko–Manin closures (`check_evidence.py`) | about 23 minutes |
| `rank` | `ci.yml`, every push; A | `lean_rank/` (Lean v4.36.0, Mathlib, M. Stoll's `EllipticCurves`; since 0.9.1 without `LeanRank/QF78/`, which `qf78.yml` builds): every `#print axioms` line answered with the three standard axioms, `VerifiedTargets.lean` against `axioms_targets.txt`, the checks files compiled and every forge file refused at its listed lines (the lists: the job's `run:` block) | about 12 minutes with the cache |
| `qf78` (parts `large`, `rest`) and `census` | `qf78.yml` (since 0.9.1): pushes to `lean-ci/**`, tags, pull requests that touch Lean, by hand, pushes to `main` with `[full ci]`; A | `lean_rank/LeanRank/QF78/` (LR78's 60 census rows by 4-descents): each part builds its batches with three Lean processes and answers every `#print axioms` line of the modules it builds with the standard axioms; `census` takes the parts' `.olean` files, compiles `Census.lean` with `lake env lean`, checks its axioms and refuses every forged claim of `QF78Forge.lean` (12), `QF78RowsForge.lean` (83), `QF78CensusForge.lean` (3). The counts 293 / 132 of 0.9.1 rest on it | not yet run when 0.9.1 was prepared; on the owner's computer about 11 h of module time with one process (`large`: critical path 2.6 h at that speed) |
| `quick` | `ci.yml`, every push; B and the documents | the quick check (manifest, counts, census table, tiers, README numbers, links, pins, theorem lists, results index, the 1977 certificates), the closing curves and second programs of the 192, the extended census table, the Magma transcript checkers, small reruns of each descent program | about 27 minutes |
| `four-points` | `ci.yml`, full run; B | the four-point closures and the 18 of `F0·F8·GL` in full; committed outputs of `G1_FULL_SYSTEM.md` and `UNIFORM_RANK.md` that nothing else regenerates | about 54 minutes |
| `census-support` | `ci.yml`, full run; B | what the rows of 18, 122 and 268 closures name as support: Fisher's `Θ₄`, the Fisher descents it builds on, 11 of the 19 `L`-value closures without PARI | about 17 minutes |
| `twist-search` | `ci.yml`, full run; a test of the four-point closures | the C search of twists (`FOUR_POINTS.md` §11) | about 2 minutes |
| `descents` | `research.yml`; C and D | the two descent experiments (`GAUSS_DESCENT.md`, `SECOND_DESCENT.md`) and samples of the census-wide experiments and their reviews | about 70 minutes |
| `last-pair` | `research.yml`; C | every computation of `LAST_PAIR.md` except Magma | about 69 minutes |
| `research` | `research.yml`; C and D | the research rounds 6–11 and the long-running session's rounds 12–16, with their reviews; (0.9.3) `centre_primes/nine_three_primes_squarefree/check_all.py` with its planted faults | about 65 minutes |
| `research16` | `research.yml`; C and D | the research rounds 12–14, the long-running session's rounds 17–18, with their reviews | about 17 minutes |
| `research17` | `research.yml`; C and D | the long-running session's round 20; the verification of M3-12; since 0.9.0 the exact count of Theorem 9.6 (review r3) | about 70 minutes |
| `scan-5000` | `research.yml`; D | the four-class descent on all 20,423 ratios to 5000; the rational-distance scans | about 61 minutes |
| `scan-15000` | `research.yml`; D | the criterion and the four-class descent for `5000 < m ≤ 15000` | about 49 minutes |
| `square-section` | `research.yml`; C | `square_section.py --mmax 300` against its two outputs | about 6 minutes |
| `surface-w` | `research.yml`; D | (0.9.2) the surface W: `check_surface_w.py twist_local` and `fibre108`, each with a planted fault refused, and `check_review_texts_applied.py`; (0.9.3) the window check of the class censuses (`class_census/check_window.py`), the short reruns of the folders of 23 December 2026 (one log with rounding noise compared by `scripts/checks/compare_float_log.py`) and the sign law's `twists_sign/check_sign.py` with its planted faults; C1, C2 run in `ci.yml`'s `quick`; the other reruns: [experiments/exceptional_locus/surface_w/README.md](experiments/exceptional_locus/surface_w/README.md) | about 3 minutes |

The jobs do not regenerate everything: `docs/OUTPUTS.md` lists the committed outputs that no job reruns, with the
command and time of each (the wide runs, the Magma transcripts and others). No job reruns the folders of
`experiments/curves_on_the_surface/` (genus 1 and 2), `moonshot_arithmetic/` and `selmer_e08/` beyond the steps named
above; their READMEs give the commands, times and the results of the reruns made for their release. To check the Lean
closures of the census and the capstone from source with no cache but Mathlib's: `bash scripts/checks/verify_targets.sh`
(`docs/VERIFIED_BUILD.md`, §6). The jobs' history (runs, agents, counts at each date, CI run ids) is in
[history/docs/REPRODUCE_JOBS_0.8.5.md](history/docs/REPRODUCE_JOBS_0.8.5.md).

## 4a. Lean builds of candidate trees (`lean-ci.yml`, since run 17)

Lean changes are compiled on GitHub's runners before they reach `main`. A candidate tree (`main` with a builder's files laid over it) is pushed from the owner's computer to a branch `lean-ci/NAME` of this repository (never `main`, never a tag; the branch is deleted after the build) by a helper that is not part of this repository; the push refuses any change under `.github/` other than `lean-ci.yml` itself. `.github/workflows/lean-ci.yml` runs on those branches only (and by hand); `ci.yml` and `research.yml` do not run there. Its two jobs are copies of jobs of `ci.yml`: `main` is the Lean part of `build` (`lake build`, `scripts/checks/Audit.lean`, `scripts/checks/AuditInternal.lean`, `CoverDescentChecks`, `TwoDescentChecks`, `LocalLawForge`) and `rank` is `rank`. A job fails on a failed build, on `sorry` in the build log, on an axiom other than `propext`, `Classical.choice`, `Quot.sound`, and on a check or forge of `ci.yml` that does not give its expected result. The differences from the committed audit files (`scripts/checks/audit_output.txt`, `audit_line.txt`, `audit_internal.txt`, `declared_theorems.txt`) are reported, and fail the job only if the tree contains `.lean-ci/strict` (builders add theorems before the integrator regenerates those files). The optional files `.lean-ci/only`, `.lean-ci/targets` and `.lean-ci/run` select one job, build only some targets, or run extra files after the build (the header of `lean-ci.yml`); since run 18 also `.lean-ci/threads` (LEAN_NUM_THREADS for `lake build`, default 2) and `.lean-ci/serial` (modules built one at a time before the whole build). The workflow restores `main`'s Lean cache and never saves one; it uploads its logs as the artifacts `logs-main` and `logs-rank`. A green `lean-ci` run checks a candidate, not `main`: what is published is checked again by `ci.yml` on `main`. Tested in run 17 on main 1389045: the unchanged tree green (run 46331546947: `main` 8.5 minutes, 5.6 of them the audit, `rank` 2.5 minutes, both with the cache), a `sorry` and a false `decide` refused (46331550634, 46331548110), the targets (46331549382), the strict switch (46332645927 without it green, 46332646054 with it red).

**Memory (run 18).** GitHub's runner has 4 cores, 15983 MB of memory and 3071 MB of swap. A build of `lean_rank/` that compiles every module (Mathlib and `EllipticCurves` from the cache) with Lean's default of four parallel processes used 13218 MB and all of the swap when four `CensusRows` modules ran side by side (lean-ci run 46524910618; `lake build` 991 s); with `LEAN_NUM_THREADS=2`, 10797 MB and at most 1560 MB of swap (run 46524912129; 1404 s). The main library: 9843 MB and 8773 MB, 985 s and 988 s. Two lean-ci runs had died with exit 143 inside `lake build` (46493701634, 46498357547) and `ci.yml`'s `rank` on `44bf07b` lost its runner after 57 minutes, in such builds; that memory was the cause is likely, not shown (those runs left no memory log). So the Lean jobs of `ci.yml` and `lean-ci.yml` set `LEAN_NUM_THREADS=2`, their long steps have timeouts, and `scripts/checks/ci_memlog.sh` logs the memory every 15 s (peak at the end of the job; in `lean-ci.yml` also in the step log and the artifact, `mem.txt`, `mem_peak.txt`, with `/usr/bin/time -v` of each `lake build` in `time_v.txt`).

## 5. What a rerun does not show

A rerun shows that the programs give the committed outputs with the pinned versions. It does not show that the programs compute what the prose says, that the prose proofs are right, or that PARI, Sage and Magma are right. `LEDGER.md` lists, tier by tier, what has to be trusted, and [docs/AUDIT_REQUEST.md](docs/AUDIT_REQUEST.md) lists the questions for a reader.
