# nine_two_primes: notes

Written by an AI model (N9), not read by a person. Run 14, 28 November 2026. Experiment folder; nothing here changes
the census. Intended place: `experiments/research-pairing/nine_two_primes/`.

## What is here

`NINE_TWO_PRIMES.md`: statement and proof of **Theorem 124** (no 3×3 magic square of nine distinct squares with
coprime entries has centre root `p^k q^l`, `p ≠ q` primes `≡ 1 mod 4`, `k, l ≤ 124`; with the smaller table, the same
proof to 90 is "Theorem 90"), the uniform statements
(Propositions A, FS, FS2), the check of the conductor's sketch, and what is open.

| file | what it does | output (committed) | time here |
|---|---|---|---|
| `fs2_primes.py 248` | factors `2^n ± 1`, `n ≤ 248`, via `Φ_d(2)`; every factor proved prime (`isprime`); lists `p ≡ 1 (4)` with `p² \| 2^n ± 1` | `fs2_primes_248.txt` (also `_180`, `_120`, `_66`) | 99 s (180: 3 s) |
| `direct90.py 124` | pattern BB, `p, q ∈ {5, 13, 17, 1093}`, `g = h = 1`, all `k, l ≤ 124`: exact evaluation of `P1, P2` (table 248) | `direct124.txt` | 173 s |
| `direct90.py 90` | the same for `k, l ≤ 90` with the table to 180 (`p, q ∈ {5, 13, 17}`); with a positive control since review z33 (asserted, the output unchanged) | `direct90.txt` | 42 s |
| `direct90.py 40` | the same for `k, l ≤ 40` (the CI line; 17,408 evaluations; reference produced by the integrator I14b, equal to the `k, l ≤ 40` lines of `direct90.txt` and their total) | `direct40.txt` | 7 s |
| `direct90.py 15 --unfiltered` | the same without the FS2 filter (all 6 ordered pairs), `k, l ≤ 15` | `direct90_unfiltered_15.txt` | 2.5 min |
| `uniform.py 12` | re-runs the case analysis of §4 on all 3,981,312 cases, `k, l ≤ 12` (exact Lemma S for the mixed patterns) | `uniform_12.txt` | 13 s |
| `uniform.py 6 --resultants` | the same, plus the closed form `\|Res(B1,B2)\| = (2^n ± 1)^d` (PARI) | `uniform_6_res.txt` | 21 s |
| `fs2_check.py 12` | brute force of FS2's algebra mod `p²` on the actual `B_j` | `fs2_check_12.txt` | 23 s |
| `nine2.py KMAX LMAX` | the conductor's elimination (full resultants, gcd, torsion test), exact; independent of FS/FS2/Prop. A | `nine2_1_1_5_5.txt`, `nine2_1_1_3_3.txt`, `nine2_1_1_2_2.txt` | 5,5: 12 min; 3,3: 10 s |
| `nine2.py --negative` | planted solution, planted curve, planted torsion factor | prints `# negative ok` | 1 s |
| `nine2fast.py KMAX LMAX [--full]` | Lemma FS + exact gcd over `ℚ(i)` per admissible prime; `--full`: family (i) by full resultants (deduplicated) | `nine2fast_1_1_12_12.txt`, `nine2fast_1_1_9_9_full.txt`, `nine2fast_1_1_6_6.txt` | 12,12: 5 min; 9,9 --full: 12.5 min; 6,6: 18 s |
| `nine2fast.py --negative` | planted common root found by the gcd step; Lemma FS valuations on 53,448 actual points | prints `# negative ok` | 10 s |
| `crosscheck_probe9b.py 2` | case by case against the conductor's `probe9b.py` (sympy): gcd, classification, resultant, verdict | `crosscheck_probe9b.txt` | 63 s |
| `extremes_check.py 3` | lowest coefficient of `Res_w(P1, P2)` vs `Res_w(B1, B2)`; lowest vs highest | `extremes_check_3.txt` | 6 s |
| `probe9b_copy.py` | byte copy of the conductor's probe `probe9/probe9b.py` (run 14; not in the repository; sha256 `2ff4081d…`), imported by the cross-check | | |

All scripts: exact arithmetic (Python integers, PARI 2.17.4 via cypari2); run with `python3 -I`; they write a file only
with `--write` (and `nine2*.py --details FILE`), and end with assertions and `# matches` against the committed output.
`nine2fast.py` and `uniform.py` import `nine2.py` from their own folder.

## Status (tiers as in LEDGER.md; reviewed by z33)

- Theorem 124: written proof here, whose computational steps are `fs2_primes.py 248` and `direct90.py 124` (both run,
  `# matches`; the same for 90 with `fs2_primes.py 180`, `direct90.py 90`). Tier C. Reviewed by a separate AI agent
  (z33, `reviews/review_z33.md`): holds; the table and the BB step re-implemented independently
  (`experiments/referee_z33/`). Not in Lean as stated; implied by `NineTwoPrimes.centre_three_split` (run 15, tier A).
- Propositions A, FS, FS2, Lemma FS, Lemma S: written proofs, elementary (unique factorisation in `ℤ[i]`), all `k, l`.
- `nine2.py` (k, l ≤ 5), `nine2fast.py` (k, l ≤ 12): exact computations, consistent with the theorem; each, with the written
  reduction of `NINE_TWO_PRIMES.md` §1–§2 (read only by AI agents), is by itself a proof for its range (nine2fast's
  family-(i) part rests on Proposition A unless run with `--full`).
