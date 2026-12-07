Written with Claude (an AI model) for this project (agent i19).

# `round17/`: research round 17, "after the census: the surface, and the exceptional locus in families" (30 November 2026)

The record of round 17 of the separate AI research session (one coordinating session, six working sub-agents, four
reviewing sub-agents), integrated in run 19 (release 0.8.2) by the integrator i19. The round's own summary is
[ROUND17_NOTES_2026-11-30.md](ROUND17_NOTES_2026-11-30.md). **Everything here is tier D** (computed, or written
arguments read by no person). Not counted in the census; no count changes; no Lean. Everything was written by AI
models and read by no person; the reviews named are by separate AI agents.

**Provenance.** `ROUND17_NOTES_2026-11-30.md` and the eight folders below are `round17/` of the delivered
`round17.tgz` (sha256 `f23f099d5647f170084651716eccc62337bbc5dd19d46ea1d83374bc470e9de3`; 266 regular files, no links,
no hidden files), byte-identical (the two files added here are this `README.md` and, since 0.8.4, `run_ts_summary.sh`): no file of the delivery was edited, so where a correction below contradicts a
delivered file, the correction holds. Every file carries the line "Written by an AI model, not read by a person." in
its first three lines except 53 data files read by scripts (42 `.npy` arrays: tensors modulo primes; 10 `.jsonl`
records; `M3_PROOFS.pdf`, compiled from `M3_PROOFS.tex`, which carries it). The round's base was release 0.8.0
(`e3c8fb6`). The run lines in the folders' notes and docstrings name `experiments/research-pairing/round17_<goal>/`
(the round wrote them for folders directly under `research-pairing/`); here the folders are under `round17/`, so read
`experiments/curves_on_the_surface/round17/round17_<goal>/`. i19 ran none of the round's scripts and did not check that each
finds its data from the new place; the round's coordinator reran most of them (its notes §6), and REF17 reran, in a
scratch copy, those listed below.

**Running the scripts from this place** (added by i19b after the pre-publication review REF19, 1 December 2026; three
scripts checked, the others not). `round17_contracted_locus/cl_checks.py` (numpy, python-flint) and
`round17_m2u_families/G2_index.py --summary` find their data here and print `# matches` (REF19 and i19b, scratch
copies of the release tree). **Exception:** `round17_tensor_scan/ts_summary.py` compares its scan with round 16's
(section E), and its line 139 looks for round 16 one folder up from its own (`HERE.parent / 'round16_moonshot'`,
written for `round17_tensor_scan/` directly under `research-pairing/`). From here it finds no round-16 scan, compares
0 of the 130 orbits and prints `# DIFFERS`. The delivered file is left as it is. To reproduce the match, copy the
folder and the four round-16 scans it reads into a scratch directory with the original layout (bash, from the
repository root):

    T=$(mktemp -d)
    mkdir -p "$T/experiments/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang"
    cp -r experiments/curves_on_the_surface/round17/round17_tensor_scan "$T/experiments/research-pairing/"
    cp experiments/curves_on_the_surface/round16_moonshot/moonshot_m3_bombieri_lang/sd_scan_m*.txt \
       "$T/experiments/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang/"
    python3 -I "$T/experiments/research-pairing/round17_tensor_scan/ts_summary.py" | tail -n 1

