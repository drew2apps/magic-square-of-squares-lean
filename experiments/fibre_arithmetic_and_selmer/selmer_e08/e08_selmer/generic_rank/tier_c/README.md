Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Generic ranks of Lemma F's elliptic classes: the lower bounds, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`): over `ℚ(m/n)` the twelve classes `E_0L`, `E_04`, `E_L4`, `E_1`, `E_2`, `E_τ1`, `E_τ2`,
`E(08LU)`, `E_a`, `E_b`, `E(LU04)`, `E(08L4)` of Lemma F have rank ≥ 1: explicit sections (both coordinates in
`PROOF.md` §2; for `E_0L`, `E_04`, `E_L4` the relative sign of `y0`, `y1` matters, the other sign gives a 2-torsion
point), non-torsion certified exactly at `r = 7/3` and `11/5` by Mazur's bound, and independently by reduction at two
good primes, with a negative control on `E_08`. `rank ≥ 0` for `E_08`, `E_LU`, `E′`, `E″` is trivial.

**Tier:** C for the lower bounds (a written proof, an exact program, the separate AI review r1 and a separate pass
confirming its fixes), **passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../../reviews/review_rev09t.md): all seven promotions hold),
and **not above Lemma F's tier**: the proof uses the class isomorphisms of Lemma F §3
(`moonshot_arithmetic/tier_c/lemma_f/`). Row "Generic ranks over ℚ(m/n) of the 16 Lemma-F elliptic classes"
of `LEDGER.md`, section "Tier promotions of 0.9.0". **Stays tier D:** every upper bound, hence `rank = 1` for these
twelve and `rank = 0` for `E_08`, `E_LU`, `E′`, `E″` (`../../NOTE_4DEC_PART3.md` §3; Gusić–Tadić arXiv:1409.7189
Thms 1.1, 1.3, whose hypotheses were not checked in writing for any class; the ranks of the specialised curves from
PARI's `ellrank`).

**The two Gusić–Tadić preprints.** arXiv:1409.7189 and arXiv:1211.3851 have the same title and are different
preprints. `NOTE_4DEC_PART3.md` and this item cite 1409.7189 (Thms 1.1, 1.3, read by review r1 against the PDF);
`LEDGER.md`'s rows on `E_mix` and its tier-E row cite 1211.3851, Theorem 2.2, which review z30 read through a
summarising reader (`reviews/review_z30.md` §4a). Neither this item's writer nor its review r1 read 1211.3851.

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w1, its folder `w1/generic_rank_lower/`):
`PROOF.md`; the program `grl.py` with the helpers `lf_model.py`, `qpoly.py` (byte-identical to the copies in
`moonshot_arithmetic/tier_c/lemma_f/`, shared on purpose: they are the same writer's model of Lemma F); its output
`grl.out`; `SHA256SUMS`. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w1/`): they cover this item and its two
siblings, `moonshot_arithmetic/tier_c/lemma_f/` and `moonshot_arithmetic/tier_c/delta_half/`, where identical copies
are.

- `SHA256SUMS`: the writer's file is its first 5 lines (that file had sha256
  `38428759f4ab21216b3de0ba14f8f474f8eff3c3625fdbc3241a94eda8ea24d3`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md`. This README is not listed. `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/selmer_e08/` is now
  `experiments/fibre_arithmetic_and_selmer/selmer_e08/`): read them with `history/MOVED_IN_0.9.0.md`. The proof is
  `PROOF.md` here (the name `LOWER_BOUNDS_PROOF.md` that `ITEM_REPORT.md` proposes was not used). The other files of
  `../` (`fam4.py`, `gt.gp`, …) are the Selmer session's, tier D.
- Review trail: `reviews/tier_promotions_0.9.0/r1/` (review r1: holds, with gaps) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed).

## Rerun

From this folder, Python 3.13 (the program imports its helpers from this folder, so not with `-I`):

    python3 -E -s -B grl.py | cmp - grl.out      # 0.6 s; ends with ALL CHECKS PASSED, exit 0
    sha256sum -c SHA256SUMS

Rerun at integration (0.9.0): equal, exit 0.

## Rests on (tier E)

Elliptic curves over a DVR are group schemes and reduction is a homomorphism (Katz–Mazur 2.1.2); Mazur's torsion
theorem; for the confirming route only, torsion injects into `E(𝔽_p)` for good `p ≥ 3` (AEC VII.3.1(b) and the formal
group, AEC IV §6 / VII §3; numbering marked "not re-read"); isomorphisms of genus-1 curves fixing the origin are group
isomorphisms (AEC III.4.8).
