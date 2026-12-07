Written with Claude (an AI model) for this project (agent i20, the integrator of release 0.8.3). Run 20, 2 December 2026 (UTC).

# Curves of genus 1 on the resolved surface `Ṽ`: a degree bound, the low degrees, and the 16 curves over the centre line

**Tier D, not counted.** Nothing here changes a census count (425 listed, 425 closed, 0 open; 233 Lean, 192
computation only), and nothing here has been read by a person. The written proofs are by AI agents (g1c, then g1f;
g1p) and were checked by separate AI agents (REFG1B, REF20A); "holds" in a review is an AI agent's verdict, not a
proof. `Ṽ` is the minimal resolution of the surface `V ⊂ ℙ⁸` of 3×3 magic squares of squares (six quadrics, 256
nodes); the set-up is in `G1B_NOTE.md` §0–§1. Nothing here is formalised in Lean.

## What is here

| file | what | by |
|---|---|---|
| [G1C.md](G1C.md) | the whole work: ledger (§0), the degree bound G1-B (§2), searches and the low degrees (§3), structure, prior art, kill tests, dead ends, round-17 reconciliation (§10), g1f's changes (§11) | g1c (runs 18–20), revised by g1f after REFG1B, corrected by i20 after REF20A |
| [G1B_NOTE.md](G1B_NOTE.md) | a self-contained proof of G1-B given Miyaoka's Remark G, in the order a referee would check it, with the pages of Miyaoka (2008) a person must read (§7) | g1f, corrected by i20 after REF20A |
| [g1p/G1P.md](g1p/G1P.md) | the conditional statement C1 (finiteness under Bombieri–Lang and a hypothesis on the curves of genus 1), its prior art, and the rational points of the 16 curves over the centre line | g1p, corrected by i20 after REF20A |
| `g1b_note_check.py` | every number of `G1B_NOTE.md` recomputed from scratch (28 checks) | g1f |
| `g1_degree_bound.py`, `z_table3.py`, `real_sigma_probe.py`, `bmy_bound.py`, `bmy_table.py` | G1-B: invariants, the three inequalities, certificate and lattice scan; a second scan; a float probe; Langer's orbifold version (G1-L) | g1c |
| `z_explicit.py`, `h_group.py` | G1-Z, the double cover branched at the nodes: the explicit equation (the proof); the group-theoretic construction (a remark) | g1c |
| `lowdeg/` | the low degrees: odd-point configurations (`configs_*.py`, `.json`), the Magma generators, the transcripts (`magma/g1c_raw.txt`, `magma_g1f/g1f_raw.txt`, verbatim), REFG1B's exact SymPy exclusion of the nine classes g1c's list had lost (`refg1b_m9/`, its files byte for byte as `orig_*`), g1f's derived-order encoding (`prop/`) and square-root encoding (`sqrt_enc/`), the 28 conics tangent to five cell lines (`conics_s0.py`) | g1c, REFG1B, g1f |
| `search/` | searches over `F_p`: rational images with four odd points (`rat_b4.py`), plane quartics with square restrictions (`quartic_b0.py`), the three binodal quartics (`d4_quartics.py`, `analyse_quartics.py`, `p7_hits.py`) | g1c |
| `structure/quotients.py` | the double covers `X_T` and the quotients of `V` by subgroups (§4 of `G1C.md`) | g1c |
| `r17check/` | an independent check of research round 17's tensors (G1-R17) and G1-B0 without Remark G (`single_vs_orbit.py`) | g1c, corrected by g1f and i20 |
| [ref20a_singular/](ref20a_singular/README.md) | REF20A's programs that settle 7 of g1c's 39 quintic classes without Magma (Singular in its own encoding and in g1f's; the order count), its enumeration of the 48 classes, i21's controls and reruns (since release 0.8.4) | REF20A, i21 |
| `g1p/scripts/` | the 16 curves: components, fields, conjugation, the model `y² = x³ − x`, the 8 points over ℚ(i) (`centre_curves.py`, SymPy); an own exact 2-descent (`descent_qq.py`); PARI cross-checks (`pari_check.py`) | g1p |

Left out of g1f's folder (scratch, nothing of it is cited as evidence): a byte copy of `lowdeg/configs_d5all_v3.json` at
the top; `explore_dual.py`, `explore_dual2.py` (the dead end of `G1C.md` §7, no output); `z_table.py`, `z_table2.py`
(earlier probes of the scan, superseded by `z_table3.py`, no output); `lowdeg/prop/presolve.py` (a pre-solve that did
not finish in 600 s, named in `lowdeg/prop/README.md`; no output); Python caches. Added: REFG1B's never-sent Magma input
`lowdeg/refg1b_m9/orig_missing9_magma_NOT_SENT.m` (byte for byte its file), which `gen_g1f_requests.py` compares with.
No file is larger than 0.5 MB (the largest is the transcript `lowdeg/magma/g1c_raw.txt`).

## What is established, and given what (REF20A's statements safe at tier D)

These are the statements of the separate review REF20A ([reviews/review_ref20a.md](../../../reviews/review_ref20a.md),
"Statements safe for the LEDGER at tier D"), the only ones `LEDGER.md` uses (section "Genus 1 (run 20)").

1. **G1-Z.** `F = Π_P (z_{i_P} + √−1 z_{k_P}) / z₀₀⁸` (product over the 8 progressions) has even divisor on the smooth
   locus of `V`, and the normalisation `Z` of `V` in `ℂ(V)(√F)` is a smooth double cover branched exactly at the 256
   nodes; `K_Z² = 1152`, `c₂(Z) = 768`, `χ(O_Z) = 160`, `K_Z` ample. (Written proof, `G1B_NOTE.md` §2; invariants
   exact; the local behaviour at all 256 nodes and étaleness around all 1152 line components confirmed numerically by
   REF20A.)
2. **G1-B, given Miyaoka's Remark G** (Publ. RIMS 44 (2008), p. 408, as extracted by page readers; no person has read
   it; tier D; [0.9.0: not needed by G1E, which uses no degree bound; it stays the second route of the 1977-line run]): every irreducible curve of geometric genus 1 on `Ṽ` lies over a plane curve of degree `d ≤ 152`; `d ≤ D(S1)`
   with `D(0..12) = 4, 5, 6, 7, 7, 8, 9, 10, 11, 12, 12, 13, 14` (`S1` the sum of the multiplicities of the plane
   curve at the 8 triple points). (Certificate and scan recomputed by independent programs: g1c's, REFG1B's, g1f's
   `g1b_note_check.py` and REF20A's.) A person must read pp. 408–416 of Miyaoka's paper (`G1B_NOTE.md` §7, row 4).
3. **G1-B0 (without Remark G), corrected:** one component, `σ = S1/d < 4 − 2√2`: `d ≤ max(2304, B(σ))`; `d ≤ 2304`
   if `S1 = 0`, `d ≤ 1152` if `S1 = 1`; with the ramification criterion of REF20A's M-1 (`G1C.md` §10.1).
4. **G1-Q5:** there are exactly 48 odd-point configuration classes up to `D4` for a genus-1 cover of a rational plane
   quintic (two independent enumerations, REFG1B's and REF20A's; g1f's fixed list agrees); all 48 give the unit ideal
   in Magma (39 by g1c's generator; 9 by g1f's derived-order encoding, sound); the 9 also by SymPy (REFG1B, re-run by
   g1f) and 6 of them by Singular. So no curve of geometric genus 1 on `Ṽ` lies over a plane quintic — **Magma
   externally trusted; in this repository g1c's 39 classes rest on Magma alone** (REF20A, after its list of safe
   statements, settled 7 of the 39 without Magma, 5 by Singular in its own encoding and 2 by the order count, with
   programs that were not in this repository until release 0.8.4; since then they are in
   [ref20a_singular/](ref20a_singular/README.md), rerun by i21 on 3 December 2026 with the same verdicts; 32 rest on
   Magma alone in any case).
5. **The 16 centre curves:** `V ∩ {z₀₀ = 0}` is the union of 16 smooth curves of genus 1, each defined over ℚ(i) and
   not over ℚ, forming 8 pairs of complex conjugates; none has a real point; each is isomorphic over ℚ(i) to
   `C0: w² = u² + v², z² = u² − v²`, which is isomorphic over ℚ to `E: y² = x³ − x`; `E(ℚ(i)) ≅ ℤ/2 × ℤ/4` (rank 0:
   rank `E(ℚ) = 0` and the −1 twist is `≅ E`; PARI `ellrank`, g1p's own 2-descent, classical; torsion by reduction and
   PARI). Each curve has exactly 8 ℚ(i)-points; together they are the 64 nodes over `(0:1:0)` and `(0:0:1)`, each with
   three zero entries. Prior art: Auel–Singer, arXiv:2609.09351, Prop. 3.3 and Remark 3.5 (with the LMFDB; Sallows via
   Boyer's website).
6. **C1 (a formal implication, not a theorem about the problem):** assuming Bombieri–Lang (non-density) for `Ṽ` over ℚ
   and that the 16 centre curves are the only curves of geometric genus 1 on `Ṽ`, and given M3-12 (tier C), there are
   only finitely many 3×3 magic squares of nine distinct rational squares up to scaling. Not new in substance:
   Stoll–Testa §7 (the cuboid analogue, 2010), Kepler71's Codex note
   `THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md` §6 (14 September 2026) for this surface; in this
   repository, `MOONSHOT_M3.md` §11.6 (30 November 2026) and DES-27.
7. **Over ℚ(i, √d), d congruent,** `U(ℚ(i, √d))` is infinite (Auel–Singer Prop. 3.4); e.g. `d = 5`:
   `(z₁₀, z₀₁, z₁₁, z₁,₋₁) = (41, 12√5, 49, 31)`, `z₋ₐ = i z_a`, `z₀₀ = 0` gives the square of nine distinct squares
   `ℓ_c(0, 1681, 720)`.

The other rows of `G1C.md` §0 keep their tiers there (G1-n, G1-Q, G1-Q4 (Magma), G1-S (given Remark G and Magma), G1-E
(given Remark G), G1-R17 (exact for §10.2, modulo `10⁹ + 7` for §10.3), G1-L (conditional on a log-canonical
hypothesis)); REF20A did not re-check G1-Q4, G1-E or the conics.

**Not safe** (REF20A): G1-B without "given Miyaoka's Remark G"; any statement that a person has read Miyaoka (2008), or
that its page numbers come from the printed page; g1f's sentence "ramified exactly at the branches … meeting at least
two of the three cell lines … with odd intersection" (false; replaced, below); "G1-Q5 confirmed by a second program"
for g1c's 39 classes; G1-S's `d ≥ 6` without "Magma"; "C1 is new", "first"; "Rome–Yamagishi is the earliest statement
of Lang's prediction for `V`"; "the analogue over ℚ(i, √d) is false" without saying that it is the conclusion that
fails; "the analogue over ℚ(i) holds under the same hypotheses" without Bombieri–Lang over ℚ(i); anything about curves
of genus 1 of degree `6 ≤ d ≤ 152` (not classified), or that the 16 are the only ones (that hypothesis, H16, is open). [Since release 0.8.5 (4 December 2026) H16 is Theorem G1E, tier C (since the review REV25-A), with no degree bound: [../genus1_classification/](../genus1_classification/README.md); added by I25.]

## The reviews

- **REFG1B** ([reviews/review_refg1b.md](../../../reviews/review_refg1b.md); of g1c's work): G1-B holds given Remark G;
  M1 (g1c's quintic case list had 39 classes; there are 48), M2 (G1-B0's split case), S1–S3, nits. Applied by g1f, each in its
  own commit; listed in `G1C.md` §11.
- **REF20A** ([reviews/review_ref20a.md](../../../reviews/review_ref20a.md); of g1f's fixes and `G1B_NOTE.md`, and of
  g1p's `G1P.md`): no error in G1-B (given Remark G), G1-Z, G1-n, the inequalities, the certificate or the scan; C1
  holds as a formal implication; every computed fact about the 16 curves recomputed with its own code; one MUST, three
  SHOULD, nits. Its programs (`ref20a/…` in its text) are not in this repository, except, since release 0.8.4, those
  that settle 7 of g1c's 39 quintic classes without Magma ([ref20a_singular/](ref20a_singular/README.md)).

## Corrections after review (applied by the integrator i20, run 20)

From REF20A, each at the place it names:

1. **M-1** (`G1C.md` §10.1 and the comment of `r17check/single_vs_orbit.py`): g1f's criterion "`C̃_Z → C̃` is ramified
   exactly at the branches of `Γ` meeting at least two of the three cell lines through `P` with odd intersection" is
   false (an ordinary cusp at `P` whose tangent is not a cell line lifts ramified); replaced by REF20A's text (REFG1B's
   criterion: odd intersection of the branch with `E_x`). No number changes: the bound `max(2304, B(σ))` already
   allowed the extra split cases, and `S1 = 1 ⇒ d ≤ 1152` stands. The script's output is unchanged.
2. **S-1** (`G1B_NOTE.md` §4 and §7, row 4): the pages a person must read are §§2–3, pp. 408–416 of Miyaoka (2008)
   (the set-up and symbol list of §3, p. 411, where `C` is called irreducible and `α` rational; the log resolution,
   p. 412; Proposition 3.2 and Lemma 3.3, p. 414; Proposition 3.5, p. 415; the proof of Theorem 1.3, pp. 415–416),
   not only pp. 414–415; REF20A's page-reader check of pp. 411–412 is named beside REFG1B's reading; Miyaoka's §3
   itself fixes `α ∈ [0, 1] ∩ ℚ` (p. 411). In §4, "the proof (pp. 414–415)" became "(§§2–3, pp. 408–416)" to agree.
3. **S-2** (`g1p/G1P.md` §1, the Kepler71 row): the note's §6 says that Bombieri–Lang predicts the non-density of
   `U(ℚ)` (checked by i20 in a clone of Kepler71's repository, commit 6e6297e of 14 September 2026).
4. **S-3** (`G1C.md` §0, row G1-S): its tier now reads "given Remark G and Magma", with g1c's 39 quintic classes on
   Magma alone; the rows G1-Q4 and G1-Q5 already said "Magma externally trusted".
5. **Nits.** `G1B_NOTE.md`: `2^t` (not `2^r`) for the degree of `C → Γ̃` in §0, since `r` counts branch points in §4;
   Remark G's second sentence "as extracted; the summation sign … is lost in every extraction" (§4). `g1p/G1P.md`:
   "With Várilly-Alvarado's survey (c. 2020–21), the earliest close statements found" (the Rome–Yamagishi row; the
   survey is earlier); §0 item 4: the analogue of C1's conclusion fails over `ℚ(i, √d)` (`U` infinite, Auel–Singer
   Prop. 3.4; the proof breaks at step 5); §4 item 5: the analogue over ℚ(i) assumes Bombieri–Lang for `Ṽ` over ℚ(i)
   and (H16); the Auel–Singer row: `MOONSHOT_M3.md` §2 (M3-3, item 2) cites Auel–Singer's Propositions 3.3–3.5, but its §5
   (M3-10) does not cite Remark 3.5 and its §8 lists the ℚ(i)-points as added there; §3 item 6: the three zero cells
   in both layouts (Lucas square: the centre and two opposite corners; index grid: `(0, −1), (0, 0), (0, 1)` over
   `(0:1:0)`, `(−1, 0), (0, 0), (1, 0)` over `(0:0:1)`).

After the pre-publication review REF20B (an AI agent, of the candidate `9dc8c03`; not in this repository), also by i20,
text only: `G1C.md` §3.4's heading and its G1-E paragraph say "given Remark G" (G1-E rests on G1-B at `S1 = 0`), and its
opening paragraph no longer calls the statements "unreviewed" (REFG1B and REF20A have reviewed them; no person has);
`G1P.md` §4 item 2 "(G1-E, also given Remark G)", §0's tiers paragraph says REF20A has checked §2 and §3, the place in
`MOONSHOT_M3.md` that cites Auel–Singer's Propositions 3.3–3.5 is §2 (M3-3, item 2), not §4 (also in item 5 above and
in `ERRATUM_M3.md` §8), and Stoll–Testa's Bombieri–Lang remark stands later in §7, after Lemmas 7.6–7.7 (§0 item 1 and
the table of §1).

i20's own changes: a note on top of `G1C.md`, `G1B_NOTE.md` and `G1P.md` naming these corrections; paths, so that every
script runs from the repository root (each change marked "i20" in the script): `lowdeg/gen_magma_d4.py`,
`gen_magma_gen.py`, `configs_d4.py`, `configs_d5.py`, `configs_d5all.py`, `d5_crossref.py`, `debug_ctrl.py` and
`refg1b_m9/m9_patD_run.py` read and write beside themselves (they used the working directory or
`<workspace>/g1f/`); `magma_g1f/gen_g1f_requests.py` compares with the copied
`refg1b_m9/orig_missing9_magma_NOT_SENT.m`; `refg1b_m9/run_all.sh` changes to its own folder; `prop/run_sing.py` finds
Singular through `$SINGULAR`, then `PATH`, then passagemath's path, and creates its scratch folder `sing/`. REFG1B's
`orig_*` files are unchanged (so `orig_m9_patD.py` still names a path on REFG1B's machine: run `m9_patD_run.py`, its
copy with the path fixed).

Prior-art checks by i20 for the credits in `docs/NOVELTY.md` (DES-27, M3-10): Kepler71's note §6 read in the clone (the
Proposition "if `U(ℚ)` is not Zariski dense in `X`, its infinitude is possible only through a curve of geometric genus
0 or 1 with infinitely many rational points in `U`", Faltings and the Galois-conjugate components, route (7), and that
Bombieri–Lang predicts the non-density); Auel–Singer's v1 PDF through a fetch tool (Prop. 3.3, Prop. 3.4, Remark 3.5:
`ℤ/2 ⊕ ℤ/4` over ℚ(i), their [41] = the LMFDB, "previously proved by Sallows", [8] = Boyer's website); Stoll–Testa's
PDF at arXiv:1009.0388 through a fetch tool (version not shown): §7 "Curves of low degree on S̄", Question 7.5 as
G1P quotes it; the sentence "So the Bombieri-Lang conjecture would then imply that there are only finitely many
distinct rational cuboids (up to scaling)" stands later in §7, after Lemmas 7.6 and 7.7, and refers back to the
question.

