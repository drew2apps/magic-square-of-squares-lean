# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/forced.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Forced Kummer classes on the curves of FullSquares m n t, tested against rational points (round 33).
AI-written, unreviewed. Usage: python3 -I forced.py OUT.jsonl PMAX WORKERS [all]
A solution t (X = t^2) makes X, F0 = n^2X + m^2, F8 = m^2X + n^2, F4 = 2b(X+1) all squares. This forces:
  on E' : (x+2bm^2n^2)(x+2bm^4)(x+2bn^4), x = 2bm^2n^2 X: class (1, 2b, 2b)          [c, rounds 27-32]
  on J  : x(x+2bm^2)(x+2bn^2):  x = 2bn^2 X gives class (2b, 2b, 1)  (from X, F0, F4)
                                x = 2bm^2 X gives class (2b, 1, 2b)  (from X, F8, F4)
(components ordered by the roots 0, -2bm^2, -2bn^2 for J). A member is closed by a curve when its forced class is
not in delta(E(Q)): decided when the Kummer images of the torsion and of the points found by ellrank, after
2-saturation, span a space of dimension 2 + (proved rank)."""
import sys, json, math, time
from fractions import Fraction
from multiprocessing import Pool

def vec(x, primes):
    x = Fraction(x); v = [1 if x < 0 else 0]
    num, den = abs(x.numerator), x.denominator
    for q in primes:
        e = 0
        while num % q == 0: num //= q; e += 1
        while den % q == 0: den //= q; e += 1
        v.append(e & 1)
    rest = num*den; r = math.isqrt(rest)
    assert r*r == rest, "prime outside the list"
    return v

def span_dim(rows):
    basis = []
    for r in rows:
        x = int("".join(map(str, r)), 2)
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return len(basis)

def test_curve(pari, roots, classes, extra):
    e = roots
    a2 = -sum(e); a4 = e[0]*e[1]+e[0]*e[2]+e[1]*e[2]; a6 = -e[0]*e[1]*e[2]
    E = pari.ellinit([0, a2, 0, a4, a6])
    Dm = int(pari.ellglobalred(pari.ellminimalmodel(E))[0])
    primes = sorted(set(int(q) for q in pari.factor(abs(extra*Dm))[0]) | {2})
    rk = pari.ellrank(E)
    lo, hi = int(rk[0]), int(rk[1])
    pts = rk[3]
    if lo > 0:
        pts = pari.ellsaturation(E, pts, 2)
    rows = []
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        comp = [None]*3
        comp[j] = e[i]-e[j]; comp[k] = e[i]-e[k]; comp[i] = (e[i]-e[j])*(e[i]-e[k])
        rows.append(vec(comp[0], primes) + vec(comp[1], primes))
    for P in pts:
        x = Fraction(str(P[0]))
        if x in e: continue
        rows.append(vec(x-e[0], primes) + vec(x-e[1], primes))
    dim = span_dim(rows)
    out = {"lo": lo, "hi": hi, "img": dim}
    for name, cl in classes.items():
        cv = vec(cl[0], primes) + vec(cl[1], primes)
        inimg = span_dim(rows + [cv]) == dim
        if inimg:
            out[name] = "point"          # c is the class of a rational point (unconditional)
        elif lo == hi and dim == 2 + lo:
            out[name] = "not_point"      # closed (unconditional, given PARI's rank bounds)
        else:
            out[name] = "undecided"
    return out

def member(pari, m, n):
    b = m*m + n*n
    extra = 2*b*m*n*(m*m-n*n)
    res = {"m": m, "n": n}
    res["Eprime"] = test_curve(pari, [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4], {"c": (1, 2*b, 2*b)}, extra)
    res["J"] = test_curve(pari, [0, -2*b*m*m, -2*b*n*n], {"k04": (2*b, 2*b, 1), "k84": (2*b, 1, 2*b)}, extra)
    flags = [res["Eprime"]["c"], res["J"]["k04"], res["J"]["k84"]]
    res["closed"] = "not_point" in flags
    res["ceiling"] = all(f == "point" for f in flags)
    return res

def job(args):
    p, r, s = args
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(3*10**8)
    t0 = time.time()
    rec = {"p": p, "r": r, "s": s, "s_mod8": s % 8,
           "odd": member(pari, r+s, abs(r-s)), "op": member(pari, max(r, s), min(r, s))}
    rec["closed"] = rec["odd"]["closed"] or rec["op"]["closed"]
    rec["secs"] = round(time.time()-t0, 1)
    return rec

if __name__ == "__main__":
    out, pmax, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    allf = len(sys.argv) > 4 and sys.argv[4] == "all"
    import cypari2; pari = cypari2.Pari()
    done = set()
    try:
        for line in open(out): done.add(json.loads(line)["p"])
    except FileNotFoundError: pass
    rows = []
    for s in range(2 if allf else 4, math.isqrt(pmax)+1, 2 if allf else 4):
        for r in range(1, math.isqrt(max(pmax-s*s, 0))+1, 2):
            p = r*r + s*s
            if math.gcd(r, s) == 1 and pari.isprime(p) and p % 8 == 1 and p not in done: rows.append((p, r, s))
    rows.sort()
    print(len(rows), "classes", flush=True)
    with open(out, "a") as f, Pool(w) as pool:
        for rec in pool.imap_unordered(job, rows):
            f.write(json.dumps(rec) + "\n"); f.flush()
            o, q = rec["odd"], rec["op"]
            print(rec["p"], rec["s_mod8"], o["Eprime"]["c"], o["J"]["k04"], o["J"]["k84"], "|", q["Eprime"]["c"], q["J"]["k04"], q["J"]["k84"], rec["secs"], flush=True)
