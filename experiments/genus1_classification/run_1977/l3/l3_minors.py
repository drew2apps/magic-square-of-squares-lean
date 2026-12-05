#!/usr/bin/env python3
"""L3 (round 23), part 1: the exact minors on a line of the pencil.  Written by an AI model, not read by a person.

Written from the prose of RUN_1977.md sec. 2 and CONTRACTED_LOCUS.md sec. 1-2 and the "note" field of new24_exact.json,
without reading line_cert.py or g1e_lib.py.
Tensor eta = sum_k W_k Q_k dx^k dy^(24-k) / Den, W_k = (x^3-x)^(12-floor(k/2)) (y^3-y)^(12-floor((24-k)/2)).
N(x,y,u) = sum_k A_k u^(24-k), A_k = W_k Q_k (u = dy/dx); rows N, a = N_x + u N_y, b = N_u (CONTRACTED_LOCUS G1Z-1).
Line L_c: y = c (x - 2) + 5.  M_j = det((N; a; b) . C_j), C_j integer 9x3 matrices from a fixed seed (my own choice).
"""
import json, random, sys
import flint

TENS = ['pp_%d' % i for i in range(1, 10)]
RXY = flint.fmpz_mpoly_ctx.get(('x', 'y'), 'lex')
RXU = flint.fmpz_mpoly_ctx.get(('x', 'u'), 'lex')

def load(path):
    txt = open(path).read()
    txt = txt[txt.index('{'):]                       # the file starts with a one-line provenance header
    d = json.loads(txt)['tensors']
    x, y = RXY.gens()
    out = []
    for name in TENS:
        A = []
        for k in range(25):
            q = RXY.from_dict({tuple(int(v) for v in key.split(',')): int(cf) for key, cf in d[name].get(str(k), {}).items()}) \
                if str(k) in d[name] else RXY.from_dict({})
            W = (x**3 - x)**(12 - k // 2) * (y**3 - y)**(12 - (24 - k) // 2)
            A.append(W * q)
        out.append(A)
    return out

def cmats(seed=2312031):
    r = random.Random(seed)
    return [[[r.randint(-9, 9) for _ in range(3)] for _ in range(9)] for _ in range(3)]

def rows_on_line(T, c):
    """the three rows (lists of 9 polynomials in (x,u)) on L_c"""
    x, u = RXU.gens()
    yL = c * (x - 2) + 5
    def onL(p):  # p in Z[x,y] -> Z[x,u] with y = c(x-2)+5
        return p.compose(x, yL, ctx=RXU)
    Nr, ar, br = [], [], []
    for A in T:
        N = a = b = RXU.from_dict({})
        for k in range(25):
            if A[k].is_zero(): continue
            Ak = onL(A[k]); Ax = onL(A[k].derivative('x')); Ay = onL(A[k].derivative('y'))
            N += Ak * u**(24 - k)
            a += Ax * u**(24 - k) + Ay * u**(25 - k)
            if k < 24: b += (24 - k) * Ak * u**(23 - k)
        Nr.append(N); ar.append(a); br.append(b)
    return Nr, ar, br

def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

def minors(T, c, C=None):
    C = C or cmats()
    R = rows_on_line(T, c)
    out = []
    for Cj in C:
        m = [[sum((R[r][i] * Cj[i][s] for i in range(9)), RXU.from_dict({})) for s in range(3)] for r in range(3)]
        out.append(det3(m))
    return out

if __name__ == '__main__':
    import time
    t0 = time.time(); T = load(sys.argv[1]); t1 = time.time()
    M = minors(T, int(sys.argv[2])); t2 = time.time()
    print('load %.1f s, minors %.1f s' % (t1 - t0, t2 - t1))
    for j, m in enumerate(M): print(j, m.degrees(), len(m))
