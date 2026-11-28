Written by an AI model (z31), not read by a person.

# Review z31 — reproducibility + independent re-implementation (L4, L2', L3), run 14

Started: Sat Nov 28 14:59:50 UTC 2026

## 1. Provenance of the L4 run outputs (item 3)

Script: `/home/claude/conductor/z31/audit_parts.py` (my own; sieves the primes ≡ 1 mod 4 itself, recomputes
C(np, 2), the j % K split, centres = pairs·A·B, values = pairs·Σ_{a,b}(2(2b+1) + 2(2a+1)), and requires every part
file to end in exactly one SUMMARY line, to contain only CASE3 lines besides, and its SUMMARY to appear verbatim in
`l4_runs.txt`).

- All six two-prime runs (twop1e4, twop1e5_10, twop3e4_30 in cp1; twop1e5_30 cp2; twop3e5_10 cp3; twop1e6_4 cp4):
  every part 0..K−1 present exactly once, no duplicate, no missing; prime counts 609 / 4783 / 1611 / 4783 / 12980 /
  39175 equal my sieve; pairs, centres, values equal my recomputation; cand = deg = coll = 0 in every part; CASE3 line
  counts equal the case3 fields (7,074 / 566 / 8,425 / 10,048 / 609 / 41), no duplicate CASE3 centre. **holds.**
- The two one-prime SUMMARY lines: primes 39,175 and 49,961, centres and signed-value counts recomputed: **holds.**
- Every SUMMARY line quoted in `l4_runs.txt` is in a part file and vice versa (0 extra). **holds.**
- Times: sums of times.txt are 616, 2,382, 4,371, 38,909, 20,398, 28,421 s. The notes say 620 s for twop 10⁴ 30 30
  [nit] NOTES_L4.md:84 ("620 s" → "616 s"); all others match exactly.
- Source hash: the four `source.sha256` files and all four `repo/` copies of `l4_search.c` have sha256 c03a616e…fe55,
  equal to the int14 tree. But the hash is one file per checkpoint written at hand-off, not a line inside each part
  file, and no binary hash is recorded, so "these parts were produced by this source" rests on the author's word
  [nit] (provenance, not correctness; the code I reviewed is the code in the tree).
