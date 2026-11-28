Written by an AI model (z32), not read by a person.

# Review z32: formal-statement audit of FewSplitPrimes.lean (commit c5a93de, branch run14_l2)

Started Sat Nov 28 15:32:59 UTC 2026

## Progress (15:40 UTC)

Read: BRIEF_COMMON14.md; FewSplitPrimes.lean (all 689 lines); Statement.lean (OpenStatement,
IsMagicSquareOfSquares, exists_roots); Defs.lean (IsMagic, IsMSS); Brunori.lean (IsPythagoreanTriangle,
BrunoriStatement); review_z22.md §5-7; SUNIT_R1.md; LEDGER tier A and the Lemma R1 row (LEDGER.md:97); ci.yml
build and audit steps; l2.md.

No local Lean build exists in this container (no .lake/build, no Mathlib oleans), so nothing below was compiled by
me; kernel facts are the builder's (l2.md). Statement checks are by reading plus my scripts in /home/claude/conductor/z32/.

- Token check (z32/tokens.py, reads files only, 0.03 s, ends `# matches`): the six hypotheses hinj, hsq, hrow, hcol,
  hdiag, hanti of centre_of_magic_square and of centre_not_prime_pow equal the six conjuncts of OpenStatement
  (Statement.lean:33-40) token for token, in order, after removing the outer parentheses that the ∧ chain needs;
  binder types m : Fin 3 → Fin 3 → ℕ, t : ℕ as in OpenStatement. The only extra hypothesis is he : m 1 1 = e ^ 2.
- Declarations: the 25 lines of FewSplitPrimes.lean matching `^theorem \|^private theorem ` (lines 60 ... 667) are
  all real declarations; no docstring line starts with "theorem ". Whole library: 1116 (at 59077cf: 1091; +25).
  The new file declares no def/abbrev/instance/notation/axiom/attribute; no name in the repository redefines
  IsSquare, Prime, IsPrimePow, Injective2 (grep of every def/abbrev/structure/notation in MagicSquareOfSquares/).
  Mathlib (builder's sparse checkout 0df444a): IsPrimePow n := ∃ p k, Prime p ∧ 0 < k ∧ p ^ k = n; IsSquare a := ∃ r, a = r * r.

## 1. The five headline theorems in plain mathematics (FewSplitPrimes.lean)

**no_three_lines_of_le_one_split (:560).** For all integers c, a, b and p₁, q₁, p₂, q₂, p₃, q₃: if a ≠ 0, b ≠ 0,
a + b ≠ 0 and c² − a = p₁², c² + a = q₁², c² − b = p₂², c² + b = q₂², c² − (a + b) = p₃², c² + (a + b) = q₃², then
there are natural numbers p ≠ q, both prime, both ≡ 1 (mod 4), both dividing c (in ℤ).
- Not assumed: primitivity, c ≥ 1 or c ≠ 0, any sign of a, b, |a| ≠ |b| (a = b is allowed; a = −b is excluded by
  a + b ≠ 0, exactly as in R1). The squares may be 0.
- c = 0 makes the conclusion trivially true (every prime divides 0), but c = 0 is impossible under the hypotheses
  (−a = p₁² ≥ 0 and a = q₁² ≥ 0 give a = 0), so nothing is gained from it. [nit] It could say so; see §7.
- "At most one prime ≡ 1 (mod 4) divides c" appears as the negation of the conclusion. The negation of
  ∃ p q, p.Prime ∧ q.Prime ∧ p%4=1 ∧ q%4=1 ∧ p ≠ q ∧ p∣c ∧ q∣c is (classically) ∀ p q, … → p∣c → q∣c → p = q, which
  is the hypothesis H of false_of_le_one_split (:521) and of brunori_of_le_one_split (:578); the proof (:566-570) is
  exactly this by_contra step. Equivalent to "c has at most one prime factor ≡ 1 (mod 4)".

**brunori_of_le_one_split (:577).** For all natural numbers c, a₁, b₁, a₂, b₂, a₃, b₃: if every two primes
≡ 1 (mod 4) dividing c are equal, and aᵢ > 0, bᵢ > 0, aᵢ² + bᵢ² = c² for i = 1, 2, 3, then a₁b₁ + a₂b₂ ≠ a₃b₃.
The triangles may coincide; no primitivity; c > 0 is forced by the triangles.

**centre_of_isMSS (:610).** For all integers a, …, i, T: if a², b², c² / d², e², f² / g², h², i² has all three rows,
all three columns and both diagonals summing to T (IsMSS, Defs.lean:44 via IsMagic, Defs.lean:31), and the nine
squares are pairwise distinct (List.Nodup), then e has two distinct prime factors ≡ 1 (mod 4) (in ℤ). No
primitivity. Only a² ≠ e², b² ≠ e², c² ≠ e² are used (:615-623); e ≠ 0 is forced (a zero entry makes all nine zero).

**centre_of_magic_square (:641).** For all m : Fin 3 → Fin 3 → ℕ, t, e : ℕ: if m is injective in both arguments
jointly (Function.Injective2), every m i j is a positive square, every row and column sums to t, both diagonals sum
to t, and m 1 1 = e², then e has two distinct prime factors ≡ 1 (mod 4) (in ℕ). No primitivity.

**centre_not_prime_pow (:667).** Same hypotheses; conclusion e ≠ 1 and ¬IsPrimePow e (Mathlib: IsPrimePow n ⇔
∃ p k, Prime p ∧ 0 < k ∧ p^k = n; so 1 is not a prime power and e ≠ 1 is a separate, needed conjunct).

### Comparison with Lemma R1 (review_z22.md §5) and Theorem S1 (SUNIT_R1.md)
- **R1** (c ≥ 1 integer, at most one prime factor ≡ 1 mod 4; no integers a, b, a + b ≠ 0 with the six squares):
  no_three_lines_of_le_one_split is R1 in contrapositive form, for c ∈ ℤ. **Same content** (c ↦ |c| and c ≠ 0
  forced); formally marginally more general (c ≤ 0 allowed). R1's "equivalently" clause (Brunori for every such
  hypotenuse, legs positive, triangles may coincide) is brunori_of_le_one_split: **same content**. R1's Corollary
  (no seven-square configuration and no magic square of squares has a primitive centre e² with e a prime power or 1):
  covered by no_three_lines_of_le_one_split and centre_not_prime_pow, which need no primitivity (apply them to the
  primitive square): **same content, stronger in form**.
