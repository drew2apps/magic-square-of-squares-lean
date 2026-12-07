> Integrator's note (INT31, release 0.9.1; written with Claude, an AI model): the report of REV-L, the separate hostile AI review of the sign laws and structural claims of the forced-class research (rounds r30–r33: Corollary 4, the partner swap, Theorem B′ without hypothesis, Theorem OP, Lemma F1, Theorems R and S, round 33's negative claims), copied from the conductor's reports folder (`reports/revl.md`; sha256 e3cb4fae9f5f4eed…) with only the machine paths of the conductor's workspace replaced by `<workspace>/`. Its replacement texts are applied in `experiments/fibre_arithmetic_and_selmer/forced_class/` (`theorem_b/PROOF.md`, `limits/RECOUNT.md`, `sign_laws/LAWS.md`, `sign_laws/R2.md`, `sign_laws/O4.md`, `limits/R33.md`, `limits/LEVEL4.md`), each marked "[REV-L item k, applied by INT31]". Its programs and outputs are in [checks/revl/](checks/revl/README.md). Its verdicts are an AI review's, not a person's; the rows it covers stayed tier D until the owner's decision of 7 December 2026 (tiers C and D as in `LEDGER.md`, section "The forced Cassels–Tate class").

# REV-L: hostile review of the sign laws and structural claims (wall session r30–r33)

Written with Claude (an AI model), acting as referee. Started 04:52 UTC 6 December 2026. Hard stop 09:30 UTC.
Scratch: <workspace>/revl/. Untrusted inputs: <workspace>/untrusted/r2x_wall/ (read, not run blind).

## Progress log
- 04:52 UTC: read CONTEXT.md and brief_revl.md; set up report.

## Item 1. Corollary 4 (r30 proof/PROOF.md §1, §10.3) — HOLDS; the "halving case" paragraph has its conditions on the wrong side

Lean read in the clone <workspace>/int31 (main 5322aec): `CensusPartners.lean`, `G1Full.lean`
(`FullSquares`), `G1.lean` (`DiagonalSquares`), `G1Bridge.lean` (`IsMSS.fullSquares`).

What Lean states (verbatim content):
- `fullSquares_partner {m n M N : ℕ} (hM : (M:ℚ) = m + n) (hN : (N:ℚ) = m − n) (ht : t ≠ 1) :
  FullSquares m n t → FullSquares M N ((t+1)/(t−1))`.
- `fullSquares_partner_half {m n M N : ℕ} (hM : 2M = m + n) (hN : 2N = m − n) (ht : t ≠ 1) : same conclusion`.
- `not_fullSquares_one (h : ¬ IsSquare ((m:ℚ)² + (n:ℚ)²)) : ¬ FullSquares m n 1`.
- `FullSquares m n t` is symmetric in m, n by its definition (F0 ↔ F8; F4, L, U symmetric), so the order of a ratio
  does not matter.

Check of the proof of Corollary 4 (§10.3). (r, s) in F, s ≡ 4 (mod 8); R = max(r, s), S = min(r, s).
- R > S (r odd, s even, so r ≠ s); R + S = r + s = m; R − S = |r − s| = n. Both natural numbers, as the Lean
  hypotheses hM, hN need (N := n = R − S ≥ 1). Correct.
- t ≠ 1: `not_fullSquares_one` needs R² + S² = N not a square in ℚ; N is a natural number that is not a square by
  (F2), hence not a rational square. Correct, and this is exactly the lemma's hypothesis.
- `fullSquares_partner` with (m, n, M, N) := (R, S, m, n) gives `FullSquares m n ((t+1)/(t−1))`, contradicting
  Corollary 2. Correct. No halving is used (R + S odd). Corollary 4 uses exactly what Lean states.
- "carries no magic square": through `IsMSS.fullSquares`, whose hypotheses (h + f ≠ 0, b ≠ d, n > 0) are the same
  caveat as Corollary 2 (REV-B §5.6). Same wording fix applies. For nine distinct squares both hold
  automatically (b² ≠ d² gives b ≠ d; h² ≠ f² gives h + f ≠ 0).

**Error in the "halving case" paragraph (§10.3, second paragraph).** It says: (a) an exclusion of R : S excludes
(R + S) : (R − S) "when R² + S² is not a square (then t = 1 is not a solution at R : S)", and (b) an exclusion of an
odd–odd m : n excludes ((m+n)/2) : ((m−n)/2) "when (m² + n²) is not a square". The conditions are on the wrong side.
- (a) uses `fullSquares_partner_half` (odd–odd → OP). The t = 1 case to exclude is at the odd–odd member, where
  F0 = m² + n² ≡ 2 (mod 8) is never a square. So (a) holds with no condition.
- (b) uses `fullSquares_partner` (OP → odd–odd). The t = 1 case to exclude is at the OP member, and needs
  R² + S² = (m² + n²)/2 not a square. The paragraph's condition "m² + n² not a square" is always true for odd m, n,
  so as written (b) claims the implication unconditionally. That is false: if R² + S² is a square then
  `FullSquares R S 1` holds outright (F0 = F4 = F8 = R² + S², L = (R − S)², U = (R + S)²). Example: 609 : 200
  (609² + 200² = 641²) has the solution t = 1, whatever is proved at its partner 809 : 409. This is why
  `fullSquares_609_200` in Lean has the conclusion `t = 1 ∨ …`.
- The same gap is in r30 NOTE.md §0 ("closing either member of a partner class … closes both"): true only when the
  OP member's R² + S² is not a square. Corollary 4 itself is unaffected ((F2)).

