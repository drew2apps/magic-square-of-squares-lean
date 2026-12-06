Written by an AI model, not read by a person.

# CHECK_FC: hostile review of `../hourglass_fixed_cofactor/FIXED_COFACTOR.md` (Theorem FC), `hgm.py`, `hgm_sweep.c`, `../hourglass_fixed_prime_power/hgfix.py`

Theorem FC of this record is Theorem HC of FIXED_COFACTOR.md revision 3 (and (C1), (C2), Step C0 are (HC1), (HC2), Step 0 there; renamed on integration, run 15, review z37).

Review session "chkfc", 28 November 2026. Tier D: this review was written by an AI model and has not been read by a
person. The reviewed files were copied and not modified. Verdict words: **holds** (the argument was re-derived line
by line and nothing was found against it), **gap** (true as far as I can see, but something needed is not written),
**wrong** (false as written). "Tested on N cases" means N distinct cases in the scripts of this folder (`NOTES.md`).

## Verdict

**Theorem FC: holds with fixes.** The reduction (§1), Lemmas 1 to 3 and Steps C0, A, B (§3) are correct and complete;
I found no missing case. One sentence of the statement is false as written (finiteness, F1), two reductions used by
(C1) are not written (F2), and several sentences claim more than the files show (F3 to F8). No computation
contradicted the theorem or the programs: 0 mismatches in either direction in every comparison below.

## Fixes (location, what to change)

- **F1, wrong as written, §0 statement of Theorem FC ("The set of triples … is finite") and §3 "Finiteness".** If one
  configuration with centre root `M q^l` exists, multiplying it by `q^{2j}` gives one with centre root `M q^{l+j}` for
  every `j`, and a configuration with centre root `M` is a triple `(q, 0, ·)` for every prime `q`. What §3 proves is:
  the set of triples with `l ≥ 1` *and two lines with `n = l`* (not all deviations divisible by `q²`) is finite and is
  the output of Steps A and B; the configurations with centre root `M` are the output of Step C0; every other
  configuration is a `q`-power multiple of one of these. State it that way.
- **F2, gap, §1 reduction paragraph, used by (C1) "every prime q".** Two cases are not written: (a) `q ≡ 1 (4)` with
  `q | M`: move the `q`-part of `M` into `q^l`; `M / q^{v_q(M)}` is again `≤ 10⁶` and is in the sweep with `q ∤` it.
  (b) the largest divisor of `M` with primes `≡ 1 (4)` equal to `1` (e.g. `M = 1, 2, 6`): `𝒲/±` has one element, so
  Steps A, B, C0 are empty; the C sweep starts at `M = 5` and never treats this case. Both are one-line arguments,
  but (C1) as stated depends on them.
- **F3, evidence, `sweep_0_1000000.txt`.** The stored file was written by an earlier build of `hgm_sweep.c` (its
  `COUNTERS` line has no `vsum=`, `pure=` fields; file time 12:59, source 13:00). A rerun from the current source
  (`sweep_rerun_0_1000000.txt` here, 81 s CPU) has no event line and agrees on all 14 shared fields; the two new
  fields are `vsum=12868428 pure=0`. Replace the stored file.
- **F4, wording, `NOTES.md` "The C program's 128-bit ranges are argued in comments" and §5 "ranges stated in the
  source".** The source only asserts `hi <= 10^7`. The argument (checked here by reading): `|w| ≤ M`, `|W| ≤ M²`,
  `|H|, |H′| ≤ 3M²` (64-bit signed up to `M ≈ 1.7·10⁹`), `N(f) ≤ 4M²` (64-bit), `pr³ ≤ 4M²·(1+ε)` (64-bit),
  products in `rot` `≤ 4M³` and `N(prim) ≤ 9M⁴ ≤ 9·10²⁸ < 2¹²⁷` (128-bit). So `10⁷` is safe; write this in the source.
- **F5, wording, §0.** (C1) "range extended to the value stated in §5 if that run finished" is not a result; (C2)
  "see §5 for the larger run" points to a section with no two-prime row; "an independent implementation" should be
  "a separate implementation of the same argument" (same session, same helper code, same proof).
- **F6, wording, §3 Step A, "(Im H = 0 is the case l = 0, Step C0.)".** Say instead: for `l ≥ 1` a relation forces
  `N(g) = q^{4l} > 1`, so triples with `N(g) = 1` are dropped; centre root `M` is Step C0, which works with lines up to
  conjugation. Nothing is lost by the skip.
