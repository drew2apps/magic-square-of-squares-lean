"""Written by an AI model, not read by a person.

M4_family.py -- lane M4 (ii): the family behind statement M4-H, and a test of the closed forms it uses.

Family: s = 1 + N k, ratio (m, n) = (2 s (s+1), 2 s + 1), a square-type ratio (m^2 + n^2 = (2 s^2 + 2 s + 1)^2) with
m + i n = i ((s+1) - i s)^2; at k = 0 it is (4, 3).  Tuples of the base ratio: tau+ = (2, 1, 1, 7) (t = 1) and
tau- = (2, 1, 14, 2) (t = -1), with centre classes d4 = 2 and 1.
Part 1 (exact, sympy): the eight polynomials in s whose prime values the statement needs
    s, (s+1)/2, (2s+1)/3, 2s^2-1, (2s^2+4s+1)/7, (2s^2+2s+1)/5, Q1(m,n)/457, Q2(m,n)/793
are irreducible over Q, and each has the value 1 at s = 1 (so the product has no fixed prime divisor on the
progression s = 1 + N k); mn(m^2-n^2)(m^2+n^2)^(1/2) Q1 Q2 is their product times the constant.
Part 2 (tested, not proved): the closed forms for the FIVE-form tuple (2, 1, 1, 7; d4 = 2) at a prime q > QMIN
dividing exactly one of the six quantities of a square-type ratio (m, n) = (2 r s, r^2 - s^2):
    q | m:        q = 3 (4): pass.   q = 1 (4): pass iff (7/q) = 1
    q | n:        q = 3 (4): pass.   q = 1 (4): pass iff (7/q) = 1 and q = 1 (8)
    q | m^2-n^2:  q = 3 (4): pass.   q = 1 (4): pass iff q = 1 (8)
    q | k:        pass iff (14/q) = 1
    q | Q1:       pass iff (2/q) = (7/q) = 1          q | Q2:  pass iff (14/q) = 1
"pass" is decided by an explicit witness (m4lib.find_witness, exact; a witness proves "pass"); "fail" is recorded
when no witness is found (not a proof of failure; the necessity of each condition is the pair argument of the
write-up).  The script prints the number of (ratio, prime) cases per row and the number of disagreements.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m4_m5_scouting/M4_family.py
sympy only.  About 1 minute.  Not done: primes below QMIN (where the unit-point lemma need not hold), primes with
valuation above 1 other than those of k, the prime 2, an explicit member of the family (none can be given: the
modulus N has about 29,000 digits).
"""
import sys, pathlib, random
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from math import gcd
from sympy import symbols, Poly, factor_list, expand, primerange, jacobi_symbol, isprime
from m4lib import find_witness, is_witness
print('Written by an AI model, not read by a person.')
ok = True
s = symbols('s')
m_, n_ = 2*s*(s + 1), 2*s + 1
Q1 = lambda m, n: m**4 - 2*m**3*n + 2*m**2*n**2 + 2*m*n**3 + n**4
Q2 = lambda m, n: m**4 + 2*m**3*n + 2*m**2*n**2 - 2*m*n**3 + n**4
polys = [('s', s, 1), ('(s+1)/2', s + 1, 2), ('(2s+1)/3', 2*s + 1, 3), ('2s^2-1 = m-n', 2*s*s - 1, 1),
         ('(2s^2+4s+1)/7 = (m+n)/7', 2*s*s + 4*s + 1, 7), ('(2s^2+2s+1)/5 = k/5', 2*s*s + 2*s + 1, 5),
         ('Q1(m,n)/457', expand(Q1(m_, n_)), 457), ('Q2(m,n)/793', expand(Q2(m_, n_)), 793)]
print('Part 1: the polynomials of the family (m, n) = (2s(s+1), 2s+1)')
for name, f, c in polys:
    fl = factor_list(f)
    irr = len(fl[1]) == 1 and fl[1][0][1] == 1
    v1 = f.subs(s, 1)
    print('  %-28s degree %d, irreducible over Q: %s, value at s = 1: %s = %d * 1: %s, leading coefficient > 0: %s'
          % (name, Poly(f, s).degree(), irr, v1, c, v1 == c, Poly(f, s).LC() > 0))
    ok = ok and irr and v1 == c and Poly(f, s).LC() > 0
