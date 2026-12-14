# Written with Claude (an AI model). Tier D. Step 1 of the brief: explicit odd-pattern points with level-1 tuple
# (p,1,1,1) at p = 73, 233 and 5233 (split model a1 = p, b1 = p^2), rebuilt as p-adic magic squares of squares
# (eight line sums checked), with their level-2 tuples.
import sys
sys.path.insert(0, '.'); sys.path.insert(0, '../corner')
import cypari2
from odd_point import build, tuple_cls
from lev2 import level2, magic_ok, two_sqrt_pi
pari = cypari2.Pari()
for p in (73, 233, 5233):
    O = pari(f"O({p}^60)")
    for (a1, b1, lab) in ((pari(p)*(1+O), pari(p)**2*(1+O), 'a1 = p, b1 = p^2'), (pari(p)*(1+O), pari(p)**2*(3+O)**2, 'a1 = p, b1 = 9 p^2')):
        z = build(p, a1, b1)
        print(f'p={p} {lab}: line sums ok {magic_ok(z, p, 60)}; level-1 tuple {tuple_cls(z, p)}; level-2 tuples {level2(z, p, p, two_sqrt_pi(p))}')
        print('    z1..z9 mod p^4:', [str(pari.truncate(w + pari(f"O({p}^4)"))) for w in z])