- **S1, prime-power case** (in S1's scaling "no common square factor of the seven integers"; e a prime power, "more
  generally e divisible by only one prime ≡ 1 (mod 4)"): the Lean theorem has no scaling hypothesis. Scaling a
  configuration (c, a, b) by d (d² | c², a, b) to the primitive one keeps "at most one prime ≡ 1 (mod 4) divides the
  root", and in the primitive scaling every prime of e is ≡ 1 (mod 4) (round 7 step 1), so "at most one" there means
  e = p^k or e = 1. Hence **same content as S1's prime-power case**. S1 proper (y_x/i all ± powers of one
  μ = ξ/ξ̄, ξ of norm > 1 prime to ξ̄, any number of primes in ξ) is **not** in Lean, and the Lean proof is z22's
  valuation route, not S1's Gauss-lemma route; the file says both correctly (:7-9, :28-45).

## 2. centre_of_magic_square / centre_not_prime_pow against OpenStatement; names and definitions
- **Token for token:** yes (z32/tokens.py, §Progress). hinj, hsq, hrow, hcol, hdiag, hanti are the six conjuncts of
  OpenStatement (Statement.lean:35-40) in the same order, same binder types; z25 found OpenStatement token for token
  equal to formal-conjectures' MagicSquares.exists_magic_square_squares (LEDGER.md:43), so these are that statement's
  conditions. Only he : m 1 1 = e ^ 2 is added.
- **The choice of e:** e : ℕ is uniquely determined by he (squaring is injective on ℕ; the proof uses
  Nat.pow_left_injective, :657) and exists for every m satisfying hsq (hsq 1 1 gives IsSquare (m 1 1), i.e. m 1 1 =
  r * r). So "∀ e, m 1 1 = e² → P e" is equivalent to "P (√(m 1 1))" and to "∃ e, m 1 1 = e² ∧ P e": e cannot be
  chosen badly, and he is never an extra restriction. e ≠ 0 since 0 < m 1 1, so "p ∣ e" is not trivially true. (Over
  ℤ, as in centre_of_isMSS, e and −e both occur and the conclusion is sign-invariant.) m 1 1 is the centre (Fin 3
  index 1; the diagonals m 0 0 + m 1 1 + m 2 2, m 0 2 + m 1 1 + m 2 0 pass through it).
