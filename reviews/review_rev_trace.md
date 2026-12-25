Written with Claude (an AI model) for this project (integrator's note by PACKQ, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_trace: integrator's note

**Source.** `rev_trace/rev_trace.md (research record of 23 December 2026)` (sha256 `bc3215b84b313b26ec7fe4a21ca1bc8ed01facf12b27327017f79250b9f43dc9`, 20142 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** The report `gapmap` (X6/X7): the trace identity, C4+ and Law Q_k on the surfaces W_k. Proof A of
the sign law uses its trace step and its Theorem C4_d (its MUST 2, the written proof of C4_d). Verdict: holds (tier D);
no FATAL; 3 MUST, 6 SHOULD.

**Applied, and where** (`experiments/exceptional_locus/surface_w/twists_sign/SIGN_LAW.md`). MUST 2 (Theorem C4_d,
statement and proof): §3.6. MUST 3 (Law Q_k, exact statement): §3.7 and C4_d (i). SHOULD 2 (unit case vacuous): §1.
SHOULD 3 (classes sharing a prime with k): §3.6 (i). SHOULD 4 (the swap is formal): §3.4. SHOULD 5 (the elementary form
of the deduction): §3.5 and §3.7. SHOULD 6 (prior art): §8.3.

**Not applied, and why.** MUST 1 (the withdrawn "observation on C4" of `gapmap.md` §4) and SHOULD 1 (the label
"zero-slack class 1" in gapmap and wildD) concern texts of the research record that this folder does not restate.
Its proposed LEDGER row "Theorem C4+ and Law Q_k" is not proposed separately: C4+ is the case d = 1 of C4_d and is
contained in the LEDGER row of the sign law (row "The sign law for the twisted surfaces `W_k` (surface W)").

**Programs.** `reviews/checks/rev_trace/`: `t1_sym.py` (the trace identities, sympy, exact), `t7_cassels.py` (its own
Cassels-formula evaluator for the pair (A, B); 16,052 random (k, τ, d)). Need sympy and cypari2. Its PARI falsifier
programs (`t4_c4pari.py`, `t4b_c4pari_dne1.py`) and outputs are not copied.

---

<!-- report: rev_trace.md -->

# rev_trace: hostile review of GAPMAP's trace argument, C4+ and Law Q_k

Written with Claude (an AI model). Reviewer agent REV_TRACE, 23 December 2026 (UTC). Tier D: AI-written review with
own PARI/sympy code in `<workspace>/conductor/next/rev_trace/`; not read by a person; nothing sent or pushed.

## VERDICT (final, 17:59 UTC)

Tier D throughout: an AI-written review with its own code; nothing here has been read by a person.

| Claim | Verdict | Rests on |
|---|---|---|
| **Trace identity** (a point of `W_k` in e-class `e` gives `R ∈ E_core(e·s1s2·k)(ℚ)` with `δ(R) = A = (1, k, k)`) | **holds** (exact) | identities in `ℚ(i)(x, y, s1, s2, π′)`; Kummer map commutes with corestriction |
| **C4+** (`Π_{p\|k}(2/p)₄ = −1` ⇒ no point of `W_k` with `e = 1` or `f = 1`, any fibre, no rank or Selmer hypothesis) | **holds (tier D)** | C4 (rev_c4k: holds), the trace identity, the swap (formal), Cassels' local independence |
| **Law Q_k** (`⟨A, B⟩ = Π_{p\|k}(2e/p)₄`; every point has `Π(2e/p)₄ = Π(2f/p)₄ = +1`) | **holds (tier D), with the proof written here** (GAPMAP had none); the exact statement needs three local clauses | C4's proof with `s1s2 → e·s1s2` (below), the trace identity, the swap |

No FATAL. Three MUSTs (one wrong paragraph in gapmap.md that contradicts X6/X7; the missing proof of Law Q_k; its exact
statement), six SHOULDs (labels and caveats; the "zero-slack class 1" is mislabelled; the unit case and the shared-prime
case are not gaps). Everything numerical below is own code (`<workspace>/conductor/next/rev_trace/`); C4K's and
GAPMAP's programs were not run.

**What C4+ closes (exactly).** For every squarefree `k` with all primes `≡ 1 (mod 8)` and `Π_{p|k}(2/p)₄ = −1`
(for example 17, 41, 97, 977, 2753, 1513 = 17·89, 67609 = 17·41·97; the admissibility conditions at 7, 31, 47 are not
needed), on **every** fibre `τ` of `W_k` (every primitive `τ`, every root number, every Selmer size) and for every
choice of `π` of norm `k`: no point lies in a class `(e, f)` with `e = 1` or `f = 1`. This contains the class `(1, 1)`
and the **first phantom class**: in the literal normalisation `Z1Z2 ∈ e·ℚ(i)*²` used by the trace argument and by
Theorem 1(d)^k, the two Lemma-P points over `ℚ(i, √k)` (`πσ²` real or imaginary) have `(e, f) = (ab, 1)` (`e ∈ {ab, abk}`
over `ℚ(i)`), exactly like W's degenerate class `κ0 = (core|ab|, 1)` (computed exactly, 4 fibres). So this class is
closed through **`f = 1`, i.e. through the swap**, not through `e = 1`; its e-class `ab` passes Law Q_k for every `k`
(`Π(2ab/p)₄ = +1` always: `ab ≡ −2s2² (mod p)`, `(s2/k) = 1`; 12,231/12,231 fibres). For these `k` Theorem 108-f^k
and Corollary C4′ are superseded for the purpose of closing classes (both were per fibre).
**Law Q_k adds (all admissible `k`).** Every point has `Π(e/p)₄ = Π(f/p)₄ = Π(2/p)₄` plus the local clauses; about half
of the locally admissible classes survive. The two Lemma-P points over `ℚ(i, √2k)` have literal classes
`(e, f) = (2, 2s1s2)` (computed exactly, 3 fibres); `e = 2` always passes (consistent: wildD's forced point `P2` on
`E_core(2s1s2k)` has Kummer class exactly `A`), and `f = 2s1s2` gives `Π_{p|k}(4s1s2/p)₄ = Π_{p|k}(−1)^{(p−1)/8}`
(12,231/12,231), so the **second phantom class** is closed exactly when `Π(−1)^{(p−1)/8} = −1` (e.g. `k = 41, 73, 89`).
Both phantom classes are closed for `k` like 41 (both signs −1); neither for `k` like 113 or 5233 (both +1). This is a
concrete lead for GAPMAP's move 2.
**Not closed:** any `W_k` as a whole; the phantom classes when their sign is +1 (still per fibre: 108-f^k under (H′_k)
for `f = 1`); all of Branch I (`c = 1`; the trace is trivial at `k = 1`); no magic square is excluded by these
statements alone.

## Findings

**MUST 1 (gapmap.md §4, the paragraph "An observation on C4").** It is wrong and contradicts X6/X7 in the same report:
the `ℚ(i)`-class of a class-1 point is not `res A` but a class `α = δ_K(Q)` with `cor α = A`, and
`⟨α, res B⟩_{ℚ(i)} = ⟨cor α, B⟩_ℚ = ⟨A, B⟩` (projection formula; or directly: `R = Q + Q̄` is a rational point with
`δ(R) = A`). Replace the paragraph by:
> **An observation on C4 (withdrawn after review).** `⟨res A, res B⟩_{ℚ(i)} = 1` is true but irrelevant: the
> `ℚ(i)`-class of a class-1 point is a class `α` with `cor α = A` (X6), and `⟨α, res B⟩_{ℚ(i)} = ⟨A, B⟩_ℚ`. So C4
> obstructs class 1 on every fibre without any rank or Selmer hypothesis (C4+, X6/X7); the advice to seek forced
> pairings only on `ℚ`-rational quotients does not follow.

**MUST 2 (X6/X7, general `d`).** Replace "(C4's proof with `s1s2 → d·s1s2` predicts the extra factor `Π(d/p)₄`; not
written out)" by "(Theorem C4_d below, proof written in rev_trace)". **Theorem C4_d (tier D).** Let `k`, `s1`, `s2` be as
in C4, `d` squarefree (either sign), `m = d·s1s2·k`, `E: y² = x(x − m)(x + m)`, `A = (1, k, k)`, `B = (k, k, 1)`.
(i) `A ∈ Sel²(E/ℚ)` iff `p ∤ d` and `(d/p) = 1` for every `p | k` and `(k/q) = 1` for every odd prime `q | d` with
`q ∤ s1s2`; then also `B ∈ Sel²`. (ii) Then `⟨A, B⟩_CT = Π_{p|k}(2d/p)₄`.
*Proof.* (i) At `p | k`, `p ∤ d`: `(s1s2/p) = 1` (C4), so `δ_p(T1) ≡ (1, dk, dk)`, the other torsion images have
ramified first coordinate, and the local image is the torsion span (`p` odd, `p | m`); so `A` is local iff `(d/p) = 1`,
and then `C_B ∋ (√(−ds1s2), √(−2ds1s2), 0)`. At `p | gcd(d, k)`: `E_core` has good reduction at `p` and `A` is
ramified there, so `A ∉ Sel²`. At odd `q | d`, `q ∤ s1s2`: `A, B` are trivial if `(k/q) = 1`, and if `(k/q) = −1`,
`A = (1, u, u)` with `u` a non-residue unit is not in the torsion span. Odd `q | s1s2`, `2`, `∞`, other `q`: as in C4.
(ii) C4's steps (2)–(5) verbatim with `s1s2` replaced by `ds1s2`: the conic `Q_2: z1² − kz3² + mz0² = 0` has a primitive
point `R` (Hasse, `C_A` locally soluble); `p | R1`, `p ∤ R0`, `R3² ≡ ds1s2R0² (mod p)`; odd `q | R0` has `(k/q) = 1`;
every place with `k` a local square is trivial, which under (i) includes every `q | m`; `q ∤ 2km` with `(k/q) = −1` is
trivial by C4's step (3) (Hasse for `q ≥ 11`; C4K's `smallq` covers every `m̄ ≠ 0` for `q = 3, 5, 7`). At `p | k`,
`P = (1 : 0 : ι√(ds1s2) : −δ√(ds1s2))`, `H1(P) = √(ds1s2)(ι + δ)`, `H2(P) = kU`, `U ≡ 2ds1s2R0`, and
`(√(ds1s2)/p) = (ds1s2)^{(p−1)/4} = (d/p)₄(−1)^{(p−1)/8}(s2/p)`, so factor_p `= (2d/p)₄(s2/p)(R0/p)`; Jacobi
reciprocity as in C4 gives `Π(s2/p)(R0/p) = 1`. ∎ (The formula is well defined: `(−1/p)₄ = 1`, and `d` is the
squarefree representative.)

