# Selmer matrix, degree and Harari checks, hard-rows reconciliation, CI status — pin d477b59

**Written by an AI model (coordinator synthesis of two strand reports). Not read by a person. Tier D throughout** (repository `LEDGER.md` tier language: tier D = AI-written proof or computation that no person has reviewed). No new mathematics is presented as proved beyond the computation actually run and the primary-text readings actually made, each labelled below.

**Pin: `d477b59b11c12ac936e94116062c0e4964ad58eb`** (Release 0.8.4, remote HEAD, re-verified via `git ls-remote`; parent `0f3cc52`). All repo facts are at this pin unless stated otherwise. The local checkout `~/workspace/mssq3-v6-claims` was left untouched at `44bf07b` (clean apart from pre-existing untracked review files plus the new script file). Nothing was pushed, committed, emailed, or messaged; no tag was created and no release script was run.

**What this report answers.** The owner's Dec 3 feedback on the A–F blockers research (`blockers-A-to-F-research.md`, pin 0f3cc52; addendum `blockers-A-to-F-research-addendum-drew-feedback-20261203.md`) accepted most of that research, corrected three of its points, and found his own mistake about the six hard rows. This report: (1) rechecks the 2⁸ degree claim against Auel–Singer Theorem 1, (2) rechecks the Br(U) claim against Harari's formal lemma, (3) performs the cheapest experiment — E_08's Selmer matrix M(m,n) and the 20 j-invariants — and gives the verdict on the uniform version of target A, (4) reconciles the six hard rows at the new pin, (5) reads the CI status for d477b59 (the precondition the owner named for running `release_0_8_4.sh`), and (6) states what remains blocked. Corrections to the prior research are conceded plainly where the evidence requires it; nothing is defended.

**Limits up front.** The unreleased notes (G1E.md, G2.md, MS.md, LEMMA_F_NOTE.md, PRIOR.md, round-23 bundle) are **unavailable**: `<workspace>/.../unreleased_notes_20261204.tgz` does not exist in this VM (no `<workspace>` at all). Every wall-doc claim resting on them is treated here as conductor-reported, unverified. The wall doc itself (`Magic_squares_of_squares_past_the_wall-d366f7ce.md`, Dec 4, 2026, AI conductor, tier D) was read; the repo at d477b59 and primary literature were checked against it. No Magma, PARI/GP, Sage, Singular, msolve, or Lean/lake was available in the computation environment (see §3.1). Harari's primary text was not read (paywalled; see §2). Auel–Singer was read in arXiv HTML only, not PDF (see §1). CI was read signed-out only; job-level detail and logs were unreadable (see §5).

## 1. Degree check — verdict

**Verdict in one line: The owner's 256 is right for the squaring/Lucas map and for the sign-change group, but NOT for Auel–Singer's map π: V → ℙ², which is a linear projection of degree 64; Auel–Singer Theorem 1 states neither map's degree, so the prior research's blanket "2⁶-cover" correction was wrong, and the owner's "4 × 64 = 256" is right only once the map is specified.**

### What was read (directly, primary text)

Auel–Singer, arXiv:2609.09351v1, **arXiv HTML**, read directly (crawled 2026-12-04 02:18 UTC; PDF not read): abstract, Introduction/Results, §1.1, §1.2, §1.3, §3.1, with in-page finds for "degree 64", "degree 256", "finite cover", "nine lines", "branched", "orbifold", "cover".

- **Theorem 1 is the geometric automorphism group, not a cover theorem.** Substance (HTML): "The geometric automorphism group Aut(V_Q̄) ≅ Aut(Ṽ_Q̄) is isomorphic to the finite group G ≅ D₄ ⋉ (μ₂⁹)/μ₂ of order 2048. Its action on V is by coordinate sign changes in the ambient ℙ⁸ and symmetries of the square, and its action on Ṽ is obtained by lifting to the minimal resolution." The proof identifies the sign-change subgroup S ≅ (μ₂)⁹/μ₂ and the kernel K = S. Theorem 1 therefore establishes the **order-256 sign-change group**; it says nothing about the degree of any map to ℙ², and it does not contain the words "(ℤ/2)⁸-cover", "branched", or "nine lines" (zero in-page matches for "nine lines", for "branched" as applied to V, and for "orbifold" anywhere in the paper).
- **§1.1: the degree-64 map.** From the Gröbner basis the paper defines a morphism π: V → ℙ², [A:…:H] ↦ [F:G:H], and states it is "**of degree 64**". This map is a **linear projection** (forgetting six coordinates), not a map given by quadrics. Separately: V is a complete intersection of type (2,2,2,2,2,2) in ℙ⁸, "a surface of degree 64", with 256 ordinary double points. So 64 = 2⁶ is both the degree of V in ℙ⁸ and the degree of this particular π.
- **Remark 1.3: the degree-256 map — a different variety and a different map.** Bremner's weighted-projective variety X has a second projection X → ℙ², [x:y:z:A:…:H] ↦ [x:y:z], "yielding the Lucas parametrization of the magic square; **this is a finite cover of degree 256**". This is the only "degree 256" / "finite cover" statement about a map to ℙ² in the paper. It is the squaring map in substance: fixing Lucas parameters (x,y,z) determines each coordinate², giving 2⁹ sign choices, 256 after identifying overall scalar −1 in projective space — exactly the owner's direct count, and consistent with the sign-group order in Theorem 1.

