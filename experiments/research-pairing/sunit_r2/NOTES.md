# NOTES — experiments/research-pairing/sunit_r2

Written by an AI model, not read by a person. Sub-agent `s2`, 27 November 2026. Reviewed by z27 and z28 (run 14): the proofs hold (tier C), with text fixes.

## Files

| file | what it is |
|---|---|
| `SUNIT_R2.md` | Theorem S2 with proofs, the table of shapes, what is open |
| `PRIOR_ART_S.md` | the constant of Theorem S (ESS, Amoroso–Viada, Evertse), prior art, list of searches |
| `s2lib.py` | exact Gaussian-integer helpers shared by the scripts |
| `s2_setup_check.py`, `.txt` | set-up checks: list of `x` against the formula; first ultrametric step as a tested equivalence; Bremner's square |
| `s2_search.py`, `.txt` | exact search for solutions of the equation in rank 2 (four tiers) |
| `s2_patterns.py`, `.txt` | enumeration of all supports with `k, l ≤ 6`, shape classification, closing rules, table |
| `s2_rule_checks.py`, `.txt` | tests of the algebra behind rules L, P, Q; PARI ranks for rule E and for the two `p²q` curves |
| `s2_p2q.py`, `.txt` | the one open support for `e = p²q`: search over `ξ = m + ni`, `m ≤ 1500` |

Run each from the repository root as `python3 -I experiments/research-pairing/sunit_r2/<script>.py`. Every script
ends with `# matches`. Run times on this machine (2 cores): `s2_setup_check` 0.1 s, `s2_search` 27 s,
`s2_patterns` 0.7 s, `s2_rule_checks` 5 s (needs `cypari2`), `s2_p2q` 3 s. `s2_search.py` was run twice with an earlier,
smaller set of tiers and gave identical output both times; the final tiers were run once.

## Written proofs (tier C, read by no person; reviews z27, z28; in SUNIT_R2.md; dependencies in brackets)

- Step U and the two shapes 2a, 2b [unique factorisation in `ℤ[i]`; Theorem S1 for `A = 0` or `B = 0`].
- The divisibilities and inequalities of S2(b), including `p < 2q^l`, `q < 2p^k`, and `p < q` when `l = 1`.
- Rules C [Fermat–Euler, four squares in AP], L, F [Fermat, `X⁴ − Y⁴ = Z²`], I, P, Q [Fermat], E [PARI `ellrank`:
  conductor 34, rank 0, 6 points].
- No seven-square configuration has centre root `e = pq` (written proof) [unique factorisation, Fermat's `X⁴ − Y⁴ = Z²`, Fermat–Euler's four squares; Theorem S1 of round 8 or Lemma R1 if a prime is 2 or `≡ 3 (mod 4)`].
- For `e = p^k q` the list of possible supports; for `e = p²q` exactly one support remains (up to `σ ↔ σ̄`), and both sign types reduce to an explicit `σ⁴` (review z27).

## Tested (counts per distinct case)

- 12 centre roots `p^k q^l`, 89 values `x`: brute-force list equals the formula list, valuations as stated.
- First step as an equivalence: 28 512 cases, no exception; the divisibility holds in 224.
- Search: 10 731 + 406 + 55 prime pairs and 1948 pairs of Gaussian integers (1673 coprime norms): 0 solutions.
- 102 228 supports (`k, l ≤ 6`): each is U-excluded (96 306), 2c (2268), 2a or 2b; 1654 not closed by the rules (845 up to `σ ↔ σ̄`). `s2_patterns.py`'s '# matches' checks only `e = pq`; the counts are checked by comparing its output with `s2_patterns.txt` (review z28).
- Rule Q's gcd claim: 441 cases; rule P's 2-adic statements: 21 primes, 1344 triples; product formulas: 2000 points.
- `p²q`: 456 137 Gaussian integers `ξ`, four vectors each: 0 with square norm.

## Failed or negative

- The two-prime theorem is not proved. The elliptic quotients `E21a`, `E21b` for `e = p²q` have rank 2 (PARI), so
  the rank-0 argument that works for rule E does not work there.
- My first version of the valuation check claimed `v_p(x) = 2(k − |α|)` for all `α`; it is false for `α = 0`
  (then only `≥ 2k`); the script found it and the statement was corrected.
- The 2-adic sine condition closes only supports with the third vector on an axis.
- The timing file of the first search run was empty (shell `time` not captured); the time above is from a re-run.

## Not done

- Supports with the third vector inside a side or inside the box (shape 2a) and shape 2b with `4gh < uu'`.
- Genus-2/3 quotients for `p²q`; any Chabauty, Skolem or linear-forms-in-logarithms computation.
- Rank-2 groups not of the form `⟨ξ/ξ̄, η/η̄⟩` with coprime norms are covered by the search only (275 pairs).
- The proofs were read by two further AI agents (reviews z27, z28) and by no person; nothing in Lean. Papers were read through a summarising reader only; the form
  of Evertse's bound and of the Beukers–Schlickewei bound is unresolved (PRIOR_ART_S.md §1).
- The hint that coincident monomials lead to Fermat quartics `2X⁴ ± Y⁴ = κZ⁴` over `ℤ[i]` was not followed: rule C
  closes all coincident supports directly.
