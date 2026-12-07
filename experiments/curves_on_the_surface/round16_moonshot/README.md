Written with Claude (an AI model) for this project (agent i17h).

# `round16_moonshot/`: research round 16, "the moon shot" (research session, 29–30 November 2026)

The record of round 16 of the separate AI research session, integrated in run 17 (agent i17h, 30 November 2026). The
round's own summary is [ROUND16_NOTES_2026-11-30.md](ROUND16_NOTES_2026-11-30.md). Not counted in the census; no count
changes. Everything was written by AI models and read by no person; the reviews named are by separate AI agents.

**Provenance.** `ROUND16_NOTES_2026-11-30.md` and the nine folders below are `round16/` of the delivered
`round16.tgz` (sha256 `a647ad88c04bfa948ed054d96559797016e6fb66c0eef20ee1e69d7733ebe16f`; 222 regular files, no links,
no hidden files), byte-identical: no file of the session was edited. Every file except 13 data files carries the
line "Written by an AI model, not read by a person." in its first three lines (in 13 of them after a title or a
`#!` line); the 13 without it are data read by scripts: `moonshot_m1_local/sieve_out/` (5 files),
`moonshot_m2_check/CK2_table.jsonl`, `moonshot_m2_surfaces/M2_gusic_tadic.json`, `M2_inventory.json`, `M2_ranks.json`,
`M2_rootno_data_r190.jsonl`, `M2_rootno_data_r500.jsonl.gz` (the one binary file), `M2b_points.json`, and
`moonshot_m4_m5_scouting/M4_scan.jsonl`. The session's coordinator reran most scripts (the list of those it did not
rerun is at the end of the round notes); i17h ran none of the session's scripts. Added in run 17, not by the session:
`m3_verification/` (the verification of M3-12 by agents m3v and m3p, with their programs and the Magma log) and
`moonshot_m3_bombieri_lang/ERRATUM_M3.md`. Tiers below are those of [LEDGER.md](../../../LEDGER.md), section "Round 16";
prior art: [docs/NOVELTY.md](../../../docs/NOVELTY.md) §2.11.

**M3: rational curves on the surface (folders `moonshot_m3_bombieri_lang/`, `moonshot_m3_check/`, `m3_verification/`).
Tier C for Theorem M3-12; verdict: holds.** In the Lucas form the surface `V ⊂ ℙ⁸` of 3×3 magic squares of squares
is the `(ℤ/2)⁸`-cover of the plane `(E : α : β)` branched on the nine cell lines `E + iα + jβ = 0`; an explicit
symmetric 4-differential `ω₄` is regular on the minimal resolution `Ṽ`, so every rational curve is a leaf of its web,
and the web integrates in closed form (the duals of the leaves lie in a pencil of plane cubics). **M3-12: the
irreducible curves of geometric genus 0 on `Ṽ` are exactly the 256 exceptional curves and the 128 conics of the
locus with three distinct entries.** Corollary: no non-constant rational (or polynomial) family of 3×3 magic squares
of nine distinct squares exists over `ℂ` (so over any field of characteristic 0), that is, no non-constant rational
map `ℙ¹ → V`; families are taken up to a common factor (see "Corrections after delivery" below); and the 128 conics
are all the conics on `V`. Checked by the round's reviewer (`moonshot_m3_check/REVIEW_M3.md`: holds, five write-up fixes, none
changing a statement) and independently by m3v (`reviews/review_m3v.md`: holds; every step recomputed exactly in
PARI and, for regularity, the web, the line leaves, the pencil and the genera, in Magma; a search for rational curves
on `V` that does not use `ω₄` found only the 128 conics up to plane degree 8, 10 at two primes); prior art by m3p
(`reviews/review_m3p.md`: no contradiction with Bruin–Thomas–Várilly-Alvarado or Auel–Singer; not found in the
sources searched). One error, found by both: §10.1 (4) of `MOONSHOT_M3.md` holds only as "if", not "iff"; M3-12 is
unaffected; the counts of §10.3 (last column) and the scan M3-S (§11.1) hold for the `ν ≥ m` subspace only, and
`ERRATUM_M3.md` traces what that touches (none of the genus-1 statements M3-14 to M3-17 uses it). Also in the
folder: M3-1 to M3-3 (Bombieri–Lang for `V` would give finitely many magic squares of distinct squares outside
finitely many curves of genus 1, never none; written proofs, not reviewed), the genus-1 constraints M3-14 to M3-17
(a curve of genus 1 other than the 16 known centre curves has plane degree at least 4; tier D, reviewed only in its
first statement), M3-4, M3-6, M3-7.

