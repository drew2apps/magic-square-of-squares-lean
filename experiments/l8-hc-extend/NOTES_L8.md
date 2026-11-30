# L8: (HC1) and (HC2) extended, and (HC2) rerun without the original Python (round 18)

> Integrator's note (run 16): reviewed by a separate hostile AI agent: z51 (`reviews/review_z51.md` §6: the rerun of (HC2) to `10⁹` holds, byte-identical, rerun from the source by z51; same procedure, new code; the HC1 range recount holds, one bound corrected below). Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Experiment (tier D), not counted. Nothing here changes the census or the
status of Theorem HC; it reruns and extends sweeps that review z37 accepted (tier C/D).

## Bounds picked

The cost estimates from the first runs were:

- (HC1), `hgm_sweep`: about 470 to 600 s per block of 10⁶ cofactors near 5·10⁷, so about 13 core-hours for the 90
  blocks to M ≤ 10⁸.
- (HC2), k = 1 in C: about 950 to 1,100 s per half-decade job of 10¹⁰, so about 6 core-hours to p ≤ 10¹¹.
  k ≥ 2 adds little.

The target was about 24 core-hours. Picked: **(HC1) every cofactor M ≤ 10⁸, and (HC2) every p^k ≤ 10¹¹**, about 19
core-hours together. A machine restart on 29 Nov stopped both runs for about 9 hours;
blocks that were running were rerun whole.

## (HC2) rerun for p^k ≤ 10⁹, independent of the original Python: matches byte for byte

The original is `hourglass_fixed_prime_power/sweep.py` (with `hgfix.py`). Its committed outputs are
`sweep_0_1e8.txt` and `sweep_1e8_1e9.txt`, and no reviewer had rerun it above 10⁶. The rerun uses none of that code
and no PARI:

- **k = 1: `hgfix_k1.c`.**
  - Primes come from a sieve.
  - Candidate primes q come from tables and a sieve along each row of a² + b², not from factoring.
  - Every relation is exact in 128-bit integers with overflow checks. A prime that would overflow, or that meets a
    fourth power in step A, is deferred to the Python below.
  - Run as `hgfix_k1 sweep LO HI j 2`, two parts per range.
- **k ≥ 2, and any deferred prime: `hc2_indep.py`.** A second implementation, written from the description in
  hgfix.py's docstrings and NOTES.md (shapes (2a) and (2b), step A without q, step B from the square factors of Re and
  Im of π^(2t)).
  - It keeps the same counting conventions, so the counters can be compared.
  - Primes, √−1 mod p, factoring, fourth roots and prime-power tests are sympy 1.14.0. The Gaussian arithmetic is its
    own.
- **`hc2_rerun.py`** adds the parts and prints the lines of sweep.py in its words.

Result: **`rerun_0_1e8.txt` and `rerun_1e8_1e9.txt` are byte-for-byte equal to `sweep_0_1e8.txt` and
`sweep_1e8_1e9.txt`** (cmp). In total, 25,425,302 prime powers p^k ≤ 10⁹, with p ≡ 1 (mod 4):

- largest k is 11 (to 10⁸) and 12 (10⁸ to 10⁹);
- 6,612,235 with a candidate q, and 7,032,041 candidate pairs;
- no fourth-power norm and no zero C;
- 115,962,176 exact relation evaluations;
- no configuration;
- no prime deferred by the C program.

*(computed, exact: two programs that share no code agree with the original on every counter.)*

Run times: k = 1 in C, 27 s to 10⁸ and 238 s for 10⁸ to 10⁹; k ≥ 2 in Python, 2 s and 4 s (678 and 1,133 prime powers).

### Controls of the second implementation

- **Against `ci_sweep_0_1e6.txt`.** `hc2_indep.py range 0 1000000 1` (every p^k ≤ 10⁶ in Python, without C) gives
  the committed counters: 39,275 / 9,778 / 10,245 / 0 / 170,152 / 0 / 0, largest k 8.
- **Planted configurations** (`hc2_indep_control.py 3000`):
  - The third line is weighted by the rational number that makes the relation hold for a random p, q, k ≤ 3, l ≤ 3,
    configuration of shape (2a) or (2b), and signs.
  - Of 3,000 instances, 2,871 were recovered and 0 missed. The other 129 make the weighted relation an identity (a
    zero C), so they are counted apart.
  - Recovered by kind: (2a) all |n| = l 410, (2a) n = 0 336, (2a) |n| < l 574, (2b) n = 0 799, (2b) |n| < l 752.
- **The C program's controls** (`control_k1.py`, against hgfix, round 18 before z48):
  - 1,500 planted k = 1 configurations: 1,396 found by the C program, and 104 deferred by it and then found by
    hgfix; none missed.
  - Candidate lists and statistics equal on 406 random primes below 10⁷.

## (HC2) extension, 10⁹ < p^k ≤ 10¹¹: running

- **k = 1.** `hgfix_k1 sweep`, 20 jobs, two parts per range of 10¹⁰.
  - Done so far: 10⁹ to 3·10¹⁰, with no configuration, no zero C and no deferred prime.
  - `hgfix_k1.c` sha256 3d8de40d64f09ead1fd92471088d62e6984349e718c258ae38d4aa3253098d92; built with
    `gcc -O2 -Wall -o hgfix_k1 hgfix_k1.c -lm` (gcc 13.3.0).
