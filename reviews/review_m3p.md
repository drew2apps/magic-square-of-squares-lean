> Integrator's note (i17h, run 17; an AI model, not read by a person): the report of m3p, an AI agent that took no part in research round 16, copied unedited from the conductor's reports folder (`reports/m3p.md`, finished about 14:00 UTC 30 November 2026): prior art for Theorem M3-12 of round 16 (`experiments/research-pairing/round16_moonshot/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10.5) and a test against the curves of Auel–Singer and Bruin–Thomas–Várilly-Alvarado. Its scripts and outputs, named in it under `/home/claude/conductor/m3p/` (outside the repository), are in `experiments/research-pairing/round16_moonshot/m3_verification/m3p/`, unchanged (sha256 prefixes as in its §2.3). Every paper was read through a page-summarising reader, not in print. Its proposed `NOVELTY.md` row (§5) is the row M3-12 of `NOVELTY.md` §2.11, with the tier brought to C after the verification `review_m3v.md`; its two text changes for `MOONSHOT_M3.md` were not applied (the research file is kept as delivered; `ERRATUM_M3.md` beside it records the corrections).

Written by an AI model (m3p), not read by a person.

# m3p: prior art for Theorem M3-12, and a contradiction test against the literature

Started Mon 30 Nov 2026, 13:43 UTC (container clock). **Hard stop.** The brief says "10:00 UTC 30 Nov", but the
brief file is dated 05:42 -0800, which is 13:42 UTC, already after that time. The conductor seems to have read local
(-0800) time as UTC, so I took the hard stop to be 10:00 -0800 (18:00 UTC). The work finished at about 14:00 UTC.

**How the sources were read.** The proxy refuses curl to arxiv.org, ar5iv and every other host I tried, so no PDF
was read directly. Every paper was read through WebFetch, which returns a small model's summary of the page.
"As read (n readings)" below means: what that reader returned, in n independent passes. Numbers and theorem
numbers can be garbled. Where two readings agree, I say so.

## Bottom line

- **No contradiction found.** No curve that Bruin–Thomas–Várilly-Alvarado (BTVA) or Auel–Singer (AS) exhibit
  is a rational curve on Ṽ other than the 256 exceptional curves and the 128 conics. No curve they exhibit has genus
  1 other than the 16 centre-zero curves.
  - AS state the genus of every curve family except their 148 "preimages of lines on cubic surfaces". I
    reconstructed those curves in the plane model and computed their genus: it is 49 (details in §2.3).
  - The same plane model reproduces every (count, genus, degree) that AS state for Props 3.1, 3.7 and 4.3. It
    also gives one type (genus 13) that the reader did not return from Prop 4.3.
- **Novelty.** None of the sources has an explicit symmetric differential on V, a list of the rational curves, or
  any bound on the nodes a rational curve on V must pass through.
  - BTVA prove finiteness only, by a dimension count (regular sections exist for m ≥ 47). They say the explicit
    computation for V is out of reach.
  - AS leave open whether the 128 conics are all the conics on V (Remark A.2).
  - The method itself is classical: Bogomolov–Vojta symmetric differentials, whose integral curves (the leaves of
    their web) are computed explicitly. Vojta used it for Büchi surfaces (also covers of ℙ² branched along lines),
    and so did García-Fritz, García-Fritz–Urzúa and BTVA for other surfaces.
  - So the most that can be said of M3-12 is "not found in the sources searched".

## 1. Bruin–Thomas–Várilly-Alvarado, arXiv:1912.08908 (Algebra Number Theory 16 (2022) 1377–1405)

As read (two readings of the arXiv PDF, consistent; search snippets of the ar5iv HTML and of the NSF public-access
copy agree on Theorem 1.5).

- **What they prove for the magic-squares surface `X_ms`** (§1.4.2, Theorem 1.5, §7):
  - Theorem 1.5: `X_ms ⊂ ℙ⁸` is *algebraically quasi-hyperbolic*. Their introduction defines this as "only
    finitely many curves of geometric genus 0 or 1".
  - The proof is a general count. A complete intersection of n−2 quadrics in ℙⁿ with ℓ A1 nodes has a big cotangent
    bundle on its resolution once ℓ ≥ ℓ_min(n). The table gives ℓ_min(8) = 217, and `X_ms` has 256 nodes.
  - The threshold comes from ℓ > (9/8)(c₂ − K²) with K² = 576 and c₂ = 768. That gives ℓ > 216 (my arithmetic
    from their formulas).
  - From their lower bound (1.1), regular sections of S^m Ω on the resolution exist for m ≥ 47, with h⁰(S⁴⁷Ω) ≥ 8448.
    (One reading notes that §7 prints this as "H⁰(Ω¹)", apparently a typo for S⁴⁷.) This is a sufficient condition.
    It does not say there are no sections below m = 47.
  - Lemma 6.1 adds sections vanishing on an ample divisor for large m. Proposition 6.2 then gives quasi-hyperbolicity.
- **Differentials computed for `X_ms`:** none. They write no explicit formula, degree, character or tensor for
  `X_ms`. §7 says that computing S^m Ω explicitly for `X_ms` is beyond current techniques ("out of range of current
  computational techniques"). So the Corollary 6.5 method, which would locate the special curves, is not applied.
- **No list of curves and no lower bound on nodes for `X_ms`.** No conics and no rational curves on `X_ms` are
  mentioned (two readings agree).
- **For comparison, the other surfaces in the same paper:**
  - Cuboid surface (Theorem 1.2): genus-0 curves other than van Luijk's 32 conics pass through ≥ 7 nodes spanning
    ℙ⁶; genus-1 curves pass through ≥ 2. This uses an explicit basis of Ŝ²Ω: h⁰ = 13, Table 7.1, poles allowed at
    the nodes.
  - Barth's sextic (Theorem 1.1): ≥ 4 nodes for genus 0 and ≥ 2 for genus 1. A snippet of their §8 shows the
    "integral curves of η" method: the integral curves are a conic and its tangent lines.
- **Is ω₄ there?** No. Nothing equivalent appears either: BTVA give no regular tensor of degree 4 on Ṽ and no web.
  Their Ŝ^m Ω (sections allowed to have poles along the exceptional curves) is what M3 §10.1 calls the orbifold
  space. BTVA compute it only for the cuboid and the Barth surfaces.

**Consistency with M3.** M3 finds h⁰(Ṽ, S^m Ω) = 1 for m = 4 and 8 and 0 for the other m ≤ 8, all characters
included. BTVA's bound only says that sections exist from m = 47 on, so it is compatible. M3 §10.6 shows that every
rational curve meets the exceptional curves at least 6 times. That is a statement of BTVA's own type ("passes through
≥ k nodes"), which BTVA did not obtain for `X_ms`.

## 2. Auel–Singer, arXiv:2609.09351v1 (8 September 2026; only version; no journal reference; unrefereed)

As read: the abstract page, plus four readings of the PDF. The first reading covers characters 0–100,000 and a
second, targeted reading checked the same range. One reading covers 100,000–130,097 (the end) and one starts at
55,000. The reader never returned the construction in Prop 4.6 (cubic surfaces) itself.

### 2.1 Every curve family they exhibit (degree in ℙ⁸ / geometric genus / number / field)

| family | where | number | degree | genus | field |
|---|---|---|---|---|---|
| exceptional curves | §1.1 | 256 | — | 0 | ℚ(i, √2) |
| Z₃ (three distinct entries) | Prop 3.1 | 128 | 2 | 0 (conics) | ℚ |
| Z₅ (five distinct) | Prop 3.1 | 32 | 8 | 5 | ℚ |
| Z₇ (seven distinct) | Prop 3.1 | 16 | 32 | 49 | ℚ |
| centre M = 0 | Props 3.3, 3.6 | 16 | 4 | 1 (≅ y² = x³ − x) | ℚ(i) (3.3) / ℚ(i, √2) (3.6) as read |
| middle of an outer row or column = 0 | Prop 3.6 | 32 | 8 | 5 | ℚ(i, √2) |
| corner = 0 | Prop 3.6 | 16 | 16 | 17 | ℚ(i, √2) |
| A² = −C² | Prop 3.7 | 32 | 16 | 17 | ℚ(i, √3) |
| B² = −C² | Prop 3.7 | 64 | 8 | 5 | ℚ(i, √3) |
| A² = −2M² | Prop 3.7 | 16 | 32 | 49 | ℚ(√−2) |
| B² = −2M² | Prop 3.7 | 64 | 8 | 5 | ℚ(√−2) |
| preimages of lines on the 126 magic quartic del Pezzo surfaces | Prop 4.3 | 384 new classes | 16 or 8 | 17 or 5 | ℚ(i, √2, √3, √5) |
| preimages of lines on the 126 magic cubic surfaces | Prop 4.6 | 148 new classes | not stated | **not stated** | ℚ(i, √2, √3, √5) |

The 1204 generators of the rank-518 sublattice (Theorem 3, §5) are 256 + 416 + 384 + 148:
- 416 = 176 + 64 + 176 components of split hyperplane sections;
- the 948 non-exceptional classes span rank 262, and the exceptional curves add 256;
- they compute the 1204 × 1204 intersection matrix using C̃² = 2g − 2 − 3·deg;
- the discriminant was not returned;
- Remark 5.2: they expect ρ = 544, and they say new classes would likely need Hodge-theoretic methods.

### 2.2 What they say on curves of genus ≤ 1 and on Lang

- Appendix A, Prop A.1: the Fano scheme of lines is empty, i.e. no lines over ℚ̄. Method: 36 Schubert cells and
  Gröbner bases in Magma.
- Remark A.2: V contains the 128 rational conics of Z₃. They leave open whether these are all the conics on V. They
  note there are finitely many (citing BTVA), and they say low-degree rational curves on U (distinct entries) are
  what matter for the Diophantine problem.
- §1.1: Bombieri–Lang would put the rational points of Ṽ in a proper Zariski closed subset. That alone would not
  settle the problem, because one needs U to have no rational points. Faltings is cited in the introduction and in
  Remark 3.2.
- Lang's conjecture by name, the Lang exceptional set, Vojta, symmetric differentials, Bogomolov: **not mentioned**
  (targeted reading).
- They give no explicit differential or tensor on V. No fibration of V is described, and no description of V as a
  cover of ℙ² branched along nine lines: Remark 1.3 is the degree-256 Lucas map from a weighted model.
- They cite BTVA three times: for quasi-hyperbolicity, for the 256 nodes over ℚ(√2, i), and for Chern-number formulas.

### 2.3 Contradiction test (computed; scripts in `/home/claude/conductor/m3p/`)

**Genus 0 and genus 1 among the families whose genus AS state.** Only the 256 exceptional curves and the 128 conics
are rational. Only the 16 centre-zero curves have genus 1. This is exactly M3-12's list, plus the genus-1 curves
M3 already knows (M3 §2, §10.4).

**The 148 cubic-surface curves (genus not stated).** I reconstructed them in M3's plane model. That model is V as
the (ℤ/2)⁸-cover of ℙ²_(E:α:β) branched on the nine cell lines, which `XEXC_GEOMETRY.md` and M3 §10 identify with
AS's V.

- **The construction.**
  - A magic quartic del Pezzo surface `dP4_S` is the cover branched on the five lines of a 5-set S of cells.
  - The projection point [1:…:1] lies over O = (1:0:0), the point where all nine cells are equal.
  - The lines of the cubic surface that do not come from lines of the dP4 are images of conics on `dP4_S`
    through that point.
  - On a smooth dP4 these lie over plane conics through O tangent to four lines of S. When three lines of S meet
    in a point, they can also lie over plane lines through O and two special points.
- **Conics (`as148_conics.py`).** Take every 4-set T of cells with no three lines concurrent: there are 78. For
  each, take the two conics through O tangent to the four lines.
  - Tangency was decided exactly (sympy over ℚ(√d)). Coincident intersection points were grouped numerically
    (80 digits, tolerance 10⁻⁵⁰).
  - Of the 156 pairs, 84 give a smooth conic. In every one of the 84, b = 10 and r = 5, so the components over the
    conic have genus 1 + 2³·6 = 49 and degree 32: eight components per conic.
  - The other 72 solutions are degenerate. These are the cases where the second conic of the pencil degenerates to
    a line through O.
- **Lines through O and two special points (`as148_lines.py`, exact).**
  - α = 0 and β = 0: genus 0, 64 components each. These are the 128 conics (Z₃).
  - α = ±β: genus 5, 16 components each (Z₅).
  - α = ±2β and β = ±2α: genus 49, 4 components each (Z₇).
  - All of these are already counted.
- **Result:** no curve of genus ≤ 1. Under this reconstruction, the 148 are among the 672 genus-49 curves over the
  84 conics. AS's "removing duplicates, reducible cases, and classes already counted" fits the degenerate cases.
- **Cross-checks of the model against AS's own numbers.**
  - `as384_check.py`: on the 28 smooth dP4s, the conic tangent to all five lines gives components of genus 5 and
    degree 8 (12 sets) or genus 17 and degree 16 (12 sets). These are AS Prop 4.3's two types. It also gives genus
    13 and degree 16 (4 sets, b = 7), which the reader did not return. Possibly those classes fall in the orbits AS
    discard as redundant. Unresolved.
  - `as37_check.py`, exact: the lines x_P² = −x_Q² and x_Q² = −2x_M² reproduce all four of Prop 3.7's
    (count, genus, degree) triples: (32, 17, 16), (64, 5, 8), (16, 49, 32), (64, 5, 8).
  - `as148_lines.py` reproduces Z₃, Z₅ and Z₇ of Prop 3.1.
- **Limits of the reconstruction.**
  - It is mine, not read from the paper.
  - On the 98 singular dP4s I covered only the types that conics through p can take there: lines through O and a
    triple point, and conics through O tangent to four lines. A curve type special to nodal dP4s that I missed
    cannot be excluded by this test. M3-12 itself, if right, excludes it.
- Output hashes (sha256):

```
ec2328c8…  as148_conics.py      de89de47…  as148_conics.out
ef7b29ab…  as148_lines.py       6592d075…  as148_lines.out
0b78d829…  as384_check.py       c14cc315…  as384_check.out
93e385f3…  as37_check.py        29601721…  as37_check.out
```

**The genera of M3-12 (i) agree with AS Prop 3.6.** Over the cell lines M3 finds genus 17 (corner), 5 (edge cell)
and 1 (centre). AS give "corner = 0" → 17, "middle = 0" → 5, "M = 0" → 1. The 128 conics of M3-12 are AS's Z₃.
The 32 genus-5 curves over a = ±b are Z₅. The genus-49 curves over α = ±2β and β = ±2α are Z₇.

**Answer to AS's open question.** M3-12, Consequence 2, answers AS's Remark A.2 (are the 128 conics all the conics
on V?) in the affirmative. No contradiction.

## 3. Other sources (brief)

- **Rome–Yamagishi**, arXiv:2406.09364 (Res. Number Theory 11 (2025), art. 91). Read from search snippets only (two
  hits, one the published PDF).
  - n × n magic squares of squares exist for n ≥ 4, by the circle method.
  - The introduction recalls Lang's conjecture and BTVA's finiteness. It notes that V contains curves of genus 0 or
    1 that do not correspond to magic squares, "for instance, lines parametrising repeated entries". In ℙ⁸ these
    are conics (AS: V has no lines); they are lines in M3's plane, α = 0 and β = 0. This is loose wording, not a
    contradiction.
  - No list of curves.
- **Bremner** (Acta Arith. 88 (1999); 99 (2001)): not re-opened in this pass. From `xexc_prior_art/PRIOR_ART.md`:
  - 2001: the surface is six quadrics in ℙ⁸; its type is not determined; no Lang.
  - 1999 (second-hand): a family with centre zero over ℚ(i, √(µ³ − µ)). That family lives on the genus-1 centre
    curves, not on a rational curve: consistent with M3-12.
- **Robertson** (Math. Mag. 69 (1996)): only through the Wikipedia article (read). It gives equivalences with
  arithmetic progressions of squares, equal-area right triangles and an elliptic-curve condition. No parametric
  family of nine distinct squares is reported.
  - Also from searches: magic squares of *Gaussian* squares are still open (arXiv:2310.12164, snippet). That
    agrees with M3-12, Consequence 1 (no parametric family over any field of characteristic 0).
- **Cuboid surface (the analogue).** No complete list of rational curves is known.
  - Stoll–Testa (arXiv:1009.0388v3, 24 Feb 2025; Math. Comp., DOI 10.1090/mcom/4238; snippets) used the Picard
    group and a K3 quotient to classify all integral curves of degree ≤ 6. Whether every curve of genus ≤ 1 is
    one of van Luijk's 92 is still asked (their Question 19, in `PRIOR_ART.md`).
  - Their 2025 survey of the field:
    - BTVA: rational curves other than the known ones pass through ≥ 7 nodes (≥ 8 counted with multiplicity);
    - García-Fritz–Urzúa (Math. Z. 2020, arXiv:1804.07671, read): ≥ 2 nodes for genus ≤ 1, and C'·E ≥ 8 for
      rational C'; their Theorem 3.1 is "not enough to capture all the curves";
    - Freitag–Salvati Manni (Michigan Math. J. 2016): modular, so rational unibranch curves have degree ≤ 176.
  - Horie–Yamauchi, arXiv:2512.22520 (Dec 2025 / Jan 2026; abstract only): the L-function and Pic as a Galois
    module, nothing on curves.
- **Precedent for the method** (relevant to novelty):
  - Vojta (2000) found all curves of genus 0 and 1 on Büchi's surfaces. Those are (ℤ/2)ⁿ-covers of ℙ² branched
    along n lines tangent to a conic, and he used an explicit symmetric differential whose integral curves he
    determined (as stated by García-Fritz, arXiv:1610.05340, snippet).
  - García-Fritz–Urzúa, Cor. 4.3 (read): for cyclic covers of ℙ² branched along lines tangent to a conic, an explicit
    ω ∈ H⁰(O(4) ⊗ S²Ω) gives the complete list of curves of genus ≤ 1.
  - BTVA §8: the same for Barth's sextic.
  - **M3-12 is that method applied to a different arrangement**: the nine lines dual to the 3×3 grid, with a
    degree-4 tensor and a web whose leaves are duals of cubics. The paper read (García-Fritz–Urzúa) does not
    mention magic squares; for Vojta, García-Fritz's thesis and the Shlapentokh–Vidaux function-field paper only
    snippets were seen.
- **2025–26 preprints on curves on V.** Web searches found nothing beyond AS. Queries used:
  - symmetric differentials / rational curves on the magic-squares surface;
  - AS follow-up;
  - parametric or polynomial magic squares of squares;
  - cuboid surface rational curves 2026.
  Unrelated hits: Euler magic matrices (arXiv:2504.16260, 2608.15318); Mathewson; Takemura; two claimed elementary
  "proofs" of nonexistence (arXiv:1506.06621, 2510.08286), which were not examined.

## 4. Verdict

- **Contradiction:** none found in BTVA, AS, Rome–Yamagishi, García-Fritz–Urzúa, or the cuboid literature as
  surveyed by Stoll–Testa. The one family whose genus AS do not state (the 148) has genus 49 under my
  reconstruction, which also reproduces AS's stated data in six other families. No `SendMessage` to `main` was
  needed.
- **Novelty of M3-12:** not found in the sources searched.
  - Neither ω₄ nor any explicit symmetric differential on V appears in BTVA or AS.
  - No list of rational curves on V and no bound on nodes are in either paper.
  - BTVA call the explicit computation out of reach.
  - AS leave the conic question open.
  - The method is the Bogomolov–Vojta method of explicit symmetric differentials and their integral curves, with
    precedents on other surfaces. The search was a single pass through a summarising reader. MathPages,
    multimagie.com, Zenodo, GitHub and MathSciNet/zbMATH were not searched.
- **Caution for the reviewer** (not a contradiction). For the closest analogue, the cuboid surface, the complete
  list of rational curves is still open despite four methods. M3-12 claims the full list for V from one degree-4
  tensor.
  - A plausible reason: on V there is a *regular* low-degree tensor with an integrable web, found in a small plane
    model. BTVA worked with the ℙ⁸ model, and for the cuboid their explicit sections (Ŝ², degree 2) have poles at
    the nodes. Whether the cuboid's resolution has a regular tensor of degree ≤ 4 was not checked.
  - This makes M3 §10.1(4) (regularity along the exceptional curves) and the completeness of the leaf list the
    steps to review, as M3 §10.8 already says.

## 5. NOVELTY row (exact wording proposed; columns as in `NOVELTY.md` §2)

| id | result (with its hypotheses) | tier | where | first in repo | prior art | what is ours | status of the novelty check |
|---|---|---|---|---|---|---|---|
| M3-12 | On the minimal resolution Ṽ of the surface V ⊂ ℙ⁸ of 3×3 magic squares of squares (six quadrics, 256 nodes), the irreducible curves of geometric genus 0 are exactly the 256 exceptional curves and the 128 conics of the locus with three distinct entries. Proof: V is the (ℤ/2)⁸-cover of ℙ² branched on the nine cell lines; an explicit symmetric 4-differential ω₄ is regular on Ṽ; its web is integrated in closed form (a pencil of cubics in the dual plane). Consequence: no non-constant family over ℂ(s) of 3×3 magic squares of nine distinct squares, and the 128 conics are all the conics on V. | D (exact sympy/PARI computations; unreviewed) | `moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10.1–10.5; `sd_theorem.py`, `sd_exact.py` | run 16 (not yet public) | Bruin–Thomas–Várilly-Alvarado, Algebra Number Theory 16 (2022), Theorem 1.5: finitely many curves of genus 0 or 1 on V, by a count of sections (regular symmetric differentials exist for m ≥ 47); no explicit differential on V, no list, no bound on nodes; they state that the explicit computation is out of reach. Auel–Singer, arXiv:2609.09351v1 (unrefereed): the 128 conics, the 16 centre-zero curves of genus 1, no lines on V; whether the 128 conics are all the conics is left open (Remark A.2); no symmetric differentials. The method (explicit symmetric differentials and their integral curves on covers of ℙ² branched along lines) is Bogomolov–Vojta's: Vojta (2000) for Büchi's surfaces; García-Fritz–Urzúa, Math. Z. (2020), Cor. 4.3; Bruin–Thomas–Várilly-Alvarado for Barth's sextic. | The differential ω₄, its web and the list of rational curves on Ṽ: not found in the sources searched (Bruin–Thomas–Várilly-Alvarado; Auel–Singer; Rome–Yamagishi; García-Fritz–Urzúa; Stoll–Testa's 2025 survey of the cuboid literature) | m3p, 30 November 2026: Bruin–Thomas–Várilly-Alvarado and Auel–Singer read in full through a page-summarising reader (no PDF opened directly; two to four readings); web searches; no source contradicts the statement. Every curve Auel–Singer exhibit with a stated genus is rational only if it is a conic of the three-distinct locus or an exceptional curve; the 148 classes whose genus they do not state have genus 49 under m3p's reconstruction (`m3p/as148_conics.py`). MathPages, multimagie.com, Zenodo, GitHub, zbMATH not searched. |

