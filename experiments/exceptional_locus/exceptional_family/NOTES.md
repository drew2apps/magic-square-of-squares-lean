# NOTES (exceptional_family, sub-agent `exc`, 29 November 2026)

Written by an AI model, not read by a person. Tier D (experiment) with written proofs read by nobody. No census
count changes, no existing file edited, nothing sent or published. No novelty claimed.

## Files

| file | what | run time |
|---|---|---|
| `EXCEPTIONAL_FAMILY.md` | the statements XF-1 … XF-7 with proofs, tests, obstacles, prior art, not done | — |
| `XF_selmer.py` / `.txt` | XF-1 (Sel² = kernel of a Legendre matrix) against PARI `ellrank` on 558 ratios × 2 curves; the 2-adic point `x = 1/4`; XF-2 for `(k/|α|)` | 30 s |
| `XF_pairing.py` / `.txt` | XF-3/XF-4: the factor at 2 by enumeration modulo 2⁸; the closed form against PARI on 1,630 curves and against `explore3/cassels.py` on 250; the prime-triple form; XF-2 for `(|a|/|b|)` | 70 s |
| `XF_class_step.py` / `.txt` | XF-5 against `scripts/census/cover_descent/tuple_descent.py` on the 404 square-type ratios with `r < 45`; the prime 7 | about 3 min |
| `XF_family.py` / `.txt` | counts for XF-6 on the 5,356 square-type ratios with `m ≤ 30000` (criteria only, no curve computed) | 5 s |

Run from the repository root, e.g. `python3 -I experiments/exceptional_locus/exceptional_family/XF_selmer.py`.
`XF_pairing.py` imports the repository's `explore3/cassels.py` (which prints one PARI stack line on stderr and
itself contains a `/tmp` entry in `sys.path` that is not used); the `.txt` were saved with that line filtered out
(`| grep -v "PARI stack"`). Each script ends with `# matches`. Needs cypari2 and sympy (and mpmath through the
engine); no Sage. The line "run time under N minutes" is the only machine-dependent output.

## What is proved (written out in `EXCEPTIONAL_FAMILY.md`; read by nobody)

- XF-1: `dim Sel²(E(α,β)) = 2 + corank M`; primes `≡ 7 (mod 8)` of `β` do not enter; parity and lower bound of the
  corank. Depends on: the standard complete 2-descent and the sizes of the local images.
