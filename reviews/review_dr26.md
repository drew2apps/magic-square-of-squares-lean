> Integrator's note (INT27, release 0.9.0; written with Claude, an AI model; not read by a person): the report of DR26, the deep review of the r26 candidate (commit `5ac49ae`, older than the release tree: before REF09's fixes and the release step) by an AI referee (Claude), 5 December 2026, copied unedited apart from the machine path in its first paragraph. Line numbers are of `5ac49ae`. What was applied, by finding number, and the owner's decisions: `CHANGES.md`, 0.9.0, the bullet "The deep review DR26". Finding 2 was left as written by the owner's decision; finding 8's prior-art check of BTVA §7 was later done from the arXiv source (`experiments/curves_on_the_surface/genus1_classification/BTVA_S7.md`).

# Referee report: the r26 repository, release 0.9.0 working tree

Reviewer: an AI referee (Claude), asked for a hostile but fair reading. Scope: number theory, arithmetic geometry and
the Lean formalization. LEDGER.md is treated as the authority on tiers. The repository was read at
a clone of the branch lean-ci/r26 at commit 5ac49ae. Nothing was built, installed or changed. The only computation was a standard-library Python
(`python3 -I`) tally of `docs/CENSUS_TABLE.md`.

Line numbers below refer to the tree as read on 5 December 2026. The LEDGER's rows are very long lines, so a LEDGER
citation names the row's line, not a column.

---

## (a) Verdict

The repository is unusually honest about where its results stand, and most of what it claims holds.

- **Lean.** The grep audit is clean: no `sorry`, `admit`, `native_decide`, user axioms or kernel-bypass options.
- **Headline theorems.** They say what the README says they say.
- **Census arithmetic.** It agrees across README, LEDGER and `CENSUS_TABLE.md` (425 = 233 + 192).
- **G1E corollary and C1.** The logic (Faltings, curves not over ℚ, the exceptional curves, the conics, the 16
  curves with no real point) is correct as stated.

The over-claims are mostly in wording, not in mathematics. There are four exceptions that a referee would insist on:

1. One mathematically false parenthetical, repeated in four places. It says there is no non-constant rational map
   ℙ¹ → V, but V contains 128 conics.
2. A scope gap in the root-number closed forms as summarised in README and RESULTS_INDEX. The `E_LU` form is false
   for ratios with m and n both odd.
3. The tier-B label hides that 114 counted closures rest partly on derivations the LEDGER itself calls "unchecked".
   That is less scrutiny than an uncounted tier-C item gets.
4. Tier C means "checked by separate AI reviews", and some of those reviews were fast. REV09-T judged seven proofs
   (about 2,100 lines) in about 40 minutes. REV25-A wrote its G1E verdict before its own 544-slope batch had
   finished.

The novelty documents contradict themselves on whether anything is claimed as new. The decisive prior-art check for
G1E (BTVA §7) was done only through a summarising reader. CITATION.cff is a release behind.

None of this touches the Lean results. Most fixes are one-line rewordings, given below.

---

## (b) Findings

### 1. False parenthetical: "no non-constant rational map ℙ¹ → V" (HIGH, easy fix)

**Where.**
- `README.md:133-134`: "So there is no non-constant rational family of magic squares of nine distinct squares over
  `ℂ` (no non-constant rational map `ℙ¹ → V`; families are taken up to a common factor)."
- The same parenthetical appears at `NOVELTY.md:73`, `NOVELTY.md:321` and `docs/RESULTS_INDEX.md:297`.

**Why it is wrong.** The same sentence of M3-12 says that V contains 128 conics, which are rational curves. Each is
the image of a non-constant rational map ℙ¹ → V. (The exceptional curves contract to the nodes of V, so on V itself
the conics are the counterexamples.)

What the corollary proves is narrower. There is no non-constant rational map ℙ¹ → V whose image meets the locus of
nine distinct entries. LEDGER.md:246 says it correctly: "Every non-constant family of 3×3 magic squares of squares
over `ℂ(s)` is one of the degenerate families with three distinct values".

The "common factor" proviso fixes a different problem (constant points of V presented as non-constant families). It
does not fix this one.

**Replace with**, in all four places: "(no non-constant rational map `ℙ¹ → V` has its image meeting the locus of nine
distinct entries: the only rational curves on `V` are the 128 conics, each with three distinct entries; families are
taken up to a common factor)".

