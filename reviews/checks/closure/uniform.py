# Written with Claude (an AI model). Which primes force the PRODUCT laws A and B (not the whole Selmer set)?
import sys, json, math
sys.path.insert(0, '.')
from sel import *
names = ['C1','C2','C3','C4','W']
taus = json.loads(sys.argv[1])
rows = []
for r, s in taus:
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2); fl = [F[k] for k in names]
    cls = {2}
    for n in (s1, s2, s1+s2, s1-s2): cls |= set(factorint(abs(n)).keys())
    Nt = set(factorint(r*r + s*s).keys())
    res = resultant_primes(fl, 5000)
    sets = [('2', [2]), ('2+class', sorted(cls)), ('2+class+N(tau)', sorted(cls | Nt)),
            ('bad<=5000', sorted(cls | res)), ('bad+good<200', sorted(cls | res) + [p for p in primerange(3, 200) if p not in cls | res])]
    M = abs(s1*s1 - s2*s2); row = [(r, s)]
    for name, ps in sets:
        sel, n0, used, dropped = selmer(fl, ps)
        A = all(sqfree(t[0]*t[1]*M) == 1 for t in sel); B = all(sqfree(t[2]*t[3]) == 1 for t in sel)
        row.append((name, len(sel), A, B))
    rows.append(row)
    print(row, flush=True)
first = {}
for name in ['2', '2+class', '2+class+N(tau)', 'bad<=5000', 'bad+good<200']:
    a = sum(1 for row in rows for x in row[1:] if x[0] == name and x[2]); b = sum(1 for row in rows for x in row[1:] if x[0] == name and x[3])
    ab = sum(1 for row in rows for x in row[1:] if x[0] == name and x[2] and x[3])
    print(f"{name}: A forced {a}/{len(rows)}, B forced {b}/{len(rows)}, both {ab}/{len(rows)}")
