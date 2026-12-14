# Written with Claude (an AI model). Tier D. push3_cong step 3: Monsky's matrix (2-Selmer rank of E_n by Legendre
# symbols, Heath-Brown's appendix), as an independent cross-check of ellrank's Selmer data (R + s = dim Sel2 - 2).
import json, cypari2, numpy as np
pari = cypari2.Pari(); pari.allocatemem(10**9)
def L(a, p):  # additive Legendre symbol: 0 if (a/p) = 1, 1 if -1
    return 0 if pow(a % p, (p - 1)//2, p) == 1 else 1
def rank2(M):
    M = M.copy() % 2; r = 0; rows, cols = M.shape
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i, c]), None)
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        for i in range(rows):
            if i != r and M[i, c]: M[i] ^= M[r]
        r += 1
    return r
def monsky_s(n):
    ps = [int(p) for p in pari.factor(n)[0] if int(p) != 2]
    t = len(ps)
    A = np.zeros((t, t), dtype=np.int64)
    for i in range(t):
        for j in range(t):
            if i != j: A[i, j] = L(ps[j], ps[i])
        A[i, i] = A[i].sum() % 2
    D = lambda a: np.diag([L(a, p) for p in ps])
    if n % 2:
        M = np.block([[A + D(2), D(2)], [D(2), A + D(-2)]])
    else:
        M = np.block([[D(2), A + D(2)], [A.T + D(2), D(-1)]])
    return 2*t - rank2(M % 2)
if __name__ == '__main__':
    cache = [json.loads(l) for l in open('rank_cache.jsonl')]
    agree = dis = 0; bad = []
    for d in cache:
        s = monsky_s(d['n'])
        if s == d['hi'] + d['s']: agree += 1
        else: dis += 1; bad.append((d['n'], s, d['hi'], d['s']))
    print('Monsky s(n) = ellrank (R + s):', agree, 'agree,', dis, 'disagree', bad[:8])