## Names used inside the files

`g1c/`, `g1f/`, `<workspace>/g1f/` are this folder (g1c's and g1f's scratch folders); `g1p/` and
`<workspace>/g1p/` are `g1p/` here. `reports/refg1b.md` and `reports/ref20a.md` are
[reviews/review_refg1b.md](../../../reviews/review_refg1b.md) and [reviews/review_ref20a.md](../../../reviews/review_ref20a.md).
Not in this repository: the agents' logs `reports/g1c.md`, `reports/g1f.md`, `reports/g1p.md`; REF20A's folder
`ref20a/`; REFG1B's other scripts (`my_bound.py`, `my_cert.py`, …); the downloads under `<workspace>/…`; the
Magma lease and `ask.py` on the owner's computer (outside the repository). Round 17's data that `r17check/` reads are
`../round17/round17_tensor_scan/new20_exact.json` and `new24_exact.json` (byte-identical to the copies
g1c read). "M3-16/17" are `MOONSHOT_M3.md` §11.4 (`../round16_moonshot/moonshot_m3_bombieri_lang/`);
DES-27 is `../../exceptional_locus/xexc_curves/XEXC_CURVES.md` §5.

## How to run each script (from the repository root)

Software of i20's runs: Python 3.13.18 with SymPy 1.14.0, numpy 2.5.5 (`rat_b4.py` only), cypari2 with PARI 2.17.4
(`rank_check.py`, `pari_check.py`), Singular 4.4.1 from passagemath (`run_sing.py`); `bash` for the process
substitutions below. "= file" means the output equals the committed file; "= file from line 2" that it equals the file
without its first line (an authorship note added by hand). Times are i20's (2 December 2026, a shared 2-core machine).
The Magma requests cannot be re-sent by these commands; the transcripts are the record.

