"""Written by an AI model (z41), not read by a person.
Supports full at neither prime, k + l <= 8, left open by round 12, whose open patterns have only pinched
alternatives left after the inequalities and (HC2): print the pinched pairs with z41's cofactor bounds."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
from fractions import Fraction as Fr
from mpmath import exp as mexp, log as mlog, mpf
open12 = set()
for ln in open(sys.argv[2]):
    if re.match(r'\d+ \d+ \|', ln):
        k, l = map(int, ln.split('|')[0].split())
        open12.add((k, l, tuple(tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', ln.split('|')[1]))))
for k, l, vecs, fam, pats in E.parse(sys.argv[1]):
    if k + l > 8 or 'side' in fam or (k, l, tuple(vecs)) not in open12: continue
    for eps, st in pats:
        if not st.startswith('OPEN'): continue
        base, alts, info = E.support_constraints(k, l, vecs, eps)
        h = info['q'][2]; j = info['p'][2]; rs = []
        for aq in alts['q']:
            for ap in alts['p']:
                cons = base + [aq[4], ap[4]]
                if E.decide_ineq(cons) in ('empty', 'noprime'): continue
                if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
                d = aq[0]*ap[0] - 16*j*h
                if d == 0:
                    m1 = E.max_obj(cons, Fr(aq[0], 2), Fr(-2*h)) + mlog(mpf(aq[1])/aq[3])
                    m2 = E.max_obj(cons, Fr(-2*j), Fr(ap[0], 2)) + mlog(mpf(ap[1])/ap[3])
                    rs.append(('pinched', aq[0], ap[0], int(mexp(m1)), int(mexp(m2))))
                else: rs.append(('cone' if d > 0 else 'bounded', aq[0], ap[0]))
        print(k, l, vecs, eps, f"j={j} h={h}", sorted(set(rs)))