**MUST 3 (the statement of Law Q_k).** Replace the sentence "Law Q_k (tier D): every point of `W_k` has e- and f-classes
`e, f` with `(e/p) = (f/p) = 1` for `p | k` and `Π_{p|k}(2e/p)₄ = Π_{p|k}(2f/p)₄ = +1`" by:
> **Law Q_k (tier D).** Every point of `W_k` (any admissible `k`, any fibre) has classes `e, f` with `p ∤ ef` and
> `(e/p) = (f/p) = 1` for every `p | k`, `(k/q) = 1` for every odd prime `q | e` with `q ∤ s1s2` (resp. `q | f`,
> `q ∤ t1t2`), and `Π_{p|k}(2e/p)₄ = Π_{p|k}(2f/p)₄ = +1`, i.e. `Π(e/p)₄ = Π(f/p)₄ = Π(2/p)₄`. The first three
> conditions are local (they are `A ∈ Sel²`); only the last is global (Theorem C4_d).

**SHOULD 1 (the label "zero-slack class 1").** In VERDICT 3 and X6/X7 replace "(so `W_k`'s zero-slack class 1 is closed
uniformly for these `k`)" and "This closes the zero-slack class 1 of `W_k` (wildD's analogue of W's degenerate classes,
the class of the Lemma-P phantom points)" by: "This closes, uniformly in `τ`, every class with `e = 1` or `f = 1`; these
include the phantom class, which in the literal normalisation is `(e, f) = (ab, 1)` (or `(abk, 1)`) and is closed
through `f = 1` (the swap)." The same mislabel ("class 1 = (1, 1) = the class of the Lemma-P point") is in wildD and is
repeated in C4K; it does not affect C4 or 108-f^k as stated (both are about literal classes), but C4's e-side route
does not apply to the phantom class.

