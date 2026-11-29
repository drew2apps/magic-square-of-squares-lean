> Integrator's note (I15c, run 15): the [fix] and [nit] docstring texts of §5 are applied in `MagicSquareOfSquares/NineTwoPrimes*.lean` (docstrings only; no statement, proof or name changed; the module docstring of `NineTwoPrimesFinal.lean` also says that the statements were audited here), the four count files of §4 are updated from the conductor's container build of the L3 tree (`2c2f978`, merged into `run15` unchanged), and the LEDGER and README rows of §6 are in `LEDGER.md` (tier A) and `README.md`. Paths under `/home/claude/conductor/` are the reviewer's and the conductor's working copies; z40's scripts (`tokens.py`, `thmcheck.py`, `docnames.py`, `nonvac.py`) are not committed, and L3's build report (`l3.md`) is not in the repository (the docstring that cited it was replaced). Line numbers in this review are those of `2c2f978`, before the docstring edits. Written by an AI model, not read by a person.

Written by an AI model (z40), not read by a person

# z40: hostile formal-statement audit of L3 (run15_l3, ac326f3..2c2f978)
Started: Sat Nov 28 23:30 UTC 2026 (date -u)

## Progress
- 23:31 read brief, l3.md. Starting with Statement.lean, FewSplitPrimes.centre_of_magic_square, z32 review.
- 23:39 No Lean toolchain in this container (no ~/.elan toolchains, no Mathlib oleans): nothing compiled by me; kernel
  facts are the builder's (l3.md) and the conductor's rebuild output in /home/claude/conductor/l3out (build exit 0,
  0 warnings; audit 2236 / internal 1219+1017, exit 0; its 122 NineTwoPrimes names = my list of the 122 `^theorem` lines).
- Scripts (mine, read files only, /home/claude/conductor/z40/): tokens.py (statement tokens), thmcheck.py (theorem
  lines outside comments), docnames.py (backticked names in docstrings), nonvac.py (exact near misses). All run.
- Item 1 (statements): tokens.py: ThreeSplitStatement's six hypotheses = OpenStatement's six conjuncts token for
  token, in order; centre_of_magic_square_three's seven hypotheses and binders = FewSplitPrimes.centre_of_magic_square's;
  conclusion = "∃ p q r, three primes, all % 4 = 1, pairwise ≠, all ∣ e". Holds (details in ## Final).
- Item 2: five defs (gW, Ep, ThreeSplitStatement, NormalEndgame, FourLines). Even K, Even L and the |y|-distinctness
  hypothesis of NormalEndgame are introduced as `_` and never used by normalEndgame_holds (Final.lean:31).
- Item 3: no sorry/admit/native_decide/axiom/implemented_by/unsafe/opaque/set_option/attribute/instance/@[...] in the
  six files; 18 `decide` on closed small terms (listed below).
- Item 4: 1238 = 1116 + 122, all outside comments, no duplicates.
- Item 5: no prior art in any docstring of the six files [fix]; "four each of the patterns" wrong [fix]; `mixed_false`
  not a declaration [nit]; L3 report cited from a docstring (not in repo) [fix].

## Final
Written by an AI model (z40), not read by a person. Finished 23:42 UTC (date -u). Nothing compiled by me (no Lean
here); the kernel facts are the builder's and the conductor's rebuild (`l3out/`: build exit 0, 0 warnings, audit and
internal audit exit 0, standard axioms only). Verdicts are on statements and trust surface.

**Bottom line: holds. No blocker.** `centre_three_split : ThreeSplitStatement` says exactly: for every
`m : Fin 3 → Fin 3 → ℕ`, `t` satisfying OpenStatement's six conditions, and every `e` with `m 1 1 = e²`, three
pairwise distinct primes `≡ 1 (mod 4)` divide `e`. Four [fix] (three docstrings, one CI), six [nit].

### 1. ThreeSplitStatement, centre_of_magic_square_three — holds
- tokens.py: the six hypotheses (Reduction.lean:49-51) = OpenStatement's six conjuncts (Statement.lean:35-40),
  token for token, same order, outer parentheses only; binders `(m : Fin 3 → Fin 3 → ℕ) (t : ℕ)` as there. The only
  addition is `∀ e : ℕ, m 1 1 = e ^ 2 →`. centre_of_magic_square_three (Final.lean:215-221): its seven hypotheses,
  names and implicit binders `{m} {t} {e}` are FewSplitPrimes.centre_of_magic_square's (z32 audited); its conclusion is
  ThreeSplitStatement's, token for token.
- Conclusion `∃ p q r : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ r % 4 = 1 ∧ p ≠ q ∧ p ≠ r ∧ q ≠ r ∧
  p ∣ e ∧ q ∣ e ∧ r ∣ e`: exactly "three distinct primes ≡ 1 (mod 4) divide e" (at least three). Parsing: `∀ e,`
  scopes over the implication; the ∀-hypotheses are parenthesised; `=`/`∣` bind tighter than `∧`, `→`.
- e: uniquely determined by `m 1 1 = e²` and exists (IsSquare); e ≠ 0 since 0 < m 1 1, so `p ∣ e` is not free.
- Injective2 / positivity / IsSquare: Mathlib's names, the same as OpenStatement uses (no repository declaration named
  IsSquare, Prime, Injective2, Associated, star, Even, im in any file; grep of all 1,420 declared names). Injective2's
  shape is pinned by kernel-checked uses: `(hinj h).2` gives `0 = 1 : Fin 3` from `m 0 0 = m 0 1`
  (Statement.lean:236-241). Positivity is redundant (`IsMagicSquareOfSquares.pos`), so not a restriction. IsSquare is
  `∃ r, a = r * r` (Mathlib 0df444a, Algebra/Group/Even.lean:57). No primitivity assumed: stronger than T2's
  primitive form, and implies it and Theorem 124.