### Assessment — concession

- **The prior research was wrong as a blanket statement.** Its §8.2/§9.2 challenge said "'(ℤ/2)⁸-cover of ℙ²' is loose: the sign-change group is (μ₂)⁹/μ₂ of order 256, but the degree-64 map is a 2⁶-cover, not 2⁸." That conflated two different maps. The paper contains **both** numbers, for different maps. The "2⁶-cover" correction is withdrawn as a blanket statement: true of π in §1.1, false of the squaring/Lucas map in Remark 1.3.
- **The owner's computation.** "64 is the degree of V in ℙ⁸; the map to ℙ² is given by quadrics, so its degree is 4 × 64 = 256." As an intersection-number computation for a finite morphism to ℙ² given by three quadrics (pullback of 𝒪(1) is 𝒪(2), so (2H)² = 4·64), the arithmetic is right, and it agrees with the paper's degree-256 statement for the Lucas map and with the 2⁹/2 sign count. **But** (a) it does not describe π of §1.1, whose defining functions are linear; (b) it was not verified from Auel–Singer that the quadrics map is finite everywhere / base-point-free — the paper's degree-256 statement is for X → ℙ², not stated for V itself; (c) the paper never calls either map a "(ℤ/2)⁸-cover branched on nine lines". That phrasing, including the branch locus, is the project's gloss (Gale-grid/orbifold language), **not** Auel–Singer's, and "cover" unqualified is loose for a map ramified where coordinates vanish (sign changes have fixed points there).
- **Correct future wording:** *"degree-64 linear projection π: V → ℙ² (§1.1); degree-256 squaring/Lucas map (Remark 1.3), whose generic fibre is a sign-change orbit of size 256; sign-change group (μ₂)⁹/μ₂ of order 256 (Theorem 1)."* What settles the question is not Theorem 1 but §1.1 (degree 64) + Remark 1.3 (degree 256) + §1.2 (sign group).

## 2. Harari formal lemma / Br(U) — verdict

**Verdict in one line: Harari's formal lemma SUPPORTS the owner's core claim for rational points — ramified Br(U) classes add no new Hasse-principle obstruction beyond Br(Ṽ), for any finite subgroup — so the prior "Br(U) still open" leg is wrong in that form; but the full "Br(U) is dead for rational points" is NOT established from the sources read, because it additionally needs Br(U)/Br(ℚ) finite (unverified) and the degenerate-point approximation step (not source-verified).**

### Sources read, labelled honestly

- **Primary NOT read:** Harari, *Méthode des fibrations et obstruction de Manin*, Duke Math. J. 75 (1994), no. 1, 221–260 (Thm. 2.1.1; Cor. 2.6.1). Paywalled; no open PDF found. Nothing below is upgraded to "read in Harari".
- **Authoritative secondary, read directly:** Mitankin–Nakahara–Streeter, arXiv:2209.15582, **HTML read directly** (§1, §3), which states and sketches the proofs from Colliot-Thélène–Skorobogatov's book, *Torsors and Rational Points*, Thms. 13.4.1/13.4.3.
- **Extract-level only:** Colliot-Thélène, Arizona Winter School 2015 notes, §5, Thms. 5.1–5.2 (search-result extracts quoting Harari Thm. 2.1.1 p. 226 and Cor. 2.6.1 p. 233) — corroboration only, not a full-text read.

### The lemma, as stated in the sources read

1. **Harari Thm. 2.1.1** (via Mitankin Thm. 3.16, read directly): if 𝒜 ∈ Br(U) ∖ Br(X) is ramified along a boundary component, then at **infinitely many places** v there are local points arbitrarily close to the boundary (in X(𝒪_v) ∩ U(k_v)) on which 𝒜 evaluates non-trivially. I.e. a ramified class's local evaluation is *non-constant at infinitely many places*.
2. **Formal lemma, Cor. 2.6.1 / Thm. 13.4.3** (via Mitankin Thm. 3.17, read directly): let B ⊂ Br(U) be a **finite** subgroup and (P_v) ∈ U(𝔸_k) orthogonal to B ∩ Br(X). Then for any finite set S′ of places there is (Q_v) ∈ U(𝔸_k)^B with Q_v = P_v for v ∈ S′ — the adelic point is modified only at finitely many auxiliary places, using (1), to kill the ramified classes too.
3. **Consequence stated as a theorem** (Mitankin Thm. 1.1(i), read directly): "There is no Brauer–Manin obstruction to the [Campana] Hasse principle if (strict adelic points)^{Br V} ≠ ∅ and **Br U / Br K is finite**"; and (iii): extra classes in Br U ∖ Br V "almost always obstruct strong approximation". The paper's summary is explicit: "extra elements in Br U do not obstruct the Hasse principle, but they almost always obstruct strong approximation", and "the finiteness conditions … are necessary in order to apply Harari's formal lemma."

### Application to this surface — distinctions

