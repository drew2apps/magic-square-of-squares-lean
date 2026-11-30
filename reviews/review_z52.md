Written by an AI model (z52), not read by a person.

# Review z52 (run 17): the long-running session's round-20 checkpoint (L8, L6, L12)

A hostile review by an AI agent that took no part in the work, then integration into the run-17 tree (branch
`run17_z52`, from `acb9cec`). Hard stop 08:00 UTC, 30 November 2026. The programs and outputs are in
`experiments/referee_z52/`; the scratch work was in `/home/claude/z52work/` (outside the tree).

**Input** (untrusted): `round20_checkpoint.patch` (sha256 `d42200db473808dbcfc0427091977041064c0543c4a1ceef836c57565c93f244`,
against main `1389045`), `NOTE_FOR_CONDUCTOR_R20.md` (`19a921cb…d160`), `ci_run.txt` (`85d8f827…7dfe`). The patch touches
122 files, all under `experiments/` (`l8-hc-extend/`, `l6-els-sieve/`, the new `l12-five-class-step3/`), text only, no
mode changes, no absolute paths; `git apply --check` was clean on `acb9cec` and it was committed as delivered
(`36171c4`, "unreviewed at intake"). Its scripts were run only with `python3 -I -B`, from the tree, with no network.

## Bottom line

| item | claim | verdict |
|---|---|---|
| L8, (HC1) | no seven-square configuration with centre root `M·q^l` for `10⁷ < M ≤ 10⁸` | **holds** (computed, exact; tier D) |
| L8, (HC2) | none with centre root `p^k q^l` for `10⁹ < p^k ≤ 10¹¹` | **holds** (computed, exact; tier D); above `10⁹`, `k = 1` rests on one program |
| L6 | no `τ±` everywhere locally soluble at a non-degenerate ratio with `10⁸ < m ≤ 3·10⁸` | **holds with gaps** (conditional on LL-2, LL-5; the full exact stage and 63 of 64 sieve parts not rerun) |
| L12 | at (719,161), (991,263), (809,409) only the tuples of `t = 0`, `t = ∞` survive step 3 | **holds** (tier D); a wording error fixed |

Nothing here changes a census count or a Lean file. Text fixes: three (below), all applied.

## L8, (HC1): `10⁷ < M ≤ 10⁸`

