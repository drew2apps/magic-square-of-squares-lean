"""Written by an AI model, not read by a person.

Counts for PAIRING_CONJECTURE.md, part C: how many ratios Theorems E, G and the explicit corollaries E1, E2, G1 cover.

 (a) every coprime non-degenerate ratio m <= MA (default 5000): the explicit corollaries E1, E2, G1 (for odd m, n applied
     to the partner), and how many of the covered ratios pass both tier-A tests (the 484 residue classes of
     scripts/census/g1_full/modp_classes.txt; no prime = 5 (8) to an odd power in m^2+n^2);
 (b) every coprime non-degenerate ratio m <= MA that passes both tier-A tests: the general criteria E and G;
 (c) every coprime non-degenerate ratio with H2 and m <= MB (default 1000): the general criteria E and G;
 (d) degenerate ratios m <= 3000: nothing may be covered;
 (e) the Dirichlet family (p, 4), p prime = +-3 (8), p = +-1 (5) and the G1 family (p, 4), p <= 10^5: counts.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/pairing_conjecture/family_counts.py [MA MB]"""
import sys, math, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import famlib as F
MA, MB = (int(x) for x in sys.argv[1:3]) if len(sys.argv) > 2 else (5000, 1000)
ok = True
N = 2*MA + 2
spf = list(range(N))
for i in range(2, int(N**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, N, i):
            if spf[j] == j: spf[j] = i
a35 = [True]*N; h5 = [False]*N
for x in range(2, N):
    p = spf[x]; y = x // p
    a35[x] = a35[y] and (p == 2 or p % 8 in (3, 5)); h5[x] = h5[y] or p % 8 == 5
PR = sorted(F.CL)
TAB = {p: [[bool(b) and (a * pow(b, -1, p)) % p in F.CL[p] for b in range(p)] for a in range(p)] for p in PR}
def in484(m, n): return any(TAB[p][m % p][n % p] for p in PR)
def expl(m, n):
    """explicit corollaries for opposite parity, 4 | mn (same as famlib.explicit, with tables)"""
    out = set()
    a = a35[m] and a35[n]
    if a and (h5[m - n] or h5[m + n]): out.add('E1')
    if a35[m - n] and a35[m + n]:
        if any(q % 8 == 5 for q in F.fact(m*m + n*n)): out.add('E2')
    if a and (m*n) % 8 == 4 and all(q % 8 == 1 for q in F.fact(m*m + n*n)): out.add('G1')
    return out
# ---------------- (a), (b)
c = collections.Counter(); passA = []; chk = 0
for m in range(2, MA + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1: continue
        if (m*n) % 2: mm, nn = (m + n)//2, (m - n)//2
        else: mm, nn = m, n
        h2 = (mm*nn) % 4 == 0
        t484 = in484(m, n)
        ex = expl(mm, nn) if h2 else set()
        if F.degenerate(m, n):
            c['degenerate'] += 1; c['degenerate, explicit corollary (must be 0)'] += bool(ex); c['degenerate, in the 484 classes (must be 0)'] += t484; continue
        if not ex and t484: c['ratios'] += 1; c['H2'] += h2; continue
        c['ratios'] += 1; c['H2'] += h2
        pa = not t484 and not F.bad5(m, n)
        if pa: passA.append((m, n)); c['pass tier A'] += 1
        if ex:
            if chk < 2000 and (m + 7*n) % 97 == 0: chk += 1; ok &= ex == F.explicit(m, n)
            for e in ex: c[e] += 1; c[e + ', pass tier A'] += pa
            c['E1 or E2'] += bool(ex & {'E1', 'E2'}); c['E1 or E2 or G1'] += 1; c['E1 or E2 or G1, pass tier A'] += pa
            c['E1 or E2 or G1, not in the 484 classes'] += not t484
print('(a) coprime non-degenerate ratios m <= %d: %s' % (MA, dict(sorted(c.items()))))
ok &= c['degenerate, explicit corollary (must be 0)'] == 0 and c['degenerate, in the 484 classes (must be 0)'] == 0
print('    (famlib.explicit recomputed on %d of the covered ratios)' % chk)
b = collections.Counter()
for m, n in passA:
    s = F.crit(m, n); b['ratios'] += 1; b['H2'] += F.H2(m, n)
    b['E on a side'] += 'E' in s; b['E or G on a side'] += 'E' in s or 'G' in s
    b['E or G on E_08 of the ratio'] += s[0] is not None; b['E or G on E_08 of the partner'] += s[1] is not None
    if m <= 2000: b['m <= 2000'] += 1; b['m <= 2000, E on a side'] += 'E' in s; b['m <= 2000, E or G on a side'] += 'E' in s or 'G' in s
print('(b) the ratios m <= %d passing both tier-A tests: %s' % (MA, dict(sorted(b.items()))))
ok &= b['H2'] == b['ratios']
# ---------------- (c)
g = collections.Counter()
for m in range(2, MB + 1):
    for n in range(1, m):
        if math.gcd(m, n) != 1 or F.degenerate(m, n): continue
        g['ratios'] += 1
        if not F.H2(m, n): continue
        s = F.crit(m, n); g['H2'] += 1; g['E on a side'] += 'E' in s; g['E or G on a side'] += 'E' in s or 'G' in s
print('(c) coprime non-degenerate ratios m <= %d: %s' % (MB, dict(sorted(g.items()))))
# ---------------- (d)
deg = set()
for x in range(1, 80):
    for y in range(1, x):
        if math.gcd(x, y) == 1 and (x - y) % 2:
            p, q = x*x - y*y, 2*x*y; deg.add((max(p, q), min(p, q)))
            s, d = abs(p + q), abs(p - q)
            if d > 0: deg.add((max(s, d), min(s, d)))
deg = sorted(q for q in deg if q[0] <= 3000 and math.gcd(*q) == 1)
dd = collections.Counter()
for m, n in deg:
    assert F.degenerate(m, n) and F.H2(m, n)
    s = F.crit(m, n); dd['ratios'] += 1; dd['E or G on a side'] += s != (None, None); dd['explicit corollary'] += bool(F.explicit(m, n))
print('(d) degenerate ratios m <= 3000: %s' % dict(dd))
ok &= dd['E or G on a side'] == 0 and dd['explicit corollary'] == 0
# ---------------- (e)
e = collections.Counter(); first = []
for p in range(5, 10**5):
    if p % 8 not in (3, 5) or not F.P.isprime(p): continue
    e['primes p = +-3 (8), 5 <= p < 10^5'] += 1
    d1 = p % 5 in (1, 4); e['p = +-1 (5)  (Corollary E1 by Dirichlet)'] += d1
    A5 = F.has5(p - 4) or F.has5(p + 4); C1 = all(q % 8 == 1 for q in F.fact(p*p + 16))
    e['a prime 5 (8) divides p^2-16  (E1)'] += A5; e['every prime of p^2+16 is 1 (8)  (G1)'] += C1
    e['E1 or G1'] += A5 or C1
    pa = not F.tierA(p, 4); e['(p,4) passes tier A'] += pa; e['(p,4) passes tier A and E1 or G1'] += pa and (A5 or C1)
    e['p^2+16 prime'] += bool(F.P.isprime(p*p + 16))
    if pa and (A5 or C1) and len(first) < 8: first.append(p)
print('(e) the ratios (p, 4): %s; first tier-A passers covered: p = %s' % (dict(e), first))
print('# matches' if ok else '# DIFFERS')
