# Report z20

Written by an AI model (z20), not read by a person.

Started: Sat Nov 28 05:08:36 UTC 2026

Scope: note4/, explore_rev/, fisher2017_check/ (research-pairing round 6).

## Part 1: note4/ (PAIRING_FORMULA_4.md, CHANGES.md, h2_check.py, prior_art_curves.py)

### 1.1 Reruns (05:15-05:30 UTC)
- `h2_check.py` read first: it loads `explore3/cassels.py`, `explore3/sel.py`, `note2/closed_formula.py`,
  `note2/isogeny_part.py` by path; `cassels.py` inserts `/tmp/t10` and `sel.py` inserts `/tmp/mix` into sys.path while
  they execute, but the only import after the insertion is `from cassels import *` (satisfied from sys.modules), and
  `_load` restores sys.path after each module. None of /tmp/t10, /tmp/mix, /tmp/rn, /tmp/z12 exists here (checked).
  Run from the repository root with `python3 -I`: **2.3 s, output identical to `h2_check.txt`** (both PARI banner
  lines included). Holds.
- `experiments/referee_z13/h2_rerun_z13.py` (rank_second against z13's own formula): 11 s here, output identical to
  `h2_rerun_z13.txt`; the five lines have the same counts as `h2_check.txt` (32/32, 64, 64, 256, 512; Theta 16, 16,
  16, 16, 256; S' = {b_r = 1} on 5 of 5). Holds.
- Forgery: a copy of `closed_formula.py` with the odd-prime condition `C ≡ −A` replaced by `C ≡ A`, loaded by a copy of
  `h2_check.py`: every line flips to `as expected: False`, last line `# DIFFERS`. The check has teeth.
- `prior_art_curves.py`: under 1 s, output identical to `prior_art_curves.txt`.
- [nit] `h2_check.py:7` says "about 10 s"; NOTES.md says 3 s; measured 2.3 s. `h2_check.py:21` says entries "not inside
  the repository or the Python installation" are removed; the code restores the list saved before loading (same
  effect here, different statement).

### 1.2 My own implementation (written from the note's text; no bundle code imported): `z20/z20_pairing.py`
Sel² from local images found by random points; Cassels' formula (1) evaluated directly at two random local points per
place (they must agree, T2), real place included; formula (2), S′, Θ from the text.
- The five curves of `h2_check.py`: exactly the same counts (32/32 outside H2, 64, 64, 256, 512; Θ 16, 16, 16, 16,
  256; S′ = {b_r = 1} on 5 of 5); the disagreements at E_LU (725,497) include z13's example a = (1,1,1),
  b = (5365, 435).
- 66 new curves (seed 20261128; `z20/drive_indep.py`, `z20/indep.jsonl`; 19 s): 60 within H2 (30 random ratios
  m ≤ 2000 and 20 with 2000 < m ≤ 20000, both curves each; 10 with A odd and v₂(C ∓ A) = 5 exactly), 66 distinct
  (A, C); A odd on 35. **Formula (2) = direct (1) on 23,152 of 23,152 pairs (a over all (1,δ,δ) ∈ Sel², b over all
  of Sel²), 0 undecided; S′ = {b_r = 1} on 60 of 60; Θ = (1) on 10,884 of 10,884.** Outside H2 (6 controls): (2)
  wrong on exactly half of the pairs on every curve (1,172 of 2,344), S′ and Θ still right on all 6 (1,140 pairs),
  as z13 found. This covers the derivation of section 3 (every local term) but not T1 itself: my (1) uses the note's
  assignment of forms to components, which z12/z13 matched with `rank_second`.

### 1.3 The proofs of sections 3 and 4, line by line: **hold** (given T1-T4)
Lemma 1 (both branches, H2 giving v₂(B²) ≥ 6), Lemma 2(a) (four cases), 2(b) (five valuations plus u = ±A, ±C), (i),
(ii), the real place, (iii), (iv) (thresholds and the mod-16 step), (v) (pencil with singular members at
[1:−1], [C²:−A²], [0:1], [1:0]; four exclusions), assembly, Proposition (both inclusions), (3), bilinearity: each step
redone by hand; no error. Gaps of exposition only:
- [fix] PAIRING_FORMULA_4.md:120 "`√` is either square root in ℚ_v" has no reason. Replacement: "`√` is either square
  root in ℚ_v: the two choices change `T_v` by `(−1, b_r)_v`, which is 1 because `(1, −1, −1)` (the image of `T_r`)
  and `b` both lie in the local image at `v`, which is isotropic for `∏_j (·,·)_v` (the local cup product)."
- [fix] PAIRING_FORMULA_4.md:88-89: `l_u`, `l_v`, `l_w` and `T_1`, `T_2` are never defined (they are z13's notation;
  `u` is also a coordinate). Replacement: "the quotient `l_r/l_*` has divisor class `T_m`, not `T_r`, and FSS's
  triple `(f_r, f_m, f_*)` is `(l_m l_*, l_r l_*, l_r l_m)` modulo squares" and then "`(l_r, l_m, l_*)` times the
  common factor `g = l_r l_m l_*`". (I checked the class: the pull-back of `l_j` has divisor `2(R_j) + 2(T_j − R_j)`,
  so `l_j/l_k` has class `T_j + T_k`, the third point.)
- [nit] :216 "`u² = δu_m²` with `u, u_m` not both 0": add "(if `u = u_m = 0` the second equation gives `u_* = 0`)".
- [nit] :114, :228 "`v | AC`, and `v = 2` if `A` is even": when `A` is even, 2 already divides `AC`; the clause is
  redundant (harmless).
- [nit] :188 for `p = 2` the case label "(iii) `C ≡ A`" means "`C ≢ −A (mod 8)`"; say so.
- [fix] :247-250 and §9: "`S′` is the image of the isogeny Selmer group" is z13's check, "not written out". It takes
  five lines; replacement text in 1.7 below. "`Θ` is Fisher's `Θ_1`": right, and the citation of Theorem 2.1 is
  right (Theorem 2.1(i): for odd `m`, alternating `Θ_m` on `S_m × S_m` with kernel `S_{m+1}`; its proof in Sect. 3
  defines `Θ_m(ξ, η) = ⟨ξ_1, η⟩` through lifts; read by me in the arXiv PDF, Part 3). The note should still say that
  `Θ` is the Cassels–Tate pairing restricted to `ι(S^(φ)(E/ℚ)) × ι(S^(φ)(E/ℚ))`. [Corrected at 05:33 UTC: an earlier
  version of this bullet, written before I had read the paper, named Theorem 3.1; that was wrong.]

