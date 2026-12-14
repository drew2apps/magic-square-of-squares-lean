# Written with Claude (an AI model). Tier D. push2_aprime step 2a: the thin set T' (e = 1 not excluded by the bad
# primes: (|ab|/p) = 1 at every prime p = 1 mod 4 of N W; primes certified by pari.isprime), and for tau in T' the
# Mordell-Weil ranks (PARI ellrank: [lower, upper] bounds) of the nine elliptic factors of the e = 1 curve S2:
#   E_ab  : y^2 = x(x+a^2)(x+b^2)      Jacobian of {C1 Wt = square} and of {C2 Wt = square}   (two copies)
#   E12   : y^2 = x(x+a^4)(x+b^4)      Jacobian of y^2 = C1 C2
#   E_A   : y^2 = (a^2u+b^2)(b^2u+a^2)(u+1),  E_B : y^2 = u(a^2u+b^2)(b^2u+a^2)(u+1)   (KMS genus 2 = E_A x E_B)
#   E_n   : y^2 = x^3 - n^2 x, n = 2 s1 s2 (Res E_F, the congruent-number piece; counted twice)
#   E_P   : y^2 = x(x - s1^2)(x + s2^2),  E_P^- : y^2 = x(x + s1^2)(x - s2^2)   (Res E', E': y^2 = Z1 conj(Z2) Wt)
# Usage: step2_tprime_ranks.py RMAX_LIST RMAX_RANKS out.json
import sys, json
from math import gcd
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500 * 10**6)
def primes_of(n):
    n = abs(int(n))
    return [] if n <= 1 else [int(q) for q in pari.factor(n)[0]]
def leg(a, p): return pow(a % p, (p - 1) // 2, p) == 1
def octic(s1, s2): return s1**8 + 14 * s1**4 * s2**4 + s2**8
def in_Tprime(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    PN, PW = primes_of(N), primes_of(octic(s1, s2))
    for q in PN + PW: assert pari.isprime(q)
    return all(leg(abs(a*b), p) for p in PN + PW if p % 4 == 1), PN, PW
def rank(coeffs):
    E = pari.ellinit(coeffs)
    E = pari.ellminimalmodel(E)
    R = pari.ellrank(E)
    return [int(R[0]), int(R[1])]
def curves(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; n = 2*s1*s2
    out = {}
    out['E_ab'] = [0, a*a + b*b, 0, a*a*b*b, 0]
    out['E12'] = [0, a**4 + b**4, 0, a**4*b**4, 0]
    # E_A: y^2 = (a^2u+b^2)(b^2u+a^2)(u+1): leading coefficient c = a^2 b^2; model x = c u, y -> c y
    c = a*a*b*b
    # monic: Y^2 = (X + b^2 * b^2)(X + a^2*a^2)(X + c)  with X = c u? (a^2u+b^2) = (a^2/c)(X + b^2 c/a^2)...
    # use ellfromeqn on the quartic/cubic directly instead (safer)
    x, y = pari('x'), pari('y')
    gA = (a*a*x + b*b) * (b*b*x + a*a) * (x + 1)
    out['E_A'] = pari.ellfromeqn(y**2 - gA)
    out['E_B'] = pari.ellfromeqn(y**2 - x * gA)
    out['E_n'] = [0, 0, 0, -n*n, 0]
    out['E_P'] = [0, s2*s2 - s1*s1, 0, -s1*s1*s2*s2, 0]
    out['E_Pm'] = [0, s1*s1 - s2*s2, 0, -s1*s1*s2*s2, 0]
    return out, (s1, s2, a, b)
def check_models(r, s):
    # cross-check E_ab, E12, E_P against ellfromeqn of the quartics they are claimed to be Jacobians of
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2
    x, y = pari('x'), pari('y')
    E = curves(r, s)[0]
    # isogeny class check via a_p for small good primes
    def aps(e, P=60):
        e = pari.ellinit(e); D = int(pari.numerator(pari.abs(e.disc)))
        return [int(pari.ellap(e, p)) for p in pari.primes(P) if D % int(p)]
    res = {}
    for nm, quart in [('C1Wt', (a*a*x*x + b*b)*(x*x + 1)), ('C2Wt', (b*b*x*x + a*a)*(x*x + 1)),
                      ('C1C2', (a*a*x*x + b*b)*(b*b*x*x + a*a)), ('E0', (b*x - a)*(a*x + b)*(x*x - 1))]:
        e = pari.ellinit(pari.ellfromeqn(y**2 - quart))
        res[nm] = e
    D = 2*s1*s2*a*b*(r*r + s*s)
    ps = [p for p in range(3, 200) if pari.isprime(p) and D % p]
    ap = lambda e: [int(pari.ellap(e, p)) for p in ps]
    E_ab, E12, E_P, E_Pm = [pari.ellinit(E[k]) for k in ('E_ab', 'E12', 'E_P', 'E_Pm')]
    ok = [ap(res['C1Wt']) == ap(E_ab), ap(res['C2Wt']) == ap(E_ab), ap(res['C1C2']) == ap(E12),
          ap(res['E0']) in (ap(E_P), ap(E_Pm))]
    return ok
if __name__ == '__main__':
    RL, RR, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    T = []; nf = 0
    for r in range(2, RL + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
            nf += 1
            ok, PN, PW = in_Tprime(r, s)
            if ok: T.append((r, s, PN, PW))
    print(f"T' to r <= {RL}: {len(T)} of {nf} fibres", flush=True)
    res = {}
    for (r, s, PN, PW) in T:
        rec = dict(N_primes=PN, W_primes=PW)
        if r <= RR:
            if r <= 60: rec['model_check'] = check_models(r, s)
            cs, (s1, s2, a, b) = curves(r, s)
            for k, c in cs.items():
                try: rec[k] = rank(c)
                except Exception as ex: rec[k] = str(ex)[:60]
        res[f'{r},{s}'] = rec
        print((r, s), 'N', PN, {k: v for k, v in rec.items() if k not in ('N_primes', 'W_primes')}, flush=True)
    json.dump(res, open(out, 'w'))
