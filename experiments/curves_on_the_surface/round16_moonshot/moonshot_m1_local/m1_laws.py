"""Written by an AI model, not read by a person.

m1_laws.py: "which prime obstructs, as a function of (m, n)" for the four-form system, as far as a law exists
(MOONSHOT_M1.md section 7), and the finite facts behind statements M1-7, M1-E', M1-L.

Part 1.  The prime 7: for the four residues m/n = 2, 3, 4, 5 (mod 7) no point of P^1(F_7) has the four norms non-zero
         squares (so a ratio with a 7-adic point has 7 | mn(m^2-n^2)); the same for five norms.
Part 2.  Every coprime ratio with m <= 5000 (7,600,457): the first obstruction at the level of the ratio, in the order
         2, 5, 13, 7, then the rows E of scripts/census/cover_descent/structure/class_good_table.txt.  The ratios that pass all of
         these and have 25 | m^2+n^2 or 169 | m^2+n^2 are decided by the repository's class_selmer.empty.  The number with
         points everywhere is compared with COMPLETE.md section 7 test 5 (68,616 + 1,523 = 70,139), and with the Euler
         product of the local densities.
Part 3.  Good primes p = 1 (mod 4), p < 200: at how many good residues m/n mod p each label class of unit tuples is
         allowed (own enumeration of P^1(F_p); labels (e0, e8, eL, eU) modulo 1111).  In particular the primes at which
         the label 0000 (all four classes squares) is allowed at no good residue.
Part 4.  Statement M1-E' (an odd prime q = +-3 (mod 8) of mn(m^2-n^2) divides no entry of a locally soluble tuple):
         the allowed sets of exact_local at such primes on random ratios have even valuations only; at q = +-1 (mod 8)
         odd valuations occur.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_local/m1_laws.py
Needs numpy, sympy and cypari2.  About 3 minutes.  Deterministic (seed 16).  Last line: # matches / # DIFFERS.
"""
import sys, os, random, time
from pathlib import Path
from math import gcd
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(REPO / 'experiments' / 'census_extended' / 'stress_test_and_degenerate_types' / 'g1'))
sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'cover_descent' / 'structure')); sys.path.insert(0, str(REPO / 'scripts' / 'census' / 'cover_descent'))
os.environ['MSS_REPO'] = str(REPO)
import numpy as np
import m1_lib as L
import exact_local as X
import class_selmer as CS
ok = True; rng = random.Random(16); t00 = time.time()


def chitab(p):
    c = -np.ones(p, dtype=np.int8); c[(np.arange(1, p, dtype=np.int64)**2) % p] = 1; c[0] = 0
    return c


# ------------------------------------------------------------ Part 1
print('Part 1: the prime 7')
for nf, name in ((4, 'four'), (5, 'five')):
    cnt = 0
    for r in (2, 3, 4, 5):
        F = L.forms5(r, 1)[:nf]
        for u, v in [(t, 1) for t in range(7)] + [(1, 0)]:
            Ns = [(z[0]**2 + z[1]**2) % 7 for z in (L.ev(f, u, v) for f in F)]
            cnt += all(x in (1, 2, 4) for x in Ns)
    print('  %s norms: points of P^1(F_7) with all norms non-zero squares, over the residues 2, 3, 4, 5: %d' % (name, cnt)); ok &= cnt == 0
cnt = sum(1 for r, s in ((0, 1), (1, 0), (1, 1), (1, 6))
          if any(all(((z[0]**2 + z[1]**2) % 7) in (1, 2, 4) for z in (L.ev(f, u, v) for f in L.forms5(r, s)[:4]))
                 for u, v in [(t, 1) for t in range(7)] + [(1, 0)]))
print('  residues with 7 | mn(m^2-n^2) that have such a point modulo 7 (four norms): %d of 4' % cnt); ok &= cnt == 4

# ------------------------------------------------------------ Part 2
print('Part 2: the first obstruction of the ratio, every coprime ratio with m <= 5000')
ER = {}
for l in open(REPO / 'scripts' / 'census' / 'cover_descent' / 'structure' / 'class_good_table.txt'):
    if l.startswith('#') or not l.strip(): continue
    w = l.split(); p = int(w[0]); e = w[2] if w[2] != 'R' else ''
    if e: ER[p] = np.zeros(p, dtype=bool); ER[p][[int(x) for x in e.split(',')]] = True
print('  primes with a row E: %s' % sorted(ER)); ok &= sorted(ER) == [7, 17, 23, 31, 41, 47, 79, 89, 103, 127, 137, 151]
H = 5000
order = ['2', '5', '13'] + [str(p) for p in sorted(ER)]
first = {k: 0 for k in order}; tot = 0; passed = 0; undecided = []; deg_pass = 0
import math
for m in range(2, H + 1):
    n = np.arange(1, m, dtype=np.int64); n = n[np.gcd(n, m) == 1]; tot += len(n)
    alive = np.ones(len(n), dtype=bool)
    S = m*m + n*n; Xb = m*n*(m*m - n*n)
    k2 = ~(((m*n) % 4 == 0) | ((m - n) % 8 == 0) | ((m + n) % 8 == 0)); first['2'] += int((alive & k2).sum()); alive &= ~k2
    for q in (5, 13):
        k = (S % q == 0) & (S % (q*q) != 0); first[str(q)] += int((alive & k).sum()); alive &= ~k
    for p in sorted(ER):
        mp = m % p; npn = n % p
        goodp = ((Xb % p) != 0) & ((S % p) != 0)
        if p % 12 == 1:
            m4 = pow(mp, 4, p); n4 = (npn*npn % p)**2 % p
            W = (m4*m4 + 14*m4*n4 + n4*n4) % p; goodp &= W != 0
        inv = np.array([pow(int(x), -1, p) if x else 0 for x in range(p)], dtype=np.int64)
        tau = (mp*inv[npn]) % p
        k = goodp & ER[p][tau]; first[str(p)] += int((alive & k).sum()); alive &= ~k
    for nn in n[alive]:
        nn = int(nn); Sx = m*m + nn*nn
        if Sx % 25 == 0 or Sx % 169 == 0: undecided.append((m, nn))
        else:
            passed += 1; deg_pass += L.degenerate(m, nn)