### 2. "What is established" covers a tier-C item; "reviewed the results" reads as a human check (MEDIUM)

**Where.**
- `README.md:10`: the header "**What is established**" covers the G1E bullet at lines 16-19, which is tier C.
- `README.md:28-29`: "led by Drew (`drew2apps`), who set its direction, researched the literature, reviewed the
  results and discussed them with others."

**Why it over-claims.**
- Under that header, a tier-C classification proved by AI and checked only by AI sits as an established fact. Its
  tier label follows only in parentheses.
- "Reviewed the results" will be read by mathematicians as a person checking the proofs. The proof files themselves
  say no person has read them line by line.
- Lines 31-32 do say the written proofs "have not yet been through independent peer review", which mitigates this,
  but the header is what readers quote.

**Replace with.**
- Header: "**Main results, and what has checked each**".
- G1E bullet: add "(written proof by an AI model, checked only by separate AI reviews; no person has checked it line
  by line)".
- Line 29: "reviewed the results as a project lead (the mathematical checks are the Lean kernel's, computer
  algebra's and separate AI reviews'; no person has checked the written proofs line by line)".

### 3. Scope of the root-number closed forms (MEDIUM)

**Where.**
- `README.md:167`: "the closed forms of the root numbers of `E_08`, `E_LU` and (when `4 ∣ mn`) `E′`".
- `docs/RESULTS_INDEX.md:400` (R-085-PRIME2): "`E_LU` (−1) at all ratios".

**Why it over-claims.** REV09-T (finding M2) found that the `E_LU` form fails on 183 of the 364 ratios with m and n
both odd. The LEDGER row was corrected to "coprime m, n with m − n odd". The README summary and the RESULTS_INDEX row
were not.

"At all ratios" is the more serious of the two. It is a false statement attached to a tier-C label.

**Replace with.**
- README:167: "the closed forms of the root numbers of `E_08`, `E_LU` and (when `4 ∣ mn`) `E′`, for coprime m, n with
  m − n odd".
- RESULTS_INDEX:400: "`E_LU` (−1) for coprime m, n with m − n odd (false for 183 of the 364 both-odd ratios m ≤ 1000;
  REV09-T, M2)".

### 4. Tier B rests partly on derivations the LEDGER calls "unchecked", and on quoted theorems (MEDIUM)

**Where.**
- `LEDGER.md:82` (the 122 Demjanenko–Manin rows): "derivations in `G1_FULL_SYSTEM.md`, unchecked".
- `LEDGER.md:84` (four points): "`FOUR_POINTS.md`: the explicit form was derived here; unchecked".
- `README.md:15`: "192 by computer algebra (tier B)".
- `README.md:179`: "derivations not yet peer-reviewed".

**Why it over-claims.** Tier B is defined (LEDGER.md:18-21) as computer algebra plus "derivations written here, not
yet peer-reviewed". So the label is formally consistent.

But 112 of the 192 computation-only closures (94 three-curve DM, 18 F0F8GL DM) and the 2 four-point rows depend on
derivations that have had no separate review at all. That is less scrutiny than any uncounted tier-C item gets, and
these rows are counted.

They also rest on quoted theorems that "computer algebra" does not suggest:
- the 18 L-value rank-0 rows rest on modularity and Kolyvagin (or Gross–Zagier–Kolyvagin);
- the DM rows rest on Mazur and on height-difference bounds (Silverman 1990, Cremona–Prickett–Siksek).

Silverman 1990 Thm 1.1 is listed in the tier-E section as "not read by anyone".

**Replace.**
- README:15 becomes "192 by computations in PARI, Sage and Magma, together with derivations and quoted theorems
  (modularity, Kolyvagin, Mazur, height bounds) that have not had a separate review (tier B)".
- Either commission a separate AI review of `G1_FULL_SYSTEM.md`'s DM derivation and `FOUR_POINTS.md`, and cite it in
  LEDGER rows 82 and 84, or add to the tier-B definition: "may rest on derivations not yet reviewed by anyone but
  their author".

### 5. The 8 Magma/Θ₄ rows: ambiguous "only" (MEDIUM)

