Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# NOTES for `seven_goal_modular/` (round 13, sub-agent `frey`, 28 November 2026)

Task: try the modular method (Frey curves, level lowering) on the side supports with twist ±3 of the
seven-square problem with centre root `p^k q^l`. Tier D throughout: no reviewer, no person. No priority claims.

## Files

| file | what it is | run time |
|---|---|---|
| `MODULAR.md` | the note: ternary forms, statements 7G-M-1 to 7G-M-4, what blocks the method, literature | — |
| `identities.py` / `.txt` | exact check of (T1), (T1*), (N1), (I) and coprimality facts on 3376 cases; PARI: irreducibility of `T` over `ℚ, ℚ(i), ℚ(ζ₈), ℚ(ζ₁₂), ℚ(ζ₂₄)`; a 7-cycle and non-square discriminant for `P` | 0.4 s |
| `mod8.py` / `.txt` | 7G-M-1 (residue of `U` mod 8: 15 360 residue cases, 11 760 exact values), mod 16 and mod 9 conditions (7G-M-2), the quartic character of 3 on 2212 primes, and the list of sign patterns removed (part 5) | 0.8 s |
| `unit_relation.py` / `.txt` | 7G-M-3: complete enumeration of three-term relations between monomials in `z, z−1, z+1, T, T*` (`k = 5, 6`): 77 969 and 113 135 candidate triples, 8 relations each | 2.4 s |
| `frey_levels.py` / `.txt` | PARI: the trivial curve `Y² = X(X−2)(X+1)` (conductor 96; norm 576 over `ℚ(i)`), newforms of levels 6–96, the non-elimination at 6 auxiliary primes, local reduction of the Frey curve of (T1) over `ℚ(i)` on 46 primes, perfect-power test of `r` on 9732 primes | 0.3 s |

Run each from the repository root: `python3 -I experiments/research-pairing/seven_goal_modular/<name>.py`.
All four end with `# matches`. They read (never write) `../hourglass_long_shots/lslib.py`,
`../hourglass_long_shots/input_residual_*.txt` and `../seven_cyclotomic/residual_k6_l6_round12.txt`. Python 3 with
sympy and cypari2; no `/tmp` paths; deterministic (no random numbers).

## What is proved (written proof in `MODULAR.md`; depends on what is named)

- **7G-M-1**: `U ≡ 1 + e₁ + e₃ (mod 8)` and `μ ≡ 1 + e₁ + e₃ (mod 8)` in every side family. Self-contained (five
  lines), plus exhaustive residue check.
- **7G-M-1a**: for `e₁ = +1`, `gcd(P, P*) = 1`: no solution with `e₃ = −1`; `μ = +3^j` (`j` odd) for `e₃ = +1`. Depends on
  Lemma X and Theorem HgSide (b), (d) of round 10 (AI-reviewed only); `μ = +3` also on Lemma HgT of round 11.
- **7G-M-3**: the list of three-term unit relations for `k = 5, 6`. Depends on the Mason–Stothers theorem (cited
  from memory, not checked against a source) and on the enumeration script.

## What is computed or tested

- 7G-M-2 (a), (b): exhaustive over residues modulo 16 (256 odd classes of `X`, of `Y`, `L = 1, 2`) and modulo 27/9.
- 7G-M-2 (c): "3 is a fourth power mod `p` iff 3 divides the even coordinate", tested on 2212 primes, not proved.
- Frey curve of (T1): reduction types at `1+i`, `π`, `π̄` and at the 165 primes of `ℤ[i]` dividing `r`, on 46 primes
  `p < 3000` and `k = 5, 6` (with `C := A + B`, since no solution exists to test on).
- Newform spaces (PARI): levels 6, 12: dimension 0; 24: 1; 48: 1; 96: 2.

## Sign patterns removed (one-to-one list in `mod8.txt`, part 5)

20 of the 40 open side sign patterns of the round-12 list `k, l ≤ 6` (one per side support: the pattern with
`e₃ = −1`). **No whole support is removed; the residual count of 86 supports is unchanged.** In the round-10 lists
`k ≤ 10, l ≤ 2` and `k ≤ 16, l = 1`: 8 of 40 and 12 of 54 open side patterns (statuses as of round 10).

## What failed / negative results

- The modular method closes nothing. Reasons (MODULAR.md §5): the only ternary form over `ℚ(i)` has the unknown
  coefficient `2·Re(π²)`; the exponents at `π` and `π̄` are `4k − 2` and `4k`, so a prime above `p` always stays in the
  level; the trivial point `2 + 1 = 3` gives a non-CM curve of conductor 96 whose form cannot be eliminated; `l` a
  power of 2 leaves no odd exponent; over `ℚ(i)` level lowering is conjectural.
- No three-term relation with all terms `S`-units exists among the units the identity provides (7G-M-3).
- Factoring `T` over `ℚ(i)`, `ℚ(ζ₈)`, `ℚ(ζ₁₂)`, `ℚ(ζ₂₄)`: irreducible in all cases.

## Not done

- No review by anyone. No Lean.
- Theorem HgSide and Lemma HgT were used, not re-derived.
- The conductor exponent 6 at `1 + i` is observed on samples, not proved; no Bianchi forms computed (no software).
- Klein-form test for the degree-12 form and `GL₂`-type test for the Jacobians of `y² = D(c)`: not run.
- 7G-M-3 only for `k = 5, 6` and for units defined over `ℚ(i)`; covers of the `z`-line not considered.
- The hand derivation `v₂(L) + v₂(d) = v₂(K − 1) + v₂(b)` in MODULAR.md §3 has no script.
- Literature: four abstracts opened; everything else is marked "from memory" in MODULAR.md §8. Prior art: one
  web search and two files of uwe-schwarz's repository through a summarising reader; Zenodo, MathPages,
  multimagie.com were not searched in this run.
- Interior and 2b supports: not touched.
