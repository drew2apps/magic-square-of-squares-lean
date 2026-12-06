# NOTES (moonshot_m4_m5_scouting, sub-agent `m45`, round 16, 29–30 November 2026)

Written by an AI model, not read by a person. Tier D (experiment), with one written argument (M4-H, tier C at
best; read by nobody). No census count changes, no existing file edited, nothing sent or published. No novelty or
priority claimed. A scouting lane: two ideas, each with the question, the obstacle and a first computation; and the
prior-art sweep.

## Files

| file | what | run time |
|---|---|---|
| `SCOUTING_M4.md` | M4: the uniform descent claim stated (M4-U⁴, M4-U⁵, M4-W); M4-H (false under Hypothesis H); the framework; the scan (M4-D); verdict | — |
| `SCOUTING_M5.md` | M5: Selmer-distribution literature (M5-L); parity ceiling (M5-P); proportions closed by window (M5-D); off-locus asymptotic (M5-A); verdict | — |
| `PRIOR_ART.md` | PA: table of 24 sources, per-lane lines, searches run, what was not opened | — |
| `m4lib.py` | helper: exact square test in `ℚ_p ⊗ ℚ(i)` and an explicit-witness search (integer points); imports only `key2`, `gmul` of `tuple_descent.py` | — |
| `M4_scan.py` / `.txt`, `M4_scan.jsonl` | the repository's four-class descent at the 1,954 ratios of the two types with `m ≤ 6400`; checkpoint file, one JSON line per ratio | made in two parts, about 12 min wall each on the shared machine; a rerun with the file present does nothing (seconds) |
| `M4_analyse.py` / `.txt` | reads the checkpoint: counts, the five ratios with extra tuples at the bound 600, quotients, partner symmetry, `d0·d8 = 2` | 5 s |
| `M4_witness.py` / `.txt` | the five ratios: the good primes in (600, 2000] that exclude the extra tuples (repository test), an independent witness search at all primes ≤ 2000, and the five-form test below 300 | about 5 min |
| `M4_family.py` / `.txt` | the family of M4-H: irreducibility and values of the eight polynomials; the five-form closed forms at large primes against explicit witnesses (116 cases) | about 1 min |
| `M5_density.py` / `.txt` | criteria only, 5,356 square-type ratios to 30000: parity, rank 0, class steps, routes U, U′, XF-8, all; windows of 5000; twice-square partners | about 2 min |

Run from the repository root, e.g. `python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M5_density.py`.
Each script prints `# matches` on its last line. sympy only; no Sage, no PARI calls of mine (`M5_density.py` imports
the repository's `famlib`, which prints one "PARI stack size" line; the saved `.txt` has that line removed with
`grep -v "PARI stack"`). The scripts import: `scripts/census/cover_descent/tuple_descent.py`,
`local_laws_and_pairings/pairing_conjecture/famlib.py`, `local_laws_and_pairings/good_prime_mechanism/theorem_e.py`.

## What is proved (written out; read by nobody)

- **M4-H** (`SCOUTING_M4.md` §2): given Hypothesis H, Proposition N (a), (c) (`GOOD_PRIME.md`) and LG-1, LG-4, LG-5,
  LG-6 (`LG.md`), there are infinitely many square-type ratios `(2s(s+1), 2s+1)` at which the tuples `(2,1,1,7)`,
  `(2,1,14,2)` of the ratio 4:3 are in the four-class descent set and are not degenerate tuples. None of the quoted
  statements was re-derived. The step "LG-5 holds with valuation 2" rests on my reading of its sufficiency proof.
- Nothing else is proved here. M4-H⁵ (five classes) is an outline with one tested step.

## What is computed or tested (counts per distinct case)

- M4-D: 1,954 distinct ratios (1,147 square type, 807 twice-square; 910 with `m ≤ 3000`). Descent set = degenerate
  tuples after the good primes to 150 at 1,775, to 600 at 1,949, to 2000 at 1,954. `d0·d8 = 2` (resp. `dL·dU = 2`)
  at every tuple left: 1,954 of 1,954. Partner correspondence: 807 of 807.
