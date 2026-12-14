# Written with Claude (an AI model). The class e = 1 (g_A = core|ab|) is the one that B(sigma) would impose; is it
# excluded on F_tau by the bad primes alone (some p = 1 mod 4 of N W with (ab/p) = -1), and if not, by which good
# prime? Also checks the formula chi_p(ab) = chi_p(r s (r^2 - s^2)) at the primes p of W.
import sys, json
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import lawcrit as L
from goodimg import good_pair_image, is_good, sqrt_tab, chi
R0, R1 = int(sys.argv[1]), int(sys.argv[2])
n = surv = 0; wform = wbad = 0; needgood = []; tabs = {}
for r in range(R0, R1 + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
        PN, PW = L.primes_of(N), L.primes_of(L.octic(s1, s2))
        for p in PW:
            if p > 3: wform += 1; wbad += L.leg(a*b, p) != L.leg(r*s*(r*r - s*s), p)
        n += 1
        if any(L.leg(abs(a*b), p) for p in PN + PW if p % 4 == 1): continue
        surv += 1
        # good primes: kill (chi(g), 0) with g = |ab|
        for p in range(5, 3000, 4):
            if any(p % k == 0 for k in range(2, int(p**.5) + 1)) or not is_good(r, s, p): continue
            if chi(abs(a*b), p) == 0: continue
            if p not in tabs: tabs[p] = sqrt_tab(p)
            img = good_pair_image(r, s, p, tabs[p])
            if (1, 0) not in img and (1, 1) not in img:   # e/e0 = core|ab| (i.e. e = 1) impossible, whatever f
                needgood.append(((r, s), p)); break
        else:
            needgood.append(((r, s), None))
print(f'r in [{R0},{R1}]: fibres {n}; e = 1 NOT excluded by bad primes on {surv} ({100*surv/n:.1f}%);',
      'good prime needed: max', max([p for _, p in needgood if p] or [0]), 'unresolved', [t for t, p in needgood if p is None][:10])
print('formula chi(ab) = chi(rs(r^2-s^2)) at W primes: tested', wform, 'failures', wbad)
