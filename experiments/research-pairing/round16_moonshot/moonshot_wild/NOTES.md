Written by an AI model, not read by a person.

# NOTES — moonshot_wild (sub-agent `wild`, round 16, 29-30 November 2026)

Lane: ideas from outside the descent programme, each with a kill test. Main note: `MOONSHOT_WILD.md` (table of
verdicts at the top, statements W-1 … W-8). Tier D: one AI model, no review, no Lean. No census count is changed; no
existing file is edited.

## Files

| File | What it is | Needs | Run time (shared 2-core machine) |
|---|---|---|---|
| `MOONSHOT_WILD.md` | the note: one section per idea, statements, proofs, verdicts, prior art searched | — | — |
| `w6_function_field.py`, `.txt` | W-6c: exact search for polynomial magic squares of squares whose centre root is `s^a t^b (s+t)^c`, degree ≤ 6; control on seven squares | sympy | 35 to 50 s |
| `w2_resonance_abc.py`, `.txt` | W-2a step (3): resonant pairs of the nine-line arrangement; abc qualities on near misses and a random sample (seed 20261129) | sympy | about 3 s |
| `w3_sign_quotients.py`, `.txt` | W-3a checks and W-3b: all sign-change quotients with `p_g = 0`, orbits, invariants | standard library | about 12 s |
| `w1_w4_w8_small.py`, `.txt` | W-1 (Frey valuations, `j = 1728`), W-4 (halving), W-8a (the polynomial `J`, 27 not a square) | sympy, cypari2 | about 2 s |

Run each from the repository root: `python3 -I experiments/research-pairing/moonshot_wild/<name>.py > …/<name>.txt`.
All four end with `# matches`. None uses Sage, the network, random numbers without a fixed seed, or absolute paths.
PARI is used only for conductors, minimal discriminants and `j` (facts independent of any choice of basis or points).

## Proved (arguments written out in `MOONSHOT_WILD.md`; each depends on what is named)

- W-2a: the only three-term identities between monomials in the nine roots are the 8 line relations times a
  monomial. Depends on: Brieskorn/Orlik–Solomon (recalled), Mason–Stothers (recalled), the enumeration of
  `w2_resonance_abc.py`.
- W-3a: `q = 0`, `p_g = A₆ + 3A₈` for every sign-change quotient. Depends on: the formula for double planes with
  rational double points; quotient singularities are rational (both standard, recalled).
- W-4a: no dominant rational self-map of `V` of degree > 1. Depends on Kobayashi–Ochiai (recalled).
- W-6 reduction; W-6a (centre root with ≤ 2 distinct roots: only constant solutions), by hand, no dependency;
  roots of degree 1: none, by hand.
- W-6b (≤ 3 distinct roots): **proved given** the strong form of the Brownawell–Masser inequality (recalled, NOT
  confirmed in this session; only a weaker quoted form was confirmed, and with it the proof has a gap for
  `7 ≤ d ≤ 45`) and given W-6c for `d ≤ 5`.
- W-8a: the signed root matrix is never orthogonal up to scale over ℚ (27 is not a square).

## Computed / tested (counts per distinct case)

- W-6c: 22 exponent patterns `(a, b, c)`, `a + b + c ≤ 6`; 19,191 type 4-tuples; 0 with a nine-square solution.
  Control: 51 of 51 equal-type triples soluble for seven squares; 0 other triples soluble.
- W-2: 115,463 (support, partition) patterns; 8 pass; all 8 are triple points. abc quality: 7 lines of two near
  misses (max 0.956), 300 random lines (max 0.850).
- W-3: 10,356 codes with `p_g = 0`, 1,444 orbits; by support 500 / 800 / 144 orbits for `s ≤ 5`, `= 6`, `= 7`;
  71 of the 144 with rational double points only; 84 weight-6 words in 16 orbits; `p_g` checks 111, 0, 1, 7, 31.
- W-1: 7 lines, 23 odd primes, 0 removable for `l = 3, 5, 7`; `j = 1728` on 7 of 7.
- W-4: 0 of 28 halves are again doubles.

## Failed / dead

W-1, W-2 (as a route to abc), W-3 (as a route to an obstruction), W-4, W-5 (duplicate of Theorem S), W-8a, W-8b,
W-8c: see the table of verdicts. A first run of `w1_w4_w8_small.py` failed on a cypari2 attribute (`disc` is a
method); fixed.

## Not done

- W-6 for a centre root with four or more distinct roots (the general polynomial case is NOT decided).
- Reading Brownawell–Masser's Theorem B itself; W-6b should not be cited before that.
- Kodaira dimension of the quotients with a `(1/4)(1,1)` point; minimality / fundamental group of the
  Campedelli-type quotients; quotients involving permutations of cells.
- The bodies of Auel–Singer and of Bruin–Thomas–Várilly-Alvarado (abstracts only); Zenodo, GitHub, multimagie.com
  were not searched for these ideas. Nothing here is claimed to be new.
- W-7 (density/probabilistic count) skipped as the task allows. No Lean. No second-agent review.
- The hexagon-conic remark over `ℚ(√2, √3)` was not worked out.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
