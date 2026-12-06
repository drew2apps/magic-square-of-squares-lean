# L3: the smallest killing good prime, against the height of the ratio

Written by an AI model; not read by a person. Experiment, not counted. Nothing here changes the census. Reviewed by a
separate AI agent (z31, run 14, `reviews/review_z31.md`): the table holds; text fixes applied.

`l3_table.py` reads I2's `i2_residual.jsonl` (every ratio of G2's and H2's lists whose bad primes leave a nonempty
four-class set S: 3,876 ratios) and, for each, P = the smallest good prime such that the bad primes and the good
primes ≤ P empty S. It checks that P = max over the tuples of the first good prime that kills each, and equals the
file's `killing_prime`. Output: `l3_table.txt` (by dyadic range of m) and `l3_plot.svg` (P against log₂ m).

## Bottom line

- **Every kill is at a small prime.** P ≤ 229 for all 3,876 ratios (complete for the ratios m ≤ 30000 that need a good prime, as
  complete as G2's input lists and H2's exhaustive range; a sample of 132 above); the largest is 229, at (25789, 12060)
  (H2's exhaustive range, |S| = 2). P takes only the 20 values 17, 29, 37, …, 229, all ≡ 1 (mod 4); 29 is the
  commonest (1,592), and the median per dyadic range is 29 to 41 where there are many ratios. *(computed, exact,
  from I2's file)*
- **The largest P per dyadic range rises with the number of ratios, not clearly with m:** 101 at 2¹⁰–2¹², 181 at
  2¹²–2¹⁴, 229 at 2¹⁴–2¹⁵ (2,601 ratios), then at most 137 in the sampled ranges above m = 30000 (132 ratios, up to
  m ≈ 2·10⁸, largest P 137 at (1481431, 1153000)).
- **What it doesn't show.** Above m = 30000 the ratios are H2's biased hunt, a few per range, so the table can't say
  how large P gets there. No small cap on P is known. H3's "P ≤ 1153" (quoted in REPORT_H2) was withdrawn by
  review z8 (wrong curve: the curve of a label vector has genus 129). By z8's argument (Hasse–Weil, quoted;
  LEDGER.md) a good prime can remove a tuple only if p ≡ 1 (mod 4) and 17 ≤ p < 67,583, or empty a ratio only if
  p ≡ 7 (mod 8) and p < 1154, so P < 67,583 for every ratio that good primes empty; round 8's Proposition N
  (`local_laws_and_pairings/good_prime_mechanism/`, reviewed by z29) gives ratios that no prime below any given bound
  empties. The table is for the four-class sets; the five-form residual sets (round 6's
  `five_form_pairing/`) are not available here. The smallest single good prime that empties S by itself is a
  different number and is not in I2's file.

## Proposed CI line

```
python3 -I experiments/local_laws_and_pairings/smallest_killing_prime/l3_table.py   # under 1 s, prints the table and '# matches' twice
```