- **Conclusions vs docstrings and commit message:** they say what is proved: two distinct primes ≡ 1 (mod 4) divide e;
  e ≠ 1 and e not a prime power. The commit message's five bullet descriptions match the statements.
- **Redefinitions / vacuity traps:** the file declares 25 theorems and nothing else (no def, abbrev, instance,
  notation, attribute, set_option, axiom, sorry, native_decide; `decide` only at :184, :334, :649 on closed terms).
  It lives in namespace MagicSquareOfSquares.FewSplitPrimes and opens only MagicSquareOfSquares.GaussValuation, whose
  only definitions are onePlusI, negI, gi, posI (GaussValuation.lean:331, 334, 640, 939) and whose theorem names do
  not include Prime, IsSquare, IsPrimePow, Injective2, star, Associated. No file of MagicSquareOfSquares/ defines
  IsSquare, Prime, IsPrimePow or Injective2. IsMSS (Defs.lean:44) is IsMagic of the nine squares, the eight line
  equations, no distinctness (so not vacuous: the all-ones square satisfies it); IsMagicSquareOfSquares
  (Statement.lean:44) is "every entry a square" plus the same row, column and diagonal conditions (used only inside the proof, :646); IsPrimePow,
  IsSquare and Function.Injective2 are Mathlib's (IsPrimePow.lean:29, Group/Even.lean:57 in the builder's checkout
  0df444a; Injective2 is the same name OpenStatement uses, so it cannot diverge from it).
- **Hypotheses not trivially contradictory:** they are OpenStatement's body; a trivial contradiction would make
  OpenStatement trivially false. Dropping only hinj, m ≡ 1, t = 3, e = 1 satisfies all other hypotheses and violates
  the conclusion (no prime divides 1; e = 1); m ≡ 25, e = 5 likewise (one prime). So distinctness is used, and the
  theorem is not true for a reason that ignores it.

## 3. brunori_of_le_one_split against BrunoriStatement
BrunoriStatement (Brunori.lean:51-53) is ∀ (c a₁ b₁ a₂ b₂ a₃ b₃ : ℕ), IsPythagoreanTriangle a₁ b₁ c →
IsPythagoreanTriangle a₂ b₂ c → IsPythagoreanTriangle a₃ b₃ c → a₁ * b₁ + a₂ * b₂ ≠ a₃ * b₃. The theorem has the same
binders in the same order (explicit, ℕ), the same three IsPythagoreanTriangle hypotheses and the same conclusion
token for token, with one inserted hypothesis H (ℕ-divisibility) on c only. So it is exactly BrunoriStatement
restricted to the c with at most one prime factor ≡ 1 (mod 4): **holds**. I could not read issue #8274 myself (GitHub
access to that repository is not enabled in this session); that Brunori.lean copies the issue rests on z25.
Optional strengthening, not compiled by me (no Lean here), which states the reduction cleanly:
```lean
theorem brunori_iff_two_split : BrunoriStatement ↔
    ∀ c a₁ b₁ a₂ b₂ a₃ b₃ : ℕ, (∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ p ∣ c ∧ q ∣ c) →
      IsPythagoreanTriangle a₁ b₁ c → IsPythagoreanTriangle a₂ b₂ c → IsPythagoreanTriangle a₃ b₃ c →
      a₁ * b₁ + a₂ * b₂ ≠ a₃ * b₃ := by
  constructor
  · intro H c a₁ b₁ a₂ b₂ a₃ b₃ _
    exact H c a₁ b₁ a₂ b₂ a₃ b₃
  · intro H c a₁ b₁ a₂ b₂ a₃ b₃ T₁ T₂ T₃
    by_cases h : ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ p ∣ c ∧ q ∣ c
    · exact H c a₁ b₁ a₂ b₂ a₃ b₃ h T₁ T₂ T₃
    · refine brunori_of_le_one_split c a₁ b₁ a₂ b₂ a₃ b₃ ?_ T₁ T₂ T₃
      intro p q hp hq hp1 hq1 hpc hqc
      by_contra hpq
      exact h ⟨p, q, hp, hq, hp1, hq1, hpq, hpc, hqc⟩
```