The first block takes about five minutes in all; every command prints nothing more when the output matches (`diff`,
`cmp`), except where a comment says what to look at (the generators print the files they write).

```bash
G=experiments/curves_on_the_surface/genus1_bound
# G1-B and G1-Z (top level)
python3 -I $G/g1b_note_check.py | diff - $G/g1b_note_check.txt                        # 25 s; 28 checks, ALL CHECKS PASS
PYTHONHASHSEED=2 python3 -s $G/g1_degree_bound.py | diff - <(tail -n +2 $G/g1_degree_bound.txt)   # 5 s; see note (a)
python3 -I $G/z_table3.py | tail -n 1                                                 # 65 s; no committed output: "largest d (<= 800) with a survivor: 152"
python3 -I $G/real_sigma_probe.py | diff - <(tail -n +2 $G/real_sigma_probe.txt)
python3 -I $G/bmy_bound.py | diff - <(tail -n +2 $G/bmy_bound.txt)                    # 5 s
python3 -I $G/bmy_table.py | diff - <(tail -n +2 $G/bmy_table.txt)
python3 -I $G/z_explicit.py | diff - <(tail -n +2 $G/z_explicit.txt)
python3 -I $G/h_group.py | diff - <(tail -n +2 $G/h_group.txt)
python3 -I $G/structure/quotients.py | diff - <(tail -n +2 $G/structure/quotients.txt)
python3 -I $G/r17check/single_vs_orbit.py | diff - $G/r17check/single_vs_orbit.txt     # 11 s; G1-B0
# low degrees (lowdeg/): the configuration lists (each script rewrites its .json beside itself: see note (b))
python3 -I $G/lowdeg/configs_d4.py | diff - <(tail -n +2 $G/lowdeg/configs_d4.txt)
python3 -I $G/lowdeg/configs_d5.py | diff - <(tail -n +2 $G/lowdeg/configs_d5.txt)
python3 -I $G/lowdeg/configs_d5all.py | diff - <(tail -n +2 $G/lowdeg/configs_d5all.txt)   # 8 s
python3 -I $G/lowdeg/d5_crossref.py | diff - $G/lowdeg/d5_crossref.txt
python3 -I $G/lowdeg/conics_s0.py | diff - <(tail -n +2 $G/lowdeg/conics_s0.txt)       # 7 s
python3 -I $G/lowdeg/debug_ctrl.py | tail -n 1                                        # 4 s; "failing equations: [] 0"
python3 -I $G/lowdeg/magma_g1f/ctrl_local.py | diff - $G/lowdeg/magma_g1f/ctrl_local.txt
python3 -I $G/lowdeg/magma_g1f/gen_g1f_requests.py && git diff --exit-code $G/lowdeg/magma_g1f   # rewrites the requests beside itself, byte for byte
python3 -I $G/lowdeg/prop/prop_selftest.py $G/lowdeg/refg1b_m9/orig_configs_d5_missing9.json $G/lowdeg/configs_d5all_v3.json | diff - $G/lowdeg/prop/prop_selftest.txt   # 12 s
python3 -I $G/lowdeg/prop/gen_prop.py magma $G/lowdeg/refg1b_m9/orig_configs_d5_missing9.json 0 /tmp/g1f_pr_0.m   # see note (c)
python3 -I $G/lowdeg/sqrt_enc/sqrt_enc.py magma $G/lowdeg/refg1b_m9/orig_configs_d5_missing9.json 0 /tmp/sq0.m && cmp /tmp/sq0.m $G/lowdeg/sqrt_enc/g1f_sq_0.m   # k = 0 … 8 likewise
python3 -I $G/lowdeg/sqrt_enc/sqrt_enc.py magma_rows $G/lowdeg/refg1b_m9/orig_configs_d5_missing9.json 0 /tmp/sqr0.m && cmp /tmp/sqr0.m $G/lowdeg/sqrt_enc/g1f_sqr_0.m
python3 -I $G/lowdeg/gen_magma_compact.py 5 $G/lowdeg/configs_d5all_v2.json 0 0 > /tmp/v0.m   # g1c's request g1c_v0; see note (c)
python3 -I $G/lowdeg/gen_magma_d4.py 0 13 > /tmp/d4.m; python3 -I $G/lowdeg/gen_magma_gen.py 11 11 > /tmp/g.m
# searches over F_p (search/)
python3 -I $G/search/d4_quartics.py | diff - <(tail -n +2 $G/search/d4_quartics.txt)
python3 -I $G/search/analyse_quartics.py | diff - <(tail -n +2 $G/search/analyse_quartics.txt)
python3 -I $G/search/p7_hits.py | diff - <(tail -n +2 $G/search/p7_hits.txt)
# the 16 curves and C1 (g1p/scripts/)
python3 -I $G/g1p/scripts/centre_curves.py | diff - $G/g1p/scripts/centre_curves.txt   # 32 s
python3 -I $G/g1p/scripts/pari_check.py | grep -v "PARI stack" | diff - $G/g1p/scripts/pari_check.txt
```

