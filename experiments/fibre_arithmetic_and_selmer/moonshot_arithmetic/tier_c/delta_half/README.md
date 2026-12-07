Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Δ = 1/2 for the edge-ratio fibration, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`, Theorem Δ): for every smooth proper model `f: X → ℙ¹_x` of the edge-ratio map on the surface
of magic squares of squares, `δ_D(f) = 1` for every closed point `D ≠ (x² + 1)` and `δ = 1/2` at `x² + 1` (on the
minimal regular model the multiplicity-one components there are 32 exceptional curves over `(i, ±i)`, defined over
`ℚ(ζ₈)`, permuted without fixed points by `Gal(ℚ(ζ₈)/ℚ(i))`), so `Δ(f) = 1/2`. The input "generic fibre birational
to `C_η`" (I1) is proved from the parametrisation and checked exactly.

**Tier:** C (a written proof, exact programs, the separate AI review r1 and a separate pass confirming its fixes),
**passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold). Row "Δ = 1/2 for the edge-ratio fibration" of `LEDGER.md`, section "Tier promotions of 0.9.0". **Not
promoted:** the counting bound `O(X²/(log X)^{1/2})` stays a special case of Loughran–Smeets 2016, Thm 1.2 (tier E).

**Corrects `../../MS.md` §8.3** (the corrections are in MS §8.3 since 0.9.0; neither changes `Δ`): over the roots of
`Q1`, `Q2` the fibre is reducible on every regular proper model (two components, each over `κ(D)`; reduced on the minimal
model; `δ = 1` still); the fibre over `x² + 1` also contains 16 exceptional curves of multiplicity 2 over the triple
points `t ∈ {±1, 0, ∞}` (already recorded in REV25-C's Decision A and RC-37; missing only from §8.3's text).

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w1, its folder `w1/delta_half/`): `PROOF.md`;
the programs `dh_param.py`, `dh_check.py` (Python 3.13 standard library, exact arithmetic); their outputs; `SHA256SUMS`.
Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w1/`): they cover this item and its two siblings, `../lemma_f/`
and `selmer_e08/e08_selmer/generic_rank/tier_c/`, where identical copies are.

- `SHA256SUMS`: the writer's file is its first 5 lines (that file had sha256
  `d02a7ba84d0877530abe38cffa1631689d6a3520265912a7d26240f177fd1eac`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md`. This README is not listed. `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/research-pairing/moonshot_ms/` is now
  `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/`): read them with `history/MOVED_IN_0.9.0.md`. The proof
  is `PROOF.md` here (the name `DELTA_HALF_PROOF.md` that `ITEM_REPORT.md` proposes was not used).
- Review trail: `reviews/tier_promotions_0.9.0/r1/` (review r1: holds, with gaps) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed). A note of CONFIRM.md: the D3(d) check of
  `dh_check.py` tests only `2t₀ ≠ 0`, and D4 sets `no_sqrt2 = True` by hand (the proof is in the comment and the prose).

## Rerun

From this folder, Python 3.13:

    python3 -E -s -B dh_param.py | cmp - dh_param.out      # 0.2 s
    python3 -E -s -B dh_check.py | cmp - dh_check.out      # 0.2 s
    sha256sum -c SHA256SUMS

Both end with `ALL CHECKS PASSED` and exit 0; both were rerun at integration (0.9.0): equal, exit 0.

## Rests on (tier E)

Loughran–Smeets, arXiv:1511.08027: definition (1.4) of `δ_D`, Thm 1.2, the definition of "almost smooth", Lemma 3.11
(birational invariance of `δ_D` over a DVR), read from the arXiv PDF through a text extraction; BLR §3.1, Prop. 2;
existence of a resolution (Lipman) and the resolution of an A₁ point by one blow-up; for the model-independence of the
corrections only, uniqueness of the minimal regular model (Lichtenbaum–Shafarevich; Liu 9.3.21) and factorisation of
birational morphisms into blow-ups (Liu 9.2.2), numbers marked "recalled, not re-read".
