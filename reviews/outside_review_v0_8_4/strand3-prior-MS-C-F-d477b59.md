> Integrator's note (I25, release 0.8.5): written by an AI model (an outside AI session), not read by a person; copied unedited below this note (received file sha256 d056b1675c8afcf4…).

# Strand 3 report — PRIOR citation audit, MS Theorem D + L5, barriers C and F

**Pin:** `d477b59b11c12ac936e94116062c0e4964ad58eb` (Release 0.8.4, origin/main HEAD).
All repo facts below are at this pin, read from a read-only `/tmp` extraction
(`git archive d477b59`). The live checkout at `~/workspace/mssq3-v6-claims`
(HEAD `44bf07b80de408154d1fcd5953260725068c32be`) was **not** modified.
No pushes, commits, tags, emails, or messages were made. The owner authorized code
and git work explicitly on Dec 3, 2026; that authorization did not
cover pushes/commits/tags/messages.

**Evidence discipline.** Every claim is sorted kernel-checked / computed /
prose-only and the sort is kept visible. A source is labelled **read directly**
only when its primary text was read in this task (arXiv ID/version and sections
stated). Everything else is labelled model-assisted / second-hand / unread.
No bound or constant from a source not read in primary form is cited as
verified. Harari's primary text is paywalled/unread and is not upgraded.
Everything AI-written is tier D unless a person read it. All notes read here
(PRIOR, MS, LEMMA_F_NOTE, the wall document, NOTE_4DEC_PART2) are AI-written,
tier D, unread by a person.

**Toolchain actually present (verified Dec 3–4, 2026):** Python 3.12.3,
SymPy 1.12, mpmath 1.2.1, numpy 1.26.4. **Missing:** sage, gp (PARI), magma,
lean, lake, elan, singular, msolve; `cypari2` and `flint` imports fail. All new
computation in this strand is therefore SymPy exact rational-function
arithmetic only, single program, unchecked by a second implementation except
where §5 (Part-2 addendum) records the independent PARI cross-check.

**Context read in full:** `~/workspace/user/files/PRIOR.md` (420 lines, Dec 3,
2026); `~/workspace/user/files/MS.md` (1102 lines, focus §§7–16);
`~/workspace/user/files/LEMMA_F_NOTE.md`; `~/workspace/user/files/Magic_squares_of_squares_past_the_wall-d366f7ce.md`
(wall document, Dec 4, 2026); `~/workspace/mssq3-v6-claims/reviews/blockers-A-to-F-research.md`
plus the owner-feedback addendum of Dec 3, 2026; `~/workspace/user/files/NOTE_4DEC_PART2.md`
(§1 read in full for the Part-2 addendum, §5 below; §§2–4 skimmed for scope only).

**Established corrections applied, not relitigated:** (1) Salberger's bound
does not carry over as stated (non-singular surface in P³, off lines;
inapplicable as a citation to the singular complete intersection in P⁸;
rational curves, not genus-2 curves, are what would need removing). (2) Br(U)
is supported for finite subgroups per Harari's formal lemma (secondary reading
only); full "dead" is unestablished. (3) MS's "Theorem D" (density) is NOT the
repo's Theorem D (class descent), and MS's "L5" is NOT the repo's LL5 — rename
before release. (4) All six hard extended-census rows already have tier-D
closures in the repo's "another closure" column since 0.8.2 (three via
partners, three via run-7 Demjanenko–Manin, "hold with gaps"); recent row work
is a second proof / hardening, NOT new closures; row work deprioritised.

---

## 1. Task (a) — PRIOR citation audit

### 1.1 What PRIOR itself records

PRIOR's "what was read, and how" section (lines 398–420) records: Auel–Singer
read in full from the TeX source of v1 (149,577 characters of `maintext.tex`,
"every line from the abstract to the end of Appendix A", nothing run);
Stoll–Testa v3, García-Fritz–Urzúa, Cilleruelo–Granville §8, Loughran–Smeets
(ar5iv), Kulesz–Matera–Schost read through a page-summarising reader; many
others abstracts/abs pages only; Salberger via search snippets only (as quoted
in arXiv:2605.06974 and arXiv:2603.23334); Faltings, Lawrence–Venkatesh,
Corvaja–Zannier, Levin, Dimitrov–Gao–Habegger/Kühne, Caporaso–Harris–Mazur,
Harari's formal lemma, Balakrishnan–Dogra, Flynn Richelot, Stoll 2001,
Bruin 2003, Cassels–Flynn ch. 14, Lu–Miyaoka from memory. No computation was
run; nothing was downloaded except the Auel–Singer e-print. Not searched:
MathSciNet, zbMATH, MathOverflow, multimagie.com directly.

### 1.2 Own primary-text checks in this task

**Auel–Singer, arXiv:2609.09351v1 — READ DIRECTLY** (HTML; abstract,
Introduction, §§1.1–1.2, 3.1–3.2; page crawled Dec 4, 2026, 03:54 UTC).
Confirmed: Theorem 1, automorphism group D₄ ⋉ μ₂⁹/μ₂, order 2048; Theorem 2,
simply connected, Hodge diamond 1 / 0,0 / 111,544,111 / 0,0 / 1, b₂ = 766,
c₁² = 576, c₂ = 768; Theorem 3, Picard rank 518 ≤ ρ ≤ 544; §1.1, morphism
π: V → P², [F:G:H], **degree 64**, V a (2,2,2,2,2,2) complete intersection in
P⁸, degree 64, 256 A₁ points; Lemma 1.1, general type; a Bombieri–Lang
paragraph between Lemma 1.1 and Lemma 1.2 (predicts points in a finite union
of curves/points, "still not enough" for U(Q) = ∅; **no conditional theorem
is stated there**); Remark 1.3: the Bremner/Lucas cover X → P², [x:y:z], is a
**finite cover of degree 256**; Proposition 3.1: Z = Z₃ ∪ Z₅ ∪ Z₇, 128 genus-0
degree-2, 32 genus-5 degree-8, 16 genus-49 degree-32, Magma-verified;
Proposition 3.3: the M = 0 section splits over Q(i) into 16 smooth curves
≅ y² = x³ − x, Magma-verified; Remark 3.5: E(Q(i)) = Z/2 ⊕ Z/4 cited to [41].
§§4–5 and Appendix A were NOT read in this task — PRIOR's claims about them
remain second-hand here, including its report of their Proposition A.1 /
Remark A.2 (no lines; conics open).

