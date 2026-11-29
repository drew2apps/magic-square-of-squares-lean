# Written by an AI model (z37), not read by a person.
"""(1) brute force over all centre roots e <= E from lines_E.txt (two-pointer walk, no Gaussian integers):
    weight-1 relations x1 + x2 = x3 among the deviations 2uv must be absent;
    lines checked against Euclid's parametrisation; reduction of section 1 (r = 2 or r = 3 mod 4) checked.
(2) planted weighted control: for weights c, every weighted relation found by the brute force at a centre root
    e = M q^L (all primes of e = 1 mod 4, q | e, q not | c) must be predicted by fc_mine.solve_weighted on M,
    and conversely.  Usage: python3 -I brute_and_control.py lines_30000.txt 30000 [weights ...]"""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_mine import solve_weighted, canon_rel
from sympy import factorint

fn = sys.argv[1]; E = int(sys.argv[2])
weights = [tuple(int(x) for x in w.split(',')) for w in sys.argv[3:]] or [(1, 1, 2)]
D = {}
for line in open(fn):
    e, u, v = map(int, line.split()); assert u > v > 0 and u*u + v*v == e*e
    D.setdefault(e, []).append(2*u*v)
# Euclid cross-check of the line list
eu = set()
for m in range(2, math.isqrt(E) + 2):
    for n in range(1, m):
        if (m - n) % 2 == 0 or math.gcd(m, n) != 1: continue
        hyp = m*m + n*n
        if hyp > E: break
        a, b = m*m - n*n, 2*m*n
        k = 1
        while k*hyp <= E:
            eu.add((k*hyp, k*max(a, b), k*min(a, b))); k += 1
bf = set()
for line in open(fn):
    e, u, v = map(int, line.split()); bf.add((e, u, v))
print("lines:", len(bf), "Euclid:", len(eu), "equal" if bf == eu else "DIFFER")
# distinct deviations per centre (x determines the line)
assert all(len(set(x)) == len(x) for x in D.values())
# reduction (section 1)
red = 0
for e in range(2, E + 1):
    for r in factorint(e):
        if r == 2 or r % 4 == 3:
            a = sorted(D.get(e, [])); b = sorted(r*r*x for x in D.get(e // r, []))
            assert a == b, (e, r); red += 1
print("reduction checked on", red, "pairs (e, r)")
# weight 1
pairs = 0; rel1 = 0
for e, xs in D.items():
    S = set(xs); xs = sorted(xs)
    for a in range(len(xs)):
        for b in range(a + 1, len(xs)):
            pairs += 1
            if xs[a] + xs[b] in S: rel1 += 1; print("RELATION", e, xs[a], xs[b])
print("weight 1: centres", len(D), "pairs", pairs, "relations", rel1)

def bf_rel(xs, c):
    S = set(xs); out = set()
    for X1 in xs:
        for X2 in xs:
            if X1 == X2: continue
            for s2 in (1, -1):
                t = c[0]*X1 + s2*c[1]*X2
                if t == 0 or abs(t) % c[2]: continue
                X3 = abs(t)//c[2]
                if X3 in S and X3 != X1 and X3 != X2:
                    out.add(canon_rel([(c[0], X1), (c[1], s2*X2), (c[2], -(1 if t > 0 else -1)*X3)]))
    return out

def scale(rel, f): return canon_rel([(c, f*x) for c, x in rel])

ok_all = True
for c in weights:
    t0 = time.time()
    cprod = c[0]*c[1]*c[2]
    # FC side for every M needed
    fc = {}
    def get(M):
        if M not in fc: fc[M] = solve_weighted(M, c, E)
        return fc[M]
    nbf = 0; npred = 0; miss = 0; extra = 0; ncases = 0; shapes = {}
    for e in range(5, E + 1):
        f = factorint(e)
        if any(p % 4 != 1 for p in f): continue
        R = bf_rel(D.get(e, []), c)
        for q, L in f.items():
            if cprod % q == 0: continue
            M = e // q**L
            out, C0, zA, zB = get(M)
            pred = {}
            for l in range(1, L + 1):
                for rel, tag in out.get((q, l), {}).items(): pred[scale(rel, q**(2*(L - l)))] = tag + ('' if l == L else '*')
            for rel in C0: pred[scale(rel, q**(2*L))] = 'C0'
            for tag in pred.values(): shapes[tag] = shapes.get(tag, 0) + 1
            pred_s = set(pred)
            ncases += 1; nbf += len(R); npred += len(pred)
            miss += len(R - pred_s); extra += len(pred_s - R)
            if R != pred_s:
                print("MISMATCH", c, e, q, "bf-only", sorted(R - pred_s)[:3], "pred-only", sorted(pred_s - R)[:3])
    zA = sum(v[2] for v in fc.values()); zB = sum(v[3] for v in fc.values())
    print(f"weights {c}: cases (e, q) {ncases}, brute-force relations {nbf}, predicted {npred}, missing {miss}, "
          f"extra {extra}; identities A {zA}, B {zB}; cofactors solved {len(fc)}; shapes {dict(sorted(shapes.items()))}; {time.time() - t0:.1f}s")
    ok_all &= (miss == 0 and extra == 0)
print("# matches" if ok_all and rel1 == 0 and bf == eu else "# DIFFERS")
