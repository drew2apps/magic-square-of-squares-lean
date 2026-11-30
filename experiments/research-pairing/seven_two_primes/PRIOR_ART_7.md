# Prior art for seven squares with two primes in the centre root

Written by an AI model, not read by a person. Sub-agent `sev`, 28 November 2026. Sources were read through
automated readers (a page reader that returns a summary; the GitHub file reader, which returned full text).
Nothing was run from other repositories. No priority is claimed for anything in this folder. Names as changed in run 15
(review z38): Lemma HgA (A), Theorem HgSide (M).

## 1. What was searched

- Zenodo record doi:10.5281/zenodo.21910218 (landing page only; **the PDF was not opened**).
- github.com/uwe-schwarz/magic-squares-of-squares at commit d35c18f: `research/prime-support/README.md`,
  `hourglass-sunit.md`, `two-block-exponent-one.md`, `literature-audit.md` read in full. **Not read**:
  `block-balance.md`, `squarefree-semiprime.md`, `composite-blocks.md`, `three-block-squarefree.md`,
  `three-block-p2qr.md`, the scan notes and all code.
- Two web searches (phrases: magic hourglass + prime power / semiprime / two primes / Gaussian integers; three
  Pythagorean triangles with a common hypotenuse and `a₁b₁ + a₂b₂ = a₃b₃`). They returned Cain (arXiv:1908.03236),
  Woll (arXiv:1809.03067), MathPages kmath417 and kmath511, Hill (arXiv:2510.08286); none was opened in this
  session (kmath417 was read by sub-agent `s2`, see `../sunit_r2/PRIOR_ART_S.md`). No arXiv, MathSciNet or zbMATH
  search by subject was made. Brunori's own text was not located.

## 2. Voronsbekher (Zenodo, 13 August 2026)

As the landing page describes it: a magic hourglass of squares has no centre `e²` with `e` a prime power or a product
of two distinct primes; consequence for 3×3 squares. The page says nothing on `p^a q^b` with an exponent above 1.
According to the audit in uwe-schwarz's `literature-audit.md` and `hourglass-sunit.md` §7 (their reading, not mine):
the prime-power case is by distinct `p`-adic valuations; the semiprime case reduces to `A⁴ − 3A²B² + B⁴ = w²` and a
rank-zero curve (LMFDB 80.a2). **So `e = p^k` and `e = pq` for seven squares are prior art; `p²q` is not treated there.**

## 3. uwe-schwarz, `hourglass-sunit.md` (AI-generated; from 20 August 2026)

Read in full. It contains, for three offsets with a relation of type 111 (the hourglass) or 211:
- §2: for every prime the largest exponent among the three primitive hypotenuses occurs at least twice (this is
  step U of S2), with the decomposition `h₁ = gAB`, `h₂ = gAC`, `h₃ = gBC`;
- §3: the paired `S`-unit form `Σ c_i(x_i − x_i⁻¹) = 0`;
- §4: if the orientation signature is "coherent" then `g = 1` and an exact identity `K = ±X̄` holds; and every 111 and
  every 211 relation is incoherent (a "frustrated orientation cycle");
- §5: with two prime-power blocks, a 111 relation in which every local index is 0 or extreme is impossible
  (Voronsbekher's computation applied to blocks); the text says that this section does **not** exclude an
  intermediate index, and refers to `two-block-exponent-one.md` for the full two-block centre;
- §6: exact scans (no 111 or 211 relation with primitive hypotenuses up to `5.5·10⁶`).
It states that it is not a proof of nonexistence. **For the hourglass alone with an intermediate index (our
shapes with a vector strictly inside a side or the box) it proves nothing.**

Review z38 (run 15) read the file in full at the same commit. For two primes, §4's
incoherence theorem is S2(b)'s condition '`v_c = (α_c, −l)` or `β_b < 0`' in shape 2b and is automatic in shape 2a;
§5 covers only supports with every index in `{0, k} × {0, l}`. It closes none of the supports of this folder or of
`../hourglass_long_shots/`.

## 4. uwe-schwarz, `two-block-exponent-one.md`

Read in full. Its theorem is for the full square (four offsets): no centre root `p^k q^l`. It uses two relations
at once (§10 "coupling the two edge relations", then a rank-zero curve). Ingredients that overlap with this folder:
- §4, §6, §10: exact identities of the form "three residual squares `= n·B̄`" for the three offsets that are units at
  one prime, with `n` an integer: this is Lemma X (one relation each). In the **dominant** block the quotient has
  absolute value 1 (§10, `|δ| = 1`), by the size bound and parity. Our Theorem HgSide(b) (`μ ≠ ±1`) is a different statement:
  it says that the side family cannot occur with quotient `±1` at all; with their remark it gives "the block on
  whose side the three vectors lie is not dominant" (`q^l < p^k` in the σ-side family).
- §9: "exactly one of `r − s`, `r + s` is divisible by `p^{2h}`" and "exactly one of `r, s`": this is the factorisation of
  Lemma HgA, used there for a normal form and residue conditions (`p ≡ 1 mod 24`, a fourth-power residue condition),
  not for size inequalities; §9 says the normal form "does not by itself yield a contradiction".
- `README.md` mentions "factorized axis … bounds" in `three-block-p2qr.md` (not read): the factorised size bound
  of Lemma HgA may be there for three blocks. **So Lemma HgA's factorisation is in that repository; whether its
  use as a size inequality for one relation and two primes is there, I cannot say (files not read).**
- The condition "`3/2` or `3/(2ν)` is a fourth-power residue" (§9) is of the same kind as HgSide(b') (`μ` a square mod `p`).

## 5. What is and is not in the sources read

| statement of this folder | status in the sources read |
|---|---|
| seven squares, `e = p^k`, `e = pq` | Voronsbekher; uwe-schwarz §5; S1, S2(d) |
| step U (two vectors on each side) | uwe-schwarz `hourglass-sunit.md` §2 |
| Lemma X (exact identity, one relation) | uwe-schwarz `two-block-exponent-one.md` §4, §6, §10 (in the nine-square proof) |
| Lemma HgA factorisation (`r ± s`, `r`, `s`) | uwe-schwarz §9 (as divisibility); as a size bound: not in the files read |
| Theorem HgSide(b): quotient `≠ ±1`, not a square (second-step factorisation `X⁴ ∓ Y⁴` modulo `π^{2(k+α)}`) | not found |
| seven squares, `e = p²q`, `p⁴q`, `k + l ≤ 5` | not found; `README.md` and `literature-audit.md` state the two-block result for nine squares only |
| seven squares, `p^k q^l` in general | open in every source read, apart from small exponents: github.com/Igkerdouki/magic-square-congrua (public 7 Sep 2026; computer-assisted, unaudited) claims no seven-square configuration with centre root `p²q` (all primes), and `p³q`, `p²q²` partially (12 and 78 relations open) (review z44) |

"Not found" means: not in the files listed in §1 as read. It is a bounded negative search.
