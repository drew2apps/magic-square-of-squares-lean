Written with Claude (an AI model) for this project (agent PACKQ, integration INT095, 24 December 2026 UTC), from the
research of 23–24 December 2026 (agents LAWQ and PROOF_G) and its separate AI reviews; the research was led by Drew
Carlson, who set the direction.

# surface_w/twists_sign: the sign law for the twisted surfaces `W_k`

## What this folder states (tier D)

For `k > 1` squarefree with every prime `≡ 1 (mod 8)` and `π ∈ ℤ[i]` of norm `k` ([SIGN_LAW.md](SIGN_LAW.md)):
1. **Theorem R (Law R_k).** Every rational point of `W_k` has `∏_{p|k}(2e/p)₄ = ∏_{p|k}(2f/p)₄ = ∏_{p|k}(2/p)₄`
   (`e = [Z1Z2]`, `f = [Z3Z4]`, each at its squarefree representative); on one fibre, every class `f` that is locally
   admissible at 2, at the primes of `s1² + s2²` and at the primes of `f` has `(f/p) = 1` and `∏(f/p)₄ = +1`.
2. **The sign −1 theorem.** If `∏_{p|k}(2/p)₄ = −1`, then `W_k(ℚ) = ∅`, even for the one-diagonal variety (only `N(Z3)`,
   `N(Z4)` squares); hence every 3×3 magic square of squares has `c = 1` or `∏_{p|c}(2/p)₄ = +1`, `c` the odd squarefree
   part of `m² + n²` of an edge ratio.
One written proof of Theorem R, shared, and two written proofs of the rest: **A** (Theorem R, the swap, the trace to `E_core(d·t1t2·k)`, Theorem C4_d, resting on Cassels'
local constancy) and **B** (the class `Γ′_d` on the class covers `X^(d)`, Hilbert reciprocity and one exhaustive 2-adic
computation; no Cassels input; it shares Theorem R with A, as the class `β_d`). The law gives nothing more at sign +1
(it excludes only the covers with `(d/k)₄ = −1`) and nothing on W itself (`k = 1`).

**Tier D** (one AI-written proof of Theorem R and two of the rest, resting on quoted theorems: quartic, Jacobi and Hilbert reciprocity, Gauss's criterion,
one property of Cassels 1998; separate AI reviews, not peer review; read by no person). **Label: extends** the LEDGER
rows "The corner law, the twisted surfaces `W_k` and Lemma P (surface W)" and "Theorem C4 (surface W)"; it bears on the
tier-C rows "Theorem B (forced class)" and "Theorem B′ (forced class)" (SIGN_LAW.md §8.2). Not counted; no census count
changes. **Prior art:** C. D. Long, github long-mathematics/magic-square-of-squares, commit 1699c2ee,
`notes/diagonal-sign.md` (headed 12 December 2026, committed 13 December 2026 UTC; AI-assisted, unrefereed) states the one-diagonal sign −1 theorem under weaker hypotheses (he assumes only `x` odd, `y` even, coprime, and derives from his local classification that primes `≡ 5 (mod 8)` occur in `x² + y²` to even exponent and `4 | y`), a further clause at the primes `≡ 5 (mod 8)`, and a third, elementary proof (SIGN_LAW.md §8.1). No
novelty is claimed.

## What would falsify it, and the controls

A 3×3 magic square of squares, or a magic square whose centre, middle row, middle column and one diagonal are squares,
whose corner class `c > 1` has `∏_{p|c}(2/p)₄ = −1`; a locally admissible `f` with `∏(f/p)₄ = −1` on any fibre; a `d` with
`(d/p) = 1`, `(k/q) = 1` (`q | d`), `∏(2d/p)₄ = −1` and `(1, k, k) ∈ δ(E_{d s1s2 k}(ℚ))`; a failure of an identity of
the trace or of proof B; a cell of `ℙ¹(ℚ₂)²` where `Γ1` takes two values. `check_sign.py` (SIGN_LAW.md §6) tests these
identities exactly and the local statements on samples; **controls:** (the chain's verdict on the sampled classes, 106 of 106 at sign −1 and 0 of 98 at sign +1, follows algebraically from Theorem R's `(f/k)₄ = +1` on the same classes and is not an independent control); dropping `(2, y3)` from `Γ1` must give two
values (it does: 672 and 960 cells); four planted faults (`--plant id21`, `reduction`, `l2`, `admissible`) must each end
`REFUSED` with exit 1 (they do). Cassels' pairing is not evaluated here; the reviewers' evaluators are in
`reviews/checks/rev2_wk/`, `rev_trace/`, `rev_lawq/`.

## Commands (from the repository root)

```
python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py            # 6.5 s, 18 MB, 2 cores; ends ALL CHECKS PASS
python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py --write    # rewrites check_sign.txt
for p in id21 reduction l2 admissible; do
  python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py --plant $p; test $? -eq 1   # each ends REFUSED
done
```

Python 3 standard library only (no sympy, PARI or flint), exact arithmetic, deterministic; the output of the plain
command equals `check_sign.txt` byte for byte (the run time is printed to standard error only).

## Committed outputs

`check_sign.txt` (the summary). No data files, so no `SHA256SUMS`.

## Reviews (separate AI reviews, not peer review)

[review_rev_lawq.md](../../../../reviews/review_rev_lawq.md) (proof A: holds, tier D; 2 MUST, 7 SHOULD),
[review_rev2_wk.md](../../../../reviews/review_rev2_wk.md) (proof A, second and independent: holds; 1 MUST, 5 SHOULD),
[review_rev_trace.md](../../../../reviews/review_rev_trace.md) (the trace step, C4+, C4_d and Law Q_k: hold; 3 MUST,
6 SHOULD), [review_rev_pg.md](../../../../reviews/review_rev_pg.md) (proof B: no FATAL or SERIOUS error; `β_d` holds with gaps), [review_revq.md](../../../../reviews/review_revq.md) (REVQ, this folder as packaged: holds with gaps, no FATAL; 4 MUST, 12 SHOULD, 14 NIT, applied in SIGN_LAW.md, marked [REVQ]; programs in `reviews/checks/revq/`). Their main programs are in `reviews/checks/rev_lawq/`, `rev2_wk/`, `rev_trace/`, `rev_pg/`. Where each finding
went: SIGN_LAW.md §9. The research report `lawq` is not copied; `proof_g` and `proof_g2` are records in `history/wall_2026-12-24/`; their statements
and proofs are restated in SIGN_LAW.md.
