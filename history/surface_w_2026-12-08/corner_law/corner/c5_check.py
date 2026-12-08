# Written with Claude (an AI model). Rebuild C5 points as l-adic magic squares of squares (PARI) and recompute the
# four circle classes with the generic class function; compare with the F_l prediction (e,1,1,1).
import sys
sys.path.insert(0, '.')
import cypari2
from circimg import red_cls
pari = cypari2.Pari()
def chi(a, l): a %= l; return 0 if a == 0 else (1 if pow(a, (l-1)//2, l) == 1 else -1)
bad = 0; n = 0
for l in [71, 79, 103, 127, 167, 191, 199, 223, 1009, 10007, 99991]:
    O = pari(f"O({l}^40)")
    for x in range(2, l-1):
        v = [1+x, 1-x, 1-2*x, 1+2*x]
        if any(chi(w, l) != 1 for w in v): continue
        z1, z9, z2, z8 = [pari.sqrt(pari(w) + O) for w in v]
        one = 1 + O
        z4 = z6 = one; z3, z7 = z1, z9
        sq = [z1**2, z2**2, z3**2, z4**2, one, z6**2, z7**2, z8**2, z9**2]
        lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        assert all(sum(sq[i] for i in L) - 3 == 0 or pari.valuation(sum(sq[i] for i in L) - 3, l) >= 35 for L in lines)
        ts = [2+z2+z8, 2+z4+z6, 2+z9+z1, 2+z7+z3]
        if any(t == 0 or pari.valuation(t, l) > 0 for t in ts): continue
        key = ','.join(red_cls(t, l) for t in ts)
        pred = ('e' if chi(int(pari.lift(pari.Mod(pari.truncate(ts[0]), l))), l) == -1 else '1')
        n += 1
        if key.split(',')[0] != pred or key.split(',')[1] != '1' or key.split(',')[2] != key.split(',')[3]: bad += 1
        if key == 'e,1,1,1': break
    print(l, 'last tuple', key, flush=True)
print('C5 points rebuilt', n, 'inconsistencies', bad)
