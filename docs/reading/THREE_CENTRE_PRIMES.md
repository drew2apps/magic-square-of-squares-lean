Written with Claude (an AI model) for this project. A draft cover page (run 17, 30 November 2026); nothing has been
sent to anyone. No new mathematics: it points to the existing proofs.

# Reader packet (d): three primes `≡ 1 (mod 4)` in the centre root (`centre_three_split`)

## The statement, and whose it is

`MagicSquareOfSquares/NineTwoPrimesFinal.lean`, `theorem centre_three_split : ThreeSplitStatement`, tier A, run 15
(build agent L3), on `main`, not in a release. `ThreeSplitStatement` (`NineTwoPrimesReduction.lean`):

```lean
∀ (m : Fin 3 → Fin 3 → ℕ) (t : ℕ), m.Injective2 → (∀ i j, 0 < m i j ∧ IsSquare (m i j)) →
  (∀ i, ∑ j, m i j = t) → (∀ j, ∑ i, m i j = t) → m 0 0 + m 1 1 + m 2 2 = t →
  m 0 2 + m 1 1 + m 2 0 = t → ∀ e : ℕ, m 1 1 = e ^ 2 →
  ∃ p q r : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ r % 4 = 1 ∧
    p ≠ q ∧ p ≠ r ∧ q ≠ r ∧ p ∣ e ∧ q ∣ e ∧ r ∣ e
```

In words: in every 3×3 array of nine distinct positive squares whose rows, columns and two diagonals have the same sum,
the root `e` of the centre has at least three distinct prime factors `≡ 1 (mod 4)`. The hypotheses are those of
`OpenStatement` (`Statement.lean`, the formal-conjectures statement), token for token (review z40). No primitivity
is assumed. Hence no such square has centre root `p^k q^l`, for any exponents.

**The statement is not this repository's.** That no primitive square has centre root `p^k q^l` (all exponents) was
claimed earlier, with a different written proof (a genus-one curve, 2-isogeny descents), in the AI-generated,
unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares (`research/prime-support/two-block-exponent-one.md`,
20 August 2026 by its git log; not checked here), and restated by MagicNumbers (9 September 2026); MathPages kmath417
claims more than two such primes in outline; Voronsbekher's Zenodo preprint (13 August 2026) has `p^k` and `pq` for
seven squares; a Lean proof of the prime-power case (Kantharr, pushed by 26 November 2026) is earlier than this
repository's Lemma R1. This repository's part is the kernel-checked proof (`docs/NOVELTY.md`, NSQ-05; `LEDGER.md`, tier A).
It decides nothing open: it is a necessary condition on a square that may not exist.

## What the kernel did, and what is left to the reader

**The kernel checked** the whole proof: the reduction (`threeSplit_of_endgame`: the four lines through the centre,
Lemma R1 when at most one such prime divides `e`, the Gaussian parametrisation and the support of agent N9, a descent
on `e` that replaces primitivity) and the end game (`normalEndgame_holds`: Lemmas X and H, the patterns AA, BB,
mixed-π and mixed-σ, in all 24 assignments of roles). Standard axioms only; no factor table and no computation outside
the kernel. The case list of the end game was written by a script outside the repository and is not trusted: every
case is checked by the kernel.

**Left to the reader:** that `ThreeSplitStatement` says the sentence above (review z40, an AI agent, compared it with
`OpenStatement` token for token: holds), and that the trusted base is acceptable (the Lean kernel, Lean v4.33.1,
Mathlib at the pins of `lake-manifest.json`; the main library's CI job `build` and its axiom audit,
`scripts/checks/Audit.lean`). The written proofs need not be checked for the theorem, but they say how the proof goes.

## Files to read, in order

| # | File | What | Time |
|---|---|---|---|
| 1 | `MagicSquareOfSquares/Statement.lean` (`OpenStatement`, lines 33–41); `NineTwoPrimesReduction.lean` (`ThreeSplitStatement`, `NormalEndgame`) | The statement against formal-conjectures' and what the reduction leaves | 20 min |
| 2 | `MagicSquareOfSquares/FewSplitPrimes.lean` (`no_three_lines_of_le_one_split`, `centre_of_magic_square`) | Lemma R1: if `a, b, a + b ≠ 0` and `c² ± a`, `c² ± b`, `c² ± (a + b)` are squares, two distinct primes `≡ 1 (mod 4)` divide `c` | 30 min |
| 3 | `experiments/centre_primes/nine_two_primes/NINE_TWO_PRIMES.md` §1.1–§1.4 | N9's set-up: reduction, parametrisation, Step U, the support `X1, X2, S1, S2` | 1 h |
| 4 | `experiments/centre_primes/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md` (revision 3) | Theorem T2: Lemma X (exact relations), Lemma H (the relation at `π` to precision `π^{4k−2g}`), patterns BB, mixed, AA; what it rests on (§7) | 2 h |
| 5 | `NineTwoPrimesReduction.lean` (`threeSplit_of_endgame`), `NineTwoPrimes.lean`, `NineTwoPrimesLemmaH.lean`, `NineTwoPrimesEndgame.lean`, `NineTwoPrimesPatterns.lean`, `NineTwoPrimesFinal.lean` | The Lean proof (about 3,200 lines); read the statements | 2 h |
| 6 | `reviews/review_z40.md`; `reviews/review_z34.md`; `reviews/review_z22.md` §5; `reviews/review_z35.md` | The audit of the Lean statements; the review of T2; Lemma R1's origin; the prior-art audit | 1 h 30 |

## What to check first

1. Item 1: `ThreeSplitStatement` against `OpenStatement` (injectivity `m.Injective2`, positivity, squares, the eight
   sums), and that the conclusion asks for three *distinct* primes dividing `e`.
2. `NormalEndgame` (item 1): the statement the end game proves, with its hypotheses on `π`, `σ` (split Gaussian
   primes, not associate to their conjugates), `K`, `L` even, `0 < A < K`, `0 < B < L`, `M ≠ 0`.
3. The descent on `e` that replaces primitivity (`LEDGER.md`: a common factor `p²` of the deviations with `p | e` is
   divided out by induction on `e`).

## Known gaps (from `LEDGER.md` and the reviews)

- **Not yet peer-reviewed.** Review z40 audited the statements; it built no Lean itself (the conductor's build), and its
  scripts are not committed. Review z34 found no error affecting a conclusion in T2; its gaps were of statement and
  wording (for example Lemma H stated more generally than its proof covers), fixed in revision 3 (R1–R10).
- The Lean route differs from the written one in ways that change no conclusion (`LEDGER.md`, tier A): pattern BB
  without a factor table, Lemma H with cruder constants, `α ≥ 0` replaced by `σ ↦ σ̄`, primitivity replaced by the
  descent.
- The seven-square analogue (centre root `p^k q^l` for seven squares) stays open for general exponents
  (`seven_hg5` covers `k + l ≤ 5`).