- `resume_two.sh` (cp3, cp4): runs `part_i` only when `part_i.txt` is absent; each part writes `.tmp` and is renamed
  only on exit 0, so a part killed by the restart leaves no `.txt` and is rerun. times.txt of twop3e5_10 has 8 entries
  (parts 0–7, 531–583 s) before the restart and 24 (parts 8–31, 648–677 s) after, each part exactly once; run.log
  says "parts 0-7 were done". Consistent: **holds.** (twop1e5_30's run.log is empty; twop1e6_4 has none; nit only.)
- hash-table stamp `hst` is a 32-bit unsigned counter (l4_search.c:56) incremented twice per twop centre; the largest
  part has 383,660,368 centres (twop1e6_4), 7.7·10⁸ resets < 2³², so no wrap in any run (and a wrap would only cost
  probes, not hits). **holds.**

## 2. Independent re-implementation (item 2)

`/home/claude/conductor/z31/z31_indep.py` (mine, from the prose; does **not** use the Gaussian-power
parametrisation): for each centre root e it takes every solution of s² + t² = 2e² from PARI's
`qfbsolve(Qfb(1,0,1), 2e², 3)` (all solutions, primitive and not, PARI 2.17.4), forms D = {e² − s², e² − t²} ∖ {0},
asserts e² ∓ x are squares and −D = D, then checks exactly: |D| = (2a+1)(2b+1) − 1; Lemma 3's counts
(#{x : p ∤ x} = 2(2b+1), #{x : q ∤ x} = 2(2a+1), |Bo| = 4; one prime: exactly 2 deviations prime to p); every
u + v = w in D × D (unpruned); Σx² mod 2⁶¹−1; the CASE3 condition from the exact Bo.

| range | mine (exact, PARI sets) | `l4_search` (compiled here from the c03a616e… source) |
|---|---|---|
| two: p < q < 2000, a, b ≤ 3 (147 primes, 10,731 pairs, 96,579 centres) | values 2,317,896; checksum 659060597415477668; nondegenerate 0, degenerate 0; count/Lemma-3 failures 0; CASE3 17 | `two 2000 3 3 0 1`: values 2,317,896, checksum 659060597415477668, cand = deg = coll = 0; `twop 2000 3 3 0 1`: CASE3 17, **the same 17 centres** |
| one: p < 10⁴, a ≤ 20 (609 primes, 12,180 centres) | signed values 255,780; checksum 2108498086914813198; nondeg 0, deg 0; failures 0 | `one 10000 20`: 255,780, checksum 2108498086914813198, 0/0/0 |
| CASE3 only: p < q < 300, a, b ≤ 8 (25,984 centres) | 87 flagged, failures 0 | `twop 300 8 8 0 1`: 87, **identical set** |
| Lemma 2: 39 centres (one and two primes) × 21 multipliers g (2, 3, 4, …, 2·3·7·11, 4·9·19, 2³3³7²) | D(g·e) = g²·D(e) for 819 of 819 | — |

So: no relation in either range (**holds**, computed, exact, my own code); the C program's deviation sets agree with
an implementation that shares nothing with it but the definition (checksums equal), and its CASE3 flag is exactly the
case-3 condition on these ranges. Times here: 35 s, 10 s, 37 s; the C runs 0.2 s.

## 3. L4 soundness and completeness of `twop` (item 1)

Restated: e = g·p^a·q^b (b = 0 allowed), p < q ≡ 1 mod 4, g with primes 2 or ≡ 3 mod 4; a configuration is
u, v, w = u + v in D(e) with |u|, |v|, |w| pairwise distinct (this is the configuration of Lemma R1 / Theorem S1:
c² ± a, c² ± b, c² ± (a + b)).

- **Lemma 1: holds.** s + ti has norm 2e² with e odd, so exactly one factor 1 + i; (s + ti)² = ε²·2i·z² gives
  x = (t² − s²)/2 = ε²·Im(z²). Conjugation maps index i to its mirror, so D = {Im w_i : i ≠ centre} is closed under
  negation; |x| fixes {s², t²}, and equal {|s|, |t|} means associate or associate-to-conjugate, so distinct classes
  give distinct |x|, and only the centre index gives 0. My PARI sets confirm |D| = (2a+1)(2b+1) − 1 on 96,579
  two-prime and 12,180 one-prime centres (section 2).
- **Lemma 2: holds** (−1 is a non-residue mod r ≡ 3 mod 4; s² + t² ≡ 0 mod 8 forces s, t even). 819/819 exact checks.
- **Lemma 3: holds.** 2i·Im(w) = w − w̄; for k₁ ∈ {0, 2a}, w ≢ 0 and w̄ ≡ 0 modulo π (or π′), and 2i is a unit there,
  so p ∤ Im w; for 0 < k₁ < 2a, p² | w. If p divides two of x₁, x₂, x₁ + x₂ it divides all three and e, so p² | e² ± xⱼ
  (squares), p² | xⱼ, p | s, t: a configuration at e/p. Induction on a + b closes, provided the base b = 0 (or a = 0)
  is covered: for every run, q < Q ≤ 10⁶ and b ≤ 30 lie inside the one-prime run (p < 10⁶, a ≤ 60), and Lemma R1
  proves the base anyway. NOTES_L4.md:58 justifies the base only by "q < 10⁴ < 10⁶" (the first run) [fix, wording].
- **Lemma 4: holds** (x, 2x ∈ D gives five squares in AP; Fermat–Euler, quoted).
- **Completeness of the three cases: holds.** If at most one of the three is divisible by p and at most one by q, one is
  prime to both; call it u (any of the three can be u because the relation is a + b + c = 0 with −D = D and Pp, Qq
  closed under negation). The other two, y and z, cannot share p or share q: (neither, neither) and (neither, p-only)
  → case 1; (neither, q-only) → case 2 (or case 1 with v = z); (p-only, q-only) → case 1 with v = the q-only one;
  (neither, both) → CASE3. Mechanical check of all 16 admissible status triples: `z31/z31_cases.py`, 0 uncovered.
  The code's sets match: Pp = {k₁ ∈ {0, 2a}} × all k₂ (l4_search.c:123–125), Qq (126–127), Bo the 4 corners;
  pass 0 = case 1, pass 1 = case 2 (131–135); CASE3 (140–147) reduces π^{4a}, σ^{4b} mod p and mod q, mirror test
  `y != 3 − x` correct.
- **Residues: holds.** An exact relation holds mod M; T's elements have distinct indices, so a residue clash inside T sets
  `hcoll` (COLL, 0 in every part); the class test uses the index from the table, `cls(i) = min(i, MIR − i)`, which
  is the class of Lemma 1. `md`, `gm`, `π′ = (u, M − v)` checked; `Gs` products < 1.7·10¹² fit; array bounds
  (Pv/Qv ≤ 259 < 300, vals ≤ 4000 < 8000, pw ≤ 4·64) fine. In `plant` mode `MIR` is reset to 4a + 2
  (l4_search.c:95), which breaks the mirror classes for that control only — harmless (degenerate relations do not
  exist) but it means `plant` does not test the class logic [nit].
- **Planted relations beyond the bundle's controls** (`z31/z31_plant.c`: arithmetic, hash map, `relfind`, the Pp/Qq/Bo
  construction and the two-pass search copied verbatim from l4_search.c; only the planting loops are mine). The
  bundle's `twopplant` plants one pattern (u = Bo[0], v = Pp[1], pass 0, new class); its two/twop "agreement" on
  1,980 centres is agreement of two zeros. Mine, for every centre of `twop 100 6 6`, `twop 60 3 3`, `twop 30 12 2`,
  `twop 30 1 9`: every u ∈ Bo (4), every v in S, both passes, w appended with a new class / the class of u / of v / of
  −u, or written over every element of T (keeping that element's index); expected CAND iff the three classes are
  pairwise distinct, else DEG. 253,440 × 4 + 2 × 2,027,520 plants on `twop 100 6 6` (and the smaller ranges): **0
  wrong**, no spurious COLL, baseline 0. CASE3 flag loop with forced residues u + v ≡ 0 mod p, q for every ordered
  pair: 31,680 plants, 0 wrong (fires iff v ∉ {u, −u}). Mode two (`relfind`): every (x, y), new class, class of u,
  and overwrite of a sample of z ∉ {x, y}: 19,344 + 19,344 + 53,214 plants on `two 20 3 3`, 0 wrong.
  CASE3 itself is not plantable through residues; it is checked instead by the exact comparison of section 2 (the
  flagged sets are identical on two ranges).
- `l4_brute.py` reruns here: `all checks agree`, `# l4_brute.txt matches`, 39 s CPU (61 s wall on the shared
  container); the bundle says about 30 s.

Verdict L4 two-prime runs: **holds** as stated (no configuration with e = g·p^a·q^b in the six ranges), computed,
exact-certified; the soundness of the pruning is a written proof I checked, and the code implements it.

## 4. L2′, exceptional family (item 4)

- Reran `exc_compare.py` (compiles exc_search.c a336bc6b…): `all runs agree with the brute force`,
  `# exc_compare.txt matches`, 8.9 s CPU / 13.6 s wall. `exc_coverage.py 1000000 1000000`: complete for e ≤ 3,536,584,
  largest e 1,410,206,341,265, 1.4 s CPU / 2.5 s wall. `exc_coverage.py 10000000 10000000` (14 s): E = 35,357,344,
  largest e 141,322,156,002,637, 3,722,786,035 pairs with e > 10¹⁴ — identical to `coverage_1e7.txt` and l2_runs.txt.
- **Coverage claim: holds.** e = c·w exactly and the square is primitive (exc_coverage.py:4–7, argument checked: an odd
  p | b, d divides mV and nU, and then f ≢ 0). A nondegenerate pair has c, w ≥ 5; U ≤ √2·w, so the first pair outside
  the box is c = 5 with the least w whose U exceeds Y: E ≈ 5Y/√2 (= 35,355,339 for Y = 10⁷; exact 35,357,344).
- **Part files (cp1 runs/l2):** run1e7: 16 parts 0–15, pairs 2,255,542,052,716 = ratios·t = 1,786,012·1,262,893;
  hits 3,048,904 = ratios + t − 1, all degenerate; 2/3/4-square counts 0; the "1:" count 20 (F0 8, F8 2, L 8, U 2);
  times 1,427–2,269 s. run1e6 (4 parts): 22,555,163,088 pairs, hits 304,888 = 178,601 + 126,288 − 1, one-square
  5,665 = F0 1,913 + F8 944 + L 1,881 + U 927, none with two. **All as stated.** Source hash a336bc6b… in
  `source.sha256`, the repo copy and int14 (same provenance caveat as L4: one hash file, not per part).
- "At 2·10⁵ the count was 2,375" had no committed output; I reran `exc_search 200000 200000 0 1` (15 s): 2,375
  (797/408/790/380), 0 with two or more. **holds** [nit: add the line to l2_runs.txt].
- Filter: tables of the four forms mod 16 primes (exc_search.c:89–99) checked by hand (L = (a²+b²)w² − 2ab·UV etc.,
  index ranges < 3p); `--min2` drops a pair only when ≤ 1 bit is left (106–108), so a pair with ≥ 2 true squares is
  never dropped. Filtered = `--exact` on the 3·10⁴ box too (777 one-square pairs, every pattern equal). The 2-of-4
  claim at 10⁷ rests on this argument: no nondegenerate 2-square pair exists anywhere to act as a control (the
  degenerate 4-square pairs are the only positive controls) [nit, say so].
- **The two stale labels: confirmed.** exc_search.c:16–17 says the tables hold "whether F0 and F8 are squares" and a
  pair goes on "only if F0 or F8 passes"; the code (89–108) uses four bits and keeps a pair while any (or, `--min2`,
  any two) can be square. exc_search.c:127 prints "(--min2: the counts 0 and 1 below are together, as 0)", but the
  "1:" count is the filter-passed pairs with one exact square (20 at 10⁷), and "0:" also holds passed pairs with none.
  NOTES_L2.md describes both correctly. Leaving the source unchanged is right (the hash ties it to the runs).
- **"3.7·10⁹ pairs have e > 10¹⁴": exact as a count of tested pairs, not a coverage statement.** Those pairs are the
  ones with both ratios near the top of the box (c·w > 10¹⁴ needs c, w > 7·10⁶). Scaled analog computed exactly
  (`z31/l2_sample.py`, every primitive hypotenuse enumerated): the 10⁴ box holds 3,449 of the family's 14,145,651
  nontrivial pairs with 10⁸ < e ≤ 1.33·10⁸ (2.4·10⁻⁴); the 3000 box 297 of 870,073 (3.4·10⁻⁴). For the 10⁷ box the
  asymptotic count (primitive hypotenuses ~ H/2π; an estimate, not certified) gives about 3·10¹³ family pairs with
  10¹⁴ < e ≤ 1.41·10¹⁴, so the 3.7·10⁹ are about 10⁻⁴ of them, a structured sample (bounded ratio height), not
  random. NOTES_L2.md:20–21 and :26–27 ("3.7·10⁹ pairs above Chaffin's bound" as what the run "adds") read as more
  than that [fix, text in section 8].
- Verdict L2′: **holds** (no nondegenerate square, no pair with ≥ 2 corner squares, in the box m, n, U, V ≤ 10⁷ of the
  exceptional family); coverage **holds**; the e > 10¹⁴ sentence **holds with a gap** (needs "a thin sample").

## 5. L3, smallest killing good prime (item 5)

- Reran `l3_table.py`: prints the table, `# l3_table.txt matches`, `# l3_plot.svg matches`; 0.06 s CPU. Reads
  nothing but two files. Tree unchanged after every run here (`git status` clean; I used `python3 -I -B`).
- **Source:** `experiments/roadmap-i/i2/i2_residual.jsonl` (+ `i2_needgood_list.txt` for the labels), written by
  `i2_residual.py` in run 12 (roadmap I, I2; `times.txt`: "i2_residual worker 0 of 1 exit=0 7352 s", then the merge),
  reviewed by z17 (roadmap-i/NOTES.md:18–21: complete, 3,876 ratios, 32,474 tuples, P good, prime, ≤ 229; 50 seeded
  records recomputed with conductor-t10's code), tier D. I checked from the file: 3,876 records, no status line, no
  null kill, every |S| even, 32,474 tuples, max |S| 834, the 20 P values all ≡ 1 mod 4, 29 occurs 1,592 times.
- **Spot-check (25789, 12060):** the record is line 692, label h2-exhaustive, S = {(1, 2, 5407, 96103),
  (1, 2, 192206, 10814)}, kill [229, 229], P = 229. I recomputed it, the two P = 197 records, (1481431, 1153000)
  (P = 137) and 6 random records (seed 31) with I2's own `residual()` (`z31/l3_spot.py`, 4.9 s): 10 of 10 equal to
  the file. This is a rerun of I2's code, not an independent local test (that needs the Q(i) local machinery of
  `tuple_descent`/`exact_local`; I did not re-implement it). **holds** (as I2's computation).
- **Complete for which range:** the 3,876 are the ratios that need a good prime among G2's inputs (m ≤ 15000: the
  repository's `class_selmer_15000_list.txt`, 8,739, and `tuple_selmer_997.txt`, 997) and H2's exhaustive run
  (15000 < m ≤ 30000, every coprime ratio, z17: holds), plus 132 of H2's hunted ratios above 30,000 (and 9 G2 ratios
  that the list labels h2-hunt). So "P ≤ 229" is complete for m ≤ 30000 (as complete as those lists) and a sample
  above. The cp1 note's "P ≤ 229 everywhere" overstates it [fix].
- [nit] l3_table.py:46 counts the label `h2-hunt` as "sampled", so the 9 G2 ratios with m ≤ 15000 that the list labels
  h2-hunt ((10045, 2363), …, (14937, 14680)) show as sampled in row k = 13 ("869 / 9"; should be 878 / 0); the 3 in
  row 14 are above 30,000 and correctly sampled.
- [nit] l3_table.py:54 prints the literal "P <= 229 for all %d ratios": the 229 is typed, not computed (`top[4]`).
- **[fix] NOTES_L3.md:20–21 quotes a withdrawn bound.** "H3's Hasse–Weil bound (quoted in REPORT_H2) caps P at 1153
  for any ratio that good primes can empty at all" was withdrawn by review z8 (LEDGER.md:132 and :180,
  roadmap-h/h2/NOTES.md:23–24: wrong curve, genus 17 instead of 129; losses occur at least to 3853; a complete local
  test needs good p ≡ 1 (mod 4) below 67,583 and p ≡ 7 (mod 8) below 1154). Round 8's Proposition N also says P is
  not bounded by any finite set of good primes. Replacement text in section 8.
- Verdict L3: table and largest P **hold** (from I2's file, rerun); the "1153" sentence **fails**; "everywhere"
  (cp1 note) **holds with a gap** (complete to m = 30000 only).

## 1b. CASE3 flags, decided independently (items 1 and 3)

- `z31/audit_case3_parts.py`: all 26,763 CASE3 lines lie in their own part (pair index j = iq(iq−1)/2 + ip with
  j mod K = k) and inside the run's (a, b) box: 0 outside.
- `z31/z31_case3_decide.py` (4.5 s): for the 10,094 distinct CASE3 centres of all six runs, Bo taken from PARI's
  *primitive* solutions of s² + t² = 2e² (qfbsolve flag 1; not l4_exact's Gaussian powers): |Bo| = 4 and prime to p
  and q at every centre; the flag condition (some u, v ∈ Bo, v ≠ −u, pq | u + v) holds exactly at all 10,094 (no flag
  is spurious, as expected, since CASE3 is computed mod p and q, not mod M); exact relations u + v = w: **0**. This
  agrees with `l4_check.py` on all 120 part files plus the two one-prime files (rerun here, 1.6 s: "distinct centres
  decided exactly: 10094", no relation). **holds.**
- Two-prime coverage by centre: the union of the six ranges contains every two-prime core p^a·q^b below 5,000,165
  (the least one left out is 5·1,000,033), so by centre root it is far inside seven.c (10⁹); its reach is along the
  family, to (99,961·99,989)³⁰ ≈ 10³⁰⁰. The one-prime runs reach (1,299,989)⁶⁴ ≈ 10³⁹¹, not "≈ 10³⁹⁰" [nit,
  NOTES_L4.md:24].
- [nit] NOTES_L4.md:5–6 calls the configuration "three complete lines through the centre". In a magic square the four
  lines through the centre have deviations a, b, a + b, a − b; three complete lines are either {x₁, x₂, x₁ + x₂} (this
  search, the configuration of Lemma R1) or {x₁, x₂, (x₁ + x₂)/2} (from {a + b, a − b, a}), which is not searched.
  A magic square of nine squares contains the first, so nothing is lost for the main problem; only the wording.

## 6. How the L4 runs should be described now (item 6)

- **One prime (e = g·p^a):** Lemma R1 (review z22 §5, a written proof, tier C; LEDGER.md:97) proves there is no
  configuration when the centre root has at most one prime ≡ 1 (mod 4); Theorem S1 (round 8, `sunit_r1/`,
  unreviewed) is the same statement. So `one_1e6_60` and `one_1p3e6_64` are a numerical check of a proved statement
  (and of l4_search's one-prime path), not evidence for an open case. They also supply the base case b = 0 of Lemma 3,
  which Lemma R1 now supplies outright.
- **Two primes, a = b = 1 (e = g·pq):** Theorem S2 (round 8, `sunit_r2/`, a written proof by a sub-agent,
  unreviewed) says none. The a = b = 1 centres of the six runs (all prime pairs below 10⁶) check that unreviewed proof.
- **Two primes, a + b ≥ 3:** open. Round 8 says the two-prime theorem is not proved (1,654 of 102,228 supports with
  k, l ≤ 6 open; e = p²q the first open case, one support surviving). These centres — up to 1.2·10¹⁰ per run, q < 10⁶
  with a, b ≤ 4, q < 10⁵ with a, b ≤ 30 — are the part of L4 that is evidence (tier D) for an open case. The
  (a, b) = (2, 1), (1, 2) centres are the ones bearing on the p²q case; they are in every run (all pairs q < 10⁶).

## 7. Verdicts

| claim | verdict |
|---|---|
| L4 Lemma 1 (deviation set, count, distinct classes ⇒ distinct \|x\|) | holds (proof checked; count confirmed by PARI sets on 108,759 centres) |
| L4 Lemma 2 (D(g·e) = g²·D(e)) | holds (proof; 819/819 exact) |
| L4 Lemma 3 (reduction; twop needs only ≤ 1 deviation divisible by p and by q) | holds; base-case sentence needs rewording [fix] |
| L4 Lemma 4 (no degenerate relation) | holds (Fermat–Euler, quoted) |
| twop complete (three cases, signs, roles, CASE3) | holds: 16/16 status triples covered; code matches; planted relations in every pattern found; CASE3 sets equal an exact independent computation |
| residue arithmetic mod 2⁶¹ − 1, distinctness from indices | holds |
| L4 one prime: none for p < 1.3·10⁶, a ≤ 64 | holds; now a check of Lemma R1 (proved), not evidence |
| L4 two primes: none in the six ranges | holds (computed, exact-certified); a = b = 1 checks S2 (unreviewed); a + b ≥ 3 is evidence for an open case |
| every number in l4_runs.txt and the four notes vs part files | holds, except 620 s (is 616 s) and 10³⁹⁰ (is 10³⁹¹) [nits] |
| resume_two.sh reran only unfinished parts | holds |
| L2′: no nondegenerate square, no pair with ≥ 2 corner squares, box 10⁷ | holds |
| L2′ coverage: complete only for e ≤ 3.5·10⁷ | holds (E = 35,357,344) |
| L2′ "3.7·10⁹ pairs have e > 10¹⁴" | holds with a gap: an exact count of tested pairs, a ~10⁻⁴ sample of the family there, not coverage |
| L2′ two stale labels | confirmed as described |
| L3 table, P = 229 at (25789, 12060) | holds (I2's file; rerun of I2's code on 10 records) |
| L3 "P ≤ 229 everywhere" (cp1 note) | holds with a gap: complete for m ≤ 30000 only, sample above |
| L3 "H3's Hasse–Weil bound caps P at 1153" (NOTES_L3.md:20–21) | fails (withdrawn by review z8) |

## 8. Exact replacement text

**NOTES_L4.md**

- Lines 5–7, replace the paragraph with:
  > The question: is there a configuration of seven squares e², e² ± x₁, e² ± x₂, e² ± (x₁ + x₂) (x₁, x₂, x₁ + x₂ > 0
  > distinct: three of the four lines through the centre of a magic square complete, in the pattern a, b, a + b that
  > every magic square of nine squares contains; the configuration of Lemma R1) whose centre root e has exactly one, or
  > exactly two, distinct prime factors ≡ 1 (mod 4)? The other pattern of three complete lines, deviations x₁, x₂ and
  > (x₁ + x₂)/2, is not searched.
- Lines 13–15, replace the first sub-bullet with:
  > - e = g·p^a: there is none, by Lemma R1 (review z22, a written proof, tier C; Theorem S1 of round 8 states the
  >   same, unreviewed). The runs for every prime p ≡ 1 (mod 4) with p < 10⁶ and 1 ≤ a ≤ 60 (2,350,500 values of p^a,
  >   143,380,500 signed deviations) and p < 1.3·10⁶, a ≤ 64 (3,197,504 values) found no relation x₁ + x₂ = x₃,
  >   nondegenerate or degenerate: a numerical check of that proof, not evidence for an open case.
- After line 21 (end of the two-prime sub-bullet), add:
  > For a = b = 1 this checks Theorem S2 of round 8 (e = pq; a written proof, unreviewed). For a + b ≥ 3 the question
  > is open (round 8: the two-prime theorem is not proved; e = p²q is the first open case), and these runs are
  > evidence (tier D). By centre root the six ranges together are complete only for cores p^a·q^b < 5,000,165 (the
  > least core left out is 5·1,000,033), well inside seven.c's range; their reach is along the family.
- Lines 24–25, replace with:
  > - The largest centre root covered is about 10³⁹¹ for one prime ((1,299,989)⁶⁴, a proved case) and about 10³⁰⁰ for
  >   two primes ((99,961·99,989)³⁰), times any g, far beyond seven.c (centre root 10⁹) and Chaffin (10¹⁴), but only on
  >   this thin family: below 10⁹, these centres are a small part of all centres.
- Lines 47–49, replace the parenthesis with:
  > (Step 1 of `research-pairing/sunit_theorem/SUNIT_THEOREM.md` proves the same for primes ≡ 3 (mod 4); its remark
  > that every prime of a primitive centre root is ≡ 1 (mod 4) also needs the prime 2, which is the mod-8 argument
  > here. The lemma makes the question of whether the normalisation allows 2^c moot for this search.)
- Lines 56–57, replace "(q < 10⁴ < 10⁶)" with:
  > (in every run q < Q ≤ 10⁶ and b ≤ 30, inside the one-prime run p < 10⁶, a ≤ 60; Lemma R1 also proves this case)
- Lines 75–76, replace the last sentence with:
  > The unpruned `two` and the pruned `twop` both report no candidate on the same 1,980 centres (q < 100, a, b ≤ 6):
  > agreement of two zeros, not a test of the pruning. Review z31 tested the pruning with planted relations in every
  > pattern of cases 1 and 2 (every u in Bo, every v, both passes, a new class or an existing element's), and compared
  > the CASE3 flags with an independent exact computation (identical on q < 2000, a, b ≤ 3 and q < 300, a, b ≤ 8).
- Line 84: "620 s" → "616 s". Line 91: "about 30 s" → "about 40 s".

**NOTES_L2.md**

- Lines 18–21, replace the "Height reached" bullet with:
  > - **Height reached:** ratio height 10⁷ in the exceptional family. Measured by the centre root e = c·w, the box is
  >   complete only for e ≤ 35,357,344 (`exc_coverage.py`). Above that it is a sample of bounded ratio height: 99.99%
  >   of its pairs have e > 10⁹, and 3,722,786,035 (0.165%) have e > 10¹⁴ (up to 1.41·10¹⁴), roughly 10⁻⁴ of the
  >   family's pairs with e in that range (an estimate from the asymptotic count of primitive hypotenuses; on the 10⁴
  >   box the exact fraction is 2.4·10⁻⁴, review z31). It is not a search of any range of e above 3.5·10⁷.
- Lines 25–27, replace "What it adds: … above Chaffin's bound." with:
  > What it adds: every pair of the exceptional family to ratio height 10⁷ (ratio_pairs.c stops at 6000). The
  > 3.7·10⁹ pairs with e > 10¹⁴ in the box are a thin sample of that range, so this does not extend Chaffin's search.
- Add to "Notes on the program":
  > - "No pair with 2 of 4" at 10⁷ rests on each table bit being a necessary condition for its form (read in
  >   review z31; filtered = `--exact` on the 6000 and 3·10⁴ boxes for every one-square pattern). No nondegenerate
  >   pair with two squares exists to serve as a positive control; the degenerate pairs control the 4-square case.
- **l2_runs.txt**, add:
  > box X = Y = 2·10⁵, full counts, 1 part (15 s, rerun by review z31): pairs 902,480,608, hits 60,985, all
  > degenerate; nondegenerate pairs with exactly one square 2,375 (F0 797, F8 408, L 790, U 380); with two or more 0.

**NOTES_L3.md**

- Lines 19–23, replace "H3's Hasse–Weil bound (quoted in REPORT_H2) caps P at 1153 for any ratio that good primes can
  empty at all." with:
  > No small cap on P is known. H3's "P ≤ 1153" (quoted in REPORT_H2) was withdrawn by review z8 (wrong curve: the
  > curve of a label vector has genus 129). By z8's argument (Hasse–Weil, quoted; LEDGER.md) a good prime can remove a
  > tuple only if p ≡ 1 (mod 4) and 17 ≤ p < 67,583, or empty a ratio only if p ≡ 7 (mod 8) and p < 1154, so P <
  > 67,583 for every ratio that good primes empty; round 8's Proposition N (unreviewed) gives ratios that no prime
  > below any given bound empties.
- Line 12, after "P ≤ 229 for all 3,876 ratios", add: "(complete for the ratios m ≤ 30000 that need a good prime, as
  complete as G2's input lists and H2's exhaustive range; a sample of 132 above)".

**NOTE_FOR_CONDUCTOR_R14.md (cp1)** — "P ≤ 229 everywhere." → "P ≤ 229 for all 3,876 ratios of I2's file: every
ratio with m ≤ 30000 that needs a good prime, and 132 sampled above." "3.7·10⁹ have e > 10¹⁴" → add "(a thin sample of
that range, about 10⁻⁴ of the family's pairs there)". "P ≤ 1153" is not in that note; nothing else to change.

## 9. CI lines (times measured here, 2 cores shared by 7 agents)

```
python3 -I experiments/l4-few-primes/l4_brute.py                        # 39 s CPU (61 s wall); '# l4_brute.txt matches'
python3 -I experiments/l2-exceptional/exc_compare.py                    # 9 s CPU (14 s wall); '# exc_compare.txt matches'
python3 -I experiments/l2-exceptional/exc_coverage.py 1000000 1000000 | diff - experiments/l2-exceptional/exc_coverage_1e6.txt   # 1.4 s CPU
python3 -I experiments/l3-killing-prime/l3_table.py                     # 0.06 s; '# matches' twice
```
- `exc_coverage.py` prints but compares with nothing: commit its output as `exc_coverage_1e6.txt` (or the CI line
  checks nothing) [fix].
- Recommended additions: commit the 10,094 distinct CASE3 centres (`l4_case3.txt`, about 300 KB) so the exact decision
  is reproducible from the repository: `python3 -I experiments/l4-few-primes/l4_check.py
  experiments/l4-few-primes/l4_case3.txt` (about 1.6 s, exits 1 on any relation). If the conductor adopts my
  referee files (`/home/claude/conductor/z31/`): `z31_indep.py two 600 3 3` (3.2 s CPU; checksum
  1201240474975240881 = `l4_search two 600 3 3 0 1`), `z31_indep.py one 3000 12` (0.7 s; 1040222355651052937 =
  `l4_search one 3000 12`), `z31_plant.c` (`twop 60 3 3`, `two 20 3 3`, < 1 s, every line "wrong 0").

## Not checked

- The long runs themselves were not repeated (only small ranges, the exact decisions, and every part's numbers).
- L3: no independent local test over ℚ(i) (only I2's own code, 10 records; z17 did 50 with t10's code); whether G2's
  input lists are complete for m ≤ 15000.
- L2′: Morgenstern's families; an independent re-implementation beyond the bundle's brute force at 6000.
- Which binary produced the part files (one hash file per checkpoint, no per-part hash).
## Other finding (outside the bundle)

- [nit] `research-pairing/sunit_theorem/SUNIT_THEOREM.md:27` and step 1 (:33–35) say every prime of a primitive
  centre root is ≡ 1 (mod 4) but argue only for p ≡ 3 (mod 4); the prime 2 needs s² + t² ≡ 0 (mod 8) ⇒ s, t even
  (L4's Lemma 2), which is one line.

## Final

Written by an AI model (z31), not read by a person. Finished 15:27 UTC.

- **L4 holds.** Lemmas 1–4 are correct; the pruned `twop` search is complete (16/16 divisibility patterns covered, the
  code matches the cases, planted relations in every pattern of cases 1 and 2 are found — about 5·10⁶ plants, 0 wrong —
  and the CASE3 flags equal an independent exact computation). My own implementation (PARI's representations of 2e²,
  not Gaussian powers) finds no relation for p < q < 2000, a, b ≤ 3 and p < 10⁴, a ≤ 20; its checksums equal
  l4_search's. All 10,094 distinct CASE3 centres decided independently: none. Every part present once, every SUMMARY
  number recomputed; resume_two.sh correct.
- One-prime runs are now a check of Lemma R1 (proved); a = b = 1 checks S2 (unreviewed); a + b ≥ 3 is evidence for
  the open case.
- **L2′ holds**; coverage E = 35,357,344 holds; the stale labels are as described; "3.7·10⁹ pairs with e > 10¹⁴" is
  an exact count of a ~10⁻⁴ sample, not coverage.
- **L3:** the table holds; NOTES_L3.md:20–21 quotes the withdrawn "P ≤ 1153" [fix]; "everywhere" means m ≤ 30000.
- Nits: 620 → 616 s, 10³⁹⁰ → 10³⁹¹, vacuous two/twop "agreement", exc_coverage CI line compares nothing, a hard-coded
  229, 9 G2 ratios shown as sampled.