**Degree resolution (recheck ordered by the owner).** Both numbers are in the paper
for *different* maps. π: V → P² has degree 64 = 2⁶ (the blockers report's
premise correction stands for π). The degree-256 = 2⁸ cover is X → P² in
Remark 1.3 (the Lucas/Bremner weighted-projective cover; sign group order
256). The owner's "4 × 64 = 256" arithmetic fits the composite X → V → P², not π
itself. MS §0's "V → P² is the (Z/2)⁸-cover" is therefore loose/wrong as
stated for V; the (Z/2)⁸ language describes the X → P² cover. This
distinction also affects any Campana/Darmon correspondence built on the
cover. Record precisely: π degree 64 (Auel–Singer §1.1, read directly);
X → P² degree 256 (Remark 1.3, read directly); Theorem 1 states neither
degree (it states the automorphism group).

**Loughran–Smeets, arXiv:1511.08027v2 (29 Aug 2016), GAFA 26 (2016) —
statement verified via two agreeing search extracts** (Manchester
accepted-manuscript PDF text and arXiv abstract/introduction text), NOT a full
primary read. Theorem 1.2: X proper smooth over a number field,
π: X → Pⁿ dominant with geometrically integral generic fibre ⇒
Δ(π) = Σ_D (1 − δ_D(π)) and N_loc(π, B) ≪ B^{n+1}/(log B)^{Δ(π)}.
Conjecture 1.6 sharpness is second-hand (via a Browning–Lyczak–Smeets
extract). PRIOR's "as read on ar5iv" label is consistent with this level.

**Salberger 2023, Proc. LMS 126, 1092–1133 (DOI 10.1112/plms.12508) —
second-hand only.** The Chalmers abstract confirms: a dimension-growth bound
N(W;B) = O(B^{dim W + ε}) for degree ≥ 4, and a sharper bound for the
complement of the lines on a non-singular surface X ⊂ P³ (formula not
rendered in the abstract). A 2026 Andreaus paper quotes Salberger Theorem 0.5
as N_{X′}(B) ≪_d B^{3/√d}(log B)⁴ + B for smooth X ⊂ P³, X′ = complement of
lines. PRIOR's two-term formula in B.2
(≪ B^{3/√d+ε} + B^{3/(2√d)+2/e+ε}) was NOT verified in this task; only the
first term is corroborated second-hand. Hypotheses (non-singular, P³, lines
removed) are confirmed; application to V remains invalid as stated.

**Harari — NOT verified.** Web search found only citations to Harari 1994
Thm 4.3.1 and Harari 2007 Lemma 1 in other papers' fibration-method
arguments; the formal-lemma text itself was not found or read. Harari stays
from-memory/secondary in PRIOR and unread here. The owner's Dec 3 concession that
Br(U) is dead for rational points is the owner's claim, NOT verified in this task;
the recheck remains open (see Blocked list).

**Stoll–Testa, arXiv:1009.0388v3 — Question 7.5 numbering NOT confirmed**
in the search extracts obtained (abstract/introduction and Theorems 1.1–1.2
confirmed: Picard rank 64, curves of degree ≤ 6 classified). PRIOR's
v3/Question 7.5 citation (PRIOR line 117, "read through a page reader")
remains reader-level, unverified here.

**Fisher, Math. Comp. 86 (2017), 2493–2518, arXiv:1509.03234 — bibliographic
details confirmed by search extracts** (Fisher's publication list and dblp
agree on journal/pages; the arXiv abstract confirms the content: descent
improvements with a rational 2-torsion point, 8-descent with full rational
2-torsion). The paper's text was NOT read in primary form in this task, and
PRIOR does not claim a primary read of it (it appears in PRIOR's abs-page
list, line 410). PRIOR's use of Fisher is as a tool citation for a Magma
computation (see §1.4), not as a verified theorem statement.

**Lawrence–Venkatesh, Invent. Math. 221 (2020), 893–999 — bibliographic
details confirmed by search extracts** (Springer abstract: alternative proof
of Faltings's theorem via p-adic period mappings; hypersurface finiteness
result in large dimension/degree). Text not read in this task; PRIOR records
it from memory. No theorem number from it is relied on in this strand.

**Dimitrov–Gao–Habegger, Ann. of Math. (2) 194 (2021), 237–298 — statement
of Theorem 1.1 confirmed by search extracts:** for g ≥ 2, d ≥ 1 there is
c = c(g, d) with #C(F) ≤ c₁ + ρ, where ρ is the Mordell–Weil rank of Jac(C).
**The bound is rank-dependent** — it cannot by itself bound #C(F) without a
rank bound. Kühne's complementary result (arXiv:2101.10272) removes the rank
dependence only under additional (modular-height / non-degeneracy)
conditions, per the extracts. PRIOR records both from memory; any use of
"uniform Mordell" as a rank-free black box would be a misstatement of DGH
Theorem 1.1. Text not read in this task.

**Corvaja–Zannier / Levin / Subspace, Campana/Darmon orbifold Mordell,
Selmer averages (Bhargava/Smith), Bombieri–Lang / Lang exceptional set:**
no primary reads in this task beyond what PRIOR records (abstracts or
memory). No verdict beyond PRIOR's own labels is offered; none of these is
cited as verified anywhere in this strand's conclusions.

### 1.3 Citation table

