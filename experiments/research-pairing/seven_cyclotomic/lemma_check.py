"""Written by an AI model, not read by a person.

Test of the first-step divisibility used in cyc7.constraints (statement 7C-A, part (i)), on all supports and sign
patterns for small primes and exponents, exact integers:
  if the relation e1 x1 + e2 x2 + e3 x3 is divisible by q^(2h) (h = l - |n| >= 1 for the one line that is not full
  at q), then q^(2h) divides the integer B_q = pi^(n_q) - s_q conj(pi)^(n_q) (up to a unit), with (n_q, s_q) as in
  cyc7.constraints; the same at p.  Also counts how often the implication would fail with the opposite sign s (to
  show the test can fail).  Run from the repository root:
      python3 -I experiments/research-pairing/seven_cyclotomic/lemma_check.py
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'hourglass_fixed_prime_power'))
from hgfix import gauss_prime, gmul, gconj, gpow, xdev, relation, configs_2a, configs_2b, EPS

def binom(g, n, s):
    a = gpow(g, n); b = gpow(gconj(g), n)
    return (a[0] - s*b[0], a[1] - s*b[1])
def data_q(shape, k, l, lines, eps):
    """(h, n_q, s_q) or None"""
    if shape == '2a':
        m, n = lines[2]; h = l - abs(n)
        return (h, 4*k, eps[1]) if h >= 1 else None
    n2 = lines[1][1]; m3 = lines[2][0]; h = l - abs(n2); j = k - abs(m3)
    t = j if m3 >= 0 else 2*k - j
    return (h, 2*t, -eps[2])
def data_p(shape, k, l, lines, eps):
    if shape == '2a':
        m, n = lines[2]; j = k - abs(m)
        return (j, 4*l, -eps[1]) if j >= 1 else None
    n2 = lines[1][1]; m3 = lines[2][0]; h = l - abs(n2); j = k - abs(m3)
    s = h if n2 >= 0 else 2*l - h
    return (j, 2*s, -eps[1])
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]
trig = {'q': 0, 'p': 0}; bad = {'q': 0, 'p': 0}; wrong = {'q': 0, 'p': 0}; cases = 0
for p in PR:
    for q in PR:
        if p == q: continue
        for k in (1, 2, 3):
            for l in (1, 2, 3):
                pi = gauss_prime(p)
                pw = [gpow(pi, i) for i in range(4*k+1)]
                for sg in (gauss_prime(q), gconj(gauss_prime(q))):
                    sw = [gpow(sg, i) for i in range(4*l+1)]
                    for shape, cfgs in (('2a', configs_2a(k, l)), ('2b', configs_2b(k, l))):
                        for lines in cfgs:
                            for eps in EPS:
                                cases += 1
                                S = relation(p, k, pw, q, l, sw, lines, eps)
                                dq = data_q(shape, k, l, lines, eps)
                                if dq and S % q**(2*dq[0]) == 0:
                                    trig['q'] += 1
                                    B = binom(pi, dq[1], dq[2]); Bw = binom(pi, dq[1], -dq[2])
                                    g = B[0] if B[0] else B[1]; gw = Bw[0] if Bw[0] else Bw[1]
                                    assert B[0] == 0 or B[1] == 0
                                    if g % q**(2*dq[0]): bad['q'] += 1
                                    if gw % q**(2*dq[0]): wrong['q'] += 1
                                dp = data_p(shape, k, l, lines, eps)
                                if dp and S % p**(2*dp[0]) == 0:
                                    trig['p'] += 1
                                    B = binom(sg, dp[1], dp[2]); Bw = binom(sg, dp[1], -dp[2])
                                    g = B[0] if B[0] else B[1]; gw = Bw[0] if Bw[0] else Bw[1]
                                    if g % p**(2*dp[0]): bad['p'] += 1
                                    if gw % p**(2*dp[0]): wrong['p'] += 1
print("cases", cases)
print("relation divisible by q^(2h):", trig['q'], " binomial not divisible:", bad['q'], " (with the opposite sign it would fail in", wrong['q'], "cases)")
print("relation divisible by p^(2j):", trig['p'], " binomial not divisible:", bad['p'], " (with the opposite sign it would fail in", wrong['p'], "cases)")
ok = bad['q'] == 0 and bad['p'] == 0 and trig['q'] > 100 and trig['p'] > 100 and wrong['q'] > 0 and wrong['p'] > 0
print("# matches" if ok else "# DIFFERS")
