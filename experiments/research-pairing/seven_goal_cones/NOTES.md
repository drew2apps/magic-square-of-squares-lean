Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# NOTES: seven_goal_cones

Research session, 28 November 2026 (round 13, sub-agent "cone"). Tier D: not reviewed. Nothing committed, pushed,
posted or sent. No priority is claimed (`CONES.md` §8). Names: 7G-F, 7G-W, 7G-S, 7G-N. No existing file was edited;
`hgfix.py` (round 11) and `cyc7.py` (round 12) are imported. `pinch.py` is not imported (it reserves 4 GB for PARI).

## Files

| file | what it is |
|---|---|
| `CONES.md` | statements, proofs, the negative result with its reasons, what was not done, prior art |
| `g7.py` | library: `G(m, n)`, the four integers `T₀, T₁, T₂, T₃`, the oriented sums `S_p`, `S_q` |
| `web_identities.py` → `.txt` | exact integer checks: (A) the three product forms and their monomials `P, Q` (3240 cases), (B) the seven identities of 7G-W (a) (11 232 cases), (C) the monomial form of `S_p S_q` (1728 cases) |
| `web_planted.py` → `.txt` | 7G-W (b): the divisibilities `p^{4k−2j} | S_p`, `q^{4l−2h} | S_q` on 63 168 planted weighted solutions; control without the relation (56 of 63 168 have one of the two) |
| `cone_classify.py` → `.txt` | every open sign pattern of the round-12 residual list (non-side supports), alternative by alternative: proof / C2 / bounded / strip I, II, III (with cofactor bounds and the number of systems) / cone (with its interval of `log p / log q`) |
| `cone_landscape.py` → `cone_landscape_12.txt` | the same for near-corner supports (`j = h = 1`), `2 ≤ k, l ≤ 12`, worst alternative per sign pattern (no pinch step: "strip" includes strips already solved in round 12, e.g. `(2,4)` and the 2b support of `(3,3)`) |
| `cone_experiment.py` → `.txt` | exact experiment in the `(4,4)` cone, all primes `p ≡ 1 (4)` below `2·10⁷` |

## How to run (repository root; each ends with `# matches`)

    python3 -I experiments/research-pairing/seven_goal_cones/web_identities.py     # < 1 s
    python3 -I experiments/research-pairing/seven_goal_cones/web_planted.py        # 2 s
    python3 -I experiments/research-pairing/seven_goal_cones/cone_classify.py      # 11 s
    python3 -I experiments/research-pairing/seven_goal_cones/cone_landscape.py 12  # 80 s
    python3 -I experiments/research-pairing/seven_goal_cones/cone_experiment.py    # 40 s (argument: bound on p)

Needs sympy (through `cyc7`) and cypari2 (through `hgfix`; `isprime`, `factor`, `sqrt` of `Mod`). Deterministic,
no random numbers. `cone_classify.py` reads `../seven_cyclotomic/residual_k6_l6_round12.txt`.

## What is proved (written proofs in `CONES.md`, tier D, not reviewed)

- 7G-F: the three product forms (12), (13), (23) with the sign table, for both third lines `(k−1, ±(l−1))`; the
  corollary on `D = Re or Im (π²σ²)`.
- 7G-W: (a) identities for `T₀, …, T₃` (any seven-square configuration); (b) `S_p = c_p p^{4k−2j}`, `S_q = c_q q^{4l−2h}`,
  `c_p, c_q` prime to `pq` (depends on FC Lemmas 2, 3 and Step B (i)); (c) `c_p c_q = ±(4D² − p^{2j}q^{2h})`;
  (d) `c_p c_q` is odd, not divisible by 9, all its primes other than 3 are `±1 mod 12`. For families (α), (β) of
  `CONES.md` §0 with `j < k`, `h < l`.
- 7G-S: the reduction of strips of types II and III to systems in `(τ, ρ)` (the eliminations were not run).
- 7G-N (i): cofactor equations with independent exponent vectors impose no condition on the point of the
  relation curve. (ii)–(iv) are explanations, each with its reason; (v) is a heuristic count.

## What is tested (counts per distinct case)

- 3240 + 11 232 + 1728 exact identity cases; 63 168 planted weighted solutions (all pass), 63 168 controls.
- Classification: 66 supports, 196 open sign patterns, 905 alternatives: 693 proof, 4 C2, 8 bounded, 88 strips
  (36 I, 12 I/II, 12 I/III, 14 II, 14 III), 112 genuine cones; 34 supports with a cone, 32 without.
- Landscape `2 ≤ k, l ≤ 12`, near-corner: 2a 312 cone / 48 strip / 12 bounded / 112 closed sign patterns; 2b
  380 / 44 / 16 / 44.
- Experiment: 635 170 primes, 20 192 pairs with the first step at `q`, 1 inside the cone, 0 with `p | F₂(σ)`, 80 768
  tests, relation never zero, `v_q(S_q) ≤ 6` (needed 14).

## What failed / negative results

- No contradiction, no smaller cone, no descent, no elimination of a prime from the three product forms and the
  four integers: reasons in `CONES.md` §4. **No support of the residual list is closed in this folder.**
- The first attempt to close a strip of type II by hand (`(5,4)`, lines `(5,4), (5,−4), (4,3)`, `d₁ = 4`) stopped at
  the count of systems: `r₁⁴|c_p| < 1875`, 277 admissible values of `|κ|` after 7G-W (d).
- An enumeration over `p` cannot populate the cone (expected number of first-step pairs grows like `P^{1/4}/log²P`).

## Not done

- No resultant elimination at all (7G-S and the 44 type-I alternatives of round 12 remain to be computed); the 8
  bounded alternatives not enumerated.
- No genus or rank computation for the curves `R_{k,l} = 0`.
- 7G-W (b) coprimality, (d), and the 7G-S formula are not machine-checked (no solution exists to test on).
- 2a supports with third line `(−(k−j), l−h)` and 2b supports with `n₂ ≥ 0` or `m₃ ≥ 0` are covered by 7G-W (a) but
  not by (b)–(d) as stated (they do not occur in the residual list).
- Prior art: bounded search only; GitHub code search returned incomplete empty results; multimagie.com and the
  repository web page could not be fetched; no paper was opened in this round.
- No reviewer, no Lean.
