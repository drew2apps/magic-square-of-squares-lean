> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z24.md` §5 (it reread the main sources through the same summarising reader). This
> folder is committed unchanged apart from this note.**
>
> **Verdict (z24).** Every item the reviewer opened holds: Auel–Singer (arXiv:2609.09351) Theorem 2, Lemma 1.1,
> Theorem 1, Proposition 3.1 (the Hodge diamond is in the author's PDF, missing from the arXiv HTML; `χ(O) = 112` is
> not printed); Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16 (2022), arXiv:1912.08908) Theorem 1.5; the
> Kepler71 statements quoted in §1.5 and §5.2. **Auel–Singer is an unrefereed arXiv preprint (v1, 8 September 2026)**,
> not "published". Superseded: finding 2 (line 31) and §4 (line 458) of `PRIOR_ART.md`, since X5 ≅ V (review z24) and
> `q(X_exc) = 0` with the singular points of the branch locus accounted for (`../xexc_geometry/`). Not opened by the
> reviewer: the items listed in the review §5 ("Not confirmed").

Written by an AI model, not read by a person.

# NOTES for `experiments/exceptional_locus/xexc_prior_art/`

Sub-agent `prior`, 27 November 2026. Task: a literature search on the geometry of the 3×3 magic square of squares
and on the theory the X_exc reduction would use. No computation, no scripts, so there is nothing to run and no run
time. Nothing was sent, posted or pushed; no existing repository file was edited.

## Files

| File | What it is |
|---|---|
| `PRIOR_ART.md` | The report: ten findings, then sections 1 (the surface), 2 (curves and descent), 3 (theory), 4 (one page: known / added / claimable), 5 (added later: unit equations and the centre). |
| `NOTES.md` | This file: how the reading was done, every search and page, what failed, what was not done. |

## How sources were read

- Web pages and PDFs were read with an automated reader that returns a summary written by a small model, not the
  page text. Theorem numbers, figures and wordings are therefore "as returned". Where a second, independent reading
  exists it is said ("two readings"): for Auel–Singer the second reading is the Kepler71 literature note, which
  says it used the TeX source.
- The Kepler71 repository was cloned (depth 1, commit `d18639c2982c981bdf66e9d1c82034b369668aef`, dated 26
  September 2026) into a scratch folder outside the repository and read as text. The notes are in Russian and were
  read by the model directly. Nothing in them was executed.
- Before searching, these repository files were read: `REFERENCES.md` (whole), `PAPER.md` (sections 1, 4, 5 and
  the reference list), `HILL_NOTE.md` (the first two sections), `BARRIER.md` (headers), and every line of the
  repository that mentions "Kepler71" (a search over `.md`, `.py`, `.lean`, `.txt`, `.cff` files).

## Status of what is in the report

- Proved: nothing. This folder contains no argument written out step by step.
- Tested: nothing. No experiment was run.
- Read: the sources in the table below, with the limits stated there.
- This agent's own remarks (not from a source, not computed): finding 2 of `PRIOR_ART.md` (that `X_exc → X5` is
  unramified in codimension one over the normal model, the check `K²(X5) = 32·18 = 576`, and the formula
  `224 − k/4`); the inference that Auel–Singer's genus-5 components are diagonal genus-5 curves; the comparison of
  the brief with the Kepler71 notes in section 1.5. Each is marked in the text.
- From memory (not opened): journal data for Stoll 2007, Stoll's uniform-bound paper and the Bruin–Stoll papers;
  the statement of Faltings' theorems and the consequence for surfaces with `q ≥ 3`; Skorobogatov/Demarche and
  Poonen on the étale Brauer–Manin obstruction; Colliot-Thélène–Sansuc–Swinnerton-Dyer; that the Mordell–Weil sieve
  needs generators.

## Pages opened (26) and what was obtained

| # | Source | Address | Obtained |
|---|---|---|---|
| 1 | Auel–Singer, arXiv abstract | arxiv.org/abs/2609.09351 | abstract |
| 2 | Auel–Singer, arXiv HTML v1, first 100 000 characters (two passes with different questions) | arxiv.org/html/2609.09351v1 | introduction, §1–§4.2.1 |
| 3 | Auel–Singer, arXiv HTML v1, from character 100 000 | same | §4.2.2, §5, Appendix A, bibliography |
| 4 | Auel–Singer, PDF on the first author's page (first 100 000 characters) | math.dartmouth.edu/~auel/papers/docs/AS_magic.pdf | the Hodge diamond, acknowledgments |
| 5 | Stoll–Testa, arXiv abstract | arxiv.org/abs/1009.0388 | abstract, title of v3, DOI |
| 6 | Stoll–Testa, author's PDF (two passes) | mathe2.uni-bayreuth.de/stoll/papers/Cuboidi.pdf | whole paper as summarised |
| 7 | Bruin–Thomas–Várilly-Alvarado, arXiv abstract | arxiv.org/abs/1912.08908 | abstract |
| 8 | Bruin–Thomas–Várilly-Alvarado, arXiv PDF | arxiv.org/pdf/1912.08908 | main theorems, §7 |
| 9 | Beauville, arXiv abstract and PDF | arxiv.org/abs/1303.1910, arxiv.org/pdf/1303.1910 | whole note |
| 10 | Freitag–Salvati Manni, arXiv abstract | arxiv.org/abs/1303.6495 | abstract only |
| 11 | Bremner 1999, journal page | impan.pl (Acta Arith. 88/3) | metadata only; no abstract on the page |
| 12 | Bremner 2001, journal page and PDF | impan.pl (Acta Arith. 99/3), download/product/82367 | whole paper as summarised |
| 13 | Kepler71 repository page | github.com/Kepler71/magic-square-of-squares | README summary |
| 14 | Kepler71 `NOVELTY_CHECK_2026-09-12.md` (raw) | raw.githubusercontent.com | whole note |
| 15 | Kepler71 `SUMMARY_2026-09-12.md` (raw) | raw.githubusercontent.com | whole note as summarised |
| 16 | Kepler71 clone: `FABLE_BOMBIERI_LANG_V_2026-09-15.md` (header, §0, §1.1–1.2 in part, §2–§5), `FABLE_CLOSING_INFINITY_2026-09-14.md` (header, §1(г)–(д), §2.1–2.3 in part), `LITSEARCH_2026-09-12.md` (§3 and the list of what was not found), `FABLE_INTEGRAL_POINTS_2026-09-14.md` (header), `THEOREM_RIGOROUS_PAIRING_126_2026-09-25_FROM_CODEX.md` (header), keyword searches over all notes | local clone | read directly |
| 17 | Stoll, finite descent, arXiv PDF (two passes: characters 0–100 000 and from 100 000) | arxiv.org/pdf/math/0606465 | §1–§7 in summary, §8–§9 in detail |
| 18 | Katz–Rabinoff–Zureick-Brown, arXiv abstract and PDF v3 | arxiv.org/abs/1504.00694, arxiv.org/pdf/1504.00694v3 | Theorems 1.1–1.3 |
| 19 | Stoll, uniform bounds, arXiv abstract and PDF | arxiv.org/abs/1307.1773, arxiv.org/pdf/1307.1773 | Theorems 1.4/9.1, 8.1, Corollary 9.4 |
| 20 | Bruin–Stoll, two-cover descent | arxiv.org/abs/0803.2052 | abstract only |
| 21 | Bruin–Stoll, Mordell–Weil sieve | arxiv.org/abs/0906.1934 | abstract only |
| 22 | Stoll, diagonal genus 5 curves | arxiv.org/abs/1711.00500 | abstract only |
| 23 | González-Jiménez, covering techniques | arxiv.org/abs/1311.5759 | abstract only |
| 24 | Várilly-Alvarado, survey | par.nsf.gov/servlets/purl/10339137 | §4.2–4.3 |
| 25 | Wikipedia, "Bombieri–Lang conjecture" and "Magic square of squares" | en.wikipedia.org | statements, reference lists |
| 26 | thyrgle, blog post of 16 May 2026 | thyrgle.github.io/math/2026/05/16/magic-squares-of-squares-pt1.html | whole post |

## Pages that could not be opened (8)

| Source | Address tried | What happened |
|---|---|---|
| Bremner 1999, PDF | impan.pl download/product/110732; matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf | both failed (client error); the paper was not read |
| arXiv search listing, "magic squares of squares" and "magic square of squares" | arxiv.org/search/?query=... (two queries) | refused to automated readers; the 2024–2026 listing was not searched on arXiv itself |
| dzoba/magic-squares-of-squares | github.com page; `git clone` | page failed; clone asks for credentials |
| García-Fritz–Urzúa, Math. Z. 296 (2020) | a guessed arXiv number (1711.03405) | that number is another paper; not searched further |
| van Luijk, *On perfect cuboids* (2000) | not attempted (PostScript file, link in `REFERENCES.md`) | not read |
| Robertson 1996 | one web search for a free copy | none found; not read |
| Boyer 2005; Guy D15; Sallows; Gardner; Buell | not attempted in this session (statuses in `REFERENCES.md`) | not read |
| A repository of B. Singer cited by Auel–Singer as reference 57 | one web search | not found; the address was not in the text returned |

## Searches made (6 on the web, 1 set inside the Kepler71 clone)

1. `Auel Singer "magic squares of squares" algebraic geometry surface six quadrics Picard rank 518`
2. `"magic squares of squares" 3x3 arXiv 2025 OR 2026 surface "general type" OR "Bombieri-Lang" OR "Brauer-Manin" OR "Chabauty"` (extended mode)
3. `Benjamin Singer "geometric approach" 3x3 magic squares of squares GitHub Dartmouth thesis`
4. `Robertson "Magic squares of squares" Mathematics Magazine 1996 congruent number elliptic curve three arithmetic progressions equivalent formulations`
5. `"magic squares of squares" OR "magic square of squares" Ulas OR Festi OR Browning OR Skorobogatov OR "van Luijk" OR Bruin surface rational points paper`
6. `Brauer-Manin obstruction curves multiquadratic cover of P^1 "(Z/2Z)^" descent "intersection of diagonal quadrics" rational points genus 5 OR genus 17 squares in arithmetic progression Chabauty`
7. (within the Kepler71 clone, not the web) keyword searches: `Теорема A`, `доминантн`, `бомбьери`, `общего типа`, `general type`, `m² + n²`, `удвоенн`, `4422`, `even set`.

Result titles seen in searches but not opened: arXiv:2604.05459 (Hilbert cubes in the squares), arXiv:2512.09170
("Magic Gems"), arXiv:0909.1663 (five squares in progression over quadratic fields), arXiv:2602.03251 (squares in
progression over quadratic extensions), arXiv:2106.08560, arXiv:2112.00230, arXiv:0912.2670, a "Pith Review" page and
a "ProblemHive" page about the problem, the Young Mathematicians Conference 2025 abstract book.

## What failed or is uncertain

- Stoll's uniform bound for rank ≥ 1: the reader returned `8rg + 33(g − 1) − 1` from the theorem and `+ 1` from the
  abstract. Not resolved; both are given.
- The bound of Buell's hourglass search as cited in Bremner 2001 came back garbled and is not reproduced.
- The reader noted that the HTML of Auel–Singer shows five equations where six quadrics are announced, and a
  repeated line; this is a rendering matter that was not looked into.
- Auel–Singer's Remark 1.3 (the degree-256 model over `P^2`) was returned in two slightly different wordings; the
  report states only what both agree on.

## What was not done

- No source was read page by page by a person or compared with its PDF by eye.
- No claim of any source was re-derived or tested; in particular the Kepler71 statements (del Pezzo model, eight
  genus-49 fibrations, the product-quotient argument, the Hodge splitting) carry their authors' status labels only.
- The remarks of finding 2 were not checked on a model of `X5` or `X_exc`.
- The brief's pencils and fibres were not matched, by coordinates, with the fibrations of the Kepler71 notes or
  with the genus-49 components of Auel–Singer's degenerate locus.
- The literature on semi-magic and bimagic squares of squares, on Brauer–Manin for multi-quadratic covers, and the
  expository sources (Boyer, Guy, Sallows, Gardner) were not searched beyond what is listed.
- MathSciNet and zbMATH were not available; citing articles of Auel–Singer could not be listed (the paper is ten
  weeks old).

## Addendum (same day): the coordinator's extra item on unit equations (`PRIOR_ART.md`, section 5)

Pages opened (5 more on the web, and two notes in the Kepler71 clone): Evertse–Schlickewei–Schmidt, arXiv PDF (arxiv.org/pdf/math/0409604; Theorem 1.1, 1.2, 2.1 as
summarised); O. Cain, arXiv PDF (arxiv.org/pdf/1908.03236); K. Brown, MathPages kmath417
(mathpages.com/home/kmath417.htm); V. Ziegler, arXiv abstract (arxiv.org/abs/2609.15487); Wikipedia, "Group of
rational points on the unit circle"; and, in the Kepler71 clone, `FABLE_INTEGRAL_POINTS_2026-09-14.md` (§0, §2,
§3.3–3.4) and `THEOREM_INFINITY_CONSTRAINTS_2026-09-14_FROM_CODEX.md` (§3 statement and proof C).

Web searches (6 more):

1. `Evertse Schlickewei Schmidt "Linear equations in variables which lie in a multiplicative group" Annals 155 (2002) theorem 1.1 bound exp((6n)^{3n}(r+1)) nondegenerate solutions`
2. `"magic square of squares" OR "magic squares of squares" "S-unit" OR "unit equation" OR "S-unit equation" finiteness centre primes`
3. `"S-unit equation" OR "unit equation" "squares in arithmetic progression" common difference OR "common middle term" finiteness Gaussian integers "unit circle" rational points`
4. `linear relations among cosines of "Pythagorean" angles rational points unit circle finite rank subgroup "Mordell-Lang" OR "Laurent" torus "magic square"`
5. `magic square of squares centre "smooth" OR "S-units" OR "finitely many" primes dividing center finiteness theorem Evertse Schlickewei Schmidt application "magic"`
6. `"sum of two squares" representations "2e^2" OR "2n^2" three "arithmetic progressions of squares" same middle term linear relation "S-unit" OR "subspace theorem" OR "unit equation" magic square squares finiteness bounded number of prime factors`

(Six queries; the first only locates the theorem, the fifth and sixth repeat the second with other words.)

Keyword searches in the Kepler71 clone: `evertse`, `эвертсе`, `schlickewei`, `шликевей`, `Laurent`, `Лоран`,
`S-единиц`, `unit equation`, `единичн… окружност`, `unit circle`, `гауссов`. In this repository: `S-unit`,
`unit equation`, `Evertse` over all `.md` files (one unrelated hit, about S-units of a number field in a class
group computation).

Not opened: the Annals page of Evertse–Schlickewei–Schmidt; Tan's paper; Cilleruelo–Granville (arXiv:math/0608109);
Evertse–Győry's book. Not done: no check of the coordinator's derivation or of the claim about vanishing subsums;
the count `n = 5`, rank at most `3r` is this agent's arithmetic.
