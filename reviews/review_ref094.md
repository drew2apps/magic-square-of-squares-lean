> Integrator's note (DOCS, integration INT095, 24 December 2026 (UTC); written with Claude, an AI model): the report of REF094, the separate pre-publication AI referee (23 December 2026, 12:05 to 12:20 UTC) of the documents of 22–23 December 2026 as prepared by INT094. Copied from the conductor's research folder of 23 December 2026 (`research_1223/ref094.md`; sha256 `cc2cf2b87553d2be18f8a7e9fc4800f4d2ebf2294c38919b9a18d91b5873a976`) with only three machine path prefixes, in the list of its integrity check, written `<workspace>/`. **What it judged:** the EARLIER tarball of that work (sha256 `8c78164c...476b5`, the commits `d41e5d0`, `a21f2e0`, `ecd6e3a` on `2db7488`), not the tree `d094c` that this repository received (commit `18da90f`); `d094c` was not re-refereed. **What of its MUSTs is visible in `d094c`** (checked by DOCS in the files named): MUST 1 (the `[skip ci]` marker on commits that change programs) concerns commit messages of the earlier commits; `d094c` is one commit whose message carries no marker. MUST 2: `docs/SURFACE_W.md` §5, "Coverage, as computed", says that only 7 fibres lie in the scope of the written reduction and gives the 60 CM-odd fibres and the unreviewed `fib13` count (34, not 13): present. MUST 3: the closure theorems for the non-CM factors are named beside (U) in the head of `LEDGER.md`'s section "The surface W, continued", in `docs/SURFACE_W.md` §5 ("What remains"), in `CHANGES.md` (the entry of 23 December 2026) and in `docs/GLOSSARY.md` (row "(3″); (U)"): present. MUST 4: that entry of `CHANGES.md` now reads "no earlier statement except the marked replacements below" and names them: present. **Not checkable:** the report says that the exact texts of its 4 MUST, 9 SHOULD and 3 NIT are in its hand-back message; that message was not found, so the exact SHOULD and NIT texts, and whether each was applied, could not be checked. The integrator's log of that work is the conductor's `research_1223/int094.md` (not in the repository). The referee committed no programs, so there is no `reviews/checks/ref094/`. Its verdicts are an AI referee's, not a person's.

# REF094 referee report (d094 = 2db7488 + d41e5d0 + a21f2e0 + ecd6e3a)

Written with Claude (an AI model). Pre-publication AI referee; nothing edited in the tree, nothing sent or pushed.

**Verdict: publish after fixes** (no FATAL; 4 MUST, 9 SHOULD, 3 NIT). Started 12:05 UTC, final 12:20 UTC, 23 December 2026.

## Checks done
- Tarball sha256 8c78164c...476b5 confirmed; pax comment ecd6e3a; unpacked tree == `git archive d094` (diff -rq empty).
- Unpacked: verify_manifest "MANIFEST OK: 9177 files"; quick.sh "quick: ALL OK" (28 steps); check_review_texts_applied
  "ALL APPLIED (102 placements of 65 texts)" + selftest OK; check_tiers (+selftest) OK; check_links OK.
- research.yml surface-w steps dry-run in a clone of d094: twist_local, fibre108 (+selftests), review texts, selftest, tree clean; 40 s.
- Five README reruns (all equal): degenerate_sym run_all.sh (31 s, 10 logs equal) + check_lemmaN (mismatches = 0);
  degenerate_f cert_f.py (16 s, = cert_f.log) + boxf_qt.py 3 (= K3 json); parity/inputs sym46+sym46b (3 s) + pari_caveat
  stab (= out); m4a_box cov.py (34/37/51/27/13/7); twists_c4 cert_fk.py 17 (= cert_fk17_rerun.log; the original
  cert_fk17.log differs only in its label "L + log 2" vs code's "L + 2 log 2", same margins: rev_c4k SHOULD 6, listed
  as not done) + c4check (counterexamples []); swap a2pseudo (8 of 134).
- Integrity: 0 of 639 CITED_FILES paths changed; no D/R; ROADMAP.md absent; no <workspace>/, <workspace>/, <workspace>/ paths, subagent,
  AGENT_TASKS in added lines; all new .py/.md/.sh/.gp/.lean carry the authorship line; no .pkl/.bin; one .xz (logged);
  trailers exact on all three commits. Review copies in reviews/ = originals + note + `<workspace>/`; history reports =
  originals (rankstones: one backslash, noted).
- Reviewer texts, word for word (own normaliser, texts taken from the original reports, not reviews/ copies): rev_parity
  M1, M3; rev_c0sym MUST-2, MUST-4 (record), SHOULD-1; rev_b3box M1, M5; rev_c4k MUST 1, SHOULD 10; rev_wildC LEDGER
  replacement and SURFACE_W §2 bullet: all present. rev_parity M2: ">= 72" -> ">= 66" stated and justified in LEDGER,
  rankstones note, history README and the checker (the review's own F-TOOL lists 66, 67, 69 and its own "Tool caveat"
  says >= 66): acceptable.

## Fixes: see the handback message (same text).

## Fixes (summary; exact texts in the handback)
- MUST 1 CI marker: drop "[skip ci]" from ecd6e3a (programs, checkers, outputs; CONTRIBUTING.md l.179-180), and from a21f2e0 if docs093 is unpublished (Lean + programs).
- MUST 2 SURFACE_W §5 coverage: add "only 7 in the scope of the written reduction" and the 60 CM-odd unclosed fibres (fib13, unreviewed: 34 not 13).
- MUST 3 "(U) is what is left": add the missing closure theorems for non-CM factors (rankstones l.277) in LEDGER head, SURFACE_W §5, CHANGES, GLOSSARY.
- MUST 4 CHANGES "no ... earlier statement ... changes": false (Negative-results sentence, SURFACE_W §2, THEOREM_108 threshold replaced).
- SHOULD 1-9, NIT 1-3: see handback.
