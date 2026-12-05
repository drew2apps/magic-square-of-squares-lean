# Strand 2 — G1E / G2 / barrier D

**Written by an AI model. Not read by a person. Tier D throughout.**

**Pin for all repo facts: `d477b59b11c12ac936e94116062c0e4964ad58eb`
(Release 0.8.4, origin/main HEAD).** Worked from a read-only `/tmp`
extraction (`git archive d477b59 | tar -x -C /tmp/strand2-pin`). The live
checkout `~/workspace/mssq3-v6-claims` (at `44bf07b`) was left untouched
except for the new files this strand was asked to write in `reviews/`.
Nothing was pushed, committed, tagged, emailed, or messaged. Nothing in
`~/workspace/user/files/` was modified. Drew's authorization (Dec 3, 2026
19:50 PST) for code/git work was the basis for the two NEW check scripts;
no other code was executed on repo material.

**Evidence discipline.** Every claim below is sorted
**kernel-checked / computed / prose-only**, and the sort is kept visible.
No count is quoted without re-reading its source at the pin or in the
notes bundle. Literature is labelled read-directly only where primary
text was read (here: the M3-12 paper's `lem:ram` / `lem:genera` /
`prop:table` in the v3 tex, and G1-B's note/scripts at the pin — both
tier D/C sources themselves, not person-read). One-program and mod-p
evidence is never presented as an exact certificate. Everything in the
notes bundle is AI-written tier D, unread by a person.

**Sources read in full:** `~/workspace/user/files/G1E.md` (555 lines),
`~/workspace/user/files/G2.md` (626 lines),
`~/workspace/user/files/RUN_1977.md`,
`~/workspace/user/files/Magic_squares_of_squares_past_the_wall-d366f7ce.md`
(G1E/G2/D rows only),
`~/workspace/mssq3-v6-claims/reviews/blockers-A-to-F-research.md`
(§6/D verdict and §2/Q3, plus the addendum's "geometric half done at
tier D" correction, which this strand takes as given and does not
relitigate).

**Established corrections taken as given (not relitigated):** the
geometric half is done at tier D (Lang exceptional set contains only
genus-0/1 curves); the cover degree 2^8 is the squaring/Lucas map and 64
is Auel–Singer's linear projection; all six hard census rows already
have tier-D closures (hardening only).

## 0. What is missing — the master blocked list

The scripts and outputs the notes reference were **NOT uploaded** — only
prose notes. Per the task, no code quoted inside the notes bundle was
executed without reading it first, and in fact none of it could be read
at all: it is absent. Every claim depending on the following is marked
**UNVERIFIABLE-FROM-BUNDLE** in the tables below:

- G1E: `line_cert.py`, `g1e_lib.py` (`shift_x`, `support_at`,
  `support_curve_inf`, `newton_e`, `resultants_modp`), `generic_cert.py`,
  `special_lines.py`, `p6_sage.py`, `symbolic_check.py`, `run_pencil.py`,
  `collect_pencil.py`, `controls_planted.py`, `MANIFEST.txt`, all
  `certs*/`, `gen_spec/` (544 JSON), `gen_check.txt`, `gen_modp.txt`,
  `p6_*.log`, `symbolic_check_*.log`, `lines_1977.txt`,
  `reports/refg1e.md` (the hostile review REFG1E, including its claimed
  independent reproduction of route (a)).
- G2: `q1/configs.py`, `q1/configs2.py`, `q1/verify.py`, `q1/verify3.py`,
  `magma/gen_magma.py`, `q1/families/*`, `q1/fpsearch/*`,
  `q2/genus_bound.py`, `q2/genus_cert.py`, `q2/s1_table.py`,
  `genus_cert.txt`, `q3/chi_table.py`, `q4/gamma_plus.py`,
  `q5/orbi_count.py`, `count_m2.txt`, `count_m4.txt`, `q5/sq_test.py`,
  `q5/klein/*`, `q6/*` (`k0cubics.py`, `gen_k0_magma.py`, `magma/*`,
  `diag6.py`, `diag6b.py`, `diag6_identities.py`, `star8.py`,
  `star_k.py`, `par21_explicit.py`, `par22.py`, `knet8.py`, `k8.py`,
  all `*_QQ.txt` / `*_p32003.txt` outputs), `k2_check.py`.
- Toolchains: **no Magma, Singular, Sage, or PARI/GP in this VM**
  (`which magma singular sage gp` all empty). Even if the G2 scripts
  existed, the Magma/Singular steps could not be rerun here. SymPy and
  NumPy were available and were used for the two NEW checks below.

**Repo presence at the pin (grep of the full tree).** Filename search
for `*line_cert*`, `*generic_cert*`, `*g1e*`, `*orbi*`, `*configs2*`,
`*star8*`, `*diag6*` found **nothing** for G1E/G2 (only the pre-existing
round-17 `ts_new24_*` / `new24_exact.json` tensor-scan files). Content
grep for `line_cert|generic_cert|G1E-LC|G1E-GL|orbi_count|configs2.py|
star8|diag6b|genus_bound.py|genus_cert.py` over `*.md/*.py/*.lean/*.txt`
returned **zero hits**. Content grep for the 292 bound / Theorem 9.6 /
`H^0(Z, S^2 Omega_Z)` in `experiments/` and `docs/` returned **zero
hits**. **Consequence: nothing of the 1977-line work, the generic-line
computation, the G2 enumerations, or the §9/§10 computations is present
in the repo at the pin.** The 1977-line run and the G2 degree-8 work are
notes-bundle-only. What *is* present and was used as grounding: the
tensor file `experiments/research-pairing/round17/round17_tensor_scan/
new24_exact.json` (sha256 `5f7b4a7c29d571491b01251af45932cadddef6e846efffbf7fbd4de9ff0639f5`,
**identical** to the hash G1E §5.6 quotes for it), the regularity
checker `ts_new24_exact.py`, and the whole G1-B apparatus
(`experiments/genus1_bound/G1B_NOTE.md`, `g1_degree_bound.py`,
`G1C.md`, `r17check/check_more.py`).

