> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z20.md` (part 3). This folder is committed unchanged apart from this note.**
>
> **Verdict (z20): holds.** The 23 rows match the reviewer's own reading of arXiv:1509.03234 v1 (through a summarising
> fetch tool; the PDF download was refused) on every item checked: Theorem 2.1, Theorem 3.1, Lemma 2.2, the rank
> identity and filtrations of §2, the §3 pairing formula, §7 and Lemma 7.1. Row 20 agrees by implication (the
> Introduction and §8); the open §5 stage is the fourth descent; row 17 (cone fields "Fisher Sect. 5") is not
> confirmed, and the comment at `scripts/census/g1_full/rank_fisher5.py:206-207` should read "checked here; not a statement
> of Fisher's paper" (not changed in this run). No difference changes a computed result in `scripts/census/g1_full/`,
> `fisher_pairings_rank_one_rows/`, `theta3_18313_120/` or `theta4_719_161/`, where `rank_fisher5`'s step (4) is asserted; in `../../census/theta4_440_279/` that step
> is bypassed and the choice of Lemma 7.1's pair rests on a written argument, which reviews z20 and z18 find correct
> as far as they checked. Only v1 exists on arXiv; the printed version (Math. Comp. 86 (2017), no. 307, 2493–2518,
> doi:10.1090/mcom/3163) was not read.

Written by an AI model, not read by a person.

# NOTES: fisher2017_check

Agent `fisher`, 27 November 2026. A reading task; nothing here is counted, nothing changes the census, no existing
file was edited.

## Files

- `FISHER_CHECK.md`: the check of every statement, hypothesis and section number of T. Fisher, "Higher descents on
  an elliptic curve with a rational 2-torsion point" (arXiv:1509.03234v1; Math. Comp. 86 (2017) 2493-2518) that the
  repository cites: the paper's statements as read, a table of 23 cited items with verdicts, the task's items
  (a)-(i), and a ranked list of differences that could affect a result.
- `NOTES.md`: this file.

There are no scripts, so nothing to run. Time used: about 50 minutes.

## How the paper was read

- Direct download was refused by the sandbox proxy (curl of arxiv.org/e-print, arxiv.org/pdf, ar5iv,
  export.arxiv.org: all 403). So the paper was read through WebFetch, whose answers come from a small model.
- ar5iv HTML (https://ar5iv.labs.arxiv.org/html/1509.03234, 881,019 characters): 18 calls (offset 0 twice) with the offset
  parameter, covering the whole page with overlaps (0, 60k, 100k, 150k, 200k, 250k, 300k, 340k, 400k, 500k, 505k,
  575k, 598k, 600k, 690k, 700k, 800k).
- arXiv PDF (https://arxiv.org/pdf/1509.03234; the tool reported v1, dated 10 September 2015): 2 calls, used as the
  second source for Sects. 2, 3, 4, 5, 7, 8, 9.
- arXiv abstract page (only v1 listed) and the AMS page of the article (volume, year, pages, DOI, revision date):
  1 call each. One web search to find the AMS page.

## What is established, and how strongly

- Nothing is proved here except two one-line remarks, marked in `FISHER_CHECK.md`: the swapped form of Lemma 2.2
  (depends on Lemma 2.2 and rank E = rank E') and the independence of the pairing sum from the scaling of f
  (depends on Hilbert reciprocity).
- Read with 2 sources (ar5iv and PDF agree): the definitions of S_m, S'_m; Theorem 2.1; Lemma 2.2; Theorem 3.1; the
  Sect. 3 pairing formula and S(C, f); Sect. 4's Sel(m) and Theta_m(alpha_1, beta_1) = <alpha_m, beta_1>; (19);
  Lemma 7.1; Theorems 7.2-7.4; Sect. 8's bound; Sect. 9's limit at C_4.
- Read once only: Examples 10.1-10.3, Sect. 6, Theorem 9.1, Remark 9.2, Remark 2.3, Lemma 4.3.
- Verdicts over the 23 table rows: 15 agree; 5 differ in wording, attribution or location only (rows 3, 6, 8, 11,
  15; row 11 agrees in use); 1 not confirmed (row 17); 2 agree in part with a part not confirmed (rows 20, 21).
  No difference was found that changes a computed result.

## What failed

- Direct download of the paper (403 from the proxy).
- The first ar5iv listing placed equation (25) ambiguously (after the heading of Sect. 8); two later readings
  (ar5iv at offset 598k, and the PDF) put it at the end of Sect. 7, after Theorem 7.4.
- The two sources disagree on which stage of Sect. 5 solves a conic over L = K(sqrt(b/xi_1)) (third or fourth);
  left open, not used by the repository.

## Not done

- The Math. Comp. version was not read; its numbering was not compared with v1.
- The paper's text was not seen verbatim; no proof was checked; the origin of the Sect. 3 formula was not traced.
- No formula was checked numerically.
- The citations repeated in `reviews/*.md` and `CHANGES.md` were not gone through line by line.
- For the nine curves of `experiments/census_extended/fisher_pairings_rank_one_rows/`, whether b is a non-square was not checked.