**SHOULD 2 (unit case).** Replace "the unit case `e ∈ i·ℚ*` is not treated" by: "the unit case is vacuous: a corner with
`N(Zj) ∈ ℚ*²` lies in `ℚ*·ℚ(i)*²` (Hilbert 90: `Z = c·β²/N(β)` with `c² = N(Z)`, `β = c + Z`), and
`i = (1 + i)²/2 ≡ 2 (mod ℚ(i)*²)`, so every class is rational and `e ∈ i·ℚ*` is the rational class `2e`."

**SHOULD 3 (shared primes).** Replace "classes `d` sharing a prime with `k` were not tested" by: "classes sharing a prime
with `k` are empty on every `W_k`, whatever the sign (Theorem C4_d (i): `δ(R) = A ∉ Sel²`); this is a local fact."

**SHOULD 4 (the swap is load-bearing).** Replace "the swap on `W_k` is the formal symbol swap `T ↔ ζ` of W's identity
with the same `π` on both sides (not re-checked)" by: "the swap is formal: with `T = s1 + is2 = πτ²/g` and
`S = t1 + it2 = πσ²/h`, `Z1 = s1S + s2S̄ ↔ Z3 = t1T + t2T̄` and `Z2 ↔ Z4` under `s ↔ t`, and C4 needs only `t1, t2`
coprime with `t1² + t2² = k(N(σ)/h)²` (`t1t2 ≠ 0` because `k` is not a square). The swap carries the phantom class."

