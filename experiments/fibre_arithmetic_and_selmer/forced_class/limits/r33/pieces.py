# Written with Claude (an AI model), 6 December 2026 (UTC), research round r33 (source `r33/pieces.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Every elliptic piece of the genus-49 curve of FullSquares m n t, per class (round 33; AI-written, unreviewed).
Usage: python3 -I pieces.py OUT.jsonl PMAX WORKERS [s_mod8 | all]
The curve C49: the five forms F0, F8, F4, L, U of t are all squares (a (Z/2)^5 cover of the t-line, genus 49).
Its Jacobian is isogenous to the product of the Jacobians of y^2 = prod_{i in S} F_i(t), S a subset of size >= 2.
Genus-1 pieces: the 10 pairs (over t), and, because F0, F8, F4 and Q = L*U are even in t, the curves over X = t^2
  y^2 = prod_{T} g(X),  T a subset of {X, F0, F8, F4, Q} of X-degree 3 or 4 (Q has degree 2).
For each piece: Jacobian by ellfromeqn, ellrank bounds; if the rank is proved 0, the rational points with
X (or t) = u/v, |u|,|v| <= H are listed and compared with |J(Q)|; the member is closed by that piece when the
list is complete and no listed point gives a solution of all five forms."""
import sys, json, math, time, itertools
from multiprocessing import Pool

H = 80

def issq(x):
    if x < 0: return False
    r = math.isqrt(x); return r*r == x

def tforms(m, n):
    b = m*m + n*n
    return {"F0": [n*n, 0, m*m], "F8": [m*m, 0, n*n], "F4": [2*b, 0, 2*b],
            "L": [2*b, -8*m*n, 2*b], "U": [2*b, 8*m*n, 2*b]}

def polmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r

def full_solution_t(F, u, v):
    return all(issq(q[0]*u*u + q[1]*u*v + q[2]*v*v) for q in F.values())

def pieces(m, n):
    """yield (name, coefficient list high->low in the variable, variable 't' or 'X')"""
    F = tforms(m, n)
    names = list(F)
    for i, j in itertools.combinations(range(5), 2):
        yield names[i] + "*" + names[j], polmul(F[names[i]], F[names[j]]), "t"
    b = m*m + n*n
    X = {"X": [1, 0], "F0": [n*n, m*m], "F8": [m*m, n*n], "F4": [2*b, 2*b],
         "Q": [4*b*b, 8*b*b - 64*m*m*n*n, 4*b*b]}   # Q(X) = L(t)U(t) with X = t^2
    deg = {"X": 1, "F0": 1, "F8": 1, "F4": 1, "Q": 2}
    keys = list(X)
    for k in range(2, 6):
        for T in itertools.combinations(keys, k):
            d = sum(deg[x] for x in T)
            if d in (3, 4):
                p = [1]
                for x in T: p = polmul(p, X[x])
                yield "X:" + "*".join(T), p, "X"

def points(pari, coeffs, var, F, m, n):
    """all rational points of naive height <= h (PARI hyperellratpoints) plus points at infinity"""
    from fractions import Fraction
    d = len(coeffs) - 1
    h = min(4 * max(m, n) ** 2 + 2000, 60000)
    pol = pari("Pol(" + str(coeffs) + ",x)")
    pts = pari.hyperellratpoints(pol, h)
    cnt = len(pts); solves = False; xs = []
    if d % 2 == 1: cnt += 1
    elif issq(coeffs[0]): cnt += 2
    for P in pts:
        x = Fraction(str(P[0])); xs.append(str(x))
        u, v = x.numerator, x.denominator
        if var == "t" and full_solution_t(F, u, v): solves = True
        if var == "X" and u >= 0 and issq(u) and issq(v):
            if full_solution_t(F, math.isqrt(u), math.isqrt(v)): solves = True
    return cnt, sorted(set(xs))[:10], solves

def member(pari, m, n):
    F = tforms(m, n)
    out = {}; closed_by = []
    for name, coeffs, var in pieces(m, n):
        pol = pari("Pol(" + str(coeffs) + ",x)")
        try:
            J = pari.ellinit(pari.ellfromeqn(pari("y^2") - pol))
            rk = pari.ellrank(J)
            lo, hi = int(rk[0]), int(rk[1])
            jinv = str(pari("e->e.j")(J))
            cond = int(pari.ellglobalred(pari.ellminimalmodel(J))[0])
        except Exception as ex:
            out[name] = {"err": str(ex)[:80]}; continue
        rec = {"lo": lo, "hi": hi, "N": cond, "j": jinv[:40]}
        if hi == 0:
            tors = int(pari.elltors(J)[0])
            cnt, found, solves = points(pari, coeffs, var, F, m, n)
            rec.update(tors=tors, found=cnt, pts=found[:10], complete=(cnt == tors and cnt > 0), solves=solves)
            if cnt == tors and cnt > 0 and not solves: closed_by.append(name)
        out[name] = rec
    return {"m": m, "n": n, "pieces": out, "closed_by": closed_by}

def job(args):
    p, r, s = args
    import cypari2
    pari = cypari2.Pari(); pari.allocatemem(3*10**8)
    t0 = time.time()
    rec = {"p": p, "r": r, "s": s, "s_mod8": s % 8,
           "odd": member(pari, r+s, abs(r-s)), "op": member(pari, max(r, s), min(r, s))}
    rec["closed"] = bool(rec["odd"]["closed_by"] or rec["op"]["closed_by"])
    rec["secs"] = round(time.time() - t0, 1)
    return rec

if __name__ == "__main__":
    out, pmax, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    want = sys.argv[4] if len(sys.argv) > 4 else "0"
    import cypari2; pari = cypari2.Pari()
    done = set()
    try:
        for line in open(out): done.add(json.loads(line)["p"])
    except FileNotFoundError: pass
    rows = []
    for s in range(4, math.isqrt(pmax)+1, 4):
        if want != "all" and s % 8 != int(want): continue
        for r in range(1, math.isqrt(max(pmax - s*s, 0))+1, 2):
            p = r*r + s*s
            if math.gcd(r, s) == 1 and pari.isprime(p) and p not in done: rows.append((p, r, s))
    rows.sort()
    print(len(rows), "classes", flush=True)
    with open(out, "a") as f, Pool(w) as pool:
        for rec in pool.imap_unordered(job, rows):
            f.write(json.dumps(rec) + "\n"); f.flush()
            print(rec["p"], rec["s_mod8"], "closed" if rec["closed"] else "open",
                  rec["odd"]["closed_by"], rec["op"]["closed_by"], rec["secs"], flush=True)