**Where.**
- `README.md:201-202`: "the bound 1 that the closure needs rests on Magma and on Fisher's `Θ₄` (tier C) only".
- `LEDGER.md:92`: the same wording.

**Why it is unclear.** It can be read as needing both, or as "nothing but these two". The intended meaning, which
matches the CENSUS_TABLE rows ("Magma rank ≤ 1 (PARI [1,3]); Fisher Θ₄ rank ≤ 1 (tier C)"), is that either input
alone gives the bound.

These eight are the weakest tier-B rows:
- Magma is closed source and was run through the public online calculator;
- the alternative is itself only tier C.

**Replace with**: "PARI's bound is 3. The bound 1 that the closure needs comes from either of two independent inputs
and from no other source: Magma's `TwoPowerIsogenyDescentRankBound` (closed-source; run on the public calculator), or
Fisher's `Θ₄` argument (tier C)". Mark these eight in CENSUS_TABLE as "B, weakest", with a footnote.

### 6. The root-number promotion fits the LEDGER's own definition of tier D (second kind) (MEDIUM)

**Where.** The `LEDGER.md` row for the root-number closed forms, in section "Tier promotions of 0.9.0", and
`experiments/fibre_arithmetic_and_selmer/parity_barrier/tier_c_w2/PROOF.md:57-100`.

**What the row and the proof say.**
- The row reads: "given Rohrlich 1993 ... read through a PDF-to-text tool, the PDF itself not seen ... formulas of
  Prop. 2(iii), 2(v) and the display of Prop. 3(ii)'s odd case illegible".
- It also uses a "Jacobian-of-a-quartic formula (tier E, from memory)".
- The proof states (H), (TC) and (T5) "from memory (not re-read)". Rizzo was not read.

**Why the tier is wrong.** LEDGER.md:18-21 defines tier D's second kind as an essential step resting on a tier-E
theorem "that the review could not check (as read by AI models, in places through summarising or page readers)".
The local root numbers at 2 and 3 are the essential step, and they come from formulas the record calls illegible.

This is exactly the D(2) case. REV09-T's own programs (which compare the closed forms with PARI's `ellrootno` at many
ratios) are strong evidence but not proof. That is tier D's first kind.

**Fix.** Either
- move it to D (see section c), with the text: "Tier D (second kind): the closed forms agree with PARI's `ellrootno`
  at every ratio tested; the proof rests on Rohrlich 1993, Prop. 2 and 3, whose formulas at p = 2, 3 could not be
  read"; or
- have a person check the four quoted statements against the printed paper, record that in the row, and replace (T5)
  with an explicit isomorphism.

### 7. Review depth and timing behind "tier C" (MEDIUM)

**REV09-T** (`reviews/review_rev09t.md`):
- It started at 17:40 UTC and had all seven verdicts by about 18:15 (final note 18:19).
- In that time it reports, among other things, "Proof read in full (310 lines)" for Lemma F. The seven proofs total
  about 2,100 lines, plus second programs.
- At line 89 it admits its own times were first written as estimates and were wrong.
- Its findings (M1, M2, S1-S4, N1-N5) are real and were acted on. That shows it read something, but forty minutes for
  seven written proofs is not a referee's reading.

**REV25-A** (`reviews/review_rev25a.md`):
- It wrote its G1E verdict from 15:02, with the tier-C verdict at 15:05.
- The 544-slope batch it ran as its own check finished at about 18:45.
- The integrator's note at line 1 acknowledges this.
- G1E's tier C therefore rests on REFG1E and on REV25-A's reading. REV25-A's computational confirmation came after
  its verdict.

**Why it over-claims.** "Checked by separate AI reviews" is true, but readers will assume a depth these logs do not
show.

**Fix.**
- Add a "duration" column (start and end UTC) to the LEDGER's review citations.
- In README:170, "found that all seven hold" becomes "a separate AI review of about 40 minutes found that all seven
  hold".
- In the G1E row, add "REV25-A's own 544-slope batch finished after its verdict; it confirmed the verdict".

### 8. Novelty: inconsistent labels; prior art read only through summarisers (MEDIUM)

**Where.**
- `NOVELTY.md:9`: "**No result here is claimed as new**".
- `NOVELTY.md` §2.15-2.16 nonetheless carry bold **new** labels, for example `NOVELTY.md:384`, "G1-25-1 ... **new**
  (RC-01...)", where "new" means new to the repository.