**NEW scripts written by this strand** (labelled NEW, in `reviews/`
alongside this report; md5s recorded here):

- `strand2-lemmaD-check.py` — md5 `6ad4c463c746a8f470be88068612053f`
- `strand2-genus2-bound-check.py` — md5 `29be5d8c47dae53ada0a60bbf15e74c2`

Both read only the `/tmp` pin extraction / the notes' printed formulas;
neither modifies the checkout or the bundle.

## 1. Claim-by-claim verification table

Verdict key: **HOLDS-AS-WRITTEN** (checked here) · **SOUND-CONDITIONAL**
(argument valid given stated premises, premises unchecked) ·
**PLAUSIBLE-SKETCH** (coherent but with gaps a person must close) ·
**UNVERIFIABLE-FROM-BUNDLE** (depends on missing scripts/outputs) ·
**NOT-CHECKED** · **CONCEDED-OVERTURN** (prior verdict overturned).

### 1a. G1E route (a) — generic line and Lemma D (task a)

| id | claim (G1E §) | verdict | evidence / gap |
|---|---|---|---|
| G1E-P1 | 9 tensors `pp_1..pp_9` regular on `V~` (§2, §8) | SOUND-CONDITIONAL (cited, not re-checked) | Two independent exact checks cited (round-17 `ts_new24_exact.py`, G1C `r17check/check_more.py`, re-run by REFG1B). The checker and the tensor file **are** at the pin; the checks were **not** rerun here. Tensor-file hash matches G1E's quote exactly (see §0). Regularity is the single largest cited premise of the whole strand. |
| G1E-P2 | G1Z-1: tangent lift of a genus ≤ 1 curve lies in `Z` (§6) | HOLDS-AS-WRITTEN (prose proof re-derived) | Rank argument re-derived by hand: `x'a + u'b = (lambda'/lambda) N`, `x' ≠ 0` ⇒ rank ≤ 2; `c = 0` ⇒ `N = 0`. Vertical-line case identity verified by hand algebra: `det(N,a,b) = -u^71 det(N~, a~, N~_w)` from `N = u^24 N~`, `a = u^25(N~_y + w N~_x)`, `b = 24u^23 N~ - u^22 N~_w`. Density/`x'`-zero-finiteness and surjectivity of `Gamma^ → Gamma` are standard char-0 steps, stated not proved — low risk, flagged. Hypotheses used (regularity, char 0, no degree hypothesis) match the proof as written. |
| G1E-R | Lemma R: `ord_e Res = Σ_P l(O_P/(F,G))`, content formula (§3) | PLAUSIBLE-SKETCH | Classical resultant/intersection-multiplicity relation; proof sketch (PGL move to make leading coefficient a unit, norm = determinant, DVR length = cokernel length) is coherent. The `det^(n^2)` rescaling and the "closed point of degree r becomes r points" steps are asserted, not derived. Not independently re-proved here. Application hypotheses (content removed, `Res ≠ 0` via §5.1(i)) are stated correctly in each use. |
| G1E-E | Lemma E: length `≥ 2 covol` (§3) | PLAUSIBLE-SKETCH | Lattice-point argument re-checked: monomials outside `nΓ₊` cannot lie in `J^n` (convexity + quadrant-closed), so `l(O/J^n) ≥ #lattice points = n²covol + O(n)`; `e(J) ≥ 2covol` follows. The Serre "length = multiplicity for a system of parameters of a Cohen–Macaulay ring" step is cited with theorem numbers explicitly left for a person (note admits this). Singular `e(J) = 2covol` check on four ideals is UNVERIFIABLE-FROM-BUNDLE (no script/log). The `m`-primary hypothesis is handled in the note by a trivial bound 0 when chains miss an axis; the §4.2 table chains all meet both axes (read directly from the table). |
| G1E-S | Lemma S: specialisation bounds the gcd (§3) | HOLDS-AS-WRITTEN (prose proof) | Gauss-lemma proof re-checked: `φ(F₁) ≠ 0` ⇒ `φ(G) ≠ 0` and `φ(G) | φ(F_i)`, so `deg G ≤ deg gcd(φ(F_i))`. Correct as written. |
| G1E-D1 | Degree premises: `A_k` total degree ≤ 78, y-degree ≤ 64 (§5.2) | **COMPUTED** (NEW script) | `strand2-lemmaD-check.py`, exponent-only upper bounds from the pin tensor file: max total degree bound **78**, max y-degree bound **64** — exactly the claimed values. (Bounds are upper bounds; cancellation could only lower them. A full SymPy expansion timed out and was abandoned; the exponent bounds are what Lemma D needs.) |
| G1E-D2 | Minor degrees: formal x-degree 233, u-degree 71, c-degree ≤ 192 (§1, §5.2) | **COMPUTED** (NEW script, + hand proof) | Combinatorial bound from the per-`(tensor,k)` degree table, using the derivative drop for row `a`: x-degree **233** exactly, c-degree **191** (≤ claimed sharp 192). The u^72 vanishing is proved by hand: top u-coefficients are `(A₀, (A₀)_y, 24A₀)` — rows 1 and 3 proportional — so every 3×3 minor's `u^72` coefficient is 0. Premise checked: every `pp` tensor has a nonzero `k = 0` term and `k ∈ 0..24`. The integer matrices `C_j` themselves are **not** given in the note (only `random.Random(20261202)`, entries in `[-9,9]`), so no *specific* `M_j` was recomputed; the bounds hold for *every* column triple and every integer combination, which is stronger than needed. |
| G1E-D3 | Propagation 234 → 467 → 538, and 305 at infinity (§5.2) | HOLDS-AS-WRITTEN (arithmetic + algebra) | `234 + 233 = 467` ✓; `467 + 71 = 538` ✓; `234 + 71 = 305` ✓. Binomial-expansion degree count at `s(c) = P/Q` re-derived: `deg ≤ 234 + (a-m) + (233-a+m) = 467` given `a ≤ 233`. Centre shift by `S^71` adds ≤ 71 ✓. Infinity substitution `u = c + (5-2c)ξ + t` adds ≤ 71 to 234 ✓. **Unchecked premise:** the two centre rational functions `u₀ = (5c-6)/(c-2)` and `(c+4)/(8-3c)` for the `tau`/`tau'` directions are stated without derivation; their denominators are nonzero at every integer good slope except `c = 2` (skipped slope in RUN_1977 §1) and `c = 8/3` (non-integer) — so no good slope is lost, but the formulas themselves were not derived here. |
| G1E-D4 | Specialisation commutes with local expansions; vanishing at > deg-bound good slopes ⇒ identical vanishing (§5.2) | SOUND-CONDITIONAL | Polynomial-identity argument is correct *given* the degree bounds and `Q(c*)S(c*) ≠ 0` at the slopes used, and given that the reference content is attained (nonzero at `c = -2`, hence the generic coefficient is not identically zero). The "good slopes" condition is exactly RUN_1977's general-position check (slopes `0, ±1` excluded; `c = 2` skipped), which disposes of every denominator `Q ∈ {1, c, 1+c, 1-c, c-1}`. **But:** the 544 specialisation outputs themselves are UNVERIFIABLE-FROM-BUNDLE, so the *factual* input to this argument (identical supports at 544 slopes) is unchecked. |
| G1E-D5 | Counts exceed bounds: 240/473/544/311 vs 234/467/538/305 (§5.3) | HOLDS-AS-WRITTEN (arithmetic) | Each count exceeds its bound (by 6, 6, 6, 6). Sum of generic lower bounds `27184` re-added from the §4.2 table ✓; `D_p = 27184` at `c* = -2` is a claimed computation (UNVERIFIABLE-FROM-BUNDLE). |
| G1E-GL | Lemma GL: generic-line gcd is exactly the special factors, sum 27184 (§5.1) | SOUND-CONDITIONAL | Chain (i)+(ii)+(iii) is valid as written **given** P1, Lemmas R/E/S/D, and the two computations (544 exact specialisations + one mod-p gcd), both UNVERIFIABLE-FROM-BUNDLE. No step in the chain as written smuggles a curve degree bound. |
| G1E-V | §5.4: non-special curve meets generic line at a non-special point ⇒ only special lines (§5.4) | HOLDS-AS-WRITTEN (prose proof) | Transcendence argument re-checked: `O = (2,5)` lies on no special line (checked against all 13: `x=2`, `y=5`, `x+y=7`, `y≠x+2`, `y≠x-2`, affine) ✓; a point of `Gamma ∩ l` for a special line `l` has coordinates in `k` (finite intersection, `k` algebraically closed), so the slope of `OP` would lie in `k`, contradicting `c` transcendental over `k` ✓; the line at infinity is special, so `P` is affine ✓. The `k(c)`-gcd invariance (Euclid's algorithm stays in `Q(c)`) is correct. Depends on G1Z-1 surjectivity (see G1E-P2). |
| G1E-AVOID | Route (a) avoids the degree bound honestly (§0, §5.5) | **YES, as written** | No G1-B, no Miyaoka Remark G, no curve-degree hypothesis is used anywhere in §§3–5.4. The only "bound" is the polynomial degree in the pencil parameter `c` (≤ 538) — a bound on local Taylor data, not on curves. The 1977-line route *does* need G1-B (RUN_1977 §1 is explicit about this); route (a) does not. This is the strand's clearest positive finding on (a), conditional as in G1E-GL. |
| G1E-P5 | Genera over the 13 special lines (§7) | SOUND-CONDITIONAL + one hand check | `special_lines.py` is missing (UNVERIFIABLE-FROM-BUNDLE). The paper's `lem:genera` and `prop:table` were read directly in the v3 tex (tier C source): corner/edge/centre/`alpha=0`/`beta=0` rows match G1E's table exactly. The `alpha = ±beta` row (b=5, r=4, 16 components, genus 5) is **not** in the paper's table (the paper lists `alpha±beta = ±√3E`, genus 49) — it was hand-checked here from `lem:genera`: the line `y = x+2` meets the cell lines in 5 distinct points (1 triple, 2 double, 2 simple), giving b=5, r=4, genus `1+2²(5-4)=5`, `2^{8-4}=16` components ✓. The "128 conics" identification (64+64) and exceptional-curve count (256) follow from the same lemma + the paper. |

**Task (a) answer.** The generic-line argument is *sound as a written
argument conditional on P1 and on the two missing computations*. Lemma D's
degree premises are **independently verified from the repo tensors at
the pin** (78/64/233/191), its propagation arithmetic is exact, and the
specialisation-transfer logic is correct given good slopes. No hidden
hypothesis and no degree-bound smuggling was found in §2/§5.2 — with two
pinpointed soft spots: (1) the `tau`/`tau'` centre formulas are
underived; (2) Lemma R/E proofs are sketches with cited facts a person
must check (Matsumura numbers; PGL/rescaling steps). Route (a) avoids
the degree bound honestly.

### 1b. Per-line certificate and the 1977-line run (task b)

| id | claim | verdict | evidence / gap |
|---|---|---|---|
| G1E-LC1 | Lemma LC statement + procedure (§4.1) sound as written | SOUND-CONDITIONAL | Steps (1)–(4) cohere: exact minors/supports over `Z`, Newton lower bounds via R+E, mod-p homogeneous gcd upper bound via S, verdict iff sums equal. **Safety direction checked:** the centre list need only be a *subset* of fibre points for the lower bound to be valid (missing centres weaken, never inflate, the bound; a non-special `Z`-point would make the sum fall short of `D_p`, i.e. FAIL, not false CERTIFIED; a lower bound exceeding `D_p` is flagged ERROR). What the procedure cannot self-check without the code: exactness of the supports (a mod-p support could be too small — the note correctly insists on exact-over-`Z` supports), the degree-drop resultant identity `Res_(n,n) = (-1)^k g_n^k Res_(n-k,n)` (implementation detail, not derived in the note), and the general-position check. |
| G1E-LC2 | Multiplicity pattern `(2809⁴, 2539⁴, 2565, 295, 5, 5; 2922)`, sum 27184, on every line tested (§4.2) | UNVERIFIABLE-FROM-BUNDLE | Table arithmetic re-added ✓ (27184). The chains/supports and the mod-p orders are claimed outputs of missing code; no `certs/` JSON exists in the bundle or the repo. The pattern's *shape* is geometrically plausible (cell/centre/`alpha=0`/infinity contributions) but that is not verification. |
| G1E-LC3 | 14 rational lines CERTIFIED (§4.3); controls/kill tests (§4.4) | UNVERIFIABLE-FROM-BUNDLE | All run claims (10 pencil lines, `c = 994`, two other-prime/seed lines, 8 controls including the planted-conic test) depend on missing scripts/logs. The control *design* is good (drop/perturb/planted/null all have the expected failure/success signature, and the planted test's "exactly the two conic points, multiplicity 9 each" is a sharp falsifier design). Design ≠ execution evidence. |
| G1E-P6 | Second implementation `p6_sage.py` agrees (§9) | UNVERIFIABLE-FROM-BUNDLE | Script and logs absent. Note's own caveat recorded: the `e(J)` Singular check ran over `GF(32003)`, not over `Q` (local standard basis did not finish over `Q`) — correctly labelled as confirmation of the covolume code, not as the rigorous bound (Lemma E is). |
| RUN77-1 | 1977 lines suffice given G1-B `d ≤ 152` (RUN_1977 §1) | HOLDS-AS-WRITTEN (counting argument) | `13 × 152 = 1976 < 1977` ✓; pencil lines meet only at `O` ✓; `O` on no special line ✓ (checked above); disjointness argument valid. Depends on G1-B exactly as G1-B stands at the pin: **tier D, conditional on Miyaoka's Remark G as extracted through page readers, no person having read the printed page** (`G1B_NOTE.md:3`, `G1C.md:20`, `README.md:45` — read directly at the pin). |
| RUN77-2 | Line list, skips, shas, runtimes (§§1,3,5,6) | UNVERIFIABLE-FROM-BUNDLE | `lines_1977.txt`, scripts, and `certs_1977/` absent; the sha256 table cannot be checked. Runtime estimate (~14 CPU-hours, 20–27 s/line) is consistent with the §4.3 per-line timings as *claimed*, nothing more. **Nothing of this run is in the repo at the pin** (see §0). The 10-line test + `c = 994` claims are therefore bundle-prose only. |
| RUN77-3 | 1977-line run is a cross-check, not needed if route (a) stands (RUN_1977 header, G1E §0) | HOLDS-AS-WRITTEN (logic) | Correct characterisation: route (a) and the 1977 route share P1/P2 and the per-line machinery but the 1977 route additionally needs G1-B and does not use Lemma D. Its independent value is exactly as stated (a Lemma-D-free passage from lines to curves). |

**Task (b) verdict: does G1E close the genus-1 classification at tier D?**
**Yes at tier D, conditionally — and no stronger.** The written chain
(P1 cited + P2 + R/E/S/D + GL + V + P5) is coherent and its checkable
parts (degree premises, arithmetic, §5.4, counting) all verify. What
blocks **tier C** (person read): no person has read any of it (the note
itself says so, §12); a person must read §3 (R/E/S), §5.2 (Lemma D),
§5.4, §6, the exact-support code, the regularity criterion, and Remark G
is not involved in route (a) but P1's criterion/charts still need a
person. What blocks **tier B** (Lean): there is no Lean formalisation of
any of this at the pin — no G1E Lean files, no rank-locus formalisation,
and the 544 specialisations / mod-p gcd are unformalised computations;
plus the missing scripts would have to be supplied, rerun, and their
outputs archived before any formalisation could even start. The 1977-line
run adds **no** tier-D closure beyond route (a) on the evidence supplied
(it is 10+4 lines run as prose claims, not 1977 certificates in hand).

### 1c. G2 §9 hyperelliptic route (task c)

| id | claim | verdict | evidence / gap |
|---|---|---|---|
| G2-92 | Counts: m=2: 0 all 256 characters; m=3: ≤ 1; m=4: ≤ 16 with the stated breakdown; m=5,6 running (§9.2) | UNVERIFIABLE-FROM-BUNDLE | Single implementation `q5/orbi_count.py`, absent; `count_m2.txt`/`count_m4.txt` absent. The control (m=4 trivial character = 6 = "six of `H_4`") could not be checked at the pin either: grep found the M3-12 paper's `dim H_4 = 6` statement (v3 tex:667, read directly) — consistent with the control's *value*, but the count program itself is unchecked. The mod-p ranks are correctly described as upper bounds (rank mod p ≤ rank over `Q`), so a 0 is exact *if* the matrices are the right ones — which is exactly what cannot be checked. |
| G2-96a | Invariant part `H^0(Z,S²Ω_Z)^+ = 0` (§9.6(a)) | SOUND-CONDITIONAL | Follows from the m=2 counts (above) + M3-12 `lem:ram` (both directions). `lem:ram` was read directly in the v3 tex (proof via `v = 2ord_L`, `df = 2w dw`): the iff statement as printed matches G2's use. The "nothing at the nodes (Hartogs)" step: on `Z` the nodes are smooth points, so a differential regular off them extends — standard, stated not proved. |
| G2-96b | Anti-invariant part = 0 via extraspecial representation theory (§9.6(b)) | PLAUSIBLE-SKETCH | Argument re-checked step by step and found coherent: unique faithful irrep `ρ` (dim 16) — standard fact, cited not proved; `ρ⊗ρ` character (256 at 1 and `ι`, 0 elsewhere) ✓ as the *squared* character (the note's phrasing is ambiguous here: `ρ`'s own character at `ι` is −16, not 256 — a person should fix the wording); regular-representation ⇒ each `G`-character at most once in `S²W` ✓; equivariant image dimension ≤ #{χ : `I_{4,χ} ≠ 0`} ≤ 11 ✓ *given the m=4 counts*; 11 quadrics on `P^15` have a common zero ✓; `σ² = 0 ⇒ σ = 0` on an integral surface ✓. The whole step inherits the UNVERIFIABLE status of the m=4 counts. |
| G2-96 | Theorem 9.6: `H^0(Z, S²Ω_Z) = 0`, hence none on `V~` (§9.6) | SOUND-CONDITIONAL (modulo counts) | "Hence neither on `V~`" is not spelled out (pullback along the finite cover `Z' → V~` is injective on nonzero differentials — standard, one line missing). The `sq_test.py` cross-check is EVIDENCE mod p, correctly labelled, script absent. Twists by the 63 nontrivial characters of `π₁(Z)` are explicitly NOT DONE (note says so) — the theorem as stated is about untwisted differentials only. |
| G2-94 | Theorem 9.4: every genus-2 curve meets an exceptional curve (§9.4) | SOUND-CONDITIONAL (modulo §6) | Chain: S1=0 bounds from `q2/s1_table.py` (missing) + Lemma H(b)/C(c) steps re-checked (see §1d for the `d ≥ 8 / d ≥ 12` arithmetic ✓) + `configs2.py --s1zero` enumeration (missing) + Lemma C' (sketch: "zeros of h and odd points map to the triple point" — compressed, not fully proved). **The S1=0 bounds themselves were exactly reproduced** by the NEW script from the §6 forms: `11, 7, 6, 5` for r=0..3 (see G2-6 below). The `configs2` "no configuration for d = 4,5,6,7" step is the unchecked remainder. The unused Lemma Q remark is correctly marked unused. |
| G2-RG | Dependence on "Miyaoka's Remark G exactly as G1-B" (§§6, 9.4, 9.6 header) | **EXACT in the sense stated, with a caveat** | G1-B at the pin *is* "given Remark G" in exactly the form G2 needs: Miyaoka Thm 1.3(i) applied to the **reduced reducible orbit curve** `D` (and its preimages on `Z`, `Z'`), with `g(D)-1 = Σ(g(C_i)-1)` — `G1B_NOTE.md` §4, read directly, quotes Remark G as extracted ("In the subsequent proof, we do not use the irreducibility of C") and flags that no person has read the printed page and that the summation sign is lost in every extraction. G2 §6 uses the identical three surfaces, the identical orbit construction, and the identical genus convention, with `gam = (g-1)/2^r` replacing 0. **Caveat:** "exactly as G1-B" covers the *input*; it does not cover the *generalisation*: G2's `g(D_Z)-1 ≤ 512·gam + 64·S1` (the node-passage correction for genus g) is asserted in one line with no derivation, whereas G1-B's corresponding `r ≤ N1` step is proved in its note. That generalisation step is prose-only and is the weakest link in the §6 dependence. G2's Thm 9.6 itself does **not** depend on Remark G (it depends on the counts + `lem:ram`); only §§6/9.4/9.5 do. |
| G2-Q3 | No pointwise criterion for g ≥ 2; `h^0(S^7Ω_Z) ≥ 1280` (§7) | PROSE-ONLY / NOT-CHECKED | Feasibility argument (jet order `D = (2m-1)(g-1)`, 47 for m=24/g=2) is a plausibility discussion, not a theorem; the χ computations (`q3/chi_table.py`, missing) were not rechecked. No verdict offered beyond: the negative conclusion is presented as the author's judgement ("I see no way"), correctly, not as proved impossibility. |
| G2-Q4 | No genus ≤ 5 curve carries a 9-distinct-nonzero-square point (§8) | PROSE-ONLY (script missing) | `q4/gamma_plus.py` absent. The `Gamma_+` parametrisation argument as written (two square classes 1 and 3 ⇒ 3 a square) is arithmetically coherent on its face. Not verified. |

**Task (c) verdicts.** Counts claim: **unverifiable-from-bundle**
(single missing program; mod-p upper-bound direction correct). §9.6
vanishing theorem: **sound-conditional** — representation argument
coherent, one wording ambiguity (character at `ι`), "hence `V~`" step
missing one line, and the whole theorem stands or falls with the missing
m=2/m=4 counts. Remark G dependence: **exact as to the G1-B input,
assumed as to the genus-g generalisation** of the `Z`/`Z'` genus terms.
The conic route is killed at tier D **only in the same conditional sense**;
at the pin it is not killed at all (prior D verdict stands for the pin).

### 1d. G2 §10 — genus 2 through the nodes (task d)

| id | claim | verdict | evidence / gap |
|---|---|---|---|
| G2-A | Lemma A genus formula, target table (§1) | PLAUSIBLE-SKETCH | Formula `2g-2 = 2^r(2h-2) + 2^{r-1}b` is standard Riemann–Hurwitz for the Kummer `(Z/2)^r`-cover defined by `K`; the target table's arithmetic was spot-checked (e.g. `(h,r,b) = (0,2,5)`: `2 = 2²(-2)+2·5 = 2` ✓; `(1,1,2)`: `2 = 2·0+2 = 2` ✓). `b = 1` impossibility: `|v_P| ≤ 3` with `v_P =` all nine cells mod 2 — the "whole set mod 2" step is compressed. The h ≥ 1 generalisation of the paper's `lem:genera` (h=0 only, read directly) rests on defining `K` by the ratio classes rather than parity vectors; later lemmas must not smuggle the h=0 parity identification into h ≥ 1 — Lemma C/H keep them separate, which is correct. `|u_c| ≤ d`, `|u_c| ≡ d (mod 2)` standard. |
| G2-BC | Lemmas B, P, C, H (§2) | PLAUSIBLE-SKETCH | B (pigeonhole, 9 cells / ≤ 8 classes) ✓ trivial. P (projection factors through a square) ✓ standard Kummer. C(a): `deg s ≥ 1` via non-constancy from Lemma P ✓. C(b): conic-map degree argument ✓ in outline; the "after removing a common factor components are coprime forms of degree 2e, e ≥ 1" step is compressed. C(c): Veronese/Bezout finiteness argument — the "general tangent line has one simple tangency" claim for degree ≥ 3 in char 0 is asserted; refined Bezout bound `2^{d/2}` follows *if* finiteness holds. H(a)/(b): gonality ≥ 2 and `h^0(N) ≤ d/2` steps ✓ in outline; finiteness "as in C(c)" inherits the same gap. Consequences (1)–(4) arithmetic re-checked: (1) ✓; (2) quartic cases follow the stated arguments in outline; (3) `d ≥ 6/8/10` thresholds ✓ from H(b) (`2^{d/2-1} ≥ 3/6/9` ⇒ `d ≥ 6/8/10` — check: 3 cells needs `2^{d/2-1} ≥ 3` ⇒ `d/2-1 ≥ 2` ⇒ `d ≥ 6` ✓; 6 cells ⇒ `d ≥ 8` ✓; 9 cells ⇒ `d ≥ 10` ✓); (4) `d ≥ 6` from C(c) (`2^{d/2} ≥ 6` ⇒ `d ≥ 6`) ✓. |
| G2-K2 | Lemma K2 shapes (§10.1) | PLAUSIBLE-SKETCH | Case split on `(h,r,b)` from Lemma A ✓. Facts F1–F4 are stated, not proved: F4 (odd-for-exactly-half the labels, affine structure) is load-bearing for the (0,2) analysis and is unproved in the note. Sub-case (a) (shape I, excluding sizes (2,1,1) by "four lines through a point") is compressed to one sentence and was not fully re-derived here. Sub-case (e) (shape IV: rows/columns, disjoint odd sets `{1,1,3}`) re-checked and holds given F2/F4 (disjoint triples partitioning 9 cells can only be rows or columns; sizes odd summing to 5 with each ≤ 3 ⇒ `{1,1,3}` ✓; `d` odd from `|u| ≡ d mod 2` ✓). (2,0)/(h,1) cases follow F2/F3 directly ✓. **Overall: coherent combinatorics with two unproved inputs (F4, case-(a) exclusion).** |
| G2-M | Lemma M: `Σ_{x/T} C.E_x = 2^{r-1} m_T` (§10.2) | HOLDS-AS-WRITTEN (given G1-n) | `D.E_x = 4m_T` is G1-n, in-repo at the pin (`G1B_NOTE.md` §3, read directly). Orbit/count arithmetic: `32·4m_T = 2^{8-r}·Σ` ⇒ `Σ = 2^{r-1}m_T` ✓. **Hypothesis gap:** stated without "Γ not a cell line"; for the §10 applications (d ≥ 6) this is immaterial, but as a standalone lemma it needs that hypothesis (or the cell-line case checked). Transitivity of the `G`-action on the 32 nodes over `T` and equal sums for conjugates are standard orbit facts, stated not proved. |
| G2-CB | Lemma CB: ≤ 6 totally even cells at (h=0,d=6); ≤ 5 in a class at (h=1,d=8) (§10.3) | PLAUSIBLE-SKETCH **with a garbled step** | Core Cayley–Bacharach computation re-checked: CI(2,2,2) length 8, `h^0(I_X(2)) = 3`, socle degree 2, `h^0(I_B(2)) ≥ 4` ⇒ residual length ≥ 2 ⇒ `len(B) ≤ 6` ✓ in outline; part (b) analogues (elliptic normal quartic, projective normality, 5 quadrics) are standard facts, cited not proved. **Real gap:** the differential/dominance paragraph as written is garbled — it claims the differential's image is "`q·C[t]₃ + W`, of dimension 7", but the map lands in `C⁴` (four quadrics), so the relevant statement is rank 4 of `r ↦ (L_i(qr))_i`, i.e. no nonzero `L ∈ W` is divisible by the general cubic `q` (three general points of Γ not collinear). The underlying rank argument is recoverable and plausible, but **as written the paragraph does not prove dominance**. The CB7 citation (Eisenbud–Green–Harris, Bull. AMS 33 (1996)) was not verified against primary text. The `F_7` consistency check (464 parametrisations, all exactly six) depends on the missing §5.3 search — consistent, not verified. Consequences for genus 2 (cell/II killed at d=6; (1,1) needs d ≥ 10) follow *given* CB ✓. |
| G2-PL | Lemma PL: two parallel grid-line classes (§10.4) | SOUND-CONDITIONAL | Divisor argument re-checked: `div w + τ*D4 = div w' + τ'*D4`, disjoint supports ⇒ `div w ≤ τ'*D4`; `deg τ' = 1` ⇒ `w` squarefree ⇒ `h` constant ✓ **given** the Klein parametrisation identity `X²-Y² = -8τ₀τ₁(τ₀²-τ₁²)` with the four simple roots `D4 = {0,∞,1,-1}` and the row structure `w·(X,Z,Y)(τ)²` from Lemma C(b) — the parametrisation normalisation is unstated, so the identity is an unchecked premise. Consequences (i) d=6 and (ii) d=7/shape-IV follow given PL ✓ (checked: at d=7 both `|U|=1` rows have `deg h = 1`, contradicting `h` constant). |
| G2-105 | Degree 6: 13 grid-line classes unit ideal over `Q` (Magma); `F_7` sextics do not lift (§10.5) | UNVERIFIABLE-FROM-BUNDLE | Scripts (`q6/k0cubics.py`, `gen_k0_magma.py`, Magma inputs/answers) and the Singular mod-32003 agreement file absent; no Magma/Singular here to rerun. Internal controls are well-designed (GF(7) non-unit for the `F_7` class; Singular agreement) but design ≠ evidence. Enumeration completeness (case splits on `τ₂`'s first nonzero coefficient, `h₁` forms, non-degeneracy conditions) is asserted in prose and cannot be audited without the code. |
| G2-106 | Four diagonal configurations unit ideal over `Q` (Singular, §10.6) | UNVERIFIABLE-FROM-BUNDLE | `diag6b.py`, `diag6_identities.py`, outputs absent; no Singular here. System counts (686/2058/…) and controls (dimension-8 non-unit ideals when relations dropped; 14/42 degenerate survivors when only the diagonal identity dropped) are coherent kill-test design, unchecked execution. The factorisation/enumeration completeness ("every `P_k` is a constant times a sub-multiset of three roots of `F`") is prose-only. |
| G2-107 | Theorem 10.7: genus-2 ⇒ `d ≥ 8` (§10.7) | SOUND-CONDITIONAL | `d ≤ 5` arithmetic re-checked ✓ (see G2-BC thresholds; (2,0) `d ≥ 12` via H(b) with `h^0(N) = d/2-1` on genus 2 ✓; IV `d ≥ 7` via C(b) ✓). `d = 6` closes **iff** K2 + CB + PL + §10.5 + §10.6 + the `configs2` enumeration all hold. `d = 7` parity argument ✓ given K2 (all non-IV shapes have `d` even: `|u_c| ≡ d`, empty/even sizes ✓) + PL for IV ✓. "For odd d only shape IV" follows from the same parity check ✓. |
| G2-6 | Q2 bounds: 292/437/578/723 table (§6) | **PARTLY COMPUTED** (NEW script) | The three normalised forms were verified **symbolically identical** to G1-B's forms at `gam = 0` (differences all 0, `strand2-genus2-bound-check.py` part (1)), and `d/dgam = 3a(2-a) ≥ 0` on `[0,1]` ✓, so `r = 0` is the worst case *given the forms*. The S1=0 sub-table was reproduced **exactly** with Fractions (vertex minima): g=2: `11,7,6,5`; g=3: `18,11,7,6`; g=4: `24,14,9,7` — matching §§9.4–9.5 exactly. A c-normalised numeric grid scan (evidence only) gave largest surviving `d` within a few units of the claimed table everywhere (292 exact; 220 vs 222; 186 vs 187; 166 vs 169; 434 vs 437; 572 vs 578; 718 vs 723; the small deficits are expected grid error) — **corroborating that the table follows from the stated forms**. What remains UNVERIFIABLE: the exact certificate (pieces + `dG/dd ≤ 0` + integer-lattice scan in missing `genus_cert.py`), and the prose-only generalisation of the `Z`/`Z'` genus terms to `gam > 0` (see G2-RG). The `dG/dd ≤ 0` claim itself was not rechecked symbolically (the note says "checked symbolically, the new term included: `-6·gam·c·(d-c)/d³`" — the new term's sign is ≤ 0 for `d ≥ c`, consistent, but the full derivative was not recomputed here). |
| G2-292 | Provenance/status of "degrees 8–292" | **DETERMINED** | **292 comes from G2 §6 itself** (its `q2/` scripts, missing). It is **not** in the repo at the pin (zero hits, §0), **not** in G1-B (whose bound is 152 for genus 1), and **not** derived in any other part of the bundle: G2 §6 is its sole source. Status: **assumed/corroborated, not verified** — the forms check out against G1-B and the table is numerically consistent with them, but the exact certificate is missing and the argument is conditional on Remark G exactly as G1-B (see G2-RG) plus the unproved genus-term generalisation. The lower end 8 comes from Theorem 10.7 (conditional as above), not from §6. |
| G2-108 | Degree 8: 81 configurations; 2 exact + 16 mod-p + 16 parallel-row excluded; 47 open (§10.8) | UNVERIFIABLE-FROM-BUNDLE (arithmetic ✓) | `configs2.py` enumeration absent, so the count 81 and the shape breakdown (cell 3, pair 2, I 38, II 20, III 18 — sums to 81 ✓) cannot be audited. `81 - 34 = 47` ✓. The parallel-row (2,1) case claims exactness over `Q(ζ₈)` via `par21_explicit.py` (absent; the harmonic-quadruple argument `y = ±ix` and the "only cross-ratio of D4" step are compressed prose). The (2,2) case is mod-32003 evidence only (correctly labelled). The `star_k`/`knet8` mod-p "no candidate" results and Lemma U (rigidity: positive-dimensional families ⇒ `V_{K0}` uniruled, false for K3/general type — plausible sketch, one paragraph) are all bundle-only. The two six-cell-centre classes with genus 41/25/33/13 outcomes are evidence, not exclusion proofs, as stated. |

**Task (d) answers.** Lemmas K2/M/CB/PL as written: **M holds given
G1-n; K2 and PL are coherent sketches with unproved inputs (F4;
Klein-parametrisation identity); CB has a genuinely garbled dominance
paragraph whose underlying argument is recoverable but must be rewritten
by a person, plus an unverified CB7 citation.** §10.7 (`d ≥ 8`) is
sound-conditional on K2/CB/PL/§§10.5–10.6/enumeration. The degree-6
sextic claims are **exact-as-claimed only in the bundle's prose**:
Magma/Singular, scripts, and outputs are all absent and unrunnable here.
**292's provenance is G2 §6 alone** (missing `q2/` scripts); it is not in
the repo, and its exact certificate is unverified — though this strand
independently corroborated the forms, the S1=0 table exactly, and the
full table numerically. **What remains for degrees 9–292:** everything
except the degree-8 programme below — no enumeration, no elimination, no
argument of any kind for `d ≥ 9` exists in the bundle beyond the §6 bound
itself. **What a degree-8 finish would actually require:** (1) exact
over-`Q` (or number-field) reruns of the 16 mod-p classes (`star_k`,
`par22`); (2) completion of `knet8` for the six/seven-cell classes and
resolution of configuration #34; (3) a person-read, rewritten Lemma CB
and completed Lemma K2/F4 proofs; (4) supply and audit of
`configs2.py` (the 81-configuration enumeration itself); (5) person read
of Lemma U/rigidity and the composite-map discards. Until (1)–(4) land,
degree 8 is 34/81 excluded in the bundle's accounting (2 exact, the rest
mod-p or sketch) with 47 open — and degrees 9–292 are untouched.

### 1e. Other G2 claims touched (for completeness)

| id | claim | verdict |
|---|---|---|
| G2-3 | Table of known small-genus curves; smallest genus above 1 is 5 (§3) | PROSE-ONLY. Line genera via `lem:genera` formula ✓ (0,1,5,17,49,129,321 never 2–4 ✓ arithmetic). Octic genera 13/25/33/41 depend on missing `q6/` scripts (evidence/exact as labelled there). |
| G2-4 | Low-degree exclusion to d ≤ 3 exact; d = 4–6 status (§4) | UNVERIFIABLE-FROM-BUNDLE for the algebra (`verify.py`/`verify3.py`/Magma, absent); the configuration counts (10/139, 3/14, 176/261, 20/26, 1348/1376) are enumeration outputs of missing code. The conic graph-lemma argument (§4.2(a)) and Consequence (1)/(2) exclusions are prose sketches, not rechecked in full. |
| G2-51/52 | `kappa` leaves genus ≥ 2305; Kummer family never 2–4 (§5) | PROSE-ONLY (scripts missing). The leaf count `b = 36 ⇒ g ≥ 2305` follows the stated coset argument in outline. |
| G2-53 | `F_7` sextics genera 19/25, do not lift (§§5.3, 10.5) | The non-lifting is §10.5 (UNVERIFIABLE, above). The mod-p existence search (`sextic_k3.c`, absent) is evidence as labelled. |

## 2. Barrier D verdict (task e)

**Prior verdict (blockers-A-to-F-research.md §6, at pin 0f3cc52):**
D demoted — no genus-2 classification in any degree at the pin; the
8–292 range, Theorem 9.6, and the conic-route kill all doc-only; D's
payoff lower than stated (genus ≥ 2 curves hold finitely many points
anyway); no transfer from the genus-1 bound by changing a constant; C
does not need D's list.

**What the notes overturn, conceded plainly:**

1. **A genus-2 programme now exists in written form at tier D.**
   Contrary to the prior "no genus-2 classification in any degree", the
   bundle contains: a degree bound (§6, numerically corroborated here),
   a complete shape classification attempt (K2), node-passage lemmas
   (M, CB, PL), a degree ≥ 8 theorem (conditional), and a degree-8
   programme 34/81 through its own accounting. None of this is in the
   repo at d477b59, and none of it is verified beyond what §1 records —
   but the prior statement "no such argument exists anywhere supplied"
   is no longer true of the supplied material. **Conceded.**
2. **The conic route is killed in written form** (Thm 9.6), modulo the
   missing counts — the prior "doc-only" characterisation remains true
   for the pin but the argument now exists to be checked.
3. **The Remark G dependence is exactly as G1-B**, not a new or looser
   dependence — except for the one-line genus-term generalisation
   flagged in G2-RG, which the prior report's "no transfer by changing
   a constant" warning correctly anticipates: G2 does *not* merely
   change a constant; it re-derives the forms with `gam`, and the one
   step that needed re-derivation (the `Z`/`Z'` genus correction) is
   asserted rather than derived. The prior warning stands for that step.

**What the notes do not overturn:**

- At the pin, D is still exactly where the prior report left it
  (nothing in §0's grep). All progress is bundle-only, tier D,
  person-unread, with missing scripts.
- C still does not need D's list (the prior §5 correction stands
  untouched by this strand: determinant removal needs rational curves
  in the projection embedding, not genus-2 degrees 8–292).
- The arithmetic payoff limit stands and is now explicit in the task
  itself: finishing genus 2 **cannot** change non-density (Faltings:
  genus ≥ 2 curves have finitely many rational points regardless of
  whether they are classified). Its payoff is only completing the curve
  picture — the full exceptional-set description — and possibly a
  "genus grows with degree" direction, for which **no statement exists
  even in the bundle** (G2 proves bounds per fixed genus; nothing in
  G2 shows genus → ∞ with degree off the special set).

**Verdict: PARTIALLY PUSHED.** D has moved from "no argument supplied"
to "a tier-D written programme with a conditional degree ≥ 8 theorem, a
numerically corroborated degree bound, and a degree-8 campaign at
34/81 by its own accounting". It is **not** pushed through: no degree is
fully closed, the exact certificate for 292 is missing, the degree-6
eliminations are unrunnable prose, Lemma CB needs rewriting, and
degrees 9–292 have no elimination argument at all. It is **not** still
blocked in the prior sense (the blockers "no bound / no programme" have
been replaced by concrete, checkable artefacts). The exact remaining
blockers are:

1. **Missing scripts/outputs** (master list, §0) — above all
   `q2/genus_cert.py` (292 certificate), `q5/orbi_count.py` (Thm 9.6
   counts), `q6/` Magma/Singular suites (§§10.5–10.6, 10.8), and
   `q1/configs2.py` (81-configuration enumeration).
2. **Toolchains** — Magma and Singular (and Sage/PARI for the second
   implementations) are unavailable in this VM; the exact steps need a
   machine that has them.
3. **Person read** — every proof in §§9–10 and the G1E chain (see
   §1b tier-C list); in particular Lemma CB's dominance paragraph must
   be rewritten, F4 proved, the Klein identity's normalisation stated,
   and the §6 genus-term generalisation derived.
4. **Remark G itself** — the whole §6/§9.4 edifice inherits G1-B's
   dependence on Remark G as extracted through page readers; no person
   has read the printed page (G1-B note, read directly at the pin).
5. **Degrees 9–292** — no elimination method beyond the bound; a
   degree-8 finish does not imply any of them.

**Plain statement on arithmetic payoff.** Finishing genus 2 can **never**
pay off arithmetically in the sense of changing the rational-point
picture: it cannot produce non-density, a point, or a bound on points.
It can only complete the geometric curve picture (genus 0/1/2
classification) and, speculatively, support a "genus grows with degree"
claim that is currently unstated and unproved. Any resourcing decision
for D should be taken on that geometric-completeness value alone, not
on arithmetic payoff.

## 3. Files

- This report:
  `~/workspace/mssq3-v6-claims/reviews/strand2-G1E-G2-D-d477b59.md`
- NEW check scripts (alongside, labelled NEW in their headers):
  `~/workspace/mssq3-v6-claims/reviews/strand2-lemmaD-check.py`
  (md5 `6ad4c463c746a8f470be88068612053f`),
  `~/workspace/mssq3-v6-claims/reviews/strand2-genus2-bound-check.py`
  (md5 `29be5d8c47dae53ada0a60bbf15e74c2`).
  Scratch copies under `/tmp` (`/tmp/strand2-lemmaD-check.py`,
  `/tmp/strand2-genus2-bound-check.py`, same md5s); the read-only pin
  extraction is at `/tmp/strand2-pin/` (ephemeral; do not rely on it
  persisting).
