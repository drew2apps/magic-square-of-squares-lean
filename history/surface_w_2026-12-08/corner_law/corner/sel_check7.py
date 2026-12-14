# Written with Claude (an AI model). Local check of the global class tuple T = (p, 1, 1, 1) (corner-law class
# Variant: only l = 7 (mod 8) in [LO, B] (l = 1 mod 8 is covered by L1/L2, l = +-3 mod 8 by the trivial square).
# t_a t_b = p, odd at p) for the four-circle descent on V, at every place l <= B:
#   l = p: explicit odd-pattern p-adic point with tuple (p,1,1,1) (needs lambda_p = 1);  l = 2, infinity, l = +-3 mod 8,
#   and l = +-1 mod 8 with (p/l) = 1: the trivial square (tuple (1,1,1,1) = T_l);  l = +-1 mod 8 with (p/l) = -1:
#   an explicit l-adic point with tuple (e,1,1,1) found by search (verify_all.points; each point's line sums checked).
import sys, json
sys.path.insert(0, '.')
import cypari2
from sympy import isprime, legendre_symbol
from verify_all import points, close
from circimg import red_cls
from odd_point import build, tuple_cls, magic_ok
pari = cypari2.Pari()

p = int(sys.argv[1]); B = int(sys.argv[2]); N = int(sys.argv[3]); LO = int(sys.argv[4])
assert p % 8 == 1 and pow(2, (p-1)//4, p) == 1
# l = p
O = pari(f"O({p}^60)")
z = build(p, pari(p)*(1+O), pari(p)**2*(1+O))
tp = tuple_cls(z, p)
print('l = p =', p, ': explicit point a1 = p, b1 = p^2; magic sums ok:', magic_ok(z, p), '; tuple', tp, flush=True)
res = {'p': p, 'B': B, 'at_p': tp, 'checks': {}}
fails = []
for l in range(3, B+1):
    if not isprime(l) or l == p: continue
    if l % 8 in (1, 3, 5) or l < LO or legendre_symbol(p % l, l) == 1:
        res['checks'][l] = 'trivial point'; continue
    hit = None
    for (A, Bc, D, E), info in points(l, N, seed=l, pv0=0.85):
        key = ','.join(red_cls(c[2], l) for c in (A, Bc, D, E))
        if key == 'e,1,1,1':
            z2, z8 = A[0]-A[1], A[0]+A[1]; z4, z6 = Bc[0]-Bc[1], Bc[0]+Bc[1]; z9, z1 = D[0]-D[1], D[0]+D[1]; z7, z3 = E[0]-E[1], E[0]+E[1]
            sq = [z1**2, z2**2, z3**2, z4**2, 1, z6**2, z7**2, z8**2, z9**2]
            lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
            if all(close(sum(sq[i] for i in L) - 3, l) for L in lines):
                hit = (info[0], str(pari.truncate(info[1] + pari(f"O({l}^6)"))), str(pari.truncate(info[2] + pari(f"O({l}^6)"))))
                break
    res['checks'][l] = hit if hit else 'NOT FOUND'
    if not hit: fails.append(l)
    print(l, l % 8, 'needs (e,1,1,1):', 'found chart/t1/t2 = ' + str(hit) if hit else 'NOT FOUND', flush=True)
print('summary: p =', p, 'B =', B, 'places l <= B needing a search:', sum(1 for v in res['checks'].values() if v != 'trivial point'), 'not found:', fails)
json.dump(res, open(f'sel_check7_{p}_{LO}_{B}.json', 'w'))
