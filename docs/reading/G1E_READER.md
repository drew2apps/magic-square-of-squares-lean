Written with Claude (an AI model) for this project.

# Reader packet (i): Theorem G1E, the curves of genus ≤ 1 on the surface

A cover page for a person asked to check G1E. It adds no mathematics: every statement, step and number below is in
the files it names. G1E is tier C (`LEDGER.md`, section "Genus 1, the classification"): a written proof whose
computational steps are exact programs in this repository, checked by two separate AI reviews (REFG1E and REV25-A);
**not yet peer-reviewed.** Labels: [GLOSSARY.md](../GLOSSARY.md).

## 1. The theorem

Let `V ⊂ ℙ⁸` be the surface of 3×3 magic squares of squares (six quadrics, 256 nodes) and `Ṽ` its minimal resolution.
`V` maps finitely onto a plane with coordinates `(E : α : β)`.

**Theorem G1E.** Let `k` be an algebraically closed field of characteristic 0 and `C` an irreducible curve of
geometric genus `g ≤ 1` on `Ṽ` over `k`. Then the image of `C` in the plane is a point or one of the 13 special lines
(the nine cell lines, `α = 0`, `β = 0`, `α = β`, `α = −β`). Hence:
- if `g = 1`, `C` is one of the 16 curves over the centre line `E = 0`;
- if `g = 0`, `C` is one of the 256 exceptional curves or one of the 128 conics over `α = 0`, `β = 0`.

The proof uses no bound on the degree of `C` (neither G1-B nor Miyaoka's Remark G).

**What it gives.** With Faltings' theorem (quoted): no curve on `Ṽ` carries infinitely many 3×3 magic squares of nine
distinct rational squares up to scaling (the 16 curves have no real point; exceptional curves and conics carry only
degenerate squares). With the Bombieri–Lang conjecture (C1): only finitely many such squares up to scaling.

**What it does not give.** It does not decide whether a magic square of nine distinct squares exists, and it changes
no census count. The list of curves was known (Auel–Singer, arXiv:2609.09351, Props. 3.1, 3.3); Bruin–Thomas–
Várilly-Alvarado proved that there are finitely many such curves; what G1E adds is that the list is complete. A
classification was not found in the sources searched (MathSciNet and zbMATH were not searched). [5 December 2026,
INT27: Bruin–Thomas–Várilly-Alvarado's §7, read from the arXiv source (v3) by the conductor, proves only finiteness
for this surface and says the explicit computation is out of reach; Bruin–Ilten–Xu (arXiv:2312.01722) do not mention
magic squares: [BTVA_S7.md](../../experiments/curves_on_the_surface/genus1_classification/BTVA_S7.md). A person
should still check before G1E is called new.] Found in 0.9.1, through the papers in `papers/` (known here through their citations): C. Dzoba (24 October 2026; unrefereed, not public) stated the genus-0 part first and bounded the plane degree of a curve of genus 1 by 153 by Miyaoka's inequality on a double cover of `V` (compare G1-B's 152); V. Jandhyala (Zenodo 10.5281/zenodo.24441957, 22 November 2026; unrefereed) shows that the 16 curves are the only curves of geometric genus 1 of degree at most 6 in ℙ⁸. G1E covers all degrees with no degree bound.

## 2. The 13 special lines

From `G1E.md` §7 (`special_lines.py`, output `special_lines.txt`). Over each special line, `b` is the number of branch
points, `r` the rank of the parity vectors over `F₂`; the components and their genus follow from `h1/H1.md` (H1: the G1E hardening, release 0.8.5, not task H1 of roadmap H)
Prop. 2.2 (for a rational plane curve: `2^(8−r)` components of genus `1 + 2^(r−2)(b − 4)`; for a cell line, the eight
other forms and `2^(7−r)` components).

| special line | how many | cell line | `b` | `r` | components | genus |
|---|---|---|---|---|---|---|
| corner cells `x = 0`, `y = 0`, `x + y = ±2` | 4 | yes | 6 | 5 | 4 | 17 |
| edge cells `x = ±1`, `y = ±1` | 4 | yes | 5 | 4 | 8 | 5 |
| centre `E = 0` (`x + y = 0`) | 1 | yes | 4 | 3 | 16 | **1** |
| `α = 0`, `β = 0` | 2 | no | 3 | 2 | 64 each | **0** |
| `α = β`, `α = −β` | 2 | no | 5 | 4 | 16 each | 5 |

So genus 1 occurs only over the centre line (16 curves) and genus 0 only over `α = 0`, `β = 0` (128 conics), besides
the 256 exceptional curves over the nodes. Controls: a line through one double point gives genus 129; a general line
gives one component of genus 321.