und_fail = 0
for m, nn in undecided:
    if CS.empty(m, nn): und_fail += 1
    else: passed += 1; deg_pass += L.degenerate(m, nn)
print('  coprime ratios: %d' % tot); ok &= tot == 7600457
for k in order: print('    first obstruction at %-4s: %8d  (%.4f)' % (k, first[k], first[k]/tot))
print('    25 or 169 divides m^2+n^2, decided by class_selmer.empty: %d ratios, %d without a point at 5 or 13' % (len(undecided), und_fail))
print('  ratios with points everywhere: %d (COMPLETE.md section 7: 68,616 + 1,523 = 70,139), of them degenerate %d (1,523)' % (passed, deg_pass))
ok &= passed == 70139 and deg_pass == 1523
print('  killed at the level of the ratio: %d of %d = %.4f' % (tot - passed, tot, (tot - passed)/tot))

# ------------------------------------------------------------ Part 3
print('Part 3: label classes of unit tuples at good primes p = 1 (mod 4), p < 200 (good residues allowing the class)')


def is_good(p, r): return (r*(r**4 - 1)*L.Q1(r, 1)*L.Q2(r, 1)) % p != 0


names = ['0000', '0001', '0010', '0011', '0100', '0101', '0110', '0111']       # (e0, e8, eL, eU) modulo 1111, e0 = 0
never0 = []
print('  p    p mod 8  good   ' + '  '.join(names))
for p in [q for q in L.primes_upto(200) if q % 4 == 1 and q >= 17]:
    c = chitab(p); io = next(x for x in range(2, p) if (x*x + 1) % p == 0)
    good = [r for r in range(p) if is_good(p, r)]
    MU = np.asarray(good, dtype=np.int64).reshape(-1, 1)
    u = np.concatenate([np.arange(p, dtype=np.int64), [1]]).reshape(1, -1); v = np.concatenate([np.ones(p, dtype=np.int64), [0]]).reshape(1, -1)
    fs = ((MU*v, u), (v, -MU*u), ((MU + 1)*(u - v), (MU - 1)*(u + v)), ((MU - 1)*(u - v), (MU + 1)*(u + v)))
    lab = np.zeros((len(good), p + 1), dtype=np.int64); valid = np.ones((len(good), p + 1), dtype=bool); nz = np.zeros((len(good), p + 1), dtype=np.int8)
    for j, (a, b) in enumerate(fs):
        x1 = c[(a + io*b) % p]; x2 = c[(a - io*b) % p]
        z = (x1 == 0) | (x2 == 0); nz += z
        e = np.where(x1 != 0, x1, x2)                  # the class of the form: that of a non-zero component
        valid &= z | (x1 == x2)
        lab |= ((e == -1).astype(np.int64) << (3 - j))
    valid &= nz <= 1
    lab = np.where(lab >= 8, 15 - lab, lab)             # modulo 1111
    counts = []
    for k in range(8): counts.append(int(((lab == k) & valid).any(axis=1).sum()))
    if counts[0] == 0: never0.append(p)
    print('  %-4d %d        %-5d  ' % (p, p % 8, len(good)) + '  '.join('%4d' % x for x in counts))
print('  primes p < 200 at which 0000 is allowed at no good residue: %s' % never0)
ok &= never0[:3] == [17, 41, 73]

# ------------------------------------------------------------ Part 4
print('Part 4: valuations of the classes at the odd primes of mn(m^2-n^2) (exact_local, four forms)')
st = {r: [0, 0] for r in (1, 3, 5, 7)}
while min(v[0] for v in st.values()) < 60:
    m = rng.randrange(2, 4000); n = rng.randrange(1, m)
    if gcd(m, n) != 1: continue
    for q in set(L.primes_upto(60)[1:]):
        if (m*n*(m*m - n*n)) % q or st[q % 8][0] >= 60: continue
        Lc, al = X.allowed_at(L.forms5(m, n)[:4], q)
        if not al: continue
        st[q % 8][0] += 1; st[q % 8][1] += any(lab[0] == 1 for t in al for lab in t)
for r in (1, 3, 5, 7):
    print('  q = %d (mod 8): %d (ratio, prime) cases with a local point, %d with a class of odd valuation in the allowed set' % (r, st[r][0], st[r][1]))
ok &= st[3][1] == 0 and st[5][1] == 0 and st[1][1] > 0 and st[7][1] > 0
print('# matches' if ok else '# DIFFERS')