| Citation | PRIOR's own status | This task's check | Verdict |
|---|---|---|---|
| Auel–Singer arXiv:2609.09351v1 | Read in full from TeX source | Read directly §§1.1–1.2, 3.1–3.2 + intro/abstract; §§4–5, App. A not read | **READ DIRECTLY (partial)**; Thms 1–3, π degree 64, X→P² degree 256, Props 3.1/3.3 confirmed. Degree-2⁶ vs 2⁸ resolved: different maps. Claims about §§4–5/App. A remain second-hand. |
| Salberger 2023, Proc. LMS 126 | Search snippets only (as quoted) | Second-hand only; first term corroborated, two-term formula unverified | **SECOND-HAND; hypotheses confirmed, formula not verified, application to V invalid as stated.** |
| Harari (formal lemma) | From memory | Primary text not found/read | **UNREAD.** Br(U) "dead" recheck open. |
| Bombieri–Lang / Lang exceptional set | From memory (PRIOR) | Auel–Singer §1.1 paragraph read directly: predicts finite union of curves/points, "still not enough", no conditional theorem stated there | **UNREAD as a theorem; the Auel–Singer paragraph does not state a conditional theorem.** "Geometric half done at tier D" (the owner's concession) is not verified here. |
| Lawrence–Venkatesh | From memory | Bibliography + abstract confirmed by extracts | **UNREAD (text).** No theorem number relied on. |
| Corvaja–Zannier / Levin / Subspace | From memory | No check | **UNREAD.** |
| Uniform Mordell (DGH / Kühne) | From memory | Thm 1.1 statement confirmed by extracts; **rank-dependent** (#C(F) ≤ c₁ + ρ) | **UNREAD (text); rank-dependence flagged — not a rank-free black box.** |
| Campana / Darmon orbifold Mordell | (PRIOR, no direct-read claim) | No check; degree-256/64 distinction (§1.2) affects any cover-based correspondence | **UNREAD.** |
| Selmer averages (Bhargava / Smith) | (PRIOR, abs-page level) | No check | **UNREAD / second-hand.** |
| Loughran–Smeets arXiv:1511.08027v2 | ar5iv reader | Thm 1.2 statement verified via two agreeing extracts; not a full primary read | **STATEMENT VERIFIED (extracts); not read directly in full.** |
| Stoll–Testa arXiv:1009.0388v3 | Page reader | Thms 1.1–1.2 confirmed by extracts; **Question 7.5 numbering NOT confirmed** | **READER-LEVEL; Q7.5 unverified here.** |
| Fisher, Math. Comp. 86 (2017) | Abs-page list | Bibliography + abstract confirmed by extracts; text not read | **UNREAD (text); bibliography correct.** |

**Flags:** (i) PRIOR presents no second-hand citation as a primary read —
its read-section is honest about levels; the risk is downstream, if later
notes drop the qualifiers. (ii) One wrong-hypothesis risk is live: any
citation of DGH/Kühne uniformity as rank-free misstates DGH Theorem 1.1.
(iii) Salberger's formula as quoted in PRIOR B.2 is unverified in its second
term; only the first term has second-hand corroboration. (iv) No wrong
theorem number was found in PRIOR's Auel–Singer numbering for the sections
checked; the Stoll–Testa §7 numbering could not be confirmed either way.

### 1.4 B.3 staleness check

PRIOR is dated Dec 3, 2026 ("Status: complete (3 Dec 2026)"). Its B.3
(lines 289–310) is headed "The two open census rows" and treats (11165, 7548)
and (13899, 1180) as open, with Fisher/Richelot next steps — including
(PRIOR line 359) running `TwoPowerIsogenyDescentRankBound` on E_08 at
(11165, 7548), "not run at this row", and (line 291) E_08 at that row as
"rank 0 or 2 (Sel² rank 6)". **These row claims are stale against the Dec 3–4
correction:** all six hard extended-census rows already have tier-D closures
in the repo's "another closure" column since 0.8.2 (LEDGER.md:185 at d477b59
confirms each of the six rows open in the table has a computed closure
elsewhere; three via partners, three via run-7 Demjanenko–Manin, "hold with
gaps"). PRIOR therefore **predates the correction** in substance, whatever its
same-day date. MS §§13–16 record Magma runs on E_08 that supersede PRIOR's
"not run" recommendation. PRIOR's B.3 should not be quoted as the current row
status; the row work is hardening/second proof, deprioritised per the owner.

---

## 2. Task (b) — MS Theorem D + L5 (MS §8)

**Naming (verified at the pin).** Repo Theorem D is a class-descent statement
in `docs/LAST_PAIR.md:204-222` ("Theorem D (the class of a solution)", parts
(a)–(d), proof using Lemmas S1–S3; S2 unique factorisation in Z[i] not in
Lean in that form). It is unrelated to MS's density Theorem D. Repo LL5 is a
5-adic local law in
`experiments/research-pairing/round16_moonshot/ll5_note_and_guide/LL5_NOTE.md:58-72`:
for the two tuples with Legendre-symbol patterns (−,+,+,−)/(+,−,−,+), the
tuple passes at 5 iff `25 | m²+n²`; Lean theorems `passes_five_iff` /
`passes_five_iff_minus` in `LocalLawFive.lean`. It is unrelated to MS's L5
(primes ≡ 5 mod 8 dividing m²+n² to even powers). **MS L5 is distinct from
repo LL5; MS Theorem D is distinct from repo Theorem D.** Both pairs must be
renamed before release (accepted by the owner).

### 2.1 L5 (§8.1) — proof checked, sound modulo stated hypotheses

MS L5: if a magic square of nine rational squares has coprime edge ratio
m:n, every prime q ≡ 5 (mod 8) divides m²+n² to an even power. Prior art is
traced in MS to Rabern Thm 1.4 / Woll Cor 4.3 via `G1_FULL_SYSTEM.md` — not
re-verified in primary form here (attribution second-hand).

The proof was checked algebraically in this task (SymPy,
`strand3-j-invariants.py`, L5 block): with u = (b+d)/m, v = (b−d)/n,
F0 = m²v² + n²u², F8 = n²v² + m²u², F4 = 2S(u²+v²), S = m²+n²; substituting
m = i·n, u = i·v gives F0 = −2(nv)², F8 = 2(nv)²; F4 a square with v_q(S)
odd forces v_q(u²+v²) odd, hence u ≡ ±i·v (mod q), q ∤ uv (primitivity),
and F0 a square forces −2 a square mod q, false for q ≡ 5 (mod 8). **Sound
modulo the stated hypotheses.** Minor flag: §8.1's statement does not state
coprimality / (m,n) ≠ (0,0) explicitly in the statement itself (the proof
and §8.2's 0 < n < m ≤ X restriction supply it); e ≠ 0 is used
(u²+v² ≠ 0). Verdict on L5 alone: **PROVED at tier D** (single-program
algebra check of the substitutions; the number-theoretic step — −2
non-square mod q ≡ 5 (mod 8) — is elementary and was checked by hand here).

### 2.2 Sieve bound (§8.2) — arithmetic checked; sieve citation second-hand

g(N) = r₂(N)·1_good(N)/4 is multiplicative; g(p) = 2 for p ≡ 1 (mod 8), 0
for p ≡ 3 (mod 4) and p ≡ 5 (mod 8), g(2) = 1, g(p^k) ≤ k+1;
Σ_{p≤x} g(p)/p = ½·log log x + O(1) (primes ≡ 1 mod 8 have density 1/4);
Halberstam–Richert/Shiu upper bound gives Σ_{N≤2X²} g(N) ≪ X²/(log X)^{1/2}.
The Halberstam–Richert/Shiu statement itself was NOT read in primary form
here (cited as "standard sieve bound" — second-hand). The counting
inequality #A(X) ≤ Σ r₂(N)·1_good(N) is valid (each pair contributes at
least one representation). **Verdict: density bound O(X²/√log X) is PROVED
at tier D given L5 (proof verified) + the standard sieve bound (second-hand
citation) + height/counting comparison.**

### 2.3 Δ = 1/2 and Loughran–Smeets identification (§8.3) — PROVED-GIVEN-X

MS §8.3's Δ computation is prose-only ("written argument, not computed" for
the Q1/Q2 fibres; fibre over x²+1 = 0 claimed to be 2C′ + 32 exceptional
curves over Q(ζ₈), δ = 1/2). Not independently verified in this task: the
blow-up Ṽ′, the full singular-fibre list, geometric integrality of the
generic fibre of the ratio map, and the δ_D computation at every
codimension-1 point. The identification also needs the LS hypotheses
(proper smooth total space, dominant π, geometrically integral generic
fibre, N ≤ N_loc). MS §8.3 itself notes LS; PRIOR correctly reclassifies
Theorem D as a special case of LS Thm 1.2 given Δ = 1/2, superseding MS
§8.2's "not found" novelty claim. **Verdict: PROVED-GIVEN-X, with
X = (Δ = 1/2 fibre analysis + LS hypotheses) unverified.** This is the exact
gap.

### 2.4 Pairing conjecture and the withdrawn error (§§8.4, 9, 10.2, 12.4)

The dichotomy (S a square / twice a square / some prime ≡ 1 mod 8 divides S
to odd power and divides e) is the Lean theorem
`IsMSS.norm_isSquare_or_prime_dvd_center` per MS; the pairing conjecture
itself (only the first two alternatives occur) is OPEN. The §10.2
partner-map error is withdrawn in §12.4 (partner = mirror symmetry,
Q-automorphism; no √2-twist). §9.2's census-on-the-locus counts and §9.3's
Smith discussion are prose/program claims, not re-verified here.

### 2.5 Overall verdict on (b) and upgrade conditions

**PROVED-GIVEN-X at tier D**, X = Δ = 1/2 fibre analysis + LS hypotheses +
primary read of the sieve bound. Upgrade path: (1) a person reads the whole
§8 argument; (2) primary read of the sieve bound (Halberstam–Richert/Shiu);
(3) a computed/checked Δ = 1/2 fibre analysis (or a citable LS application
with hypotheses verified); (4) primary read of Rabern/Woll for the L5
attribution. No step of this upgrade was done in this strand beyond the
algebra check in §2.1.

---

## 3. Task (c) — Barrier F surviving leg: j-invariants and generic ranks

### 3.1 Class accounting (reconciled from LEMMA_F_NOTE.md §3)

26 pieces C_T (|T| ≥ 2); 39 atoms in 20 classes: 16 elliptic classes + 4
genus-2 classes (A₂, B(LU04), B(08L4), B(all)). Count check: |T| = 2:
10 atoms; |T| = 3: 12 split atoms + 4 unsplit genus-2 atoms = 16;
|T| = 4: 11 atoms (08LU: 3; LU04/LU84: 4; 08L4/08U4: 4); |T| = 5: 2 atoms.
Total 39; dimensions 10·1 + 10·2 + 5·3 + 1·4 = 49. Elliptic multiplicities
4/2/2/1/1 for E_0L/E_04/E_L4/E_08/E_LU, plus E′, E″, E₁, E₂, E_τ1, E_τ2
(multiplicity 2 each), E(08LU)/E_a/E_b (multiplicity 1), E(LU04)/E(08L4)
(multiplicity 2).

### 3.2 Forms (verified by SymPy)

With n = 1, r = m/n: F0 = r²+t²; F8 = 1+r²t²;
FL = 2r²t²+2r²−8rt+2t²+2; FU = 2r²t²+2r²+8rt+2t²+2; F4 = 2(r²+1)(t²+1).
Symmetries verified: FL(−t) = FU(t); t²F0(1/t) = F8; t²FL(1/t) = FL;
t²F4(1/t) = F4; FL·FU even in t. These equal the repo
`docs/G1_FULL_SYSTEM.md` forms up to square factors (FL, FU, F4 are 4× the
repo L, U, F4; F0, F8 identical), so squareness and Jacobians are
unaffected.

### 3.3 Method and validation

Quartic j via binary-quartic invariants I = AE−4BD+3C²,
J = ACE+2BCD−AD²−B²E−C³ (normalized coefficients),
j = 1728·I³/(I³−27J²). Validated numerically against the cross-ratio
formula j(λ) = 256(1−λ+λ²)³/(λ²(1−λ)²) from the four complex roots at r = 2
and r = 3 for the F0·F8 quartic (agreement to ~1e-8; the deliverable script
re-runs this validation). Cubic j via the depressed cubic
(j = 1728·4p³/(4p³+27q²)), validated against j(x³−x) = 1728,
j(x³−1) = 0, and against the quartic formula on the 084 quotient, where the
two quotients are provably isomorphic (their j-invariants agree exactly
after the fix). **An earlier draft used an incorrect Tate b8 formula for
cubic j-invariants; all of its cubic outputs were discarded and are not
used anywhere in this report.** The 08L4 τ-quotient model G is a quartic
and was computed with the quartic formula (an earlier draft wrongly passed
it through the cubic routine).

### 3.4 Results — all 16 elliptic classes

j(r) computed exactly over Q(r) by the quotient constructions of
LEMMA_F_NOTE §3 (σ-quotients y² = g(X), y² = X·g(X) with f(t) = g(t²);
τ-quotients after t = (1+s)/(1−s); E_a/E_b from the σ̄ι-quotient of 08LU,
with the defining identities verified symbolically to 0 in t: with
u = (t+1/t)², Q(u) from the palindromic quartic g, v² = Q(u)(u−4) for E_a
and v′² = u·Q(u) for E_b). H-orbit equalities were verified symbolically
(j equal for 0L/0U/8L/8U; 04/84; L4/U4; 08/LU; LU0/LU8 cross-pairing;
08L/08U cross-pairing; LU04/LU84; 08L4/08U4). Non-constancy was proved by
exact evaluation at r = 2, 3, 7/2 (values differ for every class; note
j(2) = j(3) for E_0L, E_08/E_LU, and E_a — the partner involution
r ↦ (r+1)/(r−1) — but j(7/2) differs, so all are non-constant).

| Class | j(r) (factored) | deg (num, den) | j(2) |
|---|---|---|---|
| E_08 = E_LU | 16·(r⁴−2r³+2r²+2r+1)³(r⁴+2r³+2r²−2r+1)³ / (r⁴(r−1)⁴(r+1)⁴(r²+1)⁴) | 24, 20 | 111284641/50625 |
| E_0L | 16·(r⁸+16r⁶−18r⁴+16r²+1)³ / (r²(r−1)²(r+1)²(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 24, 22 | 4723728772/2082249 |
| E_04 | 16·(r⁴+14r²+1)³ / (r²(r−1)⁴(r+1)⁴) | 12, 10 | 1556068/81 |
| E_L4 | 256·(r⁴−r²+1)³ / (r⁴(r−1)²(r+1)²) | 12, 8 | 35152/9 |
| E′ | 256·(r²−r+1)³(r²+r+1)³ / (r⁴(r²+1)²) | 12, 8 | 148176/25 |
| E″ | 64·(r²−3)³(3r²−1)³ / ((r−1)²(r+1)²(r²+1)⁴) | 12, 12 | 85184/5625 |
| E₁ | −4·(r¹²+2r¹⁰+15r⁸−36r⁶+143r⁴−62r²+1)³ / (r²(r−1)²(r+1)²(r²+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 36, 30 | −918613512361/1301405625 |
| E₂ | −4·(r¹²−62r¹⁰+143r⁸−36r⁶+15r⁴+2r²+1)³ / (r⁶(r−1)²(r+1)²(r²+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 36, 34 | 15325064901719/20822490000 |
| E_τ1 | −16·(r¹²−14r¹⁰−64r⁹−49r⁸+64r⁷+188r⁶+64r⁵−49r⁴−64r³−14r²+1)³ / (r²(r−1)²(r+1)⁶(r²+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 36, 34 | 166132686646364/105413855625 |
| E_τ2 | −16·(r¹²−14r¹⁰+64r⁹−49r⁸−64r⁷+188r⁶−64r⁵−49r⁴+64r³−14r²+1)³ / (r²(r−1)⁶(r+1)²(r²+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 36, 34 | −6002921407396/1301405625 |
| E(08LU) | −4·(r⁸−8r⁷+8r⁵+14r⁴+8r³−8r+1)³(r⁸+8r⁷−8r⁵+14r⁴−8r³+8r+1)³ / (r²(r−1)⁴(r+1)⁴(r²+1)²(r⁴−2r³+2r²+2r+1)⁴(r⁴+2r³+2r²−2r+1)⁴) | 48, 46 | 23649541482640319/108394022450025 |
| E_a | 16·(r¹⁶+4r¹⁴+36r¹²−4r¹⁰+182r⁸−4r⁶+36r⁴+4r²+1)³ / (r⁴(r−1)⁴(r+1)⁴(r²+1)⁸(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 48, 44 | 33187879949168881/7320406640625 |
| E_b | (r⁸−4r⁶+14r⁴+4r²+1)³(r⁸+4r⁶+14r⁴−4r²+1)³ / (r⁸(r−1)⁴(r+1)⁴(r²+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 48, 40 | 5246345911510081/2998438560000 |
| E(LU04) | 64·(3r⁸−16r⁶+10r⁴−16r²+3)³ / ((r−1)⁴(r+1)⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 24, 24 | −247673152/18740241 |
| E(08L4) | −4·(r⁸−50r⁴+1)³ / (r⁴(r⁴−2r³+2r²+2r+1)²(r⁴+2r³+2r²−2r+1)²) | 24, 20 | 160103007/925444 |

Findings: **j(E_08) = j(E_LU) identically** (symbolic equality) — confirms
the hidden twist identity at j-level (the twist claim itself, E_LU ≅
E_08^{(−4)}, was not verified). All other pairs are generically
non-isomorphic over Q̄(r): r = 2 values are all distinct except the
E_08/E_LU pair. **Φ₂(j(E_04), j(E_L4)) = 0** (classical Φ₂ polynomial,
sanity-checked: Φ₂(1728, 287496) = 0) — consistent with the hidden
2-isogeny E_04/E_L4 over Q(√−2) claimed in LEMMA_F_NOTE; the isogeny
itself was not constructed. Naming caveat: the E₁↔E₂ and E_τ1↔E_τ2 label
assignments, and the E_a↔E_b assignment, are convention-dependent (which
quotient is called which); the *sets* of j-functions are verified. In
particular the E_a/E_b denominator degrees here are 44/40, swapped relative
to NOTE_4DEC_PART2's table (40/44) — see §5 for the reconciliation.

**No constant j was found among the 16 elliptic classes; none is
isotrivial.** The j-denominators give the pole (bad-fibre) loci; a full
singular-fibre type / Picard-number / Shioda–Tate rank computation was NOT
done (no PARI/Sage/Magma available; see §3.5). Prior generic-rank material
at the pin (`experiments/research-pairing/xexc_curves/EMIX_RANK.md`, claiming
E_mix = E_0L rank 1 over Q(x), rank 3 over Q(y), and E_c1/E_c2 rank 1) is
tier D, resting on PARI upper bounds and Gusić–Tadić second-hand; the
identification of E_c1/E_c2 with Lemma F classes was NOT established here,
so those ranks are NOT imported as Lemma F generic ranks.

### 3.5 What was NOT checked (F)

- Generic Mordell–Weil rank over Q(r) for any class: **not established** by
  this strand (no sections exhibited, no Shioda–Tate rank computed — that
  needs singular-fibre types and the Picard number of the elliptic surface,
  which needs PARI/Sage/Magma or a hand computation not attempted).
- The 4 genus-2 classes: no j-invariant exists; simplicity/constancy not
  checked here (but see §5: numeric-only check in NOTE_4DEC_PART2).
- F2's exactness claims ("proved given the computation" at r = 12201/7360,
  40 primes) and the hidden twist identities as isomorphisms: not re-verified.
- The composite-isogeny-degree gaps and primes 37/43/67/163 gaps in
  LEMMA_F_NOTE: untouched.

### 3.6 Verdict on (c) — does ANY F leg remain alive?

**The isotrivial leg is dead for all 16 elliptic classes** (computed here:
non-constant j for every class; corroborated independently in §5).
**The finite-Q(t)/Shioda–Tate leg — the leg the blockers report kept open —
remains UNDECIDED:** no generic rank was computed in this strand, so whether
any class has generic rank 0 over Q(r) (which would be the "early pass"
route) is still open. **The genus-2 leg remains open** except for the
numeric-only non-isotriviality check in §5. So: F is narrowed to
"generic-rank / genus-2" only; the isotrivial escape route is closed for the
elliptic classes at tier D.

---

## 4. Task (d) — Barrier C concretely: the projection-to-P³ idea

Prior verdicts carried forward: Salberger Thm 0.5 (second-hand, §1.2)
requires a non-singular surface in P³, counting points off lines; V is a
singular degree-64 complete intersection in P⁸. The blockers report's three
transfer failures stand as the starting point: (1) a BHS-style projection
transfers the bound to the (singular) image hypersurface with its own
degree/singularities and a height comparison; a generic projection V → P³
has a singular degree-64 image; (2) no ready-made determinant theorem for
singular complete intersections / Ṽ was found; (3) the removal list is wrong
in the wall document — Salberger/Heath-Brown remove lines (rational curves),
not low-degree genus-≥2 curves; genus-≥2 curves need no removal (Faltings +
auxiliary hypersurfaces); every rational curve of degree ≤ 5 in the chosen
embedding exceeds B^{3/8} (conics ≍ B).

Assessing the projection idea obstruction by obstruction, as stated in the
wall document (project V to P³, determinant argument for its singular
image, remove rational curves in that embedding):

1. **Choice of projection.** A linear projection P⁸ ⇢ P³ from a general
   4-plane centre restricts to a finite morphism on V of degree 64 (the
   degree of V), generically étale away from the ramification locus; the
   centre must avoid V and the projection must be chosen so that no
   component is contracted. No specific centre is proposed in the wall
   document, and no computation of the image is recorded. The centre is a
   genuine choice, not a formality: a bad centre creates worse singularities
   and can identify distinct rational curves.
2. **Degree and singularities of the image.** The image is a hypersurface of
   degree 64 in P³, singular along (at least) the image of the ramification
   locus and the images of V's 256 A₁ points; a general projection also
   creates ordinary double points from secant coincidences. It is NOT
   non-singular, so Salberger's hypothesis fails directly for the image.
   Any determinant argument for the image would have to be a *singular*
   determinant theorem, which is exactly the missing ingredient in (2)
   above — projection does not supply it.
3. **What curves must be removed, and does the M3-12 list transfer?** The
   128 conics + 256 exceptional curves are on Ṽ/V in the P⁸ embedding
   (Auel–Singer gives 128 conics as Z₃ components, read directly §3.1;
   completeness of the conic list is M3-12/G1E, tier C/D, not Auel–Singer).
   Under projection, conics map to curves of degree ≤ 2 in P³, but distinct
   conics can acquire the same image, exceptional curves can map to
   singular curves, and — decisively — **projection creates new rational
   curves**: the image of a rational curve on V is rational, but the
   converse fails; a rational curve in P³ lying in the image need not lift
   to a rational curve on V, and the singular locus itself can contain
   rational components. The M3-12 list therefore does NOT transfer to the
   P³ image as a complete removal list; a complete list of rational curves
   on the singular degree-64 image is a new, uncomputed object.
4. **Counting-exponent arithmetic.** Even granting a Salberger-type bound
   for the image off its rational curves, the bound would count points of
   the image, and the height comparison between V and its image under a
   linear projection is only ≍ up to the ramification behaviour; points of
   V mapping to removed curves would need separate handling, and the
   exponent 3/√64 = 3/8 applies to the *image degree* only if the
   determinant theorem's hypotheses hold for the image — they do not
   (§4, point 2). The exponent arithmetic is therefore moot until a
   singular-image determinant theorem exists.

**Concrete next computation, if one exists:** none that closes C. The
honest next step is a *negative* one: write down, for one explicit
projection centre (e.g. a coordinate 4-plane, computable in Macaulay2/
Singular — neither available in this environment), the singular locus of
the degree-64 image and test whether any existing singular determinant
result applies. That is a literature + CAS task, not a computation
available here, and its expected outcome is failure of hypotheses.
**Verdict: DROP/RESHAPE.** Do not re-propose Salberger-as-citation. The
reshape direction already accepted by the owner (rational curves to remove, not
genus-2) does not rescue the projection idea: the removal list does not
transfer and the image is singular. Barrier C stays as stated in the
blockers report: reshape/drop as a citation route; the only live content
is the M3-12 rational-curve list on Ṽ itself, which is a different
(G1E-side) object.

---

## 5. ADDENDUM — Part-2 reconciliation (NOTE_4DEC_PART2 §1)

*Added after the extension task. NOTE_4DEC_PART2.md is AI-written, tier D,
proofs unread by a person; its program files were NOT uploaded — prose only.
§1 was read in full by this strand. Pin unchanged (d477b59); limits
unchanged.*

### 5.1 What Part 2 §1 claims

j-invariants of all 16 elliptic Lemma F classes completed from the
LEMMA_F_NOTE §1 forms (n = 1, m = r), quotients built exactly as
LEMMA_F_NOTE §3 says (σ-quotients y² = g(X), y² = X·g(X); τ-quotients after
t = (1+s)/(1−s), palindromicity checked by the script; E_a/E_b from the
σ̄ι-quotient of 08LU, palindromic as a sextic in X, split the same way).
j computed exactly over Q(r) from quartic invariants I, J, and checked
against PARI's `ellfromeqn` at r = 7/3 and r = 12201/7360: all 24 curves
agree. Degrees table: E_08 24/20, E_0L 24/22, E_04 12/10, E_L4 12/8,
E′ 12/8, E″ 12/12, E₁/E₂/E_τ1/E_τ2 36/30–34, E(08LU) 48/46, E_a 48/40,
E_b 48/44, E(LU04) 24/24, E(08L4) 24/20. Conclusions: no j(r) constant,
none isotrivial; 15 distinct j-functions, only E_08 = E_LU shared. The 4
genus-2 classes: Igusa–Clebsch ratios A⁵/D and A³B/D from six branch
points, 200 digits, at r = 7/3, 11/4, 12201/7360, one program (`g2_iso.gp`):
ratios differ for every class, so none isotrivial — labelled numeric. The
two σ-quotients of B(all), exchanged by τ per LEMMA_F, give identical
invariants at all three r (internal self-check).

### 5.2 Reconciliation, class by class, against §3.4

Degrees below are this strand's exact degrees (numerator, denominator of
the cancelled j(r)), recomputed programmatically from the §3.4 functions.

| Class | Part 2 deg | This strand deg | Agreement |
|---|---|---|---|
| E_08, E_LU | 24, 20 | 24, 20 | **Agree** (and j identical, both strands) |
| E_0L | 24, 22 | 24, 22 | **Agree** |
| E_04 | 12, 10 | 12, 10 | **Agree** |
| E_L4 | 12, 8 | 12, 8 | **Agree** |
| E′ | 12, 8 | 12, 8 | **Agree** |
| E″ | 12, 12 | 12, 12 | **Agree** |
| E₁ | 36, 30 | 36, 30 | **Agree** |
| E₂ | 36, 34 | 36, 34 | **Agree** |
| E_τ1 | 36, 34 | 36, 34 | **Agree** |
| E_τ2 | 36, 34 | 36, 34 | **Agree** |
| E(08LU) | 48, 46 | 48, 46 | **Agree** |
| E_a | 48, 40 | 48, 44 | **DISCREPANCY — labels swapped (see below)** |
| E_b | 48, 44 | 48, 40 | **DISCREPANCY — labels swapped (see below)** |
| E(LU04) | 24, 24 | 24, 24 | **Agree** |
| E(08L4) | 24, 20 | 24, 20 | **Agree** |

**E_a/E_b discrepancy — label swap only, not a mathematical disagreement.**
This strand's E_a (model v² = Q(u)(u−4), the quotient by ⟨σ̄ι, τ̄⟩) has
degree 48/44 and this strand's E_b (v′² = u·Q(u), quotient by ⟨σ̄ι, τ̄ι⟩)
has degree 48/40; Part 2 assigns 48/40 to E_a and 48/44 to E_b. The *set*
{48/40, 48/44} is identical, both functions are non-constant in both
strands, and the two models are the two complementary splits of the same
σ̄ι-quotient sextic. Which split is called "a" vs "b" is a naming
convention in LEMMA_F_NOTE's (unuploaded) `atoms.py`; neither strand's
prose fixes the convention unambiguously from the text available here.
**Action:** do not quote an individual E_a or E_b j-function by label
until the `atoms.py` naming is read; quote the pair. No other class shows
any discrepancy: 14 of 16 classes agree exactly in degree, the E_08/E_LU
coincidence agrees, and the "15 distinct j" conclusion agrees with §3.4's
r = 2 distinctness check.

**Independence assessment.** The two computations are genuinely different
implementations (PARI `ellfromeqn` numeric agreement at two r values vs
this strand's SymPy exact rational functions + symbolic orbit equalities),
so the agreement on 15 distinct non-constant j-functions is a real
two-program corroboration at tier D. **Shared-construction caveat:** both
strands built the quotients following LEMMA_F_NOTE §3's stated
constructions; if a construction stated there were wrong, both strands
could share the error. The corroboration is therefore strong evidence
about the stated quotients, not an independent re-derivation of the
constructions from the (2,2,2,2,2) cover. The PARI check also validates
only the *values* at two points, not the exact rational functions.

### 5.3 Reconciled F verdict — is the isotrivial leg closed?

**For the 16 elliptic classes: YES, at tier D — the isotrivial leg is
closed.** Two independent computations (this strand's exact SymPy
j-functions, §3.4; Part 2's PARI-checked computation, §5.1) agree that no
j(r) is constant and that there are 15 distinct j-functions with only the
known E_08/E_LU twist pair coinciding. What would upgrade this beyond
tier D: a person reading either computation (or the `atoms.py` /
`lemf_j.gp` programs, which were not uploaded here) and confirming the
quotient constructions against LEMMA_F_NOTE §3.

**For the 4 genus-2 classes: NO — not closed exactly.** Part 2's check is
numeric only (200-digit Igusa–Clebsch ratios at 3 r values, one PARI
program, no exact computation, no uploaded program to re-run). It is
suggestive evidence that no genus-2 class is isotrivial, and the B(all)
self-check (τ-exchanged quotients giving identical invariants) is internal
consistency only. What remains open: an exact non-isotriviality argument
for A₂, B(LU04), B(08L4), B(all) (e.g. exact Igusa invariants as rational
functions in r, or a period-map argument). Until then the genus-2
isotrivial leg is **numeric-only, unclosed**.

**Generic ranks / Shioda–Tate remain open for all 20 classes** (§3.5
unchanged): neither this strand nor Part 2 §1 computes a generic rank.
The F leg that remains alive is therefore exactly: generic-rank-0
possibility over Q(r) for the elliptic classes, plus exact
non-isotriviality for the genus-2 classes.

### 5.4 Version note (recorded, not adjudicated)

The other agent added a pointer line to E08_SELMER_NOTE.md §2 in the
round23 copy; the workspace copy at `~/workspace/user/files/`
is the older version. **Do not treat the workspace copy of
E08_SELMER_NOTE.md as current.** This strand did not rely on that note's
§2. NOTE_4DEC_PART2 §§2–4 (Selmer cross-check alleging the identity
dim Sel² = dim Sel^φ + dim Sel^φ̂ fails on 23 ratios; written proofs of
the local-image rules; the p:2 family formula) are **out of strand-3
scope** and are not adjudicated here; they are recorded only as: written
proofs unchecked by any person (tier D prose), programs not uploaded, and
a discrepancy under investigation by the push-through coordinator with
verdict pending. Nothing in §§2–4 changes the §5.2–5.3 F verdicts.

---

## 6. Per-claim verdicts (one line each)

1. Auel–Singer Thms 1–3, π degree 64, X→P² degree 256: **CONFIRMED (read directly, §§1.1–1.2, 3.1–3.2).**
2. Salberger bound as a citation for V: **INVALID as stated (hypotheses fail; formula's second term unverified).**
3. Harari formal lemma / Br(U) "dead": **UNVERIFIED (primary text unread; the owner's concession not verified here).**
4. Loughran–Smeets Thm 1.2 statement: **VERIFIED via two agreeing extracts (not a full primary read).**
5. Stoll–Testa Question 7.5 numbering: **UNVERIFIED (reader-level citation only).**
6. DGH uniform Mordell as rank-free: **MISSTATEMENT RISK (Thm 1.1 is rank-dependent: #C(F) ≤ c₁ + ρ).**
7. PRIOR B.3 "two open census rows": **STALE (predates the six-rows correction; all six have tier-D closures since 0.8.2).**
8. MS L5 (primes ≡ 5 mod 8): **PROVED at tier D (algebra checked); distinct from repo LL5.**
9. MS sieve density bound O(X²/√log X): **PROVED at tier D given L5 + second-hand sieve citation.**
10. MS Theorem D (Δ = 1/2 + LS identification): **PROVED-GIVEN-X (X = Δ fibre analysis + LS hypotheses, unverified); distinct from repo Theorem D.**
11. MS pairing conjecture: **OPEN (dichotomy is a Lean theorem per MS; conjecture itself open).**
12. Lemma F j-invariants, 16 elliptic classes: **COMPUTED (exact, SymPy); no constant j; 15 distinct j, only E_08 = E_LU shared.**
13. Φ₂(j(E_04), j(E_L4)) = 0: **COMPUTED (consistent with hidden 2-isogeny; isogeny not constructed).**
14. Generic Mordell–Weil ranks over Q(r) / Shioda–Tate: **NOT COMPUTED (no PARI/Sage/Magma; F's rank leg stays open).**
15. Genus-2 classes non-isotrivial: **NUMERIC ONLY (Part 2, one program, 3 points; exact check open).**
16. Barrier C projection-to-P³ idea: **DROP/RESHAPE (image singular, removal list does not transfer, no singular determinant theorem).**
17. F isotrivial leg (elliptic classes): **CLOSED at tier D (two independent computations agree).**

---

## 7. Blocked list

- Harari formal lemma: primary text paywalled/unread; Br(U) "dead" recheck
  (ordered by the owner) still open. Needs: library/paywalled access or a
  citable secondary source read in full, plus the Br(U)/Br(Q) finiteness
  and approximation step.
- Stoll–Testa v3 Question 7.5 numbering: needs a primary read of §7.
- Δ = 1/2 fibre analysis and LS hypotheses for MS Theorem D: needs a
  computed/checked blow-up fibre analysis and a person read.
- Halberstam–Richert/Shiu sieve bound and Rabern/Woll L5 attribution:
  needs primary reads.
- Generic ranks / Shioda–Tate over Q(r) for the 20 Lemma F classes: needs
  PARI/Sage/Magma (none available here) or a hand computation; the
  `atoms.py` / `jexc.py` / `twist04.py` / `lemf_j.gp` programs were not
  uploaded, so code-to-code cross-check of F2 remains blocked.
- Genus-2 exact non-isotriviality: needs exact Igusa invariants or a
  period argument; only the numeric Part-2 check exists.
- Barrier C: no singular determinant theorem found; a CAS (Macaulay2/
  Singular) check of one explicit projection is the only concrete next
  step and is expected to fail hypotheses.
- E_a/E_b label convention: needs `atoms.py` (not uploaded) to fix which
  split is "a".
- E08_SELMER_NOTE.md version: workspace copy is older than the round23
  copy (pointer line to §2 added elsewhere); do not treat it as current.
- NOTE_4DEC_PART2 §§2–4 Selmer discrepancy: under investigation by the
  push-through coordinator; verdict pending; out of this strand's scope.

## 8. Files

- This report:
  `~/workspace/mssq3-v6-claims/reviews/strand3-prior-MS-C-F-d477b59.md`
- New computation script (labelled NEW, single SymPy program, includes the
  j-formula validations, forms/symmetries, L5 algebra, all 16 j-functions,
  orbit equalities, Φ₂ check, and non-constancy evaluations):
  `~/workspace/mssq3-v6-claims/reviews/strand3-j-invariants.py`
  — md5 `c47e947d8797f3c34785d909ff9651ed`, run exit code 0, 16/16
  "non-constant: True". Runtime ~3.5 minutes. Earlier scratch scripts
  (`/tmp/strand3/part1.py`–`part4.py`, `check_jcubic.py`, `final_j.py`,
  `degs.py`) are superseded by this script; the discarded cubic-b8 draft
  outputs are not used anywhere in this report.