### 1.4 Numbers in the note against committed outputs: all hold
2,064 + 1,904; 323 of 3,912; 34 of 156; 795 of 1,367 and 765 of 992; "the only one of the six locally constant":
`referee_z12/conv_part.txt` has `nonconst` rows for all five other assignments and none for `id` (holds; z12's text
names only two). 388,216; 194,504 / 193,576 / 16,296; 362 / 336; 168 / 86; 96,632 / 96,216; 3,188 of 6,376; 69,304,
35,096, 1,780 + 784, 316; 146 + 133; 29,484 + 11,928; 90 = 24 + 66; 154 = 109 + 45; 172/30/132 and 86/48/182
(`note2/shape.txt`, which does have the fourth example line `(1323, 803, '08', [1, -2409], …)`); 28,918; 8,476
(`referee_z12/zlocal.txt`: 6,828 + 1,648, and z12's text says 9,412, as the note says); radical table (482/636/323/
57/2; 494/686/270/46/4; 0/94/207/82/17; 194/179/26/1/0) = `note2/radical.txt`. 896 = 64 + 64 + 256 + 512.

### 1.5 Every finding of z12, z13 (first review and the revision-3 follow-up) against revision 4
| finding | status in revision 4 |
|---|---|
| z12-2 repetitions | applied (§5 gives distinct counts; the first note's kill-line counts are no longer quoted) |
| z12-3 real place / A > 0 | applied (§1.1 positive integers, `C > A`; real place in §3) |
| z12-4 gcd = 1 | applied (§1.1, with z12's 34 of 156) |
| z12-6 assignment forced | applied (T1; "the only one of the six locally constant" holds by `referee_z12/conv_part.txt`) |
| z12-9 literature: 2303.05059 | applied (§8, both 2303.05058 and 2303.05059, described correctly) |
| z12-9 literature: Naskręcki arXiv:1210.6933 | **dropped** [fix]: revision 4 never mentions it, yet its family `y² = x(x − a²)(x − b²)` (legs `a, b`; Acta Arith. 160 (2013), DOI 10.4064/aa160-2-5 by the arXiv page) is exactly the twist by −1 of Halbeisen–Hungerbühler's `Γ_{a,b}`, so it belongs in §8 next to them |
| z12-10 mixed-curve hedge | applied (§7) |
| z13-1 good primes | applied ((v), no bound on p) |
| z13-2 squarefree δ | applied (§1.1 bold, with the 7² example) |
| z13-3 threshold (iv) | applied |
| z13-4 H2 necessary | applied (§1.2) |
| z13-5 §4 counts, "ct08 stored values", E_LU tuple rows skipped | applied (§5 items 3, 4) — was unapplied in revision 3 |
| z13-6 `shape.txt` | applied: the committed `note2/shape.txt` has the fourth line (checked); "b_r = 1" in the text |
| z13-7 corollary, not "candidate answer"; rank 0 does not remove a torsion class | applied (§6 first item) |
| z13-8 pilot exceptions | moot (the paragraph is gone) |
| z13-9 Fermat line; S′-membership step; (2/p) times quartic symbol | applied (§6 items 3, 4) — the S′ step was unapplied in revision 3. The added sentence quotes z16's law correctly; I re-derived it: for opposite parity, `2mn ∈ S′` iff no prime `≡ 5 (mod 8)` divides `m² − n²` (at `p | m² + n²`, `(2/p)(i/p) = 1` always; at `p | m ∓ n`, one of `(±2/p)` is 1 unless `p ≡ 5 mod 8`), with no use of H2; H2 enters only through `S′ = {b_r = 1}` |
| z13-10 Fisher 2017 full reference; 2-adic entries | applied (§4 remarks) |
| z13-11 tier, T1 to a numbered statement | partly: FSS §3 and Theorem 5.2; Cassels 1998 still unopened (said in §1.3, §9, CHANGES C) |
| z13-R3 (4) h2_check runnable | applied (runs, 2.3 s) |
| z13-R3 (5) false sentence; cyclic cubic | applied (T1 rewritten) — but with undefined `l_u, l_v, l_w` (1.3 above) |
| z13-R3 (6) E(ℚ) note; EXPLORATION_4 pointer | applied (parenthesis in §6; pointer removed) |
| z13-R3 prior art: 2303.05058 sentence; heading credit | applied (§8, CHANGES 3, 10) |
| z13-R3 header "not reviewed" | applied (header names z12, z13 and says revision 4 is unreviewed) |
No finding of z12 or z13 is contradicted by a later sentence of revision 4.

### 1.6 Prior art (§8) — checked
- Halbeisen–Hungerbühler, arXiv:2101.08163 (abstract page): Γ_{a,b} with torsion Z/2 × Z/4, positive rank iff
  double-pythapotent; every curve with torsion Z/2 × Z/8 is some Γ_{a²,b²}: as the note says. Journal JNT 233 (2022)
  467–480 confirmed from the authors' published PDF (search result). The theorem numbers "Theorem 8", "Theorem 2"
  I did not check.
- Halbeisen–Hungerbühler–Shamsi Zargar, arXiv:2405.12989 v1 (24 Apr 2024): curve
  `Γ_{a^h,b^h}: y² = x³ + (a^{2h} + b^{2h})x² + a^{2h}b^{2h}x` (HTML text), torsion Z/2 × Z/4 for h ≠ 2; no Selmer
  groups, descent or Cassels–Tate pairing: as the note says. [fix] The journal is now confirmed: **Indag. Math. (N.S.)
  36 (2025) 903–911, doi:10.1016/j.indag.2024.09.011** (the authors' published PDF on math.ch, found by search; the
  arXiv page lists no journal). Replace "the brief gives Indag. Math. 36 (2025), the arXiv page lists no journal" by
  that reference.
- "Part II": **not found** by me either. Searches (WebSearch, 28 Nov 2026): `Halbeisen Hungerbühler Shamsi Zargar
  "pythagorean pairs" II`; `"Pairing powers of pythagorean pairs" Indagationes Mathematicae`; `pythapotent pairs
  elliptic curves 2026 arXiv Halbeisen`; and N. Hungerbühler's publication list (math.ch, 2024–2026 and forthcoming,
  read through a fetch tool): no further paper on Pythagorean pairs and nothing called part II; the nearest 2026 item
  of the three authors is "Integer triangles with a rational ratio of circumcircle radius to excircle radius" (Indag.
  Math., online first), not on this family. The arXiv author listing was not tried. Status: not found, not excluded.
- The exact relation, verified symbolically (`z20/z20_prior_art.py`, sympy): for `y² = x(x − r)(x − s)` the quotient
  by `(0,0)` is `Y² = X(X² + 2(r + s)X + (r − s)²) = X(X + (√s − √r)²)(X + (√s + √r)²)` when `r = A², s = C²`; so
  `E_08/⟨(0,0)⟩ = X(X + (C − A)²)(X + (C + A)²)`, which is `X(X + n⁴)(X + m⁴)` after `X → 4X` (opposite parity) and
  on the nose (both odd); `E_LU/⟨(0,0)⟩ = X(X + (m − n)⁴)(X + (m + n)⁴)` (scale 1, resp. 1/4). **Holds, for every
  ratio and both parities** (the note says "algebra by hand ... not run" for E_LU: now run). It is HH's `Γ_{m²,n²}`
  exactly when `(m, n)` is a Pythagorean pair (square type), and `Γ_{(m−n)²,(m+n)²}` exactly at twice-square type.
  Also `E_LU ≅ E_08^{(−1)}` (identity checked). So `E_LU` is formally `Γ_{A,C}` (leg and hypotenuse; `A² + C²` is never
  a square since `x⁴ + y⁴ = 2z²` has only trivial solutions), which is the cleanest way to say why HH do not cover it.
- The 160 comparisons redone with my own `a_p` (Legendre sums, numpy, no PARI `ellap`): all 120 + 40 separated (first
  good prime with different `a_p²`); plus 40 random coprime ratios `m ≤ 3000` (480 comparisons) and 3 more
  square-type ratios (40,9), (35,12), (60,11) (24): **all 160 + 504 separated** (largest prime needed 79); the census curve has the same `a_p` as `E_08` at the
  first 200 good primes at 8 of 8 square-type ratios (consistent with the isogeny). The test is valid (one good prime
  with `a_p(X)² ≠ a_p(Y)²` excludes isogeny with every quadratic twist). **But it is a statement at the ratios
  tested, not for all ratios.** [fix] ROUND6_NOTES §4 line "not isogenous to E_08, E_LU or E±, even up to quadratic
  twist (160 comparisons)" drops that qualifier. Replacement: "at each of the 10 (resp. 5 square-type) ratios tested,
  none of `Γ_{A,B}`, `Γ_{A²,B²}`, `Γ_{A³,B³}` (resp. `Γ_{m,n}`, `Γ_{m³,n³}`) is isogenous to `E_08`, `E_LU`, `E⁺`, `E⁻`
  or to a quadratic twist of one of them (160 comparisons, each by one good prime with different `a_p²`; review z20:
  the 160 redone with its own point counts, and 504 more at 43 further ratios, all separated); no statement for other ratios."
- [fix] §8 on Z. Wang, arXiv:1703.05909: "under certain conditions not stated in the abstract". The full text (read by
  me through a fetch tool, not line by line) assumes `a² + b² = 2c²` (primitive) and `dim Sel² = 2` (Theorems 1, 2;
  section 3 further `a + b = 2c`), defines Cassels' pairing on the "pure" Selmer group `Sel²/E(ℚ)[2]` with tangent
  forms at points of the three conics, and evaluates it by Hilbert symbols for particular classes (not for `(1, d, d)`
  in general); it quotes "Cassels [11] Lemma 7.2" for the triviality at good odd primes. Replacement for the Wang
  sentence: "**Z. Wang, arXiv:1703.05909** (*Non-trivial Shafarevich–Tate groups of elliptic curves*): quadratic twists
  of `y² = x(x − a²)(x + b²)` with `a² + b² = 2c²` and `dim Sel² = 2`; Cassels' pairing is evaluated by Hilbert
  symbols for particular classes, with the local term at good odd primes trivial by Cassels 1998, Lemma 7.2 (as Wang
  cites it; not checked here). The sibling family, as for Wang–Zhang." The Cassels 1998 Lemma 7.2 pointer is the first
  numbered statement for the good-prime step that anyone in this project has seen; worth adding to T2/T4 as "reported".
- Other relevant items seen while searching (not opened beyond the search snippet; listed so the novelty statement
  is not narrower than the search): Shukla–Stoll arXiv:2302.01640 (explicit Cassels–Tate pairing on Sel², a new proof
  of Cassels = CTP: a second source for T3); arXiv:2609.23419 (*Higher reciprocity, Cassels pairings, and Selmer towers
  for the 3/5 congruent number problem*, 2026: explicit Cassels pairings by additive Hilbert symbols on twists with
  full 2-torsion). Neither treats this family as far as the snippets show.

### 1.7 Could a number theorist referee PAIRING_FORMULA_4.md as is? Not quite. What is missing
1. **Numbered sources for T1, T2, T4.** T1 rests on z13's reading of FSS §3 (a section, not a statement) and T2 on
   "Cassels 1998, as used in FSS §3"; nobody has opened Cassels 1998. A referee will ask for the statement numbers
   (Wang, arXiv:1703.05909, cites "Cassels [11] Lemma 7.2" for the good-prime triviality: a lead) and would accept
   Shukla–Stoll (arXiv:2302.01640) as a second source for T3.
2. The sign of `√δ` (1.3 above) and the definition of `l_u, l_v, l_w` (1.3).
3. The identification of `S′` with `ι(S^(φ)(E/ℚ))` written out, and `Θ` = Fisher's `Θ_1` with the right theorem
   number (text below).
4. A short statement of what is classical: the description of a 2-isogeny Selmer group of `y² = x(x² + ax + b)` by
   Legendre conditions is textbook (the `S′` part has no novelty at all); only formula (2) for `b_r ≠ 1` and the
   closed form of `Θ` for this family are specific. The novelty paragraph should say this.
5. The tests (§5) and observations (§6, §7) belong in an appendix; a referee needs one command that reruns §5 item
   2 (there is one: `h2_check.py`, 3 s) and a pointer for item 1 (z13's 25-minute run; `rerun_z13.py` 89 s).
6. [nit] §1.1 :44 "For coprime integers `m > n > 0`, not both odd:" contradicts :46 "If `m, n` are both odd, the
   triple is divided by 2"; replace by "For coprime integers `m > n > 0`:". §1.2 :58 "For `E_08` and `E_LU`, H2 holds
   exactly when `4 | mn` or `m ≡ ±n (mod 8)`" is true for the pair, false for each curve (E_08 alone: `4 | mn` or
   both odd; E_LU alone: opposite parity or `m ≡ ±n (mod 8)`; e.g. (725,497): H2 on E_08, not on E_LU). Replacement:
   "H2 holds on `E_08` iff `4 | mn` or `m, n` are both odd, and on `E_LU` iff `m, n` have opposite parity or
   `m ≡ ±n (mod 8)`; on both curves of a ratio iff `4 | mn` or `m ≡ ±n (mod 8)`, that is, when the ratio has a
   2-adic point."
No new mathematical error found in revision 4.

Replacement text for §4, first remark (PAIRING_FORMULA_4.md:247-250):
> - `S′` is the image of the Selmer group of the 2-isogeny `φ: E → E/⟨T_r⟩`. Proof: `E[φ] = ⟨T_r⟩`, and the
>   inclusion `ι: E[φ] → E[2]` induces `β ↦ (1, β, β)` on `H¹` (the Weil pairing of `T_r` with `T_r, T_m, T_*` is
>   `1, −1, −1`); `ι_*` is injective because `E[2](ℚ) → E′[φ̂](ℚ)` is onto. Since `[2] = φ̂∘φ`, the Kummer maps
>   satisfy `ι_*∘δ_φ = δ_2∘φ̂` locally and globally, and `ι_*(β) ∈ δ_2(E(ℚ_v))` implies `β ∈ δ_φ(E′(ℚ_v))` (if
>   `ι_*β = δ_2(Q)` then `δ_φ̂(Q) = φ_*ι_*β = 0`, so `Q = φ̂(P)` and `ι_*δ_φ(P) = ι_*β`). Hence
>   `{b ∈ Sel² : b_r = 1} = ι_*(S^(φ)(E/ℚ))`. `Θ` is the Cassels–Tate pairing on `ι_*(S^(φ)) × ι_*(S^(φ))`, which is
>   Fisher's `Θ_1` on `S_1 × S_1 = S^(φ)(E/ℚ) × S^(φ)(E/ℚ)` (T. Fisher, Math. Comp. 86 (2017) 2493–2518,
>   arXiv:1509.03234, Theorem 2.1(i) with `m = 1`; its kernel is `S_2`).
(I wrote the proof; it is the argument z13 calls "my check". Theorem 2.1(i) as read by me in arXiv v1; Part 3.)

