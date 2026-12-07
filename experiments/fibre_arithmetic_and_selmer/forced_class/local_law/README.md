Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research round r27 (5 December 2026). Not checked by a person.

# `local_law/`: Theorem 1, when the forced class is a Selmer class

**Theorem 1 (tier C since the owner's decision of 7 December 2026; a written proof; the separate AI review REV-B found that it holds).** For coprime `m > n ≥ 1`
with `b = m² + n²`, the forced class `c = (1, 2b, 2b)` lies in the 2-Selmer group of `E′` (equivalently, the curve
`D: z0² = n²X + m², z1² = m²X + n², z2² = 2b(X + 1)` is everywhere locally soluble) **if and only if** (P5) every
prime `p ≡ 5 (mod 8)` divides `b` to an even power, and (P2) if `m, n` have opposite parity then `4 | mn`, and if
both are odd then `b ≡ 2 (mod 16)`. Proof: [THEOREM_1.md](THEOREM_1.md) §3 (also [../theorem_b/PROOF.md](../theorem_b/PROOF.md) §2).
REV-B re-derived every case by hand and ran its own local-point search on 362 random ratios (all agree;
[reviews/review_revb.md](../../../../reviews/review_revb.md) §3.1, §2c).

(P5) is the second clause of `IsMSS.edge_norm` (Lean, tier A; Result 1b); the clauses "b is a square modulo 7, 17, 31,
47" of `edge_norm` are not seen by `D`.

## Files

| File | What | Made by (round 27; times on a 4-core machine) |
|---|---|---|
| `THEOREM_1.md` | statement and proof (r27 item 1 NOTE.md) | — |
| `els_D2.py` | fast checker: is `D` everywhere locally soluble at `m : n`? (own p-adic ball search, no Selmer code) | `python3 -I -B els_D2.py LO HI > out` |
| `els_D.py` | slower first checker, same question | `python3 -I -B els_D.py 60 > els60.txt` (9 s) |
| `els60.txt`, `els60b.txt` | the two checkers on every coprime ratio with `m ≤ 60`: identical files | `els_D.py 60`; `els_D2.py 2 60` (1 s) |
| `check_law.py` | compares a run of `els_D2.py` with the law (P5) ∧ (P2), and reads the census pairs from `MagicSquareOfSquares/G1Census1000.lean` | `python3 -I -B check_law.py <repo> els_a.txt els_b.txt els_c.txt els_d.txt` (25 s) |
| `check_law.out` | its output on the 1,216,587-ratio run below | — |

## The 1,216,587-ratio run (summary; the four outputs, about 25 MB, are not in the repository)

`python3 -I -B els_D2.py 2 1000 > els_a.txt` and the same for `1001 1414`, `1415 1732`, `1733 2000` (about 6 minutes
each, in parallel): one line `m n True/False failing-places` per coprime ratio `n < m ≤ 2000`.

| file | ratios | `m` from–to | locally soluble | sha256 |
|---|---|---|---|---|
| els_a.txt | 304,191 | 2–1000 | 66,476 | `ac8de7f2d4f4b9b9f1026f4e5c4c4210fee052200ea2b79b5b0aa5e88174a551` |
| els_b.txt | 303,808 | 1001–1414 | 63,086 | `844481862bcbd1a5b26320abf7615308b715b77ee78d2a1d0e50bbb0f6072360` |
| els_c.txt | 304,078 | 1415–1732 | 62,377 | `a932d99a78c757af37ce97eac6c918839d1fa01b0ac302e9f795cbba6d2e6add` |
| els_d.txt | 304,510 | 1733–2000 | 61,865 | `037fb9544437b6cf49090bc7f88cd94b6f22878e19c0c9898a67825787c33364` |
| total | 1,216,587 | | 253,804 | |

`check_law.out`: the direct test and the law agree on all 1,216,587 ratios (0 mismatches, 0 undetermined); all 425
census pairs are locally soluble and satisfy the law. A failed local search is not a proof of insolubility, so the
run checks the theorem numerically; it is not a second proof.
To regenerate, run the four commands above (about 6–7 minutes on one core per part).
