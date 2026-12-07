Written with Claude (an AI model) for this project (PROMO, the integrator of the 0.9.0 tier promotions).

# Genus 2–4 over plane curves of low degree, written proof (tier C since 0.9.0)

**Statement** (`PROOF.md`): an irreducible, non-exceptional curve on `Ṽ` of geometric genus 2, 3 or 4 does not lie
over a plane curve of degree ≤ 3; one of genus 2 or 4 does not lie over a rational plane curve of degree 4 or 5. Proof:
the Kummer genus formula for any genus of the plane curve, Lemmas P and C (C (c) for degree 4 only), a case analysis by
degree, and two exact programs (the 18 conics tangent to five cell lines; three discriminant identities for rational
cubics). Two independent enumerations (w3's `enum_configs.py`, review r3's) reproduce `../../G2.md`'s counts
139/14/261/26 and 10/3/176/20 (a cross-check, not used by the proof).

**Tier:** C (a written proof, exact programs, the separate AI review r3, which recomputed both programs with SymPy, and
a separate pass confirming the fixes), **passed by 0.9.0's hostile review REV09-T, a separate AI review** ([`review_rev09t.md`](../../../../../reviews/review_rev09t.md): all seven promotions hold). Uses standard facts only (no Remark G, no M3-12). Row "Genus 2–4
not over plane curves of degree ≤ 3; genus 2 and 4 not over rational plane curves of degree 4 or 5" of `LEDGER.md`,
section "Tier promotions of 0.9.0". **Stays tier D:** genus 3 over rational quartics and quintics; non-rational
quartics and quintics; `G2.md`'s Lemma C (c) for `d ≥ 6`; `G2.md` §4.1's Gröbner/Magma verdicts (`verify.py`,
`verify3.py`, Magma), which the proof does not use.

**Remarks on `../../G2.md`** (from `ITEM_REPORT.md`; none changes a result): cell-line names differ between notes
(`G1B_NOTE` §1 calls `(±1, ±1)` "corner", `H1` Prop. 2.2 and `G2.md` §3 call them "edge" and `(±1, 0)`, `(0, ±1)`
"corner"); `G2.md` §4.1's table row `d = 2`, "all (5, 3, 3) except one (6, 2, 3)", describes the 139 configurations
without N5–N7, not the 10 (the counts are right). Both are noted in `G2.md` since 0.9.0.

## What is here

Copied unedited from the tier-promotion bundle of 5 December 2026 (writer w3, its folder `w3/low_degree/`): `PROOF.md`;
the programs `conics_d2.py`, `cubic_d3.py`, `enum_configs.py` (Python 3.13 standard library, exact arithmetic; not
derived from `q1/configs.py`); their outputs `*_out.txt` (made with `(time …) > file 2>&1`, so each ends with `time`'s
three lines); `SHA256SUMS`. Also the writer's `ITEM_REPORT.md` and `FIXES.md` (of `w3/`, where a `SHA256SUMS` already
covered them): they cover this item and Theorem 9.6 (`../thm96/`, where identical copies are).

- `SHA256SUMS`: the writer's file is its first 7 lines (that file had sha256
  `b6c4915064285d3f9c70a599d111fb8a160e87e8bbb33399b7a42f69de3de286`); the integrator appended 2 lines, for
  `ITEM_REPORT.md` and `FIXES.md` (the same hashes as the writer's `w3/SHA256SUMS`). This README is not listed.
  `sha256sum -c SHA256SUMS` passes.
- The files name the paths of release 0.8.5 (`experiments/genus2/` is now `experiments/curves_on_the_surface/genus2/`):
  read them with `history/MOVED_IN_0.9.0.md`.
- Review trail: `reviews/tier_promotions_0.9.0/r3/` (review r3: both items hold; gaps G1–G8 of wording, citation and
  packaging) and `reviews/tier_promotions_0.9.0/CONFIRM.md` (every gap addressed).

## Rerun

From this folder, Python 3.13 (no imports between the files, so `-I` works):

    python3 -I -B conics_d2.py | diff - <(head -n -4 conics_d2_out.txt)            # 0.05 s, CHECK PASS
    python3 -I -B cubic_d3.py | diff - <(head -n -4 cubic_d3_out.txt)              # 0.1 s, CHECK PASS
    python3 -I -B enum_configs.py 2 3 4 5 | diff - <(head -n -4 enum_configs_out.txt)   # 5 s
    sha256sum -c SHA256SUMS

(`head -n -4` drops the blank line and `time`'s three lines.) All three rerun at integration (0.9.0): equal, exit 0.

## Rests on (tier E / standard)

Kummer theory and ramification in Kummer extensions; Riemann–Hurwitz; plane-curve basics (normalisation, multiplicity
via a general line, the delta invariant for N7 only); Bezout for two conics; duality of smooth conics; the unique double
point of an irreducible rational cubic.