## 3. The dependency graph

```
 (V, Ṽ)  H1 Lemma 2.0, Lemma 1.1 ─────────────────────────────────────────────┐
                                                                               │
 P1  nine 24-differentials pp_1..pp_9 regular on Ṽ                            │
     (criterion: H1 Prop. 1.2; computed at 18 divisor classes)                │
      │                                                                        │
      ▼                                                                        │
 P2 = G1Z-1  the tangent lift of a curve of genus ≤ 1 lies in the rank         │
             locus Z  (G1E.md §6)                                              │
      │                                                                        │
      ▼                                                                        │
 Lemmas R, E, S (G1E.md §3; H1's (R'), (E'), (S'))                             │
 Lemma D (G1E.md §5.2): local data of degree ≤ 234/467/538/305 in c            │
      │                                                                        │
      ▼                                                                        │
 Lemma GL over the generic line of the pencil through (2, 5):                  │
   lower bounds at 544 specialisations  =  27184  =  gcd degree mod p          │
      │                                                                        │
      ▼                                                                        │
 G1E-V  a curve whose tangent lift lies in Z is a special line (G1E.md §5.4)   │
      │                                                                        ▼
      └──────────────►  Theorem G1E  ◄────────  P5  genera over the 13 special lines
                            │                       (H1 Prop. 2.2, §2.4; G1E.md §7)
                ┌───────────┴────────────┐
                ▼                        ▼
   the corollary (Faltings)      C1 (given Bombieri–Lang)

 Not used: G1-B, Miyaoka's Remark G, the 1977-line run (tier D), the M3-12 paper.
```

## 4. Where each step is checked

"Program" is the code the proof cites; "second programs" are implementations by other agents. All are exact except
the gcd modulo a prime, which is used only as an upper bound (Lemma S). Commands: the folder's
[README.md](../../experiments/curves_on_the_surface/genus1_classification/README.md), "How to rerun".

| step | written proof | program | second programs | rerun |
|---|---|---|---|---|
| `V`, `Ṽ` | `h1/H1.md` Lemma 2.0, Lemma 1.1 | — | — | — |
| P1 (regularity) | `h1/H1.md` §1.1, Prop. 1.2 | round 17's `../round17/round17_tensor_scan/ts_new24_exact.py` | G1C's `../genus1_bound/r17check/check_more.py`; H1's `h1/p1/p1_run.py`; REV25-A's `independent/rv_p1.py` | `p1_run.py`, about 2 min per tensor and chart set |
| P2 (G1Z-1) | `G1E.md` §6 | — | read line by line by REF17 | — |
| Lemmas R, E, S | `G1E.md` §3; `h1/H1.md` §3 | — | Singular local lengths on the ideals (G1E; H1) | — |
| Lemma D | `G1E.md` §5.2, §17 (G-e) | — | H1's `simple_check.py` part D (its arithmetic); the symbolic check modulo `q` (`G1E_EVIDENCE.md`; evidence) | seconds |
| Lemma GL, lower side | `G1E.md` §5.1–5.3, §17 (G-b, G-c, G-d) | `generic_cert.py spec`, `check` | H1's `h1/p4/simple_check.py` (66 slopes from the tensor file; all 544 stored ones); REV25-A's `independent/rv_batch.py` (all 544 slopes, 0 differences); `p6_sage.py` at `c = 277`; REFG1E's own code (not in this repository) | `check`: 2 s; `spec`: about 75 CPU-minutes |
| Lemma GL, upper side | `G1E.md` §5.1 (i), Lemma S, §17 (G-a) | `generic_cert.py modp -2` | REV25-A's `independent/rv_modp.py` (flint's bivariate resultant); `p6_sage.py` (Singular, on `y = 7x + 3`); not a second program but more instances: the 1977 line certificates, G1E's own code at 1977 slopes (§17, G-a) | 25 s |
| G1E-V | `G1E.md` §5.4 | — | — | — |
| P5 (genera) | `h1/H1.md` §2.2–2.4 | `special_lines.py` | H1's `h1/p5/p5_genera.py`, `p5_singular.py`; REFG1E's `p5.py`; REV25-A's `independent/rv_p5.py` | 1 s |
| per-line certificate (LC) | `G1E.md` §4.1 | `line_cert.py` | L3 (`run_1977/l3/`, 20 lines); REF17's program (outputs only) | 20–35 s per line |

Paths are relative to `experiments/curves_on_the_surface/genus1_classification/`. G1E's own scripts are run through
`g1e_run.py` (they name the tensor file by the path of the machine they were written on, and the certificates pin
their bytes). A rerun shows that the programs give the committed outputs; it does not show that they compute what the
prose says.

