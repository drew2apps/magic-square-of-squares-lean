# Written with Claude (an AI model). Check a global class tuple T = (t_a, t_b, t_d, t_e) (odd squarefree positive
# integers, products of primes = 1 mod 4) against the four-circle local images at every prime l <= B and every prime
# of T, and at 2. For each place: the target class tuple of T at l; if it is trivial (1,1,1,1) the trivial square is a
# witness; otherwise an explicit l-adic point with that tuple is searched (circle charts; each point's line sums are
# checked), or, at an odd-pattern prime, built directly (Lemma L1/L2 construction). Prints places with no witness.
import sys, json, random
sys.path.insert(0, '.')
import cypari2
from sympy import isprime, legendre_symbol as L, factorint
from verify_all import points, close
from circimg import red_cls
from odd_point import build, tuple_cls, magic_ok
pari = cypari2.Pari()
T = [int(x) for x in sys.argv[1].split(',')]; B = int(sys.argv[2]); N = int(sys.argv[3])
I2 = {(1,1,1,1), (1,1,5,5), (5,5,1,5), (5,5,5,1)}
print('T =', T, ' 2-adic odd parts mod 8:', tuple(t % 8 for t in T), 'in found I_2:', tuple(t % 8 for t in T) in I2)
primesT = sorted(set(q for t in T for q in factorint(t)))
def target(l):
    out = []
    for t in T:
        v = 1 if t % l == 0 else 0
        u = L((t // l if v else t) % l, l)
        if l % 8 in (3, 5): out.append('p' if v else '1')
        else: out.append(('p' if v else '') + ('e' if u == -1 else '') or '1')
    return ','.join(out)
def witness(l, tg):
    if tg == '1,1,1,1': return 'trivial square'
    va = [1 if t % l == 0 else 0 for t in T]
    if va[0] != va[1] and l % 8 == 1:   # odd pattern: L1/L2 construction
        random.seed(l)
        for _ in range(400):
            ra, rb = random.randint(-3, 3), random.randint(-3, 3)
            if (ra - rb) % 2 != (va[0] - va[1]) % 2 or ra % 2 != va[0] or rb % 2 != va[1]: continue
            O = pari(f"O({l}^60)")
            ua, ub = random.randint(1, l**6), random.randint(1, l**6)
            if ua % l == 0 or ub % l == 0: continue
            z = build(l, pari(l)**ra*(ua+O), pari(l)**rb*(ub+O))
            if z is None or not magic_ok(z, l): continue
            if ','.join(tuple_cls(z, l)) == tg: return ('odd-pattern point', ra, ua, rb, ub)
        return None
    if l % 4 == 1 and va[0] == va[1] == 0 and (va[2] or va[3]):   # patterns 0010 / 0001: near-cancellation construction
        random.seed(l); O = pari(f"O({l}^80)"); iota = pari.sqrt(-1 + O)
        def red(c): return c.replace('e', '') or '1' if l % 8 == 5 else c
        for _ in range(300):
            x = random.randint(1, l**6); u = random.randint(1, l**6)
            if x % l == 0 or u % l == 0: continue
            a1 = pari(l)**-2 * (x + O)
            b1 = (iota if va[2] else 1) * a1 * (1 + pari(l)**2 * u)
            z = build(l, a1, b1)
            if z is None or not magic_ok(z, l): continue
            if ','.join(red(c) for c in tuple_cls(z, l)) == tg: return ('near-cancellation point', x, u)
        return None
    for (A, Bc, D, E), info in points(l, N, seed=l, pv0=0.5):
        key = ','.join(red_cls(c[2], l) for c in (A, Bc, D, E))
        if key == tg:
            z2, z8 = A[0]-A[1], A[0]+A[1]; z4, z6 = Bc[0]-Bc[1], Bc[0]+Bc[1]; z9, z1 = D[0]-D[1], D[0]+D[1]; z7, z3 = E[0]-E[1], E[0]+E[1]
            sq = [z1**2, z2**2, z3**2, z4**2, 1, z6**2, z7**2, z8**2, z9**2]
            lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
            if all(close(sum(sq[i] for i in Ln) - 3, l) for Ln in lines):
                return ('circle chart', info[0], str(pari.truncate(info[1] + pari(f"O({l}^5)"))), str(pari.truncate(info[2] + pari(f"O({l}^5)"))))
    return None
places = sorted(set([l for l in range(3, B+1) if isprime(l)] + primesT))
nontriv = 0; missing = []
for l in places:
    tg = target(l)
    w = witness(l, tg)
    if tg != '1,1,1,1': nontriv += 1
    if w is None: missing.append((l, tg))
    if tg != '1,1,1,1' and (l in primesT or w is None or l < 60): print(' ', l, l % 8, 'target', tg, '->', w, flush=True)
print('places checked:', len(places), 'with nontrivial target:', nontriv, 'without witness:', missing)
