Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research rounds r29, r30 and r31. Not checked by a person.

# `positive_proportion/`: Theorems P0, P, P′, P″

Theorems P, P′, P″: tier C since the owner's decision of 7 December 2026 (written proofs checked by separate AI reviews, resting on a quoted analytic lemma, tier E); the computations tier D. The separate AI review **REV-P**
([reviews/review_revp.md](../../../../reviews/review_revp.md); its programs in
[reviews/checks/revp/](../../../../reviews/checks/revp/README.md)) read THEOREM_P.md line by line, recomputed the
constants and counted tier-A classes to `N ≤ 10¹¹` with its own program: P, P′, P″ hold, with small gaps (the analytic
input now cited as Loughran–Matthiesen, JEMS 26 (2024), Lemma 2.8; a stray factor 2 in Lemma 5's proof; `δ_odd > 0`
unstated; the leftover share 0.0463 corrected to 0.0250), all fixed by its replacement texts §6.2 and §7.2, applied
word for word in THEOREM_P.md by INT31, each marked. The owner sets the tier.

**Statements ([THEOREM_P.md](THEOREM_P.md), round 31; outline first in [POSITIVE_PROPORTION.md](POSITIVE_PROPORTION.md), round 30).**
Partner classes `{m : n both odd, R : S opposite parity}` are counted by `N = (m² + n²)/2 = R² + S² ≤ X`; a class is
tier A when both members pass the census's tier-A tests (`gen_census1000.py`'s `closed()` and `IsMSS.edge_norm`).
- **P0:** almost every edge ratio fails the local condition for the forced class (survivors `≪ H²/√log H`). This is
  the repository's density bound (R-085-DENS, MS §8.2; a special case of Loughran–Smeets) restated through Theorem 1:
  not a new statement (REV-P §3), and it has no row of its own.
- **P:** the share of tier-A partner classes closed by Theorem B tends to `κ_B = ½ Π_{p≡5(8)} (p² − 1)/(p² + 1) = 0.45331`.
- **P′:** with Theorem B′ (unconditional by Lemma A′), `κ = 0.47647`.
- **P″:** with Theorem OP, `κ = 0.52097` (round 31: modulo O4; round 32: O4 proved, [../sign_laws/O4.md](../sign_laws/O4.md)).
- Ordering by height `max(m, n)` instead of `N`: outlined only (THEOREM_P.md §6).
The analytic input is quoted: Loughran–Matthiesen's Lemma 2.8 (a Selberg–Delange theorem for frobenian multiplicative
functions), whose statement and hypotheses REV-P read and checked; ordering by height is outlined only (REV-P §7.3 lists
the standard steps not written out).

Not claimed: tier-A classes are themselves a density-zero set of all ratios (P0), and nothing here excludes all of
them. Round 29's figure "Theorem B closes about 15% of all tier-A survivors" counted ratios, not classes, and was
withdrawn by round 30 (§0 of its NOTE, quoted in [../limits/RECOUNT.md](../limits/RECOUNT.md)).

## Checks

| File | What | Command (round; time there) |
|---|---|---|
| `check_rho2.py`, `rho2.txt` | the only 2-adic coupling: a class fails the tier-A tests at 2 (cond8, cond32) on either member exactly when `s ≡ 2 (mod 4)`, so `ρ₂ = 1` | `python3 -I -B check_rho2.py <repo> > rho2.txt` (r30; under 1 s) |
| `density/density.py` | for every coprime ratio up to `H`: tier-A survivor? in F? closed by Theorem B, or by B or B′? (one line per survivor, then the `H` lines) | `python3 -I -B density.py <repo> H NPROC out.txt` (r29) |
| `density/d1000.txt`, `d4000.txt`, `d8000.txt` | its output (odd members only; an earlier version of the script) for `H` = 1000, 4000, 8000 | r29 |

**The `H = 32000` runs (summary; the raw files are 1.4 MB and 4.1 MB and are not in the repository).**
`python3 -I -B density.py <repo> 32000 4 d32000b.txt` (86 s; both parities); `d32000.txt` is the same run of the
earlier, odd-only version. sha256: `d32000.txt` `3fbb83701f8dac92b8db3faae1697c4b77ac18ff27120744ea576b3eeae85eb5`
(54,688 lines), `d32000b.txt` `4fb15a40b03638163520355b5dbff61905af65ffb449336157c5e8500f75967c` (160,942 lines).
Their summary lines (identical in both files for the odd members):

```
H 4000 opposite-parity survivors 2220 non-square 1505
H 4000 tierA_survivors 1243 in_F 690 closed_by_B 376 share 0.3025 | s0-Selmer (F or E, criterion) 705 closed_by_B_or_Bprime 383 share 0.3081
H 8000 opposite-parity survivors 7646 non-square 6220
H 8000 tierA_survivors 4058 in_F 2802 closed_by_B 1441 share 0.3551 | s0-Selmer (F or E, criterion) 2910 closed_by_B_or_Bprime 1500 share 0.3696
H 16000 opposite-parity survivors 28354 non-square 25498
H 16000 tierA_survivors 14563 in_F 11458 closed_by_B 5735 share 0.3938 | s0-Selmer (F or E, criterion) 11979 closed_by_B_or_Bprime 6013 share 0.4129
H 32000 opposite-parity survivors 106250 non-square 100534
H 32000 tierA_survivors 54684 in_F 46003 closed_by_B 22970 share 0.4200 | s0-Selmer (F or E, criterion) 48194 closed_by_B_or_Bprime 24096 share 0.4406
```

Here "tierA_survivors" counts both-odd ratios only. Round 29 reads the `H = 32000` line as a share
22,970 / 50,643 = 0.4536 of the both-odd non-square survivors (heuristic 0.4533), with the sign split 22,970 / 46,003 =
0.4993 inside F; a check on `d32000b.txt` found that tier-A survival is partner-invariant (each of the 50,643
opposite-parity non-square survivors whose odd partner has `m + n ≤ 32000` has a surviving partner), so the 45.4% of
those survivors whose partner Theorem B closes is the same count, 22,970 / 50,643, read from the other member: not a
second observation (computed; not a proof).