- Not vacuous for a trivial reason (nonvac.py, exact): dropping only Injective2, m ≡ 65² (t = 12675, e = 65 = 5·13)
  satisfies everything else and the conclusion fails; dropping IsSquare at two cells, the distinct magic square
  373² 289² 565² / 360721 425² 23² / 205² 527² 222121 (t = 541875; 360721, 222121 not squares) has e = 425 = 5²·17,
  two split primes, conclusion false. The full hypotheses are OpenStatement's, so they cannot be instantiated
  without solving it: the theorem is a necessary condition, as the docstrings say.

### 2. The five defs — holds
gW (NineTwoPrimes.lean:319), Ep (Endgame.lean:171), ThreeSplitStatement (Reduction.lean:48), NormalEndgame (:59),
FourLines (:74). Structurally only ThreeSplitStatement can affect the headline's meaning: NormalEndgame is proved
(normalEndgame_holds) and consumed (threeSplit_of_endgame), both kernel-checked, so a too-weak or too-strong
NormalEndgame would have broken one of the two proofs. Where the cases are:
- Even K, L: not a normalisation. K, L are the exponents of p, q in e² (line_form: `e² = p^K q^L M`), even by
  even_of_sq_eq (Reduction.lean:87, used :295-306); k = K/2 (the exponent in e) is arbitrary, odd included. Moreover
  normalEndgame_holds never uses Even K, Even L, nor the |y|-distinctness hypothesis: they are introduced as `_`
  (Final.lean:31: `K L A B _ _ hA0 …` and `y h2 h3 _`), and the pattern lemmas take no such argument.
- A, B: NormalEndgame's `0 < A < K`, `0 < B < L` say "S1, S2 are not corners". N9's α = 0, β = 0 (S2 = (0, l),
  S1 = (k, 0)) are A = K/2, B = L/2, inside the range. Lean's A ∈ {0, K} / B ∈ {0, L} would be corners; `support`
  (NineTwoPrimes.lean:553-) proves S1 has a ∈ {0, K}, 0 < b < L and S2 has 0 < a < K, b ∈ {0, L}; norm_S1, norm_S2
  (Reduction.lean:159-184) move a = 0 to a = K (B ↦ L − B) and b = 0 to b = L (A ↦ K − A) by im_gW_flip, with the
  sign. T2's α ≥ 0 is not imposed: A ranges over all of (0, K) (handled inside by σ ↦ σ̄).