**Example wording.** 357 : 20 and 377 : 337 are both census rows already closed in tier A (both are in
`CoverDescentTable.ratios`); 357 : 20 also has a rank-0 Lean certificate (CensusRowsB9). "is closed through its
partner" reads as if Corollary 4 were what closes it. Numbers checked: N = 127,849 is prime, ≡ 1 (mod 8); 377 = 357 + 20,
337 = 357 − 20.

Replacement text for §10.3, second paragraph:
> *The halving case, for the other direction.* For an odd–odd pair (m, n), the partner is ((m + n)/2, (m − n)/2) and
> the map from m : n to it is `fullSquares_partner_half` (t ≠ 1). So an exclusion of an opposite-parity ratio R : S
> excludes its odd–odd partner (R + S) : (R − S) with no further condition: t = 1 is never a solution at an odd–odd
> ratio, because m² + n² ≡ 2 (mod 8) is not a square (`not_fullSquares_one`). Conversely, an exclusion of an odd–odd
> m : n excludes ((m + n)/2) : ((m − n)/2) by `fullSquares_partner`, provided ((m + n)/2)² + ((m − n)/2)² =
> (m² + n²)/2 is not a square; if it is a square, t = 1 is a solution at the OP member (all five cells are squares
> there), as at 609 : 200. Both statements are "no FullSquares solution", which is what the census counts.

Replacement for the example sentence:
> *Example.* Census row 357 : 20 (r = 357, s = 20 ≡ 4 mod 8, N = 357² + 20² = 127,849, prime ≡ 1 mod 8) is excluded by
> Corollary 4 through its partner 377 : 337 (one of the 13 prime seeds of §11). Both rows are already closed in the
> census in tier A (`CoverDescent`), so this is a second route, not a new closure.

Replacement for r30 NOTE.md §0, second sentence:
> In a partner class {odd m:n, OP (m+n)/2 : (m−n)/2}, closing the OP member closes the odd member always
> (`fullSquares_partner_half`; t = 1 is never a solution at the odd member), and closing the odd member closes the OP
> member whenever (m² + n²)/2 is not a square (`fullSquares_partner` with `not_fullSquares_one`; always true on F, by (F2)).

Verdict: Corollary 4 holds; tier C (it is Corollary 2 plus two tier-A Lean lemmas; Corollary 2 rests on Theorem B).
The halving paragraph fails as written (fix above). A person must check: the two Lean statements against the
replacement text (5 minutes).

- 05:07 UTC: resumed after a server restart. Items 2, 3, 4, 7 checks below were computed before the restart; files intact.

## Item 2. The partner swap (r30 NOTE.md §2; PROOF.md §10.3 remark) — identities HOLD (exact); isogeny now PROVED (argument below) and checked exactly on 60 classes; one sentence of the NOTE is wrong

Definitions used: the repository's (G1Full.lean): F0 = m² + n²t², F8 = n² + m²t², F4 = (m² + n²)(t² + 1)/2,
L = F4 − 2mnt, U = F4 + 2mnt. r30's ff4, ffL, ffU are 4F4, 4L, 4U (checked).

(a) Exact identities (revl/swap_identities.py, sympy, output swap_identities.out; all True). With
t = (τ + 1)/(τ − 1), R = (m + n)/2, S = (m − n)/2:
- ff0(R,S,t) = ffL(m,n,τ)/(4(τ−1)²), ff8(R,S,t) = ffU(m,n,τ)/(4(τ−1)²), ff4(R,S,t) = ff4(m,n,τ)/(τ−1)²;
- the non-halved direction too: F0, F8, F4, L, U of (R+S, R−S) at t′ = (τ+1)/(τ−1), times (τ−1)²/4, are
  L, U, F4, F0, F8 of (R, S) at τ;
- t(1/τ) = −t(τ) and 1/t(τ) = t(−τ).
These are the identities of the Lean lemmas `partner_forms`, `partner_forms_half` (G1Relations.lean, tier A).

(b) Consequences that follow from (a) with no further input (PROVED):
- y² = F0·F8 (R,S,t) and y² = L·U (m,n,τ) are isomorphic over ℚ (t = (τ+1)/(τ−1), y scaled by (τ−1)²), so
  E08(R:S) ≅ ELU(m:n); likewise E08(m:n) ≅ ELU(R:S). The genus-2 curves C08(R,S): y² = F0F8F4 and
  CLU(m,n): y² = LUF4 are isomorphic over ℚ.
- E′(R:S) (the quotient of C08(R,S) by t ↦ −t) is the quotient of CLU(m,n) by a lift of τ ↦ 1/τ.

