"""Written by an AI model (z41), not read by a person.
The open patterns of supports full at neither prime that have a BOUNDED alternative (d1 d2 < 16 j h) not closed by
the inequalities or (HC2): print the alternative, the box (from the 45-digit vertices), and the prime pairs in it
that satisfy every inequality (exact)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import z41engine as E
from mpmath import exp as mexp
CASES = [(5, 6, [(5, 6), (5, -4), (4, -6)], (1, -1, 1)), (5, 6, [(5, 6), (5, -4), (4, -6)], (1, -1, -1)),
         (6, 5, [(6, 5), (6, -4), (4, -5)], (1, 1, 1)), (6, 5, [(6, 5), (6, -4), (4, -5)], (1, -1, 1))]
for k, l, lines, eps in CASES:
    base, alts, info = E.support_constraints(k, l, lines, eps)
    h = info['q'][2]; j = info['p'][2]
    for aq in alts['q']:
        for ap in alts['p']:
            cons = base + [aq[4], ap[4]]
            if E.decide_ineq(cons) in ('empty', 'noprime'): continue
            if E.decide_ineq(cons + E.c2(k, l)) == 'empty': continue
            fv = E.feasible_vertices(cons + E.FLOOR)
            pm = float(mexp(max(x for x, _ in fv))); qm = float(mexp(max(y for _, y in fv)))
            pl = float(mexp(min(x for x, _ in fv))); ql = float(mexp(min(y for _, y in fv)))
            pairs = [(p, q) for p in E.PR if pl - 2 <= p <= pm + 2 for q in E.PR if ql - 2 <= q <= qm + 2 and p != q
                     and all(E.holds_int(c, p, q) for c in cons)] if pm < 2e6 and qm < 2e6 else 'box too large'
            print(k, l, lines, eps, f"j={j} h={h} degrees {aq[0]},{ap[0]} (16jh={16*j*h}) box p in [{pl:.4g},{pm:.4g}], q in [{ql:.4g},{qm:.4g}]",
                  "pairs:", pairs if isinstance(pairs, str) else (len(pairs), pairs[:6]), "bounded:", E.bounded(cons + E.FLOOR))