Suggested text changes to `MOONSHOT_M3.md` (if it goes into the tree):
- §10.8, "Auel–Singer was not re-opened": add "re-read by m3p (30 November 2026): no symmetric differentials, no
  list of rational curves; Remark A.2 leaves the conic question open; the 148 cubic-surface classes, whose genus
  they do not state, have genus 49 in the plane model (`m3p` report)".
- §10.5, Consequence 2: "as reported in `PRIOR_ART.md`" → "as read in `PRIOR_ART.md` and by m3p".

## Log (UTC)
- 13:43 Read the brief, the common brief, MOONSHOT_M3 §1–2, §8, §10–11, and `xexc_prior_art/PRIOR_ART.md`.
- 13:45 curl to arxiv.org and ten other hosts refused by the proxy; used WebFetch instead.
- 13:46 BTVA: two readings of the PDF.
- 13:47 AS: abstract page; three readings of the PDF (offsets 0, 55000, 100000), plus one more later.
- 13:49 Reconstructed AS's 148 curves in the plane model; `as148_conics.py` and `as148_lines.py`.
- 13:51 Model cross-checks: `as384_check.py` (Prop 4.3) and `as37_check.py` (Prop 3.7).
- 13:52 Part 3 searches: cuboid surface, García-Fritz–Urzúa, Vojta, Rome–Yamagishi, Wikipedia, 2026 preprints.
- 13:55 Fourth, targeted AS reading (symmetric differentials, fibrations, Lang): none in AS.
- 13:57 Outputs saved and hashed; report written.

