# Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 (release 0.10.0).
# Release 0.9.2 (R092): that the replacement texts of the four reviews occur verbatim where their claims now live.
# Supports the LEDGER row "every row (the reviews' wording)" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from the repository root.
# 23 December 2026 (INT094, after 0.9.2): also the replacement texts of the six reviews of the research of 22-23 December
# 2026 (rev_c0sym, rev_108f, rev_parity, rev_b3box, rev_wildC, rev_c4k), in LEDGER.md (section "The surface W,
# continued", and the row "Negative results (surface W)"), docs/SURFACE_W.md, one write-up and one program of surface_w/,
# and the integrator's notes of the reports in history/surface_w_2026-12-23/ (CHECKS23 below).
"""INT010: check that the replacement texts of the four reviews of the surface W occur verbatim in the files they were
applied to, as check_revb_applied.py did for REV-B in 0.9.1. Each text is extracted from the review's own copy in
reviews/ (the first blockquote, or the first "..."-quoted passage, after an anchor of the finding), so a change of either
side is caught.
R092 (release 0.9.2): the placements follow the restructure: where the claim now lives (LEDGER.md's rows of the section
"The surface W", docs/NOVELTY.md section 2.19, the write-ups kept in experiments/exceptional_locus/surface_w/) and the
research reports kept in history/surface_w_2026-12-08/, where INT010 had applied them. LEDGER and NOVELTY write the
texts in their own notation (tau as `τ`, != as `≠`, x^4 as `x⁴`, backticks for symbols), so both sides are compared
after one normalisation: blockquote marks, backticks, asterisks and every space dropped, those symbols written in ASCII,
a backslash before a bar read as the bar. A one-word change still fails.
usage (from the repository root): python3 -I -B experiments/exceptional_locus/surface_w/check_review_texts_applied.py
Exit 0 and last line 'ALL APPLIED (...)' when every text is found; with --selftest a planted one-word change in a target
must be refused (exit 0 when refused).
INT094 (23 December 2026): CHECKS23 adds the six reviews of 22-23 December 2026. Two more extractors: 'between' (the
text between an anchor and an end mark) and 'bq2' (the second blockquote after the anchor); a text with '...' (the
review's own ellipsis for "the report's text here") must occur part by part, with a leading enumeration '1.' dropped.
Two documented deviations, each in deviate(): rev_parity M2 is applied with one correction (its "v2(c6) >= 72" is
"v2(c6) >= 66" by its own finding F-TOOL and a second run, LEDGER row "The parity laws ..."); and rev010_B FATAL 1's
sentence "So laws A and B, if true, ..." is replaced in LEDGER.md by rev_wildC's text (its corrected wording), so in
LEDGER.md FATAL 1 is compared with that sentence replaced by the LEDGER's marked insertion. The selftest also plants a
one-word change in a CHECKS23 target."""
import sys, re, os

SW = 'experiments/exceptional_locus/surface_w/'


PATHS = [('next/r010/revA/', 'reviews/checks/rev010a/')]   # the reviewer's work folder, as committed in this repository


ASCII = [('\\|', '|'), ('τ', 'tau'), ('σ', 'sigma'), ('ρ', 'rho'), ('≠', '!='), ('≤', '<='), ('≥', '>='), ('−', '-'),
         ('′', "'"), ('±', '+-'), ('↔', '<->'), ('ℚ', 'Q'), ('ℤ', 'Z'), ('²', '^2'), ('⁴', '^4'), ('⁵', '^5'), ('×', 'x'),
         ('ℂ', 'C'), ('√', 'sqrt')]   # the last two since INT094 (23 December 2026)


def norm(t):
    t = re.sub(r'(?m)^\s*>\s?', ' ', t)
    for a, b in PATHS:
        t = t.replace(a, b)
    for a, b in ASCII:
        t = t.replace(a, b)
    return re.sub(r'[\s`*]+', '', t)


def blockquote_after(text, anchor):
    i = text.index(anchor)
    m = re.search(r'(?m)^[ ]*> .*(?:\n[ ]*> ?.*)*', text[i:])
    return m.group(0)


def quoted_after(text, anchor, start=None):
    i = text.index(anchor) + len(anchor)
    j = text.index('"', i) + 1
    k = text.index('"', j)
    q = text[j:k]
    return q if start is None or q.startswith(start) else None


