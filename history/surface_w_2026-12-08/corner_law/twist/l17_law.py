# Written with Claude (an AI model). push4_twist: at a killing prime l (= +-1 mod 8, (k/l) = -1), is local solubility
# of the fibre over T decided by whether l divides s1 s2 (s1 + s2)(s1 - s2) (T l-adically near the special locus)?
import sys, json, collections
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, taus_upto
from sel_review import local_image
for k, l, R in [(5233, 17, 60), (5233, 41, 40), (2753, 41, 50), (3761, 79, 40), (12377, 79, 40)]:
    pi = pi_of_k(k); c = collections.Counter()
    for r, s in taus_upto(R):
        s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
        sol = bool(local_image(fl, l)[0])
        div = {'s1': s1 % l == 0, 's2': s2 % l == 0, 'a': (s1+s2) % l == 0, 'b': (s1-s2) % l == 0}
        c[(sol, tuple(x for x in div if div[x]))] += 1
    tot = sum(c.values()); solv = sum(v for (so, _), v in c.items() if so)
    print(f'k {k} l {l}: fibres {tot}, soluble at l {solv} ({100*solv/tot:.1f}%), 2/l = {100*2/l:.1f}%;', dict(sorted(c.items(), key=lambda z: -z[1])))