- `NOVELTY.md` §1 ("Candidates worth a person's attention", lines 58-73) omits G1E, the repository's strongest
  candidate.
- `README.md:127-128`: "A classification was not found in the sources searched".
- `docs/BEYOND_THE_WALL.md:38`: "New: the full 20-class decomposition".

**Why it matters.**
- The README sentence at 127-128 leaves out what `docs/reading/G1E_READER.md:30, 141-142` says plainly: MathSciNet
  and zbMATH were not searched, and BTVA (ANT 16 (2022)), whose method is explicit symmetric differentials on this
  same surface, was read only through a summarising reader.
- If BTVA §7 or a later paper of theirs lists the curves, G1E is a reproof. Nobody in the record has read §7.
- NOVELTY §2.17 (TP-1 to TP-7) gives TP-7 (H⁰(Ṽ, S²Ω) = 0) prior art of "standard facts only", with no comparison to
  BTVA, the obvious place a vanishing of this kind would appear.

**Replace.**
- In NOVELTY, rename the label "**new**" to "**new to this repository**" throughout.
- Add G1E to §1.
- README:127-128 becomes: "A classification was not found in the sources searched. MathSciNet and zbMATH were not
  searched, and Bruin–Thomas–Várilly-Alvarado was read only through an AI summarising reader, so a person should check
  its §7 before this is called new."
- BEYOND_THE_WALL:38: drop "New:".
- TP-7: add "BTVA not compared".

### 9. CITATION.cff is a release behind and drops hypotheses (LOW-MEDIUM)

**Where.**
- `CITATION.cff:14-15`: `version: 0.8.5`, `date-released: 2026-12-04`.
- `CITATION.cff:33-34`: "Seven more items have written proofs at tier C since release 0.9.0 ..., conditional on that
  release's review". The review has passed (README:169-171).
- `CITATION.cff:24`: "the two elliptic quotients of y^2 = F0 F8 GL have rank at least 1 for every ratio". The Lean
  statement requires mn(m² − n²) ≠ 0.
- `CITATION.cff:25`: "census_capstone, reduces every ratio m <= 1000 to 192 pairs". The capstone is about magic
  squares of nine distinct squares (hypotheses `IsMSS` and `Distinct`).
- `CITATION.cff:19-20`: the tier list omits E, W and D's second kind.

**Replace.**
- Version 0.9.0 with the release date.
- "Seven more items have written proofs at tier C since release 0.9.0 (among them Lemma F and H^0(S^2 Omega) = 0),
  passed by a separate AI review (REV09-T)".
- "rank at least 1 for every ratio with mn(m^2 - n^2) != 0".
- "reduces the edge ratio of any magic square of nine distinct squares with m <= 1000 to 192 pairs".
- Add "E: quoted from others; W: withdrawn".

### 10. Release-date placeholders (LOW)

`LEDGER.md:7`, "Release 0.9.0 (<release date>)", and `CHANGES.md:3` (the same placeholder). Fill these in at release;
a placeholder in the tier authority looks unfinished.

### 11. "No hypotheses" (LOW)

**Where.** `README.md:85, 87, 90, 91` ("end to end, no hypotheses") and `README.md:97` ("every counted theorem holds
with no hypothesis").

**Why it over-claims.** The theorems assume `IsMSS` and `Distinct` (the `Nodup` of the nine squares). What is meant is
"no unproved hypothesis".

**Replace with**: "end to end, with no hypothesis beyond the magic square and the distinctness of its squares".

### 12. Scope trimmed in the README summary of the promotions (LOW)

- **Genus 2-4** (`README.md:167-168`): "curves of genus 2–4 excluded over plane curves of low degree". Genus 3 is not
  covered at degrees 4 and 5, according to the low-degree PROOF.md and the LEDGER row. Add: "(genus 3 not covered for
  degrees 4 and 5)".
- **Lemma F** (`README.md:165-166`): "isogenous to a product of 39 atoms in 20 classes". Simplicity of the atoms, and
  hence the class count, is proved over ℚ(m/n), not over its algebraic closure. Add "over ℚ(m/n)".
- **centre_three_split** (`README.md:82`): the Lean requires positive squares (`0 < m i j`). Add "positive" to the
  README statement.

