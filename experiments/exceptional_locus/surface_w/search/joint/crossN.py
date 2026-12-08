# Written with Claude (an AI model). Tier D. Cross conditions at the primes of N of the PARTNER (a necessary condition
# for a W-point, not a class condition): at p | N(tau), p good for nothing assumed, Prop. L's reduction mod p gives
# N(Z3) = t1 t2 tau''^4 and N(Z1) = 2 iota s1^2 (t1^2 - t2^2) (mod p), and (2 iota / p) = 1, so a W-point has
# (t1 t2 / p) != -1 and (t1^2 - t2^2 / p) != -1 for every p | N(tau); symmetrically (s1 s2 / p), (s1^2 - s2^2 / p)
# != -1 for p | N(sigma).  Applied to joint-test survivors.
import sys, json, random
sys.path.insert(0, '.')
from fibdata import fac
def L(x, p):
    x %= p
    return 0 if x == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)
FN = {}
def NP(r, s):
    if (r, s) not in FN: FN[(r, s)] = list(fac(r * r + s * s))
    return FN[(r, s)]
def ok(r, s, p, q):
    s1, s2 = r * r - s * s, 2 * r * s; t1, t2 = p * p - q * q, 2 * p * q
    for pr in NP(r, s):
        if L(t1 * t2, pr) == -1 or L(t1 * t1 - t2 * t2, pr) == -1: return False
    for pr in NP(p, q):
        if L(s1 * s2, pr) == -1 or L(s1 * s1 - s2 * s2, pr) == -1: return False
    return True
E = json.load(open(sys.argv[1]))
V = [o for o in E if o['g'] != 1 and o['g2'] != 1]
print('case (c) pairs passing the N-cross conditions:', sum(ok(*o['tau'], *o['sigma']) for o in V), 'of', len(V))
for cfgname, sel in (('g=g\'=1', [o for o in E if o['g'] == 1 and o['g2'] == 1]), ('one side', [o for o in E if (o['g'] == 1) != (o['g2'] == 1)])):
    random.seed(4); smp = random.sample(sel, min(20000, len(sel)))
    print(cfgname, ': sample', len(smp), 'pass N-cross', sum(ok(*o['tau'], *o['sigma']) for o in smp))