- XF-2: `(k/|a|) = +1` iff `|a| ≡ ±1 (mod 16)`; `(|a|/|b|) = (−1/r)·sgn(a)^{[s<0]}`. Depends on quadratic reciprocity.
- XF-3/XF-4: the pairing `⟨(1,k,k),(p,1,p)⟩ = t_2·t_p·∏t_q` and the rank-0 law, for `|a| = p` and `k` prime and all
  primes of `b` `≡ 7 (mod 8)`. Depends on: Cassels' formula with the hypotheses T1–T4 of
  `note4/PAIRING_FORMULA_4.md` (quoted, sources not opened by me); T4 at the good primes 3, 5, 7, 11 not proved;
  the factor at 2 for `s ≡ 2 (mod 4)` by enumeration (PARI's 2-adic precision model).
- XF-5: no prime `≡ ±1 (mod 8)` dividing `mn` implies `d0·d8 = 2` at every solution. Depends on Theorem E per form
  (`LAST_PAIR.md` §17), LL-A2/LL-2 (`local_law_2_5`), the class formula of `SECOND_DESCENT_CHAIN.md` steps 3–4.
- XF-6: rank 0 and the `ℚ(i)`-point on `Y² = Q_b(s)` for an explicit family; closure **given step (C)**, which was
  not re-derived.

## What is tested (counts per distinct case)

- XF-1: 1,116 curves (558 ratios, `m ≤ 2703`): 0 differences with PARI's `R + s`.
- XF-2: 1,112 and 1,628 Jacobi symbols: 0 failures.
- XF-4: 1,630 curves (`r, |s| < 300`; 699 prime triples): 0 differences with PARI (793 with minimal Selmer group,
  427 rank 0 through the pairing, 410 without conclusion, 9 of them with two points found by PARI); engine: 250 of 250.
- Factor at 2: 4,096 of 4,096 classes modulo 2⁸ decided, all `+1`.
- XF-5: 404 ratios (`m ≤ 2952`): `d0·d8 = 2` for every surviving tuple at 404; only the degenerate tuples at 403
  (exception (2664,73), 4 tuples after the good primes to 600); S1 at 73; `7 | mn` at 201, `7 | m² − n²` at 203.
- XF-6: 5,356 ratios to 30000: rank 0 by XF-1 at 2,030, by XF-1 or XF-4 at 2,153; with S1: 194 (33 under the
  prime hypothesis; 3 prime triples).

## What failed / negative results

- Goal (a): no unconditional infinite family. Reasons per idea in `EXCEPTIONAL_FAMILY.md` §7 (two quadratic forms
  must be prime at once; parity problem; Pell family needs prime Pell/NSW numbers; no non-vanishing theorem for
  this family). The hypothesis was reduced from three prime forms to two prime forms plus sieve conditions.
- The law at the next level is not a congruence in `(p, q, k)` when `k ≡ 5 (mod 8)`: it contains `(p/q)`.
- A closed criterion for the full step (A) was not obtained.
- A slip of mine, corrected: `a ≡ (r + s)² (mod 16)`, not `(r − s)²` (that holds modulo 8 only).
- First version of `XF_pairing.py` enumerated odd `s` (0 cases) and required every sign choice to be decided at 2
  (0 classes decided); both fixed before any comparison was read.

## Not done

See `EXCEPTIONAL_FAMILY.md` §10. In particular: step (C) in general; T4 at 3, 5, 7, 11; the 2-isogeny Selmer
groups; prior-art searches on Zenodo, GitHub, MathPages, multimagie.com; comparison with X8's files (not available).

## Commands and exploratory runs (not kept)

Exploratory scripts (outside the repository copy, not delivered): the 2-adic image table with `sel.local_image`
on 1,260 curves (constant: `⟨(−1,1,−1), (1,2,2), (1,5,5)⟩`); `ellrank` tables of prime triples by residues modulo
16 and 32 (700 triples; then 96 classes of `(r, s)` modulo 16 with signs, all uniform); the first descent on the
404 ratios (163 s). Total session time about 2 h 20 min.

## Follow-up (29 November 2026, same session): XF-8, the class law without S1

Written by an AI model, not read by a person.

| file | what | run time |
|---|---|---|
| `EXCEPTIONAL_FAMILY.md` §11 | laws L1, L2k, L2a, L3 (proved by hand), criterion S3, Theorem XF-8, the stage table, step (C) paragraph | — |
| `XF_class_law.py` / `.txt` | A: the four laws on every label tuple of the repository's allowed sets at the bad primes (255 ratios, `r < 36`, five forms); B: the stage at which the tuples with `d0·d8 ≠ 2` die; C: S1, S3 and rank 0 on the 5,356 ratios to 30000 (criteria only) | about 6 min |
| `XF_class_step2.py` / `.txt` | the four-class first descent on the 260 ratios with `45 ≤ r < 58`; the four surviving tuples of (2664,73) | about 9 min on the shared machine |

- Proved: XF-8 (S3 implies `d0·d8 = 2` at every five-form solution). Depends on Theorem E per form, LL-A2/LL-2, the
  class formula of the chain, and L1–L3 of §11.
- Finite decisions: S3 per ratio (`3^{|P₁|}` cases); the kernel of `M`.
- Tested: laws against the repository's local sets: 4,079 + 2,366 + 4,076 + 632 label tuples, 0 violations; S3
  implies "no wrong tuple after the bad primes": 201 of 201; `d0·d8 = 2` at every surviving tuple: 664 of 664
  ratios with `r < 58`.
- Counts to `m = 30000`: S3 at 3,436 of 5,356; rank 0 and S3 at 1,331 of 2,153 (was 194 with S1). All "closed"
  counts are conditional on step (C), which I did not derive or check.
- Negative: the wrong tuples do not always die at bad primes: 28 of 207 non-S1 ratios (`r < 36`) need good primes
  (all ≤ 150); 26 more die at bad primes only through `dL, dU`, which S3 does not use.
- Failed/not done: my own independent local test (only the repository's `Local` was used, with hand-derived laws
  checked against it); the law with `dL, dU`; `r ≥ 36` for the stage table, `r ≥ 58` for the extension.
- First run of `XF_class_law.py` was made with `RA = 14` (37 ratios) as a smoke test, then `RA = 36`.