The long ones (minutes to an hour each; run one at a time):

```bash
G=experiments/curves_on_the_surface/genus1_bound; R=experiments/curves_on_the_surface/round17/round17_tensor_scan
python3 -I $G/g1p/scripts/descent_qq.py | diff - $G/g1p/scripts/descent_qq.txt         # 2.5 minutes
python3 -I $G/r17check/eta20_check.py $R/new20_exact.json | grep -v time | diff - <(grep -v time $G/r17check/eta20_check.txt)   # 10 minutes
python3 -I $G/r17check/rank_check.py $R/new20_exact.json $R/new24_exact.json | diff - $G/r17check/rank_check.txt   # 5 s (cypari2)
python3 -I $G/r17check/check_more.py $R/new20_exact.json $R/new24_exact.json | grep -v time | diff - <(grep -v time $G/r17check/check_more.txt)   # 6 minutes
python3 -I $G/search/rat_b4.py 7 1 b3; python3 -I $G/search/rat_b4.py 7 1 E0          # the controls of rat_b4_p7_controls.txt
python3 -I $G/search/rat_b4.py 7 2; python3 -I $G/search/rat_b4.py 7 3; python3 -I $G/search/rat_b4.py 7 4   # the rest of it (40 s)
python3 -I $G/search/rat_b4.py 7 5                                                     # rat_b4_runs2.txt, first block (1 minute)
python3 -I $G/search/rat_b4.py 11 4                                                    # rat_b4_runs.txt (4 minutes)
python3 -I $G/search/rat_b4.py 13 4; python3 -I $G/search/rat_b4.py 11 5               # rat_b4_runs2.txt, second and third blocks (9 and 6 minutes)
python3 -I $G/search/quartic_b0.py 7                                                   # quartic_b0_p7.txt (1 minute)
python3 -I $G/search/quartic_b0.py 11                                                  # quartic_b0_p11.txt (11 minutes)
TLIM=120 python3 -I $G/lowdeg/prop/run_sing.py prop $G/lowdeg/refg1b_m9/orig_configs_d5_missing9.json m9   # 6 minutes; the verdicts of sing_prop_m9.txt and sing_prop_m9b.txt
TLIM=300 python3 -I $G/lowdeg/prop/run_sing.py prop $G/lowdeg/configs_d5all_v3.json v3 0   # 5 minutes; sing_prop_v3.txt: TIMEOUT, as there (a timeout is not a verdict)
bash $G/lowdeg/refg1b_m9/run_all.sh                                                    # about an hour; rewrites rerun_all.txt beside itself: compare its verdict lines (the times differ)
```

