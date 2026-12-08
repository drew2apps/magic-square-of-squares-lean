# Written with Claude (an AI model). L1/L2 in the EVEN pattern with v(X) v(Y) != 0 (v(a1) = v(b1) mod 2, |v(a1)| != |v(b1)|):
# predicted point with tuple (a1, b1, lambda c, lambda c), c = the one of a1, b1 with larger |valuation|.
# Consequence: at every split l = 1 mod 8 the unit tuple (e,1,1,1) is in the local image: lambda = -1: v(a1)=2 (unit part
# non-residue), v(b1)=0 (residue) -> (e,1,e*e,e*e) = (e,1,1,1); lambda = 1: v(a1)=0 (non-residue), v(b1)=2 -> (e,1,1,1).
import sys, random
sys.path.insert(0, '.')
import cypari2
from odd_point import build, tuple_cls, magic_ok, cls, lam
from sympy import isprime
pari = cypari2.Pari()
random.seed(5)
tot = bad = 0
for p in [17, 41, 73, 89, 97, 113, 137, 193, 233, 241, 257, 281, 313, 337, 353, 401, 409, 433, 449, 457]:
    L = lam(p)
    for _ in range(40):
        va, vb = random.choice([(2, 0), (0, 2), (-2, 0), (0, -2), (2, 4), (3, 1), (1, -3), (4, 0)])
        O = pari(f"O({p}^60)")
        ua, ub = random.randint(1, p**6), random.randint(1, p**6)
        if ua % p == 0 or ub % p == 0: continue
        a1, b1 = pari(p)**va*(ua+O), pari(p)**vb*(ub+O)
        z = build(p, a1, b1); tot += 1
        if z is None or not magic_ok(z, p): bad += 1; continue
        ca, cb = cls(a1, p), cls(b1, p); big = ca if abs(va) > abs(vb) else cb
        def mul(c):
            if L == 1: return c
            return (c.replace('e', '') or '1') if 'e' in c else (c if c != '1' else '') + 'e'
        if tuple_cls(z, p) != [ca, cb, mul(big), mul(big)]: bad += 1
    # the (e,1,1,1) witness
    nr = next(x for x in range(2, p) if pow(x, (p-1)//2, p) == p-1)
    O = pari(f"O({p}^60)")
    a1, b1 = (pari(p)**2*(nr+O), 1+O) if L == -1 else (nr+O, pari(p)**2*(1+O))
    z = build(p, a1, b1)
    w = tuple_cls(z, p) if z is not None and magic_ok(z, p) else None
    if w != ['e', '1', '1', '1']: print('witness failed at', p, w)
print('even-pattern points', tot, 'failures (not a point / magic / prediction):', bad, '; (e,1,1,1) witnesses built at all 20 primes unless listed above')