ok = ok and expand(m_ - n_ - (2*s*s - 1)) == 0 and expand(m_ + n_ - (2*s*s + 4*s + 1)) == 0
ok = ok and expand(m_**2 + n_**2 - (2*s*s + 2*s + 1)**2) == 0
print('  m - n = 2s^2 - 1, m + n = 2s^2 + 4s + 1, m^2 + n^2 = (2s^2 + 2s + 1)^2: %s' % ok)
for (u, v, tup) in ((1, 1, (2, 1, 1, 7, 2)), (-1, 1, (2, 1, 14, 2, 1))):
    g = all(is_witness(4, 3, tup, u, v, p) for p in primerange(2, 200))
    print('  base (4,3): the five-tuple %s is the class of (u, v) = (%d, %d) (square test at all primes below 200): %s' % (tup, u, v, g))
    ok = ok and g
# residues forced on the progression s = 1 (mod 2^4 * 3 * 5 * 7^2 * 13 * 61 * 457): every value is 1 modulo 56 (m - n: modulo 8)
Nsmall = 2**4*3*5*7**2*13*61*457        # the primes 13, 61, 457 make Q1/457 and Q2/793 integral
vals = set()
for k in range(1, 60):
    sv = 1 + Nsmall*k
    vals |= {(sv % 56), ((sv + 1)//2) % 56, ((2*sv + 1)//3) % 56, (2*sv*sv - 1) % 8, ((2*sv*sv + 4*sv + 1)//7) % 56,
             ((2*sv*sv + 2*sv + 1)//5) % 56, (Q1(2*sv*(sv + 1), 2*sv + 1)//457) % 56, (Q2(2*sv*(sv + 1), 2*sv + 1)//793) % 56}
print('  on s = 1 (mod %d): residues modulo 56 of the eight values (modulo 8 for m - n): %s' % (Nsmall, sorted(vals)))
ok = ok and vals == {1}

print('Part 2: closed forms for the five-form tuple (2,1,1,7; d4 = 2) at large primes of square-type ratios')
QMIN, QMAX = 1300, 30000
random.seed(20261129)
small = list(primerange(QMIN, QMAX))
def leg(a, q): return 1 if pow(a % q, (q - 1)//2, q) == 1 else -1
rows = {}; bad = []
cases = []
fam = [(sv + 1, sv) for sv in (1 + 1680*k for k in range(1, 9))]
rnd = []
while len(rnd) < 40:
    r = random.randrange(200, 4000); t = random.randrange(1, r)
    if gcd(r, t) == 1 and (r - t) % 2 == 1: rnd.append((r, t))
for (r, t) in fam + rnd:
    m, n = 2*r*t, r*r - t*t; k = r*r + t*t
    quant = [('m', m), ('n', n), ('m^2-n^2', (m - n)*(m + n)), ('k', k), ('Q1', Q1(m, n)), ('Q2', Q2(m, n))]
    for q in small:
        hit = [name for name, x in quant if x % q == 0]
        if len(hit) != 1: continue
        name = hit[0]
        if name in ('m', 'n', 'm^2-n^2') and (dict(quant)[name] % (q*q) == 0): continue
        if name == 'm': pred = (q % 4 == 3) or leg(7, q) == 1
        elif name == 'n': pred = (q % 4 == 3) or (leg(7, q) == 1 and q % 8 == 1)
        elif name == 'm^2-n^2': pred = (q % 4 == 3) or q % 8 == 1
        elif name == 'k': pred = leg(14, q) == 1
        elif name == 'Q1': pred = leg(2, q) == 1 and leg(7, q) == 1
        else: pred = leg(14, q) == 1
        cases.append((m, n, q, name, pred))
random.shuffle(cases)
per = {}
sel = []
for c in cases:
    key = (c[3], c[2] % 4, c[4])
    if per.get(key, 0) < 12: per[key] = per.get(key, 0) + 1; sel.append(c)
for (m, n, q, name, pred) in sel:
    w = find_witness(m, n, (2, 1, 1, 7, 2), q)
    got = w is not None
    key = (name, 'q=%d (4)' % (q % 4), 'predicted pass' if pred else 'predicted fail')
    a, b = rows.get(key, (0, 0)); rows[key] = (a + 1, b + (got != pred))
    if got != pred: bad.append((m, n, q, name, pred, got))
for key in sorted(rows):
    print('  %-8s %-10s %-15s cases %3d, disagreements %d' % (key + rows[key]))
print('  distinct (ratio, prime) cases: %d; disagreements: %d %s' % (len(sel), len(bad), bad[:6]))
ok = ok and not bad
print('# matches' if ok else '# DIFFERS')