Notes. (a) `g1_degree_bound.py` picks, among constants of equal reach, the first in the iteration order of a Python
set, which depends on the hash seed: with seeds 0, 1, 2, 3 the third piece of the certificate has `c` = 1253/400,
6277/2000, 3131/1000, 3131/1000; every run ends `OK`, and the script checks each piece exactly. `-I` ignores
`PYTHONHASHSEED`; with seed 2 and `-s` the output equals the committed one. (b) The configuration scripts write their
lists beside themselves (`configs_d4_v2.json`, `configs_d5.json`, `configs_d5all_v3.json`); afterwards `git diff`
shows `configs_d5.json` changed in its "note" string only (the committed note was edited after generation; the
configurations are equal). (c) `gen_prop.py` today writes the requests sent as `prop/g1f_pr_k.m` with one later,
equivalent extension (type S points; `magma_g1f/README.md`, REF20A's check); `gen_magma_compact.py 5
configs_d5all_v2.json k k` reproduces 35 of g1c's 39 quintic requests verbatim inside `magma/g1c_raw.txt` (checked by
i20 for k = 0 … 38); the other four (20, 33, 35, 38) were sent as hand-made variants (`magma/README.md`, table 2).

**Results of i20's runs** (2 December 2026, from the root of a clone of the release tree; Python 3.13.18, SymPy
1.14.0, numpy 2.5.5, PARI 2.17.4, Singular 4.4.1): every command of the first block gave the committed output as
stated (the two lines `z_table3.py`, `debug_ctrl.py` as in their comments). The long ones gave the committed outputs up to their timing lines: `eta20_check.py`, `check_more.py` (equal but for the lines with `time`), `rank_check.py` and `descent_qq.py` (equal); the `F_p` searches (`rat_b4.py`: the five runs of `rat_b4_p7_controls.txt`, the run of `rat_b4_runs.txt` and the three of `rat_b4_runs2.txt`; `quartic_b0.py` at 7 and 11): equal but for the times; Singular on REFG1B's nine classes: the verdicts of `sing_prop_m9.txt` and `sing_prop_m9b.txt` (UNIT for configurations 0, 1, 3, 6, 7, 8; TIMEOUT at 120 s for 2, 4, 5), on the first class of the 48: TIMEOUT at 300 s, as `sing_prop_v3.txt`; REFG1B's re-run `run_all.sh`: all nine classes excluded, every verdict line equal to `rerun_all.txt` (63 minutes). Not compared byte for byte: the Magma transcripts (they are the record; the requests were regenerated as stated in note (c)).
