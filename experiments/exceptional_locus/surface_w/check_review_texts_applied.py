# Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 (release 0.10.0).
"""INT010: check that the replacement texts of the four reviews of the surface W occur verbatim (up to line breaks,
the blockquote marks "> " and surrounding spaces) in the files they were applied to, as check_revb_applied.py did for
REV-B in 0.9.1. Each text is extracted from the review's own copy in reviews/ (the first blockquote, or the first
"..."-quoted passage, after an anchor of the finding), so a change of either side is caught.
usage (from the repository root): python3 -I -B experiments/exceptional_locus/surface_w/check_review_texts_applied.py
Exit 0 and last line 'ALL APPLIED (...)' when every text is found; with --selftest a planted one-word change in a target
must be refused (exit 0 when refused)."""
import sys, re, os

SW = 'experiments/exceptional_locus/surface_w/'


PATHS = [('next/r010/revA/', 'reviews/checks/rev010a/')]   # the reviewer's work folder, as committed in this repository


def norm(t):
    t = re.sub(r'(?m)^\s*>\s?', ' ', t)
    for a, b in PATHS:
        t = t.replace(a, b)
    return re.sub(r'\s+', ' ', t).strip()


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
CHECKS = [
    # (label, review file, extractor, anchor, target files)
    ('rev010_B FATAL 1', R + 'review_rev010b.md', 'bq', 'Replacement for the closure paragraph', ['docs/SURFACE_W.md', SW + 'fibres/tower/REPORT.md']),
    ('rev010_B MUST 2', R + 'review_rev010b.md', 'bq', 'closes 431. Replacement text:', ['docs/SURFACE_W.md']),
    ('rev010_B MUST 3', R + 'review_rev010b.md', 'bq', "Replacement for push3_cong's", ['docs/SURFACE_W.md', SW + 'congruent/cong/REPORT.md']),
    ('rev010_B MUST 4', R + 'review_rev010b.md', 'q', 'and qualify\nthe open statement: ', ['docs/SURFACE_W.md', SW + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 5', R + 'review_rev010b.md', 'q', 'Replace "W_k is everywhere locally soluble" by\n', ['docs/SURFACE_W.md', SW + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 6', R + 'review_rev010b.md', 'q', 'Add after the admissible set: ', ['docs/SURFACE_W.md', SW + 'corner_law/twist/REPORT.md']),
    ('rev010_B SHOULD 8', R + 'review_rev010b.md', 'q', 'Release wording: ', ['docs/SURFACE_W.md']),
    ('rev010_A MUST-1', R + 'review_rev010a.md', 'bq', '**MUST-1 (citations;', [SW + 'degenerate_dm/harden/NONARCH_PROOFS.md']),
    ('rev010_A MUST-2', R + 'review_rev010a.md', 'bq', '**MUST-2 (rho <-> 1/rho', [SW + 'degenerate_dm/harden/THEOREM_108.md']),
    ('rev010_A MUST-3', R + 'review_rev010a.md', 'bq', '**MUST-3 (wording "an infinite family")', ['docs/SURFACE_W.md', SW + 'degenerate_dm/harden/THEOREM_108.md']),
    ('rev010_A SHOULD-4', R + 'review_rev010a.md', 'q', '"575 rank-1 classes closed modulo C0*" by: ', ['docs/SURFACE_W.md']),
    ('review_closure finding 4', R + 'review_closure.md', 'bq', '### 4. SHOULD: the corner law is needed at ONE ratio', [SW + 'reduction/NOTE.md']),
    ('review_closure finding 5', R + 'review_closure.md', 'bq', '### 5. SHOULD: one wrong sentence', [SW + 'fibres/tower/REPORT.md']),
    ('review_r3c finding 1', R + 'review_r3c.md', 'bq', '1. **MUST (C0* is an estimate, not a bound).**', [SW + 'degenerate_dm/heights/heights.md']),
    ('review_r3c finding 2', R + 'review_r3c.md', 'q', "Replacement for F9's last sentence: ", [SW + 'degenerate_dm/heights/heights.md']),
    ('review_r3c finding 4', R + 'review_r3c.md', 'q', '200 need an\n   argument. Replacement: ', [SW + 'degenerate_dm/cm1/REPORT.md']),
    ('review_r3c finding 5', R + 'review_r3c.md', 'q', 'Replacement: "C0(1)', [SW + 'degenerate_dm/cm1/REPORT.md']),
    ('review_r3c finding 6', R + 'review_r3c.md', 'q', 'Replacement\n   for the proof of (a): ', [SW + 'degenerate_dm/cm1/REPORT.md']),
]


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
        t = norm(extract(kind, read(rev), anchor)).strip('"')
        for tg in targets:
            ok = t in norm(read(tg)); n += 1; bad += not ok
            if override == {}:
                print(f'{label:26s} {"verbatim" if ok else "MISSING ":8s} {tg} | {t[:70]}')
    return bad, n


if __name__ == '__main__':
    if '--selftest' in sys.argv[1:]:
        p = 'docs/SURFACE_W.md'; s = open(p, encoding='utf-8').read()
        planted = s.replace('is expected to produce non-empty Selmer sets', 'is known to produce non-empty Selmer sets', 1)
        bad, n = run({p: planted})
        print('selftest: a one-word change in docs/SURFACE_W.md ' + ('refused' if bad else 'NOT CAUGHT'))
        print('selftest OK' if bad else 'selftest FAILED'); sys.exit(0 if bad else 1)
    bad, n = run()
    print(f'ALL APPLIED ({n} placements of {len(CHECKS)} texts)' if not bad else f'NOT ALL APPLIED: {bad} of {n}')
    sys.exit(1 if bad else 0)