**Claim, with its hypotheses.** For every integer `M` with `10⁷ < M ≤ 10⁸` whose prime factors are all `≡ 1 (mod 4)`
(6,804,133 such `M`), every prime `q` and every `l ≥ 0`, there is no seven-square configuration with centre root
`M·q^l`. It rests on Theorem HC (tier C: for a fixed `M` the configurations are found by steps A, B and the case
`l = 0` of `hgm.solve_M`) and on `hgm_sweep.c` (the repository's C version of `solve_M`) run in 90 blocks `(LO, LO + 10⁶]`,
with its integer ranges recounted for `M ≤ 10⁸` (run 16, review z51). An "event" is a line `C0`, `A4` or `B`; there are
none, and the counters `sol0`, `flagged`, `zero`, `pure` are 0 in every block.

**Checked.**
- `hgm_sweep.c` in the tree: sha256 `cc0557fa…0de8`, as the note says. Read: `M` runs over `(lo, hi]` (`M = lo + 1 … hi`),
  so the blocks `(10⁷ + i·10⁶, 10⁷ + (i + 1)·10⁶]`, `i = 0 … 89`, tile `(10⁷, 10⁸]`.
- Two blocks rerun from the source with my build (`gcc -O2`): `(5.3·10⁷, 5.4·10⁷]` (501 s) and `(9.9·10⁷, 10⁸]` (618 s),
  both `cmp`-identical to the shipped files. z51's rerun of `(5.2·10⁷, 5.3·10⁷]` (`referee_z51/hc1/`) is identical to the
  shipped file too. The note's own CI reran `(10⁷, 1.1·10⁷]`. So 4 of the 90 blocks have been rerun.
- My own sieve of `T(M) = τ(M²)` (`z52_hc1_count.c`, no Gaussian arithmetic): for all 100 blocks to `10⁸` (the ten of
  run 15 and the 90 of L8) the counters `M`, `tau`, `maxtau`, `triples` (`= Σ 4·C(T, 3)`) and `pairs` (`= Σ 2·C(T, 2)`) are
  equal (`l8_compare.txt`). 6,804,133 eligible cofactors in `(10⁷, 10⁸]`, 7,618,315 in all; largest `T` 729.
- `hgm_sweep` against the Python reference `hgm.solve_M` (`compare_c_range.py`) on three windows that the note did not
  use, `(4.1234·10⁷, 4.1235·10⁷]`, `(6.4999·10⁷, 6.5·10⁷]`, `(7.7777·10⁷, 7.7778·10⁷]`: 214 cofactors, every counter equal.
- `l8_sum.py` read and run on mutated copies of `data/` (`z52_l8_sum_mut.sh`, `l8_sum_mut.txt`): it refuses a missing
  block, an event counter ≠ 0, an extra line (`A4`, `SOL`), `lo`/`hi` different from the file name, a renamed block (gap
  and overlap), a missing or relabelled (HC2) part, `deferred ≠ 0`, `sols ≠ 0`. **So yes: it checks tiling and events.**
  Two small gaps, neither able to hide a missing range: a second file with the same `LO` is caught only through
  `os.listdir` order (the dict keeps the last), and it does not read `fourth` in the `k ≥ 2` file (not an event there:
  `hc2_indep.py` follows every fourth power up at once). `SHA256SUMS` only pins the files (both pass).

**Verdict: holds** (computed, exact; tier D). What it rests on beyond the reruns: that `hgm_sweep.c` is a faithful version
of `solve_M` at these sizes (checked on five windows, 362 cofactors, and by z37 below `10⁷`) and z51's range recount.

## L8, (HC2): `10⁹ < p^k ≤ 10¹¹`

**Claim.** For every prime power `p^k` with `p ≡ 1 (mod 4)` and `10⁹ < p^k ≤ 10¹¹`, every prime `q ≠ p` and every
`l ≥ 1`, there is no seven-square configuration with centre root `p^k q^l`. `k = 1`: `hgfix_k1.c` (sha256
`3d8de40d…8d92`, as the note says), 20 jobs `sweep LO HI j 2` (rows `b ≡ j + 1 mod 2`), each with `fourth = zeroC = sols =
deferred = 0`; `k ≥ 2`: `hc2_indep.py range 1000000000 100000000000 2`.

**Checked.**
- The `k ≥ 2` line rerun: 113 s, `cmp`-identical. My own count of the prime powers `p^k`, `k ≥ 2`, `p ≡ 1 (mod 4)`, in
  `(10⁹, 10¹¹]`: 12,211, largest `k` 15, as in the file.
- My own segmented sieve (`z52_pi41.c`, 341 s): the primes `p ≡ 1 (mod 4)` in each of the ten ranges equal the summed
  `pk` of its two parts (`l8_compare.txt`); 2,033,596,789 in all. So the C jobs enumerated every prime of the range.
- `hgfix_k1.c` against `hc2_indep.py` (Python, `k = 1`, written independently) on five windows above `10⁹`, 17,106
  primes: every counter equal (addendum at the end).

**Verdict: holds** (computed, exact; tier D). Above `10⁹` the case `k = 1` rests on `hgfix_k1.c` alone, which is
byte-identical with the original to `10⁹` (round 18, z51) and equal to `hc2_indep.py` on the five windows; the LEDGER
row says so.

## L6: `10⁸ < m ≤ 3·10⁸` with the 2/5 rule in the wheel

**Claim.** No tuple `τ⁺ = (2,1,1,7)` or `τ⁻ = (2,1,14,2)` (classes of the four forms of `tuple_descent.magic`) is
everywhere locally soluble at a non-degenerate coprime ratio `m/n`, `1 ≤ n < m`, `10⁸ < m ≤ 3·10⁸`. Hypotheses: LL-2 and
LL-5 (the sieve keeps only `4 | m` and `25 | m² + n²`); the sieve tables at `7 ≤ p ≤ 1153` (`good_model`, the support
condition at 7); the exact stage (`good_model.allowed_masks` at good primes `1153 < p < 67,583`, `exact_local.allowed_at`
at the bad primes). 423 coprime survivors, all excluded: 163 at good primes, 260 at bad primes. Since every pair is
excluded at some prime by an exact computation, no Hasse–Weil window is used (right: the window would only be needed to
call a tuple soluble).

**Checked.**
- The survivor file: 423 distinct pairs, all with `10⁸ < m ≤ 3·10⁸`, `n < m`, `gcd = 1`, `4 | m`, `25 | m² + n²`, none
  degenerate. The research session's survivor `(224032728, 55281971)` is line 205.
- The 1153 table regenerated with `l6_tables.py` (with `--check 300`: 300 of 300): sha256 `bea132bf…bbe5`, as the note
  says; the τ⁺ and τ⁻ tables have the same body.
- **An independent local test** (`z52_l6_local.py`), written from the definition of the four forms and of local
  solubility (discs of `P¹(ℤ_p)`, both embeddings at split `p`, the norm at inert `p`, unit scaling; "excluded" is exact,
  "allowed" may be too generous). Self-test: 812 planted (point, prime) cases never excluded; 264 of 264 forged tuples
  excluded at some `p < 200`.
- **The sieve's exclusions** (the direction the result rests on): 2,000 random rule pairs in the range, for each the first
  three and three random further table primes that drop it: 24,000 of 24,000 (pair, prime, tuple) exclusions confirmed by
  my test (`l6_tables.txt`).
- **The 1277 line** (both tuples first excluded at 1277): passes; my test also excludes that pair at 1277, and at no prime
  below it.
- **20 random survivors** (`random.Random(52)`) through `l6_exact.py`: pairs `[20, 0]`, good `[12, 0]`, bad `[0, 0]` for
  both tuples (8 excluded at 1181, 1613 ×3, 1741, 2477, 3089 ×2; 12 at 13 ×8, 17, 29 ×2, 37), the same pair by pair in
  20 single runs. My test excludes each of the 21 pairs, both tuples, at exactly `l6_exact.py`'s prime
  (`l6_atprime.txt`), and finds every one of the 20 excluded for both tuples by itself (`l6_survivors20.txt`, first at 13,
  17, 29 or 37). At the table primes it excludes them only at bad residues (172 cases), which the tables keep by design.
- **Sieve part 0 of 64** rerun (my build of `l6_sieve.c`, sha256 `232bcf7f…9683`, my table): 1115 s, its 8 survivors
  `cmp`-identical to the first 8 lines of the file; 63,874,722,446 points (64 times that is about the note's
  4,088,139,145,727).

**Not checked.** The other 63 sieve parts (about 17.5 core-hours) and the exact stage on all 423 (about 95 core-minutes).
LL-2 and LL-5 themselves (tier C, review z42).

**Verdict: holds with gaps** (conditional on LL-2, LL-5; tier D). One wording fix: the note's tag "(conditional on LL-2
and LL-5, …; otherwise computed, exact)" dropped what the earlier ranges say, that the tables and the exact stage rest on
`good_model` and `exact_local`; restored. The agreement with `LG.md` §11.3 (`lg_sieve`, a different sieve, the same
conclusion to `3·10⁸`) is real: the one LG survivor is among the 423 and is excluded at 1277 here.