## 5. What a person must read, in order (about 8 pages)

From `h1/H1.md` §5 and the final review's reading list. Paths as in §4.

1. `h1/H1.md` §1.1 and §2.1: the surface, its resolution, and the regularity criterion (Prop. 1.2). About 1.5 pages.
2. `G1E.md` §6: G1Z-1, why a curve of genus ≤ 1 forces the rank condition. 1 page.
3. `G1E.md` §3 with `h1/H1.md` §3 ((R'), (E'), (S')): the three lemmas used for every elimination. 2 pages.
4. `G1E.md` §5.1–5.2 (Lemma GL, Lemma D) and §17 (the five steps G-a to G-e written out). 2 pages.
5. `G1E.md` §5.4: from the generic line to curves (G1E-V). Half a page.
6. `h1/H1.md` §2.2–2.4: P5 and the 128 conics. 1.5 pages.
7. Code, about 300 lines, enough to trust "exact support" and the upper bound:
   - the exact supports: H1's plain-Python `h1/p4/simple_check.py` (`shifted_affine`, `support_centre`,
     `support_curve`, `lower_chain`, `two_covol`; about 100 lines), or G1E's `g1e_lib.py` (`shift_x`, `support_at`,
     `support_curve_inf`, `newton_e`);
   - the upper bound: `g1e_lib.py` (`_res_formal`, `resultants_modp`) and `line_cert.py` (`modp_part`);
   - the centres and the region test: `line_cert.py` (`special_layout`, `general_position`) and `generic_cert.py`
     (`deg_bound`, `in_region`, `mode_check`);
   - P1's chart code: `h1/p1/p1lib.py`.

External theorems used, all standard: Matsumura Thm 11.5, 14.10, 17.3, 17.6, 23.8; Stacks Project 53.8.4 and 53.12
(Riemann–Hurwitz); Lang IV Prop. 8.3 (resultants); elementary divisors over a DVR; Gauss's lemma; Zariski's main
theorem; Faltings' theorem for the corollary only.

## 6. What to check first, and the known caveats

- **It is a computer-assisted proof.** Three steps cannot be checked by hand: the regularity of nine integer tensors
  (P1), the exact Newton supports of three 233×71 polynomials at the special points at up to 544 specialisations, and
  one gcd of two resultants of degree 33086 modulo a prime. Each has second programs by other agents (§4).
- **The upper side** with G1E's own matrices `C_j` has two implementations in this repository (`generic_cert.py`
  and REV25-A's `rv_modp.py`) and the 1977 certificates made with G1E's code; REFG1E's code is not in the repository.
- **Lemma GL is about the generic line.** What follows is that the plane image of the rank locus contains no curve
  other than the special lines; the rank locus may have fibres over finitely many non-special points.
- **G1E-12** (the genus-0 by-product) is a second proof of M3-12 by a different reduction; its tensors include
  `ω₄⁶`, the differential of M3-12's own route.
- **Prior art:** Bruin–Thomas–Várilly-Alvarado §7 was read only through a summarising reader; MathSciNet and zbMATH
  were not searched. [5 December 2026, INT27: §7 has since been read from the arXiv LaTeX source (v3; the published
  version not compared) by the conductor, an AI model: for this surface it proves finiteness only (symmetric
  differentials of degree `m ≥ 47`) and says the explicit locus of special curves is out of reach of current
  techniques; no list of curves of genus 0 or 1 and no explicit symmetric differential on it. Bruin–Ilten–Xu
  (arXiv:2312.01722, Épijournal de Géométrie Algébrique 9 (2025)) do not mention magic squares. MathSciNet and zbMATH
  are still not searched; a person should check before G1E is called new.
  [BTVA_S7.md](../../experiments/curves_on_the_surface/genus1_classification/BTVA_S7.md).]
- The proof text is spread over `G1E.md` (with its change sections §14–§17) and `h1/H1.md`; a clean single-file proof
  is not written yet.

Sources: [G1E.md](../../experiments/curves_on_the_surface/genus1_classification/G1E.md),
[h1/H1.md](../../experiments/curves_on_the_surface/genus1_classification/h1/H1.md),
[independent/README.md](../../experiments/curves_on_the_surface/genus1_classification/independent/README.md),
[run_1977/README.md](../../experiments/curves_on_the_surface/genus1_classification/run_1977/README.md),
[reviews/review_refg1e.md](../../reviews/review_refg1e.md), [reviews/review_rev25a.md](../../reviews/review_rev25a.md).