### 1.8 Verdicts, note4
- Formula (2), Lemmas 1–2, (i)–(v), Proposition (`S′`), (3): **hold, given T1–T4** (tier C is right; "proved" in
  NOTES.md is right only with "given T1–T4").
- `h2_check.py` and its comparison with z13's rerun: **holds** (identical output; same counts; detects a forged formula).
- CHANGES.md: **holds with gaps** (every item applied as described; the Naskręcki reference of z12 silently dropped;
  notation `l_u` undefined).
- Prior art §8: **holds with gaps** (`E_08/⟨(0,0)⟩ = Y² = X(X + m⁴)(X + n⁴)` holds at every ratio, and is `Γ_{m²,n²}` at
  square type; FSS "generalise the construction" unsupported (addendum); non-isogeny holds at
  the ratios tested only; Wang 2017's hypothesis misreported as unknown; HHSZ's journal now known; part II not found).
- Hypotheses up front: yes (primitive, coprime, `m > n`, squarefree, H2 with its necessity); one ambiguous H2 sentence.

## Part 2: explore_rev/ (corrected EXPLORATION_3, 4, 5; CHANGES.md; rank0.py)

### 2.1 rank0.py
- Read first (loads `explore3/cassels.py`, `sel.py` by path; same sys.path behaviour as h2_check; no writes, no
  network). Run from the repository root: **14.8 s here, output identical to `rank0.txt`, `# matches`.** [nit]
  NOTES.md says 7 s, the docstring 10 s. Its numbers equal `explore3/rank0.txt` (non-degenerate block) and
  `referee_z14/e3_rank0_rerun.txt` (square-type block at H = 3000: 24/26/40; 19/23/18/20), not the original 38.