- **k ≥ 2.** `hc2_indep.py range 1000000000 100000000000 2`, after k = 1 is done.

## (HC1) extension, 10⁷ < M ≤ 10⁸: running

- **Program.** The repository's own `hourglass_fixed_cofactor/hgm_sweep.c`, unchanged (sha256
  cc0557fa8d6c0481a419427b941ee5670f81847667fd97bcd504818ef0970de8), built with `gcc -O2 -o hgm_sweep hgm_sweep.c
  -lm`. It is run in blocks of 10⁶.
- **Integer ranges, recounted for hi ≤ 10⁸.** The program's header counts them for hi ≤ 10⁷ only and says not to run
  beyond that without redoing the count. For M ≤ 10⁸, with N(w) = M²:
  - |w| ≤ M ≤ 10⁸;
  - |W| ≤ M² ≤ 10¹⁶ and |H| ≤ 3M² ≤ 3·10¹⁶, below 2⁶³ ≈ 9.2·10¹⁸;
  - N(f) ≤ 4M² ≤ 4·10¹⁶ (64 bit), with the trial-prime table built to cbrt(4 hi²);
  - q ≤ 2M, with |a|, |b| ≤ √(2M) ≈ 1.5·10⁴;
  - in rot(), products below 2·10²⁵ (128 bit), and the result keeps the norm of `base`, so it stays in 64 bits;
  - norms of primitive parts ≤ 18 M⁴ ≤ 1.8·10³³, below 2¹²⁷ ≈ 1.7·10³⁸;
  - fourth roots ≤ 2.1·10⁸, found by an exact search from two below the long-double estimate;
  - T ≤ 729 below MAXT = 4096 (5·13·17·29·37·41 is the largest product of distinct primes ≡ 1 mod 4 below 10⁸; the
    program exits on overflow of MAXT, so this cannot fail silently).

  So the count holds to 10⁸, with margin. The tightest bound is the signed 64-bit `|H| ≤ 3M²` (`hr`, `hi` in step A),
  which holds to about `1.75·10⁹`; the norm `18M⁴` (unsigned 128 bit) and `N(f) ≤ 4M²` (unsigned 64 bit) hold to about
  `2.1·10⁹` (review z51).
- **Checks against the Python reference** (`compare_c_range.py`: `hgm.solve_M` on every eligible M of a window): all
  counters equal on M ≤ 3,000 and on 99,998,000 < M ≤ 10⁸ (148 cofactors).
- **So far:** blocks 10⁷ to 5.3·10⁷, 3,294,697 eligible cofactors. Every event counter is 0: no C0, no A4, no B
  flag, no zero. So `verify_flags.py` has nothing to follow up.

## Proposed CI lines

```
T=$(mktemp -d)
gcc -O2 -Wall -o "$T/hgfix_k1" experiments/l8-hc-extend/hgfix_k1.c -lm                                            # about 1 s
"$T/hgfix_k1" sweep 0 1000000 0 1 > "$T/c" && python3 -I -B experiments/l8-hc-extend/hc2_indep.py range 0 1000000 2 > "$T/i" && python3 -I -B experiments/l8-hc-extend/hc2_rerun.py 1000000 0 "$T/i" "$T/c" | cmp - experiments/research-pairing/hourglass_fixed_prime_power/ci_sweep_0_1e6.txt   # about 1 s; exits 1 on a mismatch
python3 -I -B experiments/l8-hc-extend/hc2_indep.py range 0 1000000 1 | head -1 | grep -qxF 'COUNTS pk=39275 with_cand=9778 cands=10245 fourth=0 tests=170152 zeroC=0 sols=0 maxk=8'   # about 17 s
python3 -I -B experiments/l8-hc-extend/hc2_indep_control.py 3000                                                  # about 4 s; exits 1 on a miss
```
The full rerun to 10⁹ (about 4.5 min on one core) is:
```
for r in "0 100000000" "100000000 1000000000"; do set -- $r
  "$T/hgfix_k1" sweep $1 $2 0 2 > "$T/c0" && "$T/hgfix_k1" sweep $1 $2 1 2 > "$T/c1" && python3 -I -B experiments/l8-hc-extend/hc2_indep.py range $1 $2 2 > "$T/i" && python3 -I -B experiments/l8-hc-extend/hc2_rerun.py $2 $1 "$T/i" "$T/c0" "$T/c1" > "$T/out_$1"
done
cmp "$T/out_0" experiments/research-pairing/hourglass_fixed_prime_power/sweep_0_1e8.txt && cmp "$T/out_100000000" experiments/research-pairing/hourglass_fixed_prime_power/sweep_1e8_1e9.txt   # exits 1 on a mismatch
```
(`$T` is a temporary directory, as in `.github/workflows/ci.yml`. Times are from one run on this machine with the
other cores busy.)

## Status

- (HC2) to 10⁹: computed (exact) again, by code independent of the original, with byte-for-byte agreement.
- (HC2) 10⁹ to 10¹¹ and (HC1) 10⁷ to 10⁸: running; no hit so far.

Nothing is claimed for an open case.