**Corrections after delivery (run 18; the integrator i18, an AI model, not read by a person).** The delivered files stay
byte-identical; these notes say how to read them. (1) *Families up to a common factor.* `MOONSHOT_M3.md` §10.5
(Consequence 1), `ROUND16_NOTES_2026-11-30.md` (the corollary under M3) and `moonshot_m3_check/REVIEW_M3.md` (the
corollary in its list of checks) say that there is no non-constant rational (or polynomial) family of magic squares of
nine distinct squares. Read: no non-constant rational family (that is, no non-constant rational map `ℙ¹ → V` whose image meets the locus of nine distinct entries (the 128 conics are rational curves with three distinct entries); families
are taken up to a common factor). Without that proviso the statement is false, as a hostile referee of the M3-12 note
found in run 18: over `K = ℚ(√2, √3, √5, √7)`, `z_c = s·a_c` with `a_c²` the Lo Shu square (the entries 1, …, 9) is a
family of magic squares of nine distinct squares in `K(s)` that is not constant as a vector and is a constant point of
`V`. M3-12 itself (rational curves on `Ṽ`) is not affected. (2) *Prior art.* `moonshot_m3_check/REVIEW_M3.md` says
"M3-12 answers the question of Remark A.2": MagicNumbers had answered it earlier, by an elementary proof (12 September
2026; `reviews/review_m3p.md`, addendum; `moonshot_m3_bombieri_lang/ERRATUM_M3.md` §6). (3) *Prior art, run 20* (the
integrator i20, an AI model, not read by a person). `MOONSHOT_M3.md`'s conditional finiteness (M3-1, §11.6) is, in
substance, in Stoll–Testa §7 (the cuboid analogue) and in Kepler71's Codex note
`THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md` §6 (14 September 2026, the skeleton for this surface); its M3-10
(the ℚ(i)-points of the 16 centre curves, `ℤ/2 ⊕ ℤ/4`) is in Auel–Singer's Remark 3.5, earlier; details in
`moonshot_m3_bombieri_lang/ERRATUM_M3.md` §8 and `../genus1_bound/g1p/G1P.md` §1.

**M2: the locus as elliptic surfaces (folders `moonshot_m2_surfaces/`, `moonshot_m2_check/`). Tier D; verdict on
Theorem M2-U: holds as stated (review `REVIEW_M2U.md`), conditional.** The inventory of the chain's genus-one curves
(126 names, 54 classes over `ℚ(T)`), root numbers as products of Legendre symbols (tested on 863,005 curves; no
congruence class has a constant root number), and the residual of the rank-0 routes (pairs where all 17 root
numbers are −1: first member `(r, s) = (56, 5)`, ratio (3111, 560); 12 of 50,765 pairs with `r ≤ 500`), of which the
repository's `ea_dm.py` closes 8 (computed). **Theorem M2-U** (Demjanenko–Manin on `E_a`, uniform in the ratio;
proved given Silverman's height theorem as the repository quotes it and two exact computations over `ℚ(T)`): if
`E_a(ℚ) = ⟨G⟩ ⊕ E_a[2]` and `K < 48` (twice-square type: `⟨R⟩ ⊕ E_a[2]`, `K < 24`), every solution at the ratio is
degenerate. The hypothesis is rank 1, torsion `E_a[2]` and saturation of the generator at every prime, plus the
number `K`: certified in full only at the 24 ratios run through `ea_dm.py`, so "1,559 of 2,930 pairs" counts where the
theorem would apply, not pairs closed. Not counted; no ratio of the census changes.

**M1: Theorem LG-all (folders `moonshot_m1_local/`, `moonshot_m1_check/`). A negative result, tier D; verdict
(review `REVIEW_M1.md`): M1-H holds as stated.** "No class passes the local tests off the locus" is false for the
single class outright (computed: `S(m, n) ≠ ∅` at 997 off-locus ratios `m ≤ 5000`, the first `(291, 224)`), and for
four- and five-class tuples false if Schinzel's Hypothesis H holds (M1-H, proved given Hypothesis H, Weil's bound and
one PARI computation); M1-U: no finite set of primes, congruence or reciprocity product can prove it. So no local
argument can. Kept as theorems: M1-7, M1-E′, M1-Z, M1-R. The `τ±` sieve to `m ≤ 4·10⁸` found one more table survivor,
`(376037264, 192464677)`, which fails at 125221 and at the good prime 1949.

**M4, M5: scouting (folder `moonshot_m4_m5_scouting/`). Negative results, tier D (M4-H a written argument, read by
nobody), not reviewed.** M4: the uniform descent claim on the locus is false if Hypothesis H holds (M4-H); on the
data it holds at all 1,954 ratios `m ≤ 6400` once good primes to 2000 are used (M4-D; so round 14's XF-8 exceptions
(2664,73), (5936,327) were exceptions of the bound 600 only). M5: "100 per cent" is out of reach by the present
routes (both `E_b` and its twist have odd parity at 25.2 per cent of square-type ratios; the routes of rounds 14–15
close 34.3 per cent to `m = 30000`, falling). `PRIOR_ART.md`: 24 sources, five opened in the session.

**Outside ideas (folder `moonshot_wild/`). Tier D, not reviewed.** Ideas from outside the descent programme
(W-1 to W-8c), each with a kill test: dead with a reason are Frey curves and level lowering, abc through three-term
identities, quotients by sign changes (a classification computed), a descent map, S-unit equations (a duplicate of
Theorem S), orthogonal matrices, the mass formula, and Markoff-type actions, Pila–Wilkie and Brauer–Manin on `V`; the
density count (W-7) was skipped; the polynomial analogue (W-6) was partly decided there and is settled by M3-12's
corollary.

**Documents (folder `ll5_note_and_guide/`).** `LL5_NOTE.md`: the local law LL-5 with a self-contained written proof
(tier C, read by no person; LL-5 itself is in Lean, `MagicSquareOfSquares/LocalLawFive.lean`, tier A, by another
proof) and an exact check (`ll5_check.py`); `GUIDE_195_28.md`: a reading guide to `LeanRank.NoMSS195Final.no_mss_195_28`
(not a proof and not a review of the Lean; every declaration it names was found by text search, 173 of 173). Linked
from the reader packets [docs/reading/LOCAL_LAWS.md](../../../docs/reading/LOCAL_LAWS.md) (b) and
[docs/reading/CHAIN_195_223.md](../../../docs/reading/CHAIN_195_223.md) (a).

CI: `research.yml`, job `research17` (m3v's fast programs; the session's own scripts are not in CI).