- **Refusal tested by forgery** (copies in `z20/forge_rank0/`, the repository's modules underneath, one wrapper each):
  - engine returns `None` on the 50th pairing call: ratio (272,159) reported `undecided`, counts change, `# DIFFERS`. **Holds.**
  - engine returns `0` (not ±1): ratio reported `error`, `# DIFFERS`. **Holds.**
  - engine returns the wrong sign on calls 50-60 (a silent wrong value, not a failure): **not refused**; it fakes
    two extra bound-0 results ("bound 0 on the other curve" 34 → 36); only the hard-coded expected counts catch it.
    [note] inherent (no local-constancy check in `cassels.cassels`, one point per place); z14 matched these 150 +
    80 ratios with `rank_second`, so the committed numbers stand, but a run on new ratios has no such guard.
  - `primes_of` returns a partial factorisation (the timeout branch of `cassels.primes_of`, emulated once, with
    `CS.STATS['partial_factor']` incremented): here the ratio happened to become `undecided`, but nothing in
    `rank0.py` looks at `STATS['partial_factor']`, so a partial factorisation that drops a prime of the support could
    give a silently smaller Sel² and a faked bound 0. [fix] `explore_rev/rank0.py:136`, replace
    `ok = (bad1 == 0 and bad2 == 0 and s1 == ...` by
    `ok = (bad1 == 0 and bad2 == 0 and CS.STATS['partial_factor'] == 0 and s1 == ...` and print
    `CS.STATS['partial_factor']` (it is 0 on the committed run: checked).
  - `sel.local_image` raises if the local image is not found in full (read): such a ratio goes to `error`. Holds.

### 2.2 CHANGES.md against z14, z15, z16: every listed change is present in the corrected copies, with the
reviewers' numbers quoted correctly. I checked against the reviews and their committed outputs: 160 distinct curves;
1,183/1,009/244; 16,401; 558; V ⊂ N 134/134, V = N 0; seeds 11/12 = 57/160 curves, 370 + 529 diagonal; 747 + 13,413 and
902 + 15,736, 84/105 trivial; 863 (823, 169); 4,279 (1,266); 400/79/530; S4 = PSL2(Z/4), dihedral of order 8; j(E_08) = 0
at the zeros of W; 150/150 with rank_second; seed 6: 43/47/77, 40/37/41/32 (`review_z14.md`); 937/937; 7,980 decisions
at 174 ratios, 4,931/1,541; good prime 29; (14903,9696) E_LU rank 0, torsion 8, C = 5²·12644473; 217/119/88/10,
0.07/0.21, 10 of 486 / 0 of 554; 910 degenerate ratios, 1,068/752 (`referee_z15/z15_degenerate.txt`); height 39.75
(`z15_findpoint2.txt`: 39.7528…); 682/255/189; 4,514 of 13,003; 876/61; χ² 8.50 and 10.93, 2,550 vs 2,434
(`z15_rootno.txt`); 784 blocks of 196 ratios, 80/80 (`review_z15.md`, `review_z14.md`); 866 = 844 ∪ 318, 71, 619 → 211,
5,194 → 1,370, 1,710 = 6,904 − 5,194, 71 → 29, 688 → 186; 4,688 and 46,255; 3,000/3,000, 2,019/629/981, 316/316
(`review_z16.md`); Theorem B 454/454 on 148 curves of 37 ratios, 53 with −1, 1,852 skipped
(`referee_z14/mix_analyse.txt:22,28`). All hold.
- The three bold replacements the brief singled out are applied and right: EXPLORATION_3 §1 "only the second reading
  is defined" (now: no Rédei symbol is defined where the conic is insoluble); §4 "rank 0 or a large Ш" (now the
  two alternatives for an even bound ≥ 2 given finite Ш[2^∞]); EXPLORATION_4 §1 note (rank 0 of a pair curve
  describes 3 of 5 for certain), §2 heading and bold sentence (weak regularity, 3 independent instances);
  EXPLORATION_5 §1 "Redei form derived" withdrawn, §2 reframed, the "next step" withdrawn.
