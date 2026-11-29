Written by an AI model, not read by a person.

# NOTES: hourglass_fixed_cofactor

Research session, 28 November 2026 (round 11). Tier C for Theorem HC, tier D for (HC1) (on integration, run 15: two
hostile AI reviews, chkfc and z37; read by no person). Nothing committed, pushed, posted or sent.
No priority is claimed; prior art and overlap are in `FIXED_COFACTOR.md` §6 (Step A and Step B (i)–(ii) of the method
are in uwe-schwarz/magic-squares-of-squares, `block-balance.md` §§5–7 and §9, and `dominant-identity-scan.md`).

## Content

`FIXED_COFACTOR.md`: Theorem HC (for a fixed cofactor `M`, all seven-square configurations with centre root `M·q^l`,
`q` prime, `l ≥ 0`, are found by a finite exact procedure), its proof, the computed statement (HC1), prior art.

| file | what it is |
|---|---|
| `hgm.py` | reference implementation `solve_M(M)` (Python integers, PARI factoring through cypari2), slow |
| `control_m.py` | 600 planted solutions must be returned by `solve_M`; brute force on small cases |
| `hgm_sweep.c` | the same procedure in C (64/128-bit exact integers), for a range of `M`; prints event lines and counters |
| `compare_c.py` | counters of the C program against `solve_M` for all `M ≤ B` |
| `verify_flags.py` | exact follow-up of event lines, sum of counters, check that ranges are contiguous |
| `sweep_*.txt` | raw outputs of `hgm_sweep` (one `COUNTERS` line each; there are no event lines; no header line, so that the files stay byte-identical to the program's output; `verify_flags.py` and `compare_c.py` would ignore one) |
| `ci_0_100000.txt` | the `COUNTERS` line of `./hgm_sweep 0 100000` (3 s), compared byte for byte in CI; named outside `sweep_*` so that `verify_flags.py sweep_*.txt` still sees contiguous ranges (added on integration, run 15, review z37 §9) |

## How to run (repository root)

    python3 -I experiments/research-pairing/hourglass_fixed_cofactor/control_m.py                 # 25 s, # matches
    gcc -O2 -o hgm_sweep experiments/research-pairing/hourglass_fixed_cofactor/hgm_sweep.c -lm
    ./hgm_sweep 0 4000 > c4000.txt
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor/compare_c.py c4000.txt 4000   # 2 s, # matches
    ./hgm_sweep 0 1000000 > sweep_0_1000000.txt          # 1.5 min of CPU; then ./hgm_sweep 1000000 2000000 > ... up to 10^7
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor/verify_flags.py \
        experiments/research-pairing/hourglass_fixed_cofactor/sweep_*.txt                          # # matches

(`hgm_sweep` is a compiled program, so it is not a `python3 -I` script; its output files are deterministic. The
binary and the scratch outputs `c4000.txt` are not part of the folder.)

## Results

`verify_flags.py` on the ten files: range 0 to 10 000 000 contiguous; 814 182 eligible cofactors; 10 709 766 548
(triple, signs) in Step A, 23 628 780 fourth-power norms, none with root prime to `M`; 259 453 906 (pair, sign, `q`)
candidates and 1 617 040 056 tests in Step B, none flagged; 27 768 431 pairs in Step 0, no relation; no event line;
`# matches`.

**(HC1) computed: for every integer `M ≤ 10⁷`, every prime `q`, every `l ≥ 0`: no seven-square configuration with centre
root `M·q^l`.** Run time about 30 CPU-minutes in all. Run twice (an earlier build, then the final source): same counters.

## Status words

- Theorem HC: written proof, tier C (two hostile AI reviews: the sub-agent chkfc and z37, `reviews/review_z37.md`;
  read by no person).
- (HC1): computed with exact integer arithmetic by a program whose counters agree with the reference
  implementation on `M ≤ 4000`; the reference implementation returns 600 of 600 planted solutions.
- Corollary for nine squares: a 3×3 magic square of nine distinct squares contains a seven-square configuration
  with the same centre, so its centre root is not of the form `M·q^l` with `M` below the bound either.

## Not done

- No person has read it; one hostile sub-agent check (`../hourglass_fixed_cofactor_check/CHECK_FC.md`: "holds with
  fixes", applied) and review z37 (holds; R1–R7 applied on integration, run 15). No Lean. The event path of the C program was never triggered by real data (see `FIXED_COFACTOR.md` §5).
- The C program's integer ranges are counted in its header comment for `M ≤ 10⁷` only; it should not be run beyond that.
- Nothing uniform in `M`; two-prime centres with both prime powers large stay open.