(c) The isogeny E′(R:S) ~ E″(m:n): PROVED here (it was "numerical only"). Argument:
f(τ) = L·U·F4 (m,n,τ) is even and palindromic (sympy). So C = CLU(m,n) has the involutions
α(τ, y) = (−τ, y) and β(τ, y) = (1/τ, y/τ³), and αβ = ι·βα, where ι(τ, y) = (τ, −y) (sympy). So α, β generate a
dihedral group of order 8 with centre {1, ι}; r := αβ has r² = ι and rαr⁻¹ = ια. For a genus-2 curve with a
non-hyperelliptic involution σ over ℚ, Jac(C) ~ C/σ × C/(σι) over ℚ (standard; e.g. Cassels–Flynn, Prolegomena,
Ch. 14; Kuhn 1988). Since α and ια are conjugate by r (defined over ℚ), C/α ≅ C/(ια), so Jac(C) ~ (C/α)²; in the same
way Jac(C) ~ (C/β)². By Poincaré reducibility C/α ~ C/β over ℚ. Here C/α = E″(m:n) and C/β ≅ C/(βι) = E′(R:S).
The same argument on C08(m,n) ≅ CLU(R,S) gives E′(m:n) ~ E″(R:S). (It also shows Jac(C08(m,n)) ~ E′(m:n)², which
is the "twice in the Jacobian" of the repository's Demjanenko–Manin row.) "Which lift gives which factor" is moot:
every elliptic quotient of C is isogenous to every other.

(d) Numerical/exact checks (revl/swap_numeric.py, seed 20261206; swap_60.jsonl): 60 random odd–odd classes,
m up to 3,973.
- E08(op) ≅ ELU(odd) and E08(odd) ≅ ELU(op): 60 of 60 each (PARI ellisisom, an exact isomorphism).
- E′(op) is ℚ-isomorphic to a curve in ellisomat(E″(odd)), with isogeny degree 2: 60 of 60; and E′(odd) to one in
  ellisomat(E″(op)), degree 2: 60 of 60. (ellisomat lists the rational isogeny class; exact.)
- Control: E′(odd) is not in the isogeny class of E″(odd): 60 of 60 (so the two descent tests of a class are on
  different isogeny classes).
- Jac(CLU(m,n)) ~ E″(m:n)²: hyperellcharpoly of y² = LUF4 equals (T² − a_pT + p)² at every good prime < 175
  tried: 6 classes, 205 of 205 primes.

(e) The wrong sentence. NOTE.md §2: "So the 'two chances' per class are two quotients of one curve, not two independent
curves." The two Cassels tests of a class are on E′(m:n) and on E′(R:S) ~ E″(m:n). These are quotients of two
different genus-2 curves (C08(m,n) and CLU(m,n)), and they are not isogenous (60 of 60 controls). What is true is
that the four curves used by the rank-0 test match pairwise across the two members (E08 ↔ ELU isomorphic,
E′ ↔ E″ 2-isogenous), so the rank-0 test gains nothing from the partner except through different Selmer bounds.

Replacement text for NOTE.md §2 (bullets 2–4) and PROOF.md §10.3 remark (bullets 3–4):
> - E′ of the OP member and E″ of the odd member are two elliptic quotients of that genus-2 curve, by lifts of τ ↦ 1/τ
>   and τ ↦ −τ. They are 2-isogenous over ℚ: the lifts generate a dihedral group of order 8 in Aut(C), so Jac(C) is
>   isogenous to the square of any of its elliptic quotients (REV-L item 2). Checked exactly (PARI ellisomat) on 60
>   classes, isogeny degree 2 in all 60. Likewise E′ of the odd member is 2-isogenous to E″ of the OP member.
> - So the four curves of the rank-0 test are the same on both members up to isomorphism (E08 ↔ ELU) and 2-isogeny
>   (E′ ↔ E″): the partner adds rank-0 information only through different 2-descent bounds. The two Cassels tests of
>   a class are on E′(m:n) and on a curve 2-isogenous to E″(m:n); these are quotients of two different genus-2 curves
>   and are not isogenous in general.

Verdicts. Identities: hold, tier A already (G1Relations) for the identities; the isomorphisms E08 ↔ ELU and of the
genus-2 curves: hold, tier C (immediate from tier-A identities). The isogeny E′(op) ~ E″(odd): holds, tier C with the
standard genus-2 splitting quoted (or D second kind if the owner counts that as an unchecked quoted theorem); the
exact ellisomat checks are tier D evidence. The "two chances" sentence fails; replace. A person must check: the D4
relation αβ = ιβα by hand (two lines), and that "Jac(C) ~ C/σ × C/(σι)" is quoted correctly.

## Item 3. Theorem B′ without hypothesis (r31 LAWS.md §1, Lemma A′) — HOLDS

Proof read against r30 PROOF.md §3 (Part A). Part A's places: t = 1 where N is a square in ℚ_v (∞, 2, odd p ∤ N with
(N/p) = 1); good primes; p | r or s (N ≡ s² or r²); p | m, p | n (only (N/p) = (2/p) and a non-residue choice);
p | N (uses (2/p) = 1). Only the last uses (F1). Under (E1), N ≡ 1 (mod 8) (each p ≡ 5 (8) enters to an even power,
and p² ≡ 1 mod 8), so the place 2 is unchanged. At p | N with p ≡ 1 (8), Part A's construction is unchanged. At
p ≡ 5 (8): v_p(N) = 2e, N/p^{2e} = d·(f/p^e)² with f/p^e a p-unit, so N is a p-adic square iff (d/p) = 1, i.e. (E2),
and t = 1 gives a point. Correct. The corollary's partner sentence uses Corollary 4's argument with N not a square
(in the setting). Correct. s ≡ 0 (mod 4) is automatic under (E1) (N ≡ 1 mod 8 forces 4 | s).