- Nothing new is wrong in the corrected copies that I could find. Gaps / [nit]s:
  - [fix] EXPLORATION_4_corrected §2 ("no tuple of another shape survives in this data") and EXPLORATION_5_corrected
    §3 ("none of another shape", "All 9 ratios … in the 484 classes") are now contradicted by the same round's
    `five_form_pairing/` (ROUND6 §2: (15409, 11440) keeps two four-form tuples, not of ghost shape, through all six
    old pairings, and passes both tier-A tests). Add after the bold paragraph of EXPLORATION_4_corrected §2: "[round 6]
    Beyond this data, `../five_form_pairing/` found (15409, 11440) (m > 15000), which passes both tier-A tests and keeps
    two four-form tuples of another shape through all six pairings (killed only on the centre curve `E_c1`); so the
    regularity has a counter-example." (I did not check that folder; the sentence quotes ROUND6_NOTES §2.)
  - [nit] EXPLORATION_5_corrected §3, law (b): "tested only (316 of 316)" for `mn ≡ 2 (mod 4)` — the same round's
    `../family_theorem/` claims a proof of that case (ROUND6 §3, Lemma 3). Add a pointer, marked as not reviewed.
  - [nit] EXPLORATION_3_corrected §1 "(the odd primes of `W` are `≡ 1 mod 12`, `W ≡ 1 mod 8`)" is only part of
    z14's reason (it also needs that two primitive solutions differ by `t` in ⟨−1, 2, primes of dβ⟩ and `(t/W0) = 1`);
    say "by z14's argument (review_z14.md, Stevenhagen paragraph)".
  - [nit] EXPLORATION_3_corrected §4 "equal those of `rank_second` on 150 of 150": z14 notes that at the twist of
    (2279,1) DFull found no local point for 4 of 10 entries, so the bound 1 there is an upper bound from the other
    entries; add that clause.
- Verdict: **holds** (corrections applied, numbers right), with the [fix] on rank0.py's partial-factor path and the
  cross-folder [fix] above.

## Part 3: fisher2017_check/ (23 citations of Fisher, Math. Comp. 86 (2017), arXiv:1509.03234)

### 3.1 How I read the paper
Direct download of the PDF: refused by the proxy (403, policy; not retried). Read through WebFetch (a summarising
tool, not verbatim): the arXiv abstract page (only v1, 10 Sep 2015, no journal field), the arXiv PDF (4 calls with
narrow questions: §2, §3 and the proof of Thm 2.1, §5/§9/Introduction, §7), ar5iv HTML (1 call, characters 0–100,000:
§2 rank identity, (1), filtrations (2), (3)), and a web search giving the AMS page (Math. Comp. 86 (2017), 2493–2518;
Fisher's home page adds no. 307). Math. Comp. version not read.

### 3.2 The items the Θ₂/Θ₃/Θ₄ computations rest on
| item | what I read (arXiv v1) | fisher2017_check | verdict |
|---|---|---|---|
| Thm 2.1 | "Let m ≥ 1 be an integer." (i) m odd: alternating `Θ_m: S_m × S_m → F_p`, `Θ′_m` on `S′_m × S′_m`, kernels `S_{m+1}`, `S′_{m+1}`; (ii) m even: `Θ_m: S_m × S′_m → F_p`, left kernel `S_{m+1}`, right kernel `S′_{m+1}`. Proof in §3: (i) `Θ_m(ξ,η) = ⟨ξ_1, η⟩ = ⟨ξ, η_1⟩`, lifts in `S^(p^nφ)(E/K)`; (ii) lifts `ξ_1 ∈ S^(p^n)(E′/K)`, `η_1 ∈ S^(p^n)(E/K)`; independence of the lift by Thm 3.1(i) | row 2 | **agrees** |
| Thm 3.1 | `ψ: C → D` an isogeny; (i) `⟨ψx, y⟩ = ⟨x, ψ̂y⟩`; (ii) `x ∈ Ш(D)` is in `ψ(Ш(C))` iff `⟨x, y⟩ = 0` for all `y ∈ ker ψ̂` | §3 summary, row 9 | **agrees** |
| Lemma 2.2 | "rank E(K) ≤ dim S_{2n−1} + dim S′_{2n} − dim E(K)[φ] − dim E′(K)[φ̂]" | rows 4–6 | **agrees** |
| rank identity, filtrations | `rank E(K) = dim E′(K)/φE(K) + dim E(K)/φ̂E′(K) − dim E(K)[φ] − dim E′(K)[φ̂]` (ar5iv LaTeX); `E′(K)/φE(K) ⊂ … ⊂ S_2 ⊂ S_1`, `E(K)/φ̂E′(K) ⊂ … ⊂ S′_1` (2 sources) | rows 3, 6 | **agrees**; hence `rank ≤ dim S_m + dim S′_m − 2` for every `m` (one rational 2-torsion point on each side), the form the repository uses |
| §3 pairing formula | unnumbered, no citation at that point: `x ∈ S^(ψ)(E′/K)`, `C` its covering curve, `T` a generator of `E′(K)[φ̂]`, `b` a rational divisor in the class of `T`, `div f = p·b`, `y ∈ S^(φ̂)(E′/K)`, `P_v` off zeros and poles | row 7 | **agrees** (statement; no proof traced, as the check says) |
| Lemma 7.1 and §7 set-up | "order the Γ_i so that T corresponds to the partition (Γ1, Γ2; Γ3, Γ4)"; `Im ρ ⊂ ⟨(1324), (12)⟩`; (19) `Im ρ ⊂ ⟨(12), (34)⟩`; split: Γ1, Γ2 over K; non-split: conjugate over L; Lemma 7.1: `f = l1 l2` is a pushout form, `div(f/x1²) = 2(a1 + a2 − H)`, `a1 + a2 − H ∼ a1 − a2 ∼ a3 − a4` represents T. §7 says nothing on full rational 2-torsion; §8 "repeating the method of Section 7 three times" | row 11 and ranked difference 1 | **agrees**; the check's reading is exact on the point that matters (the pair must be T's, not any Galois-stable pair) |