i19b ran these lines on a copy of the release tree (Python 3.13, no package needed): `# matches`, section E with 130
of 130 orbits equal, and the whole output equal to the committed `ts_summary.txt`; the copy is not changed. **Since release 0.8.4** the wrapper [run_ts_summary.sh](run_ts_summary.sh) (beside this README; added by i21, not
part of the delivery) does the same from the repository's own files in a temporary directory that it deletes, and exits 0
only on `# matches`: `bash experiments/curves_on_the_surface/round17/run_ts_summary.sh` (under a second; i21, 3 December
2026: `# matches`, section E 130 of 130 orbits); with `--negative` it runs two controls that must print `# DIFFERS` (the
round-16 scans left out, as in this layout; one regular dimension of round 16's `m = 8` scan changed): both do. The review
scripts of `round17_reviews/g1xcheck_tensor_scan/` default to a folder `tensor_scan_copy/` beside them that is not
delivered: pass `round17_tensor_scan/new20_exact.json` to `check_1_*`, `check_2_*` and `check_6_*`, and the folder
`round17_tensor_scan/` to `check_3_*`, `check_3b_*` and `check_4_*`, as their run lines say (not rerun by i19b).

**Changed in release 0.9.0** (the restructure; executor RS, 4–5 December 2026). The seven `.npy` arrays that
`round17_contracted_locus/` held as byte copies of `round17_tensor_scan/`'s (`new24_p67108763.npy`, `new24_p67108859.npy`,
`new24_s1-1_p67108763.npy`, `new24_s-11_p67108763.npy`, `new24_s-1-1_p67108763.npy`, `new20_p67108763.npy`,
`new20_p67108859.npy`; about 6 MB) were removed, and the two lines that read them now read them from the sibling folder:
`cl_lib.py` line 37 and `cl_checks.py` line 212 load `HERE.parent / "round17_tensor_scan" / ...` instead of `HERE / ...`.
These two one-line changes are the only edits to delivered files of this round other than the path updates of 0.9.0
(old paths of the delivered notes and scripts rewritten to the new layout; the table of moves is
[history/MOVED_IN_0.9.0.md](../../../history/MOVED_IN_0.9.0.md)). `cl_checks.py` (python-flint 0.9.0) still prints the
committed `cl_checks.txt` byte for byte. The removed copies are in the history (release v0.8.5).

