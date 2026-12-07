Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (the "wall" session); source file `r33/SUMMARY.md` of that round's bundle. Copied into the repository by the integrator INT31 for release 0.9.1 (6 December 2026), text unchanged below this paragraph. Not checked by a person; the separate AI reviews that cover it, if any, are named in this folder's README.

# Round 33 summary (AI-written, unreviewed)

- Theorem B's sign matches all 66 decided minimal cases with prime N ≤ 20000 (57 of 57 for s ≡ 4 mod 8, 9 of 9 for
  s ≡ 0 mod 8). A numerical check only.
- At p = 233 and 281 every forced class (c on E′, κ04 and κ84 on J) is the image of a rational point, for both
  members. So no descent law on E′ or J can close them; the repository census closes them by other means.
- Rank-0 genus-1 pieces of the genus-49 curve close 89, 257, 353, 593, 601, 617 among F⁺ primes ≤ 700. This is the
  census's existing method.
- Second forced class κ on J: locally soluble at p iff ((m² − n²)/p) = 1 (short argument, unreviewed); its level-2
  sign is +1 in all data, so it adds no level-2 law.
- σ₄ (level-4 sign, BSD-conditional) decided on 12 minimal F⁺ classes: 6 give −1, 6 give +1. No product of up to
  three simple symbols fits; the round-32 candidate (2/p)₈·(−1)^{s/8} matches only 5 of 12, so it is ruled out as an
  exact law (conditional on BSD).
- This does not finish the problem, and descent on these curves can't. Next steps that could close more classes:
  genus-2 descent or Chabauty on the genus-2 and genus-3 pieces, which needs Magma.
