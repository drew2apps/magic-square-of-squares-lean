# Written with Claude (an AI model). Tier D. push3_cong: Tunnell's criterion (unconditional direction: congruent =>
# A = 2B) as an independent check of PARI's rank-0 claims for E_n, n <= 10^7 (all such n in rank_cache.jsonl), and
# as a control, of the claims hi > 0 with w = +1 (Tunnell must give equality there if BSD-type behaviour holds; equality
# is NOT a proof of congruence, so mismatches there would only flag a PARI/BSD problem).
import json, math, numpy as np
def count(N, a, b, c):  # #{(x,y,z) in Z^3 : a x^2 + b y^2 + c z^2 = N}
    tot = 0
    X = np.arange(-math.isqrt(N // a), math.isqrt(N // a) + 1)
    for z in range(-math.isqrt(N // c), math.isqrt(N // c) + 1):
        rem = N - c*z*z - a*X*X
        rem = rem[rem >= 0]
        if b == 1:
            y = np.sqrt(rem).astype(np.int64)
            for yy in (y - 1, y, y + 1):
                ok = (yy >= 0) & (yy*yy == rem)
                tot += int(np.sum(np.where(ok, np.where(yy == 0, 1, 2), 0)))
    return tot
def tunnell_noncongruent(n):
    if n % 2:
        A = count(n, 2, 1, 8); B = count(n, 2, 1, 32); return A != 2*B
    m = n // 2
    C = count(m, 4, 1, 8); D = count(m, 4, 1, 32); return C != 2*D
cache = [json.loads(l) for l in open('rank_cache.jsonl')]
small0 = [d['n'] for d in cache if 'hi' in d and d['hi'] == 0 and d['n'] <= 10**7]
smallR = [d['n'] for d in cache if 'hi' in d and d['hi'] > 0 and d['w'] == 1 and d['n'] <= 10**7]
agree = [n for n in small0 if tunnell_noncongruent(n)]
print('rank-0 claims with n <= 1e7:', len(small0), ' proved non-congruent by Tunnell:', len(agree), ' not confirmed:', sorted(set(small0) - set(agree))[:20])
eq = [n for n in smallR if not tunnell_noncongruent(n)]
print('control: w=+1, upper bound > 0, n <= 1e7:', len(smallR), ' Tunnell equality (consistent):', len(eq))