- **F7, wording, §5 row `control_m.py`.** Its brute force builds the lines from the same lists `W` as `solve_M`
  (`hgm.reps`), so it does not test §1. An independent one is `brute_lines.c` here.
- **F8, wording, `../hourglass_fixed_prime_power/NOTES.md`.** "min(p^k, q^l) at most the bound" also uses: a prime
  `2` or `≡ 3 (4)` in the centre divides out (unstated there). `sweep_1e9_part.txt/.time` are empty files.
- **Remark (no error), §3 Step B (ii).** For `w₁, w₂` of equal norm, `N(w₁ ± u w₂) = N(gcd)·c·t²`, `c ∈ {1, 2, 4}`, so
  "`q² | N(f)`" is the same as "`q | N(f)`, `q ∤ 2M`": the square-factor filter removes almost nothing (16 203 443
  candidate pairs for 17 243 540 signed pairs in the sweep). The bound `q ≤ 2M` and finiteness are unaffected.

## 1. Proof reading, item by item

| item | verdict | note |
|---|---|---|
| §1 `e² ± x` squares ⇔ `x = 2uv`, `u² + v² = e²`, `u > v > 0`; `x = Im G²` | holds | `u, v = (s ± t)/2`; `e² − x = 0` impossible |
| lines = `G` up to units and conjugation, `x` determines the line | holds | tested: no two lines of one centre with equal deviation in 1525 cases and in all `e ≤ 10⁵` |
| reduction for `r = 2`, `r ≡ 3 (4)` | holds | tested on 174 924 pairs `(e, r)`, `e ≤ 10⁵`: deviations of `e` = `r²` · deviations of `e/r` |
| `q \| M`; cofactor part `1` | gap | F2 |
| parametrisation `(W, n)`, `0 ≤ n ≤ l`, complete, no double counting; equality of `(W, n)`, `(W′, n)` | holds | number of lines `(τ(2l+1) − 1)/2` equals the brute-force count in 1525 of 1525 cases |
| Lemma 1 and "every configuration is a `q`-power multiple of one with `n₁ = n₂ = l`" | holds | tested on 91 476 pairs `(e, q)`: deviations divisible by `q` are divisible by `q²` and are `q²` · deviations of `e/q` |
| Lemma 2, Lemma 3 | holds | Lemma 2 needs the common absolute value `≠ 0` (it is `M²`) |
| Step C0 | holds | distinct lines ⇔ distinct deviations |
| Step A: `N(g) = q^{4l}` necessary; skip of `Im H = 0`; unordered triples; signs `(1, ±1, ±1)` | holds | F6 wording. `W` and `W̄` are different elements of `𝒲/±`, hence different lines for `n ≥ 1`: the "third line conjugate to line 1" case is inside Step A |
| Step B (i) `σ̄^{2h} \| κ`, hypothesis `4l ≥ 2h` | holds | `h ≤ l` |
| Step B (ii) factorisation, coprimality at `σ̄` | holds | common divisor divides `2w₁`, `N(2w₁) = 4M²` prime to `q`; `q` odd |
| Step B (iii) `H′` integral, `≠ 0`, equivalence, `l = h`, `Im W₃ = 0` | holds | `W₃` may equal `W₁` or `W₂` (smaller `n`, another line); text and code allow it; pair `(W₁, W₂)` need not be ordered (`κ` symmetric up to sign) |
| "two deviations equal" | holds | excluded by `0 < a < b`; three distinct lines with a signed relation give seven distinct positive squares, nothing more is needed |
| finiteness | wrong as written | F1 |

## 2. Independent brute force (no Gaussian factorisation, nothing from `hgm.py`/`hgfix.py`)

`brute_lines.c`: all `u > v > 0`, `u² + v² = (M q^l)²` by a direct walk, for the 88 cofactors `M ≤ 700` with prime factors
`≡ 1 (4)`, `q ∈ {5, 13, 17, 29, 37, 41}`, `q ∤ M`, `l ≤ 3`: 1525 cases, 15 963 lines (705 cases recomputed in pure Python).

- Weight 1: 128 378 pairs of deviations, **0** relations `x₁ + x₂ = x₃`; `solve_M` on the 88 cofactors: 0 solutions.
  Also all centre roots `e ≤ 10⁵` (`brute_all.c`): 351 000 pairs, 0 relations.
