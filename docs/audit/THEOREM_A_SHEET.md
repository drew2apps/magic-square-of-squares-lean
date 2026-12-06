# Checking sheet: Theorem A, for (627,364) and (991,263)

(Updated by the integrator I13b in run 13, after the pre-publication review: W1's findings on references are applied;
`LEDGER.md` rows named instead of line numbers; remarks on what run 13 fixed updated. Written by AI models, not read by a
person.)

Written by an AI model (W1), not read by a person; 28 November 2026 (UTC). It changes nothing: both ratios were open
when it was written (`LEDGER.md` tier B, row "9 open"); since run 17 they are counted closed on their Lean proofs, not on
Theorem A (`LEDGER.md` tier B, row "4 closed in tier A since run 17"; `docs/DECISIONS.md` §2). Conventions, tiers and timing
as in `SECOND_DESCENT_SHEET.md`; commands run in `scripts/census/second_descent/`.

**Theorem A** (`LAST_PAIR.md` §1; tier C): for `m = 627`, `n = 364`, `d = 521266`, the rational `t` with `d·Q₁(−it)`
and `d·Q₂(−it)` both squares in `ℚ(i)` are `t = ±1`. With the class `d` and the partner map it would exclude both
ratios (the Corollary of §1; "a proposed proof", its status line).

**One exact run covers every number of Lemmas 1–7** (§18; no Sage, PARI or Magma; PARI only finds hints, each checked;
one hostile AI review, no error found): `python3 exact_last_pair.py | diff - exact_last_pair.txt` (10 s);
`python3 exact_last_pair.py --negative | diff - exact_last_pair_negative.txt` (225 s; 20 forged inputs refused). The
older route of §8 (Sage and PARI) is a second program for most steps.

## In order of risk (1–5 and 7 are `LAST_PAIR.md` §7's items, in its order; 6 and 8 are not in its list)

