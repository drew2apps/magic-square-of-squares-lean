"""Written by an AI model, not read by a person.

check_6_symmetry.py (reviewer g1xcheck).  Exact rational arithmetic, own code.  The automorphism tau: alpha <-> beta
is, in the chart, (x, y) -> ((x+y-2)/(y-x), (x+y+2)/(y-x)); it is not affine.  If the regular space of degree 20
(trivial character) is exactly <omega_4^5, eta_20>, then tau^* eta_20 = a*eta_20 + b*omega_4^5 with constants a, b.
Tested at 8 rational points of the tangent bundle: a, b are solved from two points and the relation is checked at
the six others.  (An identity of numerators through the reviewer's chart-change routine was tried and stopped
after 500 s under load: not done.)
Run: python3 -I check_6_symmetry.py <path to new20_exact.json>
"""
import sys, pathlib, json
from fractions import Fraction as Fr
path = sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent / 'tensor_scan_copy' / 'new20_exact.json')
with open(path) as fh:
    fh.readline()
    data = json.loads(fh.read())


def value(key, X, Y, dX, dY):
    d = data[key]
    tot = Fr(0)
    for k in range(21):
        sk = Fr(0)
        for ab, c in d[str(k)].items():
            a, b = ab.split(',')
            sk += c * X**int(a) * Y**int(b)
        tot += sk * dX**k * dY**(20 - k)
    den = ((X**3 - X) * (Y**3 - Y) * ((X + Y)**3 - 4 * (X + Y)))**10
    return tot / den


def tau(X, Y, dX, dY):
    n1, n2, dn = X + Y - 2, X + Y + 2, Y - X
    d1 = ((dX + dY) * dn - n1 * (dY - dX)) / dn**2
    d2 = ((dX + dY) * dn - n2 * (dY - dX)) / dn**2
    return n1 / dn, n2 / dn, d1, d2


pts = [(Fr(2), Fr(5), Fr(1, 3), Fr(1)), (Fr(-3), Fr(7), Fr(2), Fr(1)), (Fr(1, 2), Fr(4), Fr(-1), Fr(3)), (Fr(5), Fr(-9), Fr(1), Fr(2)),
       (Fr(7, 3), Fr(-1, 4), Fr(3), Fr(-2)), (Fr(-6), Fr(-5, 2), Fr(1), Fr(1)), (Fr(9), Fr(4), Fr(0), Fr(1)), (Fr(-4, 3), Fr(8), Fr(1), Fr(0))]
E = [value('eta20', *q) for q in pts]
W = [value('row1', *q) for q in pts]
TE = [value('eta20', *tau(*q)) for q in pts]
TW = [value('row1', *tau(*q)) for q in pts]
det = E[0] * W[1] - E[1] * W[0]
a = (TE[0] * W[1] - TE[1] * W[0]) / det
b = (E[0] * TE[1] - E[1] * TE[0]) / det
ok1 = all(TE[i] == a * E[i] + b * W[i] for i in range(2, 8))
r = TW[0] / W[0]
ok2 = all(TW[i] == r * W[i] for i in range(8))
print('tau^* eta_20 = a*eta_20 + b*omega_4^5 at the 6 further points: %s ; a = %s, b = %s' % (ok1, a, b))
print('tau^* omega_4^5 = %s * omega_4^5 at 8 points: %s' % (r, ok2))
# control: a non-symmetry, (x, y) -> (x + 1/2, y)
sh = lambda X, Y, dX, dY: (X + Fr(1, 7), Y, dX, dY)
SE = [value('eta20', *sh(*q)) for q in pts]
a2 = (SE[0] * W[1] - SE[1] * W[0]) / det
b2 = (E[0] * SE[1] - E[1] * SE[0]) / det
ctl = all(SE[i] == a2 * E[i] + b2 * W[i] for i in range(2, 8))
print('control (translation by 1/7, not a symmetry): relation holds: %s' % ctl)
print('# matches' if ok1 and ok2 and not ctl else '# DIFFERS')
