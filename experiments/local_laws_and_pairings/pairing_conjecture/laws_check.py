"""Written by an AI model, not read by a person.

Checks for PAIRING_CONJECTURE.md, part C (Theorems E and G), on stored data and by symbolic computation.

 A. The local laws of Theorem E on the 6,904 residual tuples at the 937 ratios of explore4/out_*.jsonl:
    (L1) odd p | mn and v_p(d0 d8) odd  =>  p = +-1 (8);        (L1') the same for p | m^2-n^2 and dL dU;
    (L2) opposite parity (4 | mn):  v_2(d0 d8) is odd, and deltaLU = +-1 (mod 8);
         both odd (m = +-n mod 8):  v_2(dL dU) is odd, and delta08 = +-1 (mod 8);
    (L3) delta08 is among famlib.candidates(m, n) and deltaLU among famlib.candidates(partner).
 B. Theorem G against the kill flags of EXPLORATION_4's tables: where no candidate is in the radical of Theta on S'
    (E_08 of the ratio, resp. of the partner), every residual tuple is flagged killed on E_08, resp. E_LU; and more
    generally every tuple whose delta is not in the radical is flagged killed on that curve.
 C. Symbolic identities (sympy) behind the class map on E_08 (Lemma C1) and Hilbert 90 (Lemma S1).
 D. The sign Theta(2, sqf(mn)) = -1 iff mn = 4 (mod 8), for all coprime m > n of opposite parity, 4 | mn, m <= MD
    (default 700), with every prime of m^2+n^2 = 1 (8) and no prime = 5 (8) in m^2-n^2 (then 2 and sqf(mn) are in S');
    note2's Theta is used.  Also: 2 in S' iff no prime = 5 (8) divides AC; sqf(2mn) in S' iff none divides A;
    sqf(mn) in S' iff every prime of C is 1 (8)   (note2's Sprime), for m <= 150.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/pairing_conjecture/laws_check.py [MD]"""
import sys, json, math, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import famlib as F
MD = int(sys.argv[1]) if len(sys.argv) > 1 else 700
ok = True
def vp(x, p):
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
rows = []
for f in ('out_997.jsonl', 'out_15000_0.jsonl', 'out_15000_1.jsonl'):
    rows += [json.loads(l) for l in open(F.RP / 'explore4' / f) if l.startswith('{')]
c = collections.Counter()
for r in rows:
    m, n = r['m'], r['n']; opp = (m*n) % 2 == 0; A = m*m - n*n
    s08 = F.crit_side(m, n); sLU = F.crit_side(*F.partner(m, n))
    c['ratios'] += 1; c['ratios with H2'] += F.H2(m, n); c['E on a side'] += 'E' in (s08[0], sLU[0])
    G = 'G' in (s08[0], sLU[0]); c['G on a side'] += G; pa = not F.tierA(m, n); c['pass tier A'] += pa; c['G on a side and pass tier A'] += G and pa
    for t, k in r['tuples']:
        d0, d8, dL, dU = t; c['tuples'] += 1
        for p in F.fact(m*n):
            if p > 2 and vp(d0*d8, p) % 2: c['L1 cases'] += 1; c['L1 holds'] += p % 8 in (1, 7)
        for p in F.fact(A):
            if p > 2 and vp(dL*dU, p) % 2: c['L1\' cases'] += 1; c['L1\' holds'] += p % 8 in (1, 7)
        d08 = F.sqf(m*n*d0*d8); dLU = F.sqf(A*dL*dU)
        if opp: c['L2 holds'] += vp(d0*d8, 2) % 2 == 1 and dLU % 8 in (1, 7)
        else: c['L2 holds'] += vp(dL*dU, 2) % 2 == 1 and d08 % 8 in (1, 7)
        c['L3 holds'] += d08 in s08[1] and dLU in sLU[1]
        if s08[0] == 'G': c['G08 tuples'] += 1; c['G08 killed on E_08'] += k['08'] == 1
        if sLU[0] == 'G': c['GLU tuples'] += 1; c['GLU killed on E_LU'] += k['LU'] == 1
        c['delta08 not in radical'] += d08 not in s08[2]; c['delta08 not in radical, killed on E_08'] += d08 not in s08[2] and k['08'] == 1
        c['deltaLU not in radical'] += dLU not in sLU[2]; c['deltaLU not in radical, killed on E_LU'] += dLU not in sLU[2] and k['LU'] == 1
        c['delta08 in radical, killed on E_08 all the same (by a class with b_r != 1)'] += d08 in s08[2] and k['08'] == 1
        c['deltaLU in radical, killed on E_LU all the same'] += dLU in sLU[2] and k['LU'] == 1
