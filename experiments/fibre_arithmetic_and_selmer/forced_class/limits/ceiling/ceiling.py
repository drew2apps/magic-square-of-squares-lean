# Written with Claude (an AI model), 6 December 2026 (UTC), research round r29 (source `r29/ceiling/ceiling.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r29 (AI-written, unreviewed): for tier-A survivors that no pairing <c,s> closed (closure.py rows with 0 minus-ones),
ask PARI ellrank whether c = (1, sqf(2b)) is the class of a rational point (then no pairing can ever close it: 'realized'),
or whether ellrank's bounds leave room ('rank_short' if r < Rup: Sha[2] may hide the obstruction; 'notreal' if r = Rup but c
not in the span: c in Sel but not realized, so some pairing should be -1 in principle).
Usage: python3 -I ceiling.py closure_out.txt NPROC out.txt [EFFORT]"""
import sys, math, signal
from fractions import Fraction as Fr
from multiprocessing import Pool
def sqf(v):
    v = int(v); s = -1 if v < 0 else 1; v = abs(v); r = 1; p = 2
    import cypari2
    return s * int(cypari2.Pari().core(v))
def init():
    global pari
    import cypari2; pari = cypari2.Pari()
    try: pari.allocatemem(10**9)
    except Exception: pass
def core(v): return int(pari.core(int(v)))
def cls(x, es):
    e1, e2, e3 = es
    if x == e1: return (core((e1-e2)*(e1-e3)), core(e1-e2))
    if x == e2: return (core(x-e1), core((e2-e1)*(e2-e3)))
    q1 = x - e1; q2 = x - e2
    return (core(q1.numerator*q1.denominator), core(q2.numerator*q2.denominator))
def in_span(gens, t):
    span = {(1, 1)}
    for g in gens: span |= {(core(u[0]*g[0]), core(u[1]*g[1])) for u in span}
    return (core(t[0]), core(t[1])) in span
def work(row):
    m, n, grp = row
    b = m*m + n*n; es = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    s1 = sum(es); s2 = es[0]*es[1] + es[0]*es[2] + es[1]*es[2]; s3 = es[0]*es[1]*es[2]
    try:
        E = pari.ellinit([0, -s1, 0, s2, -s3]); R = pari.ellrank(E, EFF)
    except Exception as ex: return (m, n, grp, 'ERR', repr(ex)[:50])
    r, Rup = int(R[0]), int(R[1]); gens = [cls(Fr(str(P[0])), es) for P in R[3]]
    tors = [cls(Fr(es[0]), es), cls(Fr(es[1]), es)]
    c = (1, core(2*b)); real = in_span(tors + gens, c)
    tag = 'realized' if real else ('notreal' if r == Rup else 'rank_short')
    return (m, n, grp, r, Rup, tag)
EFF = int(sys.argv[4]) if len(sys.argv) > 4 else 0
if __name__ == "__main__":
    rows = []
    for l in open(sys.argv[1]):
        x = l.split()
        if x[0] == 'GROUP' or len(x) < 5 or x[3] == 'ERR': continue
        if int(x[4]) == 0: rows.append((int(x[0]), int(x[1]), x[2]))
    with Pool(int(sys.argv[2]), initializer=init) as P, open(sys.argv[3], 'w') as f:
        from collections import Counter; C = Counter()
        for r in P.imap_unordered(work, rows):
            print(*r, file=f, flush=True); C[(r[2], r[-1])] += 1
        print('TALLY', dict(C), file=f)
