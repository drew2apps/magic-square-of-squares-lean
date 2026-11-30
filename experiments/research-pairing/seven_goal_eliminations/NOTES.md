Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# NOTES: seven_goal_eliminations

Research session, 28 November 2026 (round 13b). Tier D: not reviewed. Nothing committed, pushed, posted or sent.
No priority is claimed and nothing is called new (`ELIM.md` §7). Names: 7G-E-1 (modular certificate), 7G-E-2
(coprime exponents), 7G-E-3 (the substitution `τ → (1+τ)/(1−τ)`), 7G-E-4 (bounded alternatives).

## Files

| file | what it is |
|---|---|
| `ELIM.md` | statements, proofs, results, dependencies, what was not done |
| `elim7.py` | library: explicit first-step factors and `case_data` (copied from `../seven_cyclotomic/pinch.py`, so that PARI is not started with a 4 GB stack on import), `normal_form` with the true third sign, the three strip types with coprime exponents, the lists of constants, stage 1 (`System.phi_set`, `System.sieve`: numpy, integers modulo `r`), stage 2 (`System.pari_polys`, `exact_points`: PARI through cypari2) |
| `run_elim.py` → `run_elim.txt`, `elim_checkpoint.txt`, `residual_k6_l6_round13b.txt`, `closed_round13b.txt` | the run on the 66 non-side supports of `../seven_goal_residual/residual_k6_l6_round13.txt`; the report per support, sign pattern and pair of factors; the table of all 400 systems (line 1 is the notice, the rest is JSON); the new residual list; the supports closed here |
| `elim_control.py` → `elim_control.txt` | planted solutions through both stages, the two stages against each other, the identity of 7G-E-3, the normalisation of the factors |
| `repro_round12.py` → `repro_round12.txt` | the 28 sign patterns closed by pinch in round 12, redone |

## How to run (repository root; each ends with `# matches`; PARI stack 1 GB, at most 3 GB)

    python3 -I experiments/research-pairing/seven_goal_eliminations/elim_control.py     # 1 min 20 s to 2 min 30 s
    python3 -I experiments/research-pairing/seven_goal_eliminations/repro_round12.py    # 45 s to 2 min
    python3 -I experiments/research-pairing/seven_goal_eliminations/run_elim.py         # 1 min to 1 min 30 s with the delivered elim_checkpoint.txt; 33 min without it

Needs numpy, sympy, cypari2. Deterministic (fixed seed in the control; no random choice elsewhere). Run times are
on a machine with two cores shared with other jobs.
`run_elim.py` without `elim_checkpoint.txt`: the delivered table was filled in three passes (the first with the
resultant in `ρ` for type III and without the systems of `k + l = 11`; the later ones as the script is now, type III
eliminating `τ`); the stage times recorded in the table add up to 43 min (type I 3 min, type II 14 min, type III
27 min). A single run from an empty table (the script as
delivered, apart from two timing fields then still written to the table and one line of legend) was made in a
scratch copy: **33 min**; its 400 entries, `run_elim.txt` and `closed_round13b.txt` are identical to the delivered
ones (for the 16 type-III systems first computed with the resultant in `ρ` this is also a second computation by
the other elimination).

## Results (all counts per distinct case)

- `run_elim.txt`: 86 supports in the round-13 list; **32 closed here** (18 interior, 14 of shape 2b); by set of
  methods: pinch 7, C2 + pinch 17, strip II 3, strip III 3, enumeration 2; by `k + l = 8, …, 12`: 4, 8, 9, 6, 5.
  **54 still open** (20 side, 9 interior, 25 of shape 2b); by `k + l = 6, …, 12`: 2, 6, 6, 12, 12, 10, 6.
  Sign patterns: 84 closed here, 112 open with a genuine cone, 20 open on side supports, 128 closed before.
  400 systems, 127 480 constants: 126 512 excluded by the modular certificate (largest prime needed 131),
  968 by resultant (16 distinct values: `±1, ±3, ±5, ±9, ±25, 121, 363, ±625, ±1875`); no admissible rational point,
  no undecided case.
- `elim_control.txt`: (A) plants on small supports: 20 / 15 / 15 for types I / II / III, none excluded by stage 1,
  all returned by stage 2; (B) plants on supports of the list: 48 per type, none excluded by stage 1, and the
  divisibility of 7G-W (b) holds on all 96 plants of types II and III; (C) 1320 constants of six small systems:
  1200 excluded by stage 1, none of them has a finite rational point in stage 2; 120 not excluded, of which 94
  have a finite rational point (the other 26 were not examined at `τ` or `ρ = ∞`); (D) 24 of 24 identities;
  (E) contents 1 or 2 (up to sign), unit multipliers `1, i, 1 ± i` (the latter only with content 2).
- `repro_round12.txt`: 28 sign patterns on 11 supports; identical verdict and methods in round 12's normal form: 28;
  closed with the true signs: 28; 128 systems, 3616 constants, 272 resultants (round 12: about 55 min for its
  whole run, most of it these eliminations).

## Status words

- 7G-E-1, 7G-E-2, 7G-E-3 (the identity), 7G-E-4: written proofs in `ELIM.md`, tier D, not reviewed.
- "closed here": exact computations (integer arithmetic modulo primes; PARI resultants and rational roots; exact
  enumeration), for all primes, **given** the statements of rounds 10–13 listed in `ELIM.md` §5 (all unreviewed or
  under review) and, where "C2" appears, the sweep. Of 7G-W only the divisibility and the size of `S_p, S_q` are
  used; its coprimality and mod-12 parts are not used anywhere.
- "tested": the controls above, with their counts.

## What failed or was changed on the way

- Type III with the resultant in `ρ` was 4 to 6 times slower than type II on the mirror support; eliminating `τ`
  instead fixed it (`exact_points(..., elim='t')`).
- The first version of control (E) rejected a content of `−2` (a sign); the check now uses the absolute value.
- A modular certificate cannot exclude the constants for which an inadmissible point solves the system; this
  is why stage 2 is still needed (968 resultants).

## Not done

- Genuine cones (112 patterns, 34 supports) and side supports (20): nothing.
- A second implementation of both stages: review z47 (see `ELIM.md` §6); no Lean; exponents above 6 not treated.
- The 26 constants of control (C) that survive stage 1 without a finite rational point were not examined at
  infinity.
- Running Python without `-B` writes `__pycache__` files in this folder, `../seven_cyclotomic/` and
  `../hourglass_fixed_prime_power/` (byte-code only; in this copy they were removed here and restored there; no
  source file outside this folder was changed).