1. **[CVV], the height bound** (Lemmas 4–5). Theorem 1.2 for `N = 2`: if `E` has no CM and `C ⊂ E²` is an irreducible
   curve of genus ≥ 2, a point of `C` of rank ≤ 1 has `ĥ ≤ C₁·h₂(C)·deg C + C₂(E)·(deg C)² + C₃(E)`, `C₁ = 72.251`;
   Proposition 3.2 (`h₂` against `ĥ`, constants `c₁`, `c₂`); Theorem 2.2 (Zhang's inequality); their `ĥ` is three
   times Silverman's, PARI's two thirds of theirs. Quoted; read from arXiv v5 by an automated reader, twice, not by a
   person (§5). With them: `c₁ ≤ 197.62`, `c₂ ≤ 177.86`, `h₂(C) ≤ 7.01·10⁵`, `ĥ(A, B) ≤ 5.39·10⁹`, so
   `a, b ≤ 13,406` (§18; §§3–4 give the weaker 14,175). Trust: the reading of the three statements.
2. **Lemma 6, the Mordell–Weil sieve.** If `a, b ≤ 596,309` then `(a, b) = (1, 1)`: modulo 10009, 20089, 30013, 40009
   the allowed pairs are 1,632, 204, 909, 35,858, and the lifting leaves `(1, 1)`. The reduction argument (the lists
   hold every possible reduction: both signs, both embeddings, `t̄ = ∞`, the points with `s = r`; `E₂` as the twist):
   by hand (§3, Lemma 6). Sets and lifting: exact script (`exact_last_pair.py`), and a PARI program (`mw_sieve.py`,
   under a minute per §8; `mw_sieve_big.py`, six primes, to 59,631,000, 2 minutes). Planted pairs come back in each.
   On real points: `planted_control.py` (84 of 84 true reductions in the sets; a planted solution leaves `(2, 1)` and
   `(0, 1)` below 30).
3. **Lemma 2, the curve of solutions.** Two components, each a `(ℤ/2)³` cover of the line of `t` branched at 8 points,
   of genus 9 (the first version said 25); `uα + vβ` is constant only for `u = v = 0` (four differentials, four
   characters); so `C` is transverse, of genus ≥ 2 (`E₁` has no CM: `j` is not an integer). Parts 1–2: exact script
   (gcds, roots, the square constant; §18 S7); part 3 and transversality: by hand (§3). **Lemma 3**, `deg C ≤ 96`: by
   hand (§3). The §18 review noted that no script checks `deg C ≤ 96` or `genus(C) ≥ 2` (`LAST_PAIR.md`'s last paragraph
   said "section 4"; it is §3, corrected there in run 13, W1's finding).
4. **Lemma 4, the height of `C`.** `(P)` at the points above roots of unity, then `(Z)`: `μ ≤ 3651.3`,
   `h₂(C) ≤ 2·deg C·μ`. The chain of inequalities: by hand (§3); every number: exact script (logarithms enclosed).
5. **Lemma 1, `E₁(ℚ) = ℤG ⊕ {O, T}`.** Rank ≤ 1: exact 2-isogeny descent (`|Sel(φ)| = 2`, `|Sel(φ̂)| = 64`) and a
   second descent removing 15 cosets (`scripts/census/g1_full/rank_indep.py`); quoted: Silverman–Tate III.4–6. Generator:
   saturation at every prime ℓ ≤ 199, and every point of infinite order has `ĥ ≥ ĥ(G)/210²`, from `h − ĥ ≤ 4.444` on
   `E⁰` (quoted: Cremona–Prickett–Siksek Theorems 2 and 15, Silverman 1990 Theorem 1; Kodaira–Néron for `24P ∈ E⁰`)
   and a search with `|a|, e² ≤ 110`. `ĥ(G) ∈ [20.002899, 20.009091]`. Programs: PARI and Magma (bounds 1 and 1;
   Magma's `Saturation`); Sage's 0.045162 is no longer used.
6. **Lemma 7 and the end of §3.** `a = 1` (or `b = 1`) gives `t = ±1`; `t = 0, ∞` are not points: exact script (§18
   S10–S11), and `fibre.py` (Sage).
7. **For the Corollary only: the class `d = 521266`.** Lean (`class_of_mem_structTable`, `CoverDescentTable.lean`;
   tier A, from the laws on the class and the primes 5, 29, 37), up to the identification of its eight products with
   `Q₁`, `Q₂`, by hand (§11, the identity for `A·B`). Also Theorem D (§11; S2 by hand) with `cover_descent.py`,
   `cover_bruteforce.py`, and the four-class descent (§12; in `scripts/census/cover_descent/`, `python3 tuple_descent.py
   magic 627,364 | diff - tuple_627_364.txt`, 1 s). Reviewed (z21: holds): `experiments/census/local_step_exhaustion/` leaves the two
   degenerate tuples here too; not needed, as the class is in Lean.
8. **The partner and the degenerate points.** (991,263) is the partner: a solution `t ≠ 1` of it gives the solution
   `(t + 1)/(t − 1)` of (627,364) (Lean, `partner_forms_half`), so `t ∈ {0, ∞}`. `t = ±1` is no solution of
   (991,263): `2S·N(γ4) = 4S = 8·725²` is not a square (one line, W1; in `LAST_PAIR.md` §1 since run 13). The degenerate points
   give squares with repeated entries (by hand; `classify_t`).

## Quoted (`LEDGER.md` tier E; `REFERENCES.md`)

- [CVV] S. Checcoli, F. Veneziano, E. Viada, *The explicit Mordell conjecture for families of curves*, Forum Math.
  Sigma 7 (2019) e31, doi:10.1017/fms.2019.20, arXiv:1602.04097: Theorem 1.2, Proposition 3.2, Theorem 2.2
  (`exact_last_pair.py` also cites Theorem 4.2, Table 1); `LEDGER.md` tier E, row "Explicit Mordell bound";
  `REFERENCES.md` had the authors wrong (Creutz, Viray, Voloch), corrected in run 13 (W1's finding).
- J. E. Cremona, M. Prickett, S. Siksek, J. Number Theory 116 (2006) 42–68, Theorems 2 and 15; J. H. Silverman, Math.
  Comp. 55 (1990) 723–743, Theorem 1: `LEDGER.md` tier E, rows "Bounds between naive and canonical height" and
  "Cremona–Prickett–Siksek 2006" (Silverman 1990 in `REFERENCES.md`; CPS added there in run 13). Kodaira–Néron (the
  latter row), Silverman–Tate III.4–6 (§18): named, no reference. The sieve: Bruin–Stoll, arXiv:0906.1934.
