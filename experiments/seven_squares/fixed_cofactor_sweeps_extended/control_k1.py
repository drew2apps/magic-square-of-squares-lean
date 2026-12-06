# Written by an AI model, not read by a person.
"""L8 (round 18), (HC2): controls of hgfix_k1.c.
(1) planted solutions, k = 1, as control_e2e.py of hourglass_fixed_prime_power (third line weighted by the rational
    number that makes the relation hold for a random (q, l <= 3), configuration and signs; q supplied): each must be
    printed as a SOL line by `hgfix_k1 one`, or the prime deferred and then found by hgfix.solve_fixed;
(2) the candidate list (q, H) and the statistics of `hgfix_k1 one P 1 1` against hgfix.candidates and
    hgfix.solve_fixed(P, 1) for 400 random primes P = 1 mod 4 below 10^7.
usage (repository root): python3 -I experiments/seven_squares/fixed_cofactor_sweeps_extended/control_k1.py BINARY"""
import sys, os, random, subprocess, ast
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'seven_squares', 'hourglass_fixed_prime_power'))
from fractions import Fraction as Fr
from hgfix import *
BIN = sys.argv[1]
def run(*a): return subprocess.run([BIN] + [str(x) for x in a], capture_output=True, text=True, check=True).stdout
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113]
random.seed(11292026)
n = 0; byc = 0; bydef = 0; miss = 0; by_shape = {}
while n < 1500:
    p, q = random.sample(PR, 2); k = 1; l = random.choice((1, 2, 3))
    pi = gauss_prime(p); pw = [(1, 0)]
    for i in range(4*k): pw.append(gmul(pw[-1], pi))
    sg = random.choice((gauss_prime(q), gconj(gauss_prime(q))))
    sw = [(1, 0)]
    for i in range(4*l): sw.append(gmul(sw[-1], sg))
    c2a = configs_2a(k, l); c2b = configs_2b(k, l)
    shape = random.choice(('2a', '2b')) if c2b else '2a'
    lines = random.choice(c2a if shape == '2a' else c2b)
    eps = random.choice(EPS)
    xs = [xdev(p, k, pw, q, l, sw, m, nn) for (m, nn) in lines]
    lam = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
    if lam == 0: continue
    coef3 = (lam.numerator, lam.denominator)
    if max(abs(coef3[0]), coef3[1]) >= 2**62: continue
    ident = all(relation(p, k, pw, q, l, [gpow(t, i) for i in range(4*l+1)], lines, eps, coef3) == 0
                for t in [gauss_prime(r) for r in PR if r not in (p, q)][:3])
    if ident: continue
    n += 1
    out = run('one', p, coef3[0], coef3[1], q, l)
    hit = False; dfr = 'DEFER' in out
    for line in out.splitlines():
        if line.startswith('SOL '):
            f = line.split(' ', 5); rest = f[5].rsplit(' ', 1)
            if (int(f[2]), int(f[3]), ast.literal_eval(f[4]), [tuple(x) for x in ast.literal_eval(rest[0])], ast.literal_eval(rest[1])) == (q, l, sg, lines, eps):
                hit = True
    if hit: byc += 1
    elif dfr:
        sols, st = solve_fixed(p, k, coef3=coef3, qlist={q: l})
        if any(s[2] == q and s[3] == l and s[4] == sg and s[5] == lines and s[6] == eps for s in sols): bydef += 1; hit = True
    if not hit: miss += 1; print('MISSED', p, q, l, sg, lines, eps, coef3)
    key = shape + (' n=0' if any(nn == 0 for (_, nn) in lines) else '') + (' all|n|=l' if all(abs(nn) == l for (_, nn) in lines) else '')
    by_shape.setdefault(key, [0, 0]); by_shape[key][0] += 1; by_shape[key][1] += hit
print("planted", n, "found by hgfix_k1", byc, "found after deferral", bydef, "missed", miss)
for kk in sorted(by_shape): print("  ", kk, by_shape[kk])
from sympy import primerange
ps = [x for x in primerange(5, 10**7) if x % 4 == 1]
bad = 0
for p in random.sample(ps, 400) + [5, 13, 17, 29, 37, 41]:
    out = run('one', p, 1, 1).splitlines()
    cands = dict((int(a), int(b)) for a, b in (x.split(':') for x in out[0].split()[1:]))
    pi = gauss_prime(p); pw = [(1, 0)]
    for i in range(4): pw.append(gmul(pw[-1], pi))
    py = candidates(p, 1, pw)
    sols, st = solve_fixed(p, 1)
    d = dict(x.split('=') for x in out[-1].split()[2:])
    same = cands == py and all(int(d[k]) == st[k] for k in ('cands', 'fourth', 'tests', 'zeroC')) and int(d['sols']) == len(sols) and d['deferred'] == '0'
    if not same: bad += 1; print('DIFF', p, cands, py, d, st)
print("candidate lists and statistics compared on 406 primes; differences:", bad)
print("# matches" if miss == 0 and bad == 0 else "# DIFFERS")
