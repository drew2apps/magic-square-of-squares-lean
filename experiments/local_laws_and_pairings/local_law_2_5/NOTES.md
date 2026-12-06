# local_law_2_5: notes

> Integrator's note (run 16): reviewed by separate hostile AI agents: z42 (`reviews/review_z42.md`: LL-2, LL-5 hold, the last existence case of LL-5 written out by z42; LL-S, LL-3, LL-7, LL-T hold; LL-U a conjecture), prior art z44; sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

Written by an AI model, not read by a person. Sub-agent `loc`, 28 November 2026. Tier D, experiment with written
proofs (tier C, read by no person and no reviewer); no count of the census changes, no existing file was edited,
nothing was sent or published. No novelty is claimed.

## Files

| file | what |
|---|---|
| `LOCAL_LAW.md` | definitions and conventions of the exact local test; lemmas LL-A2, LL-A5, LL-S; Theorems LL-2, LL-5 with hand proofs; LL-3, LL-7, LL-T (tables for every tuple at 2, 3, 5, 7) by enumeration; Conjecture LL-U; relation to Theorem E and Proposition N; the density 1/360; prior art searched; not done |
| `ll_lib.py` | own implementation (no repository local code): labels, the three-valued search `joint` over classes of `(m : n)` modulo `p^N`, the exact allowed set `exact_allowed` of an integer ratio |
| `ll_enum.py` / `.txt` | the enumerations behind LL-2, LL-5, LL-3, LL-7: all classes of `ℙ¹(ℤ/2⁴)`, `ℙ¹(ℤ/5^N)` (`N ≤ 5`), `ℙ¹(ℤ/3^N)` (`N ≤ 6`), `ℙ¹(ℤ/7^N)` (`N ≤ 4`) |
| `ll_crosscheck.py` / `.txt` | own code against the repository's `exact_local.allowed_at` / `tuple_descent.Local` on 840 ratios, primes 2, 3, 5, 7, 13; the labels at 2 against a list of squares modulo `2⁷` |
| `ll_witness.py` / `.txt` | the explicit points of the hand proofs on all ratios `m ≤ 400` in their cases |
| `ll_general.py` / `.txt` | G1/G1b: the full tables for all label tuples at 2, 3, 5, 7; G2: the stored residual tuples of `explore4/out_*.jsonl`; G3: sampled ratios near the degenerate points at 3, 5, 7, 13, 17 |
| `ll_octic.py` / `.txt` | sampled ratios off the degenerate points at 13, 17, 29, 37 (including the roots of the octic) |

## Running (from the repository root; every output ends with `# matches`)

```
python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_enum.py        # under 1 s
python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_crosscheck.py  # 3 s
python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_witness.py     # 2 s
python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_general.py     # 3 s
python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_octic.py       # 3 s
```

Needs sympy and numpy only through the repository's code in `ll_crosscheck.py`; the other scripts use the standard
library. Seeds are fixed (20261128, 7, 11).

## Proved (written out; depends on what is named)

- LL-A2 (square classes of `ℚ_2(i)` from `x, y` modulo 8), LL-A5, LL-S (`τ⁺ ↔ τ⁻` under `(u,v) ↦ (−u,v)`).
- **LL-2**: for coprime `m, n`, `τ⁺` and `τ⁻` pass at 2 iff `4 | m`. Hand proof (depends on LL-A2) and, separately,
  the enumeration modulo 16.
- **LL-5**: `τ⁺` and `τ⁻` pass at 5 iff `25 | m² + n²`. Hand proof (cases A, B, C, D; the existence case `c = 2`
  with `η = −1`, `χ(w) = χ(n)`, completed in its last existence case by review z42) and, separately and completely, the enumeration of `ℙ¹(ℤ/5⁵)`.
- By enumeration only (depends on `ll_lib.joint`, LL-A2, LL-A5 and the completeness argument of LOCAL_LAW §5):
  **LL-3** (both pass at 3 at every ratio), **LL-7** (both pass at 7 iff `7 | m² − n²`), **LL-T** (the allowed set
  of every tuple at 2, 3, 5, 7 depends only on `(m : n)` modulo 8, 1, 25, 7; tables in LOCAL_LAW §6).
- Claims (a) and (b) of the brief are confirmed as stated; no correction.

## Tested (counts per distinct case)

- Own exact test = repository's local code: 4,200 of 4,200 (ratio, prime) comparisons of full allowed sets (840
  ratios; 2, 3, 5, 7, 13). `τ^±` against the two laws: 1,680 of 1,680 at 2 and 1,680 of 1,680 at 5.
- Labels at 2: 6,120 Gaussian integers against the squares modulo `2⁷`, no disagreement.
- Explicit points: 16,324 of 16,324 (ratio, tuple) cases at 2; 1,930 of 1,930 ratios at 5 in the four cases with a
  fixed point (1,310 further ratios are in the two cases whose point depends on the ratio; not tested by this script,
  covered by the enumeration).
- Stored residual tuples (937 ratios, 6,904 pairs, 6,504 tuples): 6,904 of 6,904 labels in the allowed set at each
  of 2, 3, 5, 7; 8, 1, 8, 5 label orbits met, all uniform.
- Conjecture LL-U: 1,560 ratios near the degenerate points (3, 5, 7, 13, 17; 312 groups, none with two sets);
  2,320 ratios off them (13, 17, 29, 37; 580 classes modulo `p²`, none with two sets).

## Failed, corrected, or weaker than hoped

- A first version of `ll_general.py` ran `p = 5` at level 4 and reported 4 of 8 label orbits as not uniform; that
  was missing precision (level 5 decides every class), not a real dependence.
- Its helper for "smallest modulus" confused the class `m/n ≡ 1` with `n/m ≡ 0`; fixed (tagged keys).
- The hand proof of LL-5 did not write the last existence case in full; review z42 wrote it out (LOCAL_LAW §4).

## Not done

- No review by a second agent; nothing in Lean.
- No hand proof of LL-3, LL-7, LL-T. Conjecture LL-U not proved for `p > 7`, octic primes sampled only to `p²`.
- Five-form test (centre form) not treated; partner map not used.
- Web prior-art search was two queries; no paper was opened; Zenodo and GitHub were not searched.
- The relation to `Cand` (Theorem E) is read off the tables by hand, not machine-checked.