- The five ratios (2664,73), (2737,2591), (5073,2336), (5936,327), (6263,5609): extra tuples excluded at 677, 797;
  677, 797; 797, 1861; 821; 821. With five forms: excluded below 300 at all five.
- M4-H's polynomials: 8 of 8 irreducible, value 1 at `s = 1`; residues 1 modulo 56 on 59 members of a progression.
- Five-form closed forms for `(2,1,1,7; 2)` at primes `1300 < q < 30000`: 116 distinct (ratio, prime) cases, 0
  disagreements ("fail" = no witness found; not a proof of failure).
- M5: recorded counts of X8, `exc`, z51 reproduced exactly (2,030; 2,153; 1,162; 1,695; 3,436; 1,331; 1,774;
  1,838 of 5,356). Parity: both odd 1,350, one even 2,703, both even 1,303. Proportion closed by all routes per
  window of 5000: 0.389, 0.344, 0.357, 0.339, 0.313, 0.317; cumulative 0.343. Twice-square: 1,338 of 3,792.

## Negative results and obstacles

- M4: the strict uniform claim is false under Hypothesis H (four classes: M4-H; five: outline). Kill test failed.
- M4: the two "exceptions" of XF-8 are not exceptions of the claim: good primes 677, 797, 821 remove them. A third
  ratio of the same kind, (5073,2336), was found; also removed (797, 1861). The bound 600 on good primes is not
  always enough.
- M4: no evidence that the extra tuples come from a nearby degenerate ratio (10 pairs tested) or from a symmetry.
- M5: a quarter of the square-type ratios cannot be closed through `E_b` or its twist (parity); no theorem on
  Selmer distributions covers the family; the proportion closed falls slowly with `m`. Kill test failed.
- M5-A (heuristic): off the locus the proportion keeping one class should decay like `(log m)^{−0.101}`.

## What failed along the way (kept for the record)

- First version of `m4lib.py` multiplied `γL, γU` by `1 + i` twice (the repository's forms already contain the
  factor) and compared the whole 2-adic key instead of its class; caught because the degenerate tuples failed at
  `(1, 1)`; fixed before any result was read.
- First witness search enumerated a box of size `p` (too slow) and missed the points near the zeros of the forms;
  the primes 677, 797 then looked like "no witness", which is what led to checking them with the repository's test:
  they are genuine exclusions. The search now includes the points near the zeros.
- First run of `M4_family.py` used a progression without the primes 13, 61, 457 in the modulus, so `Q1/457`,
  `Q2/793` were not integers and the residue check printed nonsense (`# DIFFERS`); fixed.
- At the two twice-square partners the witness search finds nothing at the bad prime 5, where the repository's
  test allows the tuple: undecided by my search (its box of integer points is too small there). Printed as such.
- A slip in my notes (not in a file): I first took the centre form without its factor `m + in` and derived a
  quartic-symbol condition at the primes of `m² − n²`; with the factor the condition is void. The delivered text
  has the corrected list, and it is the one tested on the 116 cases.

## Disagreements with existing text (reported, nothing edited)

- `exceptional_family/EXCEPTIONAL_FAMILY.md` §11 and the brief speak of exceptions (2664,73), (5936,327) "where
  extra tuples survive": they survive the good primes to 600 only (here: excluded at 677/797 and 821).
- `COMPLETE.md` §7 says the equality of the four-class set with the degenerate classes "is what M. Stoll's
  conjecture predicts": the conjecture is about the whole tower of abelian covers; for the single level the
  equality fails under H at infinitely many ratios (M4-H).

## Not done

A reading by a person; any proof of M4-H⁵; re-derivation of Proposition N, LG-C, the Hasse–Weil windows; the
surface-level torsor statement (sketch only); the scan beyond 6400 and with good primes to 67,583; a five-class
scan; a second implementation of the exclusions at 677, 797, 821, 1861; `Sel²(E_LU)` at the exceptions; the other
two quartics on the locus; a simulation of M5-A; reading any cited paper in full (see `PRIOR_ART.md` §3); Zenodo,
GitHub, MathPages searched afresh; Lean. Time used: about 125 minutes.
