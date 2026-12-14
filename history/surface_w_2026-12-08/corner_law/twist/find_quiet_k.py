# Written with Claude (an AI model). push4_twist: primes k = 1 (mod 8) with (k/l) = +1 for every l = +-1 (mod 8)
# below a bound L (so Lemma P leaves NO small prime at which a fibre of W_k can be locally insoluble).
import sys
from sympy import primerange, legendre_symbol
L = int(sys.argv[1]); N = int(sys.argv[2])
ls = [l for l in primerange(3, L) if l % 8 in (1, 7)]
out = []
for p in primerange(17, 10**9):
    if p % 8 != 1: continue
    if all(legendre_symbol(p % l, l) == 1 for l in ls):
        out.append(p)
        if len(out) >= N: break
print('L', L, 'conditions', len(ls), 'first primes:', out, '(2/p)_4:', [1 if pow(2, (p-1)//4, p) == 1 else -1 for p in out])
