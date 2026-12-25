Written with Claude (an AI model) for this project (integrator's note by PACKQ, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_lawq: integrator's note

**Source.** `rev_lawq/rev_lawq.md (research record of 23 December 2026)` (sha256 `a2f42aa7948fb759fd70d8fbaeb6c432290b1e3c1c72385a4e9c992077109e99`, 13709 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** The report `lawq` (agent LAWQ, 23 December 2026, 16:58 to 17:55 UTC): Theorem R, Law R_k, and the
chain of its §2.5 (W_k(ℚ) = ∅ for every admissible k with ∏_{p|k}(2/p)₄ = −1), with consistency against the repository.
Verdict: holds (tier D) on all three; no FATAL; 2 MUST, 7 SHOULD.

**Applied, and where** (all in `experiments/exceptional_locus/surface_w/twists_sign/SIGN_LAW.md`, restated in its
notation; the table of its §9 lists each finding). MUST 1: its accepted statement is Theorem 2.3, its examples are §2
"Which `k` this adds"; MUST 2 (the representative): §1 "Classes", merged with rev2_wk MUST 1. SHOULD 1: §3.2 (e), last
sentence. SHOULD 2: §3.7 (unconditional) and §5. SHOULD 3: §7 and the folder README. SHOULD 4, 5, 6, 7: §7 and the
status paragraph.

**Not applied, and why.** The last sentence of MUST 1 ("The proof uses only N(Z1), N(Z2) squares on the fibre of the
trace (N(Z3), N(Z4) on the fibre of Theorem R) ...") is replaced by rev2_wk's SHOULD 3, which finds that it mixes the
labels of the two fibres; the statement it supports (SIGN_LAW.md Theorem 2.3 (c)) is unchanged. The replacement texts
were written for `lawq.md`, which is not copied into the repository; they are applied to the restatement instead.

**Programs.** `reviews/checks/rev_lawq/`: `rlib.py` (helpers), `ident_own.py` (identity 2.1 and the core identity),
`thmR_local.py` (local lemmas and falsifier search), `locconst.py` (local constancy of Cassels' factors at p | k),
`c4d_pari.py` (PARI `ellrank` on curves of the chain's shape). Need sympy and cypari2; machine paths replaced by
`<workspace>/` (they import `rlib` from their own folder). Outputs not copied.

---

<!-- report: rev_lawq.md -->

# rev_lawq: hostile review of LAWQ (Theorem R, Law R_k, the chain to W_k(Q) = ∅ at sign −1)

Written with Claude (an AI model). Hostile reviewer, 23 December 2026 (UTC). Tier D: an AI-written review with own
PARI/sympy code in `<workspace>/conductor/next/rev_lawq/`; not read by a person; nothing sent or pushed.

## VERDICT (final, 18:30 UTC)

| Claim | Verdict | Rests on |
|---|---|---|
| **Theorem R** (f-side: (f/p) = 1, ∏_{p\|k}(f/p)₄ = +1 for every locally admissible squarefree f) | **holds (tier D)** | quartic reciprocity (tier E), Jacobi reciprocity, four elementary local lemmas |
| **Law R_k** (every rational point: ∏(2e/p)₄ = ∏(2f/p)₄ = ∏(2/p)₄) | **holds (tier D)** | Theorem R on both fibres + the swap Z_j(σ, τ) = Z_{j+2}(τ, σ) (exact) |
| **Chain §2.5: W_k(ℚ) = ∅ for every admissible k with ∏_{p\|k}(2/p)₄ = −1** | **holds (tier D)**, two MUSTs on the wording | Law R_k, the trace identity (rev_trace), C4_d (rev_trace's proof, re-derived here), Cassels' local constancy (tier E: Cassels 1998), Hilbert reciprocity |
| Consistency with the repository | no contradiction found | see §5 |

No FATAL. Every step was re-derived by hand and attacked numerically with own code; nothing broke. Two MUSTs (the
statement of the conclusion; the representative of a class), seven SHOULDs. **The chain proves more than LAWQ states**:
it never uses N(Z3), N(Z4) on the fibre of the trace (it uses one diagonal only), so it empties the larger variety
V12 = {N(Z1), N(Z2) squares} (seven-square magic squares: centre, middle row, middle column, one diagonal), and a
falsifier is any such square with admissible k of sign −1. **No known rational point can test the chain**: every
control is either degenerate (k = 1, where the chain correctly predicts nothing) or vacuous (searches find no point
of V12, nor even of the product variety N(Z3)N(Z4) = □, for any k > 1). The answer to the coordinator's question (3):
yes, with Theorem R the trace law closes W_k as a whole, at tier D, for every admissible k with sign −1; the k that
matter for the corner law (the others are already locally empty) are those with (k/7) = (k/31) = (k/47) = 1, e.g.
977, 2713, 2753, 4561, 1513 = 17·89, 602809 = 617·977. Sign +1 (e.g. 5233, 617, 3761, 12377, 697) and W itself remain.

**The statement I accept (tier D).** *Let k > 1 be squarefree, every prime factor ≡ 1 (mod 8), with ∏_{p|k}(2/p)₄ = −1,
and π ∈ ℤ[i] of norm k. There are no τ, σ ∈ ℚ(i)* such that, writing πτ² = λ(s1 + is2) and πσ² = μ(t1 + it2)
(λ, μ ∈ ℚ*, s_j, t_j coprime integers), both N(s1S + s2S̄) and N(s1S − s2S̄) (S = t1 + it2) are squares of ℚ*. In
particular W_k(ℚ) = ∅; equivalently, every 3×3 magic square of squares (if any) has corner class c = 1 or
∏_{p|c}(2/p)₄ = +1, where c is the odd squarefree part of m² + n² of an edge ratio m : n (the same c for all edge
ratios; all p | c are ≡ 1 (mod 8) by Lemma L1); and no 3×3 magic square whose centre, middle row, middle column and one
diagonal are squares has corner class c with these properties.* Hypotheses used: k squarefree (C4 step (4) needs
p ∥ k), p ≡ 1 (mod 8) (primary normalisation, (2/p) = 1, 4 | Im π_p), the shape T = πτ², S = πσ² with the same π
(norm injectivity), nothing else (no Selmer, rank, Sha-finiteness, root number, or the conditions at 7, 31, 47).
Inputs of tier E: quartic reciprocity; Cassels 1998 (local factors of his formula are constant on C_A(ℚ_v));
Hilbert reciprocity. Tier-D inputs: the reduction corner law ⟺ W_k(ℚ) = ∅ (LEDGER row "The corner law, the twisted
surfaces W_k and Lemma P"), the trace identity and C4_d (rev_trace), C4 (rev_c4k).

## 1. Controls (attack 1)

| Control | Rational points? | What the chain says | Result |
|---|---|---|---|
| W (k = 1): degenerate points σ ∈ {1, i, 1 ± i}; V12's degenerate curve v = 0 (z3 = z7 = e²) | yes, every τ | k = 1: empty product, sign +1, A = (1, 1, 1) trivial; no exclusion | consistent (own `t1_global.py 1`: 833 points with N(Z3)N(Z4) = □, all degenerate; rev_trace t6: R = O or δ(R) = 1, 24/24) |
| Degenerate V12 points with k > 1 | none: v = 0 or u = 0 forces T or S ∈ ℚ*{1, i, 1 ± i}, i.e. k ∈ {1, 2} (argued, same proof as "W_k has no degenerate points") | — | consistent |
| k a square (π = π_p², W_{p²} = W) | yes | A = (1, k, k) is trivial, C4 needs p ∥ k: the chain does not apply | consistent (the squarefree hypothesis is load-bearing) |
| Lemma-P phantom points (over ℚ(i, √k), ℚ(i, √2k)) | not rational | as ℚ_l-points (where √k ∈ ℚ_l) their f = 1 obeys lemmas (b)-(d); the second pair (f = 2s1s2, even) is never 2-adic (√2k ∉ ℚ_2), as lemma (a) requires | consistent |
| Phantom e-class ab on τ-fibres, sign −1 (coordinator's probe) | — | Theorem R is an f-side statement; Law R_k's e-part comes from the **σ-fibre's** local conditions, so τ-local admissibility of e = ab is allowed | `phantom_e.py`: (core(ab), 1) passes the τ-local tests at 2, kN, s1s2ab on 2 of 40 sign −1 fibres (k = 1241, 41); no contradiction; such points are excluded anyway by f = 1 (C4+) |
| Seven-square magic squares, centre + cross + one diagonal (= V12 ∪ V34, all k) | none found | none with admissible k of sign −1 | `v7search.py` (a, b of height ≤ 60, c any height): 0; `v7hash.py` (all three tangents of height ≤ 90): 0; root solver planted 192/192 |
| Product variety N(Z3)N(Z4) = □ (Theorem R applies with a side condition) | none found for k = 17, 41, 73, 89, 97, 113, \|τ\| ≤ 25, \|σ\| ≤ 200 (17.1 M pairs each) | — | vacuous (k = 1 control finds points, so the search works) |
| Bremner's seven-square square (373², 289², 565² / 360721, 425², 23² / 205², 527², 222121) | rational | z4 = 360721 is not a square: not in the (T, S) parametrisation | not applicable |
| Repository searches of W_k (no point with height ≤ 100, census) | none | — | vacuous |

Definition check: the chain uses the repository's W_k (twist_formulas §2, `twist_sel.py`): T = πτ², S = πσ² with one
π for both, up to ℚ* and units; c = k exactly (with α + β = (1+i)T(S + uS̄) and N(S + uS̄) ∈ {1, 2}ℚ*² for each
unit u, the odd core of m² + n² is the odd core of N(T)); units and the choice of π (any Gaussian of norm k, either
conjugate per prime) change no class and no symbol (own `ident_own.py` uses random conjugates and signs).

## 2. Theorem R (attack 2): holds
Re-derived: χ_q(x) = 1 for rational x prime to q, χ_q(i) = (2/q), χ_q(τ)² = (N(τ)/q) for both splitting types;
[−1/π_p]₄ = 1 and the reciprocity sign is 1 because (p − 1)/4 is even; −q primary for q ≡ 3 (mod 4). Lemma (a): ρ² ≡ 1
(mod 16) and 1 + 16w ∈ ℤ_2[i]*² (Hensel with v(2) = 2); ℚ_2* ∩ K_2*² = ±ℚ_2*². Lemmas (b, c): only the class is used.
Lemma (d): uses C5 = k(t1² + t2²), not C1. Jacobi step: g, N ≡ 1 (mod 4). Own code: identity 2.1 on 10,943 primes and
the core identity ∏(f/p)₄ = (f/g)(f/N) on 13,881 classes, 0 mismatches (`ident_own.py`); local sampler with exact
ℚ_l-points (`thmR_local.py`, 155 fibres of 12 k, r ≤ 60): 0 violations of (a)-(d) (odd v_q(f) seen at 187 places), and
the sound falsifier search found 238 locally admissible f, every one with ∏(f/p)₄ = +1 (falsifier: none).

## 3. The swap (attack 3): exact
With T = s1 + is2, S = t1 + it2: Z1(σ-fibre) = t1T + t2T̄ = Z3, Z2(σ) = Z4, Z3(σ) = Z1, Z4(σ) = Z2, identically; the
σ-fibre has the same k and π (S = πσ²/g′, t1² + t2² = k(N(σ)/g′)²), and its W^k form k(s1² + s2²) = (kN)² is a square.

## 4. C4_d and the trace (attack 4): hold
Trace: Z1Z2 = S̄²(S1²W⁴ − s2²), X ∓ c = dS1Z_{2,1}/S̄, norms k·N(Z_j) re-derived; R = O, torsion or 2-divisible is
impossible because the identity cor∘δ_K = δ∘Tr forces δ(R) = A ∉ δ(E[2]) (no loophole). C4_d: B ∈ Sel² needs exactly
(d/p) = 1 and k ∈ ℚ_q*² at odd q | d; factor_p = (d/p)₄(2/p)₄(s2/p)(R0/p); the argument needs only local constancy plus
Hilbert reciprocity at the rational point of C_A. Own checks: PARI `ellrank` on 510 curves of the chain's shape (d odd
with (d/p) = 1, (k/q) = 1; d ≠ 1 on 431, sharing a prime with s1s2 on 258; `c4d_pari.py` seeds 1-4): with
ε = ∏(2d/p)₄ = −1, PARI's Cassels–Tate count s ≥ 2 on 274/274 and A, B, AB in the image of the found points on 0 of 28
curves with points; with ε = +1, A, B or AB in the image on 45 of 46 curves with points (A itself on 23) (power). Local constancy: at p | k the factor is constant
on 12 random points of C_A(ℚ_p) and equals C4_d's value on 221/221 places (`locconst.py`); at q ∤ k (good q with
(k/q) = −1, q | d, q | s1s2) constant and = 1 on 321/321 (`locconst2.py`).

## 5. Consistency (attack 5)
No tier A/B/C statement is contradicted: the census (fake Selmer sets empty) and C4, 108-f^k are per fibre and agree;
push_corner's V-level survivors at k = 2753 (Finding 5) are Selmer-level on a variety with fewer conditions; Theorem
B's sign agrees with C4 (gapmap X1). Consequence worth stating: the LEDGER records W_1513 and W_2753 as locally soluble
at every place (rev010_B, sketch beyond 10⁴); with this theorem they fail the Hasse principle. The obstruction is of
Brauer–Manin type (descent by the corner-class 2-torsor, then quaternion algebras (H_i, k) split by ℚ(√k)); whether it
is the algebraic Brauer–Manin obstruction of W_k itself was not determined. Mynka's aiXiv:2612.04758 (Br(X)/Br(ℚ) of
order 8) is not in the repository's reports or LEDGER under that number; not read, so "is it known" is open. No
prior-art search was made.

## 6. MUST / SHOULD (replacement text for `lawq.md`)
**MUST 1 (VERDICT 2, the conclusion).** Replace "So **if the trace argument (X6) and C4_d (C4 with s1s2 → d·s1s2,
written here, §2.4) hold, W_k has no rational point, on any fibre, for every admissible k with ∏(2/p)₄ = −1** (e.g. …),
and the corner law holds for every square whose c has ∏_{p|c}(2/p)₄ = −1." by the accepted statement above (VERDICT),
adding: "The k = 17, 41, 97, 1241 of the examples already have no local points (Lean `isSquare_ratio_norm` at 7, 31,
47); the new cases are the k with (k/7) = (k/31) = (k/47) = 1. The proof uses only N(Z1), N(Z2) squares on the fibre of
the trace (N(Z3), N(Z4) on the fibre of Theorem R), so it also excludes the seven-square configuration."
**MUST 2 (§1 and Law R_k, the representative).** Add after "Q(x) := ∏_{p|k}(2x/p)₄": "evaluated at the positive
squarefree representative x; Q is not a function on ℚ*/±ℚ*² ((c²x/p)₄ = (x/p)₄(c/p), so a representative xc² changes Q
by (c/k)). Theorem R, Law R_k and C4_d are stated for that representative (C4_d more generally for any d all of whose
odd primes q have (k/q) = 1)." (The same slip is in rev_trace's SHOULD-1 remark relayed by the coordinator: ∏(2ab/p)₄ =
+1 holds for the integer ab; for core(ab) it is −1 on 12 of 40 sampled sign −1 fibres.)
**SHOULD 1 (§2.3, local form of "q | f ⇒ q | s1s2").** Replace "odd q | f divide s1s2 (d3, d4 | 4s1s2)" by "odd q | f
divide s1s2: at odd q ∤ s1s2, q ∤ gcd(X_j, Y_j) (j = 3, 4) since (t1, t2) is primitive, so Z3, Z4 have class of even
q-valuation (inert q: units; split q: both components have the same valuation parity and are not both divisible by q)."
(Needed for the theorem as stated with local points only.)
**SHOULD 2 (§2.5).** Drop the conditional "if the trace argument and C4_d hold": both are now reviewed (rev_trace;
rev_lawq). Add the inputs: Cassels 1998 local constancy, quartic and Hilbert reciprocity.
**SHOULD 3 (§4, falsifiers).** Add "(v) any 3×3 magic square with centre, middle row, middle column and one diagonal
square whose corner class k is admissible with sign −1."
**SHOULD 4 (VERDICT 4, §3.1).** Add: "the e-side is free on its own fibre because Law R_k's e-part is Theorem R on the
σ-fibre; e.g. the phantom class (core(ab), 1) passes the τ-local tests on some sign −1 fibres."
**SHOULD 5 (§5 or a new remark).** Add the Hasse-principle consequence for W_1513, W_2753 (given the LEDGER's local
solubility) and "Brauer–Manin type; not identified with Br(W_k); no prior-art search".
**SHOULD 6.** Tables §3.1-3.2 at k = 17, 41, 1241: say these surfaces are locally empty at 7, 31 or 47, so the rows
test the fibre-local lemmas only.
**SHOULD 7.** State the tier and what is not claimed: tier D, read by AI models only; it closes the corner law for sign
−1 only; sign +1 and c = 1 (W) are untouched; nothing is excluded for the magic square beyond these c.

## 7. Files (`<workspace>/conductor/next/rev_lawq/`, `python3 -I`, PARI 2.17 via cypari2, sympy; nice 10)
`rlib.py` (helpers), `ident_own.py` (identity 2.1, Theorem R core), `thmR_local.py` (+ `thmR_s*.jsonl`; local lemmas,
falsifier search), `phantom_e.py` (+ `phantom_s1.jsonl`), `c4d_pari.py` (+ `c4d_s*.jsonl`, `c4d_runs.out`),
`locconst.py`, `locconst2.py` (Cassels factors), `v7search.py`, `v7hash.py` (+ `v7hash_90.out`; seven-square search),
`t1_global.py` (+ `t1_k*.jsonl`, `t1_runs.out`; product variety). Total compute about 12 minutes.

## Log
- 17:50 started. 17:50-18:00 read lawq, wildD, gapmap X6/X7, rev_trace, C4's proof, twist_formulas, push_corner
  Finding 5; hand re-derivations of Theorem R, the swap, the trace and C4_d.
- 18:00-18:12 `v7search.py`; `c4d_pari.py` (4 seeds); `thmR_local.py` (3 seeds); `phantom_e.py`; `ident_own.py`;
  `locconst.py`; `t1_global.py` (6 k + k = 1 control). 18:12 interim report.
- 18:12-18:30 final rev_trace read (its C4_d and Law Q_k agree with this review); `locconst2.py`; `v7hash.py`;
  normalisation finding (MUST 2); report final.
