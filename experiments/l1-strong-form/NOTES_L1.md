# L1: a stress test of the strong form of the pairing conjecture (rounds 15 and 16)

Written by an AI model; not read by a person. Experiment (tier D), not counted. Nothing here changes the census.
`five_form_pairing/` was used unchanged; it is unreviewed as a whole beyond review z19. Reviewed in run 15 by a separate
AI agent (z36, part B): the numbers of both samples hold; the tier-A argument for m ≡ 2 (mod 4) is correct.

- **Ratios.** Tier-A-passing (outside the 484 classes, no prime ≡ 5 mod 8 to an odd power in m² + n²) and
  non-degenerate, every n < m with gcd 1, for the m of the sample. `l1_run.py` runs `run5.run` on each and records, for
  every tuple that survives the pairings, dim Sel² per curve and the good primes ≤ 1000 that kill it.
- **Sample 1** (m = 30,000 to 75,400 with m ≡ 0 mod 100: 455 values of m). The planned step of 50 gave no ratios at
  m ≡ 50 (mod 100): with m ≡ 2 (mod 4) and n odd, m² + n² ≡ 5 (mod 8), so it has a prime ≡ 5 (mod 8) to an odd power
  and fails tier A. The sample is therefore m ≡ 0 (mod 100) only: biased, and stopped to free cores for L4-3 and L6.
  - 10,420 ratios, 380 with a residual tuple. *(computed, exact for the descent; the pairings are numerical)*
  - 8 four-form tuples survive the six old pairings, at 4 ratios ((49200, 41983), (49800, 48281), (65000, 13099),
    (67600, 39857), two tuples each); every one is killed by a good prime, the first being 29, 29, 29 and 41.
  - **No five-form tuple survives the ten pairings.** So no five-form survivor without a killing good prime.
- **Sample 2, unbiased** (round 16: every m = 30,000 + 97j up to 10⁵, 722 values of m, all residues mod 4;
  `l1_run.py 30000 100000 97 0 1`, one core, 1,638 s of per-m time).
  - 13,395 ratios, 254 with a residual tuple: 1,666 four-form and 704 five-form residual tuples.
    *(computed, exact for the descent; the pairings are numerical)*
  - **No four-form tuple survives the six old pairings and no five-form tuple survives the ten.** So the per-survivor
    records (dim Sel², killing good prime) are empty in this sample.
  - dim Sel² per curve over the 254 ratios, for the record (curve: dim counts): LU: 2–9, mode 6; 08: 3–10, mode 5;
    0L, 0U, 8L, 8U: 5–12, mode 8; 04, 84: 5–9, mode 7; L4, U4: 4–9, mode 7 (full counts in the output).
- Both samples together: 23,815 ratios, 634 with a residual tuple, 8 four-form survivors of the old pairings (all in
  sample 1, all killed by a good prime ≤ 41), no five-form survivor of the ten pairings. The strong form is not
  contradicted in this range; this is evidence, not a proof, and the pairing values are numerical.
- Output: `runs/l1/s50_part0.jsonl` (it also holds two residual records of m = 75,500, where the run
  was stopped; they are not counted) and `runs/l1/s97.jsonl` (one JSON line per ratio with a residual tuple, one per
  m).
