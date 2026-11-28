<!-- Copied by the integrator I13 (run 13): the run-13 part of the report of W1, the AI agent that wrote the checking sheets in audit/. It is not a review; its findings (two fixes, three nits) are applied in run 13 (CHANGES.md). -->

# W1 report (run 13): audit sheets for the nine open ratios

Written by an AI model (W1), not read by a person.

Started: Sat Nov 28 05:09:41 UTC 2026

Task: audit/SECOND_DESCENT_SHEET.md, audit/THEOREM_A_SHEET.md in worktree int13_w1 (branch run13_w1); conductor proposal reports/w1_census_proposal.md. (The text above this line is the run-4 w1 report, kept.)

## Sources read (05:10-05:40 UTC)
SECOND_DESCENT_CHAIN.md (all), SECOND_DESCENT.md (all), GAUSS_DESCENT.md (all), LEDGER.md (all), LAST_PAIR.md
(sections 1-12, 15 head, 18), REFERENCES.md (all); bundles: experiments/r12a/REPORT_R12A.md and local_bf.py docstring,
experiments/r12e/NOTES_R12E.md and e_theta.py header, experiments/research-pairing/theta4_440_279/NOTES.md and
theta4_E1.txt, ROUND6_NOTES_2026-11-27.md, roadmap-i/NOTE_FOR_CONDUCTOR_R12_CP1.md and CP2.md. Every Lean name cited by
SECOND_DESCENT_CHAIN.md was grepped: all exist (sigma_involution is in G1Sigma.lean, the others as cited), and the ones
checked are in scripts/audit_output.txt.

## Findings so far (writer's notes, not a review)
- [fix] REFERENCES.md:67 gives the authors of arXiv:1602.04097 (Forum Math. Sigma 7 (2019) e31) as "Creutz, Viray,
  Voloch". The paper is by S. Checcoli, F. Veneziano, E. Viada (checked on arxiv.org/abs/1602.04097 and the journal's
  page; doi:10.1017/fms.2019.20), as LAST_PAIR.md section 5 and LEDGER.md tier E say. Replacement for the first cell:
  "Checcoli, Veneziano, Viada, Forum Math. Sigma 7 (2019) e31, doi:10.1017/fms.2019.20, arXiv:1602.04097".
- [fix] Modularity, Carayol, Atkin-Lehner, Kolyvagin (with Gross-Zagier, Bump-Friedberg-Hoffstein, Murty-Murty), used
  for (440,279)/(719,161) and called "(tier E)" in LEDGER.md:109, have no row in LEDGER.md tier E and no entry in
  REFERENCES.md. Cassels 1998 and Skorobogatov 6.2 have a tier-E row (LEDGER.md:144) but no REFERENCES.md entry;
  Cremona-Prickett-Siksek 2006 likewise (LEDGER.md:135, 143).
- [nit] SECOND_DESCENT_CHAIN.md:53 says the special cases of step 8 are "[by hand] in SECOND_DESCENT.md §3". Section 3
  (SECOND_DESCENT.md:41-56) does not treat P = O, x = 0, 2rx + A = 0 or x(P) = x(T); section 7 (line 182) only lists
  them as steps to check. The only treatment is in code: second_exact.py:229-251 (x(T) and -A/(2r) added as
  candidates, x = 0 skipped, t = 0 always tested). The sheet says so.
- [nit] LAST_PAIR.md:451 (section 18) says genus(C) >= 2 and deg C <= 96 "rest on the prose of section 4"; they are
  proved in section 3 (Lemma 2 and the paragraph after it; Lemma 3); section 4 is the table of numbers.
- Note: the two Theta_4 computations (r12e, theta4_440_279) are by two separate AI sessions but run on the same
  repository modules (scripts/g1_full/rank_indep.py, rank_fisher5.py, rank_fisher_theta4*.py; r12e through
  experiments/conductor-t11/t11_lib.py, which imports them). They are not independent implementations.