**SHOULD 5 (logic, for the write-up).** State the deduction in its elementary form: `R` lifts to a rational point of
`C_A`; taking that point at every place, Hilbert reciprocity makes Cassels' product 1 (Cassels: each local factor is
independent of the local point); C4 says it is −1. No Selmer dimension, rank, Sha finiteness or projection formula is
needed. `R = O`, `R ∈ 2E(ℚ)` and `R` torsion are impossible on `W_k` (the identity forces `δ(R) = A`, and
`A ∉ δ(E[2])`); on W (`k = 1`) the degenerate points do give `R = O` or `δ(R) = 1` (control, 24/24).

**SHOULD 6 (prior art).** Add: "The trace step is standard (the Kummer map commutes with corestriction; field change
for the Cassels–Tate pairing: arXiv:2206.13403). C4+ was not found in two searches (Wang 1511.03810, Wang–Zhang
2303.05058, the quartic-symbol literature on `y² = x(x² − k²)`, e.g. math/0202311); the twisting framework of Smith
and Morgan–Paterson (arXiv:2011.04374) was not read. No novelty claimed."

## Checks (own code, `<workspace>/conductor/next/rev_trace/`, `python3 -I`, PARI 2.17.4 via cypari2, sympy)

- `t1_sym.py`: every identity of the trace argument, exactly, for the four units, a general `π′` (any Gaussian of norm
  `k`, not only `π`) and any rational scaling `h`: `Z1Z2 = T̄²(S1²W⁴ − s2²)`; `Q` on `Y² = X³ − (dS1s2ρ)²X`;
  `ρ = kλ²`, `λ = uπ′/k`; `X′ ∓ m = dS1Z_{2,1}/(T̄λ²)`; `N(T) = kN(σ)²/h²`; `N(ρ) = 1`. Hence
  `cor δ_K(Q) = (1, kN(Z2), kN(Z1))`.
- `t2_planted.py`: end to end with PARI's group law over `ℚ(i)` (point built from `σ`, `R = Q + Q̄`, Kummer class of `R`
  on `E_m(ℚ)`): **38/38** match the prediction, signs included (12 pairs `(π′, σ)`, 9 values of `k`, `s1, s2` free, both
  "`N(Z1)`, `N(Z2)` squares" and "only the product a square", so classes `(1, kc, kc)` with `c ≠ 1` too).