print('A/B. ' + ', '.join('%s: %d' % kv for kv in sorted(c.items())))
ok &= c['L1 cases'] == c['L1 holds'] and c['L1\' cases'] == c['L1\' holds'] and c['L2 holds'] == c['tuples'] == c['L3 holds'] == 6904
ok &= c['E on a side'] == 0 and c['G08 tuples'] == c['G08 killed on E_08'] and c['GLU tuples'] == c['GLU killed on E_LU']
ok &= c['delta08 not in radical'] == c['delta08 not in radical, killed on E_08'] and c['deltaLU not in radical'] == c['deltaLU not in radical, killed on E_LU']
kc = collections.Counter()
for l in open(HERE / 'keepers57.txt'):
    if l[0] == '#': continue
    m, n = map(int, l.split()[0].split(',')); a, b = F.crit(m, n); kc['ratios'] += 1; kc['E on a side'] += 'E' in (a, b); kc['G on a side'] += 'G' in (a, b)
print('   the ratios of keepers57.txt (tier-A passers that keep a five-form tuple at the bad primes): %s' % dict(kc))
ok &= kc['E on a side'] == 0
# ---------------- C
import sympy as sp
m, n, u, v, f0, f8 = sp.symbols('m n u v f0 f8')
F0 = m**2*v**2 + n**2*u**2; F8 = n**2*v**2 + m**2*u**2
Aa, Cc = m**2 - n**2, m**2 + n**2
g = m*n*(u**2 + v**2); k = m*n*(u**2 - v**2); h = Aa*u*v
def red(e):
    e = sp.expand(e)
    return sp.expand(sp.rem(sp.rem(e, f0**2 - F0, f0), f8**2 - F8, f8))
w = f0*f8
i1 = red(w**2 - g**2 - h**2) == 0 and red(w**2 - k**2 - (Cc*u*v)**2) == 0
i2 = red((w + g)*(w + k) - u**2*(m*f0 + n*f8)**2) == 0
x = (w + g)*(w + k)/(u*v)**2
# x, x - A^2, x - C^2 as products
i3 = red(sp.numer(sp.together(x - Aa**2 - (w + g)*(g + k)/(u*v)**2))) == 0 and red(sp.numer(sp.together(x - Cc**2 - (w + k)*(g + k)/(u*v)**2))) == 0
i4 = sp.expand(g + k - 2*m*n*u**2) == 0
I = sp.I
i5 = red(sp.expand((g - I*h + w)**2 - 2*(g + w)*(g - I*h))) == 0
i6 = sp.expand((m*v + I*n*u)*(n*v - I*m*u) - (g - I*h)) == 0
print('C. w^2 = g^2 + (A u v)^2 = k^2 + (C u v)^2: %s; (w+g)(w+k) = u^2 (m f0 + n f8)^2: %s; x - A^2 = (w+g)(g+k)/(uv)^2 and x - C^2 = (w+k)(g+k)/(uv)^2: %s; '
      'g + k = 2 m n u^2: %s; (g - ih + w)^2 = 2 (g + w)(g - ih): %s; gamma0 gamma8 = g - ih: %s' % (i1, i2, i3, i4, i5, i6))
ok &= i1 and i2 and i3 and i4 and i5 and i6
# ---------------- D
d = collections.Counter()
for mm in range(2, MD + 1):
    for nn in range(1, mm):
        if math.gcd(mm, nn) != 1 or (mm*nn) % 4: continue
        A, C = mm*mm - nn*nn, mm*mm + nn*nn
        if not all(q % 8 == 1 for q in F.fact(C)) or any(q % 8 == 5 for q in F.fact(A)): continue
        th = F.Theta(A, C, 2, F.sqf(mm*nn)); d['ratios'] += 1; d['degenerate'] += F.degenerate(mm, nn)
        d['Theta(2, sqf(mn)) = -1 iff mn = 4 (8)'] += (th == -1) == ((mm*nn) % 8 == 4)
        d['mn = 4 (8)'] += (mm*nn) % 8 == 4
        if (mm*nn) % 8 == 4: d['degenerate with mn = 4 (8) (must be 0)'] += F.degenerate(mm, nn)
print('D. opposite parity, 4 | mn, m <= %d, primes of C all 1 (8), no prime 5 (8) in A: %s' % (MD, dict(d)))
ok &= d['ratios'] == d['Theta(2, sqf(mn)) = -1 iff mn = 4 (8)'] and d['degenerate with mn = 4 (8) (must be 0)'] == 0
e = collections.Counter()
for mm in range(2, 151):
    for nn in range(1, mm):
        if math.gcd(mm, nn) != 1 or (mm*nn) % 4: continue
        A, C = mm*mm - nn*nn, mm*mm + nn*nn; SP = F.Sprime(A, C); e['ratios'] += 1
        e['2 in S\' iff no 5 (8) in AC'] += (2 in SP) == (not any(q % 8 == 5 for q in F.fact(A*C)))
        e['sqf(2mn) in S\' iff no 5 (8) in A'] += (F.sqf(2*mm*nn) in SP) == (not any(q % 8 == 5 for q in F.fact(A)))
        e['sqf(mn) in S\' iff C all 1 (8)'] += (F.sqf(mm*nn) in SP) == all(q % 8 == 1 for q in F.fact(C))
print('   membership in S\' (note2\'s Sprime), opposite parity, 4 | mn, m <= 150: %s' % dict(e))
ok &= all(x == e['ratios'] for x in e.values())
print('# matches' if ok else '# DIFFERS')