- **(i) Br(Ṽ) vs Br(U), and what U means — ambiguity flagged.** Auel–Singer uses U in two places: Lemma 1.2 defines U ⊂ **V** (the singular surface) as the distinct-entries locus, complement the nondistinct locus Z (176 components, Prop. 3.1); the Introduction speaks of U ⊂ **Ṽ** with its complement "explicitly described" in §§3–4 (1204 divisors, Thm. 3). The wall doc never pins down whether U in Ṽ is the preimage of the distinct locus (excluding exceptional divisors over the nodes, which lie in Z) or the complement of all 1204 divisors. The formal-lemma argument works for any dense open U in the smooth proper Ṽ, so the ambiguity does not break the lemma step — but it does affect any future Br(U) computation (which divisor classes carry residues). State U precisely before building on it.
- **(ii) Algebraic vs transcendental: no distinction.** The lemma applies to any finite subgroup B ⊂ Br(U), algebraic or transcendental, via residues. The prior report's singling-out of the *transcendental* Br(U) leg as the surviving one is therefore not a distinction the lemma respects; both are covered in the same finite-subgroup sense.
- **(iii) Rational vs integral: this is where the lemma bites.** The auxiliary points used to kill a ramified class lie in X(𝒪_v) ∩ U(k_v) but reduce to the boundary — i.e. they are **not** 𝒪_v-points of U. So the modification is available for rational adelic points (X proper ⇒ X(𝔸) = ∏ X(k_v)) but not for integral adelic points, which must lie in U(𝒪_v) at almost all places. That is exactly the owner's "would only matter for integral points", and Mitankin Thm. 1.1(iii) is the matching statement for strong approximation. The étale Brauer–Manin programme (Auel–Singer Intro: "computing the Brauer group of Ṽ and then the étale Brauer–Manin set of U") is **not** killed by this lemma, which concerns Br only; ramified-cover/étale input remains a separate, untouched leg.
- **(iv) Ramified vs extending classes.** Classes extending over Ṽ (in Br(Ṽ)) must first be shown to give no obstruction. The owner's argument needs refining: it is not "local points near degenerate squares" alone — local points at each place, separately, do not force the invariant sum to vanish. What is needed is a **global** ℚ-point of Ṽ (the trivial squares [±1,…,±1], Auel–Singer §1.3, which are smooth points of V, distinct from the listed singular orbits p₁,p₂,p₃) whose diagonal adelic point is orthogonal to all of Br(Ṽ) by reciprocity, **plus** local constancy of Brauer evaluation to transfer that orthogonality to nearby U(ℚ_v)-points (U dense open in smooth Ṽ; U(ℚ_v) dense in Ṽ(ℚ_v)). That approximation/local-constancy step is standard reasoning, **not verified in a source read here** — it is the first missing step. "Degenerate squares" must mean the trivial ℚ-points, not the singular points (defined over ℚ(√2,i), not ℚ).

### What is missing / what limits the verdict