- `t6_Wcontrol.py`: W's degenerate points give `R = O` or `δ(R) = 1` (24/24). `t9_phantom_trace.py`: the phantom points,
  traced from `ℚ(i, √k)` to `ℚ(√k)`, give `R = O` or a trivial class (8/8), as `k ∈ ℚ(√k)*²` requires.
- `t5_phantom.py`: literal classes of the phantom points `(ab, 1)` (4 fibres, both kinds). `t8_abquartic.py`:
  `Π(2ab/p)₄ = +1` on 12,231/12,231 fibres.
- `t7_cassels.py` (own Cassels formula for the pair; places `p | k` at two local points each, every odd `q < 60` and
  every `q | mR0R1R3` with `(k/q) = −1`): **16,052/16,052** random `(k, τ, d)` give `⟨A, B⟩ = Π(2d/p)₄` (k with 1–4
  primes; 11,605 in one run, 10,670 of them with `d ≠ 1`); no non-trivial factor off `k`; the two local points agree.
- `t4_c4pari.py`, `t4b_c4pari_dne1.py`, `agg_t4.py` (PARI `ellrank` with its Cassels–Tate step; independent of every
  Cassels-formula implementation): **3,561** random `(k, τ, d)` (1,424 with `d ≠ 1`), **0 violations** of: (a) `ε = Π(2d/p)₄ = −1` ⇒ PARI's `s` (rank of the Cassels–Tate pairing on `Sel²`) `≥ 2`: 1,786/1,786; (b) minimal Selmer (`dim Sel² = 4`, so `Sel²/E[2] = K` and `s` determines `⟨A, B⟩`): `s = 1 − ε` on **788/788** (393 with −1, 395 with +1, 320 with `d ≠ 1`); (c) `ε = −1`: `A`, `B`, `AB` in the image of the found 2-saturated points + `E[2]` on **0 of 213** fibres with points (35 of rank ≥ 2). Power of (c): with `ε = +1`, `A` is in the image on 159 of 308.
- `t3_twocorner.py`: the trace needs only the corners `N(Z1), N(Z2)`, so C4+/Law Q_k predict the same for the larger
  surface "two corners squares"; no point with `|τ| ≤ 20`, `|σ| ≤ 40` for `k = 17, 41, 97, 113` (vacuous).

## Proposed LEDGER wording (tier D)

"**Theorem C4+ and Law Q_k (surface W)** (corner-law twists `W_k`: the trace argument). Let `k > 1` be squarefree with
every prime factor ≡ 1 mod 8. (Trace identity.) If `(τ, σ)` is a point of `W_k` (`s1 + is2 = πτ²/g`,
`t1 + it2 = πσ²/h` coprime, the four corners `N(Zj)` nonzero squares) and `Z1Z2 ∈ e·ℚ(i)*²` (every corner class is
rational: Hilbert 90 and `i ≡ 2 mod ℚ(i)*²`), the point `Q` of Theorem 1(d)^k on `E_m`, `m = e·s1s2·k`, satisfies
`δ(Q + Q̄) = (1, k, k)` exactly. (Theorem C4_d.) For squarefree `e` with `p ∤ e`, `(e/p) = 1` (`p | k`) and `(k/q) = 1`
(odd `q | e`, `q ∤ s1s2`), `(1, k, k), (k, k, 1) ∈ Sel²(E_m)` and `⟨(1,k,k), (k,k,1)⟩_CT = Π_{p|k}(2e/p)₄`; otherwise
`(1, k, k) ∉ Sel²`. (Law Q_k.) Hence every point of `W_k` has classes `e, f` with `p ∤ ef`, `(e/p) = (f/p) = 1`, the
condition at odd `q | e` (resp. `f`), and `Π_{p|k}(2e/p)₄ = Π_{p|k}(2f/p)₄ = +1` (for `f`: the same with `(t1, t2)`, by
the swap `τ ↔ σ`). (C4+.) If `Π_{p|k}(2/p)₄ = −1`, no point of `W_k` has `e = 1` or `f = 1`, on any fibre, with no rank
or Selmer hypothesis; this includes the class of the Lemma-P points (literal `(e, f) = (ab, 1)`) through `f = 1`. It
does not empty any `W_k` and excludes no magic square by itself. Inputs: Theorem C4 (row above) and its proof with
`s1s2 → e·s1s2`; Theorem 1(d)^k's map; Cassels' formula with local independence (tier E); the swap. Checked: the trace
identities exactly (sympy) and end to end on 38 planted points; `⟨A, B⟩ = Π(2e/p)₄` on 1,360 (GAPMAP, C4K's code) and
16,052 (rev_trace, own code) random `(k, τ, e)`; PARI `ellrank` (Cassels–Tate step) consistent on 3,561 fibres,
determining `⟨A, B⟩` exactly on the minimal-Selmer ones | D (AI-written proofs resting on C4 and Cassels' formula;
sympy; PARI) | `next/gapmap/` (`x6_c4plus_check.py`, `x7_c4d.py`, `x7b_c4d_shared.py`); review code `next/rev_trace/` |
the written proofs, read only by AI models; Theorem C4; Cassels' formula (tier E) | rev_trace: holds (no FATAL; MUST 1–3
applied: the 'observation on C4' withdrawn, Theorem C4_d written, Law Q_k stated exactly; the phantom class is literal
`(ab, 1)` and closes through `f = 1`) |"