**Reviews.** The round reviewed four folders itself (`round17_reviews/`, one hostile read each by a sub-agent that had
not seen the work; a copy of three of them is also in the folder it reviews). The other folders, and the corrections
the round recorded without applying, were reviewed in run 19 by **REF17**, a separate AI agent
([reviews/review_ref17.md](../../../reviews/review_ref17.md)): nothing fatal; all of it integrates as tier D with the
corrections below (M1–M5 must, S1–S4 should). The statements REF17 calls safe for the LEDGER at tier D are T1–T5;
[LEDGER.md](../../../LEDGER.md), section "Round 17", lists those and nothing else. REF17 refers to two results of other
agents of run 18: G1C's G1-B (a bound on the plane degree of curves of genus 1, given Miyaoka's Remark G; in this
repository since release 0.8.3, `../genus1_bound/`, tier D, reviews REFG1B and REF20A) and CUB-1 (on the cuboid
surface; it belongs to the cuboid repository and is **not in this release**). Prior art: no literature search was
made for the new tensors (the round's notes §7); [docs/NOVELTY.md](../../../docs/NOVELTY.md) §2.13 lists the round's items as
"not searched" where no search was made.

| Folder | Goal | Round's own review | REF17 |
|---|---|---|---|
| `round17_genus1_bound/` | 1 (Route B: curves of genus 1 on `Ṽ`) | none as a whole | M2, M3, S3, S4; integrate as tier D |
| `round17_tensor_scan/` | 1 (regular symmetric differentials beyond `ω₄`) | g1xcheck: not broken, 5 corrections + 1 for G1-7, recorded in `NOTES.md`, **not applied** to the text | M5, S5 (the recorded corrections carried into any statement) |
| `round17_contracted_locus/` | 1 (the curves of genus ≤ 1 as a rank locus) | none | M1, S1, S2; integrate as tier D |
| `round17_m2u_families/` | 2 (Theorem M2-U in families) | g2check: not broken, 11 corrections, applied (one item kept as a hypothesis) | G2-9′ (added after that review): correct, tier D |
| `round17_rank_one_routes/` | 2 (more rank-one routes) | g2bcheck: not broken, 9 corrections, applied | not reviewed again |
| `round17_m3_proofs/` | 3 (written proofs of the "computer" steps of M3-12) | g3check: not broken, 21 items, 20 applied, 1 needed no change; the corrected version was not re-read | not reviewed again |
| `round17_cuboid_scouting/` | 4 (the perfect-cuboid surface) | none | M4 and nits; integrate as tier D |
| `round17_reviews/` | the four reviews with their scripts | — | — |

## Per folder: what holds, with REF17's corrections

**`round17_genus1_bound/` (sub-agent g1; `GENUS1_BOUND.md`). Tier D.** G1-1 (Riemann–Hurwitz: "`ω₄` restricted to a
curve of genus 1 is a non-zero constant" gives no bound on the plane degree), G1-2, G1-3, G1-6 (the criterion at a
node), G1-7 (the cover of the blown-up plane), G1-8 (sections of `S^mΩ` forced from `m = 47`, of `S^mΩ(−H)` from
`m = 79`, given Bruin–Thomas–Várilly-Alvarado's Theorem 1.4 as read). REF17 re-derived G1-1 (2), G1-2, G1-6, the
structure of G1-7, the formulas of G1-8, the algebra of G1-9 (1) and the classes of G1-10; both scripts reproduce.
Corrections: **M2** — the erratum to G1-7 (2) recorded in `NOTES.md` is right (along `E_p` the bound is
`⌊(K + n_p)/2⌋`), but the note that the trivial character is the only case used is inaccurate: G1-7 (3) (the
average over characters) and G1-10 (i) use `S^m_T` for every `T` and hold only with the corrected sheaf
`S^m_T ⊗ O_Y(Σ_p ⌊n_p/2⌋ E_p)`; no computed number of the folder depends on it. **M3** — G1-9's "none of the tools
excludes it" is superseded by G1C's G1-B (given Miyaoka's Remark G; since 0.8.3 in `../genus1_bound/`, tier D); only "Miyaoka's 1.3 for one irreducible curve on `Ṽ`
gives no bound" survives. **S3** — G1-3's "the same local conditions" is too strong: the `E₀ × E₀` model has no triple
points or nodes; it covers only arguments that use the single-line and double-point rows. **S4** — G1-7 (3)–(4)'s
"unknown for 10 ≤ m ≤ 46" is outdated by the tensors of degree 20 and 24 found by the tensor scan.

**`round17_tensor_scan/` (sub-agent g1x; `TENSOR_SCAN.md`). Tier D (computed; the zeros modulo a prime).** A regular
symmetric 20-differential `η₂₀` in the trivial character, exact over ℚ, not a multiple of `ω₄⁵` (its regularity
re-verified from first principles by the round's reviewer with its own code); in degree 24, twelve tensors exact over
ℚ (eigenspaces (+,+) and (−,−) of the Klein group). Corrections: **M5** — "dimension exactly 2" (degree 20) and "exactly
9, 3" (degree 24) must read "at least (exact over ℚ), at most (computed modulo `p`, given G1X-1 and `ts_core.py`)"; the
round's review correction 3 was not applied and G1X-5 repeats the overstatement. **S5** — the recorded corrections
2, 4, 5, 6 apply to any statement taken from the folder: G1X-1 holds given the ramification part of G1-7 and, for
`T` non-empty at the three nodes on `β = 0`, was only tested (this matters for every twisted-character zero and every
"not a product" or "new generator" claim, not for the regularity of `η₂₀` and the twelve degree-24 tensors, which
were checked independently); "`η₂₀` is a new generator" and "10 new generators in degree 24" are computed modulo `p`,
given G1X-1; "`η₂₀` is not in `ℚ·ω₄⁵`" is exact; the constant −70108146911061867127 belongs to the file's
representative of `η₂₀`; the pencil consequence needs M3-14.

**`round17_contracted_locus/` (sub-agent g1z; `CONTRACTED_LOCUS.md`). Tier D: G1Z-1 a written proof, G1Z-5 computed,
G1Z-6 heuristic.** REF17 checked G1Z-1 line by line (correct; it is T1 below), reran `cl_checks.py`, `cl_toy.py` and all
four line runs (identical to the saved outputs, about 25 s per line, not "about an hour"), and reproduced G1Z-5 with
its own implementation from the exact tensors on new lines and at a third prime (T2 below). Corrections: **M1** —
"the elimination over ℚ on one rational line closes it" (`CONTRACTED_LOCUS.md` §7 item 5, the round's notes §1.3 (i))
is wrong: one line, over ℚ or modulo `p`, cannot see a curve that meets it only at its special points, and combining a
general line over `F_p` with one rational line over ℚ does not close it either. What a proof needs (REF17's P1–P7):
regular tensors over ℚ (the 9 exact (+,+) tensors suffice); G1Z-1; per line, a characteristic-0 certificate that the
locus over the line lies over the special points; visibility (a generic line over `ℚ(c₀)`, or a degree bound such as
G1-B, `d ≤ 152` (given Miyaoka's Remark G), plus at least 1977 rational lines of a pencil, each certified); the 13 special lines classified; an
independent implementation; a person. **S1** — the primary result is G1Z-5/G1Z-6 with the 9 exact (+,+) tensors; the 2
unlifted tensors only remove the tangent lifts of `α = ±β`. **S2** — G1Z-6's probability bound is per curve; the union
over all candidate curves gives the same bound (their degrees sum to at most 33086); seeded pseudo-random lines remain
a heuristic. G1Z-7 ("proved given G1Z-6 and good reduction") inherits the heuristic status.

**`round17_m2u_families/` (sub-agent g2; `M2U_FAMILIES.md`). Tier D (computed; the written parts proved given the
quoted height bounds).** The round's review (g2check: not broken, 11 corrections applied): index 1 certified at all
5,860 curves with `r ≤ 120`; (H2) of Theorem M2-U holds at every exceptional ratio given the Cremona–Prickett–Siksek
bounds as quoted. G2-9′ was added after that review; REF17 re-derived it (correct): proved given (CS1), (CS2),
Silverman's upper bound `U` as the repository quotes it, G2-4′ and G2-0; `p = 3` under the stated conditions at 2.
Nothing here makes the rank uniform: what remains per ratio is a rank certificate.

**`round17_rank_one_routes/` (sub-agent g2b; `RANK_ONE_ROUTES.md`). Tier D.** The round's review (g2bcheck: not
broken, 9 corrections applied): five more rank-one routes of the M2-U kind (G2B-1 to G2B-4), proved given Silverman's
bounds as quoted, injectivity of the descent map and the per-ratio hypotheses of each route; "a candidate route
applies" counts pairs where PARI's rank bound is 1, saturation at primes ≤ 19 and the constant below the threshold
hold, not pairs closed. Not reviewed by REF17.

**`round17_m3_proofs/` (sub-agent g3; `M3_PROOFS.tex`, `.pdf`, `proofs_check.py`). Tier D for the document** (written
proofs of steps that the M3-12 referee packet marks "computer"; no new claims; 74 exact checks). The round's review
(g3check: not broken; 21 items, 20 applied); the corrected version was not re-read by that reviewer; textbook
locations are from memory. A companion to the M3-12 paper (posted on aiXiv as aiXiv:2612.00004, <https://aixiv.online/abs/2612.00004>; not peer reviewed; its version 2 is `papers/rational-curves/` (release 0.9.1), posted on aiXiv as aiXiv:2612.00004v2 on 7 December 2026), not part of it. Not reviewed by REF17.

**`round17_cuboid_scouting/` (sub-agent g4; `CUBOID_SCOUTING.md`). Tier D, recorded as subsumed.** G4-1, G4-2, G4-3
(the dimensions `D(m)` = 13, 8, 68, 80, 220, 280, 532 for `m = 2, …, 8`), G4-N and G4-4 agree with the separate
cuboid work CUB of run 18 (not in this release). Correction **M4**: the verdict "not excluded", the "first open case
`m = 4`, `|T| = 2, 3`" and the proposed scan to `m ≈ 24` (also in the round's notes §0 item 6, §4, §8 item 2) are
superseded by CUB-1 (`H⁰(S, S^mΩ) = 0` for all `m ≥ 1` on the cuboid surface; a written proof reviewed by an AI agent,
outside this repository); G4-4 is a strict subset of it; no contradiction. Nits: "five characters with `|T| ≤ 1`"
(there are four); `χ_orb(2) = 8` against Bruin–Thomas–Várilly-Alvarado's 7 (as read) is unresolved and not used.

Other nits of REF17: the contracted locus's `ts_core.py` is a copy of an earlier version of the tensor scan's, not
verbatim (decoding unaffected); G2-9′(c) "`k ≥ 29,515`" (`exp(10.293) ≈ 29,517`; immaterial); the tensor-scan
`NOTES.md` table omits its review's finding 10 (wording only).

## Not safe (REF17)

G1Z-6 or G1Z-7 as results (heuristic); any "dimension exactly" without the modulo-`p` qualifier; G1-9's "no tool
excludes"; G1-7 (2) for non-empty `T` as written; the cuboid "not excluded" verdict. The round's notes §1.3 sentence
"What it would give if proved" (the complete list of curves of genus ≤ 1, then finiteness by Bombieri–Lang) is
conditional on everything above and is not a claim.
