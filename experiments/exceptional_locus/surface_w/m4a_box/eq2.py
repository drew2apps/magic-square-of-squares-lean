# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# eq2: E'' = Jac(C_AD / (X -> -1/X)): Y^2 = H(U)/H(0), U = X - 1/X, F8(X)/X^4 = H(U). The class of
# Psi_AD = B_AD - B_BC can only live in E''(K) (sgn.py: (s, s') = (1, 1)); K-rank of E'' = 0 => Psi_AD bounded there.
# Written with Claude (an AI model), agent B3BOX. Tier D.
import sys, json; sys.path.insert(0, '.')
from conn import *
from math import gcd
fs = [(R, S) for R in range(2, 60) for S in range(1, R) if gcd(R, S) == 1 and (R - S) % 2]
import random; random.seed(1); random.shuffle(fs); fs = fs[:int(sys.argv[1])]
from collections import Counter
c = Counter()
for R, S in fs:
    setup(R, S)
    gp('F8 = prod(k=1, 8, Lv(k, x)); L = F8; H = 0; '
       'forstep(k = 4, 0, -1, my(ck = polcoef(L, 4 + k, x)); H += ck*u^k; L -= ck*x^4*(x - 1/x)^k*0 + ck*(x^2 - 1)^k*x^(4-k)); '
       'if(L != 0, error("not invariant"))')
    gp('h_ADq = H/subst(H, u, 0)')
    gp('cA_ADq = polcoef(h_ADq, 4, u); cB_ADq = polcoef(h_ADq, 3, u); cC_ADq = polcoef(h_ADq, 2, u); cD_ADq = polcoef(h_ADq, 1, u)')
    gp('a2_ADq = cC_ADq - cD_ADq^2/4; E_ADq = ellinit([cD_ADq, a2_ADq, 2*cB_ADq, -4*cA_ADq, a2_ADq*(-4*cA_ADq)])')
    ok = qmodel('ADq')
    o = dict(r=R, s=S, qmodel=ok)
    if ok:
        for tag, E in (('q', 'Eq_ADq'), ('qm', 'Eqm_ADq')):
            rk = gp(f'iferr(alarm(60, ellrank(ellminimalmodel({E}), 1)[1..2]), e, 0)')
            o[tag] = [int(v) for v in rk] if str(gp.type(rk)) == 't_VEC' else None
    c[(str(o.get('q')), str(o.get('qm')))] += 1
    print(json.dumps(o), flush=True)
print(dict(c))