1. **Finiteness:** Br(U)/Br(ℚ) finite is a hypothesis of the Hasse-principle consequence (Mitankin Thm. 1.1(i)) and is **unverified and uncomputed** for this U (the prior report's "large transcendental group, divisible corank b₂−ρ ∈ [222,248]" was itself second-hand). The formal lemma gives, for each finite B, an adelic point orthogonal to B; without finiteness it does not by itself give a single adelic point orthogonal to all of Br(U) (U(𝔸) is not compact, so the finite-intersection argument fails). Headline must therefore be: *"no finite-subgroup Br(U) obstruction beyond Br(Ṽ)"*, not unqualified "Br(U) dead".
2. **Approximation step** in (iv) above, un-sourced.
3. **Scope:** Br only, not étale Brauer–Manin; and the claim "classes ramified along the boundary impose no condition" is too strong as worded — a *given* adelic point can violate a ramified class (Thm. 2.1.1 says exactly that such points exist at infinitely many places). The correct form is: *ramified classes impose no additional condition on the existence of a Br-orthogonal adelic point, beyond the unramified classes.*
4. **Concession:** the prior report's sentence — "a Br(U) obstruction is not excluded by degenerate points — exactly Auel–Singer's programme" — and its F verdict keeping "transcendental Brauer on U" open as an independent leg, are **wrong/misleading for the rational Hasse question in the finite-subgroup sense**. The formal lemma is precisely the tool that converts Br(Ṽ)-orthogonality (from the trivial point) into Br(U)-orthogonality. What survives is narrower: the finiteness gap, the étale leg, and the integral/strong-approximation role of Br(U).

## 3. Selmer matrix M(m,n), the 20 j-invariants, and the verdict on A

### 3.1 Environment (actually checked)

Python 3.12.3, SymPy 1.12, Linux x86_64. `gp`, `sage`, `magma`, `singular`, `msolve`, `lean`/`lake`: **not found**. `cypari2`, `flint`: absent. `mpmath` present (unused for decisions). All Selmer decisions use exact integer arithmetic; SymPy `real_roots`/`nroots` used only in one self-test of the real-place rule. The script fails loudly if SymPy is absent. No Magma/PARI/Sage computation is claimed anywhere in this section.

### 3.2 Locations at d477b59 (file:line) — and what does not exist there

- Forms: `docs/G1_FULL_SYSTEM.md:45`: `F0 = m²b² + n²a²`, `F8 = n²b² + m²a²`, `F4 = s(a²+b²)`, `s=(m²+n²)/2`. `docs/FOUR_POINTS.md:11`: `F0 = m² + n²t²`, `F8 = n² + m²t²`, `G4 = 2S(t²+1)`, `GL = G4 − 8mnt`, `GU = G4 + 8mnt` (S = m²+n²). The two normalisations agree (b=1, a=t).
- E_08: `experiments/research-pairing/note4/prior_art_curves.py:8` and `PAIRING_FORMULA_4.md` §1.1: `E_08: y² = x(x − A²)(x − C²)`, `E_LU: y² = x(x − B²)(x − C²)`, (A,B,C) a primitive Pythagorean triple. The identification E_08 = Jac(y² = F0·F8) rests on `experiments/research-pairing/xexc_geometry/fibres.py:155-162` (PARI `ellfromeqn`) and `fibres.txt:39` — **computed evidence only (tier D), not re-proved here**.
- Pair curves: `fibres.py:120-125` MODELS: E_08, E_LU, E_mix, E_c1, E_c2 (x=m/n: A=x²−1, B=2x, C=x²+1). Multiplicities per `XEXC_GEOMETRY.md:126-127`, `fibres.txt:50`: E_08 ×1, E_LU ×1, E_mix ×4, E_c1 ×2, E_c2 ×2 = 10 pair curves, 5 isogeny classes. Generic ranks (`XEXC_GEOMETRY.md:133`): E_08/E_LU 0; E_mix ≤6; E_c1/E_c2 ≤2. `EMIX_RANK.md:137`: rank E_mix(Q(x))=1, over Q(y)=3, E_c1=E_c2=1 (tier D, rests on PARI bounds + Gusić–Tadić).
- Other quotient curves defined in-repo: E_a (`LEDGER.md:130`, `XEXC_GEOMETRY.md:139`); E04 (`G1_FULL_SYSTEM.md:235`); D1 (`G1_FULL_SYSTEM.md:237`, model `scripts/g1_full/dm2.py:4-7,18`); E± (`docs/UNIFORM_RANK.md:11`); E1/E2/E3 (`experiments/genus3/genus3_split.py:14`); Result-3 curves (five `w·f0·f8, w·K, f0·K, f8·K, g4·K` models — see script docstring).
- **No "Selmer matrix" object exists in the repo**: grep for "selmer matrix"/"SelmerMatrix" returns zero hits. **No statement named "Lemma F" exists at the pin in usable form**; the "20 isogeny classes with multiplicities 4/2/2/1/1" table is doc-only/unreleased (needs unreleased `ms/MS.md` + `ms/LEMMA_F_NOTE.md`).
- Descent machinery in-repo: `scripts/second_descent/indep_rank.py` (exact 2-isogeny descent via quartics); `scripts/g1_full/rank_second.py` (Cassels–Tate pairing); note4 closed-form Cassels–Tate pairing (`LEDGER.md:119`, `PAIRING_FORMULA_4.md`, hypothesis H2 §1.2 — formula fails on half the pairs outside H2); referee z13 `experiments/referee_z13/indep_b.jsonl` (PARI `full_selmer2`).
- Fisher Theta_4: commit d477b59's message claims "34 of 34 outputs equal" on rerun, but **no theta/fisher file changed** in `git diff 0f3cc52..d477b59`, no "34 of 34" text exists in-tree, and the CI run page was not checked by the computation strand — **claim unverified in-tree**. `rank_fisher_theta4_gen.py:1-14` covers five named curves only (E+ of (72,65), (920,129), (760,39); D1 of (631,71); E+ of (945,248)). **E_08 is NOT covered** by the Theta_4 rerun or code. The d477b59 commit also relabelled tiers and added `docs/VERIFIED_BUILD.md`; no new mathematics claimed.

### 3.3 The Selmer matrix M(m,n) — definition (NEW construction, labelled as such) + printed instance

**Definition.** Let (A,B,C) be the primitive triple for (m,n) (opposite parity: (m²−n², 2mn, m²+n²); both odd: ((m²−n²)/2, mn, (m²+n²)/2)). E_08: y² = x(x−A²)(x−C²). Let φ be the 2-isogeny with kernel {(0,0)}; E′: Y² = X(X+(C−A)²)(X+(C+A)²) (polynomial identity verified symbolically; C−A=2n², C+A=2m²). Then:

- Sel^φ = {squarefree d | AC, d>0 : C_d locally soluble}, C_d: N² = dM⁴ − (A²+C²)M²e² + (A²C²/d)e⁴.
- Sel^φ̂ = {squarefree d′ | B : C′_{d′} locally soluble}, C′: N² = d′M⁴ + 2(A²+C²)M²e² + (B⁴/d′)e⁴.
- **M(m,n)** is the stacked F₂-matrix over the exponent-vector space: columns = {−1} ∪ primes dividing AC (φ side) / {−1} ∪ primes dividing B (φ̂ side); rows = annihilators of the local images H_v ⊂ (Q_v*/Q_v*²) at every place v | 2ABC, plus the real row e_{−1}=0 on the φ side. Selmer dimension = #columns − rank(M); rank bound: rank E_08(Q) ≤ dim Sel^φ + dim Sel^φ̂ − 2. Local solubility is decided exactly (Hensel-class search reimplementing `indep_rank.py`'s `qp_solvable`; real place by an exact sign rule, self-tested against SymPy `real_roots`). At odd p the local condition is, in the instance below, exactly a (v_p(d), Legendre-symbol) rule. **Concession:** no single closed-form symbolic matrix with (m,n)-polynomial entries was derived; M(m,n) is defined by this descent rule and computed exactly per ratio. The degeneration verdict rests on those exact instantiations.

**Development note (conceded plainly):** an early draft used columns = primes | 2ABC for both sides and an `is_square_qp` with `abs()`, producing vacuous rows and a wrong verdict at one prime (d=2, p=947). Both bugs were found by cross-checks (group-closure assertions, direct mod-p^k enumeration) and fixed; the final script asserts group-closure of every Selmer set and ker-dim consistency.

**Printed instance — M(m,n) for E_08 at (m,n)=(947,459), primitive (A,B,C)=(343064,434673,553745).** dim Sel^φ=2, dim Sel^φ̂=1, dim Sel²=3, rank bound 1. Sel^φ = {1, 2257, 1107490, 2499604930}; Sel^φ̂ = {−1, 1}.

```
M^phi, columns S0 = [-1, 2, 5, 19, 37, 61, 110749]:
  place        -1    2    5   19   37   61 110749
  p=2           1    0    0    1    0    0    0
  p=3           1    1    1    0    0    0    0
  p=17          0    0    1    0    1    1    1
  p=19          0    0    0    1    0    0    0
  p=947         1    1    1    1    1    1    0
  R(inf)        1    0    0    0    0    0    0
  rows=6 cols=7 rank=5 ker dim=2 (= dim Sel^phi)

M^phihat, columns S0 = [-1, 3, 17, 947]:
  place        -1    3   17  947
  p=2           0    1    0    1
  p=5           0    1    1    1
  p=37          0    0    1    1
  p=61          0    0    1    1
  p=110749      0    0    1    0
  rows=5 cols=4 rank=3 ker dim=1 (= dim Sel^phihat)
```

Legendre-symbol form of the φ local conditions (exact fit, no mixed groups at any odd prime): p=3: (d*/p)=+1 required (p∤d); p=17: same; p=947: same; p=19: p∤d required, no symbol condition; p=5, 37, 61, 110749: no condition; p=2: Hilbert-symbol rows as printed. (Here d* is the signed p-free part of d.)

**Validation (independent check):** the construction reproduces the referee z13 PARI `full_selmer2` results in `indep_b.jsonl` on **11/11 rows** (both dim Sel² = dφ+dφ̂ and dim S′ = dφ̂; zero undecided classes): (13524,6949) LU 4/2; (12627,8788) 08 5/3, LU 3/1; (947,459) 08 3/1, LU 4/3; (6640,5289) 08 4/4; (13899,1180) 08 3/3, LU 3/1; (5543,953) LU 5/4; (11,4) 08 3/2; (16,5) LU 3/2. The identity dim Sel² = dφ+dφ̂ is empirically validated against this independent implementation; the exact sequence was not re-proved.

### 3.4 j-invariants — 18 named curves computed, 20 NOT matched (gap flagged)

All j computed exactly with SymPy over Q(m,n) (or Q(x), x=m/n); all 18 are non-constant (exact evaluations at (7,3) and (11,4) differ). With q1 = m⁴−2m³n+2m²n²+2mn³+n⁴, q2 = m⁴+2m³n+2m²n²−2mn³+n⁴ (q1·q2 = m⁸+14m⁴n⁴+n⁸):

1. **E_08**: j = 16·q1³·q2³ / (m⁴n⁴(m−n)⁴(m+n)⁴(m²+n²)⁴); Δ = 256·m⁴n⁴(m−n)⁴(m+n)⁴(m²+n²)⁴.
2. **E_LU**: same j as E_08 (twist pair, verified equal).
3. **E_mix**: j(x) = 16·(x⁸+16x⁶−18x⁴+16x²+1)³ / (x²(x−1)²(x+1)²·q1(x)²·q2(x)²).
4. **E_c1**: j(x) = 16·(x⁴+14x²+1)³ / (x²(x−1)⁴(x+1)⁴).
5. **E_c2**: j(x) = 256·(x⁴−x²+1)³ / (x⁴(x−1)²(x+1)²).
6. **E_a**: j = 256·(m²−mn+n²)³(m²+mn+n²)³ / (m⁴n⁴(m²+n²)²).
7. **E04**: j = 256·(m⁴−m²n²+n⁴)³ / (m⁴n⁴(m−n)²(m+n)²) — **identical j-function to E_c2** (verified by substitution x=m/n; they are twist/isogenous, not distinct j's).
8. **D1**: j = −4·(m⁸−50m⁴n⁴+n⁸)³ / (m⁴n⁴·q1²·q2²).
9. **E+**: j = −16·(m¹²−14m¹⁰n²−64m⁹n³−49m⁸n⁴+64m⁷n⁵+188m⁶n⁶+64m⁵n⁷−49m⁴n⁸−64m³n⁹−14m²n¹⁰+n¹²)³ / (m²n²(m−n)²(m+n)⁶(m²+n²)⁴·q1²·q2²).
10. **E−**: E+ at (m,−n) — a different j-function (odd-n terms change sign).
11. **E1**: j = 16·(m⁸−2m⁷n+2m⁵n³+14m⁴n⁴+2m³n⁵−2mn⁷+n⁸)³·(m⁸+2m⁷n−2m⁵n³+14m⁴n⁴−2m³n⁵+2mn⁷+n⁸)³ / (m⁴n⁴(m−n)⁸(m+n)⁸(m²+n²)⁴·q1²·q2²). (An earlier draft of E1 was wrong — it assumed a transformed cubic had root 0 with c0≠0; corrected via the z=2 transform; check value j(5,2) ≈ 2150.892 matches the E2 sample coincidence noted in prototypes.)
12. **E2**: j = (m⁸−4m⁶n²+14m⁴n⁴+4m²n⁶+n⁸)³·(m⁸+4m⁶n²+14m⁴n⁴−4m²n⁶+n⁸)³ / (m⁸n⁸(m−n)⁴(m+n)⁴(m²+n²)⁴·q1²·q2²).
13. **E3**: j = 16·(m¹⁶+4m¹⁴n²+36m¹²n⁴−4m¹⁰n⁶+182m⁸n⁸−4m⁶n¹⁰+36m⁴n¹²+4m²n¹⁴+n¹⁶)³ / (m⁴n⁴(m−n)⁴(m+n)⁴(m²+n²)⁸·q1²·q2²).
14. **Result-3 E_B (w·f0·f8)**: j = 256·(m⁸−m⁴n⁴+n⁸)³ / (m⁸n⁸(m−n)²(m+n)²(m²+n²)²).
15. **Result-3 wK**: j = −4·(m⁴−8m³n+2m²n²+8mn³+n⁴)³(m⁴+8m³n+2m²n²−8mn³+n⁴)³ / (m²n²(m−n)²(m+n)²(m²+n²)⁸).
16. **Result-3 f0K**: j = −4·(m¹²+2m¹⁰n²+15m⁸n⁴−36m⁶n⁶+143m⁴n⁸−62m²n¹⁰+n¹²)³ / (m²n⁶(m−n)²(m+n)²(m²+n²)⁴·q1²·q2²).
17. **Result-3 f8K**: j = −4·(m¹²−62m¹⁰n²+143m⁸n⁴−36m⁶n⁶+15m⁴n⁸+2m²n¹⁰+n¹²)³ / (m⁶n²(m−n)²(m+n)²(m²+n²)⁴·q1²·q2²).
18. **Result-3 g4K**: j = 64·(m²−3n²)³(3m²−n²)³ / ((m−n)²(m+n)²(m²+n²)⁴).

**Gap (flagged, nothing invented):** 18 named curves, only **16 distinct j-functions** (E_08=E_LU; E_c2=E04). The wall doc's "20 j-invariants / 20 isogeny classes with multiplicities 4/2/2/1/1" is **not matched at d477b59** — the Lemma F table is unreleased, and no other quotients are defined in-repo. The 2 missing classes (and the multiplicity table) remain doc-only. Generic-rank claims for these quotients (wall-doc Q2) were not recomputed here beyond the repo's stated ranks in §3.2.

### 3.5 Degeneration test + verdict: DEAD ON THIS EVIDENCE

**Test.** A "degeneration" would mean dim Sel² constant (=2, forcing rank 0) across a whole subfamily, i.e. the matrix rank forced. Variation of dim Sel² inside one fixed residue class refutes that. Exact Selmer dims computed for:

- **S1** — C = m²+n² prime, grouped by (m mod 24, n mod 24), up to 6 per class, m≤400 (9,126 C-prime ratios sieved; 6 classes with ≥4 members): dims vary in **every** class: (10,1): [3,4,3,4,4,2]; (11,6): [2,3,4,3,3,3]; (7,6): [2,4,3,3,3,4]; (16,1): [3,4,3,5,4,6]; (6,5): [4,4,5,3,3,3]; class (7,2): [2,3,3,4,2,2]. Values 2–6 all occur.
- **S2** — classes mod 840: **no class with ≥3 members in range**; yielded nothing (honest null — S1/S3 cover fixed residue classes instead).
- **S3** — classes mod 32, C prime: (7,2): [2,3,3,3]; (13,4): [4,5,6,6]; (13,8): [3,3,4,4]; (16,5): [4,4,6,4] — all vary.
- **S4** — thin family n=1, m²+1 prime, m even to 2000, fixed ω(ABC)=6: (14,1):3, (20,1):4, (36,1):2, (40,1):4, (54,1):3 — varies at fixed ω.
- **S5** — hard-row context: (11165,7548) E_08: dim Sel²=6 (dφ=0, dφ̂=6), rank bound 4 — **weaker than the wall doc's Magma 2-power bound 2** (consistent, not contradictory: Selmer bound is an upper bound); (13899,1180) E_08: dim Sel²=3, rank bound 1; E_LU: 3.

**Verdict: DEAD ON THIS EVIDENCE.** The uniform version of target A — a single algebraic degeneration of M(m,n) forcing rank 0 across a subfamily — shows no trace in any subfamily tested: dim Sel² takes values 2, 3, 4, 5, 6 inside single fixed residue classes (mod 24 and mod 32) with C prime, and varies in the thin n=1 family. No subfamily tested has constant dim Sel² = 2.

**Search scope / not tested (verdict does not cover):** larger moduli (mod 840 classes unpopulated in range; moduli >32 untested); C composite ratios; the other Lemma F quotients (only E_08 tested — E_LU/E_mix/E_c1/E_c2 untested for degeneration); 2^∞-descent or root-number rescues; a closed-form symbolic rank-drop proof. If any rescue is pursued, the exact next step is: pick the proposed subfamily, compute dim Sel² on ≥6 members with the saved script, and show constancy — the script makes that a minutes-long check.

**Whether anything blocks this from being the final word on A:** the *uniform-theorem* version is settled negatively on the evidence above within its stated scope; what blocks a *universal* final word is the untested scope just listed (other quotients, larger moduli, composite C, 2^∞-descent) plus the two missing Lemma F classes (unreleased notes). No further E_08 matrix work is needed unless a specific rescue subfamily is proposed. The script below makes any such proposal cheaply falsifiable.

### 3.6 Script

Self-contained, standalone-runnable, prints the matrix, the j-values, and the degeneration-test results, environment recorded at top, fails loudly if SymPy is absent: `reviews/selmer_matrix_e08.py` in the workspace checkout (untracked file, NOT added/committed; md5 `7b6781ddf7a721186bb329d7431543af`, 676 lines, verified on disk by the coordinator). Identical copies at `/tmp/selmer_matrix_e08.py` and `/tmp/selmer_work/selmer_matrix_e08.py`. Full run output: `/tmp/selmer_matrix_e08_output.txt` (exit 0; all assertions passed; no undecided classes; 11/11 validation).

## 4. Hard-rows reconciliation at d477b59 — reclassification confirmed

Tree evidence: `experiments/census-extended/CENSUS_EXTENDED.tsv` (21,600 lines; header line 2: m, n, type, block, step, detail, label (as committed), closing curves, second program, conditions that remain, another closure). All six hard rows have step "open", label OPEN in the main table, **and a non-empty "another closure" column**. `LEDGER.md:185` (verbatim in substance): 916 degenerate-type ratios 11000<m≤14000, 6 open in the table; the three open in every earlier step closed by X9's case-split second descent at twice-square partners, rank 0 by Magma; "so each of the six rows open in the table has a computed closure elsewhere"; review REFX9K: holds with gaps, step 3 by one program per ratio, tier D, not counted. `census_extended.txt`: "open — open (closure elsewhere) 6"; "case-split route curves: 22 of 22 rank 0 by Magma". `experiments/census-extended/build_table.py:33` (_R1), `:36` (_H7), `:39-52` OTHER_CLOSURES dict; `README.md:1-30` (run 18, tier D, not counted; REFX9K review).

| Row | Classification | Gaps / status |
|---|---|---|
| (11165,7548) | X9 partner closure at twice-square partner (18713,3617) | Magma MordellWeilShaInformation + 2-descent + Cassels–Tate; quartics 1235/1346, d=3617, twist −1; step 3 by `indep_class.py` only (two degenerate tuples); step 8 by `verify_eq.py` only; rank 0 needs Cassels–Tate (no plain 2-descent certificate). Tier D, **not counted**. |
| (12204,9853) | X9 partner closure at (22057,2351) | TwoPowerIsogenyDescentRankBound 0; quartics +45/+15, d=4702. Tier D, not counted. |
| (13899,1180) | X9 partner closure at (15079,12719) | #TwoSelmerGroup=#E[2] or TPID 0; quartics 1235/1345/1236/1346 +16/+26/+36/+46; full-2-torsion curves among them. Tier D, not counted. |
| (12201,7360) | Run-7 Demjanenko–Manin chain (H7, F4, g4·K) | Rank 1 exactly via complete 2-descent + Cassels–Tate (`rank_second.py`); reviewed z7, not rechecked in run 18. Tier D, not counted. |
| (13348,3795) | Run-7 Demjanenko–Manin chain (H7, same step) | Same H7 step as above. Tier D, not counted. |
| (12703,2767) | Run-7 DM chain through partner (7735,4968) | Same H7 step. Tier D, not counted. |

`reviews/review_refx9k.md:167`: "the three G3 closures hold with gaps (tier D; step 3 one program…)". **Reclassification confirmed from the tree:** all six rows are OPEN in the main census route and simultaneously closed-with-gaps in the "another closure" column; the extended census is an experiment and none of the six is counted. Recent row work (including the row-3 Chabauty) is second proof / hardening of closures that already exist at tier D — not new closures. This matches the owner's correction and the wall doc's correction section exactly. Row work is deprioritised, as the owner directed; finishing the row-3 Chabauty step if Magma returns is a cleaner second proof, not a first closure.

**Doc-only flags:**
- The wall doc's claim that a separate session cut (13899,1180) to two covers via descent over Q(i), needing elliptic Chabauty over Q(i): **absent from the tree at d477b59** — only general elliptic-Chabauty mentions exist (e.g. MOONSHOT_M2, LP.md saying the rank condition fails there). **DOC-ONLY / unverified in-repo.**
- The (13899,1180) genus-2 polynomial as printed in the wall doc (`y²=(t²+1)(1392400t²+193182201)(194574601t²−65603280t+194574601)`, extra-factor-2 twist warning): **DOC-REPORTED only**. The full sextic was NOT found in-tree; only partial coefficient corroboration exists (`routes_open.jsonl:341-355`: "legendre": [1392400, −191789801], [65603280, −161772961]; `indep_b.jsonl:52-53`: A=191789801, B=32801640, C=194574601). Do not present the polynomial as tree-confirmed.

## 5. CI status for d477b59 — read-only, signed-out view

Read the GitHub Actions list and individual run pages (signed-out fetch; logs require sign-in and were not viewed).

| Workflow | Run | Commit / branch | Trigger / date (UTC) | Conclusion as shown on the run page |
|---|---|---|---|---|
| **CI** (`ci.yml`) | **#112** (run id 47144648861) | `d477b59`, `main` | push, Dec 3, 2026 15:56 | **Status Success** (explicit on the page), 37m 4s. Sole annotation shown: "Axiom audit — AUDIT OK: 2835 theorems (including auxiliary ones), standard axioms only". |
| **research** (`research.yml`) | **#16** (run id 47144715162) | `d477b59`, `main` | manually triggered, Dec 3, 2026 15:57 | **Status Success** (explicit on the page), 1h 36m 46s. No annotations shown in the fetched text. |
| **lean-ci** (`lean-ci.yml`) | *none on d477b59* | — | — | **No run exists on this commit by design**: at d477b59 the workflow triggers only on pushes to `lean-ci/**` branches and manual dispatch (header comment: "this workflow runs on nothing else"; "ci.yml does not run on these branches"). Latest lean-ci run is **#156** (run id 47036862868), **Status Success**, on candidate commit `a0a7a4b` (`lean-ci/r21`), Dec 3, 2026 04:39, 9m 6s, same audit annotation (2835 theorems). Tree equality between `a0a7a4b` and `d477b59` was **not** established. |

**Limitations (exact):** the signed-out run-page fetches show run-level status only; per-job breakdowns and logs are behind "Sign in to view logs" and were not read. In particular, whether CI #112's long `[full ci]` jobs (`four-points`, `census-support`, `twist-search` — the commit message contains `[full ci]`, which per `ci.yml`'s header enables them) ran and passed individually, vs. showing as skipped, **cannot be determined from the fetched text**; do not infer it from the 37m duration.

**Commit-message check:** the message claims "a verified build of the census closures and the capstone, Fisher's Theta_4 rerun, tiers relabelled". The CI evidence read **is consistent with and does not contradict** that message at run level (CI Success + audit annotation; research Success), but **leaves it unverified at job/log level**. One nuance: `docs/VERIFIED_BUILD.md` at d477b59 attributes the verified build to lean-ci run **47025229518** on a candidate tree (a different run id from lean-ci #156 read above), and says the 0.8.4 Lean files differ from the 0.8.3 files it records only in docstrings/comments. That link was not verified; it is not a contradiction, but do not cite 47025229518 as "the d477b59 run" — the runs *on* d477b59 are CI #112 and research #16. Separately, the Fisher Theta_4 "34 of 34" rerun claim is unverified in-tree (§3.2).

**Tagging precondition:** both workflows that run on a `main` push/manual trigger for this commit show explicit Success on their run pages. lean-ci never runs on `main` commits, so if the owner's "CI green" precondition means CI + research on d477b59, it is met on the evidence read, subject to the job-level caveat above. **No tag was created and no script was run.** Tagging still needs the owner's explicit go-ahead, as before; `release_0_8_4.sh` does not exist in the repo tree at d477b59 (checked Dec 3, per the addendum).

## 6. What remains blocked

1. **Unreleased notes (blocks Lemma F / G1E / G2 / PRIOR verification).** G1E.md, G2.md, MS.md, LEMMA_F_NOTE.md, PRIOR.md, round-23 bundle remain unavailable in this VM. The "20 isogeny classes" table, the Q(i) descent for (13899,1180), and every doc claim resting on the notes stay conductor-reported, unverified. The owner would need to upload the bundle into this workspace for any of it to be checked.
2. **Magma (blocks row hardening + genus-2 rank bounds).** Full Magma is a licence decision for the owner. The 60-second calculator remains the only access; row-3 Chabauty and the (13899,1180) Richelot/Chabauty steps wait on it. Nothing in this report changes that.
3. **PARI/Sage/Singular/Lean toolchain (blocks reruns).** All absent in this environment. The Selmer work was done in exact SymPy/integer arithmetic and validated against a committed PARI transcript (11/11), but no PARI/Sage rerun was performed here, and no Lean build was attempted. A pinned-environment rerun (Python 3.13 / cypari2 2.2.9 / PARI 2.17.4, per the repo) is still owed for the Fisher Theta_4 claim and for independent confirmation of the Selmer construction.
4. **Br(U) finiteness + approximation step (blocks the unqualified "Br(U) dead").** Br(U)/Br(ℚ) finite is unverified; the trivial-point approximation/local-constancy step was not source-verified (§2). The étale Brauer–Manin leg and the integral/strong-approximation role of Br(U) are untouched by the formal lemma. U itself needs pinning down (V vs Ṽ usage, §2(i)).
5. **Harari primary text (blocks upgrading §2).** Duke paper paywalled; §2 rests on authoritative secondary treatments read directly. Reading Harari Thm. 2.1.1 / Cor. 2.6.1 in the primary text would close the labelling gap but is not expected to change the verdict, given the secondary statements read.
6. **CI job-level detail (blocks a stronger "green" claim).** Signed-out view only; per-job conclusions and logs unread. A logged-in read of CI #112's jobs would close this and is the remaining precondition detail before tagging, alongside the owner's go-ahead.
7. **A's remaining scope (blocks a universal final word).** See §3.5: other quotients untested for degeneration, moduli >32 untested, C composite untested, 2^∞-descent/root-number rescues untested, 2 Lemma F classes missing. Each is falsifiable in minutes with the saved script if a concrete subfamily is proposed — none is a standing research programme on this evidence.
