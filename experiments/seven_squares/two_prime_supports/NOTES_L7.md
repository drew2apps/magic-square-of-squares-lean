# L7: seven squares, two primes, the open supports of Theorem S2 (round 16)

Written by an AI model, not read by a person. Experiment (tier D), not counted. Nothing here changes the census.
Reviewed in run 15 by a separate AI agent (z36, part B, `reviews/review_z36.md`): candidate generation is complete
given S2(a), (b) and S2's size bounds (not S2(c), (d)); if S2(a) or (b) failed, the range claims would fail (L4's
unconditional ranges are unaffected); CI fixes applied.

The question is the one of L4 (`experiments/seven_squares/few_centre_primes_search/NOTES_L4.md`): a configuration of seven squares
e², e² ± x₁, e² ± x₂, e² ± (x₁ + x₂) whose centre root is e = p^k q^l, p ≠ q primes ≡ 1 (mod 4). L4 searched every
such e with q < 10⁶ and k, l ≤ 6 without using Theorem S2. Here Theorem S2(b) is used to search much larger primes for
k + l ≤ 4. Every range below is **conditional on Theorem S2(a), (b)** (`seven_squares/sunit_r2/SUNIT_R2.md`:
written proofs, reviewed by z27 and z28, not kernel-checked); the decision of each candidate is exact.

## Bottom line

- **None found.** *(conditional on Theorem S2; each candidate decided in exact integers)*
  - every e = t^k·r with k ∈ {2, 3}, r < 10⁹ (any t; S2 gives t < r): the open supports of (k, l) = (2, 1) and (3, 1)
    with q < 10⁹, and by renaming those of (1, 2) and (1, 3) with p < 10⁹;
  - every e = p²q² with max(p, q) < 10⁸: all 8 open supports of (2, 2). For the supports with g ≥ 1 (six of the
    eight) only q < 10⁸ is needed, and for those with h ≥ 1 (also six of the eight) only p < 10⁸; so for each support one
    bound on one prime suffices, the other prime limited only by S2's p < 2q², q < 2p²;
  - so the l = 1 supports go to 10⁹, ten times the asked 10⁸, and the (2, 2) supports to the asked 10⁸.
  - Times any g whose primes are 2 or ≡ 3 (mod 4) (Lemma 2 of NOTES_L4).