### 13. Tier-E citations: what is missing, and what was stated from memory (LOW)

- **Lemma F row** (LEDGER, "Tier promotions of 0.9.0"): it lists BLR 1.2/8, BLR 9.4/4, Weil and Poincaré. Lemma F's
  PROOF.md (tier-E list near line 163) also uses Vélu's formulas and the I, J formula for the Jacobian of a quartic.
  Add both to the row.
- **Selmer row**: `.../e08_selmer/tier_c_w2/PROOF.md:37-60` says T1-T5 (Silverman X.1.4, X.4 and so on) are "stated
  from memory of the standard texts; they were not re-read in this session". These are textbook facts and I see no
  error in them, but the row should say "standard facts stated from memory".
- **Δ = 1/2 row**: `delta_half/PROOF.md` cites BLR 3.1/2 "as recalled; not re-read". Say so in the row. Loughran–Smeets
  3.11 itself was checked against their own citation.

### 14. BEYOND_THE_WALL.md: a stale snapshot with loose wording (LOW)

- **Line 20**: "the arithmetic is settled one edge ratio at a time for m ≤ 1000". 192 of the 425 are tier B. Write
  "closed" (the census's word), not "settled".
- **Line 38**: Lemma F is listed as tier D, with "New: the full 20-class decomposition". It is tier C since 0.9.0;
  drop "New:" (see finding 8).
- **Lines 41-42**: "needs, in effect, Bombieri–Lang". A proof that no square exists would imply non-density for this
  one surface, not Bombieri–Lang. Write: "a proof that no such square exists would in particular show that the
  rational points of this surface are not Zariski dense, which is open".
- **Lines 86-88**: "no local or Brauer–Manin obstruction can prove there are none". This holds for Ṽ (its rational
  points are dense in the adelic Brauer set because of the known points). It is not proved for the open complement U
  of the degenerate locus, whose Br(U) the same document discusses at line 54. Write: "no local or Brauer–Manin
  obstruction on Ṽ can prove there are none; for the open set U of squares with distinct entries this is not known".
- Mark the file as a 0.8.5 snapshot at the top.

### 15. Headline corollary: "no curve" (LOW)

`README.md:18-19`: "no curve carries infinitely many magic squares of nine distinct squares up to scaling". Write "no
curve on the surface" (as CITATION.cff:31 does). Without it, "curve" could be read as any one-parameter family over a
number field.

The logic itself holds; see (d).

### 16. C1's hypothesis (LOW)

The C1 rows (`LEDGER.md:320`, `docs/RESULTS_INDEX.md:386`) apply Bombieri–Lang to Ṽ. That needs Ṽ of general type,
which is Auel–Singer's result (tier E). The rows should cite it next to the conjecture: "given the Bombieri–Lang
conjecture for Ṽ (of general type by Auel–Singer, tier E)".

Better still, state the hypothesis actually used, which is just non-density: "given that the rational points of Ṽ
are not Zariski dense (which the Bombieri–Lang conjecture predicts)".

### 17. "Confirmed" language for AI reviews (LOW)

In several LEDGER promotion rows and the README, "confirmed by REV09-T" reads as independent confirmation. Prefer
"passed by REV09-T, a separate AI review".

---

## (c) Tier labels I would move

**Down**
- **Root-number closed forms (0.9.0 promotion): C to D, second kind.** See finding 6. The essential local
  computations at 2 and 3 rest on Rohrlich 1993 as read through PDF-to-text, with the relevant formulas recorded as
  illegible. Under LEDGER.md's own definitions that is D(2).
  - Restore C once a person has checked the four quoted statements against the printed paper.
  - The prime-2 factors `w₂` (R-085-PRIME2), proved by hand, can stay at C once their scope is fixed (finding 3).

**Keep, but flag**
- **The 8 Magma/Θ₄ census rows.** Keep tier B, which the definitions allow, but mark them as the weakest B rows
  (finding 5). If the project wants B to mean "open-source computer algebra plus reviewed derivations", these move to
  "B, given Magma or C".
- **The 112 computation-only DM rows and 2 four-point rows.** Keep B only if the tier-B definition says it admits
  derivations nobody but their author has reviewed. Otherwise get them a separate review (finding 4).
- **G1E (C).** Keep it. The corollary and C1 logic hold at C. But the README should not present it under
  "established" (finding 2), and the BTVA §7 check is owed before any novelty claim (finding 8).

**Up**
- None proposed. Nothing at D or below has, in my reading, the separate review that C requires.
- Theorem 9.6 (H⁰(Ṽ, S²Ω) = 0) was already at D as M3-S (REV09-T S3). Its promotion to C is fine. The old D row
  should now point to the C row so the same statement is not listed at two tiers.

**Held at C after reading**
- Lemma F, Δ = 1/2, the generic-rank lower bounds, the E_08 Selmer rule (with its hypothesis), the low-degree
  exclusions (with the genus-3 caveat) and Theorem 9.6.

---

## (d) Things checked that hold

**Lean audit** (`MagicSquareOfSquares/`, `lean_rank/`)
- `sorry` and `native_decide` occur only in comments.
- There are no `admit`, `axiom` declarations, `implemented_by`, `unsafe`, `extern`, `opaque`, `ofReduceBool` or
  `skipKernelTC`.
- `set_option` is used only for linters, `maxHeartbeats`, `maxRecDepth` and `Elab.async`.
- `autoImplicit` is false.
- Pins: Mathlib `0df444a` (v4.36.0) and EllipticCurves `2164fb5`.
- `lean_rank/scripts/axioms_targets.txt` lists only `propext`, `Classical.choice` and `Quot.sound`.
- Kernel decisions use `decide +kernel`.

**Headline statements match README**
- `census_capstone` (`lean_rank/LeanRank/Headline.lean`) takes `IsMSS`, `Distinct` (the `Nodup` of the nine
  squares), `n < m ≤ 1000`, coprimality and the edge-ratio equation in either orientation, and concludes membership
  in the 192-pair list.
- The nine `no_mss_*` chains come in `_abs` and `_abs_rev` pairs, as README says.
- `ThreeSplitStatement` and `SevenTwoPrimeBounded` say what README says, except for the positivity noted in
  finding 12.

**Census arithmetic.** My tally of `docs/CENSUS_TABLE.md`:

| Method | With Lean | Computation only |
|---|---|---|
| Rank 0 | 190 | 78 (18 via L(E,1)) |
| DM on three curves | 28 | 94 |
| DM on F0F8GL | 0 | 18 |
| Four points | 4 | 2 |
| Magma two-cover | 2 | 0 |
| Nine Lean chains | 9 | 0 |
| **Total** | **233** | **192** |

- 233 + 192 = 425, in agreement with README, LEDGER and CENSUS_TABLE.
- The 8 Magma/Θ₄ rows are exactly those README lists.
- The counting rule (a Lean closure counts once, ahead of any computation) is applied consistently, and only the nine
  chains needed it.

**G1E corollary.** The logic holds as stated in LEDGER's row:
- a curve not defined over ℚ has finitely many rational points;
- Faltings disposes of genus ≥ 2;
- G1E lists genus ≤ 1;
- the 16 genus-1 curves over E = 0 are defined over ℚ(i) and have no real point;
- the exceptional curves map to nodes;
- the conics have three distinct entries.

**C1.** Given non-density, finiteness up to scaling follows from the corollary plus the closed subset's components.
The logic is correct.

**Lemma F.** The specialisation argument (Lemma 4.1 with E1′) and F2 (Frobenius at 12201/7360) are sound.
Kani–Rosen is proved inline.

**Δ = 1/2.** Sound, given LS 3.11.

**Generic-rank lower bounds.** These need only the specialisation homomorphism and Mazur. Sound.

**Theorem 9.6.** The passage from H⁰(V^sm, S²Ω) = 0 to Ṽ (via a dense open subset) is correct.

**LEDGER wording now right**
- M3-12c (`LEDGER.md:246`).
- The Selmer row now carries its "coprime, m − n odd" hypothesis.
- The "31 gaps" count is fixed (`LEDGER.md:341`).

**Honest caveats already present**
- `docs/reading/G1E_READER.md:30, 137-138, 141-144`: MathSciNet and zbMATH not searched; Lemma GL is about the generic
  line; BTVA read through a summariser; no single-file proof.
- The tier-E section's "not read by anyone" annotations.
- REV09-T's own admission that its first timings were wrong.