## L12: the five-class step 3 at the three twice-square ratios

**Claim.** For `(m, n) ∈ {(719,161), (991,263), (809,409)}` (`m² + n² = 2k²`), among the tuples of `D_0 × D_8 × D_4 × D_L ×
D_U` of `GAUSS_DESCENT.md` §1 only those of the points `t = 0` and `t = ∞` pass the local test at every prime `p ≤ 200`
and every bad prime.

**Checked.**
- `l12_step3.py` read (sympy only for `primerange`, `factorint`; no files written); its two CI lines rerun: 11 s and 72 s,
  both `cmp`-identical, three RESULT lines.
- Its labels are right: at split `p` the class in `ℚ_p*/ℚ_p*²` from the valuation parity and the Legendre symbol of the unit
  part, read only when the valuation is below the disc level; at inert `p` the norm of the unit part; at 2 the valuation at
  `1 + i` and the unit modulo `π⁵` (a unit `≡ 1 mod π⁵` is a square); unit scaling over `ℤ_p*/ℤ_p*²`; undetermined classes
  are wildcards, so the surviving set can only be too large.
- **Against `indep_class.txt`** (`z52_l12_compare.py`): the same two tuples, literally, at all three ratios, and the same
  count after every prime where it changes.
- **Against the Lean certificates** of the run-17 builders: K5's `CensusLocalStep5At719.lean` (`/home/claude/conductor/int17_k5`)
  and K6's `CensusLocalStep5At991.lean` (`int17_k6`) leave the boxes `(719,161,2,1,2)`, `(322,1438,1,1,2)` and
  `(991,263,2,2,1)`, `(526,1982,1,2,1)` (positive-integer classes of the Lean pairs `P0, P8, P4, PL, PU`). With
  `PL = (1+i)·conj(γL)` and `PU = (1+i)·γU` (checked by sympy) and `P0 = α0`, `P8 = α8`, `P4 = γ4`, L12's survivors map to
  exactly these boxes, and to the Lean classes of the points `(0,1)`, `(1,0)` computed from the Lean definitions. **Same
  surviving tuples.** (809,409) has no Lean certificate; there L12 agrees with `indep_class.txt` only.
