Written by an AI model (PRIOR), not read by a person.

> **Integrator's header (I25, release 0.8.5, 4 December 2026; an AI model, not read by a person).** Agent PRIOR's prior-art search of 3 December 2026 (`PRIOR.md`), placed here unedited below this header. Later corrections, which the text below does not reflect:
> - **"Theorem D" (the density of the edge ratios) overlaps the repository and the literature.** It is renamed in `experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/MS.md` §8.2 "the density bound (a special case of Loughran–Smeets 2016, Thm 1.2, given Δ = 1/2)", as Part A3 below already says; moreover density zero of the possible edge ratios was already argued in the repository, `docs/G1_FULL_SYSTEM.md`, Result 1b (not in Lean). What MS adds is the rate.
> - **Result 1b.** MS's law "L5" (cited below, with Rabern and Woll) is Result 1b's law, the Lean theorem `IsMSS.edge_norm` (in the repository since release 0.3.2); the `p : 2` family of the Selmer notes is already excluded by it (`experiments/fibre_arithmetic_and_selmer/selmer_e08/README.md`).
> - **B.3's "two open census rows"** (11165, 7548) and (13899, 1180) are rows of the extended census (`1000 < m ≤ 14000`, tier D, not counted) that already had computed closures through their twice-square partners (X9's case-split second descent; `experiments/census_extended/extended_table/build_table.py`, `OTHER_CLOSURES`); MS's and the Selmer sessions' work on them gives second routes at most. Elliptic Chabauty over ℚ(i) does not give one for (13899, 1180) (`experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_chabauty/`).
> - **Citations to treat with care** (the outside push-through review of `d477b59`, strand 3, `reviews/outside_review_v0_8_4/`; not rechecked here): Salberger's bound (B.2, B.5) is quoted second-hand, its second term is unverified, and it does not apply to `V` as stated (it is for non-singular surfaces in ℙ³ off lines); the numbering of Stoll–Testa's Question 7.5 was not confirmed by that review (REV25-A later read the PDF: Question 7.5, with the Bombieri–Lang remark after Lemma 7.7).
> - **The fibre over `x² + 1 = 0`** (Part A3, "the double fibre") is non-reduced but not multiple: it has the 32 multiplicity-one exceptional curves, as A3 itself notes for Conj. 1.6; whether the notion of multiplicity of Browning–Lyczak–Smeets (abstract only) gives anything beyond `Δ = 1/2` here was not determined (REV25-C).
> - **G1E** (Part A1.1, A2) is in this release, tier C (since the review REV25-A): `experiments/curves_on_the_surface/genus1_classification/`.
> - Typography only: in two rows of the table of Part A4 the bars inside code (`|T|`) are escaped so that the table renders.

# PRIOR — deep prior-art search and "what blocks further progress" (3 Dec 2026)

Status: complete (3 Dec 2026). Parts A1–A4, B, wording list and reading list below.

Sources and method. Auel–Singer was read **in full from the arXiv TeX source** (e-print of v1, 149,577 characters of
`maintext.tex`, every line from the abstract to the end of Appendix A read, plus the bibliography keys actually
cited; downloaded to `<workspace>/prior/as_src/`, nothing run). Theorem numbers below are computed from
the source's counters (`\newtheorem{theorem}{Theorem}[section]` with Proposition, Lemma, Remark, Definition all
sharing that counter; the three introduction theorems are numbered 1–3 separately), so they should match the PDF.
Everything else was read through web search snippets or a page-summarising reader, marked "(abstract)", "(snippet)"
or "(as read)". Quotations are at most a few words.

---

## Part A1. Auel–Singer, arXiv:2609.09351 — read in full

**Version.** arXiv abs page (fetched 3 Dec 2026): one version only, v1, submitted Tue 8 Sep 2026 18:39 UTC (48 KB);
`/abs/2609.09351v2` returns 404. Comments field: 43 pages, 2 figures, 2 tables, "Comments welcome!". math.AG, cross-list
math.NT; MSC 14G05, 14J29, 14J28, 14Q10, 14J50. No journal reference. Authors: Asher Auel, Benjamin Singer
(Dartmouth). Code: github.com/BenSinger2005/A-Geometric-Approach-to-3-x-3-Magic-Squares-of-Squares (cited as
`singer_2026`). The paper has an AI-usage statement (an LLM used for typo/consistency checks and code clean-up; the
mathematics is stated to be the authors').

**Their model of the surface.** `V ⊂ P^8` in coordinates `[A:B:C:D:M:E:F:G:H]` (the nine roots; `M` the centre),
cut out by eight diagonal quadrics (row/column/diagonal sums and the four "through the centre" relations), with a
Gröbner basis of six diagonal quadrics; complete intersection of type (2,2,2,2,2,2), degree 64 (§1.1). Morphism
`π: V → P^2`, `[F:G:H]`, of degree 64 (the bottom row). 256 `A_1` points over `Q(√2, i)` (they cite BTVA for this),
three `Aut`-orbits (128 + 64 + 64) listed in §1.3. Remark 1.3: Bremner's model as a complete intersection of nine
quadrics in `P(2,2,2,1,…,1)` with the Lucas parameters `[x:y:z]`; its image in `P^8` is `V`, and its projection to
`[x:y:z]` is "a finite cover of degree 256". The proof of Theorem 1 (§1.2) identifies, by Gale duality, the nine
coefficient functionals with the 3×3 grid `{−1,0,1}^2` in `P^2` and its eight collinear triples. **They never say
"(Z/2)^8-cover of P^2 branched on nine lines"**, and they use neither the arrangement of nine lines nor its triple
points as such; the equivalence with the repository's model (the Lucas plane, cell lines `ℓ_ij = E + iα + jβ`,
nodes over the 8 triple points) is immediate from their Remark 1.3 + the Gale-duality picture, but it is not written
there. Their `U` = squares with distinct (possibly zero) entries (Lemma 1.2); `Z = V ∖ U` (§3.1).

**What they prove, item by item (all unconditional; most finite steps by Magma, code in the repo above).**

