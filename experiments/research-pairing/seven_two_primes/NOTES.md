# NOTES: seven_two_primes

Written by an AI model, not read by a person. Sub-agent `sev`, 28 November 2026 (round 10, priority 1). Reviewed in
run 15 by a separate hostile AI agent (z38, `reviews/review_z38.md`): the written proofs hold (tier C), the counts are
tier D (reproduced exactly by z38's own code, `experiments/referee_z38/`). Names changed after z38 (old names in
parentheses): Lemmas HgA (A), HgB (B); Theorem HgSide (M), Corollary HgSide (S); Theorems Hg21 (P), Hg41 (P4), Hgl1 (L1),
Hg5 (E), HgFin (F); the scripts keep the old names. No existing repository file was changed; nothing was sent or published.

## Files

| file | what it is |
|---|---|
| `SEVEN_TWO_PRIMES.md` | theorems with proofs (Lemma HgA, Lemma HgB, Theorem HgSide, Theorems Hg21, Hg41, Hgl1, Hg5, HgFin), the table family → status, residual |
| `PRIOR_ART_7.md` | what Voronsbekher's record and uwe-schwarz's notes contain; what was not read |
| `s7lib.py` | exact Gaussian-integer and formal-polynomial helpers (no PARI) |
| `ident_check.py` / `.txt` | exact checks of the algebra of Lemmas HgA, HgB, X, identity (I), and the `p²q` forms |
| `contents.py` / `contents_12.txt` | Theorem HgSide(c), (d): gcd(P, P*), resultants, possible contents of `U`, genus, for `k ≤ 12` |
| `seven_rules.py` | applies Lemmas HgA, HgB, Theorem HgSide to every support and sign pattern; exact finite checks |
| `seven_rules_6_6.txt`, `residual_k6_l6.txt` | output and residual list for `k, l ≤ 6` |
| `seven_rules_16_1.txt`, `residual_k16_l1.txt` | the strip `l = 1`, `k ≤ 16` |
| `seven_rules_10_2.txt`, `residual_k10_l2.txt` | the strip `l ≤ 2`, `k ≤ 10` |
| `p4q_check.py` / `.txt` | the finite computation of Theorem Hg41 (`e = p⁴q`) |
| `small_search.py` / `.txt` | independent exact search for `p²q`, `p³q`, `p²q²`, `p³q²` |

## How to run (from the repository root; every script ends with `# matches`)

    python3 -I experiments/research-pairing/seven_two_primes/ident_check.py        # 2 s
    python3 -I experiments/research-pairing/seven_two_primes/contents.py 12        # 6 s
    python3 -I experiments/research-pairing/seven_two_primes/seven_rules.py 6 6    # 15 s; writes residual_k6_l6.txt
    python3 -I experiments/research-pairing/seven_two_primes/seven_rules.py 16 1   # 1 s
    python3 -I experiments/research-pairing/seven_two_primes/seven_rules.py 10 2   # 1 s
    python3 -I experiments/research-pairing/seven_two_primes/p4q_check.py          # 1 s
    python3 -I experiments/research-pairing/seven_two_primes/small_search.py       # 45 s

`seven_rules.py` writes its residual list next to itself (a side effect; the printed output is the `.txt`).
`contents.py` and `p4q_check.py` use sympy (gcd, resultant); nothing uses PARI. `seven_rules.py` imports
`../sunit_r2/s2lib.py` and copies the rule logic of `../sunit_r2/s2_patterns.py`.

## Proved (written proofs; dependencies)

