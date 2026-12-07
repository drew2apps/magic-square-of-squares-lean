Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Lemma F, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`, Theorem LF): over `ℚ(m/n)` the Jacobian of the genus-49 edge-ratio curve is isogenous to a
product of 39 atoms in 20 isotypic classes (16 elliptic, 4 abelian surfaces simple over `ℚ(m/n)`) with multiplicities
4,2,2,1,1,2,2,2,2,2,2,4,1,1,1,2,2,2,2,2, exact over `ℚ(m/n)` and over `ℚ` at the 18 rows of `atoms_18` (12201:7360
among them); the lower bounds (F1) hold at every ratio with `mn(m⁴ − n⁴)W ≠ 0`. Geometric simplicity of the four
surfaces is not claimed.

**Tier:** C (a written proof, a second program in exact arithmetic, the separate AI review r1 and a separate pass
confirming its fixes), **passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold); the generic-rank
lower bounds (`selmer_e08/e08_selmer/generic_rank/tier_c/`) rest on Lemma F §3 and keep its tier. Row "Lemma F (R-085-LEMMAF)" of `LEDGER.md`, section "Tier promotions of
0.9.0". **Stays tier D:** `../../LEMMA_F_NOTE.md` §4 (exceptional parameters, the `Φ_N` and CM exclusions) and the
"Pythagorean family" clause of `../../MS.md` §12.3.

**Labels.** Lemma F's `E_a`, `E_b` are `08LU/si/t`, `08LU/si/ti`, as in `../../item16/atoms.py`. The "`E_a`" (= f0·g4·f8)
of `docs/G1_FULL_SYSTEM.md` Result 4 is Lemma F's `E′`, not Lemma F's `E_a`.

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w1, its folder `w1/lemma_f/`): `PROOF.md`; the
programs `lf_symbolic.py`, `lf_frob.py`, `lf_frob18.sh` with the helpers `lf_model.py`, `qpoly.py` (Python 3.13
standard library, exact arithmetic, written from the prose; no repository script imported, copied or adapted); their
outputs; `SHA256SUMS`. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w1/`): they cover this item and its two
siblings, `../delta_half/` and `selmer_e08/e08_selmer/generic_rank/tier_c/`, where identical copies are.

- `SHA256SUMS`: the writer's file is its first 9 lines (that file had sha256
  `1e6e34e04e9a35f043db925213383e14917ad3310fdd1e64e4add1e0e0f3f857`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md`. This README is not listed: later notes go here, never into the listed files.
  `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/research-pairing/moonshot_ms/` is now
  `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/`): read them with `history/MOVED_IN_0.9.0.md`. The names
  `ITEM_REPORT.md` proposes (`tier_c/LEMMA_F_PROOF.md`) were not used, so that the folder stays as delivered: the proof
  is `PROOF.md` here.
- Review trail: `reviews/tier_promotions_0.9.0/r1/` (review r1: holds, with gaps; its programs and outputs) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed, no new unsupported claim).

## Rerun

From this folder, Python 3.13. The programs import their helpers from this folder, so run them without `-I`:

    python3 -E -s -B lf_symbolic.py | cmp - lf_symbolic.out                                   # about 10 s
    python3 -E -s -B lf_frob.py | sed 's/  ([0-9.]* s)$//' | diff - <(sed 's/  ([0-9.]* s)$//' lf_frob.out)   # about 10 s; the last line has the time
    sh lf_frob18.sh | sed 's/  ([0-9.]* s)$//' | diff - <(sed 's/  ([0-9.]* s)$//' lf_frob18.out)             # about 190 s, 18 ratios
    sha256sum -c SHA256SUMS

Every program ends with `ALL CHECKS PASSED` and exits 0. The first two were rerun at integration (0.9.0): equal, exit 0.

## Rests on (tier E)

The Néron mapping property (BLR §1.2, Prop. 8); Jacobians of smooth proper curves over a DVR are abelian schemes (BLR
§9.4, Prop. 4); Kani–Rosen, Math. Ann. 284 (1989); Weil's L-polynomials; Poincaré reducibility; Vélu's 2-isogeny
formula; the invariants I, J of a binary quartic. The injectivity of specialisation is written out in `PROOF.md`
(E1′). Several of these theorem numbers are marked "recalled, not re-read" in `PROOF.md`.
