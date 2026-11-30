"""Written by an AI model (z50), not read by a person.
z50: consistency test of the Frobenius-free logarithm (z50_jac.log_J1_general): log(mE) = m log(E) for E in J^1,
where mE has a different Mumford representation (different mix of points near infinity, pairs, conjugate pairs)."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from z50_jac import *
from z50_models import *
print("Written by an AI model (z50), not read by a person.")
cases = [('C2', 6, 3, None, 18), ('D1', 4, 5, ((-7, 11),), None), ('D1', 6, 13, ((-6, -3, 34, 13),), None), ('C1', 5, 11, ((-31, 72),), None)]
for fam, k, p, rels, n in cases:
    d = model(fam, k); f = d['f']; g = d['g']
    JQ = Jac(f)
    pts = known_points(d)
    gens = {x0: (X - Xp, Y * X**0) for (x0, Xp, Y) in pts}
    if fam == 'D1':
        for (q, D, Dq) in quad_divisors(d):
            gens[q] = D
    base = {('C2', 6): ['-1'], ('D1', 4): ['0', '-1'], ('D1', 6): ['0', '-1', '1/3', '5*x^2 - 10*x + 1'], ('C1', 5): ['-3', '0']}[(fam, k)]
    Ds = [gens[b] for b in base]
    ex = infinity_expansions(f, g, 48)
    if rels is None:
        E = JQ.mul(n, Ds[0])
    else:
        E = JQ.zero
        for c, D in zip(rels[0], Ds):
            E = JQ.add(E, JQ.mul(c, D))
    l1, i1 = log_J1_general(E, f, g, p, 8, ex, N=60)
    for m in (2, 3, 5):
        Em = JQ.mul(m, E)
        try:
            lm, im = log_J1_general(Em, f, g, p, 8, ex, N=60)
        except (ValueError, AssertionError) as e:
            print(f"{fam} k={k} p={p}: m = {m}: representation not handled ({e})")
            continue
        diff = [lm[j] - m * l1[j] for j in range(g)]
        vd = [pari.valuation(c, p) if c != 0 else 'inf' for c in diff]
        print(f"{fam} k={k} p={p}: E types {i1['pairs']}/{i1['inf_deg']} oo; {m}E types {im['pairs']}/{im['inf_deg']} oo; "
              f"v_p(log E) = {[pari.valuation(c, p) if c != 0 else 'inf' for c in l1]}; v_p(log({m}E) - {m} log E) = {vd}")
