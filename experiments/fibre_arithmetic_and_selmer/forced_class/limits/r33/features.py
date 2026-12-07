# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/features.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Candidate symbols for a sign law (round 33; AI-written, unreviewed). Usage: python3 -I features.py DATA.jsonl MEMBER CURVE CLASS"""
import sys, json, itertools, math

def leg(a, p): 
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)

def quart(a, p):
    """(a/p)_4 in {1,-1} when a is a QR mod p (p = 1 mod 4); None otherwise"""
    a %= p
    if a == 0 or leg(a, p) != 1: return None
    x = pow(a, (p-1)//4, p)
    return 1 if x == 1 else (-1 if x == p-1 else None)

def octic(a, p):
    a %= p
    if p % 8 != 1 or quart(a, p) != 1: return None
    x = pow(a, (p-1)//8, p)
    return 1 if x == 1 else (-1 if x == p-1 else None)

def feats(p, r, s):
    m, n = r+s, abs(r-s)
    f = {}
    f["(-1)^(s/4)"] = (-1)**((s//4) % 2) if s % 4 == 0 else None
    f["(-1)^(s/8)"] = (-1)**((s//8) % 2) if s % 8 == 0 else None
    f["(2/p)4"] = quart(2, p); f["(2/p)8"] = octic(2, p)
    f["(-1)^((r^2-1)/8)"] = (-1)**(((r*r-1)//8) % 2)
    f["(-1)^((r-1)/2)"] = (-1)**(((r-1)//2) % 2)
    for name, a in [("r", r), ("s", s), ("m", m), ("n", n), ("rs", r*s), ("m*n", m*n), ("r+s", r+s), ("1+i", None)]:
        if a is None: continue
        f[f"({name}/p)"] = leg(a, p)
        f[f"({name}/p)4"] = quart(a, p)
    # Legendre of p modulo the odd parts of r, s, m, n (Jacobi)
    def jac(a, n):
        if n == 1: return 1
        res = 1; a %= n
        while a:
            while a % 2 == 0:
                a //= 2
                if n % 8 in (3, 5): res = -res
            a, n = n, a
            if a % 4 == 3 and n % 4 == 3: res = -res
            a %= n
        return res if n == 1 else 0
    def oddpart(x):
        while x % 2 == 0: x //= 2
        return x
    for name, a in [("r", r), ("s", s), ("m", m), ("n", n)]:
        f[f"(2/{name}odd)"] = jac(2, oddpart(a)); f[f"(-1/{name}odd)"] = jac(-1 % oddpart(a) if oddpart(a) > 1 else 1, oddpart(a))
    f["s mod 16 = 0"] = 1 if s % 16 == 0 else -1
    f["r mod 8 in {1,7}"] = 1 if r % 8 in (1, 7) else -1
    return f

if __name__ == "__main__":
    data, mem, curve, cl = sys.argv[1:5]
    pts = []
    for l in open(data):
        d = json.loads(l)
        if d["p"] % 8 != 1: continue
        st = d[mem][curve][cl]
        if st == "undecided": continue
        pts.append((d["p"], d["r"], d["s"], 1 if st == "point" else -1))
    print(len(pts), "decided classes;", sum(1 for x in pts if x[3] == -1), "closed")
    F = [(x, feats(x[0], x[1], x[2])) for x in pts]
    names = sorted(F[0][1])
    best = []
    for k in (1, 2, 3):
        for combo in itertools.combinations(names, k):
            agree = tot = 0
            for (x, f) in F:
                vals = [f[c] for c in combo]
                if any(v is None or v == 0 for v in vals): continue
                prod = 1
                for v in vals: prod *= v
                tot += 1; agree += (prod == x[3])
            if tot >= 15:
                best.append((max(agree, tot-agree)/tot, tot, agree, combo))
    best.sort(reverse=True)
    for b in best[:15]: print(b)