Independent checks (revl/laws.py with REV-B's cas.py local-point search and pairing; own sampling, seeds 32, 42):
- Group BP (odd–odd, (E1), (E2), at least one p ≡ 5 (8) | N), m < 3,000: 255 ratios (55 + 200).
  s0 everywhere locally soluble: 255 of 255. c everywhere locally soluble: 255 of 255.
  ⟨c, s0⟩ = (−1)^{s/4 + Σ v_p(N)/2}: 255 of 255; value −1 on 141. Local terms point-independent: 255 of 255.
- Control BPX ((E1) without (E2)), seeds 33, 43: 80 ratios; s0 failed local solubility in all 80, always at a
  prime p ≡ 5 (8) with (d/p) = −1 (5, 13, 29, 37, 101). So (E2) also looks necessary; that converse is not claimed.
- PARI consistency (revl/pari_sha.py): every BP ratio with law −1 (141) has ellrank's s ≥ 2 (s = 2, 4, 6).

Verdict: Lemma A′ holds; Theorem B′ unconditional holds on the same inputs as Theorem B. Tier C (as Theorem B).
No replacement text needed. A person must check: Part A §3's bullets for p | m and p | n do not use (F1) (they use
only (2/p)), 10 minutes.

## Item 4. Theorem OP: O1–O3 (r31 LAWS.md §2) and O4 (r32 O4.md §2), with the 2-adic term — HOLDS, with small gaps

Read line by line: r30 op/OP_ANALOGUE.md (Lemma 1, Props 2, 3, 5, the Gauss product), r31 LAWS.md §2, r32 O4.md §1–2.
- Lemma 1 (chart X = fNt, Y = fa/t on Q_r; L = −f²Na(t − 1)²/t; u² = NG(t)/(2t²); T_v = (−Nat, 2d)_v): re-derived. Correct.
- O1 (c ∈ Sel²): every bullet re-derived. Counts: for p | N, k even, #{t ≠ 0: χ(1 − 2t²) = 1} = (p − 3 − 2χ(2))/2 and
  = −1: (p − 1)/2 (both ≥ 1 for p ≥ 5). Correct. Gap (wording only): the bullets for p | n and p | m say "x² + c² takes
  both a non-zero square and a non-square value", but w must be a unit, and at p = 5 the only x giving a non-zero square
  is x = 0. It does not matter: there 2N ≡ 2m² (or 2n²), so the class needed is χ(2), and when χ(2) = 1 (p ≡ ±1 mod 8)
  there are ≥ 2 non-zero x of the right class. Add that sentence.
- O2 (local terms 1 away from 2d): correct, including p | N with k even and p ≡ 5 (8) without any condition on (2d/p)
  (t a unit, a ≡ 2m² a unit, v_p(Nat) = k even, 2d a p-unit).
- Prop 2, the 2-adic term (−1)^{e/4}: re-derived both parity cases. With A = Nt² ∓ a = 2^{1+ν}A′: t² ≡ 1 (mod 16) if
  8 | e and t² ≡ 9 (mod 16) if e ≡ 4 (mod 8); A′ mod 16 fixes 2G to a square; t ≠ 1. (t, 2)_2 = (−1)^{(t²−1)/8}.
  Correct.
- Prop 3 (p | d: (2/p)₄): Hilbert symbol (p^k·u, p·w)_p = (u/p)(w/p)^k with (−1/p) = 1; (t/p) = (2/p)₄ from
  2t² ≡ 1. Correct.
- Gauss product (−1)^{e/4} = Π_{p≡1(8)} (2/p)₄^{k_p} · (−1)^{Σ_{p≡5(8)} k_p/2}: correct (unit is ±1; additivity mod 8).
- O3 (s0′ ∈ Sel² ⟺ (2d/p) = 1 for every p ≡ 5 (8) | N): "only if" (Prop 5) and every "if" bullet re-derived,
  including the p ≡ 1 (8), k even, (2d/p) = −1 construction (V*² − 2dW*² = 2aN′²p^k; the unramified norm form
  represents the unit 2aN′²) and both 2-adic cases. Gap (wording only): in "p | m, p ∤ 2N, (2d/p) = 1" the count
  "p − 3 solutions with U ≢ 0" is right only because (2d/p) = (2n²/p) = (2/p) = 1 together with (−2/p) = −1 forces
  p ≡ 7 (mod 8), so W = 0 is impossible (−1 a non-residue); say so (at p = 5 the count would be 0, but p = 5 cannot
  occur in that case).
- O4 (formula (★) for s0′): O4.md §1 (Lemma T for general δ) is covered by REV-B's tangent-lemma computation, which
  was done for a generic class (√c_j free), so it holds for δ = 2d. §2: α = −2Nm²a, γ = 2Nn²a, γ − α = 2N²a,
  Q_r: v² − w² = df⁴az², P_r = (fm², fn², 1), Q_s: u² − 2dv² = αz², and the two uses of Lemma 1 (constants −2 and
  −2z0 cancel by the product formula; z0 ≠ 0 since 2d is not a square): all correct.
- Theorem OP's last sentence: "(fullSquares_partner) the odd partner carries none either." Wrong lemma: the
  implication OP excluded ⇒ odd partner excluded is the contrapositive of `fullSquares_partner_half` (odd → OP), with
  t = 1 excluded at the odd member because m² + n² ≡ 2 (mod 8) is not a square. Replace "(fullSquares_partner)" by
  "(`fullSquares_partner_half`, and `not_fullSquares_one` at the odd member, where m² + n² ≡ 2 (mod 8))".

Independent checks (revl/laws.py, REV-B's cas.py; seeds 31, 41; OP ratios with 4 | mn, (P5), N not a square,
biased so that 88 of 370 have a prime ≡ 5 (mod 8) dividing N; m < 3,000):
- O1: c everywhere locally soluble on 370 of 370.
- O3: s0′ everywhere locally soluble ⟺ criterion on 370 of 370: 329 with the criterion all soluble; 41 without it all
  fail, and the failing place is in every case a prime p ≡ 5 (8) dividing N with (2d/p) = −1 (5, 13, 29, 53).