- Not a new method: the chain (`SECOND_DESCENT_CHAIN.md` step 3) already lists five implementations of this step
  (`gauss_descent.py`, `tuple_descent.py`, `indep_class.py`, `r12a/local_bf.py`, `referee_z21/my_local.py`), and L12 uses
  the method of `indep_class.py`. The note's title "a second implementation" is wrong; fixed to "another implementation".
  The independent evidence is the Lean certificates (a different method: residue lines modulo 8, 5, 13, 17, 41 and 8, 5,
  41, kernel-checked by the builders' GitHub runs).

**Verdict: holds** (computed, exact; tier D).

## Fixes applied (z52 as integrator)

1. `experiments/l8-hc-extend/NOTES_L8.md`, "Proposed CI lines": the patch put the `l8_sum.py` and `sha256sum` lines after
   the closing fence, which turned the next paragraph into code; the fence now closes after them. An integrator's note and
   the three extra C-vs-Python windows added.
2. `experiments/l6-els-sieve/NOTES_L6.md`, the round-20 result: "*(conditional on LL-2 and LL-5, which the rule in the
   wheel uses; otherwise computed, exact)*" → "*(conditional on LL-2 and LL-5, which the rule in the wheel uses; otherwise
   computed, exact; the tables and the exact stage rest on `good_model` and `exact_local`, which this folder does not
   re-prove; review z52: holds)*". An integrator's note added.
3. `experiments/l12-five-class-step3/NOTES_L12.md`: title "a second implementation" → "another implementation"; status
   "by a second program written from the prose" → "by one more program written from the prose (the chain lists five
   others)"; an integrator's note added. `README.md` for the new folder written.

