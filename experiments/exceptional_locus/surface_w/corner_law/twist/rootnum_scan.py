# Written with Claude (an AI model). push4_twist step 4: root numbers w(E_n), n = core(e m k), for the natural
# classes e = 1, core|ab|, k, core|ab| k on every fibre r <= R, and Monsky 2-Selmer ranks for e = 1 and e = core|ab|:
# is any sign forced (as on W, where n = core(m ab) is always congruent)?
import sys, collections
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, taus_upto
from badprime_filter import monsky_s, rootE
from sel_review import sqfree
R = int(sys.argv[2]); k = int(sys.argv[1])
pi = pi_of_k(k)
W = collections.defaultdict(collections.Counter); S = collections.defaultdict(collections.Counter)
for r, s in taus_upto(R):
    s1, s2 = fibre_T(pi, r, s); a, b = s1 + s2, s1 - s2; m = s1*s2
    eab = sqfree(a*b)
    for name, e in [('1', 1), ('core|ab|', eab), ('k', k), ('k core|ab|', sqfree(k*eab))]:
        n = sqfree(e*m*k); W[name][rootE(n)] += 1
        if name in ('1', 'core|ab|') and r <= 40: S[name][min(monsky_s(n), 6)] += 1
for name in W: print('k', k, 'class', name, 'root numbers of E_core(e m k):', dict(W[name]))
for name in S: print('k', k, 'class', name, 'Monsky s = dim Sel2 - 2 (r <= 40):', dict(sorted(S[name].items())))