R = 'reviews/'
H = 'history/surface_w_2026-12-08/'
LED, NOV = 'LEDGER.md', 'docs/NOVELTY.md'
CHECKS = [
    # (label, review file, extractor, anchor, target files: where the claim lives first, then the research record)
    ('rev010_B FATAL 1', R + 'review_rev010b.md', 'bq', 'Replacement for the closure paragraph', [LED, H + 'fibres/tower/REPORT.md']),
    ('rev010_B MUST 2', R + 'review_rev010b.md', 'bq', 'closes 431. Replacement text:', [NOV]),
    ('rev010_B MUST 3', R + 'review_rev010b.md', 'bq', "Replacement for push3_cong's", [NOV, H + 'congruent/cong/REPORT.md']),
    ('rev010_B MUST 4', R + 'review_rev010b.md', 'q', 'and qualify\nthe open statement: ', [LED, H + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 5', R + 'review_rev010b.md', 'q', 'Replace "W_k is everywhere locally soluble" by\n', [LED, H + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 6', R + 'review_rev010b.md', 'q', 'Add after the admissible set: ', [LED, H + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 8', R + 'review_rev010b.md', 'q', 'Release wording: ', [LED]),
    ('rev010_A MUST-1', R + 'review_rev010a.md', 'bq', '**MUST-1 (citations;', [SW + 'degenerate_dm/harden/NONARCH_PROOFS.md']),
    ('rev010_A MUST-2', R + 'review_rev010a.md', 'bq', '**MUST-2 (rho <-> 1/rho', [SW + 'degenerate_dm/harden/THEOREM_108.md']),
    ('rev010_A MUST-3', R + 'review_rev010a.md', 'bq', '**MUST-3 (wording "an infinite family")', [LED, SW + 'degenerate_dm/harden/THEOREM_108.md']),
    ('rev010_A SHOULD-4', R + 'review_rev010a.md', 'q', '"575 rank-1 classes closed modulo C0*" by: ', [LED]),
    ('review_closure finding 4', R + 'review_closure.md', 'bq', '### 4. SHOULD: the corner law is needed at ONE ratio', [H + 'reduction/NOTE.md']),
    ('review_closure finding 5', R + 'review_closure.md', 'bq', '### 5. SHOULD: one wrong sentence', [H + 'fibres/tower/REPORT.md']),
    ('review_r3c finding 1', R + 'review_r3c.md', 'bq', '1. **MUST (C0* is an estimate, not a bound).**', [SW + 'degenerate_dm/heights/heights.md']),
    ('review_r3c finding 2', R + 'review_r3c.md', 'q', "Replacement for F9's last sentence: ", [SW + 'degenerate_dm/heights/heights.md']),
    ('review_r3c finding 4', R + 'review_r3c.md', 'q', '200 need an\n   argument. Replacement: ', [H + 'degenerate_dm/cm1/REPORT.md']),
    ('review_r3c finding 5', R + 'review_r3c.md', 'q', 'Replacement: "C0(1)', [H + 'degenerate_dm/cm1/REPORT.md']),
    ('review_r3c finding 6', R + 'review_r3c.md', 'q', 'Replacement\n   for the proof of (a): ', [H + 'degenerate_dm/cm1/REPORT.md']),
]


H23 = 'history/surface_w_2026-12-23/'
SWD = 'docs/SURFACE_W.md'
C0, BF, P2, RK, BX, WC, C4 = (H23 + 'degenerate_sym/c0sym.md', H23 + 'degenerate_f/b1_108f.md', H23 + 'degenerate_f/p2proof.md',
                              H23 + 'parity/rankstones.md', H23 + 'm4a_box/b3box.md', H23 + 'negative/swap/wildC.md',
                              H23 + 'twists_c4/c4_and_108fk.md')
RC0, R108, RPA, RBX, RWC, RC4 = (R + 'review_rev_c0sym.md', R + 'review_rev_108f.md', R + 'review_rev_parity.md',
                                 R + 'review_rev_b3box.md', R + 'review_rev_wildc.md', R + 'review_rev_c4k.md')
# (label, review file, extractor, anchor, end mark or None, targets: where the claim lives, then the research record)
CHECKS23 = [
    ('rev_c0sym MUST-1', RC0, 'bq', '**MUST-1 (scope of the statement).**', None, [LED, C0]),
    ('rev_c0sym MUST-2', RC0, 'bq', '**MUST-2 (overstated', None, [LED, C0]),
    ('rev_c0sym MUST-3', RC0, 'between', 'Replace the tail with `', '`', [SW + 'degenerate_sym/largerho.py', C0]),
    ('rev_c0sym MUST-4', RC0, 'bq', '**MUST-4 (Lemma N', None, [C0]),
    ('rev_c0sym SHOULD-1', RC0, 'q', 'If you want it, add to §3(a): ', None, [LED, C0]),
    ('rev_c0sym SHOULD-3', RC0, 'q', 'Replace it with', None, [LED, SW + 'degenerate_dm/harden/THEOREM_108.md', C0]),
    ('rev_108f SHOULD-1a', R108, 'bq', '- Replace in Lemma P2-5:', None, [P2]),
    ('rev_108f SHOULD-1b', R108, 'bq', '- In (iii), replace', None, [P2]),
    ('rev_108f SHOULD-2', R108, 'bq', '- *S5.* Replace the Engler', None, [P2]),
    ('rev_108f SHOULD-3', R108, 'bq', '**SHOULD-3 (replace', None, [P2]),
    ('rev_108f SHOULD-4', R108, 'q', 'p2proof section 4) by ', None, [LED, BF, P2]),
    ('rev_108f SHOULD-5', R108, 'q', '- Replace the claim by ', None, [LED, BF]),
    ('rev_parity M1', RPA, 'bq', '- **M1 (consequence', None, [LED, RK]),
    ('rev_parity M2', RPA, 'q', 'Add to every place that cites PARI checks of 2-adic root', None, [LED, RK]),
    ('rev_parity M3', RPA, 'q', '(not re-done here)" by: ', None, [LED, RK]),
    ('rev_parity S1', RPA, 'bq', '- **S1 (table-free proof', None, [RK]),
    ('rev_parity S2', RPA, 'q', '"P = G_-\' - G_+" by: ', None, [LED, RK]),
    ('rev_parity S3', RPA, 'between', 'by the proof: ', ' "M(K)/tors', [LED, BX]),
    ('rev_parity S5', RPA, 'q', '4 c_{6,4} = 0 (mod 16) there" by ', None, [RK]),
    ('rev_parity S7', RPA, 'between', '- **S7 (second degenerate class).** Add: ', '\n', [LED, RK]),
    ('rev_b3box M1', RBX, 'q', '2-saturated on 1,269/1,269 fibres" with: ', None, [LED, BX]),
    ('rev_b3box M2', RBX, 'q', '"index of G+- is 1" with: ', None, [LED, BX]),
    ('rev_b3box M3', RBX, 'q', '(per-fibre box, verdict item 3). Add: ', None, [LED, BX]),
    ('rev_b3box M4', RBX, 'q', '"bounded for every tau"). Replace with: ', None, [LED, BX]),
    ('rev_b3box M5', RBX, 'q', '"Neither: 13 ... no route"', None, [LED, BX]),
    ('rev_b3box S1', RBX, 'q', 'Drop Psi\'_AD from the side condition. Use ', None, [LED, BX]),
    ('rev_b3box S2', RBX, 'q', 'is non-torsion. Write: ', None, [LED, BX]),
    ('rev_b3box S8', RBX, 'q', 'what it is: ', None, [LED, BX]),
    ('rev_wildC MUST 1', RWC, 'bq', '**MUST 1 (claim 3', None, [WC]),
    ('rev_wildC MUST 2', RWC, 'bq', '**MUST 2 (claim 3, statement).**', None, [WC]),
    ('rev_wildC MUST 3', RWC, 'bq', '**MUST 3 (claim 2', None, [WC]),
    ('rev_wildC MUST 4', RWC, 'bq', '**MUST 4 (claim 1', None, [LED, WC]),
    ('rev_wildC SHOULD 5', RWC, 'q', 'at once"\n-> ', None, [LED, WC]),
    ('rev_wildC SHOULD 7', RWC, 'bq', '**SHOULD 7 (claim 3', None, [WC]),
    ('rev_wildC LEDGER row', RWC, 'bq', '**LEDGER, row "Negative results (surface W)".**', None, [LED]),
    ('rev_wildC LEDGER law B', RWC, 'q', 'rev010_B SHOULD 10)" add ', None, [LED]),
    ('rev_wildC LEDGER review', RWC, 'q', 'Review column:\nadd ', None, [LED]),
    ('rev_wildC SURFACE_W 2', RWC, 'bq', '**docs/SURFACE_W.md, §2, first bullet**', None, [SWD]),
    ('rev_wildC SURFACE_W not', RWC, 'q', 'is false under Hypothesis H" by', None, [SWD]),
    ('rev_c4k MUST 1', RC4, 'q', 'Replace in VERDICT item A and in "Checks (i)" by: ', None, [LED, C4]),
    ('rev_c4k MUST 2', RC4, 'bq', '- **MUST 2 (the e-side step).**', None, [C4]),
    ('rev_c4k SHOULD 1', RC4, 'q', '"and by nothing on K when it is +1": replace by ', None, [LED, C4]),
    ('rev_c4k SHOULD 2', RC4, 'between', 'C4\': "Sha[2] ⊇ (Z/2)²" → "', '"', [C4]),
    ('rev_c4k SHOULD 3', RC4, 'q', 'Replace "its index convention fixed numerically" by ', None, [LED, C4]),
    ('rev_c4k SHOULD 4', RC4, 'q', 'Prior art: add ', None, [LED, C4]),
    ('rev_c4k SHOULD 8', RC4, 'between', 'B5: say that ', '. State the', [LED, C4]),
    ('rev_c4k SHOULD 10', RC4, 'q', 'Add after Lemma B1: ', None, [LED, C4]),
]
WILDC_OLD = 'So laws A and B, if true, are not consequences of the first 2-descent on single fibres.'


def deviate(label, target, t, read):
    """the documented deviations (module docstring); t is the normalised extracted text"""
    if label == 'rev_parity M2':
        return t.replace(norm('v2(c6) >= 72'), norm('v2(c6) >= 66'))
    if label == 'rev010_B FATAL 1' and target == LED:
        new = re.sub(r'(?m)^\s*>\s?', ' ', extract23('bq', read(RWC), '**LEDGER, row "Negative results (surface W)".**', None))
        ins = ('[rev_wildC, applied 23 December 2026 (it replaces the sentence "' + WILDC_OLD + '"):] ' + new)
        return t.replace(norm(WILDC_OLD), norm(ins))
    return t


def extract23(kind, text, anchor, end):
    if kind == 'between':
        i = text.index(anchor) + len(anchor)
        return text[i:text.index(end, i)]
    return blockquote_after(text, anchor) if kind == 'bq' else quoted_after(text, anchor)


def parts(t):
    """a text with the review's ellipsis '...' is checked part by part (a leading '1.' dropped)"""
    return [re.sub(r'^\d+\.', '', q) for q in t.split('...') if q]


def extract(kind, text, anchor):
    if kind == 'bq':
        return blockquote_after(text, anchor)
    if anchor == 'Replacement: "C0(1)':
        i = text.index(anchor) + len('Replacement: "'); return text[i:text.index('"', i)]
    return quoted_after(text, anchor)


def run(override=None):
    override = override or {}
    read = lambda p: override.get(p) if p in override else open(p, encoding='utf-8').read()
    bad = 0; n = 0
    for label, rev, kind, anchor, targets in CHECKS:
        t0 = norm(extract(kind, read(rev), anchor)).strip('"')
        for tg in targets:
            t = deviate(label, tg, t0, read)
            ok = t in norm(read(tg)); n += 1; bad += not ok
            if override == {}:
                print(f'{label:26s} {"verbatim" if ok else "MISSING ":8s} {tg} | {t[:60]}')
    for label, rev, kind, anchor, end, targets in CHECKS23:
        t0 = norm(extract23(kind, read(rev), anchor, end)).strip('"')
        for tg in targets:
            t = deviate(label, tg, t0, read)
            body = norm(read(tg))
            ok = all(q in body for q in parts(t)); n += 1; bad += not ok
            if override == {}:
                print(f'{label:26s} {"verbatim" if ok else "MISSING ":8s} {tg} | {t[:60]}')
    return bad, n


if __name__ == '__main__':
    if '--selftest' in sys.argv[1:]:
        p = LED; s = open(p, encoding='utf-8').read()
        assert s.count('is expected to produce non-empty Selmer sets') == 1
        planted = s.replace('is expected to produce non-empty Selmer sets', 'is known to produce non-empty Selmer sets', 1)
        bad, n = run({p: planted})
        print('selftest: a one-word change in LEDGER.md ' + ('refused' if bad else 'NOT CAUGHT'))
        w = 'none is closed. In the scope'
        assert s.count(w) == 1
        bad2, n2 = run({p: s.replace(w, 'one is closed. In the scope', 1)})
        print('selftest: a one-word change in a 23 December text of LEDGER.md ' + ('refused' if bad2 else 'NOT CAUGHT'))
        ok = bad and bad2
        print('selftest OK' if ok else 'selftest FAILED'); sys.exit(0 if ok else 1)
    bad, n = run()
    print(f'ALL APPLIED ({n} placements of {len(CHECKS) + len(CHECKS23)} texts)' if not bad else f'NOT ALL APPLIED: {bad} of {n}')
    sys.exit(1 if bad else 0)
