# Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 (release 0.9.1).
"""INT31: check that REV-B's replacement texts (section 5 of its report) occur verbatim, up to line breaks, in PROOF.md.
usage: python3 -I -B check_revb_applied.py review_revb.md PROOF.md"""
import sys, re
rev = open(sys.argv[1], encoding='utf-8').read(); proof = open(sys.argv[2], encoding='utf-8').read()
norm = lambda t: re.sub(r'\s+', ' ', t).strip()
P = norm(proof)
sec = rev[rev.index('## 5. Replacement text'):rev.index('## 6. Verdicts')]
parts = re.split(r'\n### (5\.\d)[^\n]*\n', sec)
texts = {}
for k, body in zip(parts[1::2], parts[2::2]):
    texts[k] = body.strip()
checks = {
 '5.1': [texts['5.1']],
 '5.2': [texts['5.2']],
 '5.3': [texts['5.3'].split('\n(And in')[0]],
 '5.4': [texts['5.4']],
 '5.5': [texts['5.5']],
 '5.6': ['(the edge ratio defined, i.e. h + f ≠ 0 and b ≠ d, as in IsMSS.fullSquares)', 'IsMSS.fullSquares', 'DiagonalSquares'],
}
bad = 0
for k, items in checks.items():
    for t in items:
        ok = norm(t) in P
        bad += not ok
        print(k, 'verbatim' if ok else 'MISSING', '|', norm(t)[:90])
print('ALL APPLIED' if not bad else 'NOT ALL APPLIED: %d' % bad)
sys.exit(1 if bad else 0)
