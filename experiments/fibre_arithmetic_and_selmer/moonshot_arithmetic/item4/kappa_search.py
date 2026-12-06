# Written by an AI model (ms), not read by a person.
# Item 4: search on the rational leaves of the omega_4 web. For kappa = C = r/s (height <= HC) and rational points
# T = (p, u) on the dual cubic E_C : u^2 (p + C) = p^3 + C (model w'^2 = (s p^3 + r)(s p + r), w' = s u (p + C)),
# the leaf point x = (a, b) = (u'(p), u'(p) p - u) (chart E = 1) is the point of P^2 whose tangent line ... (M3 10.5).
# For each x: the nine cells 1 + i a + j b, scaled to integers; group them by square class (c_k c_l a square);
# record the largest class size k (k = 9 would be a magic square of squares; distinct, non-zero cells required).
# Controls: (1) the 9 dual base points lie on every E_C (must be found); (2) a planted point: x on V from a known
#   degenerate square gives k = 9 with repeated cells (rejected as non-distinct);
#   (3) a null distribution: random x of the same height (random_control.py).
import sys, json, time, math
from fractions import Fraction as F
import cypari2
pari = cypari2.Pari(); pari.allocatemem(512*10**6)
HC = int(sys.argv[1]); HP = int(sys.argv[2]); out = sys.argv[3]

def classes(vals):
    # vals: nonzero integers; return sizes of square classes
    n = len(vals); seen = [False]*n; sizes = []
    for i in range(n):
        if seen[i]: continue
        cl = [i]; seen[i] = True
        for j in range(i+1, n):
            if not seen[j] and (vals[i] > 0) == (vals[j] > 0) and pari.issquare(vals[i]*vals[j]):
                seen[j] = True; cl.append(j)
        sizes.append(len(cl))
    return sorted(sizes, reverse=True)

def leaf_point(p, u, C):
    if u == 0 or p + C == 0: return None
    up = (3*p*p - u*u) / (2*u*(p + C))
    return up, up*p - u

Cs = sorted({F(r, s) for s in range(1, HC+1) for r in range(-HC, HC+1) if math.gcd(r, s) == 1 and r != 0} - {F(1), F(-1)})
stats = {}; hits = []; npts = 0; t0 = time.time()
with open(out, "w") as fo:
    for C in Cs:
        r, s = C.numerator, C.denominator
        f = pari("(%d*x^3 + %d)*(%d*x + %d)" % (s, r, s, r))
        try:
            pts = pari.hyperellratpoints(f, HP)
        except Exception as e:
            print("C", C, "error", e, flush=True); continue
        for P in pts:
            if len(P) < 2: continue
            p = F(int(pari.numerator(P[0])), int(pari.denominator(P[0])))
            wq = F(int(pari.numerator(P[1])), int(pari.denominator(P[1])))
            if s*p + r == 0: continue
            u = wq / (s*p + r)
            assert u*u*(p + C) == p**3 + C
            lp = leaf_point(p, u, C)
            if lp is None: continue
            a, b = lp
            cells = [1 + i*a + j*b for i in (-1, 0, 1) for j in (-1, 0, 1)]
            if any(c == 0 for c in cells): stats['zero cell'] = stats.get('zero cell', 0) + 1; continue
            den = 1
            for c in cells: den = den * c.denominator // math.gcd(den, c.denominator)
            iv = [int(c*den) for c in cells]
            g = 0
            for v in iv: g = math.gcd(g, v)
            iv = [v // g for v in iv]
            k = classes(iv)[0]
            distinct = len(set(iv)) == 9
            npts += 1
            stats[(k, distinct)] = stats.get((k, distinct), 0) + 1
            if k >= 4:
                rec = {"C": str(C), "p": str(p), "u": str(u), "a": str(a), "b": str(b), "k": k, "distinct": distinct,
                       "classes": classes(iv), "height": max(abs(v) for v in iv)}
                fo.write(json.dumps(rec) + "\n"); fo.flush()
        if Cs.index(C) % 20 == 0:
            print("C", C, "points so far", npts, "time %.0f" % (time.time()-t0), {str(k): v for k, v in stats.items()}, flush=True)
print("DONE", "C values", len(Cs), "points", npts, "time %.0f" % (time.time()-t0))
print("STATS (max class size, distinct):", {str(k): v for k, v in sorted(stats.items(), key=str)})