| item | statement (paraphrase) | where |
|---|---|---|
| automorphisms | `Aut(V_Q̄) = Aut(Ṽ_Q̄) = D_4 ⋉ μ_2^9/μ_2`, order 2048 | Theorem 1 (proved in §1.2; Lemma 1.4 for base change) |
| general type | `ω_V = O_V(3)`; nodes resolved crepantly; `Ṽ` of general type | Lemma 1.1 |
| topology | `Ṽ^an` simply connected; Hodge diamond `1; 0 0; 111 544 111`; `b_2 = 766`; torsion-free cohomology; `c_1² = 576`, `c_2 = 768`; `H²` odd unimodular of signature (223, 543) | Theorem 2; proof via smoothing (Lemma 2.1) + Atiyah; Chern numbers via Prop 2.2 (a formula they credit to BTVA) |
| Albanese | `q = 0` so `Alb(Ṽ)` is a point; "no interesting morphisms to abelian varieties" | end of §2 |
| Picard | `Pic(Ṽ_Q̄) = NS`, torsion-free (Prop 5.1); `518 ≤ ρ ≤ 544` (Theorem 3), from 1204 explicit curves; they expect `ρ = 544` and a 26-dim `G`-stable complement (Remark 5.2) | Theorem 3, §5 |
| non-distinct locus | `Z = Z_3 ∪ Z_5 ∪ Z_7`, 176 smooth geometrically connected curves over `Q`: 128 conics (genus 0, degree 2), 32 of genus 5 (degree 8), 16 of genus 49 (degree 32); all components meet only in the 256 trivial points or the 256 nodes; `U` is smooth | Prop 3.1 (Magma), text after it; Remark 3.2 (genus ≥ 2 ⇒ consistency with "no 5 or 7 distinct" results, via Faltings) |
| centre zero | the section `M = 0` splits over `Q(i)` into **16 smooth curves each ≅ `y² = x³ − x`** | Prop 3.3 (Magma) |
| congruent numbers | for `d` congruent, `U` has infinitely many points with `M = 0` over `Q(i, √d)` | Prop 3.4 |
| Gaussian centre zero | no `M = 0` square over `Z[i]` outside `Z_3`, from `E(Q(i)) = Z/2 ⊕ Z/4` (LMFDB); "previously proved by Sallows" | Remark 3.5 |
| other sections | coordinate sections: `M = 0` (16, genus 1, degree 4), middle-edge zero (32, genus 5, degree 8), corner zero (16, genus 17, degree 16), over `Q(i, √2)` | Prop 3.6 |
| | sections `A = ±iC`, `B = ±iC` over `Q(i, √3)`, `A, B = ±√−2·M` over `Q(√−2)`: 32 (g 17), 64 (g 5), 16 (g 49), 64 (g 5) | Prop 3.7 |
| magic surfaces | 126 projections to quartic del Pezzo surfaces, 5 geometric classes (Table 1); 1148 lines; 384 new classes whose components have genus 17 or 5; images of the 128 conics are 8 conics on each dP4; 126 cubic surfaces, 1981 lines, 148 new irreducible divisors (genus **not stated**); 14 octic K3s (Bremner's of rank 20; orbit 7 of rank 19, carrying the 7-squares example "purely a coincidence"); discriminant double covers branched on six lines with triple points; dodecic K3s twisted-derived-equivalent to the octic ones; Enriques quotients of Bremner's K3 | Def 4.1, Props 4.2–4.4, Remark 4.5, Prop 4.6, Remark 4.7, Prop 4.8, Remarks 4.9–4.10 (Testa and Várilly-Alvarado had the K3 ranks in 2014, unpublished), Props 4.11–4.12, Lemma 4.13, Prop 4.14, Lemma 4.15, Prop 4.16 |
| lines | `V` contains no lines over `Q̄` (Fano scheme empty; Schubert cells + Gröbner bases) | Prop A.1 |
| conics | "We leave open" whether the 128 conics are all the conics; finitely many by BTVA | Remark A.2 |

**Curves of genus 0 and 1: exactly what is there.** (i) They *exhibit* the 128 conics of `Z_3` (Prop 3.1), the 256
exceptional curves (implicitly, as the resolution of the `A_1` points) and the 16 genus-1 curves over `M = 0`
(Prop 3.3); (ii) they prove there are *no lines* (Prop A.1); (iii) they cite BTVA (Algebra Number Theory 16 (2022))
for the finiteness of curves of genus 0 and 1 ("algebraically quasi-hyperbolic", introduction and Remark A.2);
(iv) **they do not classify** the curves of genus 0 or of genus 1, do not claim the 16 are the only genus-1 curves, and
explicitly leave the conic question open (Remark A.2). Every other curve whose genus they state has genus 5, 17 or 49;
the genus of the 148 cubic-surface line preimages is not stated. No symmetric differentials, no Bogomolov, Miyaoka,
Vojta or García-Fritz (none of these is cited; Stoll–Testa and van Luijk are cited as inspiration only).

**Bombieri–Lang.** Introduction: `Ṽ` of general type makes sparsity "consistent with" Bombieri–Lang; BTVA's finiteness
plus Faltings "confirms" relative sparsity. Paragraph between Lemma 1.1 and Lemma 1.2: Bombieri–Lang would put the
rational points in a finite union of curves and points, giving an open `V′ ⊂ V` with no rational points, but "still
not enough" to solve the problem, which needs `U(Q) = ∅` for the specific `U`. **No conditional theorem** is stated:
in particular they do not deduce "finitely many squares up to scaling" from Bombieri–Lang, and they do not combine it
with a list of the curves of genus ≤ 1.

**Density / point counts.** None. The only point searches are illustrative (a 5-squares example from height-28 points
on one dP4, Remark 4.5; a 6-squares example from the rank-19 K3, §4.2). No counting function, no density, no sieve.

**Arithmetic programme.** Introduction: Brauer group of `Ṽ` and the **étale Brauer–Manin set of `U`**; since `Ṽ` is
simply connected, "any étale input" must come from covers of `U` ramified along its complement (i.e. along `Z`).
Nothing is computed: no `Br`, no `H^1(Q, Pic)`, no Galois-module structure of the 1204 curves beyond the fields of
definition, no fibration, no Mordell–Weil rank, no Chabauty, no descent.

### A1.1 Comparison with G1E, M3-12 and C1 (G1-20-5), line by line

Dictionary (mine, checked against their §1–§3): Lucas centre `z` = our `E`; their `M = 0` = our centre line `E = 0`;
their `Z_3` (`A = ±M` or `C = ±M`, three distinct entries) = our 128 conics over `α = 0`, `β = 0` (Lucas `x = 0` or
`y = 0`: entries `z, z ± y`); their nodes (3 orbits) = our 256 nodes over the 8 triple points; their 9 coefficient
functionals / Gale grid = the 9 cell lines and their dual grid.

| our claim | Auel–Singer | relation |
|---|---|---|
| **G1E**: over `Q̄`, every curve of geometric genus ≤ 1 on `Ṽ` maps to a point or one of the 13 special lines; genus 1 ⇒ one of the 16 centre curves; genus 0 ⇒ 256 exceptional or 128 conics | Prop 3.3 exhibits the 16 genus-1 curves (and identifies them with `y² = x³ − x`); Prop 3.1 the 128 conics; no completeness statement for either; BTVA cited for finiteness | **ours stronger / different**: the classification (completeness) is not in Auel–Singer. The list itself (16 + 128 + 256) is theirs (and BTVA's finiteness is BTVA's). G1E must cite Prop 3.3 for the identification of the 16 and Prop 3.1 for the 128. |
| G1E's route (pencil through `O`, generic line over `Q(c)`, Newton polygons, mod-p gcd of resultants, nine 24-differentials) | none of this: no differentials, no pencil, no rank locus | different; nothing overlapping |
| **M3-12**: genus-0 curves are exactly the 256 exceptional curves + 128 conics; hence no lines, exactly 128 conics | Prop A.1 (no lines, Gröbner/Schubert); Remark A.2 (conics open) | **ours stronger**. Degree-1 case = their Prop A.1 (earlier, independent method); degree-2 case answers their Remark A.2 (MagicNumbers, 12 Sep 2026, answered it first, as NOVELTY.md already records). |
| M3-12c (no non-constant rational family of nine distinct squares) | not stated | not found in A–S |
| **C1 / G1-20-5**: Bombieri–Lang for `Ṽ` + "the 16 are the only genus-1 curves" + M3-12 ⇒ finitely many squares of nine distinct rational squares up to scaling | Lang's prediction stated, plus the remark that it gives an open set without points and is "not enough"; no conditional finiteness; no list | **A–S should be added to C1's prior-art cell** next to Stoll–Testa, Kepler71, Rome–Yamagishi and the survey: it states the prediction and the "open set" consequence for this very surface. What is specific to C1 (the list, making the implication explicit) is not in A–S. Note: with G1E (genus 1 classified) C1's second hypothesis becomes a (tier-D) theorem, so C1 reduces to Bombieri–Lang alone; A–S say nothing about this. |
| G1-20-4 (16 curves over `Q(i)`, `E(Q(i)) = Z/2 × Z/4`, 8 points each, all nodes) | Prop 3.3 + Remark 3.5 | already credited in NOVELTY.md (earlier than M3-10). Remark 3.5 says the `Q(i)`-points form the `Aut`-orbit of the square `[0, 1, −1; −1, 0, 1; 1, −1, 0]`, "contained in `Z_3`"; that square is, up to `D_4`, the square of their node `p_3` (§1.3), so their statement and our "all nodes" agree (my check by inspection, not computed). |
| G1-20-2 (`Z`, the double cover branched at the 256 nodes) | nothing on even sets of nodes | not found in A–S |
| π₁^orb of order 2^15, covers no-go (MS §1) | Theorem 2 (`π_1(Ṽ) = 1`) and the "ramified along `V ∖ U`" remark only | ours different and more specific; A–S is prior art for `π_1 = 1` and for the remark that étale input must be ramified. Caution: A–S's suggested covers are ramified along `Z` (the 176 curves), a class **not** covered by MS's "étale in codimension one" no-go (see Part B). |
| Brauer–Manin classes constant (MS §7) | proposed as programme only | not found in A–S |
| Theorem D, pairing conjecture, Lemma F, Demjanenko–Manin closures | nothing (no fibration by edge ratio, no counting) | not found in A–S |
| partner map = mirror symmetry (MS §12.4) | Theorem 1: all geometric automorphisms are sign changes and `D_4` | consistent; A–S's Theorem 1 is the natural citation for "the partner map is an element of the known group" |

**Verdict on A1.** Auel–Singer v1 (the only version) **does not classify** curves of genus 0 or 1, states **no
conditional Bombieri–Lang theorem**, and has **no density or counting result**. Its overlap with our claims is the list
of known low-genus curves (16 genus-1 curves, 128 conics, no lines), the invariants, `π_1 = 1`, the automorphism group,
and the remark that Bombieri–Lang would give an open set free of points. Earlier reviewers' summary ("the only curves
of genus 1 in §3 are the 16 centre-zero curves; no conditional finiteness statement") is confirmed for the whole paper;
the last 30,000 characters (§4 magic surfaces, §5 Picard lattice, Appendix A) add nothing on genus ≤ 1 beyond Prop A.1
and Remark A.2.

---

## Part A2. Low-genus curves on such surfaces, and the Lang–Vojta consequence

| source | what it proves (paraphrase) | method | distance from G1E |
|---|---|---|---|
| **Stoll–Testa**, *Curves on the surface of cuboids*, arXiv:1009.0388v3 (24 Sep 2026; DOI 10.1090/mcom/4238; earlier titled "The surface parametrizing cuboids"); v3 read through a page reader | Pic of the resolution with Galois action (§3; Cor 3.5: every curve has even degree); 28 fibrations in genus-5 curves (§5); K3 quotient (§6, Lemmas 6.4–6.5); **Thm 7.1–7.3, Cor 7.4**: the 140 known curves `G` are exactly the integral curves with `C·K ≤ 6`; **Question 7.5**: are all curves of geometric genus ≤ 1 in `G`? (open); **Lemma 7.6**: rational `C·E ≥ 6`, genus 1 `C·E ≥ 2`; **Lemma 7.7**: non-conic rational `C·E ≥ 8` (recovering GFU), genus 1 `C·E ≥ 4`; unnumbered remark in §7: a positive answer to 7.5 plus Bombieri–Lang gives finitely many rational cuboids up to scaling; Faltings and Bogomolov do not apply | Picard lattice, degree classification by projections and K3 quotient; intersection bounds with the exceptional divisor from the node-branched double cover `Y` (product of genus-5 curves, §4) | The cuboid analogue of G1E is **open** (Question 7.5). Their degree classification (`C·K ≤ 6`) is a bounded-degree result; G1E has no degree bound. The cuboid analogue of C1 is their §7 remark (already cited in NOVELTY.md for C1; the number to cite is **Question 7.5** of v3). |
| **Bruin–Thomas–Várilly-Alvarado**, ANT 16 (2022), arXiv:1912.08908 (already in the repository) | Thm 1.5: `V` algebraically quasi-hyperbolic; Thm 1.2 (cuboids): rational curves other than the 32 conics pass through ≥ 7 nodes spanning `P^6` (as cited by Stoll–Testa v3) | Bogomolov: count of sections of `S^m Ω` via Riemann–Roch plus node contributions (Wahl), 256 > 217 nodes | finiteness, no list; G1E gives the list. Prior art for "finitely many"; nothing on the list. |
| **García-Fritz–Urzúa**, *Families of explicit quasi-hyperbolic and hyperbolic surfaces*, arXiv:1804.07671 (Math. Z. 296 (2020) per the repository; PDF read through a page reader) | Thm 1.1: towers `X_n` of cyclic covers of `P^1 × P^1` (degree `m`) hyperbolic for `m > 2`; Thm 1.2 (cuboids): every curve of genus ≤ 1 meets ≥ 2 of the 48 nodes, `deg C ≤ 4g + 44` if smooth at the nodes, non-exceptional rational curves outside `x_0x_1x_2x_3 = 0` have `C·E ≥ 8`; Thm 1.3: a hypersurface cover of `P^2` branched on `d > 4m` lines tangent to a conic has no genus ≤ 1 curves except the obvious ones; Thm 5.1: general criterion (genus ≤ 1 curves lie over `ω`-integral curves) | Vojta's method: one twisted symmetric differential `ω` (e.g. `dx² − y dx dy + x dy²` for lines tangent to a conic), negativity forces `ω`-integrality, then solve `ω = 0` | Hypotheses exclude us: Remark 2.7 (as read) says the argument **fails for `m = 2`**, and §4–5 need the branch divisor **simple normal crossings (no triple points)**. `V` has `m = 2` and 8 triple points. So their complete classifications do not reach `V`; G1E's tensors are untwisted and regular, and the classification step (rank locus over a generic line, Newton polygons, a mod-p gcd) is different (G1E §11 already says this). |
| **García-Fritz**, *Quadratic sequences of powers and Mohanty's conjecture*, arXiv:1610.05340, IJNT (DOI 10.1142/S1793042118500306); thesis, Queen's 2015 (abstract read) | unconditionally finds all curves of genus 0, 1 on the surfaces attached to sequences of `k`-th powers with constant second differences; under Bombieri–Lang, an absolute bound on the length of non-trivial sequences; function-field analogues unconditional | Vojta's method generalised | Same family of methods; their surfaces' branch lines are tangent to a conic (the dual points lie on a conic), ours are the 3×3 grid (no conic through the nine dual points), so Vojta's specific `ω` is unavailable to us. The **shape of the conditional theorem** ("all genus ≤ 1 curves found unconditionally + Bombieri–Lang ⇒ finiteness") is exactly C1's shape: C1 is an instance of a known template (Vojta 2000; García-Fritz 2016–18; Stoll–Testa §7). |
| **Vojta**, *Diagonal quadratic forms and Hilbert's tenth problem* (Contemp. Math. 270, 2000; not opened, as described by García-Fritz and Wikipedia) | finds all curves of genus 0, 1 on Büchi's surfaces; Büchi's problem follows from Bombieri–Lang for surfaces | one symmetric differential, Bogomolov's idea | template of C1; method differs from G1E as above |
| **Freitag–Salvati Manni**, Michigan Math. J. 65 (2016), arXiv:1303.6495 (abstract; Thm 3.1 as cited by Stoll–Testa v3) | the cuboid surface is modular (theta functions); degree bounds in terms of genus; unibranch rational curves have degree ≤ 176 | modular embedding (Siegel modular variety), hyperbolicity of the ambient | needs a modular/uniformised structure; `MS.md` §3 shows `V` has none compatible with its nodes. Not applicable. |
| **Miyaoka** (Publ. RIMS 44 (2008)), **Lu–Miyaoka** (Math. Res. Lett. 2 (1995); Amer. J. Math. 119 (1997)) (from memory, except Miyaoka's Remark G as already used by G1-B) | degree bounds `K·C ≤ f(g, c_1², c_2)` for curves of geometric genus `g` on minimal surfaces of general type (Lu–Miyaoka; Miyaoka's orbibundle inequality for the effective Bogomolov–McQuillan statement) | orbifold Bogomolov–Miyaoka–Yau | used by G1-B and G2 Q2 (`d ≤ 152`, `d ≤ 292`); G1E needs no degree bound. Bogomolov's original finiteness needs `c_1² > c_2`, false for `Ṽ` (576 < 768); BTVA get around it with nodes. |
| **Pasten** (Büchi's problem in function fields and higher powers; searched, not opened) | function-field and higher-power analogues of Büchi | Nevanlinna/abc-type and Vojta's method in function fields | not about curves on our surface; nothing to compare |
| **Xiao**, arXiv:2412.16740v3 (7 Jun 2025, unrefereed; abstract only) | claims: five integer squares with second differences 2 (three consecutive) are consecutive squares — finishing Büchi's undecidability argument | not stated in abstract | about **integer** points on an affine variety; the magic-square problem is about rational points of a projective surface; no transfer. Recorded because it is a recent "squares with linear relations" result. |
| **Jarossay–Saettone–Svoray**, *On the fundamental groups of the surface parametrizing cuboids*, arXiv:2310.12710 (v2 Sep 2024; abstract) | the cuboid surface and its resolution are simply connected; the fundamental group of the surface **minus the divisor of degenerate cuboids** is non-abelian; motivated by Chabauty–Kim | topology | the cuboid analogue of MS's π₁ computations, and of Auel–Singer's suggestion (covers of `U` ramified along `Z`). For `V`, `π_1(V ∖ Z)` is not computed anywhere I found. See Part B. |
| **Horie–Yamauchi**, *The L-function of the surface parametrizing cuboids*, arXiv:2512.22520 (v3 24 Mar 2026; abstract) | the L-function of the cuboid surface; `Pic` over `Q̄` as a Galois module | modular forms of weight 2, 3 | analogue of what is missing for `V` (Auel–Singer's Remark 4.10 asks for this kind of modularity for the magic K3s); not about curves |

**Status for G1E.** In the sources read, the closest unconditional classifications of all curves of genus ≤ 1 on a
surface of general type are Vojta's (Büchi), García-Fritz's (power sequences), García-Fritz–Urzúa's (hypersurface
covers branched on lines tangent to a conic, Thm 1.3). None covers `V` (double covers, triple points, grid
arrangement). For the cuboid surface, the analogous classification is open (Stoll–Testa v3, Question 7.5).
**Not found in the sources read:** a classification of curves of genus ≤ 1 on `Ṽ`, or a classification of genus ≤ 1
curves on a `(Z/2)^n`-cover of `P^2` branched on a line arrangement with triple points; the device "rank locus over
the generic line of a pencil + Newton-polygon lower bounds + one modular gcd upper bound". The method family
(symmetric differentials → differential condition on curves of genus ≤ 1 → list) is prior art (Bogomolov 1977,
Vojta 2000, García-Fritz, GFU, BTVA), and G1E is an instance of it.

---

## Part A3. Magic squares of squares specifically

| source | content relevant to our claims | relation |
|---|---|---|
| LaBar, Coll. Math. J. 15 (1984); Gardner, Quantum (1996); Boyer, Math. Intelligencer 27 (2005) and multimagie.com | statement of the problem, prizes, history (as cited by Auel–Singer's introduction; not opened in this session) | no density, no geometry |
| Robertson, Math. Mag. 69 (1996) (not opened; via Wikipedia, Auel–Singer §3, Cilleruelo–Granville §8) | equivalence with three 3-term progressions of squares with common difference and middle terms in progression; congruent-number curve | already in the Lean library as reformulations |
| **Cilleruelo–Granville**, arXiv:math/0608109 (v1, 3 Aug 2006; §8, read through a page reader) | a 3×3 magic square is the same as a 3×3 generalised arithmetic progression (`{z + iu + jv}`), credited to Robertson; 3×3 GAPs of squares ↔ triples of points on `E_Δ: ΔY² = X³ − X` with `x(2P_i)` in progression, forcing rank `E_Δ ≥ 2` (citing Bremner–Silverman–Tzanakis); existence "remain[s] open" | this is the cleanest published form of the "rank two necessary" statement already credited to Kepler71/rheard in REFERENCES.md; **add Cilleruelo–Granville §8 and Bremner–Silverman–Tzanakis** next to those rows if not there. No counting for 3×3 GAPs. |
| Bremner, Acta Arith. 88 (1999), 99 (2001) (in the repository) | K3 surfaces for six squares; the seven-square example; centre-zero family over `Q(i, √(q³ − q))` | already cited (G1-20-4, M3-12c) |
| **Rome–Yamagishi**, *On the existence of magic squares of powers*, Res. Number Theory 11 (2025), no. 4, paper 91 (DOI 10.1007/s40993-025-00671-5), arXiv:2406.09364v2 (abstract + snippets) | `n × n` magic squares of `d`-th powers for `n ≥ n_0(d)`, squares for `n ≥ 4`, by the circle method; the 3×3 case untouched; Flores (arXiv:2406.08161) applied the circle method one day earlier (their Remark 1.4) | REFERENCES.md should carry the journal reference and Flores if missing; nothing about 3×3 density |
| Auel–Singer (Part A1) | no density, no counting | — |
| Hill, arXiv:2510.08286 (claimed proof; the repository has `HILL_NOTE.md`) | — | unchanged |
| new since the last search, titles/abstracts only: arXiv:2605.04106 "Quantum algorithms for magic square Diophantine equations" (2026; finite bounds for restricted systems with prime-power entries); arXiv:2608.15318 "A proper Euler magic matrix of order 6" (2026); arXiv:2604.09753 (prescribed primes in 3×3 magic squares of primes, 2026); arXiv:2602.03251 González-Jiménez, squares in AP over quadratic extensions (Feb 2026) | none touches the 3×3 surface's geometry, density, or curves | no overlap |
| Zenodo / GitHub | Zenodo search returned only constructions of large magic squares (no 3×3 squares-of-squares geometry); GitHub: the repository's earlier sweep (40 repositories, NOVELTY.md M3-12) not repeated; Auel–Singer's code repository could not be read (GitHub API refused access from this session) | — |

**Density and counting.** No density or counting result for 3×3 magic squares of squares (or for their edge ratios,
centres, or any parameter) was found in the sources read. Theorem D (`O(X²/√log X)` edge ratios) is therefore not
contradicted or anticipated in the magic-square literature, **but it is anticipated in the general literature**: it is
the bound of **Loughran–Smeets, *Fibrations with few rational points*, arXiv:1511.08027 (v2 29 Aug 2016; GAFA 26
(2016) per MS.md), Theorem 1.2** (as read on ar5iv: for `X` smooth proper over a number field, `π: X → P^n` dominant
with geometrically integral generic fibre, the number of `x ∈ P^n(k)` of height ≤ `B` with everywhere locally soluble
fibre is `≪ B^{n+1}/(log B)^{Δ(π)}`, with `Δ(π) = Σ_D (1 − δ_D(π))`, `δ_D` the proportion of a Galois group of the fibre
over `D` fixing a multiplicity-one component). With `MS.md` §8.3's computation `Δ = 1/2` for the ratio fibration
(fibre over `x² + 1 = 0`: `2C′` + 32 exceptional curves over `Q(ζ8)`), Loughran–Smeets gives exactly Theorem D (even
for everywhere-locally-soluble ratios, which is stronger). MS.md says this in §8.3, but §8.2 presents Theorem D as
"proved given L5 and a standard sieve bound" with "not found" novelty. **Wording to change:** Theorem D is a special
case of Loughran–Smeets Thm 1.2 (given `Δ = 1/2`), and its sieve proof is a direct re-derivation via the known law L5
(Rabern Thm 1.4, Woll Cor 4.3, as the repository already traces). For the double fibre, the right modern frame is
**Browning–Lyczak–Smeets, *Paucity of rational points on fibrations with multiple fibres*, Algebra Number Theory
19:10 (2025), 2049–, arXiv:2310.01135** (abstract only: log geometry / Campana multiplicity orbifolds on the base,
conjectures refining Loughran–Smeets; whether their bounds improve on `Δ = 1/2` here was not determined). Loughran–
Smeets Conj. 1.6 (sharpness) assumes every fibre over a codimension-one point has a multiplicity-one component; ours
does (the exceptional curves), so the conjectured matching lower bound applies to *local* solubility; MS's §8.3
caveat stands. Park–Sofos (arXiv:2507.08173, weak form of the LS conjecture via large deviations; abstract) is the
right citation for the lower-bound side.

**Census bounds.** No published or preprint computational bound beyond those already in NOVELTY.md (MagicNumbers to
centre root 10^15; uwe-schwarz scans) was found; a reader's comment on plus.maths.org claims a search to magic sum
1.2·10^13 (unverified; not citable).

---

## Part A4. Fibre arithmetic

| item | literature found | relation to ours |
|---|---|---|
| Jacobian decomposition of `(Z/2)^n`-covers of `P^1` (Kani–Rosen) | Kani–Rosen, Math. Ann. 284 (1989) (idempotent relations; cited in 1702.00484 and 1310.7241, not opened); Carvacho–Hidalgo–Quispe, *Jacobian variety of generalized Fermat curves*, Q. J. Math. 67 (2016) (as cited); Hidalgo, arXiv:1507.07822 (curves of genus `1 + 2^{s−2}(s − 2)` with Jacobian isogenous to a product of `s`-many prescribed elliptic curves — the same genus formula as Kepler71's `1 + 2^{k−1}(k − 2)`); González-Jiménez–Xarles (five squares in AP, arXiv:0909.1663; Rudin's conjecture, LMS JCM 17 (2014)), González-Jiménez arXiv:1311.5759 (genus-5 diagonal curves, covering + elliptic Chabauty), Stoll arXiv:1711.00500 (diagonal genus 5) | `J(C) ~ ∏_{\|T\|≥2} J(C_T)` for the genus-49 edge-ratio curve (`LEMMA_F_NOTE.md` §3) is the standard Kani–Rosen / character decomposition (the note itself says so). Not new. |
| further splitting by `t ↦ −t`, `t ↦ 1/t` | **Cassels–Flynn** (1996, ch. 14; from memory, as cited by Kulesz–Matera–Schost): a genus-2 curve with a degree-2 map to an elliptic curve has a model `y² = x⁶ + αx⁴ + βx² + 1`; **Kulesz–Matera–Schost**, *Uniform bounds on the number of rational points of a family of curves of genus 2* (preprint, author's page; Theorems 2–5): `y² = x⁶ + Tx⁴ + Tx² + 1` has two independent maps `(x², y)`, `(1/x², y/x³)` to one elliptic curve `E_T`; Demjanenko–Manin (Kulesz's simplified version) gives the points for all `t` in the rank-1 set with a fixed generator, and a uniform bound | **Lemma F's mechanism is this one**: an even, palindromic sextic (our genus-2 pieces `C_T`, `\|T\| = 3`, with `σ` and `τ`) has `J ~ E × E` and two independent maps to one `E`; "for odd `\|T\|` the two quotients are exchanged" is the Cassels–Flynn/KMS phenomenon. The specific bookkeeping (39 atoms, 20 isotypic classes, genus-1 multiplicities 4/2/2/1/1 on the edge-ratio curve) was **not found in the sources read**; it is an elementary orbit count once the group `G = ⟨A, σ, τ⟩` (order 128) is written down. Cite Cassels–Flynn ch. 14 and KMS for the mechanism. |
| Demjanenko–Manin on families | Kulesz, *Application de la méthode de Dem'janenko–Manin à certaines familles de courbes de genre 2 et 3*, J. Number Theory 76 (1999), 130–146; Girard–Kulesz, LMS J. Comput. Math. 8 (2005), 267–300 (genus 3 via DM); Kulesz–Matera–Schost (above); Gaudry–Kulesz–Matera–Schost (WAIT'01 / author's page: a two-parameter family `C_{a,b}` with two maps to `E_{a,b}`, uniform bound for rank-1 members modulo Lang's height conjecture); **Checcoli–Veneziano–Viada**, Forum Math. Sigma 7 (2019) e31, arXiv:1602.04097, with Stoll's appendix comparing with DM (already in REFERENCES.md as "Theorem A") | the repository's DM closures of census rows (and the per-family uniform routes R17-4/R17-5, M2-U) are instances of this programme: same method, our curves. **Not found in the sources read:** DM applied to magic-square edge-ratio curves. The uniform-in-family structure (rank-1 specialisation + fixed height bounds) is KMS/GKMS's; cite them for R17-4/R17-5. |
| the pairing statement `m² + n² ∈ {□, 2□}` | nothing found (MathPages kmath417, Woll arXiv:1809.03067 (withdrawn v2, v3 Nov 2018), Wikipedia, Cain arXiv:1908.03236 searched/seen) | not found in the sources read |
| Lemma F (multiplicities forced by `t ↦ −t`, `t ↦ 1/t`, deck group) | see row 2 | mechanism known; the table for this curve not found |
| side note on REFERENCES/PRIOR_ART | `z47/rp/xexc_prior_art/PRIOR_ART.md` line 367 still attributes arXiv:1602.04097 to "Creutz–Viray–Voloch"; REFERENCES.md corrected it in run 13 | fix the old file if it is ever cited |

---

## Part B. What blocks going further, and whether any known method gets past it

**The conductor's view, restated.** A proof that `U(Q) = ∅` needs at least non-density of `V(Q)` (Bombieri–Lang for
`Ṽ`); `Ṽ` is of general type, simply connected, `q = 0`, `c_1² = 576 < c_2 = 768`; the unconditional tools are blocked
(étale covers and Faltings: `π_1` small, `q = 0`; Brauer–Manin: classes constant) or work one edge-ratio fibre at a
time. **Verdict after the search: confirmed, with four refinements (B.1 (c), (d), B.2, B.3 below).** In the sources
read, every unconditional non-density theorem for rational points on a surface of general type over a number field
goes through (after a finite étale cover and Chevalley–Weil) a morphism to a curve of genus ≥ 2 or a morphism to an
abelian variety whose image is not a translate of an abelian subvariety (Faltings 1991/1994). Stoll–Testa v3 §7 say
exactly this for the (also simply connected) cuboid surface; Bauer–Stoll (primary Burniat surfaces, arXiv:1502.07329,
DOI 10.1002/mana.201600282, journal inferred from the DOI as Math. Nachr.; abstract) is the model of the method when an étale cover into a product of
elliptic curves *exists*; Xie's 2026 survey (arXiv:2607.02165, abstract) reports progress only over function fields.
**Not found in the sources read: any unconditional non-density result for a surface of general type with finite
étale fundamental group and `q = 0`.**

### B.1 Unconditional non-density tools, one by one

(a) **Faltings (curves; subvarieties of abelian varieties), via étale covers.** Hypotheses: a finite étale cover
`W → X` (so finitely many twists cover `X(k)`, Chevalley–Weil) and a non-constant map `W → C`, `g(C) ≥ 2`, or
`W → A` with image not a translate of an abelian subvariety (e.g. `q(W) ≥ 3` and `W` of maximal Albanese dimension).
For `Ṽ`: `π_1 = 1` (Auel–Singer Thm 2), so `W = Ṽ`, and `q = 0`; for `V° = V ∖ nodes`, `π_1(V°) = (Z/2)^7` and the
maximal quasi-étale cover `Y_max` has `q = 0` (MS §1, computed). **Blocked**, as stated.

(b) **Faltings after a ramified cover.** If `W → V` is ramified along a curve `B` (Auel–Singer's suggestion: covers of
`U` ramified along `Z`; the cuboid analogue: Jarossay–Saettone–Svoray show `π_1` of the cuboid surface minus its
degenerate divisor is non-abelian), `W` may well have `q(W) > 0`. But a rational point of `V` lifts to the twist
`W^σ` with `σ` read off the primes at which the point meets `B` modulo `p`; for rational (not `S`-integral) points
those primes are unbounded, so infinitely many twists are needed and per-twist finiteness gives nothing uniform.
**Would help only for `S`-integral points of `V ∖ B`.** (This is the Kepler71 note's remark and MS §1's mechanism; MS
§5's "twists `X_exc^(δ)`" are the quasi-étale case.) *Refinement (c):* MS's covers no-go is stated for covers étale in
codimension one; it should say explicitly that covers ramified along curves are a different class, excluded for the
reason just given, not by the `π_1^orb` computation.

(d) **Lawrence–Venkatesh** (Invent. Math. 221 (2020), from memory). Hypotheses: a smooth proper family over the base,
with good reduction outside `S` at the points counted and big monodromy. For rational points of a proper base the
family must be smooth proper over the whole base; its geometric monodromy then factors through `π_1` of the base. For
`Ṽ` that group is trivial; for `V°` it is `(Z/2)^7` (finite); families over smaller opens (e.g. `V ∖ Z`) need
integrality. *Refinement:* this is a cleaner reason than MS §5's (bad reduction of the natural families): **no family
over `Ṽ` or `V°` can have big monodromy.** Blocked. The genus-49 ratio fibres carry families with big monodromy
over the ratio line `P^1` minus the bad ratios, but rational points of `V` give rational, not integral, points of
that base.

(e) **Corvaja–Zannier (Ann. of Math. 160 (2004)), Levin (Ann. of Math. 170 (2009)), Subspace theorem** (from memory;
the Kepler71 note checked their hypotheses). All are about `S`-integral points on `X ∖ D` with `D` having enough
ample components in general position. `V(Q)` are rational points of a projective surface; in `P^2` they are the
Darmon points of the orbifold `(P^2, ½A)` (each cell form `c·□`, `c ∈ {±1, ±2}`), not integral points of
`P^2 ∖ A`. The only "integral" inputs available are local laws (centre primes `≡ 1 mod 4`, L5, the law at 3), which
are congruence conditions, not finiteness of primes. Finiteness for `S`-unit centre or cells is known (Kepler71;
`PRIOR_ART.md` §5). Blocked for the full problem.

(f) **Campana/Darmon orbifold Mordell** in dimension 2: open, and no weaker than Bombieri–Lang for `V` (MS §5).

(g) **Javanpeykar and coauthors** (arithmetic hyperbolicity, persistence, Shafarevich for complete intersections;
from memory) and **Xie–Yuan / Gao** (geometric Bombieri–Lang over function fields, arXiv:2607.02165 abstract): either
function-field results, results about integral points, or statements conditional on arithmetic hyperbolicity.
Nothing applicable over `Q` was found.

(h) **Uniform Mordell** (Dimitrov–Gao–Habegger, Ann. of Math. 194 (2021), and their pencil paper arXiv:1904.07268
(IMRN); Kühne arXiv:2101.10272; from memory except the pencil abstract): `#C_x(Q) ≤ c(g)^{1 + rk J(C_x)(Q)}` on each
genus-49 ratio fibre. This bounds points per fibre; non-density of `V(Q)` is the statement that only finitely many
fibres carry non-degenerate points, which per-fibre bounds do not touch. **Caporaso–Harris–Mazur** (JAMS 10 (1997)):
conditional on Bombieri–Lang (for fibred powers). Neither helps.

(i) **Brauer–Manin / descent.** `V(Q) ≠ ∅` (256 trivial points), so `V(A)^{Br} ≠ ∅`; the question is only about the
open `U`, and for rational points Harari's formal lemma makes classes ramified along `Z` useless (from memory). MS §7:
the algebraic classes from the 400 known curves vanish on all local points; descent by quasi-étale torsors subsumes
them. Transcendental classes (`p_g = 111`, so `Br(Ṽ_Q̄)` has large transcendental part; candidates by pull-back from
the magic K3 surfaces of Picard rank 19–20) were not examined anywhere; they would still face `V(Q) ≠ ∅`, i.e. they
can only act fibre by fibre (Stoll 2007, Thm 8.6, for each ratio curve) or through a fibration method. Blocked for
uniform emptiness.

### B.2 Counting

- **Loughran–Smeets Thm 1.2** gives Theorem D exactly (Part A3), and their Conj. 1.6 (sharpness) says local methods
  cannot do better for *local* solubility of the ratio fibres. **Browning–Lyczak–Smeets** (ANT 19 (2025)) is the
  refinement for multiple fibres (not read beyond the abstract).
- **Determinant method.** Salberger (2023, "Counting rational points on projective varieties", Thm as quoted in
  arXiv:2605.06974 and arXiv:2603.23334): for a geometrically integral surface `S ⊂ P^n` of degree `d`, the points of
  height ≤ `B` off curves of degree ≤ `e − 1` number `≪ B^{3/√d + ε} + B^{3/(2√d) + 2/e + ε}`. With `d = 64`: **`≪ B^{3/8+ε}`**
  points of `V` with all roots `≤ B` off curves of degree `< e` (`e ≥ 11`). By G1E the curves of genus ≤ 1 contribute
  nothing to `U`; curves of genus ≥ 2 and small degree could still move in families (the ratio fibres do), so turning
  this into a clean statement about `U` needs a list of low-degree curves (G2's lane). Not found for `V` in the
  sources read; it is a paucity bound, never emptiness, and it does not bound edge ratios (a ratio of height `X` can
  come from points of any height).
- **Selmer statistics in the elliptic factors.** The factors `E_{m,n}: y² = x(x + m²)(x + n²)` have torsion
  `⊇ Z/2 × Z/4`. In families with a rational 2-torsion point the average 2-Selmer size is **unbounded**
  (Klagsbrun–Lemke Oliver, arXiv:1406.6745, abstract; Chan–Hanselman–Li, ANTS XIII (2019), for `Z/2 × Z/8`;
  arXiv:2512.16120 for `Y_1(M,N)` of genus 0; abstracts), and our family is a thin one-parameter family, not a
  quadratic-twist family, so Smith-type 2^∞-Selmer control (Goldfeld for twist families) does not apply as is. No
  "100% of ratios have a rank-0 factor" statement is in reach; this is consistent with the census needing deeper
  descents at many rows.
- **Thin-set large sieve** (Serre; Cohen) bounds points of `P^2` where the nine forms are squares by `≪ H^{5/2} log H`,
  far worse than the determinant method. No gain.

### B.3 The two open census rows

**(11165, 7548).** `E_08`: torsion `Z/2 × Z/4`, rank 0 or 2 (`Sel²` rank 6; Cassels–Tate on `Sel²/E[2]` rank 2;
`Sha[4] ⊇ (Z/2)²`). A rank-0 certificate closes the row (MS §15). `E_0L`: rank 3–5, four maps; DM needs rank ≤ 3
certified.
- **Fisher, "Higher descents on an elliptic curve with a rational 2-torsion point", Math. Comp. 86 (2017), 2493–2518,
  arXiv:1509.03234**: for full rational 2-torsion, an 8-descent "practical for elliptic curves E/Q with large
  discriminant"; Magma's `TwoPowerIsogenyDescentRankBound` implements 2-power-isogeny descents (it was run on `E_0L`
  (bound 5) and on other rows, **not on `E_08` at this row**, per MS §15–16). First thing to run: that function on
  `E_08`; if it returns 0, the row closes. If 2: search for points on the 4-/8-coverings to prove rank 2, then the
  row rests on `E_0L`.
- 4-descent (Merriman–Siksek–Smart, Acta Arith. 77 (1996); Fisher, ANTS VIII, LNCS 5011 (2008)) and the Cassels–Tate
  pairing on `Sel²` / `Sel⁴` (Cassels; Fisher, Res. Number Theory 8 (2022) "On binary quartics and the Cassels–Tate
  pairing"; Donnelly's algorithms) — the same information by another route; for `E_0L` the 2-power isogeny bound (5)
  equals the 2-descent bound, so `Sha[4]`-level information is needed.
- Analytic rank (`L(E,1) ≠ 0` ⇒ rank 0 by Kolyvagin): unconditional, but the conductor of `E_08` here is a product of
  the primes of `mn(m² − n²)(m² + n²)`-type factors, likely far beyond what `lfun` handles; not recommended.
- Elliptic Chabauty (Bruin, "Chabauty methods using elliptic curves", J. reine angew. Math. 562 (2003), from memory; Flynn–Wetherell): needs an elliptic curve over a number field `K` of rank
  `< [K:Q]` covering a quotient; possible for the genus-1 quotients over `Q(i)` (the quadratics `F_0`, `F_8` split
  there), but the ranks over `Q(i)` are sums of ranks of `E` and its `−1` twist, likely ≥ 2. Medium effort, uncertain.

**(13899, 1180).** Every elliptic class has certified rank ≥ its number of maps; the decisive object is the non-split
genus-2 class `J = J(y² = 2(t² + 1)F_0F_L)` (four maps), whose rank bound exhausted the online calculator.
- **Richelot (2,2)-isogeny descent** (Flynn, "Descent via isogeny in genus 2", Acta Arith. 66 (1994), from memory):
  the sextic is a product of three rational quadratics, exactly the Richelot shape, so `J` has a rational
  (2,2)-isogeny and the isogeny Selmer groups need only quadratic fields, not the degree-6 class groups of a full
  2-descent. Not mentioned in MS; probably the cheapest rank bound. (Implementation status in Magma not checked.)
- Full 2-descent (Stoll, Acta Arith. 98 (2001), from memory; Magma `RankBound`) on a machine with memory; note that Magma's class
  groups are GRH-conditional unless proven; Cassels–Tate on `Sel²(J)` (Fisher–Yan, arXiv:2306.06011; Yan,
  arXiv:2109.08258 for rational 2-torsion) to sharpen.
- Then: **rank ≤ 1** ⇒ Chabauty–Coleman + Mordell–Weil sieve (Bruin–Stoll, LMS JCM 13 (2010); Magma `Chabauty`),
  standard; **rank 2–3** ⇒ the four-map Demjanenko–Manin (MS: needs rank ≤ 3 if `End J = Z`; algorithm written, not
  implemented; Girard–Kulesz did the height step for genus-3 families); **quadratic Chabauty** for genus 2, rank 2
  needs `rk NS(J) ≥ 2` (Balakrishnan–Dogra, Duke 167 (2018), criterion `r < g + ρ − 1`, from memory), i.e. real
  multiplication, which a non-split class with `End = Z` lacks; check `End J` first (cheap). **Rank ≥ 4** ⇒ nothing
  known on this quotient; one would need another factor of `J(C)` of rank below its dimension (genus-3/4 pieces'
  non-elliptic parts, ranks unknown).
- Two-cover descent (Bruin–Stoll, Math. Comp. 78 (2009)) alone cannot prove emptiness (the curve has the degenerate
  points), but its fake-Selmer set feeds the sieve.

### B.4 Is any known method a way past the wall?

No unconditional method in the sources read proves non-density (let alone emptiness of `U(Q)`) for a simply
connected surface of general type with `q = 0`, and each candidate fails on `Ṽ` for a concrete, checkable reason
(B.1). The ways forward that the literature supports are therefore (i) **per-ratio arithmetic** with standard
tools (B.3), which can finish the census but never the problem; (ii) **making the low-genus side complete** (G1E for
genus ≤ 1; G2 toward genus 2), which turns C1 into "Bombieri–Lang ⇒ finiteness" with an explicit exceptional set,
the shape Vojta, García-Fritz and Stoll–Testa reach for their surfaces; (iii) a **uniform descent statement** (the
pairing conjecture: which twists `δ` of the quasi-étale covers carry points). For (iii) nothing in the literature fits:
the Kummer-variety Hasse-principle results (Harpaz–Skorobogatov) prove existence and need an abelian variety; Smith's
2^∞-Selmer methods need a quadratic-twist family; Loughran–Smeets caps local methods at `(log X)^{−1/2}`. If any
idea is closest, it is a **reciprocity law for the twist classes `δ = sqf(m² + n²)` at primes `≡ 1 mod 8`**, i.e. a
statement of Rédei/Smith type about 4- and 8-ranks in this specific family; no source was found that does this for a
non-twist family.

### B.5 Table

| method | would it help here? | what it would need | effort | refs |
|---|---|---|---|---|
| Faltings via étale covers / Albanese | no | an étale cover with `q > 0` or a map to a curve of genus ≥ 2; `π_1(Ṽ) = 1`, `q = 0` | — | Faltings 1991, 1994; Auel–Singer Thm 2; MS §1 |
| Faltings via covers ramified along curves (`Z`) | only for `S`-integral points | bounded twists (integrality), absent for rational points | — | Auel–Singer intro; Jarossay–Saettone–Svoray arXiv:2310.12710 (cuboid analogue) |
| Lawrence–Venkatesh | no | a family over `Ṽ`/`V°` with big monodromy; monodromy factors through `π_1`, trivial / `(Z/2)^7` | — | Lawrence–Venkatesh 2020 (from memory) |
| Corvaja–Zannier, Levin, Subspace | no (integral points only) | integrality w.r.t. ≥ 4–5 ample boundary components | — | CZ 2004, Levin 2009 (from memory); Kepler71 note |
| Campana/Darmon orbifold Mordell (dim 2) | no (open) | the conjecture itself | — | MS §5 |
| Uniform Mordell (DGH, Kühne), CHM | no | it bounds points per fibre, not the number of fibres with points; CHM is conditional | — | arXiv:1904.07268; CHM 1997 |
| Brauer–Manin (algebraic) | no | non-constant classes; MS §7: constant on local points | — | MS §7; Harari (formal lemma) |
| Brauer–Manin (transcendental), per fibre | unknown, fibre by fibre only | Galois-invariant transcendental classes on `Ṽ` (from magic K3s?) | high | Auel–Singer §4.2 (K3s); Stoll 2007 Thm 8.6 |
| Loughran–Smeets / BLS sieve | already gives Theorem D; no better locally | global input | done | arXiv:1511.08027 Thm 1.2; ANT 19 (2025) |
| Determinant method (Salberger) | paucity only: `≪ B^{3/8+ε}` off low-degree curves | a list of low-degree curves of genus ≥ 2 to remove | low (a citation + G2's list) | Salberger 2023 (as quoted in arXiv:2605.06974) |
| Selmer averages (Bhargava-type, Smith) | no | a twist family or bounded average Selmer; ours is a thin 2-torsion family with unbounded averages | — | arXiv:1406.6745; Chan–Hanselman–Li 2019; arXiv:2512.16120 |
| 2-power isogeny descent / 8-descent (Fisher) on `E_08` at (11165, 7548) | **yes, likely decisive** | Magma `TwoPowerIsogenyDescentRankBound(E_08)`; rank 0 closes the row | low | Fisher, Math. Comp. 86 (2017) |
| 4-descent + Cassels–Tate on `Sel⁴` for `E_0L` (11165, 7548) | yes if `E_08` has rank 2 | certify rank 3, then four-map DM | medium | MSS 1996; Fisher 2008, 2022 |
| Richelot isogeny descent on `J(y² = 2(t²+1)F_0F_L)` (13899, 1180) | yes, cheapest rank bound | three rational quadratic factors (present) | low–medium | Flynn 1994 (from memory) |
| 2-descent + Cassels–Tate on genus-2 `Sel²` | yes | memory; GRH caveat for class groups | medium | Stoll 2001; Fisher–Yan arXiv:2306.06011 |
| Chabauty–Coleman + MW sieve (genus 2) | yes if rank ≤ 1 | generators of `J(Q)` | low–medium | Bruin–Stoll 2009, 2010 |
| four-map Demjanenko–Manin (genus 2) | yes if rank 2–3 and `End J = Z` | explicit heights on the genus-2 Jacobian | high | Kulesz 1999; Girard–Kulesz 2005; KMS; MS §16.4 |
| quadratic Chabauty (genus 2, rank 2) | only if `J` has RM (`ρ ≥ 2`) | `End J` check; QCMod code | medium–high | Balakrishnan–Dogra 2018 (from memory) |
| elliptic Chabauty over `Q(i)` | uncertain | an elliptic quotient over `K` with rank `< [K:Q]` | medium | Bruin, Crelle 562 (2003) (from memory); Flynn–Wetherell |

---

## Wording changes proposed by this search

1. **Theorem D (MS §8.2).** It is a special case of Loughran–Smeets 2016, Thm 1.2, given MS §8.3's `Δ(f) = 1/2`
   (their bound even covers everywhere-locally-soluble ratios). Replace "not found in the sources searched" by
   "a direct instance of Loughran–Smeets Thm 1.2; the sieve proof via L5 (Rabern, Woll) is a re-derivation".
2. **C1 / G1-20-5 (NOVELTY.md).** Add to its prior-art cell: Auel–Singer, paragraph between Lemma 1.1 and Lemma 1.2
   (Bombieri–Lang ⇒ an open set without rational points, "not enough"); the template "all genus ≤ 1 curves found +
   Bombieri–Lang ⇒ finiteness" of Vojta (2000) and García-Fritz (arXiv:1610.05340); cite Stoll–Testa by **v3,
   Question 7.5** (24 Sep 2026), not by the older PDF's numbering (`PRIOR_ART.md` §1.4 says "Question 19").
3. **G1E prior art (§11).** Add Auel–Singer Prop 3.3 (the 16 curves, `≅ y² = x³ − x` over `Q(i)`), Prop 3.1 (the 128
   conics), Prop A.1 (no lines), Remark A.2 (conics open), and state that Auel–Singer (v1, the only version) make no
   completeness claim. Add why García-Fritz–Urzúa's complete classifications do not reach `V` (their Remark 2.7:
   fails for `m = 2`; branch divisor must be SNC, no triple points) and that the cuboid analogue is open (Stoll–Testa
   v3 Q 7.5). G1E's "not found" sentence can stay as written.
4. **Covers no-go (MS §1, §0 row 1).** Say "for covers étale in codimension one"; add one sentence that covers ramified
   along curves (Auel–Singer's suggested route for `U`) are excluded for rational points because they need
   infinitely many twists (no Chevalley–Weil without integrality), not by the `π_1^orb` computation.
5. **Lawrence–Venkatesh (MS §5).** Add the structural reason: any smooth proper family over `Ṽ` or `V°` has monodromy
   through `π_1`, trivial or `(Z/2)^7`, so big monodromy is impossible.
6. **Lemma F.** Cite the mechanism: an even palindromic sextic has two independent maps to one elliptic curve
   (Cassels–Flynn ch. 14; Kulesz–Matera–Schost's family `y² = x⁶ + Tx⁴ + Tx² + 1`); what is ours is the table for
   this curve (39 atoms, 20 classes, multiplicities 4/2/2/1/1), "not found in the sources read".
7. **Demjanenko–Manin closures and the uniform routes (R17-4/R17-5, M2-U).** Cite Kulesz (JNT 76 (1999)), Girard–Kulesz
   (LMS JCM 8 (2005)), Kulesz–Matera–Schost and Gaudry–Kulesz–Matera–Schost as the family-DM precedent.
8. **"Rank two necessary".** Add Cilleruelo–Granville arXiv:math/0608109 §8 (3×3 magic square = 3×3 GAP; rank ≥ 2 via
   Bremner–Silverman–Tzanakis) next to Kepler71/rheard.
9. **References hygiene.** Rome–Yamagishi: Res. Number Theory 11 (2025), no. 4, paper 91; Flores arXiv:2406.08161 first
   (their Remark 1.4). `z47/.../PRIOR_ART.md` line 367: arXiv:1602.04097 is Checcoli–Veneziano–Viada (REFERENCES.md
   already fixed). Auel–Singer: say "v1 (8 Sep 2026), the only version as of 3 Dec 2026".
10. **Nothing found contradicts** G1E, M3-12, C1, the π₁ computation, the Brauer–Manin result, the pairing conjecture's
    novelty, or Lemma F's table; "not found in the sources read" remains the strongest statement for each.

## What was read, and how

- Read in full (TeX source, every line): Auel–Singer arXiv:2609.09351v1. Abs page for versions (v2: 404).
- Through a page-summarising reader (PDF/HTML): Stoll–Testa arXiv:1009.0388v3 (theorem list of §§3–7); García-Fritz–Urzúa
  arXiv:1804.07671 (PDF); Cilleruelo–Granville math/0608109 (§8); Loughran–Smeets 1511.08027 (ar5iv, Thm 1.2, Conj 1.6);
  Kulesz–Matera–Schost (author's PDF).
- Abstracts / abs pages only: García-Fritz 1610.05340; Browning–Lyczak–Smeets 2310.01135; Bauer–Stoll 1502.07329;
  Xie 2607.02165; Xiao 2412.16740; Jarossay–Saettone–Svoray 2310.12710; Horie–Yamauchi 2512.22520; Rome–Yamagishi
  2406.09364; Fisher 1509.03234; Klagsbrun–Lemke Oliver 1406.6745; Chan–Hanselman–Li 1805.10709; 2512.16120;
  Park–Sofos 2507.08173; Fisher–Yan 2306.06011; Yan 2109.08258.
- Search snippets only: Salberger's surface bound (as quoted in arXiv:2605.06974, 2603.23334); Hidalgo 1507.07822;
  González-Jiménez 2602.03251; arXiv:2605.04106, 2608.15318, 2604.09753; Zenodo results; MathPages kmath417; Woll
  1809.03067; Wikipedia (magic square of squares; Büchi's problem; Bombieri–Lang).
- From memory (marked in the text): Faltings 1991/1994, Lawrence–Venkatesh, Corvaja–Zannier, Levin, DGH/Kühne,
  Caporaso–Harris–Mazur, Harari's formal lemma, Balakrishnan–Dogra's QC criterion, Flynn's Richelot descent,
  Stoll 2001, Bruin 2003, Cassels–Flynn ch. 14, Lu–Miyaoka.
- Not reachable: Auel–Singer's GitHub code repository (GitHub API refused this session). Not searched: MathSciNet,
  zbMATH, MathOverflow, multimagie.com directly. No computation was run; nothing was downloaded except the Auel–Singer
  e-print (in `<workspace>/prior/as_src/`, read only).
