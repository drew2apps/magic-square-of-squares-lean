"""Written by an AI model (z41), not read by a person.

For every sign pattern that z41engine (no pinch step) leaves open among supports full at neither prime: the
reasons, over all pairs of factors that the inequalities and (HC2) do not close: 'cone' (d1 d2 > 16 j h),
'pinched' (d1 d2 = 16 j h) or 'bounded' (d1 d2 < 16 j h: a bounded region that still contains a prime pair, or
too large a box); and the values of (j, h).  Tests SEVEN_CYCLO.md §5 "Open (exactly)" (ii).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
rows = E.parse(sys.argv[1])
tally = {}; jh = set(); bounded_cases = []
for k, l, vecs, fam, pats in rows:
    if (k, l) in ((4, 1), (1, 4)) or 'side' in fam: continue
    for eps, st in pats:
        if not st.startswith('OPEN'): continue
        base, alts, info = E.support_constraints(k, l, vecs, eps)
        h = info['q'][2]; j = info['p'][2]
        reasons = set()
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime'): continue
                if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d = aq[0]*ap[0] - 16*j*h
                reasons.add('cone' if d > 0 else ('pinched' if d == 0 else 'bounded'))
        if not reasons: continue
        key = '+'.join(sorted(reasons)); tally[key] = tally.get(key, 0) + 1
        jh.add((j, h))
        if 'bounded' in reasons: bounded_cases.append((k, l, vecs, eps))
print("open patterns (full at neither) by reasons:", dict(sorted(tally.items())))
print("(j, h) values met:", sorted(jh))
print("patterns with a bounded but unclosed alternative:", len(bounded_cases))
for x in bounded_cases[:20]: print("  ", x)