- Theorem OP: ⟨c, s0′⟩ = (−1)^{Σ_{p≡5(8)} v_p(N)/2} on 329 of 329 (−1 on 47); local terms point-independent 329 of 329.
- PARI consistency: all 47 law −1 cases have ellrank's s ≥ 2 (sha_small.jsonl, sha_neg_big.jsonl).
(Summary in revl/laws_summary.txt.)

Verdict: Theorem OP holds, with O1–O4; tier C on the same inputs as Theorem B (Cassels' formula with the tangent
lemma). Replacement text: the three sentences above (O1 p | n/p | m wording, O3 p ≡ 7 (8) remark, the partner lemma).
A person must check: Prop 2 (2-adic) by hand, and O3's two 2-adic bullets; these are where a sign slip would hide.

## Item 5. Lemma F1 (r32 O4.md §3) — HOLDS (E″ not covered, as stated)

Step 1 re-derived. Odd member, model Y² = X(X − α)(X − γ), α = −Ntm², γ = Ntn² (E′ scaled by 16 and shifted; the
differences e2 − e1 = −16Ntm², e3 − e1 = 16Ntn², so the Kummer classes agree with (x − e1, x − e2, x − e3)):
T1 halvable needs Nt and −Nt squares; T2 needs −Nt and −2N²t, so 2N a square; T3 needs Nt and 2N²t, so 2N a square.
All impossible (N odd). OP member: T1 needs 2Nm²a and −2Nn²a squares (−1 a square); T2 needs −2Nm²a and −2N²a
(N a square); T3 needs 2Nn²a and 2N²a (N a square). Correct. The halving criterion (T_i ∈ 2E(ℚ) iff e_i − e_j and
e_i − e_k are squares) is standard (Knapp, Elliptic Curves, Thm 4.2; Husemöller, Ch. 1); quoted, correctly.
Step 2: the six δ(T_i) recomputed: odd δ(T1) = (−1, Nt, −Nt), δ(T2) = (−Nt, 2N, −2t), δ(T3) = (Nt, 2t, 2N);
OP δ(T1) = (−1, 2Na, −2Na), δ(T2) = (−2Na, N, −2a), δ(T3) = (2Na, 2a, N). c is none of them. Correct.
Corollary F1 ("c is the class of a point of infinite order"): correct, for the member that carries the solution.
For "or its partner", the transfer needs the partner map's t ≠ 1 (item 1), automatic except at a Pythagorean OP
member, where d = 1 anyway.

Independent check (revl/f1_check.py, seed 51; f1_check.out): 100 odd–odd and 100 OP random coprime ratios,
m < 5,000, N not a square: PARI elltors gives ℤ/2 × ℤ/2 on all 200; no point of order 4; c ∉ δ(E′[2]) on all 200.

Verdict: holds; tier C (elementary; one standard criterion quoted). No replacement text. A person must check: nothing
beyond the six Kummer images (10 minutes).

## Item 7. r33's negative claims — CONFIRMED

(a) Realised forced classes at p = 233 (r = 13, s = 8) and p = 281 (r = 5, s = 16). Own code (revl/r33_points.py;
r33_points.out): PARI ellrank + 2-saturation, my own Kummer map, search of the span of torsion and the points found,
then an exact check that the point is on the curve and its image equals the class. All 12 forced classes are images of
explicit rational points:
| p | member | E′, class c: x of a point | J, κ04 | J, κ84 |
|---|---|---|---|---|
| 233 | odd 21:5 | 57360536736300/1151329 (rank 1) | 175438188800/444889 | 932932233/38416 |
| 233 | OP 13:8 | 43761241480320/64009 (rank 3) | 134059835113600/14313011769 | 1127206928855826/4495032025 |
| 281 | odd 21:11 | 51765729732684/469225 (rank 2) | 175093862584122944/664330954225 | 1680092983235025/6568454116 |
| 281 | OP 16:5 | 473187386380800/50395801 (rank 2) | 154894294975870450/19280152100889 | 2773874043059102208/11024504980489 |
(E′: y² = Π(x − e_i), e = (−2bm²n², −2bm⁴, −2bn⁴); J: y² = x(x + 2bm²)(x + 2bn²); b = m² + n².) So no descent on E′
or J closes these classes, as r33 says. This is a statement about these covers only; the census closes the ratios.

(b) The "κ on J" local criterion at q = p: D_κ(ℚ_p) ≠ ∅ iff ((m² − n²)/p) = 1. Re-derived by hand: on D_κ04,
u² + m² = v² and 2b(u² + n²) = w²; v_p(2b) is odd, so p | u² + n² with odd valuation is forced, then v² ≡ m² − n²
(mod p), and Hensel gives the converse. Since p | m² + n², m² − n² ≡ 2m² (mod p), so the criterion is just (2/p) = 1,
i.e. p ≡ 1 (mod 8). So for the classes r33 studies (p ≡ 1 mod 8) it always holds, for both members; r33's "for the
OP member iff ((r² − s²)/p) = 1" is true but is no condition there. Numerical check (revl/r33_kappa_local.py, seed 7):
120 primes p = r² + s² < 25,600 (60 with p ≡ 1, 60 with p ≡ 5 mod 8), both members, κ04 and κ84: a local point was
found in all 240 cases with p ≡ 1 (8) and in none of the 240 with p ≡ 5 (8).

