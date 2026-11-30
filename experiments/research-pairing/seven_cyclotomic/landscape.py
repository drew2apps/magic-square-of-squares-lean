"""Written by an AI model, not read by a person.

For every exponent pair (k, l) up to a bound: the supports that are "full at neither prime" (shape 2a with an
interior or axis third line, and shape 2b), each with its four sign patterns, classified by cyc7.status:
proof (inequalities only), C2 (inequalities + the sweep), open.  Supports are counted up to the symmetries under
which the inequalities are invariant: 2a by (j, h) = (k - |m|, l - |n|); 2b by (n2, m3).
Run from the repository root:  python3 -I experiments/research-pairing/seven_cyclotomic/landscape.py [KMAX]
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from cyc7 import status
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
tot = {'proof': 0, 'C2': 0, 'open': 0}
print("k l | 2a interior/axis: patterns proof, C2, open | 2b: patterns proof, C2, open | open (j,h,e2) of 2a")
allclosed = []
for k in range(1, KMAX+1):
    for l in range(1, KMAX+1):
        a = {'proof': 0, 'C2': 0, 'open': 0}; b = {'proof': 0, 'C2': 0, 'open': 0}; op = []
        for j in range(1, k+1):
            for h in range(1, l+1):
                if j == k and h == l: continue
                for e2 in (1, -1):
                    s = status('2a', k, l, (k-j, l-h), (1, e2, 1))[0]
                    a[s] += 2                      # e3 = +1 and -1 have the same inequalities
                    if s == 'open': op.append((j, h, e2))
        for n2 in range(-l+1, l):
            for m3 in range(-k+1, k):
                for e2 in (1, -1):
                    for e3 in (1, -1):
                        b[status('2b', k, l, (n2, m3), (1, e2, e3))[0]] += 1
        for key in tot: tot[key] += a[key] + b[key]
        if a['open'] == 0 and b['open'] == 0: allclosed.append((k, l))
        print(k, l, "|", a['proof'], a['C2'], a['open'], "|", b['proof'], b['C2'], b['open'], "|", op if len(op) <= 6 else f"{len(op)} triples")
print("totals:", tot)
print("exponent pairs with no open pattern among these supports:", len(allclosed))
print(allclosed)
print("# matches")