- Lemma HgA, Lemma HgB: unique factorisation only.
- Theorem HgSide: Lemma X(ii) (round 9, tier C after review z34; one relation), unique factorisation; (b') uses the ring of integers of
  `ℚ(i, √μ)` (a norm argument, no class group).
- Theorem Hg21 (`p²q`, `pq²`): S2 (tier C) for the support; Lemma HgA (the factorisation of `Im σ'⁴`), Lemma X(ii); then by hand.
- Theorem Hg41 (`p⁴q`, `pq⁴`): Theorem Hgl1, Theorem HgSide, one gcd and one resultant (sympy), and 400 exact cases.
- Theorem Hgl1 (`l = 1`, all `k`): S2 for the list of supports with `l = 1`; Lemmas HgA, HgB; Theorem HgSide.
- Theorem HgFin: Faltings (finite, ineffective); genus by Riemann–Hurwitz; `P` squarefree by a two-line argument.

## Computed (scripts applying the lemmas)

- Theorem Hg5: `(k, l)` with `k + l ≤ 5` have no open support (`seven_rules_6_6.txt`, and Theorem Hg41 for `(4,1)`, `(1,4)`);
  `(3,2)`, `(2,3)` after exact finite checks.
- `k, l ≤ 6`: 1654 supports open in S2 → 310 (155 up to `σ ↔ σ̄`; 153 with Theorem Hg41). 44 supports closed after
  finite checks (368 912 prime pairs, two orientations each, 0 solutions). 0 sign patterns need rules P, Q, E.
- `l = 1`, `k ≤ 16`: 364 → 64 (32 up to `σ ↔ σ̄`), all σ-side. `l ≤ 2`, `k ≤ 10`: `residual_k10_l2.txt` (49; its 2 untested bounded cases, the support `(8, 2), (8, 1), (7, −2)` and its `σ ↔ σ̄`
  image, signs `(1, 1, −1)`, box `p ≤ 32`, `q ≤ 5.25·10⁵`, were tested exactly by review z38 with 0 solutions: 48).
- `contents.py`: 264 families `(k, α, e₁, e₃)`, `k ≤ 12`; 156 closed by Theorem HgSide alone; the gcd criterion and the
  content sets agree with Theorem HgSide(d) in all 264.

## Tested (experiments)

- `ident_check.py`: 2648 cases (factorisation), 36 000 cases (Lemma HgA as an equivalence; the divisibility holds
  in 160), 24 480 cases (Lemma HgB; the divisibility holds in 2), 384 side supports with signs (Lemma X, formal),
  64 990 cases `(π, E)` (`p²q` forms).
- `small_search.py`: 0 solutions: `p²q` 2 593 710 ordered prime pairs below 30 000; `p³q` and `p²q²` 370 272 pairs
  below 10 000 each; `p³q²` 107 912 pairs below 5000. `p4q_check.py`: `5⁴q`, 16 531 primes `q` below `5⁸`.
- There is no solution to test a proof on; the tests are of the intermediate identities and of the conclusion.

## What failed or was dropped

- First version of `ident_check.py` (4) had the wrong sign in `Im T = E p² x₂` (my error; fixed; S2's formula is right).
- Ideas 2 and 3 of the brief (explicit curves over `ℚ`, quotients, `ellrank`, Chabauty) were not carried out: the
  size arguments closed `p²q` first. No rank was computed. The claim in S2 §4 that the genus-1 quotients have
  rank 2 was not re-checked.
- For the residual `μ = ±3` no argument was found: in `ℚ(i, √3)` the prime `π` splits and the norm argument of
  HgSide(b') gives nothing more; a lattice (Minkowski) argument gives no contradiction.
- Idea 4(a) (conjugate relation and the other prime at once) was not pursued.

## Not done

- Reviewed in run 15 by a separate hostile AI agent (z38: every written proof holds); read by no person; no Lean.
  Lemma X is part of round 9's Theorem T2 (tier C since review z34; tier D when this folder was written).
- The polygon test in `seven_rules.py` is floating point with tolerance `10⁻⁹`, not interval arithmetic.
- `v_3(μ) ≤ 1` is computed for `k ≤ 12` only. The cyclotomic exceptions other than `(4, 3)` were not attacked.
- Interior supports with `8gh ≤ kl` and 2b supports with `16gh ≲ uu'`: no new idea; 53 + 54 remain for `k, l ≤ 6`.
- Prior art: Voronsbekher's PDF and five of uwe-schwarz's notes were not read (`PRIOR_ART_7.md` §1).
- The general rank-2 case (Gaussian integers of coprime norms that are not primes) is not covered: Lemma HgA
  needs prime powers.
