#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.

Theorem B check: for random square-type (r, s) (r > s > 0 coprime, opposite parity), a = r^2 + 2rs - s^2,
b = |r^2 - 2rs - s^2|, k = r^2 + s^2, compare
   dim Sel_2 of E(a, b): y^2 = x (x + a^2)(x - b^2)   (own descent, descent.py)
with 2 + dim ker M(a, b, k), M as stated in X8 R1 (own implementation from the statement), and the same for the
twist E(b, a).  Also checks the 2-adic image W_2 = <(-1,1),(1,2),(1,5)> and, on a subset, PARI ellrank.
Usage: test_B.py N RMAX seed [pari_every]
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[1]
import sys, random, json, time
from math import gcd
sys.path.insert(0, str(_I16A_HERE))
import descent as D

def primes_of(n):
    return D.factor_primes(n)

def legbit(q, p):
    return D.leg(q, p)

def redei_kernel_dim(a, b, k):
    Pa = [p for p in primes_of(a) if p % 8 == 1]
    Pb = primes_of(b)
    Pk = primes_of(k)
    blocks = [("a", p) for p in Pa] + [("b", p) for p in Pb] + [("k", p) for p in Pk]
    n = len(blocks)
    rows = []
    for i, (bi, p) in enumerate(blocks):
        row = 0
        for j, (bj, q) in enumerate(blocks):
            if bi != bj and legbit(q, p):
                row |= 1 << j
        rows.append(row)
    # symmetric check
    for i in range(n):
        for j in range(n):
            assert ((rows[i] >> j) & 1) == ((rows[j] >> i) & 1), "M not symmetric"
        assert not (rows[i] >> i) & 1
    basis = {}
    for r in rows:
        D.span_add(basis, r)
    return n - len(basis), n

def W2_expected():
    # classes (d1, d2) at 2 as 6 bits: d1 = (v, minus, five), d2 = (v, minus, five)
    gens = [(0, 1, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0), (0, 0, 0, 0, 0, 1)]  # (-1,1), (1,2), (1,5)
    basis = {}
    for g in gens:
        D.span_add(basis, D.bits_to_int(g))
    return basis

def same_span(vecs, basis):
    b2 = dict(basis)
    for v in vecs:
        if D.span_add(b2, v):
            return False
    return len(vecs) == len(basis)

REQSQ = False
def main():
    N = int(sys.argv[1]); RMAX = int(sys.argv[2]); seed = int(sys.argv[3])
    pari_every = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    global REQSQ
    REQSQ = len(sys.argv) > 5 and sys.argv[5] == 'sq'
    rng = random.Random(seed)
    W2 = W2_expected()
    stats = dict(curves=0, mismatch=0, w2_bad=0, composite_abk=0, pari=0, pari_mis=0, maxM=0,
                 multsq=0)
    t0 = time.time()
    seen = set()
    out = open("test_B_%d_%d_%d%s.jsonl" % (N, RMAX, seed, "_sq" if REQSQ else ""), "w")
    while len(seen) < N:
        r = rng.randint(2, RMAX); s = rng.randint(1, r - 1)
        if gcd(r, s) != 1 or (r - s) % 2 == 0 or (r, s) in seen:
            continue
        seen.add((r, s))
        a = r * r + 2 * r * s - s * s
        b0 = r * r - 2 * r * s - s * s
        b = abs(b0); k = r * r + s * s
        if b == 1:
            continue
        if REQSQ and all(all(int(e) == 1 for e in D.pari.factor(x)[1]) for x in (a, b, k)):
            continue
        comp = not all(len(D.pari.factor(x)[0]) == 1 and int(D.pari.factor(x)[1][0]) == 1 for x in (a, b, k))
        stats["composite_abk"] += comp
        # square factors present?
        for x in (a, b, k):
            F = D.pari.factor(x)
            if any(int(e) >= 2 for e in F[1]):
                stats["multsq"] += 1; break
        for side, (A, B) in (("E", (a, b)), ("T", (b, a))):
            es = (0, -A * A, B * B)
            sel = D.selmer_dim(es, random.Random(rng.random()))
            kd, nM = redei_kernel_dim(A, B, k)
            stats["maxM"] = max(stats["maxM"], nM)
            W, _ = D.local_image(es, 2, random.Random(rng.random()))
            w2ok = same_span(W, W2)
            stats["curves"] += 1
            if sel != 2 + kd:
                stats["mismatch"] += 1
                print("MISMATCH", r, s, side, sel, kd, flush=True)
            if not w2ok:
                stats["w2_bad"] += 1
                print("W2 differs", r, s, side, flush=True)
            rec = dict(r=r, s=s, side=side, a=A, b=B, k=k, sel=sel, redei=2 + kd, nM=nM, w2=w2ok)
            if pari_every and stats["curves"] % pari_every == 0:
                Ep = D.pari.ellinit([0, A * A - B * B, 0, -A * A * B * B, 0])
                rk = D.pari.ellrank(Ep)
                lo, hi, sh = int(rk[0]), int(rk[1]), int(rk[2])
                rec["pari"] = [lo, hi, sh]
                stats["pari"] += 1
                if hi + sh + 2 != sel:
                    stats["pari_mis"] += 1
                    print("PARI differs", r, s, side, sel, lo, hi, sh, flush=True)
            out.write(json.dumps(rec) + "\n")
    out.close()
    print("N", N, "RMAX", RMAX, "seed", seed, stats, "time %.1fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
