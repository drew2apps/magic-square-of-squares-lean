# Written with Claude (an AI model). The bad-prime criterion for laws A and B, from the table of pair images
# (conjectured from the disc computations, see report): unknowns g_A = e/e0 (squarefree, primes of ab) and
# g_B = f (squarefree, primes q | s1 s2 with q = +-1 mod 8); conditions (g/p) = 1 at the listed primes p.
# Prints the kernel dimension of each F2 system. Usage: lawcrit.py R0 R1 [out.json]
import sys, json
from math import gcd
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def primes_of(n):
    n = abs(int(n))
    if n <= 1: return []
    return [int(q) for q in pari.factor(n)[0]]

def leg(a, p): return 0 if pow(a % p, (p - 1) // 2, p) == 1 else 1

def octic(s1, s2): return s1**8 + 14 * s1**4 * s2**4 + s2**8

def kernel_dim(unk, conds):
    """unk: list of primes q (generators of g); conds: list of primes p; row p has bits leg(q, p).
    returns (dim of {g : (g/p) = 1 for all p}, basis of solutions as lists of primes)"""
    n = len(unk)
    rows = []
    for p in conds:
        row = 0
        for j, q in enumerate(unk):
            if leg(q, p): row |= 1 << j
        if row: rows.append(row)
    # gaussian elimination over F2; find kernel
    piv = {}
    for row in rows:
        for c in range(n):
            if not (row >> c) & 1: continue
            if c in piv: row ^= piv[c]
            else: piv[c] = row; break
    # reduce to RREF
    cols = sorted(piv)
    for c in cols:
        for c2 in cols:
            if c2 != c and (piv[c2] >> c) & 1: piv[c2] ^= piv[c]
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fcol in free:
        v = 1 << fcol
        for c in cols:
            if (piv[c] >> fcol) & 1: v |= 1 << c
        basis.append([unk[j] for j in range(n) if (v >> j) & 1])
    return len(free), basis

def crit(r, s, law5=True, pmax=None, drop=(), prove=False):
    s1, s2 = r * r - s * s, 2 * r * s; a, b = s1 + s2, s1 - s2; N = r * r + s * s
    Ps1, Ps2, Pab, PN, PW = primes_of(s1), [q for q in primes_of(s2) if q > 2], primes_of(a * b), primes_of(N), primes_of(octic(s1, s2))
    # A: unknowns = primes of ab; conditions at primes = 1 mod 4 of s1 s2 N W
    if prove:
        for q in set(Ps1 + Ps2 + Pab + PN + PW): assert pari.isprime(q), q
    keep = lambda p: (pmax is None or p <= pmax) and p not in drop
    uA = Pab
    cA = sorted({p for p in Ps1 + Ps2 + PN + PW if p % 4 == 1 and keep(p)})
    # B: unknowns = primes q of s1 s2 with q = +-1 mod 8; conditions at primes = 1 mod 4 of N W ab, and at 5 if 5 | s1 s2
    uB = sorted({q for q in Ps1 + Ps2 if q % 8 in (1, 7)})
    cB = sorted({p for p in PN + PW + Pab if p % 4 == 1 and keep(p)} | ({5} if (law5 and (s1 * s2) % 5 == 0 and (s1 * s2) % 25) else set()))
    kA, bA = kernel_dim(uA, cA); kB, bB = kernel_dim(uB, cB)
    return dict(s1=s1, s2=s2, uA=uA, cA=cA, uB=uB, cB=cB, kA=kA, bA=bA, kB=kB, bB=bB)

if __name__ == '__main__':
    R0, R1 = int(sys.argv[1]), int(sys.argv[2])
    out = {}; n = nA = nB = 0
    for r in range(R0, R1 + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
            C = crit(r, s, law5=('nolaw5' not in sys.argv), prove=('prove' in sys.argv)); n += 1
            out[f'{r},{s}'] = C
            if C['kA']: nA += 1
            if C['kB']: nB += 1
            if C['kA'] or C['kB']:
                print((r, s), 'kerA', C['kA'], C['bA'], 'kerB', C['kB'], C['bB'], flush=True)
    print(f'r in [{R0},{R1}]: {n} fibres; A not forced by bad primes: {nA}; B not forced by bad primes: {nB}')
    if len(sys.argv) > 3 and sys.argv[3].endswith('.json'): json.dump(out, open(sys.argv[3], 'w'))
