Written by an AI model (g1p), not read by a person. Run 20, 2 December 2026 (UTC). Nothing here changes a census
count; nothing was sent anywhere; the repository and the paper were not touched.

Corrected after the separate review REF20A ([reviews/review_ref20a.md](../../../reviews/review_ref20a.md)) by the
integrator i20 (an AI model, run 20, 2 December 2026): its S-2 (the Kepler71 row) and four nits (the Rome–Yamagishi row,
the analogue over `ℚ(i, √d)` and over ℚ(i), the M3-10 citation, the layout of the zero cells); each is listed in
`../README.md`. Wording fixes after the pre-publication review REF20B (i20) are listed there too.

# G1P: the conditional finiteness statement C1, its prior art, and the rational points of the 16 curves of genus 1

**C1** (a conditional statement, not a theorem of ours). *Assume the Bombieri–Lang conjecture for `Ṽ` (or `V`) over
ℚ, and that the 16 centre curves are the only curves of genus 1 on `Ṽ`. Then there are only finitely many 3×3 magic
squares of nine distinct squares, up to scaling.*

## 0. Bottom line

1. **Prior art.** The implication is known in substance. The cuboid analogue is in print (Stoll–Testa, §7, Question
   7.5 and the remark later in §7, after Lemmas 7.6–7.7). For this surface the skeleton "non-density + control of the curves of genus 0 and 1 ⇒
   finiteness" was written by Kepler71's Codex note of 14 September 2026 (§6), which the repository's novelty register
   does not cite for DES-27. Lang's prediction for this surface is stated by Rome–Yamagishi (2024) and by
   Várilly-Alvarado's survey, without the conditional conclusion. The exact form C1 (M3-12 for genus 0, "only the
   16" for genus 1) is already in the repository: `MOONSHOT_M3.md` §11.6 (30 November 2026), building on
   `XEXC_CURVES.md` §5 (DES-27) and M3-1. In the sources searched, C1 in this exact form appears nowhere outside the
   repository. Section 1 has the table.
2. **Proof of C1** (§2): a short proof, given M3-12 (tier C), Faltings' theorem (tier E) and two facts checked
   here in exact arithmetic: no centre curve is defined over ℚ, and nodes have three zero entries. Bruin–Thomas–
   Várilly-Alvarado's finiteness is not used, and neither is Lang's strong form.
3. **The 16 curves** (§3; `scripts/`, three programs, all "# matches"). The 16 components `C_ε` of `V ∩ {centre = 0}`
   are each defined over ℚ(i) and not over ℚ. They form 8 Galois orbits of size 2 and have no real point, so they have
   no rational point. Each is isomorphic over ℚ(i) to `C0: w² = u² + v², z² = u² − v²`, and `C0 ≅ E: y² = x³ − x` over
   ℚ. `E(ℚ(i)) ≅ ℤ/2 × ℤ/4` (rank 0 by my own exact 2-descent, which also gives rank 0 over ℚ, and by PARI; torsion by
   reduction modulo `2 + i` and `3 + 2i`). So each `C_ε` has exactly 8 points over ℚ(i). Across the 16 curves these
   are exactly the **64 nodes** of `V` over the triple points `(0:1:0)`, `(0:0:1)`. Each has three zero entries and at
   most three distinct entries. **None is a magic square of nine distinct squares, even over ℚ(i).**
4. **What C1 does not give** (§4): emptiness, any effective bound, anything unconditional. Over fields `ℚ(i, √d)`
   with `d` a congruent number, the analogue of C1's conclusion is false: `U(ℚ(i, √d))` is infinite (Auel–Singer
   Prop. 3.4); the proof breaks at step 5, since the 16 curves are defined over `ℚ(i)` and have positive rank there.

Tiers. §2 is a written proof whose own computational steps are exact scripts I ran (`scripts/centre_curves.py`).
It rests on M3-12 (tier C, read by no person) and on Faltings (tier E), and it is conditional on the two hypotheses
of C1. §3 has the same status, resting on standard theorems quoted from memory (Silverman's reduction lemma VII.3.1,
the 2-descent of X.1.4, and the rank of `E` over a quadratic field). Both were candidates for tier C when written; since then the separate review REF20A
(`reviews/review_ref20a.md`) has checked both, and `LEDGER.md` lists them at tier D.