- Common factors / primitivity: not assumed; no_four_lines (Reduction.lean:325) divides by p² when p ∣ e, p² ∣ x, y
  (four_lines_descend, strong induction on |e|); `support` needs only ¬(p² ∣ y₀ ∧ p² ∣ y₁) and the same for q.
  0 or 1 split primes: Lemma R1 (false_of_le_one_split); ≥ 3: the conclusion.
- Distinct |y|: derived from Injective2 (four_lines_of_isMSS, :377); used by `support` and by core_two to exclude two
  corners of one class (:314, :321); both orders of the two corner classes are passed to NormalEndgame (:315-320).
- 24 roles: NormalEndgame quantifies over all injective (i₁, i₂, j₁, j₂) and all signs. My parse of Final.lean: the 24
  cases are the 24 permutations, each closed by the lemma of its pattern: AA 4 (propA), BB 4 (bb_false), mixed-π 8
  (mixed1_false 4, mixed2_false 4), mixed-σ 8 (mixedS1_false 4, mixedS2_false 4). The sign condition
  (product −1) is derived in each case by `ring` from e₁² = … = 1, not assumed.
- gW's truncated subtraction K − a: every use has a ≤ K, b ≤ L. Ep and FourLines: internal, as documented.
- Non-vacuity of NormalEndgame (nonvac.py): 184,320 instances (p, q ∈ {5, 13, 17, 29, 37, 41}, K, L ∈ {2, 4}, all A, B,
  roles, signs, all four |w| distinct) satisfy every hypothesis but the two linear relations; none satisfies even one
  of them (one alone would be a seven-square configuration with two split primes, open in general).

### 3. Trust-surface grep (six files) — holds
0 of: sorry, admit, native_decide, axiom, implemented_by, extern, unsafe, opaque, partial, set_option (no
maxHeartbeats, no maxRecDepth), attribute, @[…] (no simp lemmas), instance/letI/haveI, notation/macro/syntax/elab,
#eval, Decidable, mutual/termination_by. `decide` only on small closed terms: NineTwoPrimes.lean:279 (onePlusI² = 2·gi),
536-542, 548-551 (Fin 4 inequalities), Reduction.lean:156 (two_others, Fin 4), :412 (Nodup of 9 pairs),
Endgame.lean:296 (−gi·gi = 1), Final.lean:27 (fin4_cases). `irreducible` at NineTwoPrimes.lean:48 is the lemma
`Prime.irreducible`. `#print axioms` at file ends (NineTwoPrimes:693-696, Reduction:437-438, Endgame:445-449,
LemmaH:398-401, Patterns:995-1010, Final:225-227): output only. No shadowing: the 122 new names occur in no opened
namespace (GaussValuation, FewSplitPrimes, GaussDescent) nor at MagicSquareOfSquares root; the defs' names are
declared once in the repository. Imported files: no `scoped` instance or attribute (the only local instances are in
ClassConic.lean, not imported here).

### 4. Theorem lines — holds
`cat MagicSquareOfSquares/*.lean | grep -c '^theorem \|^private theorem '` = 1238 (base 5b71f6b: 1116; +122 =
31 + 14 + 15 + 15 + 43 + 4). thmcheck.py (comment- and string-aware): all 1238 outside comments, none inside a
docstring; 122 new names, no duplicate. The conductor's audit.txt lists exactly these 122 NineTwoPrimes names.
[fix] CI will fail on the branch as is at four places, not two: scripts/declared_theorems.txt → `1238`;
scripts/audit_line.txt → `AUDIT OK: 2236 theorems (including auxiliary ones), standard axioms only`;
scripts/audit_output.txt → l3out/audit.txt without its last line `audit exit 0` (sorted diff against the committed
file: only that line changed and 122 NineTwoPrimes names added); scripts/audit_internal.txt → l3out/internal.txt
without `internal exit 0` (only the summary line changed, 244 NineTwoPrimes lines added).

