Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Theorem 9.6: no symmetric 2-differentials on `Ṽ` and on `Z`, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`; `../../G2.md` Theorem 9.6): `H⁰(Ṽ, S²Ω) = 0`, and `H⁰(Z, S²Ω_Z) = 0` for the double cover `Z`
branched at the 256 nodes. Proof: the character decomposition of symmetric differentials on the smooth locus `V^sm` with
explicit local conditions along the nine cell lines (replacing the input `G2.md` took from M3-12's `lem:ram`), `Z`
(G1-Z re-derived) and its group (extraspecial `2^{1+8}`); counts `h_T(2) = 0` for all 256 characters and `h_T(4) = 0`
for 245 characters, exact over `ℚ` (w3: `m = 2` over `ℚ`, `m = 4` modulo two primes as upper bounds; review r3: all
exact over `ℚ` by a second construction in another chart, equal character by character). The statement for `Ṽ` uses
only the `m = 2` count; the one for `Z` cites review r3's exact `m = 4` count (`r3_*`), the mod-p route being kept as an
independent second proof.

**Tier:** C (a written proof, exact counts by two constructions, the separate AI review r3 and a separate pass
confirming the fixes), **passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold). Uses standard facts only (no Remark G; M3-12 and G1-Z not used as inputs). Row
"`H⁰(Ṽ, S²Ω) = 0`, and `H⁰(Z, S²Ω_Z) = 0`" of `LEDGER.md`, section "Tier promotions of 0.9.0". **Stays tier D:**
twists by characters of `π₁(Z)`. The arrangement lemma (Lemma 1.1 of `../low_degree/PROOF.md`) is copied into
`PROOF.md` as Appendix A, so this folder stands alone.

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w3, its folder `w3/thm96/`): `PROOF.md`; the
writer's programs `orbi_affine.py` (the counts; not derived from `q5/orbi_count.py`) and `commutator.py` (the group),
their outputs (`controls.txt`, `count_m2_exact.txt`, `count_m2_modp.txt`, `count_m3_modp.txt`, `count_m4_modp.txt`,
`count_m4_modp_p2.txt`, `commutator_out.txt`); review r3's programs copied by the writer with credit (`r3_indep_hT.py`,
byte-identical to `reviews/tier_promotions_0.9.0/r3/scripts/indep_hT.py`; `r3_run_all.py`, `r3_sanity.py`,
`r3_compare.py`, with only their import and file paths changed) and their reruns (`r3_m2_exact.txt`, `r3_m3_exact.txt`,
`r3_m4_exact.txt`, `r3_sanity.txt`, `r3_compare.txt`); `SHA256SUMS`. Outputs made with `(time …) > file 2>&1` end with
`time`'s three lines. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w3/`): they cover this item and
`../low_degree/`, where identical copies are.

- `SHA256SUMS`: the writer's file is its first 19 lines (that file had sha256
  `32c6aa5b65b566a07acc5527e1ecfd05bfaadd4683f526e843dc966bb2aca8df`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md` (the same hashes as the writer's `w3/SHA256SUMS`). This README is not listed.
  `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/genus2/` is now `experiments/curves_on_the_surface/genus2/`):
  read them with `history/MOVED_IN_0.9.0.md`.
- `r3_*.py` need python-flint (exact integer ranks; 0.9.0 was used); every other program uses the standard library only.
- Review trail: `reviews/tier_promotions_0.9.0/r3/` (review r3: both items hold; gaps G1–G8) and
  `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed).
- CI: the job `research17` of `.github/workflows/research.yml` reruns review r3's exact `m = 4` count
  (`r3_run_all.py 4`, about 4 minutes there) and compares it with `r3_m4_exact.txt`.

## Rerun

From this folder, Python 3.13 (each program puts its own folder on `sys.path`, so `-I` works):

    python3 -I -B orbi_affine.py controls | diff - <(head -n -4 controls.txt)                # 0.3 s, CONTROLS PASS
    python3 -I -B orbi_affine.py 2 --exact | diff - <(head -n -4 count_m2_exact.txt)         # 4-7 s
    python3 -I -B orbi_affine.py 2 | diff - <(head -n -4 count_m2_modp.txt)                  # 0.7 s
    python3 -I -B orbi_affine.py 4 | diff - <(head -n -4 count_m4_modp.txt)                  # about 1.5 min (mod p, upper bounds)
    python3 -I -B commutator.py | diff - <(head -n -4 commutator_out.txt)                    # 0.1 s, ALL CHECKS PASS
    # with python-flint 0.9.0:
    python3 -I -B r3_run_all.py 2 | sort | diff - <(head -n -4 r3_m2_exact.txt | sort)       # about 7 s
    python3 -I -B r3_run_all.py 4 | diff - <(head -n -4 r3_m4_exact.txt)                     # 3-5 min, 245 zeros
    python3 -I -B r3_sanity.py | sed -E 's/ \([0-9.]+s\)$//' | diff - <(head -n -4 r3_sanity.txt | sed -E 's/ \([0-9.]+s\)$//')   # about 7 s
    python3 -I -B r3_compare.py | cmp - r3_compare.txt                                       # all four comparisons True
    sha256sum -c SHA256SUMS

Rerun at integration (0.9.0): every line above except `orbi_affine.py 4`, equal, exit 0 (times in PROMO's report).

## Rests on (tier E / standard)

Kummer theory; algebraic Hartogs; étale descent for a free `ℤ/2`-action; completion of finite modules and semi-local
rings and normality of the completion of an excellent normal local ring (Matsumura, Thms. 8.7, 8.15; EGA IV₂ 7.8.3 (v),
number marked "recalled"); character theory of finite groups; the projective dimension theorem; FLINT's exact integer
rank (review r3's `m = 4` count). For the second proof of the `m = 4` vanishing only: `rank_𝔽p ≤ rank_ℚ` for integer
matrices.
