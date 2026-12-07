Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research rounds r27, r28 and r30. Not checked by a person.

# `theorem_b/`: the sign of the forced class on the family F, its corollaries, and Theorem B′

Tier C since the owner's decision of 7 December 2026 for the written proofs (Part A, Theorem B with Corollaries 1–4, Theorem B′; Part C stays D, not named in the decision), tier D for the computations; see [../README.md](../README.md) and LEDGER.md, section
"The forced Cassels–Tate class".

**Start with [PROOF.md](PROOF.md)** (round 30's text for a referee: Theorem 1, Part A, Theorem B, Corollaries 1–4,
Part C, Theorem B′, prior art, a referee's checklist). The separate AI review **REV-B**
([reviews/review_revb.md](../../../../reviews/review_revb.md)) read round 28's version
([history/PROOF_r28.md](history/PROOF_r28.md)) and gave replacement texts §5.1–5.6. Round 30 could not read them and
used its own wording; **the integrator INT31 applied REV-B's six texts word for word**, each marked
"[REV-B 5.x, applied by INT31]" ([history/PROOF_r30_as_delivered.md](history/PROOF_r30_as_delivered.md) is round 30's
file as delivered). `python3 -I -B check_revb_applied.py <repo>/reviews/review_revb.md PROOF.md` checks that every
replacement text occurs in PROOF.md (up to line breaks): ALL APPLIED (round 30's file: none of 5.1–5.5).

| What REV-B said (verdicts; an AI review, not a person's) | |
|---|---|
| Theorem 1, Part A, Part C, Corollaries 1–3 | hold |
| Theorem B, first equality | holds with gaps: the inert-prime step (§8 (i) here, §6 (i) in round 28) was wrong as written, the claim true by a simpler argument (5.1); `z0 ≠ 0` unstated (5.2); the assignment in Cassels' formula now derived by an exact computation and read in Shukla–Stoll (5.3) |
| Theorem B, second equality (Gauss's criterion) | holds (the criterion quoted; checked numerically for `p < 1.02·10⁶`) |
| Theorem B′ | holds as a conditional statement (it assumed `s0 ∈ Sel²`; round 31's Lemma A′ removes the assumption: REV-L, holds) |
| Corollary 4 | not reviewed by REV-B (new in round 30); REV-L: holds; its "halving case" paragraph and the 357 : 20 example replaced by REV-L's texts (marked in PROOF.md) |

What a person must still check (REV-B §7): Cassels' formula as the Cassels–Tate pairing (FSS Theorem 5.2,
Shukla–Stoll's theorem; statements read, proofs not re-checked); the standard facts around the tangent lemma; the
replacement argument 5.1; Gauss's criterion; the ECPP certificate of the 155-digit prime with a second verifier [INT31b, release 0.9.1: `q` is also proved prime independently of PARI, by REF091's Brillhart–Lehmer–Selfridge proof, `reviews/checks/ref091/bls_q.py`; and by a Pocklington–Lehmer proof in pure Python, `reviews/checks/independent/qalpha_pock.py`, whose own verifier also accepts a PARI ECPP certificate, `verify_ecpp.py` (0.9.1)]; that
"tier A" for Corollary 3 means exactly `closed()` plus `edge_norm`; one example by hand (5 : 3, `N = 17`).

## Files and how they were made

`<repo>` is the repository root and `<programs>` is `../programs` (the second pairing program and `census425.txt`).

| File | What | Command (round; time there) |
|---|---|---|
| `PROOF.md` | Theorem B for a referee, REV-B's texts applied | r30 |
| `PART_A_C.md` | Part A (`s0 ∈ Sel²` on F) and Part C (`N = 17^k`), r27 item 3 | r27 |
| `history/PROOF_r28.md`, `history/PROOF_r30_as_delivered.md` | the two earlier versions (REV-B's section numbers refer to round 28's) | r28, r30 |
| `check_revb_applied.py` | REV-B's texts present in PROOF.md? | INT31 |
| `verify_tangent.py`, `verify_tangent.txt` | Lemma T part (1) and the two identities of §8 (i) on 40 random ratios of F, exact (sympy): 40 of 40 | `python3 -I -B verify_tangent.py 40 1 out.txt` (r30; 2 s). Rerun by INT31: 40 of 40, but a different sample from the same seed (the sample is not byte-reproducible across machines) |
| `verify_local.py`, `vl_prime.txt`, `vl_comp.txt`, `vl_comp200.txt` | each local term of §4–§8 at two independent local points, at every place of S: 400 prime `N`, 60 and 200 composite `N` (square factors included): all agree with the program of `<programs>` and with `Π (2/p)₄^e` | `python3 -I -B verify_local.py <programs> 400 3 3000 > vl_prime.txt` (6.5 min); `... 60 2 3000 composite`; `... 200 2 3000 composite` (12 s) (r28) |
| `prime_check.py`, `prime_check_out/pc_0.txt` … `pc_3.txt` | every prime `p ≡ 1 (mod 8)`, `17 ≤ p < 10⁵` (2,384): `s0 ∈ Sel²` by the repository's `full_selmer2`; the repository's `DFull` (two seeds), `<programs>/cassels_own.py` (two seeds), `(2/p)₄` and `(−1)^{s/4}`: all equal, 2,384 of 2,384 | `python3 -I -B prime_check.py <repo> <programs> 17 100000 4 K pc_K.txt`, `K = 0..3` (r28; 41–42 s each, in parallel) |
| `corollary.py`, `corollary.out` | Corollary 3: the 484 classes at 34 primes, the 155-digit prime `q` (PARI `isprime`; `q` is proved prime three times: PARI's ECPP certificate, checked by REV-B's `cor3_check.py`; an independent Brillhart–Lehmer–Selfridge proof in pure Python by the referee REF091, [reviews/checks/ref091/bls_q.py](../../../../reviews/checks/ref091/bls_q.py); and a Pocklington–Lehmer proof in pure Python, [reviews/checks/independent/qalpha_pock.py](../../../../reviews/checks/independent/qalpha_pock.py), an independent check), the 31 census pairs in F (20 with `s ≡ 4 (mod 8)`, 13 of them with `N` prime), and 443 family members `k ≤ 40` in the octant, every tier-A test | `python3 -I -B corollary.py <repo> <programs> 40 > corollary.out` (r28; 2 s). Rerun by INT31 from this layout: byte-identical |
| `beyond_F/` | Theorem B′ (outside F): `beyond_F.py` on groups E (300 ratios), E2 (150) and O (300); `census_E.py` on the census pairs of group E (933 : 331 pairs −1, 879 : 697 pairs +1; 521 : 297 and 833 : 319 have `s0 ∉ Sel²`); `analyze_E.py` | `python3 -I -B beyond_F.py <repo> <programs> 300 7 2000 E bF_E.txt` (10 s); `... 300 7 2000 O bF_O.txt`; `... 150 11 6000 E2 bF_E2.txt` (15 s); `python3 -I -B census_E.py <repo> <programs> > census_E.txt` (r28) |

REV-B's own programs (written before it read these): [reviews/checks/revb/](../../../../reviews/checks/revb/README.md)
(`cas.py`: its own pairing code; `family.py`: 320 family ratios, `⟨c, s0⟩ = (−1)^{s/4}` on 320 of 320; `cor3_check.py`;
`tangent_lemma.py`: the tangent lemma by exact identities; `check6i.py`: the replacement 5.1 on 10,188 local points).

**Reruns by INT31 from this layout (Python 3.13.18, the pinned packages, `SYMPY_GROUND_TYPES=gmpy`), 6 December 2026:**
`corollary.py` and `census_E.py`: identical to the committed outputs; `verify_local.py <programs> 60 2 3000 composite`:
identical to `vl_comp.txt`; `prime_check.py` part 0: identical apart from the per-line timings (596 of 596 OK).
`beyond_F.py` (groups E, E2, O): identical to the committed files apart from the per-line timings and a last line
"ELAPSED n s" that the round's shell added (the script does not print it). `verify_tangent.py 40 1` (40 of 40 OK) draws
a different sample from the same seed than the committed file (the same sample on every run here; the cause is not
identified), so that file is not byte-reproducible; its check passes.

[INT31b, release 0.9.1] Not in the repository: `explore.py`, `mine.py`, `bword.py`, `family_test.py`, `family17.py`
(named in round 27's notes, [PART_A_C.md](PART_A_C.md)). The committed outputs are the programs' outputs as delivered,
except that `beyond_F/bF_E.txt`, `beyond_F/bF_E2.txt`, `beyond_F/bF_O.txt` and `vl_comp200.txt` end with a line
"ELAPSED n s" that the round's shell added (the programs do not print it).