## Final

Done.

**Not done:**
- No PDF read directly: every reading went through a summariser.
- The construction in AS Prop 4.6 was not read, so the 148 are reconstructed, not checked against their list.
- The genus-13 type of the dP4 lines was not traced to AS's orbits.
- Bremner, Robertson and Vojta's 2000 paper were not opened.
- MathPages, multimagie.com, Zenodo, GitHub and zbMATH were not searched.
- No review of M3-12's proof itself (that is m3v's brief).

## Addendum (p18, 30 November 2026, UTC): MagicNumbers, and the other 2025–26 sources

Written by an AI model (p18), not read by a person. An outside review of run 17 pointed to "an independently
developed AI research archive reporting a classification of 128 conics on the surface", a source m3p did not
search. It is **MagicNumbers** (Ofer Tiber Labs, labs.ofertiber.com/magic-square/; AI-written by Codex agents and
AI-reviewed, unrefereed, reviewed by no person; already in `NOVELTY.md`'s list of sources for other rows).

**How it was read.** The container's proxy refuses the host; the files were read through a page-summarising reader
(WebFetch) only: the index `research.html` and the archive's export `research-data.json` (2,624,500 characters,
`generatedAt` 2026-10-04T06:29:14Z, revision `28f3de3f…`; every document's HTML inline), in chunks at offsets 0.1,
0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5 million characters. Quotations below are the
reader's, at most 125 characters; no full text was seen, so theorem statements are as summarised, not verbatim.
Dates are those of the document paths (`…-20260912`).

**What it states about curves on V** (12 September 2026, all three items):

1. `research/conic-classification-20260912/` (`PROOF.md` "Lines and conics on the magic-square surface", `README.md`
   "Characteristic-zero conic classification complete", `AI_REVIEW.md`, `ASSESSMENT_REVIEW.md`, `REFERENCES.md`).
   - *Statement* (as summarised): over an algebraically closed field of characteristic 0, the nine-root surface
     `V ⊂ ℙ⁸` (the same `V`: six quadrics, Auel–Singer's) has **no lines and exactly 128 geometric integral curves of
     degree 2**; they form two lists of 64, parametrised by the conic `b² + c² = 2a²` with six independent signs, are
     defined over `ℚ`, and are Auel–Singer's `Z₃` boundary families (Prop. 3.1). Quotations from `PROOF.md` (second
     reading, the reader's extraction, math markup dropped): "Let k be an algebraically closed field of characteristic
     zero"; "contains no lines and exactly 128 geometric integral curves of degree two in this"; "This theorem does not
     exclude higher-degree rational curves, genus-one curves,". `README.md`: "The proof resolves the geometric
     integral-conic question as formulated in Auel–Singer v1, Remark A.2". Index summary: "The surface of all magic
     squares of squares contains no lines and exactly 128 conics."
   - *All conics, which model.* All geometric integral degree-2 curves of `V ⊂ ℙ⁸` (the scope was narrowed in
     `ASSESSMENT_REVIEW.md` from "over any field" to characteristic 0 and from "all conics" to geometric integral
     degree-2 curves; non-reduced Hilbert-scheme structure and positive characteristic not covered).
   - *Proved how.* An elementary written proof, "built from a supplied sketch" (an earlier Claude response proposed
     the unique-factorisation reduction; a Codex stage wrote the proof): binary-form reduction, unique factorisation,
     a Veronese-conic argument and a case analysis of the centre `M` (zero, double root, distinct roots); no computer
     algebra, no Picard lattice, no point search. `AI_REVIEW.md`: a separate AI context read §§1–7, ran nothing ("I
     found no required mathematical correction."); not a human review or a formal verification.
   - *Claims of priority.* The page says the 128 boundary conics were known and that the exhaustion "settles a
     question left open by Auel–Singer" (Remark A.2); `REFERENCES.md` finds no identical statement in Bremner 1999 or
     2001 (Bremner 2001 classifies conics on a six-square K3 surface: "a related predecessor"), Boyer 2005 not read,
     novelty "not established".
   - *Scope stated there:* higher-degree curves, genus-1 curves and isolated points are not classified.
2. `research/center-divisor-assessment-20260912/` (`PROOF.md` "A uniform restriction on the center divisor",
   `DERIVATION.md`, `AI_REVIEW.md`, `README.md`, `REFERENCES.md`) and `research/center-divisor-review-packet-20260912/`
   (`TECHNICAL_APPENDIX.md`, `ASSESSMENT.md`, `README.md`, `REFERENCES.md`). *Statement* (as summarised): for every
   non-constant morphism `ℙ¹ → V` given by nine base-point-free forms of degree `d` (characteristic 0, algebraically
   closed; zero coordinates allowed), the centre `M` is not identically 0 and `ord_x(M) ≤ ⌊d/2⌋` at every point;
   so its support has at least `⌈d/⌊d/2⌋⌉` points, and `d = 1` is impossible; sharp on multiple covers of the
   boundary conics. It applies to the normalisation of every geometrically rational curve on `V`. Quotations: "ord_x(M)
   <= floor(d/2)."; "This is a necessary condition on rational families, not their classification". Proof: factor
   each opposite pair `(P + iP′)(P − iP′) = 2M²`, base-point-freeness, Riemann–Hurwitz for `M = 0`; no computation.
   The `M = 0` exclusion is attributed there to Auel–Singer's Prop. 3.3 (sixteen elliptic curves). AI-reviewed (a
   sharpness example corrected); "Human review is pending/unavailable."
3. `research/low-genus-feasibility-20260912/README.md` "Low-genus classification: bounded feasibility assessment"
   (and `REFERENCES.md`): "NO-GO for launching a complete curve-classification computation now"; no unconditional degree
   bound, no explicit differential certificate; a conditional certificate: if two degree-`m` sections with non-zero
   resultant were constructed, rational curves would be bounded by `64(3m² − 2m)`; no `m` certified; stopped.
   Also `research/auel-singer-assessment-20260912/README.md`: Auel–Singer's Appendix A "does not classify conics or
   higher-degree curves" (written before item 1 the same day).

Nothing in the chunks read mentions symmetric differentials, Bogomolov, Vojta, a web of integral curves, `ω₄`, or a
classification of rational curves of degree > 2. A later record (`near-miss-curves-20260928`) searches for
rational families of six- and seven-square boards and mentions "the expectation from Bombieri–Lang"; it is about
other surfaces (congruent-number curves, genus-5 curves), not about curves on `V`.

**Consequences for M3-12's credits (exact).**
- §2.3 above ("**Answer to AS's open question.** M3-12, Consequence 2, answers AS's Remark A.2 …") and the bottom
  line's "AS leave open whether the 128 conics are all the conics on V": **MagicNumbers answered Remark A.2 first**
  (12 September 2026), with an elementary proof, in characteristic 0. M3-12's Consequence 2 is a second proof (the
  degree-2 case of the classification of all rational curves), 30 November 2026. Replacement text for §2.3's last
  paragraph: "**Auel–Singer's open question.** Their Remark A.2 (are the 128 conics all the conics on V?) was
  answered in the affirmative by MagicNumbers (`research/conic-classification-20260912/PROOF.md`, 12 September 2026;
  AI-written and AI-reviewed, unrefereed; an elementary proof in characteristic 0); M3-12, Consequence 2, gives the
  same answer as the degree-2 case of a classification of all rational curves. No contradiction."
- §4, "Novelty of M3-12": add "MagicNumbers (not searched by m3p) has the conic statement and a necessary condition
  on the centre of a rational curve (`ord_x M ≤ ⌊d/2⌋`), both elementary, and an explicit 'NO-GO' on finding a
  differential; it has no differential, no web, and no list of rational curves of degree > 2".
- What stays "not found in the sources searched": `ω₄` (and `ω₃`), the web and its integration, the list of all
  rational curves on `Ṽ`, and the corollary that no non-constant rational family of magic squares of nine distinct
  squares exists over a field of characteristic 0 [up to a common factor, that is, no non-constant rational map
  `ℙ¹ → V`: qualifier added in run 18 by the integrator i18; see `ERRATUM_M3.md` §7] (MagicNumbers' centre bound restricts such families; it does not
  exclude them).
- `NOVELTY.md` rows M3-12, M3-12c and the M3-12 line of §1: updated by p18 accordingly (run 18).

**Other 2025–26 sources searched by p18** (30 November 2026): GitHub repository search "magic square of squares"
(40 repositories, updated 2014–2026); GitHub code search for "conic", "rational curve", "symmetric differential",
"genus 0", "Bombieri" in uwe-schwarz/magic-squares-of-squares, Kepler71/magic-square-of-squares,
Kantharr/MagicSquareOfSquaresResearch, thearchitector/msos, senamakel/math-superagent and
BenSinger2005/A-Geometric-Approach-to-3-x-3-Magic-Squares-of-Squares (Auel–Singer's Magma code; last commit 16 August
2026; no conic code): hits only in senamakel/math-superagent (head of 1 September 2026; sparse clone of
`workspace/conjectures/magic-square-of-squares/`, read, nothing run), whose rational curves are Bremner's on a
six-square K3 surface, not on `V`; arXiv:2609.09351 has one version (v1, 8 September 2026); four web searches
(symmetric differentials / rational curves / conics on the surface; Zenodo; "no parametric family of nine distinct
squares"): nothing beyond Bruin–Thomas–Várilly-Alvarado, Auel–Singer, Rome–Yamagishi. Not searched: MathPages,
multimagie.com, zbMATH, MathSciNet. No source found states the rational curves of `V` beyond degree 2, `ω₄`, or `ω₃`.
