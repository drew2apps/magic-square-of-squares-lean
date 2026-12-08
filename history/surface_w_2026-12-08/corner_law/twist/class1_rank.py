# Written with Claude (an AI model). push4_twist step 4: is E_core(m k) (class e = 1) forced to positive rank?
# Monsky says dim Sel2 >= 4 on every fibre r <= 40; here PARI ellrank [lo, hi] on fibres with w = +1 and w = -1.
import sys, collections
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, taus_upto
from badprime_filter import monsky_s, rootE, pari
from sel_review import sqfree
k = int(sys.argv[1]); N = int(sys.argv[2])
pi = pi_of_k(k); c = collections.Counter(); rows = []
for r, s in taus_upto(14):
    s1, s2 = fibre_T(pi, r, s); n = sqfree(s1*s2*k)
    E = pari.ellinit([0, 0, 0, -n*n, 0]); rk = pari.ellrank(E)
    lo, hi = int(rk[0]), int(rk[1]); w = rootE(n); sM = monsky_s(n)
    c[(w, lo, hi)] += 1; rows.append(((r, s), n, w, sM, lo, hi))
    if len(rows) >= N: break
for x in rows[:12]: print(x)
print('k', k, '(w, ellrank lo, hi) counts over', len(rows), 'fibres:', dict(c))