## Log
- 16:59–17:00 read gapmap.md (X6/X7), c4_and_108fk.md, wildD.md, rev_c4k.md (head), LEDGER rows W, W_k, C4, 1(d)^k.
- 17:00–17:12 **Trace identity re-derived (own sympy, `t1_sym.py`): exact, for all four units, any π′ of norm k, any
  rational scaling h.** Z1Z2 = T̄²(S1²W⁴ − s2²); Q = (dS1²W², d²S1²Wy) on Y² = X³ − (dS1s2ρ)²X; ρ = kλ², λ = uπ′/k;
  X′ − m = dS1Z2/(T̄λ²), X′ + m = dS1Z1/(T̄λ²); so cor δ_K(Q) = (1, k·N(Z2), k·N(Z1)). **End-to-end planted test
  (`t2_planted.py`, PARI group law over ℚ(i)): 38/38** points (12 choices of π′, σ, 9 values of k, s1, s2 free, both
  "N(Z1), N(Z2) squares" and "only the product a square"): δ(Q + Q̄) equals the prediction, signs included.
  Two-corner falsifier (`t3_twocorner.py`): the trace needs only N(Z1), N(Z2) squares; no such (τ, σ) with
  |τ| ≤ 20, |σ| ≤ 40 for k = 17, 41, 97, 113 (vacuous).
- 17:12–17:27 **PARI falsifiers of C4 and Law Q_k (`t4_c4pari.py`, own code; PARI `ellrank` incl. its Cassels–Tate
  step, independent of C4K's `ct.py`):** seeds 1–2, 399 random (k, τ, d) (k with 1–3 primes ≡ 1 mod 8, |γ| ≤ 90,
  d = 1 or random squarefree with (d/p) = 1, (k/q) = 1): **0 violations** of (a) ε = −1 ⇒ PARI's s ≥ 2,
  (b) dim Sel² = 4 ⇒ s = 1 − ε (both halves), (c) ε = −1 ⇒ A, B, AB not in δ(found points + E[2]). Power of (c):
  with ε = +1, A IS in δ(E(ℚ)) on 5 of the 7 seed-1 fibres where points were found.
- **Control on W** (`t6_Wcontrol.py`): the degenerate points σ ∈ {1, i, 1 ± i} give R = O or δ(R) = 1 (24/24), as
  k = 1 requires; on W_k, R = O is impossible because the identity forces δ(R) = A ≠ 1 (no loophole).
