"""Written by an AI model (z41), not read by a person.
(j, h) of the sign patterns of supports full at neither prime that stay open after round 12 (z41's engine plus the
pinch results: a pattern whose only reason is 'pinched' and k + l <= 8 is closed by 7C-P)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
jh = {}; sup = set()
for k, l, vecs, fam, pats in E.parse(sys.argv[1]):
    if (k, l) in ((4, 1), (1, 4)) or 'side' in fam: continue
    for eps, st in pats:
        if not st.startswith('OPEN'): continue
        base, alts, info = E.support_constraints(k, l, vecs, eps)
        h = info['q'][2]; j = info['p'][2]; reasons = set()
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime'): continue
                if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d = aq[0]*ap[0] - 16*j*h
                reasons.add('cone' if d > 0 else ('pinched' if d == 0 else 'bounded'))
        if not reasons or (reasons == {'pinched'} and k + l <= 8): continue
        jh[(j, h)] = jh.get((j, h), 0) + 1; sup.add((k, l, tuple(vecs)))
        if 3 in (j, h) or (j, h) == (2, 2): print("  ", k, l, vecs, eps, (j, h), sorted(reasons))
print("open patterns by (j, h):", dict(sorted(jh.items())), " supports:", len(sup))