- (a) small weights: 138 fractions `(x₁ + x₂)/x₃` with numerator, denominator `< 50`, prime to `q`. For all
  88 × 138 = 12 144 pairs (M, weight): expected set (both unweighted deviations prime to `q`; not an identity of
  Gaussian squares) 89 configurations (88 of Step-A shape, 1 of Step-B shape), `solve_M` returns **89, missing 0,
  extra 0**. Not expected and not returned: 4017 relations of other shapes (multiples, or weight on an `n = l` line
  next to an `n < l` line), 1041 identities (Lemma 2 fails with weights; `solve_M` counts them as `zero`).
  Beyond the window `solve_M` returned 29 more (24 with `q` dividing the weight, 5 with `q` outside the list), all 29
  confirmed directly; none with `l > 3`.
- (a′) Step-B shapes with unrestricted weight: 937 distinct (M, weight) on 22 cofactors (25 with third line `n = 0`,
  912 with `0 < n < l`): `solve_M` returns **937 of 937, extra 0**.
- (b) `solve_fixed` on the 64 prime powers `p^k ≤ 700`: small weights, 8832 calls, expected 2, found 2, extra 0;
  shape weights (all 1404 from shape 2a, every third of 16 306 from shape 2b), 6840 calls, expected 6778
  (2a: 1260 + 78 + 2; 2b: 3645 + 1793), **found 6778, extra 0**; against `solve_M` on shape 2a, all `l`: 1340 common,
  0 only on one side. `solve_M` cannot be compared with `solve_fixed` on shape 2b (its Step-B weight sits on the
  `n < l` line, that of `solve_fixed` on an `n = l` line); there each was compared with the brute force only.
  Default candidate list (`qlist = None`): 1340 of 1340 shape-2a configurations found (80 of them with `|n₃| < l`).

## 3. The C program

Read against `hgm.py` line by line: same algorithm; differences are the order of the `W` list and the square-factor
search. Trial division up to `pr³ > n` leaves `1`, a prime, a prime square or a product of two distinct primes, so the
perfect-square test finds exactly the remaining `q` with `q² | n`: holds. `is_fourth` (filters mod 16, 5, 13, then
exact): holds. `rot` (multiply by `σ²`, divide by `q`; succeeds iff `σ̄` divides): holds. Event conditions: a genuine
Step-A solution has root `q^l` prime to `M`, `Im H ≠ 0`, `N ≠ 1`, so the filters `gcd(root, M) == 1`, `hi == 0`, `N == 1`
cannot drop it; `v == 0 && Im W = 0` drops only a third deviation `0`. `verify_flags.py` repeats the arithmetic of
`hgm.py` and would confirm a genuine line. Integer ranges: F4.

Tests: (i) weighted copy of the C file (four textual changes) and of `verify_flags.py`, nine weights, `M ≤ 700`:
52 `A4` lines and 18 `B` lines printed, **all 70 confirmed**, giving 32 configurations = the 32 of `solve_M`; nine
counters equal for every weight; `C0` path with five weights: 7 lines = the 7 brute-force pairs. (ii) unmodified C
against `solve_M` on `(999000, 10⁶]` (78 cofactors) and `(9999000, 9999300]` (21 cofactors): 12 counters equal.
(iii) rerun to `10⁶`: F3; `M`, `tau`, `maxtau`, `triples`, `pairs` recomputed from a sieve, equal.
So: the event path prints and is confirmed on synthetic positives; on real data it has still never fired.

## 4. Corollaries

- (C1) from "0 events for all eligible `M ≤ 10⁶`": **holds given F2** (`q` = 2 or `≡ 3 (4)`: divide out, land on Step C0
  of the eligible part; `q | M`: F2(a); eligible part 1: F2(b)). The "Equivalently" sentence is correct.
- (C2) from `solve_fixed` over prime powers `≤ 10⁸`: **holds as a reduction** (shapes 2a, 2b are all configurations
  primitive at both primes; non-primitive ones divide down to a smaller prime power in the same sweep or to a
  one-prime centre). The `10⁸` run itself was not repeated; its count of prime powers, 2 881 182, was recomputed.

## Not checked

§6 (prior art, the counts quoted from the other repository); the `10⁸` and `10⁹` runs of `sweep.py`; any sweep of
`hgm_sweep` beyond `10⁶`; the placeholders; the round-10 files the notes cite; the default candidate list of
`solve_fixed` for shape 2b (re-derived by hand and their `control.py` rerun, 0 of 456 outside the list, but not tested
against my brute force); other compilers or platforms; no Lean. This review is itself unreviewed.
