# search slopes m in Q(i) giving X = x^4 in chosen 2-adic classes. Written with Claude (an AI model). Tier D.
import sys
from fractions import Fraction as Fr
sys.path.insert(0, ".")
import probe_qi as P
def search(r, s, lim=6):
    out = {}
    for d in (1, 2, 3, 5):
        for p in range(-lim, lim+1):
            for q in range(1, lim+1):
                m = P.GI(Fr(p, d), Fr(q, d))
                try: X, w = P.point(r, s, m)
                except ZeroDivisionError: continue
                if X.q == 0: continue
                pr = P.predict(r, s, X)
                key = pr['pred_abs_g2']
                hgt = max(abs(X.p.numerator), abs(X.p.denominator), abs(X.q.numerator), abs(X.q.denominator))
                if key not in out or hgt < out[key][0]: out[key] = (hgt, f'{Fr(p,d)},{Fr(q,d)}', pr)
    return out
if __name__ == '__main__':
    import sys as S
    for rs in [(2,1),(4,1),(3,2)]:
        o = search(*rs)
        for k in sorted(o, key=lambda t: Fr(t)): print(rs, k, o[k])
