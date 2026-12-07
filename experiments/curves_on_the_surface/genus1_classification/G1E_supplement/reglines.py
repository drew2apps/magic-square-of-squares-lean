"""Regularity of the nine tensors along the 13 divisors of Proposition 3.1 other than the five E_p over the affine
triple points (those are in regtriple.py), by the explicit criteria of Appendix A of the paper. Written
independently of the programs cited for Computation 3.2; plain Python integers.

  x = c, y = c  (c in {0, 1, -1}):  ord_{x=c} A_K >= 12 - floor(K/2)  (A_{24-K} for y = c)       [e = 2]
  x + y = c     (c in {0, 2, -2}):  ord_{x+y=c} B_K >= 12 - floor(K/2), N = sum_K B_K (u+1)^K     [e = 2]
  beta = 0 (line at infinity):      ord_t S'_K >= K - 6, S'_K = sum_{k<=K} binom(24-k, K-k) s^(K-k) A_k^h(1, s, t)
                                    with A_k^h the homogenisation of A_k to degree 78                [e = 1]
  E at infinity of x = c:           deg_y A_k <= 36 + 3k/2, that is 2(72 - 2K - deg_y A_{24-K}) + K >= 0
  E at infinity of y = c:           the same with deg_x A_K
  E at infinity of x + y = c:       2(72 - 2K - deg_x At_K) + K >= 0, At_K the coefficient of dx^K dv^(24-K)
                                    in coordinates (x, v = x + y)                                    [e = 2]

    python3 -I reglines.py TENSORS
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import comb
import minors as MN
from regtriple import pmul, WK


def deg_x(P):
    return max((a for (a, b) in P), default=-1)


def deg_y(P):
    return max((b for (a, b) in P), default=-1)


def subs_line(P, c, top):
    """P(x, c - x + t) truncated to t-degree < top; returns {(a, j): coeff} for x^a t^j."""
    r = {}
    for (a, b), co in P.items():
        # (c - x + t)^b = sum_j binom(b, j) t^j (c - x)^(b - j)
        for j in range(min(b, top - 1) + 1):
            bj = comb(b, j)
            m = b - j
            for i in range(m + 1):          # (c - x)^m = sum_i binom(m, i) c^(m-i) (-x)^i
                ci = comb(m, i) * c ** (m - i) * (-1) ** i
                if ci:
                    key = (a + i, j)
                    r[key] = r.get(key, 0) + co * bj * ci
    return {k: v for k, v in r.items() if v}


def ord_line_x(P, c):
    """order of P along x = c."""
    j = 0
    Q = dict(P)
    while True:
        # P(c, y) as polynomial in y
        v = {}
        for (a, b), co in Q.items():
            v[b] = v.get(b, 0) + co * c ** a
        if any(v.values()):
            return j
        # divide by (x - c): synthetic division in x for each y-power
        byy = {}
        for (a, b), co in Q.items():
            byy.setdefault(b, {})[a] = co
        Q = {}
        for b, col in byy.items():
            n = max(col)
            coeffs = [col.get(a, 0) for a in range(n + 1)]
            q = [0] * n
            acc = 0
            for a in range(n, 0, -1):
                acc = acc * c + coeffs[a] if a == n else acc * c + coeffs[a]
                q[a - 1] = acc
            # recompute properly: q_{a-1} = sum_{i>=a} coeffs[i] c^(i-a)
            q = [sum(coeffs[i] * c ** (i - a) for i in range(a, n + 1)) for a in range(1, n + 1)]
            for a, co in enumerate(q):
                if co:
                    Q[(a, b)] = co
        j += 1


def main():
    names, T = MN.load_tensors(sys.argv[1])
    allok = True
    for n, qk in zip(names, T):
        A = [pmul(WK[k], qk[k]) for k in range(25)]
        res = {}
        # x = c and y = c
        for c in (0, 1, -1):
            res[f'x={c}'] = all(ord_line_x(A[K], c) >= 12 - K // 2 for K in range(25))
            Asw = [{(b, a): v for (a, b), v in A[24 - K].items()} for K in range(25)]
            res[f'y={c}'] = all(ord_line_x(Asw[K], c) >= 12 - K // 2 for K in range(25))
        # x + y = c: B_K = sum_k A_k binom(24-k, K) (-1)^(24-k-K)
        B = []
        for K in range(25):
            BK = {}
            for k in range(25 - K):
                f = comb(24 - k, K) * (-1) ** (24 - k - K)
                for key, v in A[k].items():
                    BK[key] = BK.get(key, 0) + f * v
            B.append({k: v for k, v in BK.items() if v})
        for c in (0, 2, -2):
            ok = True
            for K in range(25):
                need = 12 - K // 2
                low = subs_line(B[K], c, need)
                if low:
                    ok = False
            res[f'x+y={c}'] = ok
        # beta = 0
        ok = True
        Ah = [{(b, 78 - a - b): v for (a, b), v in A[k].items()} for k in range(25)]   # s^b t^(78-a-b)
        assert all(78 - a - b >= 0 for k in range(25) for (a, b) in A[k])
        for K in range(25):
            S = {}
            for k in range(K + 1):
                f = comb(24 - k, K - k)
                for (sb, tt), v in Ah[k].items():
                    key = (sb + K - k, tt)
                    S[key] = S.get(key, 0) + f * v
            S = {k: v for k, v in S.items() if v}
            ot = min((tt for (sb, tt) in S), default=10 ** 9)
            if ot < K - 6:
                ok = False
        res['beta=0'] = ok
        # E at infinity of the pencils x = c, y = c
        res['E_inf(x=c)'] = all(2 * (72 - 2 * K - deg_y(A[24 - K])) + K >= 0 for K in range(25))
        res['E_inf(y=c)'] = all(2 * (72 - 2 * K - deg_x(A[K])) + K >= 0 for K in range(25))
        # E at infinity of x + y = c: coordinates (x, v), y = v - x, dy = dv - dx
        # At_J = sum_k A_k(x, v - x) binom(24-k, J-k) (-1)^(J-k)   (coefficient of dx^J dv^(24-J))
        Axv = []
        for k in range(25):
            P = {}
            for (a, b), v in A[k].items():
                # y^b = (v - x)^b
                for i in range(b + 1):
                    f = comb(b, i) * (-1) ** i      # v^(b-i) x^i
                    key = (a + i, b - i)
                    P[key] = P.get(key, 0) + v * f
            Axv.append({kk: vv for kk, vv in P.items() if vv})
        ok = True
        for J in range(25):
            At = {}
            for k in range(J + 1):
                f = comb(24 - k, J - k) * (-1) ** (J - k)
                for key, v in Axv[k].items():
                    At[key] = At.get(key, 0) + f * v
            At = {kk: vv for kk, vv in At.items() if vv}
            if At and 2 * (72 - 2 * J - deg_x(At)) + J < 0:
                ok = False
        res['E_inf(x+y=c)'] = ok
        allok &= all(res.values())
        print(n, ' '.join(f'{k}:{"ok" if v else "FAIL"}' for k, v in res.items()), flush=True)
    print('all conditions hold' if allok else 'SOME CONDITION FAILS')


if __name__ == '__main__':
    main()
