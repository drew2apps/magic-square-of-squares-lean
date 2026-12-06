"""Written by an AI model, not read by a person.

The explicit points of LOCAL_LAW.md (proofs of LL-2 and LL-5, "if" direction), checked on integer ratios.
At 2 (4 | m, n odd): (u, v) = (1, 1) has the classes of tau+ = (2,1,1,7), (-1, 1) those of tau- = (2,1,14,2).
At 5 (25 | m^2 + n^2; iota = m/n mod 5, c = v_5(m^2+n^2), w = (m - iota n)/5^c, eta = chi(1 + iota)):
    eta = +1 (m/n = 3 mod 5): c >= 3: (-49, 1);  c = 2 and chi(w) = chi(n): (-124, 1)
    eta = -1 (m/n = 2 mod 5): c >= 3: (1, 25);   c = 2 and chi(w) = -chi(n): (1, 125)
(the two remaining cases, c = 2 with the other character, use a point that depends on w/n modulo 125; LOCAL_LAW.md).
Each class is decided with the lifting lemmas at precision 12 (2) and 10 (5).  Ratios: all coprime m > n > 0,
m <= 400, in the stated cases.
usage (from the repository root): python3 -I experiments/local_laws_and_pairings/local_law_2_5/ll_witness.py"""
import sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ll_lib as LL
print('# Written by an AI model, not read by a person. Output of ll_witness.py.')
def labels(p, m, n, u, v, k, iota=None):
    out = []
    for f in LL.forms(m, n):
        z = LL.value(f, u, v)
        out.append(LL.status2(z, k) if p == 2 else LL.status1(z, k, p, iota)[0])
    return tuple(out)
iota = LL.sqrt_m1(5, 10); n2 = g2 = 0; cnt = {}; ok = True
for m in range(2, 401):
    for n in range(1, m):
        if math.gcd(m, n) != 1: continue
        if m % 4 == 0:
            for name, pt in (('tau+', (1, 1)), ('tau-', (-1, 1))):
                lab = labels(2, m, n, pt[0], pt[1], 12); want = LL.tuple_label(LL.TAU[name], 2)
                n2 += 1; g2 += lab in (want, LL.unit_orbit(want, 2))
        C = m*m + n*n
        if C % 25 == 0:
            c = LL.vp(C, 5); io = iota if (m - iota*n) % 5 == 0 else -iota
            w = ((m - io*n) % 5**10) // 5**c; eta = LL.chi(1 + io, 5); same = LL.chi(w, 5) == LL.chi(n, 5)
            if eta == 0: pt = (-49, 1) if c >= 3 else ((-124, 1) if same else None)          # chi = 0 means a square: eta = +1
            else: pt = (1, 25) if c >= 3 else ((1, 125) if not same else None)
            key = ('eta=%+d' % (1 - 2*eta), 'c>=3' if c >= 3 else ('c=2,chi(w)=chi(n)' if same else 'c=2,chi(w)=-chi(n)'))
            cnt.setdefault(key, [0, 0, 0])
            if pt is None: cnt[key][2] += 1; continue
            want = LL.tuple_label(LL.TAU['tau+'], 5); lab = labels(5, m, n, pt[0], pt[1], 10, iota)
            cnt[key][0] += 1; cnt[key][1] += lab in (want, LL.unit_orbit(want, 5))
print('p = 2: ratios with 4 | m, m <= 400: the points (1,1) and (-1,1) have the classes of tau+ and tau-: %d of %d (ratio, tuple) cases' % (g2, n2)); ok &= g2 == n2
for key in sorted(cnt):
    a, b, s = cnt[key]; print('p = 5: %s %s: explicit point has the common label of tau+ and tau-: %d of %d ratios; ratios in a case without a fixed point: %d' % (key[0], key[1], b, a, s)); ok &= a == b
print('# matches' if ok else '# DIFFERS')