- **What it covers, support by support** (the open supports for k + l ≤ 4 listed in `s2_patterns.txt`, 24 of the
  1,654; S2's shapes and divisibilities below):

  | (k, l) | open supports | divisibility used | complete for |
  |---|---|---|---|
  | (2, 1) | 2 (2a, v_c = (1, ±1); g = 1) | p² ∣ Re or Im σ⁴ | q < 10⁹ |
  | (3, 1) | 6 (2a with v_c = (1, ±1), (2, ±1); 2b with v_b = (3, 0), v_c = (2, ∓1); g ≥ 1) | p² ∣ Re or Im σ⁴ (2a), σ² (2b) | q < 10⁹ |
  | (1, 2), (1, 3) | 2, 6 (the mirrors: h ≥ 1) | q² ∣ Re or Im π⁴, π² | p < 10⁹ |
  | (2, 2) | 8: [(1,−2),(2,−2),(2,2)], [(1,2),(2,−2),(2,2)] (2a, g = 1, h = 0); [(1,∓1),(2,−2),(2,2)] (2a, g = h = 1); [(1,−2),(2,−1),(2,2)], [(1,2),(2,−2),(2,1)] (2b, g = h = 1); [(2,−2),(2,∓1),(2,2)] (2a, g = 0, h = 1) | p² ∣ Re or Im σ⁸ (2a), σ^(2u), u ≤ 3 (2b); or q² ∣ the same of π | q < 10⁸ if g ≥ 1; p < 10⁸ if h ≥ 1 |

  (1, 1) has no open support (e = pq is excluded by Theorem S2(d); tier C, a written proof read only by AI agents).
- The supports with k + l ≥ 5 are not covered here (they are covered for q < 10⁶, k, l ≤ 6 by L4, without S2).

## How it works

- **The reduction** (S2(b)). In shape 2a, p^(2g) divides Re or Im of σ^(4l) and q^(2h) divides Re or Im of π^(4k),
  g = k − α, h = l − |β|; in 2b, p^(2g) divides Re or Im of σ^(2u), u = l − β_b ∈ [1, 2l − 1], g ≥ 1, and q^(2h)
  divides Re or Im of π^(2u′), u′ ≤ 2k − 1, h ≥ 1. A support is never a corner, so g ≥ 1 or h ≥ 1. Also p < 2q^l and
  q < 2p^k.
- **Factors.** For σ = c + di (c > d > 0, a = c² − d², b = 2cd, A = a² − b², B = 2ab), Re and Im of σ², σ⁴, σ⁶, σ⁸
  are products of the ten factors c, d, c − d, c + d, c² ∓ 2cd − d², a² − 3b², 3a² − b², A ∓ B, pairwise coprime away
  from 2 and 3 within one power. So a prime t ≡ 1 (mod 4) with t² dividing one of the parts divides one factor
  twice.
- **Finder** (`l7_find.c`). For every prime r ≡ 1 (mod 4) in the range, every factor (six for DEG = 2: σ², σ⁴; ten
  for DEG = 4: up to σ⁸) is divided by every prime up to the cube root of what is left; the rest is 1, a prime, a
  product of two primes or the square of a prime, the last found by an exact integer square root. It prints every
  prime t ≡ 1 (mod 4), t ≠ r, with t² dividing a factor and 2t³ > r (from q < 2p^k with k ≤ 3). If a solution has
  g ≥ 1 its pair is printed when r = q; if h ≥ 1, when r = p (the same factors of π).
- **Exact decision** (`l7_check.py`). For each pair {t, r} printed, every centre t^a·r^b with a, b ≥ 1, a + b ≤ 4
  (both orders): the whole deviation set and every relation u + v = w in it, by `l4_exact.dev_set` and `relations`
  (exact integers, the same code as L4).

## Checks

- **Brute force** (`l7_brute.py`, independent of the factor split): Re and Im of σ², σ⁴ (and σ⁶, σ⁸) as Python
  integers, each factored whole by sympy. Same pairs (t, r) as the finder, same SHA-256: DEG = 2, r < 20,000 (16
  pairs) and r < 200,000 (56); DEG = 4, r < 3000 (26) and r < 30,000 (74). *(computed, exact)*
- **Planted controls** (`l7_find plant`): two factors t₁²·c and t₂² per prime r (t₁ near r^(1/3), found by trial
  division; t₂ near √(2r), found by the square root). All found: 2,248 of 2,248 (DEG = 2, r < 20,000) and 420 of
  420 (DEG = 4, r < 3000).
- **Relation test** (`l7_check.py --selftest`): a value x₀ + x₁ planted in the deviation sets of 5²·13, 5·13² and
  17²·29 is reported as a relation at 3 of 3 centres.

## Runs

| run | primes r | factors | candidates | time |
|---|---|---|---|---|
| `l7_find find 2 0 1000000000` | 25,423,491 | 152,540,946 | 6,647 | 151 s |
| `l7_find find 4 0 100000000` | 2,880,504 | 28,805,040 | 7,361 | 129 s |

`l7_check.py` on both: 14,008 candidate lines, 12,189 distinct prime pairs, 73,134 centres decided exactly (95 s):
no relation, nondegenerate or degenerate. Outputs in `runs/l7/`; `l7_find.c` sha256 in `runs/l7/source.sha256`,
compile line in `runs/l7/compile.txt` (`gcc -O2 -Wall -o l7_find l7_find.c -lm`, gcc 13.3.0).

## Relation to L4 and to prior art

- L4's two-prime ranges (q < 10⁶ with k, l ≤ 6, and more) need no theorem. L7's are larger for k + l ≤ 4 but rest on
  S2(b). In the overlap (both primes < 10⁶) both find nothing.
- Prior art (review z35, `REFERENCES.md`): e = p^k and e = pq for seven squares (Lemma R1, Theorem S2) are in
  Voronsbekher's preprint (Zenodo, 13 August 2026, unrefereed); github.com/uwe-schwarz/magic-squares-of-squares
  (AI-generated, unrefereed) claims no two-prime centre root for **nine** squares, all exponents. The seven-square
  two-prime case searched here is open in every source review z35 read, except for `e = p²q`, claimed impossible for all
  primes, and `p³q`, `p²q²` in part, by github.com/Igkerdouki/magic-square-congrua (7 September 2026; computer-assisted,
  unaudited; review z44). L7 uses none of these claims beyond
  Theorem S2 as stated in this repository.

## Proposed CI lines

```
T=$(mktemp -d)    # binary and outputs here, never into the tree (review z36)
gcc -O2 -Wall -o "$T/l7_find" experiments/seven_squares/two_prime_supports/l7_find.c -lm
"$T/l7_find" find 2 0 200000 > "$T/F2" && python3 -I -B experiments/seven_squares/two_prime_supports/l7_brute.py 2 200000 "$T/F2" | grep -q AGREE   # about 3 s
"$T/l7_find" find 4 0 30000 > "$T/F4" && python3 -I -B experiments/seven_squares/two_prime_supports/l7_brute.py 4 30000 "$T/F4" | grep -q AGREE     # about 4 s
"$T/l7_find" plant 4 0 3000 > "$T/P4" && test "$(grep -c '^P ' "$T/P4")" = "$(sed -n 's/.*planted=\([0-9]*\).*/\1/p' "$T/P4")" \
  && python3 -I -B experiments/seven_squares/two_prime_supports/l7_check.py --plant "$T/P4"                          # under 1 s
python3 -I -B experiments/seven_squares/two_prime_supports/l7_check.py --selftest                                    # under 1 s
```
(The plant line checks that the number of "P" lines equals the SUMMARY's `planted` (review z36: the earlier line did
not), then the exact stage on the planted pairs.)
