# Written by an AI model (k12), not read by a person.  Exact lower bound on dim Sel^2 without PARI's units:
# global generators = -1, the primes of S, and small elements x + y sqrt(D0) with S-smooth norm, kept only when
# their quadratic characters at auxiliary degree-1 primes are independent of the previous ones (so the kept
# generators are independent modulo squares, exactly).  Used for the curves whose fundamental unit is too large.
import sys, math
import os  # i21
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # i21
from fractions import Fraction as Fr
import sel2, selpari

def smooth(n, S):
    n = abs(n)
    if n == 0: return False
    for p in S:
        while n % p == 0: n //= p
    return n == 1

def gens_small(a, b, X=400, Y=60, naux=120):
    D = a * a - 4 * b
    D0, f = selpari.sqfree(D)
    S = sel2.primes_of(2 * b * D)
    # auxiliary primes
    aux = []
    q = 3
    while len(aux) < naux:
        q += 2
        if any(q % p == 0 for p in range(3, int(q ** 0.5) + 1, 2)): continue
        if q in S or D0 % q == 0: continue
        if pow(D0 % q, (q - 1) // 2, q) != 1: continue
        s = sel2.sqrt_unit(q, D0 % q, 1) % q
        aux.append((q, s))
    def fp(x, y):  # x + y sqrt(D0) as character vector (bits); None if not a unit at some aux prime
        v = 0
        for i, (q, s) in enumerate(aux):
            t = (x + y * s) % q
            if t == 0: return None
            if pow(t, (q - 1) // 2, q) != 1: v |= 1 << i
        return v
    basis = []  # (vector, pivot)
    gens = []
    def add(x, y):
        v = fp(x, y)
        if v is None: return
        for bv, pv in basis:
            if v >> pv & 1: v ^= bv
        if v == 0: return
        basis.append((v, v.bit_length() - 1))
        gens.append((Fr(x), Fr(y, f)))  # in the basis 1, w = sqrt(D) = f sqrt(D0)
    add(-1, 0)
    for p in S: add(p, 0)
    for y in range(1, Y + 1):
        for x in range(-X, X + 1):
            if math.gcd(x, y) != 1: continue
            if smooth(x * x - D0 * y * y, S): add(x, y)
    return gens

if __name__ == '__main__':
    import json, time
    for a, b in [(-282541978463, 33208999153026396327936), (-412850482927, 46611844458747325321216),
                 (1138789560572, 878943153267362859319296)]:
        t = time.time()
        G = gens_small(a, b)
        d, ker, places = sel2.selmer(a, b, G)
        D = a * a - 4 * b
        t2 = 2 if sel2.is_square_int(D) else 1
        print(json.dumps(dict(ab=[a, b], sel_lower=d, t2=t2, ngens=len(G), places=places, t=round(time.time() - t, 1))), flush=True)