Replacement for r33 R33.md §4 first bullet:
> - Local criterion at q = p (short argument, unreviewed): D_κ is soluble at p iff ((m² − n²)/p) = 1. Since
>   m² ≡ −n² (mod p), this is (2/p) = 1. So on the classes studied here (p ≡ 1 mod 8) it always holds, for both members.

Verdict: (a) confirmed (explicit points, exact); (b) holds, with the wording fix. Tier D for (a) as a computation
(the points themselves are exact certificates: anyone can recheck them); (b) tier C (two-line argument). The σ₄ table
and the "ruled out conditionally on BSD" claim were not rechecked (not in the brief).
- 05:25 UTC: items 1–5, 7 written; item 6 numerics done (Theorem R 82/82, R3, S bins); fixed-d test of R2 running.

## Item 6. Theorem R, Lemma H, Proposition R3, Theorem S (r32 R2.md)

**Theorem R (exact formula) — HOLDS.** (R) is formula (1) of O4.md with s = (δ, 1, δ) (s1s2s3 = δ² a square, so
ℓ_z drops), with ℓ_u = −L/(2z) on Q_r (P_r = (fm², fn², 2); v0 + w0 = 2fN, v0 − w0 = 4ft) and
ℓ_w = −N_K(z0ξ − zξ0)/(2zz0) (r30 Lemma 1). The constants (−2, δ)_v and (−2z0, δ)_v have product 1 over v. Correct.
**Lemma H — HOLDS.** N(m) = m², N(f√d) = −N, N(m + f√d) = m² − N = 2t, N(β̄) = 2w²; product −Ntm²(2w)² = αz0².
β exists by Hasse's norm theorem (2 is a local norm everywhere: (2, d)_p = (2/p) = 1 at p | d; d ≡ 1 (8); d > 0).
Independent check (revl/sdelta.py, seeds 61, 62; sd_multi_R*.jsonl): 800 tier-A odd-member classes with ω(d) ≥ 2,
m < 3,000; 1,788 classes s_δ (δ | d, δ ∉ {1, d}); 82 of them everywhere locally soluble (in 41 classes). For all 82 I
computed (R) with my own code: β from a conic point, ξ0, z0 from Lemma H (the identity u0² − dv0² = αz0² asserted
exactly: 82 of 82), local points, Hilbert symbols at ∞, 2, all primes of 2mnNtad f, of β, u0, v0, z0, and all
primes ≤ 47. (R) equals REV-B's pairing ⟨c, s_δ⟩ on 82 of 82 (value −1 on 36); every local term of (R) agreed at two
independent local points (82 of 82). PARI: the 25 classes with a −1 have ellrank's s ≥ 2 (25 of 25).

**Proposition R3 — HOLDS.** E′ (model Y² = X(X + Ntm²)(X − Ntn²)) is the quadratic twist by Nt of
E0: y² = x(x + m²)(x − n²) (X = Nt·x), whose discriminant is a unit times a power of 2mnN. At odd p with v_p(t) odd:
p ∤ 2mnN, E0 has good reduction, |E′(ℚ_p)/2E′(ℚ_p)| = |E′(ℚ_p)[2]| = 4, and δ(T1), δ(T2), δ(T3) are distinct and
non-trivial (each has a coordinate Nt or t of odd valuation), so the local image is {1, δ(T_i)}. s_δ has unit
coordinates, so it lies in the image iff it is trivial, iff (δ/p) = 1. Correct.
Check: among the 1,788 (class, δ), 1,454 have a prime p | t with v_p(t) odd and (δ/p) = −1; none of these 1,454 is
locally soluble, and no local point was found at that p (a search, so evidence only); all 82 soluble s_δ have no
such prime.

**Theorem S (density zero) — status "outlined" is right; the outline is plausible; not proved.** The heuristic is
sound in shape: by R3 each s_δ needs (δ/p) = 1 at the ≈ ω_odd(t) primes of t (mean ≈ 2 log log X), while the number
of δ is 2^{ω(d)} with ω(d) ≈ ¼ log log X in this frobenian family; even a union bound gives an expected count
≈ (log X)^{1/4 − 1} → 0 if the symbols are independent of the tier-A conditions. Steps 1–2 (uniform Selberg–Delange
with ray-class twists; joint equidistribution) are not written, and step 3's Fouvry–Klüners input is quoted, not
opened. Numbers (revl/sdelta.py, seeds 71–73; random tier-A odd members, i.e. m, n odd, N ≡ 1 (8), (P5), N not a
square; summarize_sdelta.py):
| m range | classes | ω(d) ≥ 2 | some non-trivial s_δ ELS | mean ω_odd(t) |
|---|---|---|---|---|
| [100, 1000) | 300 | 100 | 1 (0.3%) | 2.55 |
| [1000, 10⁴) | 300 | 124 | 6 (2.0%) | 3.18 |
| [10⁴, 10⁵) | 200 | 98 | 3 (1.5%) | 3.73 |
So the share is already small (≈ 1–2%) at the computed heights, far below r31's hoped-for σ ≥ 0.36, and no trend can be
read from 10 events. This supports the withdrawal of "κ ≥ 0.6 via R2"; it neither proves nor tests the limit.

