Written with Claude (an AI model) for this project (POL, release 0.9.1, 7 December 2026), from the files it names:
`LEDGER.md`, section "The forced Cassels–Tate class", and `experiments/fibre_arithmetic_and_selmer/forced_class/`. A
draft cover page; it adds no mathematics, and neither it nor the work it describes has been peer-reviewed.

# Reader packet (h): Theorem B (forced class), infinitely many edge ratios with no magic square of squares

**Tier C** in `LEDGER.md` (owner, 7 December 2026): a written proof in this repository, checked by separate AI
reviews, not yet peer-reviewed, resting on theorems quoted in tier E. Not counted in the census; it changes no count.

## The statement, with every hypothesis

Notation: `m > n ≥ 1` coprime, `a = m² − n²`, `b = m² + n²`; `E′ = E_a: y² = (x − e1)(x − e2)(x − e3)` with
`e1 = −2b m²n²`, `e2 = −2b m⁴`, `e3 = −2b n⁴`; the forced class `c = (1, 2b, 2b)` in `E′(ℚ)/2E′(ℚ)`. A magic square of
squares with edge ratio `m : n` gives a solution of the five-form system `G1.FullSquares m n t` (Lean,
`IsMSS.fullSquares`), hence a rational point of a 2-covering of class `c`.

- **The family F.** `r` odd, `s ≡ 0 (mod 4)`, `r, s > 0` coprime; `N = r² + s²`, `m = r + s`, `n = |r − s|`;
  (F1) every prime dividing `N` is `≡ 1 (mod 8)`; (F2) `N` is not a square. Put `s0 = (N, 1, N)`.
- **Theorem 1** (the local law, tier C): `c ∈ Sel²(E′)` exactly when every prime `≡ 5 (mod 8)` divides `b` to an even
  power and a 2-adic condition holds. **Part A** (tier C): on F, `s0 ∈ Sel²(E′)`.
- **Theorem B.** On F, `⟨c, s0⟩ = Π_{p^e ∥ N} (2/p)₄^e = (−1)^{s/4}` (Cassels' pairing, equal to the Cassels–Tate
  pairing).
- **Corollary 2.** If `s ≡ 4 (mod 8)`, `FullSquares m n t` has no rational solution, so no magic square of squares
  has edge ratio `m : n` (with `h + f ≠ 0`, `b ≠ d`). **Corollary 4:** nor has its opposite-parity partner
  `max(r, s) : min(r, s)`. **Corollary 3:** infinitely many such ratios pass every congruence test of the census
  (tier A), built from one Gaussian prime whose norm `q` has 155 digits.

## What to read, in order (about a day)

1. [`forced_class/README.md`](../../experiments/fibre_arithmetic_and_selmer/forced_class/README.md) (15 minutes): the research, its rounds and its folders.
2. [`forced_class/local_law/THEOREM_1.md`](../../experiments/fibre_arithmetic_and_selmer/forced_class/local_law/THEOREM_1.md) (1 hour): Theorem 1, case by case (real place, odd primes, `p = 2`).
3. [`forced_class/theorem_b/PROOF.md`](../../experiments/fibre_arithmetic_and_selmer/forced_class/theorem_b/PROOF.md) (5–6 hours): §1 statements; §3 Part A; §4–§9 Theorem B (Cassels' formula and
   the tangent lemma §5, the two identities §6, the places that can contribute §7, the local computations §8, Gauss's
   criterion §9); §10 Corollaries 1, 2, 4; §11 Corollary 3; §15 "What a referee must check" (eight items).
4. [`forced_class/theorem_b/PART_A_C.md`](../../experiments/fibre_arithmetic_and_selmer/forced_class/theorem_b/PART_A_C.md) (1 hour): Part A, and Part C (tier D, not named in the owner's decision).
5. The reviews: [REV-B](../../reviews/review_revb.md) (Theorem 1, Part A, Theorem B, Corollaries 1–3),
   [REV-L](../../reviews/review_revl.md) (Corollary 4 and the sign laws), [REV-P](../../reviews/review_revp.md) (it also
   read §10.3).

## What a machine did, and what is left to the reader

- **Lean (tier A):** step 1 of Corollary 2 (`IsMSS.fullSquares`, `FullSquares.diagonal`) and the partner step of
  Corollary 4 (`fullSquares_partner`, `not_fullSquares_one`, `MagicSquareOfSquares/CensusPartners.lean`). Nothing of
  Theorem 1, Part A or Theorem B is in Lean.
- **Programs (checks, not proofs):** the pairing on every prime `p ≡ 1 (mod 8)` below 10⁵ (2,384) with the
  repository's `DFull` and a second program; local terms at two points on 660 ratios (`theorem_b/verify_local.py`);
  443 family members of Corollary 3 (`theorem_b/corollary.py`, `corollary.out`). The primality of `q` three times
  independently: PARI's ECPP certificate, a Brillhart–Lehmer–Selfridge proof (`reviews/checks/ref091/bls_q.py`) and a
  Pocklington–Lehmer proof with its own ECPP verifier (`reviews/checks/independent/`).
- **Quoted (tier E), statements read from their LaTeX sources by REV-B, proofs not re-checked:** Cassels' formula as
  the Cassels–Tate pairing; Fisher–Schaefer–Stoll, Theorem 5.2; Shukla–Stoll; Gauss's criterion for `(2/p)₄`.
- **Left to the reader:** the written proof itself, above all `PROOF.md` §15's list: Lemma T of §5 (the
  identification through the Weil pairing) and the assignment in Cassels' formula; Lemma 1 of §6 and its signs; the
  list of contributing places in §7; §8 (i) as corrected; Gauss's criterion in §9; Corollary 4's use of the Lean
  lemmas; Corollary 3's congruence tests and the primality of `q`.

## Known gaps, from LEDGER and the reviews

REV-B: holds with gaps (the inert-prime step wrong as written but true by a simpler argument; `z0 ≠ 0` unstated; the
assignment in Cassels' formula derived exactly), all fixed by its replacement texts, applied by the integrator INT31
(round 30's file as delivered: `theorem_b/history/`). Corollary 4: REV-L found the "halving case" paragraph of §10.3
with its conditions on the wrong side and replaced it. Theorem B′ (outside F) is a separate row of `LEDGER.md`.
Nothing here decides whether a magic square of nine distinct squares exists. The paper written from this research
is in [papers/](../../papers/README.md) (edge ratios).