## 1. Prior art (searched 2 December 2026, extending `NOVELTY.md`, `docs/REFERENCES.md`, `PRIOR_ART_TABLE.md` and the
paper's search paragraph of 1 December 2026; nothing listed there was searched again)

| source (date; how read) | exact statement, where | relation to C1 |
|---|---|---|
| Stoll–Testa, *Curves on the surface of cuboids*, arXiv:1009.0388 (Math. Comp.); the arXiv PDF through a fetch tool, this run | §7, Question 7.5: "Are all the curves of (geometric) genus at most 1 on S contained in G?"; later in §7, after Lemmas 7.6–7.7: "So the Bombieri-Lang conjecture would then imply that there are only finitely many distinct rational cuboids (up to scaling)." | **The same implication for the cuboid surface** (2010). C1 is its analogue for `Ṽ`; z30 had already said so (DES-27). |
| Kepler71, `THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md` §6 (git 14 Sep 2026; repository public by 26 Sep 2026; head d18639c unchanged on 2 Dec 2026; AI-written (Codex), unrefereed; read in the clone `/home/claude/untrusted/i17a/k71`) | "Proposition. If `U(ℚ)` is not Zariski dense in `X` [smooth model of the surface of squares; `U` = distinct non-zero cells], its infinitude is possible only through a curve of geometric genus 0 or 1 with infinitely many rational points in `U`" (translated), with Faltings and the Galois-conjugate argument; then route (7): non-density + control of points on the curves of genus 0 and 1 ⇒ `#𝓜 < ∞` | **The skeleton of C1 for this surface**, about 2.5 months before `XEXC_CURVES.md` §5. It has no list of curves; its hypothesis is non-density of `U(ℚ)`, which it says Bombieri–Lang predicts. **Not cited in NOVELTY's DES-27 row** (which cites only Kepler71's stronger explicit conjecture): a correction for the integrator. |
| Kepler71, `FABLE_BOMBIERI_LANG_V_2026-09-15.md` §3; `FABLE_CLOSING_INFINITY_2026-09-14.md` §5; `FABLE_INTEGRAL_POINTS_2026-09-14.md` (Vojta/BL item) (same clone) | "BL_V, explicit form", a hypothesis: `V(ℚ)` = the 256 points over `O` ∪ the ℚ-points of the 128 conics, with a chain of steps; "(BL) `V(ℚ)` lies in a finite explicit list of curves (all degenerate)"; "if non-density of `V(ℚ)` were proved, finiteness would reduce to the finite list of curves of genus 0 and 1 (BTV: finite, no list)" | A stronger conjecture (emptiness modulo the conics), and the same reduction again. No hypothesis on the curves of genus 1 is isolated. |
| Rome–Yamagishi, arXiv:2406.09364v2 (June/Sep 2024; Res. Number Theory 11 (2025)); arXiv HTML through a fetch tool | Intro: "A deep conjecture of Lang predicts that this surface contains only finitely many curves of genus 0 or 1" and "that outside of these curves it has only finitely many rational points"; the surface "contains curves of genus 0 or 1 which do not correspond to magic squares" | Lang's prediction for `V`, with the observation that the known low-genus curves are degenerate. The conditional conclusion is not drawn. With Várilly-Alvarado's survey (c. 2020–21), the earliest close statements found. |
| Várilly-Alvarado, *The geometric disposition of Diophantine equations* (survey; NSF PAR record 10339137; cited as [VA21] by Rome–Yamagishi); through a fetch tool | §4.3: Lang's Conjecture 4.1 "predicts that M contains only finitely many curves of genus 0 or 1 and that outside these curves it has only finitely many Q-points"; known rational points are degenerate; "perhaps there are no 3×3 magic squares of squares" | Same prediction, no conditional statement |
| Auel–Singer, arXiv:2609.09351v1 (Sep 2026); **the whole PDF text** (0–130,097 characters, two chunks) through a fetch tool, this run (earlier reads stopped at 100,000) | §1.1: BL "predicts that the rational points of Ṽ and V are contained in a Zariski closed subset"; it is "still not enough". Intro: by Faltings, only curves of genus 0, 1 can carry infinitely many points. Prop. 3.3: the `M = 0` section splits over ℚ(i) into 16 smooth elliptic curves `≅ y² = x³ − x` (Magma). Prop. 3.4: infinitely many points of `U` with `M = 0` over `ℚ(i, √d)`, `d` congruent. **Remark 3.5**: `y² = x³ − x` has Mordell–Weil group `ℤ/2 ⊕ ℤ/4` over ℚ(i) (cited to the LMFDB), so there is no magic square of squares with `M = 0` over `ℤ[i]`; "previously proved by Sallows", citing Boyer's website | No conditional finiteness statement anywhere in the paper. **Remark 3.5 is prior art for §3 here** (the ℚ(i)-points); `MOONSHOT_M3.md` §2 (M3-3, item 2) cites "Auel–Singer, Propositions 3.3–3.5 as read", but its §5 (M3-10) does not cite Remark 3.5, and its §8 lists "the `Q(i)`-points of the centre-zero curves (M3-10)" as added there. |
| Bruin–Thomas–Várilly-Alvarado, arXiv:1912.08908v3 (ANT 2022); the arXiv PDF, whole, through a fetch tool | Theorem 1.5 (algebraically quasi-hyperbolic); "Lang" only in a reference title; §7: the surface is "out of range of current computational techniques" | No conditional statement. Not used by C1. |
| This repository: `XEXC_CURVES.md` §5 (27 Nov 2026; DES-27, review z30 "routine"); `MOONSHOT_M3.md` M3-1, §10.5 consequence 3, **§11.6** (30 Nov 2026); paper v3, §1 ("by the Bombieri–Lang conjecture its rational points should lie, up to finitely many, on its curves of geometric genus 0 and 1") | §11.6: "If (a) is empty (which is the hypothesis (H) for genus 1), Bombieri–Lang gives: only finitely many 3×3 magic squares of nine distinct rational squares up to scaling." | **C1 itself**, tier D, unreviewed. §2 below writes it out with every hypothesis. |
| Bremner, Acta Arith. 88 (1999), p. 296 (the text `/home/claude/untrusted/bremner/b99.txt`, read) | A magic square of squares with centre 0 over `ℚ(i, √(µ³ − µ))` | The first appearance of the centre curves that I found (a family over the function field of `y² = µ³ − µ`). Checked to lie on `V` (`centre_curves.py` 0d). No finiteness statement. |
| Bremner, Acta Arith. 99 (2001) (IMPAN's CC-BY PDF through a fetch tool) | K3 surface of a seven-square configuration; rational curves of low degree on it; ranks over ℚ(λ), ℚ(µ) | Not about `V`'s curves of genus 1 or Bombieri–Lang |
| Robertson, Math. Mag. 69 (1996) (not opened; Auel–Singer's description) | magic squares of squares as points on a congruent-number curve in arithmetic progression | Another link to `y² = x³ − n²x`; not C1 |
| Boyer, Math. Intelligencer 27 (2005); multimagie.com | not opened (paywall; site refused, as in earlier runs) | unknown; Auel–Singer credit "Sallows" there for the ℤ[i] statement |
| MagicNumbers, `research.html` (index read through a fetch tool, 2 Dec 2026; latest record 4 Oct 2026; the JSON export and per-record pages refused) | conic classification (12 Sep); "Low-genus classification: bounded feasibility assessment" (12 Sep, an open gap); "Near-miss curve phase" (28 Sep, genus-5 and congruent-number curves) | Nothing on Bombieri–Lang in the index. p18 had read the low-genus records: genus 1 not classified. |
| Clark thesis code, github.com/epicaleb7/clark_msos_2026 (head c7466c6, unchanged; clone `/home/claude/untrusted/i17a/clark_msos_2026`) | `chapterIII/C1_Degeneracies/QQ zeta8/C1_OneZero_output.txt`: case `e = 0` (centre) gives 16 prime components over ℚ(ζ8) | An independent (Magma) count of the 16 curves; no Bombieri–Lang |
| senamakel/math-superagent (single commit, git 1 Sep 2026; AI-generated; clone `/home/claude/untrusted/p18/senamakel`) | `research/approaches/resolve-magic-surface-birational.md`: "κ = 2 … Bombieri-Lang … gives finiteness of X̃(Q)" | **False as written** (the 128 conics carry infinitely many rational points). Its own note `kodaira-bombieri-lang-not-an-emptiness-route` says BL gives no finite check. Not C1. |
| zbMATH Open API (through a fetch tool): `ti:magic & ti:squares & py:2020-2026` (all four 100k-character pages), `"magic" & "Bombieri"` | further titles: Pirsic, Math. Semesterber. 67 (2020); Coumbe, JP J. Algebra Number Theory Appl. 63 (2024); Weisenberg (2023); Rome–Yamagishi (2025); nothing with Bombieri–Lang and magic squares | none about C1 (titles and zbMATH summaries only) |
| MathOverflow / Math.SE (web searches; the Stack Exchange API is refused by the proxy); GitHub code search (6 queries) and repositories pushed since 25 Nov 2026; web search for December 2026 preprints | aggregator lists of open problems; `przchojecki/agentic-erdos` (Erdős problem 782, a Bombieri–Lang conditional of Cilleruelo–Granville, not this problem) | nothing about C1 |

**Not reachable or not searched:** arXiv search and listing pages (refused for curl; abstract and PDF pages read
through the fetch tool), MathSciNet, multimagie.com, the MagicNumbers records themselves, Semantic Scholar (the paper's
search used it on 1 December 2026; not repeated).

**Suggested register changes** (for the integrator, not made here). DES-27 and M3-1: add the Kepler71 Codex note of
14 September 2026 as an earlier statement of the skeleton for this surface, and Rome–Yamagishi and Várilly-Alvarado's
survey as statements of Lang's prediction for it. M3-10: add Auel–Singer's Remark 3.5 (`E(ℚ(i)) ≅ ℤ/2 ⊕ ℤ/4`) as earlier.
Wording: "C1 is the analogue for `Ṽ` of Stoll–Testa's remark; the reduction is routine (Kepler71, September 2026);
what is specific here is the list: M3-12 for genus 0 and the 16 curves for genus 1."

## 2. The proof of C1, with every hypothesis

**Set-up** (as in `MOONSHOT_M3.md` §10 and the paper). `z_{ij}`, `i, j ∈ {−1, 0, 1}`, coordinates on `ℙ⁸`;
`V = {z : z_{ij}² = E + iα + jβ for some (E, α, β)}`, cut out by the six quadrics written in
`scripts/centre_curves.py`. In the square `[[E−α, E+α+β, E−β], [E+α−β, E, E−α+β], [E+β, E−α−β, E+α]]` all eight line
sums are `3E` (check 0a). `π: V → ℙ²` is the `(ℤ/2)⁸`-cover branched on the nine cell lines. `ρ: Ṽ → V` is the
minimal resolution of the 256 nodes (32 over each of the 8 triple points of the arrangement; MOONSHOT §10.1 (1);
Auel–Singer §1.3). `U ⊂ V` is the open set where the nine values `z_{ij}²` are pairwise distinct.

**Facts used, with their status.**

- (F1) `V` is an irreducible complete intersection of six quadrics in `ℙ⁸`. Its only singularities are the 256 nodes
  (A₁). `ρ` is an isomorphism off the 256 exceptional curves `𝓔_x`. Sources: Auel–Singer (abstract, §1, Theorem 2;
  tier E); MOONSHOT M3-L (10.1 (1)).
- (F2) `Ṽ` is minimal of general type. `K_V = O_V(2·6 − 9) = O_V(3)` by adjunction, and A₁ points are canonical, so
  `K_Ṽ = ρ*O_V(3)` is nef and big with `K² = 9·64 = 576 > 0`. Sources: Auel–Singer, introduction ("The resolution Ṽ
  is of general type") and Theorem 2 (`q = 0`, `p_g = 111`, `K² = 576`, `c₂ = 768`); the repository: `MOONSHOT_M3.md`
  M3-2 (1); G1C §1 (`K_V = π*O(3/2)`); the paper v3, §1. (F2) only makes the hypothesis (BL) below an instance of the
  Bombieri–Lang conjecture; the proof uses (BL) as stated.
- (F3) **M3-12** (tier C; `MOONSHOT_M3.md` §10.5; paper v3, Theorem 1). Over `ℚ̄`, the irreducible curves of geometric
  genus 0 on `Ṽ` are exactly the 256 `𝓔_x` and the strict transforms of the 128 conics over the lines `α = 0` and
  `β = 0`. The points of those conics have entries `E, E ± β` (resp. `E ± α`), each three times: at most 3 distinct
  values. So the conics lie in `V ∖ U` (Auel–Singer Prop. 3.1, their family `Z₃`).
- (F4) **Faltings' theorem** (tier E): a smooth projective geometrically irreducible curve of genus ≥ 2 over ℚ has
  finitely many rational points.
- (F5) **The 16 centre curves** (§3, `centre_curves.py` checks 1–3, exact). `V ∩ {z₀₀ = 0} = ⋃_ε C_ε`, with
  `C_ε = {z₀₀ = 0, z_{−a} = ε_a·i·z_a (a ∈ {10, 01, 11, 1−1}), z₁₁² = z₁₀² + z₀₁², z₁,₋₁² = z₁₀² − z₀₁²}`. Each `C_ε` is
  smooth of genus 1 and defined over ℚ(i). Complex conjugation maps `C_ε` to `C_{−ε} ≠ C_ε`, and
  `C_ε ∩ C_{−ε} = ∅`. So no `C_ε` is defined over ℚ, and `C_ε(ℝ) = ∅`. The same holds for the strict transforms
  `C̃_ε ⊂ Ṽ`: `ρ` is defined over ℚ, `C̃_ε → C_ε` is an isomorphism (`C_ε` is smooth), and a real point of `C̃_ε` would
  map to one of `C_ε`.
- (F6) A node has three zero entries (three cells in arithmetic progression vanish over a triple point), so it is
  not in `U` (`centre_curves.py` 6c for the 64 nodes on the centre curves; for all nodes, MOONSHOT §10.1 (1)).

**Hypotheses of C1, made precise.**

- (BL) `Ṽ(ℚ)` is not Zariski dense in `Ṽ`. This is the Bombieri–Lang conjecture (weak form: non-density) for the
  surface of general type `Ṽ`. *Equivalently* `V(ℚ)` is not dense in `V`: `ρ` restricts to a bijection
  `(Ṽ ∖ ⋃𝓔_x)(ℚ) → (V ∖ nodes)(ℚ)`. If `Ṽ(ℚ) ⊂ Z` with `Z` proper closed, then `V(ℚ) ⊂ ρ(Z) ∪ {nodes}`. If
  `V(ℚ) ⊂ W` with `W` proper closed, then `Ṽ(ℚ) ⊂ ρ⁻¹(W)`, a proper closed subset because `ρ` is birational. So
  "BL for `Ṽ` (or `V`)" is one hypothesis.
- (H16) Every irreducible curve of geometric genus 1 on `Ṽ_ℚ̄` is one of the 16 curves `C̃_ε`.

**Theorem (C1).** Under (BL) and (H16), `U(ℚ)` is finite. Hence there are only finitely many 3×3 magic squares of
nine pairwise distinct rational (equivalently, integer) squares up to multiplication by a non-zero rational number.

*Proof.*
1. *Dictionary.* A magic square `M` with `M_c = a_c²`, `a_c ∈ ℚ`, gives the point `(a_c) ∈ V(ℚ)` (the magic squares
   form the 3-dimensional space of the Lucas form; checks 0a, 0b). Distinct entries put the point in `U`. Suppose
   `M′ = λM` with `M′_c = a′_c²`. Then `λ = (a′_c/a_c)²` for any `c` with `a_c ≠ 0`, so `λ = μ²` with `μ ∈ ℚ` and
   `a′_c = ±μ a_c`: the same point of `ℙ⁸` up to the signs of the coordinates. So distinct squares up to scaling give
   distinct points of `U(ℚ)/{±1}⁹`, and it suffices to prove that `U(ℚ)` is finite.
2. *The closure.* Let `Z` be the Zariski closure of `Ṽ(ℚ)` in `Ṽ`. It is defined over ℚ, and by (BL) `Z ≠ Ṽ`. So `Z`
   is a finite set of closed points together with finitely many curves `Z₁, …, Z_k`, each irreducible over ℚ. Each
   `Z_j(ℚ)` is dense in `Z_j`, otherwise the closure would be smaller; in particular `Z_j(ℚ)` is infinite.
3. *Each `Z_j` is geometrically irreducible.* Otherwise its geometric components `W₁, …, W_r`, `r ≥ 2`, are permuted
   transitively by `Gal(ℚ̄/ℚ)`. A rational point is fixed by the group, so it lies on every `W_i`. Hence
   `Z_j(ℚ) ⊂ W₁ ∩ W₂`, a finite set: a contradiction.
4. *Each `Z_j` has geometric genus ≤ 1.* The normalisation `ν: Z̃_j → Z_j` is defined over ℚ and is an isomorphism
   over the smooth locus. So all but finitely many points of `Z_j(ℚ)` lift to `Z̃_j(ℚ)`, which is therefore infinite.
   By (F4), `g(Z̃_j) ≤ 1`.
5. *Genus 1 does not occur.* By (H16), `Z_j ⊗ ℚ̄ = C̃_ε` for some `ε`. But `Z_j` is defined over ℚ and `C̃_ε` is not:
   complex conjugation moves it (F5). (Alternatively: `C̃_ε(ℝ) = ∅`, so `Z_j(ℚ) = ∅`.)
6. *Genus 0.* By (F3), `Z_j ⊗ ℚ̄` is an exceptional curve `𝓔_x`, with `ρ(Z_j) = {x}` a node, not in `U` (F6). Or it
   is the strict transform of one of the 128 conics, and then `ρ(Z_j) ⊂ V ∖ U`.
7. *Conclusion.* Let `P ∈ U(ℚ)`. `P` is not a node (F6), so `P = ρ(P̃)` for a unique `P̃ ∈ Ṽ(ℚ) ⊂ Z`. By step 6,
   `P̃` lies on no `Z_j`, so it is one of the finitely many isolated points of `Z`. ∎

**What is used, and what is not.** Only the weak form of the conjecture (non-density) is used, not Lang's
exceptional-set form. Bruin–Thomas–Várilly-Alvarado's finiteness of curves of genus ≤ 1 is not used. Of the
hypothesis on genus 1, only this is used: no curve of geometric genus 1 that is defined over ℚ and has infinitely
many rational points meets `ρ⁻¹(U)`. (H16) is a convenient sufficient form. M3-12 is used in the same weak way;
before M3-12 this was hypothesis (H) of `XEXC_CURVES.md` §5. The curves "not defined over ℚ" and the 256 nodes enter
only through steps 3, 5, 6 and 7.

**What would falsify it.** The implication is formal. A failure would have to come from (F3), if M3-12 were wrong
(a rational curve meeting `U`), or from (F5), which is checked here in exact arithmetic. A curve of genus 1 over ℚ
with infinitely many points in `U` would refute (H16), not the implication.

## 3. The 16 curves: fields of definition, Galois orbits, rational points

Scripts (in `scripts/`; run with `python3 -I`; outputs `*.txt`; all end in "# matches"):
`centre_curves.py` (SymPy, exact, 27 s), `descent_qq.py` (pure Python, integers only, about 4 minutes) and
`pari_check.py` (PARI 2.17.4, seconds).

**Where the repository has it.** `MOONSHOT_M3.md` §5 (M3-10) and §11.5 compute it with
`moonshot_m3_bombieri_lang/ranks.py` on the model `y₁² = t² − 1, y₂² = t` (fibre `x = i` of the `ℙ¹ × ℙ¹` model, so
`y₁² = s⁴ − 1`). Ranks come from PARI's `ellrank` on `y² = x³ + 4x` and `y² = x³ − x` and their twists by −1, the
torsion over ℚ(i) from PARI's `elltors`, and there are 8 points with `s ∈ {0, ∞, ±1, ±i}`. M3-10 says "not certified
by a second system". `XEXC_CURVES.md` §2 states rank 0 over ℚ(i) as classical, not recomputed. Auel–Singer's Remark
3.5 has `ℤ/2 ⊕ ℤ/4` from the LMFDB. (The brief's "M3-16/17" are the degree exclusions; the rank is M3-10.)

**Results** (each with the check that proves it):

1. *The components.* `(six quadrics, z₀₀)` and `J = (z₀₀, z_{−a}² + z_a², z₁₁² − z₁₀² − z₀₁², z₁,₋₁² − z₁₀² + z₀₁²)`
   span the same space of quadrics (check 1). Since `z_{−a}² + z_a² = (z_{−a} − i z_a)(z_{−a} + i z_a)` (2b), the
   section is the union of the 16 `C_ε`, `ε ∈ {±1}⁴`. Each lies on `V` (2a), and each is the image of
   `C0: w² = u² + v², z² = u² − v²` under `(u, v, w, z) ↦ (z₁₀, z₀₁, z₁₁, z₁,₋₁)`, `z_{−a} = ε_a i z_a`, `z₀₀ = 0`.
   `C0` is smooth by the Jacobian criterion (2c), so it is a smooth complete intersection of two quadrics: genus 1.
2. *Fields and Galois orbits.* Each `C_ε` is defined over ℚ(i), and conjugation sends `C_ε ↦ C_{−ε}` (3a). There are
   **8 orbits of size 2, and no curve is defined over ℚ**. `C_ε ∩ C_{−ε} = ∅` (3b), hence **no ℚ-point and no real
   point**, on `V` or on `Ṽ`.
3. *Model.* `C0` is defined over ℚ and isomorphic over ℚ to `E: y² = x³ − x`. The conic parametrisation
   `(u : v : w) = (1 − t² : 2t : 1 + t²)` gives `Z² = t⁴ − 6t² + 1` (4a). The map
   `(t, Z) ↦ ((Z + t² − 1)/2, t(Z + t² − 3)/2)` and its inverse `(x, y) ↦ (y/(x − 1), 2x + 1 − y²/(x − 1)²)` compose
   to the identity (4b, 4c). The invariants give `I = 48`, `J = 0` (4d). PARI's `ellfromeqn` with `ellisisom` agrees
   (`pari_check.py` 1). The repository's model `y² = x³ + 4x` is isomorphic to `E` over ℚ(i) but not over ℚ
   (`pari_check.py` 4).
4. *Rank 0 over ℚ(i).* For `K = ℚ(√d)`, `E(K) ⊗ ℚ ≅ E(ℚ) ⊗ ℚ ⊕ E^{(d)}(ℚ) ⊗ ℚ` (the ±1-eigenspaces of
   conjugation; standard, from memory). For `d = −1`, `E^{(−1)}: −y² = x³ − x` is isomorphic to `E` over ℚ by
   `x ↦ −x` (`pari_check.py` 2). So `rank E(ℚ(i)) = 2·rank E(ℚ)`, and **rank E(ℚ) = 0** in three ways:
   - (a) **My own complete 2-descent** (`descent_qq.py`). Of the 16 pairs in `⟨−1, 2⟩²`, 8 fail at ℝ and 4 have no
     primitive solution modulo `2²` or `2³` (an exact certificate of ℚ₂-insolubility). The 4 that remain are the images
     of `E[2]`. So `Sel₂ = E[2]`-image, and the rank is 0. Controls with the same code: `d = 2, 3` keep 4 (rank 0),
     and `d = 5` keeps 8 (rank 1; 5 is a congruent number).
   - (b) PARI: `ellrank` gives `[0, 0]` for `E` and for `elltwist(E, −4)`, and `ellanalyticrank` gives 0 with
     `L(E, 1) = 0.65551438857…`. With Coates–Wiles (CM curve; quoted) this is a third route. PARI 2.17's `ellrank`
     does not accept curves over number fields, so no direct rank over ℚ(i) from it.
   - (c) The classical theorem: 1 is not a congruent number (Fermat: `x⁴ − y⁴ = z²` has only trivial solutions; quoted).
5. *Torsion over ℚ(i).* `#Ẽ(𝔽₅) = 8` at `𝔭 = 2 + i` (good reduction; `Δ = 64`), so the prime-to-5 torsion has order
   ≤ 8 (Silverman VII.3.1(b), from memory). `#Ẽ(𝔽₁₃) = 8` at `3 + 2i` rules out 5-torsion. The 8 points
   `O, (0,0), (±1, 0), (i, ±(1 − i)), (−i, ±(1 + i))` lie on `E`, and `2·(i, 1 − i) = (0, 0)`. So
   **`E(ℚ(i)) ≅ ℤ/2 × ℤ/4`** (5a–5c; PARI `elltors` over ℚ(i): order 8, `[4, 2]`, `pari_check.py` 3). This agrees with
   Auel–Singer's Remark 3.5 and the repository's M3-10.
6. *The points.* `C0(ℚ(i))` consists of exactly the 8 points `(1 : 0 : ±1 : ±1)` and `(0 : 1 : ±1 : ±i)`, all with
   `uv = 0` (6a). On `V` the 16 × 8 points are **64 distinct points**: the **32 + 32 nodes over the triple points
   `(E : α : β) = (0:1:0)` and `(0:0:1)`** (6b, 6d). Each has **three zero entries** (in the layout of the Lucas square,
   the centre and two opposite corner cells; in the index grid `(i, j)` of `G1B_NOTE.md`, the progression
   `(0, −1), (0, 0), (0, 1)` over `(0:1:0)` and `(−1, 0), (0, 0), (1, 0)` over `(0:0:1)`) and at most three distinct
   entries (6c). On `Ṽ` each `C̃_ε` has 8 points over ℚ(i), lying on the exceptional curves over these nodes. The
   ramification points of `C_ε → (centre line)` over `α = ±β` need `√2`, so they are not ℚ(i)-points. **No point of the
   16 curves is a magic square of nine distinct squares, over ℚ (there are no points) or over ℚ(i).**
7. *Kill test.* Searching `u, v ∈ ℤ[i]` with `|Re|, |Im| ≤ 8`, and all Gaussian square roots `w, z`, finds only the 8
   points (7). A ninth point would contradict rank 0. Positive control: the same code on
   `w² = u² + 5v², z² = u² − 5v²` (Jacobian `y² = x³ − 25x`, rank 1) finds `(u, v) = (41, 12)` (7c).
   Controls on `V` itself: Bremner's centre-0 family lies on `V`, while Sallows' near-miss and a random point do not
   (0d–0f).

**Not done here.** Magma was not used: PARI, SymPy and my own descent suffice, and no lease was taken. Nor is there a
proof of rank 0 over ℚ(i) by a descent over ℚ(i) itself; it goes through the twist decomposition (4).

## 4. What C1 does not give

1. **No unconditional statement.** The Bombieri–Lang conjecture is open for surfaces. Of the known cases (curves,
   Faltings; subvarieties of abelian varieties, Faltings; Bogomolov-type situations, which control curves, not
   points), none covers `Ṽ`: `q = 0`, `Ṽ` is simply connected (Auel–Singer, as reported in `MOONSHOT_M3.md` M3-2 (3); not re-read here), and `K² = 576 < c₂ = 768`. The
   same remarks are in Stoll–Testa §7 for cuboids and in Kepler71's chain, step 6.
2. **(H16) is not proved.** What is known (tier D): no curve of genus 1 other than the 16 lies over a plane curve of
   degree ≤ 5 (M3-16/17, G1-Q4, G1-Q5). Every other one has degree `d ≤ 152` given Miyaoka's Remark G (G1-B, confirmed
   by REFG1B) and passes through a node (G1-E, also given Remark G). The rank-locus computation T2 is evidence modulo primes only, and
   REF17's plan P1–P7 would make it a proof. C1 needs (H16) only for curves defined over ℚ with infinitely many points.
3. **No emptiness.** The conclusion is "finitely many", which includes none and includes some. The isolated points
   of `Z` are not controlled by any conjecture of this family (MOONSHOT M3-3).
4. **No effective bound** on the number or the height of the squares. Both the conjecture and the use of Faltings in
   step 4 are ineffective. An effective Vojta-type height inequality would be needed (M3-3 (4)); none is known or
   standard.
5. **Not over other number fields as stated.** Over `K ⊇ ℚ(i)` the centre curves contribute `E(K)`. Over
   `ℚ(i, √d)`, `d` congruent, `U(K)` is infinite (Auel–Singer, Prop. 3.4). The analogue of C1 over `K` needs, in
   addition, rank 0 of `y² = x³ − x` over `K`. Over ℚ(i) itself it has rank 0 and only nodes (§3), so the analogue
   holds over ℚ(i), assuming Bombieri–Lang for `Ṽ` over ℚ(i) and (H16).
6. **Nothing about other configurations** (seven or eight squares, other surfaces), and nothing about the census or
   the ratios.

## 5. Files

- `G1P.md` (this file)
- `scripts/centre_curves.py`, `scripts/centre_curves.txt`
- `scripts/descent_qq.py`, `scripts/descent_qq.txt`
- `scripts/pari_check.py`, `scripts/pari_check.txt`
- Report: `/home/claude/conductor/reports/g1p.md`