- Open: `max(k, l) > 124`, and the two-prime statement in general.

## Proposed CI lines (times on this 2-core container, `nice -n 10`, one process)

```
python3 -I experiments/research-pairing/nine_two_primes/fs2_primes.py 180      # 3 s
python3 -I experiments/research-pairing/nine_two_primes/direct90.py 90         # 42 s
python3 -I experiments/research-pairing/nine_two_primes/fs2_primes.py 248      # 99 s (slow line)
python3 -I experiments/research-pairing/nine_two_primes/direct90.py 124        # 173 s (slow line)
python3 -I experiments/research-pairing/nine_two_primes/uniform.py 12          # 13 s
python3 -I experiments/research-pairing/nine_two_primes/uniform.py 6 --resultants   # 21 s
python3 -I experiments/research-pairing/nine_two_primes/fs2_check.py 12        # 23 s
python3 -I experiments/research-pairing/nine_two_primes/nine2.py --negative    # 1 s
python3 -I experiments/research-pairing/nine_two_primes/nine2.py 3 3           # 10 s
python3 -I experiments/research-pairing/nine_two_primes/nine2fast.py --negative  # 10 s
python3 -I experiments/research-pairing/nine_two_primes/nine2fast.py 6 6       # 18 s
python3 -I experiments/research-pairing/nine_two_primes/extremes_check.py 3    # 6 s
python3 -I experiments/research-pairing/nine_two_primes/crosscheck_probe9b.py 2   # 63 s (sympy)
```

The CI job `research` runs a shorter selection (run 14, the integrator I14b; `.github/workflows/ci.yml`, with `-B`):
`fs2_primes.py 66`, `120`, `180`; `direct90.py 40` (with review z33's positive control; reference `direct40.txt`);
`uniform.py 12`, `uniform.py 6 --resultants`, `fs2_check.py 12`, `extremes_check.py 3`, `nine2.py --negative`,
`nine2fast.py --negative`, `nine2.py 3 3`, `nine2fast.py 6 6`, `crosscheck_probe9b.py 2`; and review z33's `z33_bb.py 40 40
--plant`, `z33_elim.py 2 --plant` (`experiments/referee_z33/`). The two slow lines (`fs2_primes.py 248`, `direct90.py
124`) are in no job; they were rerun by review z33 and, after the fix, `direct90.py 90`, `124` and `15 --unfiltered` by
the integrator (`# matches`; 50 s, 193 s, 82 s).

## For the long-running session (4 cores, a day)

The theorem does not need these; they are independent confirmations.
```
cd experiments/research-pairing/nine_two_primes
nice -n 10 python3 -I nine2.py 8 8 --jobs 4 --write        # full resultants, every case k, l <= 8: ~7 h CPU, ~2 h wall
nice -n 10 python3 -I nine2fast.py 12 12 --full --jobs 4 --write   # family (i) by full resultants too: ~1 h CPU
nice -n 10 python3 -I nine2fast.py 20 20 --kmin 13 --lmin 13 --jobs 4 --write   # first-step method only
nice -n 10 python3 -I nine2fast.py 5 34 --kmin 5 --lmin 34 --write   # independent check where pattern BB has an
                                     # admissible pair (17, 5); stopped here at the 20-min limit (> 13 min CPU)
```
Expected: every summary line `curve=0 ... open=0` (nine2.py) resp. `zroot=0 wroot=0 open=0 ... nonadmissible_roots=0`
(nine2fast.py); the scripts assert this. Estimates from measured per-case times (nine2: 14 ms at (5,5), growing like
`(kl)²`; the longest single (k, l) = (8, 8) is about 1 h). `nine2.py 12 12` (every case by full resultants) would be
about 160 h CPU: not proposed. Going past Theorem 124: `fs2_primes.py 300` (or larger; PARI must factor `Φ_d(2)` of up
to ~90 digits, untested), then `direct90.py` generalised to `g = 2` for `p = 5` (`5⁴ | 2^{250} + 1`, so from `l = 125`
the support `S2 = (k − 2, ±l)` is admitted) and `uniform.analyse` with the new table; the mixed patterns are closed by
the exact Lemma S check already in `uniform.lemma_s_primes`. The long session could do this; I did not.

## Findings on the conductor's sketch (details in NINE_TWO_PRIMES.md §5)

- Steps 1–3 hold as stated (coefficient-2 triples, primitivity for nine squares, `s_a = 1`, torsion discard including
  one-variable factors, `z0 = ξ/ξ̄` with `N(ξ) = p²`, the same at `w0`). No CURVE for `k, l ≤ 5`.
- [nit] "equal vectors force … five squares in AP": not needed, distinctness of the nine entries suffices.
- [nit] `p33.txt` counts are cumulative over `(k, l)`.
- [fix] Task C's premise: the extreme coefficients do not reduce all `(k, l)` to finitely many primes (their prime
  divisors grow with `l`: 5, 17; 13 from l = 6; 257 from 8; 73 from 9; 41 from 10; 89 and 241 by 12). Their closed form
  is `(2^n ± 1)^d` (Proposition FS). The sharper FS2 (`p^{2g} | 2^n ± 1`) is what closes the problem to 124; it is not
  uniform either (every `p` divides some `2^n ± 1` to the second power).
