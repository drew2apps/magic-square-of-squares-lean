# Written with Claude (an AI model). Tier D. Checks of the reciprocity facts used in the hand analysis:
#  (R1) for q | ab(tau): Jacobi (q/N) = 1 iff q = +-1 mod 16;  (R2) for q | s1 s2(tau), q = +-1 mod 8: (q/N) = 1
#  (for q | s1, (q/N) = (2/q), so R2 fails for q = 3, 5 mod 8 dividing s1, as expected);
#  (R3) for q | ab or q | s1 s2 (odd): (q/W) = 1;
#  (P)  hence for every survivor, the number of primes of h (resp. h') that are +-7 mod 16 is even.
import sys, json, random
sys.path.insert(0, '.')
from fibdata import load, fac
import cypari2; pari = cypari2.Pari()
D = load(1000)
random.seed(5); ks = random.sample(sorted(D), 4000)
bad = [0, 0, 0]; n = [0, 0, 0]
for k in ks:
    F = D[k]
    for q in F.abP:
        n[0] += 1; n[2] += 1
        if (int(pari.kronecker(q, F.N)) == 1) != (q % 16 in (1, 15)): bad[0] += 1
        if int(pari.kronecker(q, F.W)) != 1: bad[2] += 1
    for q in fac(F.s12):
        if q == 2: continue
        n[1] += 1; n[2] += 1
        if q % 8 in (1, 7) and int(pari.kronecker(q, F.N)) != 1: bad[1] += 1
        if int(pari.kronecker(q, F.W)) != 1: bad[2] += 1
print('R1 cases', n[0], 'fail', bad[0], '; R2 cases', n[1], 'fail', bad[1], '; R3 cases', n[2], 'fail', bad[2])
E = json.load(open('enum_1000.json'))
sel = [o for o in E if o['g'] != 1 and o['g2'] != 1] + random.sample(E, 20000)
pb = 0
for o in sel:
    T = D[tuple(o['tau'])]; S = D[tuple(o['sigma'])]
    for x, F in ((o['h'], T), (o['h2'], S)):
        c = sum(1 for q in F.abP if x % q == 0 and q % 16 in (7, 9))
        if c % 2: pb += 1
print('parity (P) checked on', len(sel), 'survivors (both sides): failures', pb)