## Timings (05:12-05:30 UTC; my worktree, nice, one process at a time, 2 cores shared, load 3-5)
All outputs identical to the committed files (diff empty or `# matches`): indep_class.py on the nine 92 s; --selftest
329 s; indep_fourclass.py 0.1 s; second_exact.py 4.8 s; indep_rank.py --ainvs (440,279) 0.2 s; indep_rank.py
magma_second_ranks.json 4.0 s; rank0_ct.py + --negative 7.4 s; lball_exact.py --all 62.9 s; exact_last_pair.py 9.6 s;
--negative 225 s; tuple_descent.py magic 627,364 0.9 s; gauss_descent.py --pmax=200 on the nine 237 s (the nine lines
of gauss_descent_157.txt); tuple_descent.py batch on the nine 1.7 s (the nine lines of tuple_123.txt); indep_rank.py
--selftest 1.2 s. Log: /home/claude/conductor/w1_r13/timing.log. The __pycache__ folders these runs created in the
worktree were removed; git status shows only audit/. Bundle scripts were not run by me (z18, z21 run them).

## Deliverables (05:30 UTC)
- /home/claude/conductor/int13_w1/audit/SECOND_DESCENT_SHEET.md (86 lines) and audit/THEOREM_A_SHEET.md (67 lines),
  committed on run13_w1 as 71b48f1 ([skip ci]); nothing else in the worktree changed.
- /home/claude/conductor/reports/w1_census_proposal.md (for the conductor): the nine ratios (what closes each,
  weakest link, pending), what a count would and would not mean, options 0, 1, 1', 2 with exact LEDGER, README and
  CITATION.cff wording, knock-on edits, and the small fixes.
- More [nit]s found: LAST_PAIR.md:25 states the partner step for (991,263) without t != 1 (partner_forms_half needs
  it); t = +-1 is no solution there (2S N(gamma4) = 4S = 8*725^2, not a square), one line, not written. The 18 of
  LEDGER tier B rest on outside programs for ranks; the class step of the seven has been run by no outside program
  (Magma's two-cover descent was run on 42 finished curves of other ratios, GAUSS_DESCENT.md section 4): stated in the
  proposal, not as a finding.

## Final (05:37 UTC)
- Committed on run13_w1 (local only, not pushed): 72675ee "run 13 (W1): checking sheets for the nine open ratios,
  audit/ (no count changes) [skip ci]" (amended from 71b48f1 after a proofreading pass); two new files only:
  audit/SECOND_DESCENT_SHEET.md (86 lines; asked: at most ~80) and audit/THEOREM_A_SHEET.md (66 lines; asked: ~60).
- Conductor file: /home/claude/conductor/reports/w1_census_proposal.md (not in the repository).
- The sheets mark r12a (z21), r12e and theta4_440_279 (z18) "under review"; r12a addresses item 1 of the chain's
  "What a reader has to check", the two Theta_4 computations item 3 for (440,279)/(719,161). z21's interim verdict on
  r12a is "holds"; z18 has no verdict yet (interim: deduction holds; a gap in r12e's orientation closed by a written
  repair). The proposal quotes both as of 05:35 UTC; the conductor should refresh that paragraph when they finish.
- Findings: [fix] REFERENCES.md:67 (CVV authors); [fix] LEDGER.md:109 (tier-E references missing for modularity and
  Kolyvagin; Cassels 1998, Skorobogatov, CPS missing from REFERENCES.md); [nit] SECOND_DESCENT_CHAIN.md:53 (special
  points not in SECOND_DESCENT.md section 3); [nit] LAST_PAIR.md:451 ("section 4" for section 3); [nit] LAST_PAIR.md:25
  (partner step for (991,263) without t != 1; t = +-1 is excluded by 4S = 8*725^2 not a square).
- Not done: no Lean build (no toolchain in this container); bundle scripts not rerun by me (z18, z21 did); the Sage
  route of LAST_PAIR.md section 8 not timed (times quoted from section 8).