### 5. Docstrings — holds with gaps
What is proved is stated correctly in ThreeSplitStatement's, NormalEndgame's, centre_three_split's and the module
docstrings, and every file says it proves nothing open. Gaps:
- [fix] No prior art and no review status anywhere in the six files. Replace NineTwoPrimesFinal.lean:17-18 by:
  ```
  **This proves nothing open.** It is a necessary condition on a hypothetical 3×3 magic square of
  nine distinct squares; it does not decide whether one exists, and it changes no count.

  **Prior art; what is this repository's.** The statement is not new. That no primitive square has
  centre root `p^k q^l` (all exponents) was claimed earlier, with a different written proof (a
  genus-one curve, 2-isogeny descents), in the AI-generated, unrefereed archive
  github.com/uwe-schwarz/magic-squares-of-squares (`research/prime-support/two-block-exponent-one.md`,
  20 August 2026 by its git log; not checked here); MathPages kmath417 claims more than two primes
  `≡ 1 (mod 4)` in outline; Voronsbekher's Zenodo preprint (13 August 2026) has `p^k` and `pq` for
  seven squares. The written proof formalised here is Theorem T2 of research round 9
  (`experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md`, reviewed by a separate
  AI agent, z34) on agent N9's set-up (`nine_two_primes/NINE_TWO_PRIMES.md` §1.1–§1.4, reviewed by
  z33), with Lemma R1 (`FewSplitPrimes.lean`). This repository's part is the kernel-checked proof.
  ```
  and append to centre_three_split's docstring (Final.lean:210, after "decide whether one exists."):
  ` No primitivity is assumed. Not new: claimed earlier (AI-generated, unrefereed) in
  github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026; the proof formalised is round 9's (review z34)
  on N9's set-up (review z33).` In Reduction.lean:11 after "(`centre_three_split`)." add: ` The statement is
  not new; for its prior art see `NineTwoPrimesFinal.lean`.`
- [fix] Final.lean:7-12 "four each of the patterns AA, BB, mixed-π and mixed-σ" is wrong (mixed-π and mixed-σ have
  eight each) and cites "the L3 report", which is not in the repository. Replace lines 8-12 from "four each" by:
  `four each by `propA` (pattern AA), `bb_false` (BB), `mixed1_false`, `mixed2_false` (mixed-π, eight in all) and
  `mixedS1_false`, `mixedS2_false` (mixed-σ, eight in all). The case list was written by a script outside the
  repository; nothing in it is trusted, since every case is checked by the kernel.`
- [nit] NineTwoPrimes.lean:20: "`p^(2 min(a, K−a))` divides `y`, exactly when `a ≠ K − a`." says the divisibility
  depends on a ≠ K − a. Replace by: "`p^(2 min(a, K−a))` divides `y`, and, when `a ≠ K − a`,
  `p^(2 min(a, K−a) + 1)` does not."
- [nit] Patterns.lean:21: `mixed_false` is not a declaration. Replace "* `mixed_false` (T2 §5):" by
  "* `mixed1_false`, `mixed2_false` (T2 §5):" and "mixed-σ is its mirror by `gW_swap`." by "mixed-σ is its mirror
  by `gW_swap` (`mixedS1_false`, `mixedS2_false`)."
- [nit] Reduction.lean:405-406 "(both sides are proved in `NineTwoPrimesFinal.lean`)" → "(`NormalEndgame` is
  proved in `NineTwoPrimesFinal.lean`, `normalEndgame_holds`, which gives `centre_three_split`)".
- [nit] Endgame.lean:24-25 and LemmaH.lean:24-25 "not proved here" / "not closed here": add ", but in
  `NineTwoPrimesPatterns.lean`".
- [nit] Final.lean:4 title "has three primes" → "has three distinct primes".
- [nit] NormalEndgame's docstring (Reduction.lean:55-58) could say that Even K, Even L and the distinctness
  hypothesis are not used by its proof.