**R2 as stated vs Proposition R′ (extra test).** r32 suspects ⟨c, s_δ⟩ may depend on the class, not only on (d, δ).
Test (revl/r2_fixed_d.py): fix d = p1p2 (primes ≡ 1 mod 8 with (p1/p2) = 1), run over all primitive classes with
N = d f² (f odd, primes ≡ 1 mod 4, f < 400), pair c with every ELS s_δ. First run (seed 81, stopped by a tool
disconnect after 56 pairings): d = 4777, 6001, 6953, δ = each prime of d: ⟨c, s_δ⟩·(2/δ)₄ = −1 in all 56, across
classes with different f, r, s, and both values of Theorem B's sign. So in this sample the value depends only on
(d, δ), as Conjecture R2 says; no class dependence (no λ_δ(m, n)) was seen. A fuller run is below if it finished.

Verdicts: Theorem R holds (tier C on Theorem B's inputs); Lemma H holds (tier C); R3 holds (tier C); Theorem S is an
outline (tier D at most; I would not give it a tier until steps 1–3 are written); Prop R′ outline. Replacement text:
- R2.md §0 and SUMMARY.md: "Theorem R … R2.md §2" → "§1".
- SUMMARY.md "Theorem OP, and so Theorem P″ (κ = 0.52097), no longer rest on an outline" →
  "Theorem OP now rests on the same arithmetic inputs as Theorem B. Theorem P″ also rests on THEOREM_P.md's analytic
  steps, which REV-L did not review."
- R2.md §5, "Rate": add "Observed (REV-L): the share of tier-A odd members with a non-trivial locally soluble s_δ is
  0.3%, 2.0%, 1.5% for m in [10², 10³), [10³, 10⁴), [10⁴, 10⁵) (300, 300, 200 classes)."
A person must check: R3's twist identification (one line), and that Theorem S is labelled an outline wherever it is
quoted (r32 SUMMARY's "the route … is closed" leans on it).
- Addendum to item 4 (05:27 UTC): coverage. The 329 OP law checks cover all four 2-adic cases (m or n even;
  e ≡ 0 or 4 mod 8), each with both signs. A targeted run (group OP2, seed 44, m < 20,000: a prime ≡ 5 (8) divides N
  but Σ v_p(N)/2 is even) adds 40 ratios: c locally soluble 40/40; criterion ⟺ s0′ soluble 40/40 (22 fail, at
  5, 13, 29); law +1 on 18 of 18 paired. Total for Theorem OP: 410 ratios for O1/O3, 347 pairings, all agree.
- Addendum to item 6 (05:50 UTC): the fixed-d test, completed. Put ρ := ⟨c, s_δ⟩·(2/δ)₄ (Conjecture R2 says ρ depends
  only on δ, δ′; r32 Prop R′ allows a class-dependent factor λ_δ(m, n)). Files r2_fixed_d*.jsonl (seeds 81–84).
  - 8 values of d = pq (p, q ≡ 1 mod 8, (p/q) = 1), all primitive classes with N = d f² (f odd, primes ≡ 1 mod 4,
    f < 400, 150 or 90), every locally soluble s_δ paired: 128 pairings (all local terms point-independent).
  - d = 4777, 6001, 6953, 9881, 17753: ρ = −1 in all 82 pairings (both δ, many f, both values of Theorem B's sign).
  - d = 186913, 439393, 3449617 (chosen because the random sample had ρ = +1 there): ρ = +1 in all 46 pairings.
  - Over all 42 two-prime d met (random + fixed), no d ever showed both values.
  So, on this evidence, ρ is a function of d (and δ), as R2 states, and λ_δ(m, n) is constant on every d tested. ρ is
  not (p/q)₄, (q/p)₄, their product, (2/pq)₄ or (−1)^{(p−1)/8+(q−1)/8} (best of these fits 25 of 42). This is
  evidence only, but it contradicts r32 R2.md §3's suggestion that "R2 is incomplete as stated"; replace that sentence by:
  > R2 as stated (no dependence on m, n beyond d) is not proved. Numerically (REV-L) the value ⟨c, s_δ⟩·(2/δ)₄ was
  > constant on all classes of each of 8 two-prime values of d (128 pairings: 5 values of d give −1, 3 give +1), so
  > λ_δ(m, n) looks constant in d; the symbol ρ itself was not identified.

## Summary: verdicts and tiers (AI review (Claude), not a person's)

| Item | Claim | Verdict | Tier I would give |
|---|---|---|---|
| 1 | Corollary 4 (OP partner excluded, via `fullSquares_partner`, `not_fullSquares_one`) | holds; uses exactly what Lean states | C (Corollary 2 + two tier-A lemmas) |
| 1 | §10.3 "halving case" paragraph; NOTE §0 "closing either member closes both" | fails as written (conditions swapped; false for Pythagorean OP members, e.g. 609:200, t = 1) | — (replace) |
| 2 | ff0/ff8/ff4 identities | hold (exact; = Lean `partner_forms_half`) | A (already in Lean) |
| 2 | E08(op) ≅ ELU(odd); genus-2 curves isomorphic | hold (follow from the identities) | C |
| 2 | E′(op) ~ E″(odd) (was numerical only) | holds: proved here (D4 in Aut(C), Jac(C) ~ E²); 2-isogeny exact on 60/60 | C (genus-2 splitting quoted) |
| 2 | "two chances are two quotients of one curve" | fails (the two Cassels tests are on non-isogenous curves; 60/60) | — (replace) |
| 3 | Lemma A′ and Theorem B′ unconditional | holds | C (as Theorem B) |
| 4 | O1, O2, O3, O4, 2-adic term, Theorem OP | holds, small wording gaps (p ∣ m, n counts; p ≡ 7 (8) remark; wrong partner lemma cited) | C (as Theorem B) |
| 5 | Lemma F1 on E′ of both members | holds (E″ not covered, as stated) | C |
| 6 | Theorem R, Lemma H | hold | C (on Theorem B's inputs) |
| 6 | Proposition R3 | holds | C |
| 6 | Theorem S (density zero) | outline only; plausible; data small and flat | none yet (D at most) |
| 6 | R2 "may be incomplete" (Prop R′) | data contradict the suspicion: ρ constant in d on 8 d's | — (reword) |
| 7 | 233, 281: every forced class realised | confirmed with explicit points (exact) | D (computation; points are certificates) |
| 7 | κ on J local criterion at p | holds; equals (2/p) = 1, so always true for p ≡ 1 (8) | C (two-line proof); reword |

Not reviewed: Theorem P/P′/P″ (THEOREM_P.md analytic steps), LEVEL4, CUBOID_PILOT, r33 σ₄ table. Where r32 says
"Theorem P″ … fully proved", the analytic part rests on THEOREM_P.md, which no review has covered.

## Independent-check counts (own sampling and drivers; pairing/local points: REV-B's cas.py; PARI 2.17.4; sympy 1.14)

| Law / claim | ratios | result | file |
|---|---|---|---|
| Partner identities | symbolic | all exact | swap_identities.out |
| E08 ↔ ELU iso; E′ ↔ E″ 2-isogeny; control | 60 classes (m < 4,000) | 60/60, 60+60/60+60, 60/60 not isogenous | swap_60.jsonl |
| Jac(CLU) ~ E″² (charpoly) | 6 classes × ~34 primes | 205/205 | swap_60.jsonl |
| Lemma A′: s0 ELS under (E1),(E2) | 255 | 255/255 | bp_55, bp_200 |
| Theorem B′ sign | 255 | 255/255 (141 × −1) | bp_55, bp_200 |
| Control (E1) without (E2) | 80 | s0 not ELS in 80/80 (at p ≡ 5 (8)) | bpx_20, bpx_60 |
| O1: c ELS (OP) | 410 | 410/410 | op_70, op_300, op2_40 |
| O3: s0′ ELS ⟺ criterion | 410 | 410/410 | same |
| Theorem OP sign | 347 | 347/347 (47 × −1) | same |
| PARI s ≥ 2 where the law gives −1 | 188 + 25 | 213/213 | sha_small, sha_neg_big, sha_sdR |
| Lemma F1 (torsion, c ∉ δ(E′[2])) | 200 curves | 200/200 | f1_check.jsonl |
| Theorem R (formula (R) with Lemma H's point vs pairing) | 82 s_δ in 41 classes | 82/82 (36 × −1); Lemma H identity exact 82/82 | sd_multi_R*.jsonl |
| R3 | 1,454 (class, δ) with a test prime | 0 soluble, 0 local points at that prime | same |
| Rédei conditions at p ∣ d (r31 R1, extra) | 82 soluble + 207 failing at p ∣ d | 82/82, 207/207 | same |
| Theorem S shares | 800 classes, 3 height bins | 0.3%, 2.0%, 1.5% | sdS_1e3/4/5.jsonl |
| ρ constant in d (R2 vs R′) | 8 values of d, 128 pairings | constant on every d | r2_fixed_d*.jsonl |
| r33 points at 233, 281 | 4 members × 3 classes | 12/12 realised, exact | r33_points.out |
| r33 κ criterion at p | 120 primes × 2 members × 2 classes | 480/480 as predicted | r33_kappa_local.out |

## What a person must check

1. Item 1: the two Lean statements (`fullSquares_partner`, `fullSquares_partner_half`, `not_fullSquares_one`) against
   the replacement text for the halving paragraph; and that the census's closure of degenerate (Pythagorean) ratios is
   "no IsMSS with distinct squares", not "no FullSquares solution".
2. Item 2: the relation αβ = ιβα (two lines by hand) and the quoted splitting Jac(C) ~ C/σ × C/(σι).
3. Item 3: Part A's bullets at p ∣ m, p ∣ n use only (2/p), not (F1).
4. Item 4: OP_ANALOGUE Prop 2 (2-adic term) and LAWS O3's two 2-adic bullets by hand.
5. Item 6: R3's twist identification; that Theorem S is called an outline wherever it is quoted.
6. Inputs common to Theorem B, B′, OP, R: Cassels' formula as the Cassels–Tate pairing (FSS Thm 5.2 / Shukla–Stoll),
   quoted, as in REV-B §7.

## Process notes
- Own scripts and outputs: <workspace>/revl/ (swap_identities.py, swap_numeric.py, laws.py,
  summarize_laws.py, pari_sha.py, f1_check.py, sdelta.py, summarize_sdelta.py, r2_fixed_d*.py, r33_points.py,
  r33_kappa_local.py; data *.jsonl, *.out). Small test outputs went to /tmp (swap_test, op_test, op_t5, sd_test).
- Imported read-only: REV-B's <workspace>/revb/cas.py. No untrusted script was run: r30 quotients.py,
  recount.py and r33 forced.py were read only. Every run used python3 -I -B. Nothing in the repository clone was
  modified. Nothing pushed, sent or posted.
- A server restart stopped this review at about 05:07 UTC; it resumed from the files. One background run (seed 82)
  died early; its 68 rows are used, and two further runs (seeds 83, 84) completed the fixed-d test.
- Ended about 05:52 UTC 6 December 2026.
