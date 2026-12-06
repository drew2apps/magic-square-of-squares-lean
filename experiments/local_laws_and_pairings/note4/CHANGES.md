Written by an AI model, not read by a person.

# Changes from revision 3 (`../note2/PAIRING_FORMULA_3_2026-11-27.md`) to revision 4 (`PAIRING_FORMULA_4.md`)

27 November 2026 (UTC). "z13-R3" is the last section of `reviews/review_z13.md` (the follow-up review of revision
3); "z13 finding k" is the numbered list of z13's first review; "brief" is the coordinator's task list.

## A. Corrections asked for

| # | Change | Where | Answers |
|---|---|---|---|
| 1 | The false sentence "the conic that omits `u_j` ... its tangent form (over a fixed linear form) is `f_j`" is removed. New text: under FSS's normalisation `l_u/l_w` has class `T_2`, FSS's `f` is `(l_v l_w, l_u l_w, l_u l_v)`, which is `(l_u, l_v, l_w)` times the common factor `g = l_u l_v l_w`, and `g` changes the pairing by `(g, b_1 b_2 b_3) = 1`; so (1) holds. | 1.3, T1 | z13-R3 item (5); brief 1 |
| 2 | "The only one of the three defined over `K(θ_j)`" is removed; the intrinsic reason is given (the conic omitting `u_j` is the quotient of the covering by `R ↦ T_j − R`). | 1.3, T1 | z13-R3 item (5), note; brief 1 |
| 3 | Prior art: the sentence "2303.05058 is the correct one" is withdrawn. Both abstract pages were opened: arXiv:2303.05059 is S. Zhang, *On a comparison of Cassels pairings of different elliptic curves* (the paper the first note described; its number there was right); arXiv:2303.05058 is Z. Wang and S. Zhang, *On the quadratic twist of elliptic curves with full 2-torsion*. Both are listed with what each does. | 8 | z13-R3 "Prior art"; brief 2 |
| 4 | Section on tests: the 720 lines are given as 90 distinct cases (24 + 66) and the 1,434 as 154 (109 + 45); "agree with the committed values" is replaced by "with `ct08`'s numerical values stored by z12, which z12 found equal to the linear extension of `rank_second`"; it is said that on `E_LU` all 316 rows of tuple classes were skipped. | 5, items 3 and 4 | z13 finding 5; z13-R3 "Not applied"; brief 3 |
| 5 | `shape.txt`: the committed `../note2/shape.txt` already has the fourth example line (the repository regenerated it when it committed the note; `../note2/NOTES.md`). Rerun today: `shape.py` reproduces the committed file exactly. The note now gives the three counts per curve and says "`b_r = 1`" instead of "`b_r = ±1`" (`b_r = −1` does not occur in `Sel²`; z13's first review, Part 3). No new `shape.txt` is written here, because existing files are not to be edited and the committed one is correct. | 5, item 5 | z13 finding 6; brief 3 |
| 6 | The `S′`-membership step: before formula (2) or `Θ` applies to `(1, 2mn, 2mn)` at a ratio where `m² + n²` is not a square, the class must lie in `S′` (a Legendre condition; never for `m, n` both odd); z13's counts 32 of 93 and 16 of 32 and z16's proved criterion for `4 | mn` are quoted. | 6, last item | z13 finding 9 (the part not applied); brief 3 |
| 7 | `h2_check.py` rewritten: it loads `cassels.py`, `sel.py` from `../explore3/` and `closed_formula.py`, `isogeny_part.py` from `../note2/` by explicit path inside the repository, uses no `/tmp` path, runs as `python3 -I experiments/local_laws_and_pairings/note4/h2_check.py` from the repository root, is seeded, ends with `# matches`. Output regenerated (`h2_check.txt`): the five lines of revision 3's `h2_check.txt` are reproduced exactly (32/32; 64; 64; 256; 512), and `S′`, `Θ` are checked on the same curves. The dependency on `pipeline.py` (which needs the session's folders) is removed by computing the Selmer basis in the script. | `h2_check.py`; 5, item 2 | z13-R3 item (4); brief 4 |
| 8 | Header: the note is reviewed by z12 and z13 (AI reviewers); "not read by a person" kept; it also says that revision 4 itself is unreviewed. | header | z13-R3 last line; brief 5 |
| 9 | "Matrices of Legendre symbols" now mentions the 2-adic entries. | 4, remarks | z13 finding 10 (note); z13-R3 "Not applied", note |
| 10 | The heading "from the reviewer's separate search" is dropped (that search was the coordinator's, not z13's). | 8 | z13-R3 "Prior art", note |
| 11 | Prior art made precise: what (2) adds to Cassels 1998, FSS 2010, Fisher 2022, Fisher 2017; the Halbeisen–Hungerbühler curves compared with `E_08`, `E_LU`, `E⁺`, `E⁻` by a script (`prior_art_curves.py`); the search for a "part II" reported (nothing found; searches listed); Wang, Wang–Zhang, Zhang, Mokrani. Novelty statement: "no source found in the searches listed". | 8 | brief 6 |
| 12 | Restructured as a self-contained write-up: hypotheses first (coprime `m > n`, primitive triple, squarefree representatives, H2 with its necessity example), inputs T1 to T4, statement, proofs, `S′` and `Θ`, tests with distinct counts, what is not proved. The mixed curves are one paragraph. | all | brief 7 |

