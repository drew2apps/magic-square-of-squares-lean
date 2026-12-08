# Written with Claude (an AI model). Tier D. "Augmented" joint test: a W-point (tau, sigma) also has the four norms
# N(Z1..Z4) squares in Q_p for every p, in particular at p = 2 and at the bad primes of BOTH fibres
# (primes of s1 s2 ab N W of tau and of sigma).  For joint-test survivors, check local squareness there.
import sys, json, random
sys.path.insert(0, '.')
from fibdata import fac, basic

def is_sq_p(n, p):
    if n == 0: return True
    v = 0
    while n % p == 0: n //= p; v += 1
    if v % 2: return False
    if p == 2: return n % 8 == 1
    return pow(n % p, (p - 1) // 2, p) == 1

def norms(r, s, p, q):
    s1, s2 = r * r - s * s, 2 * r * s; t1, t2 = p * p - q * q, 2 * p * q
    a, b = s1 + s2, s1 - s2
    return [a * a * t1 * t1 + b * b * t2 * t2, b * b * t1 * t1 + a * a * t2 * t2,
            s1 * s1 * (t1 + t2)**2 + s2 * s2 * (t1 - t2)**2, s1 * s1 * (t1 - t2)**2 + s2 * s2 * (t1 + t2)**2]

def badprimes(r, s):
    s1, s2, a, b, N, W = basic(r, s)
    P = set()
    for x in (s1, s2, a, b, N, W): P |= set(fac(x))
    return P | {2}

BP = {}
def first_fail(r, s, p, q):
    for k in ((r, s), (p, q)):
        if k not in BP: BP[k] = badprimes(*k)
    Ns = norms(r, s, p, q)
    for pr in sorted(BP[(r, s)] | BP[(p, q)]):
        for j, n in enumerate(Ns):
            if not is_sq_p(n, pr): return (pr, j + 1)
    return None

if __name__ == '__main__':
    E = json.load(open(sys.argv[1])); mode = sys.argv[2]
    if mode == 'viol': sel = [o for o in E if o['g'] != 1 and o['g2'] != 1]
    else: random.seed(3); sel = random.sample(E, int(mode))
    alive = []
    for o in sel:
        ff = first_fail(*o['tau'], *o['sigma'])
        if ff is None: alive.append(o)
        if mode == 'viol': print(tuple(o['tau']), tuple(o['sigma']), 'first failure (prime, j):', ff)
    print('checked', len(sel), 'joint-test survivors; locally on W at 2 and all bad primes of both fibres:', len(alive))
    for o in alive[:20]: print('  ', o)
