# Written with Claude (an AI model). Pair classes (e, f) = (d1 d2, d3 d4) of the fibre descent on F_tau:
# local images at each prime (projection of the 5-form local image), prime types, pair-only Selmer set,
# minimal prime sets forcing laws A (e = sqf|ab|) and B (f = 1).
import sys, itertools, json
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import fibre_selmer as F

def norm1(c, p):
    par, u = c
    if p == 2: return (par, u if u in (1, 3) else (-u) % 8)
    if p % 4 == 3: return (par, 0)
    return (par, u)

def mul(c1, c2, p):
    if p == 2: return norm1(((c1[0] + c2[0]) % 2, (c1[1] * c2[1]) % 8), p)
    return norm1(((c1[0] + c2[0]) % 2, c1[1] ^ c2[1]), p)

def pair_image(img, p):
    return {(mul(t[0], t[1], p), mul(t[2], t[3], p)) for t in img}

def gc(d, p): return norm1(F.cls_of(d, p), p)

def octic(s1, s2): return s1**8 + 14 * s1**4 * s2**4 + s2**8

def ptype(p, r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    if p == 2: return '2'
    t = []
    for name, v in (('s1', s1), ('s2', s2), ('a', a), ('b', b), ('N', N), ('W', octic(s1, s2))):
        if v % p == 0: t.append(name + ('^2' if v % (p*p) == 0 else ''))
    return '+'.join(t) if t else 'good'

def subsets(ps):
    out = []
    for k in range(len(ps) + 1):
        for c in itertools.combinations(ps, k):
            m = 1
            for q in c: m *= q
            out.append(m)
    return out

def analyse(r, s, pmax=5000, goodbound=200, maxdiscs=1500000):
    s1, s2, fs = F.forms(r, s); a, b = s1 + s2, s1 - s2
    bad = F.bad_primes(fs)
    primes = [q for q in bad if q <= pmax] + [q for q in range(3, goodbound, 2) if all(q % k for k in range(2, int(q**.5) + 1)) and q not in bad]
    E = subsets(F.primes_of(2 * a * b)); Fc = subsets(F.primes_of(2 * s1 * s2))
    cands = [(e, f) for e in E for f in Fc]
    tA = F.sqfree(a * b)
    imgs, und, kills = {}, {}, {}
    for p in primes:
        img, u, nd = F.local_image(fs, p, maxdiscs=maxdiscs)
        if u: und[p] = u; continue
        P = pair_image(img, p); imgs[p] = P
        kills[p] = frozenset(c for c in cands if (gc(c[0], p), gc(c[1], p)) not in P)
    alive = [c for c in cands if all(c not in kills[p] for p in kills)]
    return dict(s1=s1, s2=s2, tA=tA, cands=cands, alive=alive, imgs=imgs, kills=kills, und=und,
                skipped=[q for q in bad if q > pmax])

def min_sets(kills, targets, maxk=4):
    """all minimum-size sets of primes whose kills cover targets"""
    ps = [p for p in kills if kills[p] & targets]
    for k in range(0, maxk + 1):
        sols = [c for c in itertools.combinations(sorted(ps), k) if targets <= frozenset().union(*[kills[p] for p in c])]
        if sols: return k, sols
    return None, []

if __name__ == '__main__':
    R0, R1 = int(sys.argv[1]), int(sys.argv[2])
    for r in range(R0, R1 + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
            A = analyse(r, s)
            okA = {c[0] for c in A['alive']} == {A['tA']}; okB = {c[1] for c in A['alive']} == {1}
            bad = set(c for c in A['cands'] if c != (A['tA'], 1))
            k, sols = min_sets(A['kills'], frozenset(bad))
            # A alone and B alone
            badA = frozenset(c for c in A['cands'] if c[0] != A['tA']); badB = frozenset(c for c in A['cands'] if c[1] != 1)
            print((r, s), 'pair-Sel', A['alive'], 'A', okA, 'B', okB, 'minset', k,
                  [[(p, ptype(p, r, s)) for p in c] for c in sols[:3]], 'und', A['und'], flush=True)