## B. Changes made while checking the proofs (not asked for by a review)

| # | Change | Why |
|---|---|---|
| B1 | Lemma 2(a) is written with four cases (`v(x) < 0`; `v(x) ≥ 1`; unit `≡ C²`; unit `≢ C²`). Revision 3 had three, with `v(x) < 0` covered only implicitly by "otherwise". | Exposition (z13's first review had written the case out). The statement is unchanged. |
| B2 | Lemma 2(b) treats the points with `u = ±A`, `u = ±C` (a component vanishes) in a separate line. | Revision 3's case list assumed non-zero values. Statement unchanged. |
| B3 | Good primes: "`δ` is a unit, being squarefree" is replaced by "classes of `Sel²` are unramified at `p`, and the representative is squarefree". | Squarefree alone does not make `δ` a unit at `p`; the conclusion is the same. |
| B4 | Good primes: the reason for smoothness (four distinct singular members of the pencil) and for `T ≠ 0` is written out. | Was asserted; z13 had checked it. |
| B5 | (iii): the 2-adic case says explicitly that `C + A ≡ 2 (mod 4)` and H2 then gives `32 | C − A`; the congruence "modulo 16" for `(u + C)/(u + A)` is kept and the valuations are written. | Revision 3 said "mod 32 by H2" without the step. |
| B6 | It is stated that (iii) and (iv) hold "at every point where the forms do not vanish". | Precision. |
| B7 | The Proposition of section 4 states that H2 is used (Lemma 1 at 2) when `A` is odd, and that z13's observation outside H2 is unexplained. | Revision 3 did not say where H2 enters the description of `S′`. |
| B8 | Section 1.1 states `A even ⇒ 4 | A`, used in Lemma 2(b), and the assumption "pairwise coprime". | Used silently before. |
| B9 | One exact relation found while comparing curves: `E_08/⟨(0,0)⟩` is `Y² = X(X + m⁴)(X + n⁴)`, which at square-type ratios is Halbeisen–Hungerbühler's `Γ_{m²,n²}`. | New observation (algebra by hand; PARI isogeny classes at 12 ratios). |
| B10 | Revision 3's sections 5 and 7 are merged into section 6 (tier D) and shortened; the sentence that pointed to EXPLORATION_4 §2 as "answering the question better" is dropped, because review z15 found that reading too strong (see `../explore_rev/`). | Consistency with the corrected exploration notes. |

No proof step of revision 3 was found to be wrong; B1 to B8 are gaps of exposition.

## C. From the reviews, not applied, and why

- **z13 finding 11 / tier:** matching the assignment of T1 to a numbered statement of Cassels 1998. Not done: Cassels
  1998 could not be opened (not on arXiv); the match is to FSS 2010 §3 and Theorem 5.2 only, through z13's reading.
- **z13-R3 item (6), note** (the tuple can be removed when `E(ℚ)` is known): applied as a parenthesis in section 6;
  the unverified pointer to EXPLORATION_4 was removed rather than verified.
- **`two.py`, `two2.py`** were not rerun (they need the pilot's `t10_*` files in the working folder); the distinct
  counts 90 and 154 are z13's (`reviews/checks/z13/claims_z13.txt`), not recomputed by me.
- **`closed_formula.py`, `isogeny_part.py`, `shape.py`, `radical.py`** of `../note2/` were rerun today as described in
  `../note2/NOTES.md`; outputs identical to the committed files (apart from PARI's one-line banner). They were not
  rewritten to run with `-I` from the repository root, since only `h2_check.py` was asked for and existing files
  are not to be edited.
- **PARI's `ellrank` uses Fisher's 2022 formula:** taken from the brief, not checked.
- **Mokrani's thesis:** not found; **the "part II" of the Pythagorean-pairs series:** not found (searches listed in
  section 8); the arXiv author listing could not be opened (rate limit).