- **Phantom points (`t5_phantom.py`, exact over ℚ(i, √k), 4 fibres, k = 17, 41, 977):** the Lemma-P points
  (π σ² real or imaginary) have LITERAL classes (e, f) = (ab, 1) mod ℚ(i, √k)*² (e ∈ {ab, abk} over ℚ(i)), exactly
  like W's degenerate class κ0 = (ab, 1). So the zero-slack (phantom) class is closed by C4+'s **f = 1** half (the
  swap), not by its e = 1 half; "class 1 = (1, 1) = the class of the Lemma-P points" (wildD, gapmap) is a mislabel
  in the literal normalisation Z1Z2 ∈ e·ℚ(i)*² used by the trace argument and by Theorem 1(d)^k.
- 17:27–17:35 **Own Cassels-formula evaluator for the pair (A, B) (`t7_cassels.py`; PARI only for qfsolve, p-adic
  square roots and Hilbert symbols; convention as fixed by rev_c4k):** 16,052 random (k, τ, d) (k with 1–4 primes
  ≡ 1 mod 8, |γ| up to 1000, d squarefree with the Sel² conditions; 11,605 in seed 3 of which 10,670 with d ≠ 1):
  **⟨A, B⟩ = ∏_{p|k}(2d/p)₄ on all, 0 mismatches**; every factor at a q ∤ k (all odd q < 60 and all q | mR0R1R3 with
  (k/q) = −1) trivial; at each p | k two different local points (x = 0 and x = (pj)²) give the same factor.
  (Places q ≥ 60 not dividing 2kmR0R1R3 rest on C4's Hasse step, as in C4.)
- Law Q_k's pairing formula: written proof below (C4's proof with s1s2 → d·s1s2; the extra factor is (d/p)₄ from
  (√(d s1 s2)/p)); hypotheses on d are exactly A ∈ Sel², and when they fail A ∉ Sel² (so the class is empty).
- 17:40 PARI falsifiers, interim aggregate (`agg_t4.py`, seeds 1–6): 1,372 tests (372 with d ≠ 1), 0 violations:
  (a) ε = −1 ⇒ s ≥ 2 on 698/698; (b) minimal Selmer (dim Sel² = 4): PARI's s = 1 − ε on 300/300 (156 with −1, 144
  with +1; 86 with d ≠ 1) — a direct, C4K-independent determination of ⟨A, B⟩ there; (c) ε = −1: A, B, AB in the image
  of the found points on 0 of 83 fibres with points (13 of rank ≥ 2); power: ε = +1, A in the image on 42 of 100.
- `t8_abquartic.py`: ∏_{p|k}(2ab/p)₄ = +1 on 12,231/12,231 random W_k fibres (argued: ab ≡ −2s2² mod p, (s2/k) = 1):
  the phantom e-class ab always passes Law Q_k; the phantom class (ab, 1) dies only through f = 1, i.e. only for sign −1.
- 17:42 **Edge case: the phantom points (`t9_phantom_trace.py`, exact over F = ℚ(i, √k), k = 17, 41, 113, 977):** the
  trace from F to L = ℚ(√k) of their e-side point is O (t1 = 0 phantoms) or an L-point with x, x ∓ m squares (t2 = 0
  phantoms) — the exact analogue of W's degenerate points (t6), as required since k ∈ L*² makes A trivial over L.
- 17:47 **The other two Lemma-P points (`t5b_phantom2k.py`, exact over ℚ(i, √2k)):** literal classes
  (e, f) = (2, 2s1s2) (with e ~ k, f ~ ks1s2 there; over ℚ(i) those halves are empty by the local clause p ∤ ef).
  Law Q_k on them (`t8_abquartic.py`, 12,231/12,231): e = 2 always passes (consistent with wildD's forced point P2 on
  E_core(2s1s2k), whose Kummer class IS A); f = 2s1s2 gives ∏_{p|k}(4s1s2/p)₄ = ∏_{p|k}(−1)^{(p−1)/8}. So the second
  phantom class is closed (via the swap) exactly when ∏(−1)^{(p−1)/8} = −1 (e.g. k = 41, 73, 89), the first exactly
  when ∏(2/p)₄ = −1 (e.g. 17, 41, 97, 977); k = 41 closes both, k = 113 neither.
- 17:54–17:59 d ≠ 1 PARI batch (`t4b_c4pari_dne1.py`, 611 tests, 0 violations); final aggregate as in Checks; verdict written.