### 3.3 The eight items not fully agreeing
- Row 3 (rational points "in every kernel" attributed to Thm 2.1): the paper has it through the filtrations (2), (3)
  and the kernels `S_{m+1}`; **attribution only**, the fact holds. Agree with the check.
- Row 6 ("Lemma 2.2 with n = 3 gives 1 + 2 − 2"): Lemma 2.2 at n = 3 has `S′_6`; the bound with `S′_5` follows from
  the identity and filtrations (and is weaker than Lemma 2.2 since `S′_6 ⊂ S′_5`), so it is **valid**; citation only.
- Row 8 (`rank_fisher.py` docstring "other side" for all m): wording; used only at m = 2. Agree.
- Row 11 (Lemma 7.1, "Galois-stable pair"): agree with the check; see 3.4 for where it could matter.
- Row 15 (non-singularity "after Thm 7.2"): it is inside the proof of Thm 7.2 ("it suffices to show that F has
  distinct roots"); **location only**.
- Row 17 (cone fields "Fisher Sect. 5"): I also find no such sentence in §5 (it defines `L = K(√(b/ξ_1))` and solves
  the conic over L in the step that produces C₄; the cone fields are stated only in §7). **Not confirmed**; nothing
  rests on it (`rank_fisher5.py:209` asserts `issq(dV·dd)` exactly). Replace the comment at `rank_fisher5.py:206-207`
  "Fisher Sect. 5: the cone pairs …" by "(checked here; not a statement of Fisher's paper)".
- Row 20 (REFERENCES "8-descent using only conics and quadratic extensions"): the Introduction says the global part
  requires conics over K and over quadratic extensions, and that with full rational 2-torsion there is a sixth
  descent (8-descent); §8 builds it by "repeating the method of Section 7 three times". So **agrees by implication**;
  the check's "not confirmed" is over-cautious.
- Row 21 (bibliography; numbering in print): Math. Comp. 86 (2017), no. 307, 2493–2518 (AMS page via search; DOI
  10.1090/mcom/3163 as the check says, consistent with the AMS URL S0025-5718-2016-03163-4). Printed numbering still
  **not confirmed** (v1 only).
- Also the check's "left open: which stage of Sect. 5 solves a conic over L": the PDF reading says the step that
  produces C₄ (fourth descent). Not used by the repository.

### 3.4 Could a difference change a computed result?
- `scripts/g1_full/rank_fisher_theta4*.py`: **no.** The curves have `a² − 4b = −□` and `b` not a square, and
  `rank_fisher5.analyse` step (4) asserts exactly that disc U, disc V, disc U·disc V are non-squares, which makes
  `{U | V}` the only Galois-stable partition, hence T's (the Jacobian has one rational point of order 2). Row 11
  cannot bite.
- `experiments/conductor-t11/`, `experiments/r12c/`: **no**, same reason (both call `rank_fisher5.analyse`; the r12c
  patch adds a curve, hints and controls and bypasses no assertion: read). The check left open whether `b` is a
  non-square for the nine t11 curves; it does not matter, because step (4) passing already forces a single rational
  2-torsion point on the Jacobian of `C3′`.
- `experiments/r12e/`: **no** — step (4) passed on every lift (`e_theta.txt:6,9,20,25`: L = Q(√1042), L′ = Q(√521);
  L = Q(√−719), L′ = Q(√719)), so the pair is forced. [fix] But `NOTES_R12E.md` ("There, the torsors are those of E,
  with full 2-torsion, and (19) holds") contradicts its own output: with L ≠ L′ the Galois image is all of
  ⟨(12),(34)⟩, which does not lie in the Klein group, so the Jacobian of those C3 has exactly one rational point of
  order 2 (it is `E_T`, not the full-2-torsion curve). Replacement: "There the level-3 curves are torsors under `E_T`
  (one rational point of order 2): `rank_fisher5` step (4) holds (the two cone pairs lie over different quadratic
  fields), so the pair of Lemma 7.1 is forced."
- `experiments/research-pairing/theta4_440_279/`: **yes, this is the one place where row 11 can change a result**,
  because step (4) is bypassed: both cone pairs lie over one field, the Galois image is {e, (12)(34)}, all three
  partitions are stable, and the Galois action no longer says which is T's. The folder supplies a written argument
  (NOTES.md "How the cones were chosen"): the deck involution of `C3′ → D_λ` is `(e, g) ↦ −(e, g)`, which fixes the
  lines `{e = g = 0}` and `{c = d = 0}`; translation by T fixes the two lines through the vertices of T's pairs; the
  U-vertices lie on the first line, the V-vertices on the second. I checked the key step on the diagonal model: the
  fibres of the projection from `v_i` are the orbits of the sign change `s_i`, so `s_i(R) = a_i − R` and
  `s_1 s_2 = translation by a_1 − a_2 = T`, which as a linear map is diag(−1, −1, 1, 1) and fixes the lines `v_1v_2`
  and `v_3v_4`. **The argument holds as far as I checked it** (by reading; it also needs that the deck translation
  of `C3′ → D_λ` is by the generator of `ker φ` for the same `φ` whose `Θ₄` is wanted, which is how the tower is
  built). (19) holds for T's numbering and the pair is a conjugate pair (non-split case), so Fisher's hypotheses are
  met. I did not review the rest of that folder (the second bypassed assertion `D1 != D3` in `setup_gen` and what
  code downstream assumes `D1 ≠ D3`, e.g. K5's `(1 + √D1)²`, `(1 + √D3)²`): that is the folder's own review.
- Version risk (ranked 2 in the check) stands: every statement number is v1's.
- Verdict on fisher2017_check: **holds**. Its 23 rows match what I read on every item I checked (Thm 2.1, Thm 3.1,
  Lemma 2.2, the identity and filtrations, the §3 formula's set-up, Lemma 7.1 and §7, rows 3, 6, 8, 15, 17, 20, 21);
  two upgrades (row 20 agrees by implication; the open §5 stage is the fourth); the risk it ranks first is real
  only in theta4_440_279, where a written argument (which I find correct) replaces the Galois test.

## Part 1 addendum: two more prior-art points (05:37 UTC)
- [fix] PAIRING_FORMULA_4.md:366-367 "Fisher–Schaefer–Stoll 2010 prove that Cassels' pairing is the Cassels–Tate
  pairing (Theorem 5.2) and generalise the construction." The abstract (arXiv:0710.2079, read by me) claims only the
  equality; the paper mentions Swinnerton-Dyer's generalisation and explains why its method does not extend easily to
  n-Selmer groups (search snippet of the published PDF). Replacement: "Fisher–Schaefer–Stoll 2010 prove that Cassels'
  pairing is the Cassels–Tate pairing (Theorem 5.2). (2) uses this as input T3 and adds no statement of that kind."
- Fisher 2022: its Theorem 3.1 (search snippet of arXiv:2208.14977) is `⟨[g1],[g2]⟩_CT = ∏_v (g2(1,0), γ1(x_v, z_v))_v`
  with, at each place, `(x_v, z_v)` such that `g1(x_v, z_v)` is a square: no conic, but a local point at every bad
  place. So the note's distinction ("(2) … with no local point") is a real difference in form, and the note
  describes Fisher 2022 correctly. Holds.

## Proposed LEDGER text

Row "The Cassels–Tate pairing on the pair curves `E_08`, `E_LU` in closed form" (LEDGER.md:85), replace by:
> | **The Cassels–Tate pairing on the pair curves `E_08`, `E_LU` in closed form, every local term derived** (run 10
> tested, run 11 proved, run 13 revision 4; not released; a separate AI research session's notes,
> `experiments/research-pairing/note2/`, `note4/`): on `y² = x(x − A²)(x − C²)`, `(A, B, C)` a primitive
> Pythagorean triple with `A, C > 0`, `C` odd, and under H2 (if `A` is odd, 32 divides `C − A` or `C + A`; on both
> curves of a ratio exactly when the ratio has a 2-adic point; necessary), the pairing of `(1, δ, δ)` (`δ`
> squarefree) with any class of `Sel²` is the product (2) of Hilbert symbols, with no local point and no conic;
> `{b ∈ Sel² : b_r = 1}` is `S′`, read off from factorisations (the image of the Selmer group of the 2-isogeny with
> kernel `(0, 0)`), and the pairing on it is `Θ` (3), Fisher's `Θ_1` (Math. Comp. 86 (2017), Thm 2.1(i)). Rests on
> Cassels' formula (1998; not opened by anyone in this project), its equality with the Cassels–Tate pairing
> (Fisher–Schaefer–Stoll 2010, Thm 5.2), Cassels' local constancy and the standard sizes of local images; the
> assignment of the components to the tangent forms derived by review z12 and matched with FSS §3 by review z13.
> Reviewed by separate AI agents: z12 (28,918 distinct cases of the pilot against `rank_second`), z13 (every proof
> step holds given Cassels' theorem; 194,504 of 194,504 pairs on 362 curves of 181 ratios outside the pilot), z20
> (revision 4: every step of §§3–4 holds given T1–T4, gaps of exposition only; its own implementation from the text,
> with Cassels' formula evaluated directly at two local points per place, agrees with (2) on 23,152 of 23,152 pairs on
> 60 more curves, and (2) fails on exactly half the pairs of each of 6 more controls outside H2). Exact side result
> (sympy, z20): `E_08/⟨(0,0)⟩` is `Y² = X(X + m⁴)(X + n⁴)` and `E_LU/⟨(0,0)⟩` is `Y² = X(X + (m − n)⁴)(X + (m + n)⁴)`
> at every ratio, so `E_08` is 2-isogenous to Halbeisen–Hungerbühler's `Γ_{m²,n²}` at square-type ratios | 
> `experiments/research-pairing/note4/`, `note2/NOTES.md`; `experiments/referee_z12/`, `referee_z13/`, `referee_z20/` |
> CI `research`: `note4/h2_check.py` and z20's negative tests; z13's reruns |

Row "T. Fisher, *Higher descents …*" (LEDGER.md:145), last column, replace by:
> arXiv v1 (10 September 2015) read through a summarising fetch tool, not verbatim: every cited statement by
> `experiments/research-pairing/fisher2017_check/` (23 items: 15 agree, 5 differ in wording or attribution, 1 not
> confirmed, 2 partly confirmed), and Theorems 2.1 and 3.1, Lemma 2.2, the rank identity and filtrations of §2, the §3
> formula, §7 and Lemma 7.1 again by review z20 (agree); the printed version (revised 16 March 2016) not read. Lemma
> 7.1 needs the pair of cones attached to `T`; where all three partitions are Galois-stable
> (`research-pairing/theta4_440_279/`) a written argument replaces the Galois test.
and add `experiments/r12e/`, `experiments/research-pairing/theta4_440_279/` to its "Used by" column.

Rows of explorations 3–5 (LEDGER.md:121-125): append to the second column "; corrected copies after reviews z14,
z15, z16: `experiments/research-pairing/explore_rev/` (run 13; checked by review z20: every correction applied, the
quoted numbers right; the corrected `rank0.py` refuses a failed pairing evaluation)".

## Proposed REFERENCES.md text (new section "Added on 28 November 2026 (run 13, review z20)")
| Source | What it holds | Bearing here |
|---|---|---|
| L. Halbeisen, N. Hungerbühler, *Pairing pythagorean pairs*, J. Number Theory 233 (2022) 467–480, arXiv:2101.08163 (abstract; journal from the authors' PDF) * | `Γ_{a,b}: y² = x(x + a²)(x + b²)` for a Pythagorean pair: torsion ℤ/2 × ℤ/4, positive rank iff the pair is double-pythapotent; `Γ_{a²,b²}`: torsion ℤ/2 × ℤ/8, and every curve with that torsion is one | `E_08/⟨(0,0)⟩ = Γ_{m²,n²}` at square-type ratios (`note4/`); no Selmer groups or pairings there |
| L. Halbeisen, N. Hungerbühler, A. Shamsi Zargar, *Pairing powers of pythagorean pairs*, Indag. Math. (N.S.) 36 (2025) 903–911, doi:10.1016/j.indag.2024.09.011, arXiv:2405.12989 (HTML text) * | `Γ_{a^h,b^h}`; torsion ℤ/2 × ℤ/4 for `h ≠ 2`; every Pythagorean pair is pythapotent of degree 3 | Not isogenous to `E_08`, `E_LU`, `E±` (up to twist) at the ratios tested; no sequel found (run 13) |
| B. Naskręcki, *Mordell–Weil ranks of families of elliptic curves associated to Pythagorean triples*, Acta Arith. 160 (2013), doi:10.4064/aa160-2-5, arXiv:1210.6933 (abstract page) * | `y² = x(x − a²)(x − b²)` over Pythagorean triples (the legs) | The twist by −1 of `Γ_{a,b}`; not `E_08`, `E_LU` (a leg and the hypotenuse) |
| Z. Wang, arXiv:1703.05909 (text through a fetch tool) * | Twists of `y² = x(x − a²)(x + b²)` with `a² + b² = 2c²` and `dim Sel² = 2`; Cassels' pairing by Hilbert symbols for particular classes | The sibling family of `E_08`, `E_LU` |
| Z. Wang, S. Zhang, arXiv:2303.05058; S. Zhang, arXiv:2303.05059 (abstracts) * | Twists with full 2-torsion and `2(a² + b²)` a square; a comparison of Cassels pairings of two curves | Hypotheses do not fit `E_08`, `E_LU` (reviews z12, z13) |
| T. Fisher, E. Schaefer, M. Stoll, LMS J. Comput. Math. 13 (2010) 451–460, doi:10.1112/S1461157010000185, arXiv:0710.2079 * | Cassels' pairing on Sel² is the Cassels–Tate pairing (Thm 5.2) | Input T3 of the closed formula |
| H. Shukla, M. Stoll, arXiv:2302.01640 (abstract) * | The Cassels–Tate pairing on Sel² from the Albanese–Albanese definition; a new proof that Cassels' pairing is the Cassels–Tate pairing | A second source for T3 |
And in the existing rows: line 131, replace the citation by "T. Fisher, *Higher descents on an elliptic curve with
a rational 2-torsion point*, Math. Comp. 86 (2017), no. 307, 2493–2518, doi:10.1090/mcom/3163, arXiv:1509.03234 *"
and "What it holds" by "Pairings `Θ_m` on the filtrations of the 2-isogeny Selmer groups (Thm 2.1); 4- and 5-descent
whose global part solves only conics over K and over quadratic extensions; 8-descent with full rational 2-torsion
(§8, the method of §7 three times)"; line 132, "Res. Number Theory 8 (2022) 74".

## CI lines (times measured here, PARI 2.17.4, shared cores)
```
python3 -I experiments/research-pairing/note4/h2_check.py | tail -1 | grep -qx '# matches'                       # 2.3 s
python3 -I experiments/research-pairing/note4/prior_art_curves.py | diff - experiments/research-pairing/note4/prior_art_curves.txt   # 0.1 s
python3 -I experiments/research-pairing/explore_rev/rank0.py | grep -v '^PARI stack' | diff - <(grep -v '^PARI stack' experiments/research-pairing/explore_rev/rank0.txt)   # 15 s
python3 -I experiments/referee_z20/z20_h2_negative.py | tail -1 | grep -qx '# negative tests refused'           # 16 s
python3 -I experiments/referee_z20/z20_rank0_negative.py | tail -1 | grep -qx '# negative tests refused'        # 39 s
python3 -I experiments/referee_z20/z20_prior_art.py | diff - experiments/referee_z20/z20_prior_art.txt          # 1.3 s
python3 -I experiments/referee_z20/drive_indep.py /dev/stdout 2>/dev/null | tail -1 | grep -qx '# matches'       # 19-31 s
```
(the last needs a writable output path; with `/dev/stdout` the JSON lines and the summary share stdout, so use a
scratch file in CI, e.g. `drive_indep.py "$RUNNER_TEMP/indep.jsonl"`, then `diff` it with the committed `indep.jsonl`.)
The z20 scripts to commit are in `/home/claude/conductor/z20/`: `z20_pairing.py`, `drive_indep.py`, `indep.jsonl`,
`z20_prior_art.py`, `z20_prior_art.txt`, `z20_h2_negative.py`, `z20_rank0_negative.py` (the negative-test scripts
take paths relative to the repository root and must be run from it; `drive_indep.py` imports `z20_pairing` from its
own folder). The forgery copies in `z20/forge_h2/`, `z20/forge_rank0/` have absolute paths and are not for commit.

## What I could not check
- Cassels 1998 (not opened by anyone); the printed Math. Comp. version of Fisher 2017; the text of Fisher 2017 only
  through a summarising tool (no verbatim reading; the PDF download was refused by the proxy, 403, not retried).
- HH's theorem numbers ("Theorem 8", "Theorem 2"); Mokrani's thesis (not searched again); the arXiv author listing.
- The rest of `theta4_440_279/` (the second bypassed assertion `D1 != D3` and the code that assumes distinct fields),
  `five_form_pairing/`, `family_theorem/` (not in my scope; quoted only for cross-folder consistency).
- T1 itself beyond agreement with z12/z13: my direct evaluation of (1) uses the note's assignment of forms to
  components.

## Final

Written by an AI model (z20), not read by a person. Stopped at 05:39 UTC.

**Bottom line.** note4: formula (2), S′ and Θ hold given T1–T4; no new mathematical error; revision 4 applies every
z12/z13 finding except z12's Naskręcki reference (dropped); h2_check.py runs (2.3 s), matches its output and z13's
rerun, and refuses four forged formulas; my own implementation agrees on 23,152 of 23,152 pairs on 60 new curves.
Not yet refereeable as is: T1/T2 lack numbered sources, the `√δ` sign and `l_u, l_v, l_w` need a line each, the
S′ = ι(S^(φ)) proof must be written (text given), and FSS "generalise", Wang 2017's hypothesis, HHSZ's journal and
the "160 comparisons" scope need correcting. The relation E_08/⟨(0,0)⟩ = X(X + m⁴)(X + n⁴) holds at every ratio
(sympy); no part II found. explore_rev: holds; rank0.py refuses failed and invalid evaluations (forged), but not a
partial factorisation (one-line fix) or silent wrong signs. fisher2017_check: holds; on Thm 2.1, Thm 3.1, Lemma 2.2,
the §2 identity, §3 and Lemma 7.1 my reading agrees; no difference changes a result in g1_full, t11, r12c, r12e (step
(4) asserted); in theta4_440_279 the Lemma 7.1 choice matters and its written argument holds as far as I checked.