Text (the brief's item 3): `LEDGER.md` rows (HC1), (HC2) (bounds `10⁸`, `10¹¹`, with what rests on what), "L6 extended"
(round 20 added); `NOVELTY.md` SEV-06, SEV-07, the SEV-07 sentence of section 1, LOC-27 (new) and the provenance
sentence of section 4; the READMEs of `l6-els-sieve/`, `l8-hc-extend/`, `l12-five-class-step3/`, `referee_z52/`;
`MAP.md`; `CHANGES.md` (a seventeenth-run item and the lead line). Tiers unchanged (D); status words "computed (exact)".
**`scripts/check_counts.py` rule C7 inverted:** it refused any sentence with "(HC1)" and "10⁸" that did not say running /
not finished / recount / not claimed / began (written while the sweep ran). It now refuses an undated sentence with
"(HC1)" and "10⁸" that says the sweep is unfinished ("running", not "long-running"; "not finished"; "nothing beyond
10⁷ is claimed"; "5.3·10⁷"), unless dated or naming run 16 or round 18/19 or "at the end of the run"; its negative test
and two accepted sentences changed accordingly. The conductor should confirm this change. `check_counts.py` and
`check_links.py` pass on the final tree.

## Proposed CI lines (times on this machine, 2 shared cores)

Fast (for `research.yml`):
```
T=$(mktemp -d)
python3 -I -B experiments/l8-hc-extend/l8_sum.py experiments/l8-hc-extend/data > /dev/null                         # < 1 s; exits 1 on a gap or an event
(cd experiments/l8-hc-extend/data/hc1 && sha256sum -c --quiet SHA256SUMS) && (cd experiments/l8-hc-extend/data/hc2 && sha256sum -c --quiet SHA256SUMS)   # < 1 s
gcc -O2 -o "$T/hc1c" experiments/referee_z52/z52_hc1_count.c && "$T/hc1c" 100000000 > "$T/hc1c.txt" && python3 -I -B experiments/referee_z52/z52_l8_compare.py "$T/hc1c.txt" experiments/referee_z52/pi41_a.txt experiments/referee_z52/pi41_b.txt   # 5 s; exits 1 unless all 100 (HC1) blocks and the 10 (HC2) ranges agree (the prime counts are the committed sieve output)
python3 -I -B experiments/l12-five-class-step3/l12_step3.py > "$T/l12" && cmp "$T/l12" experiments/l12-five-class-step3/l12_step3.txt && test "$(grep -c 'only the two degenerate tuples survive' "$T/l12")" = 3   # 11-16 s
python3 -I -B experiments/referee_z52/z52_l12_compare.py experiments/l12-five-class-step3/l12_step3.txt scripts/second_descent/indep_class.txt > /dev/null   # 2 s; exits 1 on a difference
printf 'S 224032728 55281971\n' > "$T/lg1" && python3 -I -B experiments/l6-els-sieve/l6_exact.py '2,1,1,7;2,1,14,2' "$T/lg1" | grep -cF 'first good prime above 1153 that excludes it: [(1277, 1)]' | grep -qx 2   # 1-3 s
python3 -I -B experiments/referee_z52/z52_l6_local.py selftest > /dev/null                                       # 2 s; exits 1 if a planted point is excluded
python3 -I -B experiments/l6-els-sieve/l6_tables.py 2,1,1,7 1153 "$T/tab1153" > /dev/null && python3 -I -B experiments/referee_z52/z52_l6_check.py tables "$T/tab1153" 2000 2 > /dev/null   # 6 s + 8 s; exits 1 if a table exclusion is not confirmed
```
Longer (a full-CI job or none):
```
python3 -I -B experiments/l12-five-class-step3/l12_step3.py selftest > "$T/l12s" && cmp "$T/l12s" experiments/l12-five-class-step3/l12_selftest.txt   # 72-110 s
python3 -I -B experiments/l8-hc-extend/hc2_indep.py range 1000000000 100000000000 2 > "$T/k2" && cmp "$T/k2" experiments/l8-hc-extend/data/hc2/k2_1e9_1e11.txt   # 113-161 s
gcc -O2 -o "$T/hgm_sweep" experiments/research-pairing/hourglass_fixed_cofactor/hgm_sweep.c -lm && "$T/hgm_sweep" 10000000 11000000 > "$T/h1" && cmp "$T/h1" experiments/l8-hc-extend/data/hc1/sweep_10000000_11000000.txt   # 6 min (5.3e7 block: 501 s; 9.9e7 block: 618 s)
python3 -I -B experiments/l6-els-sieve/l6_exact.py '2,1,1,7;2,1,14,2' experiments/referee_z52/sample20.txt > "$T/e20" && test "$(grep -cF '  pairs    [20, 0]' "$T/e20")" = 2 && test "$(grep -c '^  bad      \[0, ' "$T/e20")" = 2   # 185 s
gcc -O2 -o "$T/pi41" experiments/referee_z52/z52_pi41.c -lm && "$T/pi41" 1000000000 10000000000 9000000000 | cmp - experiments/referee_z52/pi41_a.txt && "$T/pi41" 10000000000 100000000000 10000000000 | cmp - experiments/referee_z52/pi41_b.txt   # 341 s
```
(the sieve part 0 line of `NOTES_L6.md`: 1115 s here; `l6_exact.py` on all 423: about 95 min; neither for CI.)

## Not done

- The other 86 (HC1) blocks, the 20 (HC2) `k = 1` jobs (about 8.3 core-hours), the other 63 L6 sieve parts, the L6 exact
  stage on all 423: not rerun.
- No prior-art search (no claim of novelty is made or changed; the NOVELTY rows say the earlier searches were made for the
  earlier bounds).
- The K5/K6 Lean files were read, not built (no Lean here); their kernel checks are the builders' GitHub runs.
- `docs/SECOND_DESCENT_CHAIN.md` step 3 does not list L12 (not asked; it adds no method).

## Addendum: `hgfix_k1.c` against `hc2_indep.py` near `10¹¹`

Above `10⁹` the case `k = 1` had been run only by `hgfix_k1.c`. Its counters were compared with those of
`hc2_indep.py` (Python, the second implementation, with `k = 1`) on five windows (`z52_hc2_window.sh`,
`hc2_windows.txt`): `(10⁹, 10⁹ + 2·10⁵]`, `(1.23456·10¹⁰, 1.23458·10¹⁰]`, `(4.5·10¹⁰, 4.50002·10¹⁰]` and the top of the range,
`(99,999,800,000, 10¹¹]` in two pieces: 17,106 primes; `pk`, `with_cand`, `cands`, `fourth`, `tests`, `zeroC`, `sols` all
equal (233 s), no `deferred`. (`hc2_indep.py`'s `range` mode with `KMIN = 1` walks every prime from 5, so near `10¹¹` it is
not practical: a first attempt ran for 35 min and was stopped; the script passes the window's primes one by one
instead.) So above `10⁹` the C program agrees with an independent implementation wherever it was compared; the rest
still rests on it alone.