### 6. LEDGER tier-A row (insert after the Lemma R1 row) and README
```
| **Theorem T2 with Lemma R1 in Lean: the root of the centre of a 3×3 magic square of nine distinct squares has three distinct prime factors `≡ 1 (mod 4)`** (run 15, 28 November 2026; not released): for every `m : Fin 3 → Fin 3 → ℕ` and `t` satisfying the six conditions of `OpenStatement` (the same hypotheses, token for token) and every `e` with `m 1 1 = e²`, three distinct primes `≡ 1 (mod 4)` divide `e` (`centre_three_split : ThreeSplitStatement`; `centre_of_magic_square_three` with the hypotheses of `centre_of_magic_square`). No primitivity is assumed (a common factor `p²` of the deviations with `p ∣ e` is divided out by induction on `e`); so no such square has centre root `p^k q^l`, for any exponents, and Theorem 124 (tier C) follows. Kernel-checked: the reduction (`threeSplit_of_endgame`: the four lines through the centre, Lemma R1 for at most one such prime, N9's parametrisation and support) and T2's end game (`normalEndgame_holds`: Lemma X, Lemma H, the patterns AA, BB, mixed-π and mixed-σ in all 24 assignments of roles); no factor table and no computation outside the kernel. A necessary condition only: `OpenStatement` is not decided, no ratio is closed, no count changes; the seven-square two-prime case stays open. The written proof is Theorem T2 of research round 9 (the tier C row; reviewed by z34) on N9's set-up (§1.1–§1.4, reviewed by z33); differences of route, none affecting a conclusion: pattern BB without a factor table, Lemma H with cruder constants, `α ≥ 0` replaced by `σ ↦ σ̄`, primitivity replaced by the descent. Prior art (reviews z34, z35): not new; that no primitive square has centre root `p^k q^l` (all exponents) was claimed earlier, with a different written proof, in the AI-generated, unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares (`two-block-exponent-one.md`, 20 August 2026 by its git log; not checked here), restated by MagicNumbers (9 September 2026); MathPages kmath417 claims more than two such primes in outline; Voronsbekher (Zenodo, 13 August 2026) has `p^k` and `pq` for seven squares. This repository's part is the kernel-checked proof. Build agent L3; built and audited in a container before CI (no log committed), rebuilt by the conductor; the three headline theorems use only `propext`, `Classical.choice`, `Quot.sound`. Reviewed by a separate hostile AI agent (z40): the hypotheses are `OpenStatement`'s, the conclusion is three distinct primes `≡ 1 (mod 4)` dividing `e`, no definition vacuous or restrictive; holds | `NineTwoPrimes`, `NineTwoPrimesReduction`, `NineTwoPrimesEndgame`, `NineTwoPrimesLemmaH`, `NineTwoPrimesPatterns`, `NineTwoPrimesFinal`; `reviews/review_z40.md` | not released (run 15) |
```
README, new row of the Lean table after the FewSplitPrimes row:
```
| A stronger necessary condition on the centre (since run 15, not released): in a 3×3 magic square of nine distinct squares (the conditions of the formal-conjectures statement), primitive or not, at least three distinct primes `≡ 1 (mod 4)` divide the root `e` of the centre, so `e` is never `p^k q^l`: Theorem T2 of research round 9 (review z34) with Lemma R1, kernel-checked (review z40). The statement is not this repository's: it was claimed earlier, with a different proof, in an AI-generated, unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026 by its git log; `REFERENCES.md`); this repository adds a kernel-checked proof. It decides nothing open | `NineTwoPrimes.centre_three_split`, `centre_of_magic_square_three` |
```
and README:69 must no longer begin "Not in Lean": replace "Not in Lean (tier C: written proofs with exact scripts,
read only by AI agents; since run 15, not released): a necessary condition on the centre:" by "The written proof
behind the row above (tier C: read only by AI agents; since run 15, not released; in Lean since run 15, `LEDGER.md`,
tier A):". The tier C row "Theorem T2" (LEDGER.md:107) should add "kernel-checked since run 15 (tier A row)".

### Memory
No user memory was used for this review.