## 4. Non-vacuity
Scripts (mine, exact integers, written from the statements before looking at any bundle code):
`z32/nearmiss.py 3000` (0.7 s, ends `# matches`, output z32/nearmiss_3000.txt) and `z32/aux_instances.py`
(< 0.1 s, ends `# matches`, output z32/aux_instances.txt).
- **The main hypotheses cannot be instantiated, and the reason is not trivial.** An instance of all hypotheses of
  no_three_lines_of_le_one_split (with any c) gives three triangles with hypotenuse |c| and a₁b₁ + a₂b₂ = a₃b₃
  (Brunori.lean, brunori_three_lines), i.e. a counterexample to BrunoriStatement, which is open (none with hypotenuse
  ≤ 10⁶, z25). The same holds for centre_of_isMSS and centre_of_magic_square (their hypotheses are the open problem).
  So non-vacuity can only be shown by near misses and by dropping one hypothesis at a time:
  - Five of the six squares at a c with one prime ≡ 1 (mod 4): c = 25, a = 336, b = −600, a + b = −264:
    625 − 336 = 17², 625 + 336 = 31², 625 + 600 = 35², 625 − 600 = 5², 625 − 264 = 19², only 625 + 264 = 889 fails.
    This is the first such near miss (c ≤ 3000: 344 ordered near misses at c with ≤ 1 split prime).
  - Dropping hab: c = 5, a = 24, b = −24: all six numbers 1, 49, 49, 1, 25, 25 are squares, and c has one split prime.
    Dropping ha: c = 5, a = 0, b = 24, likewise. So each of ha, hb, hab is needed, and the six square equations with
    the conclusion false are jointly satisfiable.
  - Dropping H (i.e. c with two split primes) cannot be shown satisfiable without disproving Brunori: say so, do
    not search for it here. No sum relation x₁ + x₂ = x₃ among the x with c² ± x squares for any c ≤ 3000
    (2,659 with ≤ 1 split prime, the same count as z22's r1_check; 341 with ≥ 2).
- **brunori_of_le_one_split:** hypotheses satisfiable: c = 5 with (3, 4) three times (12 + 12 ≠ 12); c = 25 with
  (7, 24), (15, 20), (20, 15) (168 + 300 ≠ 300).
- **centre_of_isMSS / centre_of_magic_square / centre_not_prime_pow:** all hypotheses but distinctness hold for the
  constant squares m ≡ 1 (e = 1) and m ≡ 25 (e = 5), where the conclusions fail; distinctness is what is used.
- **Auxiliary theorems with a satisfiable hypothesis set** (instances, all checked by aux_instances.py):
  pow_mul_inj (p = 5, m = n = 1, x = y = 2); not_dvd_unit_mul (trivial); even_of_eq_sq (2²·3²·1 = 6²); gauss_of_line
  (c = 5, d = 24, P = 1, Q = 7, z = 4 + 3i); not_dvd_two_of_split, split_prime_dvd, exists_split_of_mod_four
  (π = 2 + i, p = 5, c = 5); not_dvd_im (π = 2 + i, Im(π^m) ≢ 0 mod 5 for m ≤ 40); decomp, sq_form, im_form,
  im_sq_form (c = 5, z = 3 + 4i = π², z² = π⁴ = −7 + 24i: σ = 1, M = 1, a = 2, b = 0, Im = 24).
- **Auxiliary theorems that conclude False** (three_terms_lt, three_terms_eq, three_terms, false_of_split,
  false_of_le_one_split): their hypotheses are contradictory by design; each hypothesis is needed:
  three_terms fails for p = 2 (1 + 1 = 2), without h13 (p = 5: 1 + 5 = 6) and without h12 (p = 5: 1 + 4 = 5);
  false_of_split at c = 25, π = 2 + i: the non-zero values Im(z²), z z̄ = 625, are ±336, ±600, with no relation
  x + y = z, the near miss −336 + 600 = 264 being one end short (889).

## 5. Docstrings
- Every headline docstring says the result is a necessary condition and decides nothing open, except
  brunori_of_le_one_split (:572-576), which says "the general statement is not proved" (accurate; see the
  [nit] below for uniform wording). The module docstring (:23-26) says "This proves nothing open" and that Brunori's
  statement stays open. No overstatement found: every "Then …" in :11-21 and :28-48 matches a Lean statement
  (im_form's "n = 2 min(a, b)" describes the witness; the Lean statement only says ∃ n ≤ a + b; fine).
- centre_of_isMSS (:606-609) "Uses the two diagonals and the middle column": checked: α = a² − e² (main diagonal,
  ends a², i²), β = c² − e² (anti-diagonal, ends c², g²), α + β with ends b², h² (middle column b, e, h). Correct.
- [fix] **"Theorem S1" is ambiguous in this repository.** LEDGER.md:86-87 and SELMER_SQUARE.md already have a
  "Theorem S1" (the class 2 in the Selmer group), and LAST_PAIR.md has Lemmas S1-S3. The module docstring gives the
  path (:7-9), but the theorem docstring (:556) and the commit title say only "Theorem S1, prime-power case". Write
  "Theorem S1 of round 8 (`sunit_r1/SUNIT_R1.md`)" wherever it is cited (§7). The attribution itself is right: the
  Lean statement is S1's prime-power case (with "at most one" in place of S1's "only one", which in S1's primitive
  scaling also covers e = 1), and exactly R1.
- [nit] The "in particular e ≠ 1 and e is not a prime power" of the module doc (:21) is proved for the ℕ formulation
  only (centre_not_prime_pow), not for IsMSS; immediate, not an overstatement.
- [nit] FewSplitPrimes.lean is the only file with `#print axioms` lines (:685-689); the repository's audit
  (scripts/Audit.lean) covers them. Harmless (info messages, not warnings); remove for consistency or keep.
- [nit] Root variables p₁ q₁ … in no_three_lines_of_le_one_split and the primes p q in its conclusion share
  letters; harmless, but the LEDGER text should not reuse them.

## 6. CI line count
`cat MagicSquareOfSquares/*.lean | grep -c '^theorem \|^private theorem '` = 1116 in int14_l2 (c5a93de), 1091 at
59077cf: +25. The 25 matching lines of FewSplitPrimes.lean are lines 60, 78, 84, 123, 152, 164, 177, 181, 184, 187,
201, 210, 238, 291, 363, 388, 409, 456, 492, 516, 560, 577, 610, 641, 667: each is the first line of a
declaration; no docstring or comment line starts with "theorem " (module doc :4-51 and the docstrings checked).
- [fix] **Four CI files, not two, must change before CI passes** (ci.yml:36, :64, :65, :68): scripts/declared_theorems.txt
  (1091 → 1116), scripts/audit_line.txt (1836 → 1870), **scripts/audit_output.txt** (`diff <(sort audit.txt)
  <(sort scripts/audit_output.txt)`: 1074 lines now, it must gain the 25 new names → 1099 lines) and
  **scripts/audit_internal.txt** (`diff <(sort internal.txt) …`: 765 lines now; L2's run gives 773 auxiliary and the
  line "AUDIT INTERNAL: 1097 theorems printed by Audit.lean, 773 auxiliary, 1870 in all" → 774 lines). L2's report
  names only the first two. The last two must be regenerated from a container run (the builder's audit.txt is not in
  the tree); I could not regenerate them (no Lean here).

## 7. Verdicts and exact replacement text

### Verdicts (statements; the proofs are the kernel's, per l2.md)
| Theorem | Verdict |
|---|---|
| no_three_lines_of_le_one_split | **holds**: exactly Lemma R1 (z22 §5) in contrapositive form, for c ∈ ℤ; same content as S1's prime-power case (round 8); no primitivity, positivity, c ≠ 0 or distinct \|a\|, \|b\| needed |
| brunori_of_le_one_split | **holds**: BrunoriStatement (Brunori.lean:51) token for token with one hypothesis on c inserted; ℕ formulation of the issue (copy of the issue: z25's check, not re-read by me) |
| centre_of_isMSS | **holds**: IsMSS + nine distinct squares ⇒ two distinct primes ≡ 1 (mod 4) divide the centre root; no primitivity |
| centre_of_magic_square | **holds**: hypotheses = OpenStatement's six conjuncts token for token, plus m 1 1 = e² (e : ℕ unique and always exists) |
| centre_not_prime_pow | **holds**: e ≠ 1 ∧ ¬IsPrimePow e (Mathlib's IsPrimePow; e ≠ 1 is not redundant) |
| docstrings, commit message | **hold with gaps**: [fix] "Theorem S1" ambiguous (the repository's other Theorem S1, SELMER_SQUARE.md); [nit] uniform "decides nothing open" in brunori_of_le_one_split; otherwise accurate, no overstatement |
| CI count | **holds** (1116, all 25 real declarations); [fix] four CI files to update, L2 names two |

### Docstring replacements (FewSplitPrimes.lean)
:556-559, whole docstring of no_three_lines_of_le_one_split, [fix]:
```
/-- **Lemma R1 (review z22 §5; the prime-power case of Theorem S1 of research round 8,
`sunit_r1/SUNIT_R1.md`).** If `a`, `b`, `a + b` are non-zero integers and `c² ± a`, `c² ± b`,
`c² ± (a + b)` are all squares, then `c` has two distinct prime factors `≡ 1 (mod 4)`. No primitivity and
no sign condition is assumed; the hypotheses force `c ≠ 0`. A necessary condition on a hypothetical
seven-square configuration; it decides nothing open. -/
```
:7-9, module docstring, [fix]:
```
This file kernel-checks Lemma R1 of review z22 (`reviews/review_z22.md` §5), which round 8 of the
research session re-derives as the prime-power case of its Theorem S1
(`experiments/research-pairing/sunit_r1/SUNIT_R1.md`; not the Theorem S1 of `SELMER_SQUARE.md`).
```
:575-576, last sentence of brunori_of_le_one_split's docstring, [nit]:
```
`a₁b₁ + a₂b₂ ≠ a₃b₃`. This is `BrunoriStatement` restricted to such `c`. `BrunoriStatement` itself is
not proved; nothing open is decided. -/
```
:607-609, centre_of_isMSS, [nit] (optional):
```
are distinct, the centre root `e` has two distinct prime factors `≡ 1 (mod 4)`. Uses the two
diagonals and the middle column, and of the distinctness only `a² ≠ e²`, `b² ≠ e²`, `c² ≠ e²`. A necessary
condition on a hypothetical square; it does not decide whether one exists. -/
```
If the commit is amended: title "run 14 (L2): kernel-check Lemma R1 (review z22 §5; prime-power case of round 8's
Theorem S1, sunit_r1/)".

### LEDGER
New tier A row, after LEDGER.md:43 (the Brunori row):
> | **Lemma R1 in Lean: the root of the centre of a seven-square configuration, and of a 3×3 magic square of distinct squares, has two distinct prime factors `≡ 1 (mod 4)`** (run 14, 28 November 2026; not released): if `a`, `b`, `a + b` are non-zero integers and `c² ± a`, `c² ± b`, `c² ± (a + b)` are squares, then two distinct primes `≡ 1 (mod 4)` divide `c` (`no_three_lines_of_le_one_split`; no primitivity, sign or distinctness of `|a|`, `|b|` assumed). Hence `BrunoriStatement`, in the issue's formulation, holds for every hypotenuse with at most one prime factor `≡ 1 (mod 4)` (`brunori_of_le_one_split`); and for every `m` satisfying the six conditions of `OpenStatement` (the same hypotheses, token for token) the root `e` of the centre `m 1 1 = e²` has two distinct prime factors `≡ 1 (mod 4)`, so `e ≠ 1` and `e` is not a prime power (`centre_of_magic_square`, `centre_not_prime_pow`; for `IsMSS` with nine distinct squares, `centre_of_isMSS`). Necessary conditions only: `BrunoriStatement` and `OpenStatement` are not decided, and nothing is said about centres with two or more such primes. This is Lemma R1 of review z22 (§5; the tier C row, now kernel-checked) and the prime-power case of Theorem S1 of research round 8 (`sunit_r1/SUNIT_R1.md`; S1 in general is not in Lean); the proof follows z22 (valuations over `ℤ[i]`). Build agent L2; built and audited in a container before CI (no log committed); the five theorems use only `propext`, `Classical.choice`, `Quot.sound`. Reviewed by a separate hostile AI agent (z32): the statements are R1, `BrunoriStatement` restricted to such `c` and `OpenStatement`'s conditions; holds | `FewSplitPrimes`; `reviews/review_z32.md` | not released (run 14) |

LEDGER.md:43, inside the parenthesis, replace "for hypotenuses with at most one prime `≡ 1 (mod 4)` it holds by
Lemma R1, a written proof of review z22, tier C" by:
> for hypotenuses with at most one prime `≡ 1 (mod 4)` it holds by Lemma R1, kernel-checked since run 14 (`brunori_of_le_one_split`, next row)

LEDGER.md:97 (tier C, Lemma R1), replace "read by no person; no source found)" by:
> read by no person; no source found; kernel-checked since run 14, see the tier A row `FewSplitPrimes`)

CHANGES.md, the run-14 audit line (pattern of CHANGES.md:20), from L2's container numbers and my count:
> 1,870 theorems (1,836 before), standard axioms only; 1,116 declared (1,070 public, 46 private), 1,097 printed, 773 auxiliary; only additions to the audit's list.

### CI
- No new job is needed: `lake build` + scripts/Audit.lean cover the file once the four files of §6 are updated
  (declared_theorems.txt `1116`; audit_line.txt `AUDIT OK: 1870 theorems (including auxiliary ones), standard
  axioms only`; audit_output.txt and audit_internal.txt regenerated in the container).
- Optional statement guards (not compiled by me), to keep the statements tied to the repository's definitions if
  either drifts: brunori_iff_two_split (§3) and
```lean
theorem centre_of_openStatement (H : OpenStatement) :
    ∃ m : Fin 3 → Fin 3 → ℕ, ∃ t e : ℕ, m.Injective2 ∧ m 1 1 = e ^ 2 ∧ e ≠ 1 ∧ ¬IsPrimePow e ∧
      ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ p ∣ e ∧ q ∣ e := by
  obtain ⟨m, t, h1, h2, h3, h4, h5, h6⟩ := H
  obtain ⟨r, hr⟩ := (h2 1 1).2
  have he : m 1 1 = r ^ 2 := by rw [hr, sq]
  obtain ⟨n1, n2⟩ := centre_not_prime_pow h1 h2 h3 h4 h5 h6 he
  exact ⟨m, t, r, h1, he, n1, n2, centre_of_magic_square h1 h2 h3 h4 h5 h6 he⟩
```
  (each adds 1 to declared_theorems.txt and to the audit counts). Text-only alternative, no Lean: z32/tokens.py
  (0.03 s here, ends `# matches`): `python3 -I <copy>/tokens.py . | tail -1 | grep -qx '# matches'`.

## What I could not check
- No Lean build here (no .lake, no Mathlib oleans): the kernel facts (build, axioms, 1870) are L2's container run;
  the two optional Lean theorems above are not compiled.
- formal-conjectures issue #8274 could not be read (GitHub access to that repository is not enabled in this
  session); the copy in Brunori.lean rests on z25.
- The builder's audit.txt is not in the tree, so the expected audit_output.txt / audit_internal.txt are not given.

## Final
Written 15:45 UTC. Bottom line: the five headline statements say what the docstrings, the commit message and
the brief say. no_three_lines_of_le_one_split is exactly Lemma R1 (z22 §5), stated for all integers c, and has the
same content as the prime-power case of round 8's Theorem S1. It needs no primitivity, positivity, c ≠ 0 or distinct
|a|, |b|. "At most one prime ≡ 1 (mod 4)" is the classical negation of the conclusion. brunori_of_le_one_split is
BrunoriStatement token for token with one hypothesis on c inserted. The hypotheses of the two centre theorems are
OpenStatement's six conjuncts token for token, plus m 1 1 = e², whose e : ℕ is unique and always exists. The file
redefines nothing, and no name in the statements is shadowed. The main hypotheses cannot be instantiated without a
Brunori counterexample (open), but the theorem is not vacuous: at c = 25 five of the six squares hold, each of
a, b, a + b ≠ 0 is needed (c = 5), and distinctness is needed in the centre theorems (m ≡ 1, m ≡ 25). Verdicts: all
five hold. [fix] cite "Theorem S1 of round 8 (sunit_r1/)": the repository has another Theorem S1. [fix] CI needs four
files updated, not the two L2 named (audit_output.txt and audit_internal.txt as well). Plus nits. Not checked: no Lean
here; issue #8274 unreadable (I rely on z25).
