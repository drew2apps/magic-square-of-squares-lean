# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/lawhunt.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person. INT31b (release 0.9.1, REF091 item 18): the sys.path entry "." is now
# this file's own folder, so that the sibling import works from any working folder; nothing else changed.
"""Data for a sign law on the second curve J (round 33; AI-written, unreviewed).
Usage: python3 -I lawhunt.py OUT.jsonl PMAX WORKERS
Classes: N = p prime = r^2 + s^2, r odd, s even (both s mod 8 = 0 and 4; s mod 4 = 2 too).
Per member (odd: m = r+s, n = |r-s|; op: m = max(r,s), n = min(r,s)):
  J: y^2 = x(x + 2bm^2)(x + 2bn^2), forced classes k04 = (2b, 2b, 1), k84 = (2b, 1, 2b) (roots 0, -2bm^2, -2bn^2);
  local solubility of D_k04 = {z^2 = F0(w), z'^2 = F4(w)} and D_k84 = {F8, F4} at the bad primes (p-adic search);
  dim Sel^2(J) (ell2cover), ellrank bounds, and whether each class is a point class (forced.py's test).
Also E' with c, as in forced.py."""
import sys, json, math, time
from multiprocessing import Pool
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from forced import test_curve

def is_sq_Qp(x, p):
    """x a nonzero integer: square in Q_p?"""
    if x == 0: return True
    v = 0
    while x % p == 0: x //= p; v += 1
    if v % 2: return False
    if p == 2: return x % 8 == 1
    return pow(x % p, (p-1)//2, p) == 1

def locally_soluble(q1, q2, primes, k=6):
    """exists (u:v) over Q_p with q1(u,v), q2(u,v) both squares (nonzero), for every p in primes; search mod p^k"""
    bad = []
    for p in primes:
        mod = p**min(k, 3 if p > 50 else k)
        lim = min(mod, 4000)
        ok = False
        for v in [1] + [p**j for j in range(1, 4)]:
            for u in range(0, lim):
                if v != 1 and u % p == 0: continue
                a = q1[0]*u*u + q1[1]*u*v + q1[2]*v*v
                b = q2[0]*u*u + q2[1]*u*v + q2[2]*v*v
                if a == 0 or b == 0: continue
                # require valuations well below the precision so the square test is stable
                if is_sq_Qp(a, p) and is_sq_Qp(b, p):
                    va = 0; x = a
                    while x % p == 0: x //= p; va += 1
                    vb = 0; x = b
                    while x % p == 0: x //= p; vb += 1
                    if va <= 2*k//3 and vb <= 2*k//3: ok = True; break
            if ok: break
        if not ok: bad.append(p)
    return bad

def member(pari, m, n):
    b = m*m + n*n
    F0 = [n*n, 0, m*m]; F8 = [m*m, 0, n*n]; F4 = [2*b, 0, 2*b]
    primes = sorted(set(int(q) for q in pari.factor(2*b*m*n*(m*m-n*n))[0]))
    extra = 2*b*m*n*(m*m-n*n)
    J = test_curve(pari, [0, -2*b*m*m, -2*b*n*n], {"k04": (2*b, 2*b, 1), "k84": (2*b, 1, 2*b)}, extra)
    Ep = test_curve(pari, [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4], {"c": (1, 2*b, 2*b)}, extra)
    EJ = pari.ellinit([0, 2*b*(m*m+n*n), 0, 4*b*b*m*m*n*n, 0])
    J["sel2"] = int(len(pari.ell2cover(EJ)))
    e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    EE = pari.ellinit([0, -sum(e), 0, e[0]*e[1]+e[0]*e[2]+e[1]*e[2], -e[0]*e[1]*e[2]])
    Ep["sel2"] = int(len(pari.ell2cover(EE)))
    J["loc04"] = locally_soluble(F0, F4, primes)
    J["loc84"] = locally_soluble(F8, F4, primes)
    return {"m": m, "n": n, "J": J, "Eprime": Ep}

def job(args):
    p, r, s = args
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(3*10**8)
    t0 = time.time()
    rec = {"p": p, "r": r, "s": s, "odd": member(pari, r+s, abs(r-s)), "op": member(pari, max(r, s), min(r, s))}
    rec["secs"] = round(time.time()-t0, 1)
    return rec

if __name__ == "__main__":
    out, pmax, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    import cypari2; pari = cypari2.Pari()
    done = set()
    try:
        for line in open(out): done.add(json.loads(line)["p"])
    except FileNotFoundError: pass
    rows = []
    for s in range(2, math.isqrt(pmax)+1, 2):
        for r in range(1, math.isqrt(max(pmax-s*s, 0))+1, 2):
            p = r*r + s*s
            if math.gcd(r, s) == 1 and pari.isprime(p) and p not in done: rows.append((p, r, s))
    rows.sort()
    print(len(rows), "classes", flush=True)
    with open(out, "a") as f, Pool(w) as pool:
        for rec in pool.imap_unordered(job, rows):
            f.write(json.dumps(rec) + "\n"); f.flush()
